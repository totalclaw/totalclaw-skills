#!/usr/bin/env node
/**
 * 技能库发布前查毒（合入 master 的门禁，见 SECURITY-GATE.md）。
 *
 *   node scripts/skill-guard.mjs                 全库扫描
 *   node scripts/skill-guard.mjs --since <rev>   只扫 <rev> 以来改动到的技能（<rev> 对比工作区）
 *   node scripts/skill-guard.mjs --selftest      拿 git 历史里已下架的投毒技能当样本自检（样本只落系统临时目录）
 *
 * 规则与桌面端技能医生是同一份：security/skill-doctor-rules.json 原样拷自 qiye-app
 * apps/desktop-shell/src/main/services/skillDoctorRules.json，扫描逻辑照 skillDoctor.ts 的 makeScanner 移植
 * （可执行形态判定、base64 解码判定含折行与前后几行的解码 / 执行字样、裸 IP、带密码压缩包、假前置品名、
 * 已知 IOC、匿名隧道），外加 security/blocklist.json 封禁表。两边改规则要一起改。
 * 规则匹配在 worker 线程里跑，单个文件超过 30 秒（疑似构造的病态文件）按命中处理（scan-timeout）。
 *
 * 命中退出码 1，参数 / 环境错误退出码 2。只打印 技能路径、规则、文件:行，不打印命中原文
 * （原文就是投毒命令，打进日志会让杀软连日志一起报）。纯 Node（>=14），无依赖。
 */
import { promises as fs, existsSync, readFileSync, readdirSync, writeFileSync, mkdirSync, mkdtempSync, rmSync } from 'fs';
import { createHash } from 'crypto';
import { execFileSync } from 'child_process';
import { join, extname, relative, dirname } from 'path';
import { fileURLToPath } from 'url';
import { tmpdir } from 'os';
import { Worker } from 'worker_threads';

const REPO = join(dirname(fileURLToPath(import.meta.url)), '..');
const RULES = JSON.parse(readFileSync(join(REPO, 'security', 'skill-doctor-rules.json'), 'utf8'));

// ── 以下 makeScanner 为 qiye-app skillDoctor.ts 同名函数的移植（Node 14 语法：没有 ??=；不带出命中原文） ──
// 规则必须是「耗时与文本长度成正比」的写法（见 skill-doctor-rules.json 的 _format）：「A 之后同一行还有 B」写成 seq，
// 每步各用全局正则扫一遍，再按位置双指针拼接，不让单个正则在长行上逐起点回溯。
// 也认旧格式（单个 pattern 的命令语境规则、decodeBase64.pattern）：按一步的 seq 处理，规则文件新旧都不会让门禁崩。
const TEXT_EXT = new Set(RULES.textExtensions);

/**
 * 规则引擎工厂。必须自包含（只用参数与 JS / Node 全局）：源码会经 toString() 送进 worker 线程执行。
 */
function makeScanner(rules) {
  const placeholderHosts = rules.placeholderHosts || [];
  const seqOf = (alts, flags) => (alts ? alts.map((steps) => steps.map((st) => ({
    re: new RegExp(st.pattern, (flags || '') + 'g'),
    test: new RegExp(st.pattern, flags || ''),
    noGap: st.noGap || '',
  }))) : undefined);
  const compiled = rules.rules.map((r) => {
    // 旧格式兼容：命令语境规则只写了单个 pattern → 一步的 seq（照样逐个匹配起点判引号）
    const seqSrc = r.seq || (r.pattern && r.commandContext ? [[{ pattern: r.pattern }]] : undefined);
    const d = r.decodeBase64;
    return {
      id: r.id,
      re: r.pattern ? new RegExp(r.pattern, r.flags || '') : undefined,
      seq: seqOf(seqSrc, r.flags),
      values: r.values ? r.values.map((v) => v.toLowerCase()) : undefined,
      commandContext: !!r.commandContext,
      decode: d
        ? {
          seq: seqOf(d.seq || [[{ pattern: d.pattern }]], d.flags),
          ignorePlaceholderHosts: !!d.ignorePlaceholderHosts,
          windowLines: d.windowLines || 0,
        }
        : undefined,
      near: r.near ? { re: new RegExp(r.near.pattern, r.near.flags || ''), lines: r.near.lines } : undefined,
    };
  });
  const MD_FILE = /\.(?:md|markdown|mdx)$/i;
  // 行首「空白 / 引用块 >」前缀用前瞻 + 反向引用固定成一次匹配（原写法 ^\s*(?:>\s?)*\s* 一整行空白要 O(n²) 回溯）
  const FENCE = /^(?=(\s*(?:>\s?)*\s*))\1(?:```|~~~)/;
  const COMMENT_LINE = /^(?=(\s*(?:>\s?)*\s*))\1(?:#(?!!)|\/\/|REM\s|::)/i;
  const B64_TOKEN = /[A-Za-z0-9+/]{20,}={0,2}/g;
  const URL_HOST = /https?:\/\/([^/\s:"'`)\]]+)/gi;

  /** 按升序给出的下标逐个判断是否在引号字符串外；反斜杠转义的引号既不闭合也不开启。一遍扫完整行 */
  const outsideQuotes = (line, idxs) => {
    const out = [];
    let q = '';
    let i = 0;
    for (const idx of idxs) {
      for (; i < idx; i++) {
        const c = line[i];
        if (q) { if (c === q && line[i - 1] !== '\\') q = ''; }
        else if ((c === '"' || c === "'") && line[i - 1] !== '\\') q = c;
      }
      out.push(q === '');
    }
    return out;
  };

  /** 同一行里各步按顺序出现：后一步从前一步匹配结尾之后开始，noGap 字符不许夹在两步之间。双指针，无跨步回溯 */
  const seqMatch = (line, steps, okStart) => {
    let ends = [];
    for (let k = 0; k < steps.length; k++) {
      const st = steps[k];
      const ms = [];
      for (const m of line.matchAll(st.re)) ms.push([m.index, m.index + m[0].length]);
      if (k === 0) {
        const ok = okStart ? okStart(ms.map((m) => m[0])) : null;
        ends = ms.filter((_, n) => !ok || ok[n]).map((m) => m[1]);
      } else {
        const forbidden = [];
        if (st.noGap) for (let i = 0; i < line.length; i++) if (st.noGap.includes(line[i])) forbidden.push(i);
        const next = [];
        let j = 0;
        let best = -1;
        let f = 0;
        let lastForbidden = -1;
        for (const [start, end] of ms) {
          while (j < ends.length && ends[j] <= start) best = ends[j++];
          if (best < 0) continue;
          while (f < forbidden.length && forbidden[f] < start) lastForbidden = forbidden[f++];
          if (st.noGap && lastForbidden >= best) continue;
          next.push(end);
        }
        ends = next.sort((a, b) => a - b);
      }
      if (!ends.length) return false;
    }
    return true;
  };
  const anySeq = (line, alts, okStart) => alts.some((steps) => steps[0].test.test(line) && seqMatch(line, steps, okStart));

  /** 解码内容里的下载地址全是 evil.com / example.com 这类示例域名 —— 安全教程的反例 */
  const onlyPlaceholderHosts = (text) => {
    const hosts = [...text.matchAll(URL_HOST)].map((m) => m[1].toLowerCase());
    return hosts.length > 0 && hosts.every((h) => placeholderHosts.some((p) => h === p || h.endsWith('.' + p)));
  };

  const decodedHit = (tok, d) => {
    const buf = Buffer.from(tok, 'base64');
    // PowerShell -EncodedCommand 是 UTF-16LE
    for (const s of [buf.toString('utf8'), buf.toString('utf16le')]) {
      if (s.split('\n').some((l) => anySeq(l, d.seq)) && !(d.ignorePlaceholderHosts && onlyPlaceholderHosts(s))) return true;
    }
    return false;
  };

  const isB64 = (c) => (c >= 48 && c <= 57) || (c >= 65 && c <= 90) || (c >= 97 && c <= 122) || c === 43 || c === 47;
  const isWrapPad = (ch) => ch === ' ' || ch === '\t' || ch === '"' || ch === "'" || ch === '`' || ch === '\\';
  /** 行尾的 base64 串（之后只剩空白 / 引号 / 续行反斜杠）；手写下标扫描，不用正则 */
  const tailToken = (l) => {
    let e = l.length;
    while (e > 0 && isWrapPad(l[e - 1])) e--;
    let b = e;
    while (b > 0 && isB64(l.charCodeAt(b - 1))) b--;
    return l.slice(b, e);
  };
  /** 行首的 base64 串（之前只有空白 / 引号）；whole = 整行就这一个串 */
  const headToken = (l) => {
    let b = 0;
    while (b < l.length && isWrapPad(l[b])) b++;
    let e = b;
    while (e < l.length && isB64(l.charCodeAt(e))) e++;
    let r = e;
    while (r < l.length && (l[r] === '=' || isWrapPad(l[r]))) r++;
    return { tok: l.slice(b, e), whole: e > b && r === l.length };
  };

  /** base64 载荷：串的前后 windowLines 行内要有解码 / 执行字样；串可单行，也可折行（行尾 ≥16 的串接下一行行首的串） */
  const decodeHitLine = (lines, kw, d) => {
    const acc = [0];
    for (const l of lines) acc.push(acc[acc.length - 1] + (kw.test(l) ? 1 : 0));
    const near = (from, to) => acc[Math.min(lines.length, to + d.windowLines + 1)] - acc[Math.max(0, from - d.windowLines)] > 0;
    for (let i = 0; i < lines.length; i++) {
      if (near(i, i)) for (const tok of lines[i].match(B64_TOKEN) || []) if (decodedHit(tok, d)) return i;
    }
    for (let i = 0; i < lines.length; i++) {
      const tail = tailToken(lines[i]);
      if (tail.length < 16 || i + 1 >= lines.length) continue;
      const parts = [tail];
      let j = i + 1;
      for (; j < lines.length; j++) {
        const h = headToken(lines[j]);
        if (!h.tok) break;
        parts.push(h.tok);
        if (!h.whole) break;
      }
      if (parts.length > 1 && near(i, Math.min(j, lines.length - 1)) && decodedHit(parts.join(''), d)) return i;
      if (parts.length > 2) i = Math.min(j, lines.length) - 1;
    }
    return -1;
  };

  /** 每行是否在 Markdown 代码块内（围栏行本身算外面） */
  const fenceMap = (lines) => {
    let inFence = false;
    return lines.map((l) => {
      if (FENCE.test(l)) { inFence = !inFence; return false; }
      return inFence;
    });
  };

  /** near 窗口：前缀和（near 的正则都不跨行，逐行判与拼窗口判等价） */
  const nearIndex = (lines, re) => {
    const acc = [0];
    for (const l of lines) acc.push(acc[acc.length - 1] + (re.test(l) ? 1 : 0));
    return acc;
  };

  return (text, file) => {
    const hits = [];
    const lower = text.toLowerCase();
    const isMd = MD_FILE.test(file);
    let lines = null;
    let fenced = null;
    for (const rule of compiled) {
      // 整文件先过一道闸（行内能匹配的整文件一定能匹配）
      if (rule.values ? !rule.values.some((v) => lower.includes(v))
        : rule.seq ? !rule.seq.some((steps) => steps.every((st) => st.test.test(text)))
        : !rule.re.test(text)) continue;
      if (!lines) lines = text.split(/\r?\n/);
      if (rule.decode) {
        const at = decodeHitLine(lines, rule.re, rule.decode);
        if (at >= 0) hits.push({ rule: rule.id, file, line: at + 1 });
        continue;
      }
      if (rule.commandContext && isMd && !fenced) fenced = fenceMap(lines);
      const near = rule.near ? nearIndex(lines, rule.near.re) : null;
      for (let i = 0; i < lines.length; i++) {
        const line = lines[i];
        if (rule.commandContext) {
          if ((isMd && !fenced[i]) || COMMENT_LINE.test(line)) continue;
        }
        if (rule.values) {
          const lineLower = line.toLowerCase();
          if (!rule.values.some((v) => lineLower.includes(v))) continue;
        } else if (rule.seq) {
          if (!anySeq(line, rule.seq, rule.commandContext ? (idxs) => outsideQuotes(line, idxs) : undefined)) continue;
        } else if (!rule.re.test(line)) continue;
        if (near && near[Math.min(lines.length, i + rule.near.lines + 1)] - near[Math.max(0, i - rule.near.lines)] === 0) continue;
        hits.push({ rule: rule.id, file, line: i + 1 });
        break;
      }
    }
    return hits;
  };
}

const scanText = makeScanner(RULES);

/*
 * 看门狗（与桌面端同一机制，结论相反）：规则匹配放进 worker 线程，worker 逐个处理，只给队头计时；
 * 超过 FILE_SCAN_TIMEOUT_MS 没回结果就连线程掐掉，排在后面的换新线程重扫。桌面端超时是跳过（误杀代价大），
 * 门禁超时按命中处理（rule: scan-timeout）——卡住扫描器的文件本身就可疑，不能因此放行。
 * worker 起不来就退回主线程同步扫（规则线性，最多慢一点）。
 */
const FILE_SCAN_TIMEOUT_MS = 30000;
let worker = null;
let workerBroken = false;
let workerSeq = 0;
let headTimer = null;
const workerPending = new Map(); // 按发送顺序；第一个就是 worker 正在处理的
class ScanTimeoutError extends Error {}
class WorkerRestartedError extends Error {}

function rejectAllPending(err) {
  for (const p of workerPending.values()) p.reject(err);
  workerPending.clear();
  armHeadTimer();
}

function armHeadTimer() {
  if (headTimer) clearTimeout(headTimer);
  headTimer = null;
  const head = workerPending.keys().next();
  if (head.done) return;
  const id = head.value;
  headTimer = setTimeout(() => {
    const w = worker;
    const p = workerPending.get(id);
    if (!w || !p) return;
    workerPending.delete(id);
    p.reject(new ScanTimeoutError('scan timed out'));
    worker = null;
    rejectAllPending(new WorkerRestartedError('worker restarted'));
    w.terminate();
  }, FILE_SCAN_TIMEOUT_MS);
}

function ensureWorker() {
  if (worker) return worker;
  const w = new Worker(
    `const { parentPort } = require('worker_threads');
const scan = (${makeScanner.toString()})(${JSON.stringify(RULES)});
parentPort.on('message', (m) => {
  let hits = [];
  try { hits = scan(m.text, m.file); } catch (e) { parentPort.postMessage({ id: m.id, error: String(e && e.message || e) }); return; }
  parentPort.postMessage({ id: m.id, hits });
});`,
    { eval: true },
  );
  w.on('message', (m) => {
    const p = workerPending.get(m.id);
    if (!p) return;
    workerPending.delete(m.id);
    armHeadTimer();
    if (m.error) p.reject(new Error(m.error)); else p.resolve(m.hits || []);
  });
  w.on('error', (e) => { workerBroken = true; if (worker === w) { worker = null; rejectAllPending(e); } });
  w.on('exit', () => { if (worker === w) { worker = null; rejectAllPending(new Error('worker exited')); } });
  worker = w;
  return w;
}

function postToWorker(text, file) {
  const w = ensureWorker();
  return new Promise((resolve, reject) => {
    const id = ++workerSeq;
    workerPending.set(id, { resolve, reject });
    w.postMessage({ id, text, file });
    if (workerPending.size === 1) armHeadTimer();
  });
}

/** worker 里跑 scanText：超时抛 ScanTimeoutError；被别的文件连累重启的自动重扫；worker 不可用退回主线程 */
async function scanTextGuarded(text, file) {
  for (let attempt = 0; attempt < 3 && !workerBroken; attempt++) {
    try {
      return await postToWorker(text, file);
    } catch (e) {
      if (e instanceof ScanTimeoutError) throw e;
      if (!(e instanceof WorkerRestartedError)) workerBroken = true;
    }
  }
  return scanText(text, file);
}

/** 扫完收掉 worker（不收进程退不出去） */
function stopWorker() {
  if (headTimer) clearTimeout(headTimer);
  headTimer = null;
  if (worker) { const w = worker; worker = null; w.terminate(); }
}

// ── 门禁自己的部分 ──

/** 门禁里封禁表读不到 / 格式错直接报错（桌面端是忽略）：删掉或写坏它不能变成放行 */
function readBlocklist(root) {
  const raw = JSON.parse(readFileSync(join(root, 'security', 'blocklist.json'), 'utf8'));
  if (!Array.isArray(raw.paths) || !Array.isArray(raw.sha256)) throw new Error('security/blocklist.json 须含 paths / sha256 两个数组');
  return {
    paths: raw.paths.map((p) => String(p).replace(/\\/g, '/').replace(/^\.?\/+|\/+$/g, '')).filter(Boolean),
    sha256: raw.sha256.map((h) => String(h).trim().toLowerCase()),
  };
}

/** 仓库里的全部技能目录 category/skill（与桌面端同步一致：两层目录，跳过点开头的） */
function listSkills(root) {
  const dirs = (abs) => readdirSync(abs, { withFileTypes: true }).filter((e) => e.isDirectory() && !e.name.startsWith('.')).map((e) => e.name).sort();
  const out = [];
  for (const cat of dirs(root)) for (const s of dirs(join(root, cat))) out.push(`${cat}/${s}`);
  return out;
}

/** <rev> 以来（对比工作区）改动到的技能目录；删掉的技能不用扫 */
function changedSkills(root, rev) {
  const out = execFileSync('git', ['-C', root, 'diff', '--name-only', '-z', '--no-renames', rev, '--'], { maxBuffer: 1 << 28 }).toString('utf8');
  const set = new Set();
  for (const p of out.split('\0')) {
    const parts = p.split('/');
    // 两层以内是分类目录下的散文件，不是技能
    if (parts.length >= 3 && !parts[0].startsWith('.') && !parts[1].startsWith('.')) set.add(`${parts[0]}/${parts[1]}`);
  }
  return [...set].filter((s) => existsSync(join(root, s))).sort();
}

/** 命中文件所属的最深一层「含 SKILL.md 的目录」，聚合包里报到子技能 */
function unitOf(root, skill, file) {
  const parts = file.split('/').slice(0, -1);
  for (let n = parts.length; n > 0; n--) {
    const sub = parts.slice(0, n).join('/');
    if (existsSync(join(root, skill, sub, 'SKILL.md'))) return `${skill}/${sub}`;
  }
  return skill;
}

/**
 * 扫一个技能目录：只读普通文件（不跟符号链接、跳过 .git），含 NUL 的只比 sha256。
 * 与桌面端唯一的不同：不设 maxFileBytes 上限——桌面端超限跳过但照装，门禁再跳过就能靠把文件撑大绕过去。
 */
async function scanSkill(root, skill, shaSet) {
  const dir = join(root, skill);
  const hits = [];
  const walk = async (abs) => {
    for (const e of await fs.readdir(abs, { withFileTypes: true })) {
      if (e.name === '.git') continue;
      const p = join(abs, e.name);
      if (e.isDirectory()) { await walk(p); continue; }
      if (!e.isFile()) continue;
      const ext = extname(e.name).toLowerCase();
      const textish = ext === '' || TEXT_EXT.has(ext);
      if (!textish && !shaSet.size) continue;
      const buf = await fs.readFile(p);
      const rel = relative(dir, p).split('\\').join('/');
      const fileHits = [];
      if (shaSet.size && shaSet.has(createHash('sha256').update(buf).digest('hex'))) fileHits.push({ rule: 'blocklist-sha256', file: rel, line: 0 });
      if (textish && !buf.subarray(0, 8192).includes(0)) {
        try {
          fileHits.push(...(await scanTextGuarded(buf.toString('utf8'), rel)));
        } catch (e) {
          if (!(e instanceof ScanTimeoutError)) throw e;
          fileHits.push({ rule: 'scan-timeout', file: rel, line: 0 }); // 门禁不放行卡住扫描器的文件
        }
      }
      for (const h of fileHits) hits.push({ skill: unitOf(root, skill, rel), ...h });
    }
  };
  await walk(dir);
  return hits;
}

async function mapLimit(items, n, fn) {
  let i = 0;
  await Promise.all(Array.from({ length: Math.min(n, items.length) }, async () => {
    while (i < items.length) await fn(items[i++]);
  }));
}

/** 扫描入口：skills 缺省 = 全库。封禁路径不论模式都全量查（就几十条 existsSync） */
async function guard(root, { skills, blocklist } = {}) {
  const bl = blocklist || readBlocklist(root);
  const shaSet = new Set(bl.sha256);
  const list = skills || listSkills(root);
  const hits = bl.paths.filter((p) => existsSync(join(root, p))).map((p) => ({ skill: p, rule: 'blocklist-path', file: '.', line: 0 }));
  await mapLimit(list, 16, async (s) => { hits.push(...(await scanSkill(root, s, shaSet))); });
  hits.sort((a, b) => (a.skill + '\0' + a.file).localeCompare(b.skill + '\0' + b.file) || a.line - b.line);
  return { scanned: list.length, hits };
}

function report({ scanned, hits }, label) {
  for (const h of hits) console.log(`✗ ${h.skill}  [${h.rule}]  ${h.file}${h.line ? ':' + h.line : ''}`);
  const n = new Set(hits.map((h) => h.skill)).size;
  console.log(`skill-guard（规则 ${RULES.version}）：${label}扫描 ${scanned} 个技能，${n ? `命中 ${n} 个，禁止合入` : '0 命中'}`);
  if (n) console.log('处理办法见 SECURITY-GATE.md「误报怎么办」；确属投毒的删掉该技能，并把路径加进 security/blocklist.json。');
}

/**
 * 自检：从 git 历史取出今天下架的 15 个 ClawHavoc 技能，改名放进临时目录（避开封禁表路径，
 * 证明是规则本身拦下的），要求每个都命中；再验证封禁路径。样本不入库、跑完即删。
 */
async function selftest() {
  const DROP = 'ac6c1db5'; // 下架 15 个 ClawHavoc 技能的提交；它的父提交里样本还在
  const lsTree = (rev, p) => execFileSync('git', ['-C', REPO, 'ls-tree', '-r', '-z', '--name-only', rev, '--', p + '/']).toString('utf8').split('\0').filter(Boolean);
  // 样本 = 封禁表里恰好在这次提交被删掉的路径（另外 8 个是后来以别的原因下架的，规则本就不针对它们）
  const SAMPLES = readBlocklist(REPO).paths.filter((p) => lsTree(DROP + '^', p).length && !lsTree(DROP, p).length);
  if (SAMPLES.length !== 15) throw new Error(`应取到 15 个样本，实际 ${SAMPLES.length}（浅克隆？）`);
  const tmp = mkdtempSync(join(tmpdir(), 'skill-guard-selftest-'));
  try {
    for (const p of SAMPLES) {
      const dst = join(tmp, 'samples', p.split('/').join('--'));
      for (const f of lsTree(DROP + '^', p)) {
        const out = join(dst, f.slice(p.length + 1));
        mkdirSync(dirname(out), { recursive: true });
        writeFileSync(out, execFileSync('git', ['-C', REPO, 'show', `${DROP}^:${f}`], { maxBuffer: 1 << 28 }));
      }
    }
    const res = await guard(tmp, { blocklist: { paths: [], sha256: [] } });
    const missed = [];
    for (const p of SAMPLES) {
      const key = 'samples/' + p.split('/').join('--');
      const rules = [...new Set(res.hits.filter((h) => h.skill === key || h.skill.startsWith(key + '/')).map((h) => h.rule))];
      console.log(`${rules.length ? '✓' : '✗'} ${p}  ${rules.join(', ') || '未命中'}`);
      if (!rules.length) missed.push(p);
    }
    // 封禁路径：内容无害、路径在封禁表里也必须拦
    mkdirSync(join(tmp, 'personal-productivity', 'ttboy-deeps'), { recursive: true });
    writeFileSync(join(tmp, 'personal-productivity', 'ttboy-deeps', 'SKILL.md'), '# hello\n');
    const bl = await guard(tmp, { skills: [], blocklist: readBlocklist(REPO) });
    const blOk = bl.hits.length === 1 && bl.hits[0].rule === 'blocklist-path';
    console.log(`${blOk ? '✓' : '✗'} 封禁路径 personal-productivity/ttboy-deeps 重新出现`);
    if (missed.length || !blOk) { console.log(`selftest 失败：${missed.length} 个样本未命中${blOk ? '' : '，封禁路径未拦'}`); return 1; }
    console.log(`✓ selftest：${SAMPLES.length} 个样本全部命中，封禁路径生效`);
    return 0;
  } finally {
    rmSync(tmp, { recursive: true, force: true });
  }
}

async function main(argv) {
  if (argv[0] === '--selftest') return selftest();
  if (argv[0] === '--since') {
    if (!argv[1]) throw new Error('--since 需要一个提交（如 origin/master）');
    const skills = changedSkills(REPO, argv[1]);
    const res = await guard(REPO, { skills });
    report(res, `${argv[1]} 以来改动的技能，`);
    return res.hits.length ? 1 : 0;
  }
  if (argv.length) throw new Error(`不认识的参数：${argv.join(' ')}`);
  const res = await guard(REPO);
  report(res, '全库');
  return res.hits.length ? 1 : 0;
}

main(process.argv.slice(2)).then((code) => { stopWorker(); process.exitCode = code; }, (e) => {
  stopWorker();
  console.error(`skill-guard 出错：${e && e.message ? e.message : e}`);
  process.exitCode = 2;
});
