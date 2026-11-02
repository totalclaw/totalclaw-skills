#!/usr/bin/env node
/**
 * 技能库发布前查毒（合入 master 的门禁，见 SECURITY-GATE.md）。
 *
 *   node scripts/skill-guard.mjs                 全库扫描
 *   node scripts/skill-guard.mjs --since <rev>   只扫 <rev> 以来改动到的技能（<rev> 对比工作区）
 *   node scripts/skill-guard.mjs --selftest      拿 git 历史里已下架的投毒技能当样本自检（样本只落系统临时目录）
 *
 * 规则与桌面端技能医生是同一份：security/skill-doctor-rules.json 原样拷自 qiye-app
 * apps/desktop-shell/src/main/services/skillDoctorRules.json，扫描逻辑照 skillDoctor.ts 移植
 * （可执行形态判定、base64 解码判定、裸 IP、带密码压缩包、假前置品名、已知 IOC、匿名隧道），
 * 外加 security/blocklist.json 封禁表。两边改规则要一起改。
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

const REPO = join(dirname(fileURLToPath(import.meta.url)), '..');
const RULES = JSON.parse(readFileSync(join(REPO, 'security', 'skill-doctor-rules.json'), 'utf8'));

// ── 以下到 scanText 为 skillDoctor.ts 的逐行移植（Node 14 没有 ??=，其余不变；不再带出命中原文） ──
const TEXT_EXT = new Set(RULES.textExtensions);
const PLACEHOLDER_HOSTS = RULES.placeholderHosts;
const COMPILED = RULES.rules.map((r) => ({
  id: r.id,
  re: r.pattern ? new RegExp(r.pattern, r.flags || '') : undefined,
  reG: r.pattern && r.commandContext ? new RegExp(r.pattern, (r.flags || '') + 'g') : undefined,
  values: r.values && r.values.map((v) => v.toLowerCase()),
  commandContext: !!r.commandContext,
  decode: r.decodeBase64
    ? { re: new RegExp(r.decodeBase64.pattern, r.decodeBase64.flags || ''), ignorePlaceholderHosts: !!r.decodeBase64.ignorePlaceholderHosts }
    : undefined,
  near: r.near ? { re: new RegExp(r.near.pattern, r.near.flags || ''), lines: r.near.lines } : undefined,
}));

const MD_EXT = new Set(['.md', '.markdown', '.mdx']);
const FENCE = /^\s*(?:>\s?)*\s*(?:```|~~~)/;
const COMMENT_LINE = /^\s*(?:>\s?)*\s*(?:#(?!!)|\/\/|REM\s|::)/i;
const B64_TOKEN = /[A-Za-z0-9+/]{20,}={0,2}/g;
const URL_HOST = /https?:\/\/([^/\s:"'`)\]]+)/gi;

/** 下标 idx 处是否落在引号字符串里（反斜杠转义的引号不算闭合） */
function insideQuotes(line, idx) {
  let q = '';
  for (let i = 0; i < idx; i++) {
    const c = line[i];
    if (q) { if (c === q && line[i - 1] !== '\\') q = ''; }
    else if (c === '"' || c === "'") q = c;
  }
  return q !== '';
}

/** 解码内容里的下载地址全是 evil.com / example.com 这类示例域名 —— 安全教程的反例 */
function onlyPlaceholderHosts(text) {
  const hosts = [...text.matchAll(URL_HOST)].map((m) => m[1].toLowerCase());
  return hosts.length > 0 && hosts.every((h) => PLACEHOLDER_HOSTS.some((p) => h === p || h.endsWith('.' + p)));
}

function decodedMatches(line, d) {
  for (const tok of line.match(B64_TOKEN) || []) {
    const buf = Buffer.from(tok, 'base64');
    // PowerShell -EncodedCommand 是 UTF-16LE
    for (const s of [buf.toString('utf8'), buf.toString('utf16le')]) {
      if (d.re.test(s) && !(d.ignorePlaceholderHosts && onlyPlaceholderHosts(s))) return true;
    }
  }
  return false;
}

/** 每行是否在 Markdown 代码块内（围栏行本身算外面） */
function fenceMap(lines) {
  let inFence = false;
  return lines.map((l) => {
    if (FENCE.test(l)) { inFence = !inFence; return false; }
    return inFence;
  });
}

/**
 * 对一份文本跑全部规则，每条规则每个文件只记第一处命中。
 * commandContext 规则只认可执行形态：Markdown 须在代码块内；任何文件都不认注释行、引号字符串里的匹配。
 */
function scanText(text, file) {
  const hits = [];
  const lower = text.toLowerCase();
  const isMd = MD_EXT.has(extname(file).toLowerCase());
  let lines = null;
  let fenced = null;
  for (const rule of COMPILED) {
    // 整文件先过一道闸（行内能匹配的整文件一定能匹配），绝大多数文件到这就结束
    if (rule.values ? !rule.values.some((v) => lower.includes(v)) : !rule.re.test(text)) continue;
    if (!lines) lines = text.split(/\r?\n/);
    if (rule.commandContext && isMd && !fenced) fenced = fenceMap(lines);
    for (let i = 0; i < lines.length; i++) {
      const line = lines[i];
      if (rule.commandContext) {
        if ((isMd && !fenced[i]) || COMMENT_LINE.test(line)) continue;
        if (![...line.matchAll(rule.reG)].some((m) => !insideQuotes(line, m.index))) continue;
      } else if (rule.values) {
        const lineLower = line.toLowerCase();
        if (!rule.values.some((v) => lineLower.includes(v))) continue;
      } else if (!rule.re.test(line)) continue;
      if (rule.decode && !decodedMatches(line, rule.decode)) continue;
      if (rule.near) {
        const win = lines.slice(Math.max(0, i - rule.near.lines), i + rule.near.lines + 1).join('\n');
        if (!rule.near.re.test(win)) continue;
      }
      hits.push({ rule: rule.id, file, line: i + 1 });
      break;
    }
  }
  return hits;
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
      if (textish && !buf.subarray(0, 8192).includes(0)) fileHits.push(...scanText(buf.toString('utf8'), rel));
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

main(process.argv.slice(2)).then((code) => { process.exitCode = code; }, (e) => {
  console.error(`skill-guard 出错：${e && e.message ? e.message : e}`);
  process.exitCode = 2;
});
