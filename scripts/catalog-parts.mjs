#!/usr/bin/env node
/**
 * 市场目录分片：catalog.json → catalog/index.json + catalog/part-<16 位 hex>.json.gz（role-catalog.json 同理）。
 * 分片按内容命名（gz 的 sha256 前 16 位）：raw 地址有几分钟缓存，固定文件名会让「新索引 + 旧分片」对不上；
 * 内容没变的片文件名不变，不再被引用的旧分片 build 时删掉（check 会报出没删的）。
 *
 *   node scripts/catalog-parts.mjs build   按仓库根的 catalog.json / role-catalog.json 出分片（内容没变就不动文件）
 *   node scripts/catalog-parts.mjs check   检查已提交的分片：每片 gzip ≤ 2MB、sha256 与大小对得上索引、
 *                                          解开后与整份目录逐项一致（目录改了忘了重出分片会报错）
 *
 * 为什么要分片：Gitee 不登录不给下载大文件，整份 catalog.json（18MB）在 raw 上永远 403
 * 「large file require login for access」，桌面端技能市场只能去 GitHub 镜像拉，国内常超时。
 * 新版桌面端先读 catalog/index.json 再并发拉各片（每片先核 sha256 再解压），读不到才回落整份 catalog.json；
 * 旧版桌面端只认整份 catalog.json —— 所以两份都要提交，整份不能删。
 *
 * 下面的实现逐字拷自 qiye-app packages/package-hub/src/catalog-shards.mjs（桌面端读取端与生成脚本共用那一份），
 * 改格式两边一起改。纯 Node（>=14），无依赖。退出码：check 不通过 1，用法错误 2。
 */
import { createHash } from 'node:crypto';
import { gzipSync, gunzipSync } from 'node:zlib';
import { existsSync, mkdirSync, readdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { basename, dirname, join } from 'node:path';

export const CATALOG_INDEX_SCHEMA = 2;
/** 每片 gzip 后的硬上限（Gitee 实测 3.2MB 可下，留余量） */
export const CATALOG_PART_MAX_BYTES = 2 * 1024 * 1024;
/** 切片时每片解压后的目标大小：约 1MB 一片 gz，慢网上单片也不会拖太久，并发拉 3–4 片 */
export const CATALOG_PART_TARGET_RAW_BYTES = 4 * 1024 * 1024;
/** 单片解压后的上限（防压缩炸弹；正常一片约 4MB） */
export const CATALOG_PART_MAX_RAW_BYTES = 64 * 1024 * 1024;
/** 分片文件名：只认 part-<16 位小写 hex>.json.gz，且必须等于索引里该片 sha256 的前 16 位 */
export const CATALOG_PART_FILE_RE = /^part-[0-9a-f]{16}\.json\.gz$/;
/** 生成脚本清理用：认得旧格式（part-01）与新格式，删掉索引不再引用的 */
const PART_FILE_ANY_RE = /^part-[0-9a-z]+\.json\.gz$/i;

/** 分片按内容命名 */
export function catalogPartFileName(sha256Hex) {
  return `part-${String(sha256Hex).slice(0, 16)}.json.gz`;
}

export class CatalogShardError extends Error {
  /** @param {'BAD_INDEX'|'BAD_PART'|'SHA_MISMATCH'|'MIRROR_MISMATCH'|'PART_TOO_LARGE'} code */
  constructor(code, message) {
    super(message);
    this.name = 'CatalogShardError';
    this.code = code;
  }
}

const sha256 = (buf) => createHash('sha256').update(buf).digest('hex');

/** 整份目录地址 → 分片索引地址：…/catalog.json → …/catalog/index.json；不是 .json 结尾的返回 null */
export function catalogIndexUrlOf(catalogUrl) {
  const m = /^(.*\/)([^/?#]+)\.json$/.exec(String(catalogUrl || ''));
  return m ? `${m[1]}${m[2]}/index.json` : null;
}

/** 索引地址 + 分片文件名 → 分片地址（同一目录） */
export function catalogPartUrl(indexUrl, file) {
  return String(indexUrl).replace(/[^/]*$/, '') + file;
}

function partBody(kind, items) {
  return Buffer.from(JSON.stringify({ kind, items }), 'utf8');
}

/**
 * 整份目录 → 索引 + 分片。items 顺序不变；按解压后大小贪心切片，某片 gzip 后超上限就对半再切；
 * 单个条目 gzip 后都超上限时报错（说明目录里有异常大的条目，不能靠切片解决）。
 * @param {{schemaVersion?: number, kind: string, items: object[]}} catalog
 * @param {{targetRawBytes?: number, maxPartBytes?: number, generatedAt?: string}} [opts]
 */
export function buildCatalogParts(catalog, opts = {}) {
  const kind = String(catalog?.kind || '');
  const items = Array.isArray(catalog?.items) ? catalog.items : null;
  if (!kind || !items) throw new CatalogShardError('BAD_INDEX', '目录缺少 kind 或 items');
  const target = opts.targetRawBytes ?? CATALOG_PART_TARGET_RAW_BYTES;
  const max = opts.maxPartBytes ?? CATALOG_PART_MAX_BYTES;

  const chunks = [];
  let cur = [];
  let curBytes = 0;
  for (const it of items) {
    const n = Buffer.byteLength(JSON.stringify(it), 'utf8') + 1;
    if (cur.length && curBytes + n > target) { chunks.push(cur); cur = []; curBytes = 0; }
    cur.push(it);
    curBytes += n;
  }
  if (cur.length || !chunks.length) chunks.push(cur);

  const packed = [];
  const pack = (chunk) => {
    const raw = partBody(kind, chunk);
    const gz = gzipSync(raw, { level: 9 });
    if (gz.length <= max) { packed.push({ chunk, raw, gz }); return; }
    if (chunk.length <= 1) {
      throw new CatalogShardError('PART_TOO_LARGE', `条目 ${chunk[0]?.id ?? '?'} 压缩后 ${gz.length} 字节，超过单片上限 ${max}`);
    }
    const mid = Math.ceil(chunk.length / 2);
    pack(chunk.slice(0, mid));
    pack(chunk.slice(mid));
  };
  for (const c of chunks) pack(c);

  const digest = createHash('sha256');
  const names = new Set();
  const parts = packed.map((p) => {
    digest.update(sha256(p.raw)).update('\n');
    const hash = sha256(p.gz);
    const file = catalogPartFileName(hash);
    if (names.has(file)) throw new CatalogShardError('BAD_PART', `两片内容相同（${file}），目录里有重复条目`);
    names.add(file);
    return { file, count: p.chunk.length, bytes: p.gz.length, sha256: hash, buffer: p.gz };
  });
  const index = {
    schemaVersion: CATALOG_INDEX_SCHEMA,
    kind,
    sourceSchemaVersion: Number(catalog.schemaVersion) || 1,
    generatedAt: opts.generatedAt ?? new Date().toISOString(),
    digest: digest.digest('hex'),
    total: items.length,
    parts: parts.map(({ buffer: _b, ...meta }) => meta),
  };
  return { index, parts: parts.map((p) => ({ file: p.file, buffer: p.buffer })) };
}

/**
 * 解析并校验索引。文件名只认 part-NN.json.gz（不能借索引让客户端去拉别的路径），
 * 各片条数之和必须等于 total。
 */
export function parseCatalogIndex(raw, expectedKind) {
  let obj;
  try { obj = typeof raw === 'string' ? JSON.parse(raw) : JSON.parse(Buffer.from(raw).toString('utf8')); } catch {
    throw new CatalogShardError('BAD_INDEX', '分片索引不是有效的 JSON');
  }
  if (!obj || obj.schemaVersion !== CATALOG_INDEX_SCHEMA) throw new CatalogShardError('BAD_INDEX', `分片索引版本不认识：${obj?.schemaVersion}`);
  if (obj.kind !== expectedKind) throw new CatalogShardError('BAD_INDEX', `分片索引 kind 不匹配：期望 ${expectedKind}，实际 ${obj.kind}`);
  if (!Array.isArray(obj.parts) || !obj.parts.length) throw new CatalogShardError('BAD_INDEX', '分片索引没有分片');
  const seen = new Set();
  let sum = 0;
  const parts = obj.parts.map((p) => {
    const file = String(p?.file || '');
    if (!CATALOG_PART_FILE_RE.test(file) || seen.has(file)) throw new CatalogShardError('BAD_INDEX', `分片文件名不合法：${file}`);
    seen.add(file);
    const count = Number(p.count);
    const bytes = Number(p.bytes);
    if (!Number.isInteger(count) || count < 0 || !Number.isInteger(bytes) || bytes <= 0 || bytes > CATALOG_PART_MAX_BYTES || !/^[0-9a-f]{64}$/.test(String(p.sha256))) {
      throw new CatalogShardError('BAD_INDEX', `分片信息不完整：${file}`);
    }
    if (file !== catalogPartFileName(p.sha256)) throw new CatalogShardError('BAD_INDEX', `分片文件名与内容摘要不符：${file}`);
    sum += count;
    return { file, count, bytes, sha256: String(p.sha256) };
  });
  const total = Number(obj.total);
  if (!Number.isInteger(total) || total !== sum) throw new CatalogShardError('BAD_INDEX', `分片条数之和 ${sum} 与总数 ${obj.total} 不符`);
  return {
    schemaVersion: CATALOG_INDEX_SCHEMA,
    kind: expectedKind,
    sourceSchemaVersion: Number(obj.sourceSchemaVersion) || 1,
    generatedAt: typeof obj.generatedAt === 'string' ? obj.generatedAt : '',
    digest: typeof obj.digest === 'string' ? obj.digest : '',
    total,
    parts,
  };
}

/** gz 文件本身对不对得上索引（大小 + sha256） */
export function partMatchesIndex(buf, part) {
  return buf.length === part.bytes && sha256(buf) === part.sha256;
}

/** 核对并解开一片，返回这一片的 items */
export function decodeCatalogPart(buf, part, expectedKind) {
  if (!partMatchesIndex(buf, part)) throw new CatalogShardError('SHA_MISMATCH', `分片 ${part.file} 校验不符`);
  let obj;
  try { obj = JSON.parse(gunzipSync(buf, { maxOutputLength: CATALOG_PART_MAX_RAW_BYTES }).toString('utf8')); } catch {
    throw new CatalogShardError('BAD_PART', `分片 ${part.file} 解不开（或解压后超过 ${CATALOG_PART_MAX_RAW_BYTES} 字节）`);
  }
  if (obj?.kind !== expectedKind || !Array.isArray(obj.items) || obj.items.length !== part.count) {
    throw new CatalogShardError('BAD_PART', `分片 ${part.file} 内容与索引不符`);
  }
  return obj.items;
}

/** 各片 items（按索引顺序）拼回老格式 {schemaVersion, kind, items}，交给 parseCatalog */
export function assembleCatalog(index, itemsPerPart) {
  const items = [];
  for (const part of itemsPerPart) for (const it of part) items.push(it);
  if (items.length !== index.total) throw new CatalogShardError('BAD_PART', `拼回的条数 ${items.length} 与总数 ${index.total} 不符`);
  return { schemaVersion: index.sourceSchemaVersion, kind: index.kind, items };
}

/** 整份目录文件 → 分片目录：…/catalog.json → …/catalog/ */
export function catalogShardDirOf(catalogPath) {
  return join(dirname(catalogPath), basename(catalogPath).replace(/\.json$/i, ''));
}

/**
 * 写分片目录（生成脚本用）：先写各片再写索引，最后删掉旧的、这次没用到的分片文件。
 * 内容没变（digest 相同、已有分片都还对得上旧索引）就一个字节都不动 —— gzip 的字节会随 zlib 版本 / CPU 不同而变，
 * 不按内容判断的话换台机器重新生成就会多出一次无意义的提交。
 * @returns {{ dir: string, index: CatalogIndex, changed: boolean, maxPartBytes: number }}
 */
export function writeCatalogShardsSync(catalog, catalogPath, opts = {}) {
  const dir = catalogShardDirOf(catalogPath);
  const indexPath = join(dir, 'index.json');
  const kind = String(catalog?.kind || '');
  const built = buildCatalogParts(catalog, opts);
  let prev = null;
  try { prev = parseCatalogIndex(readFileSync(indexPath, 'utf8'), kind); } catch { prev = null; }
  const unchanged = !!prev && prev.digest === built.index.digest && prev.total === built.index.total
    && prev.parts.every((p) => existsSync(join(dir, p.file)) && partMatchesIndex(readFileSync(join(dir, p.file)), p));
  const index = unchanged ? prev : built.index;
  mkdirSync(dir, { recursive: true });
  if (!unchanged) {
    for (const p of built.parts) writeFileSync(join(dir, p.file), p.buffer);
    writeFileSync(indexPath, JSON.stringify(built.index, null, 2) + '\n', 'utf8');
  }
  const keep = new Set(index.parts.map((p) => p.file));
  for (const name of readdirSync(dir)) {
    if (PART_FILE_ANY_RE.test(name) && !keep.has(name)) rmSync(join(dir, name), { force: true });
  }
  return { dir, index, changed: !unchanged, maxPartBytes: Math.max(...index.parts.map((p) => p.bytes)) };
}

/**
 * 检查已提交的分片目录（技能仓库的守卫 / CI 用）：索引格式、每片 ≤ 上限、sha256 与大小对得上、
 * 解开后条目与整份目录一一对应（同顺序同内容）。返回问题列表，空 = 通过。
 */
export function checkCatalogShardsSync(catalogPath, opts = {}) {
  const max = opts.maxPartBytes ?? CATALOG_PART_MAX_BYTES;
  const problems = [];
  let catalog;
  try { catalog = JSON.parse(readFileSync(catalogPath, 'utf8')); } catch (e) {
    return [`读不了 ${catalogPath}：${e?.message || e}`];
  }
  const dir = catalogShardDirOf(catalogPath);
  let index;
  try { index = parseCatalogIndex(readFileSync(join(dir, 'index.json'), 'utf8'), String(catalog?.kind || '')); } catch (e) {
    return [`${join(dir, 'index.json')}：${e?.message || e}`];
  }
  const all = [];
  for (const part of index.parts) {
    const file = join(dir, part.file);
    if (!existsSync(file)) { problems.push(`缺少分片 ${part.file}`); continue; }
    const buf = readFileSync(file);
    if (buf.length > max) problems.push(`分片 ${part.file} ${buf.length} 字节，超过上限 ${max}`);
    try { all.push(...decodeCatalogPart(buf, part, index.kind)); } catch (e) { problems.push(e?.message || String(e)); }
  }
  for (const name of readdirSync(dir)) {
    if (PART_FILE_ANY_RE.test(name) && !index.parts.some((p) => p.file === name)) problems.push(`多余的分片 ${name}（索引里没有）`);
  }
  const items = Array.isArray(catalog?.items) ? catalog.items : [];
  if (!problems.length) {
    if (all.length !== items.length) problems.push(`分片共 ${all.length} 项，整份目录 ${items.length} 项`);
    else {
      const i = items.findIndex((it, k) => JSON.stringify(it) !== JSON.stringify(all[k]));
      if (i >= 0) problems.push(`分片第 ${i + 1} 项（${all[i]?.id}）与整份目录不一致，分片没有随目录重新生成`);
    }
  }
  return problems;
}

// ── 命令行（本仓库专用，qiye-app 那份没有） ──
import { fileURLToPath } from 'node:url';

const REPO = join(dirname(fileURLToPath(import.meta.url)), '..');
const CATALOGS = ['catalog.json', 'role-catalog.json'];

function main() {
  const cmd = process.argv[2];
  if (cmd !== 'build' && cmd !== 'check') {
    console.error('用法：node scripts/catalog-parts.mjs build | check');
    process.exit(2);
  }
  let bad = 0;
  for (const name of CATALOGS) {
    const file = join(REPO, name);
    if (!existsSync(file)) continue;
    if (cmd === 'build') {
      const r = writeCatalogShardsSync(JSON.parse(readFileSync(file, 'utf8')), file);
      console.log(`${name} → ${basename(r.dir)}/：${r.index.parts.length} 片，最大 ${r.maxPartBytes} 字节${r.changed ? '' : '（内容未变，未重写）'}`);
    } else {
      const problems = checkCatalogShardsSync(file);
      if (problems.length) {
        bad += problems.length;
        for (const p of problems) console.error(`✗ ${name}：${p}`);
        console.error(`  修法：node scripts/catalog-parts.mjs build，再把 ${basename(catalogShardDirOf(file))}/ 一起提交`);
      } else {
        console.log(`✓ ${name} 分片目录通过检查`);
      }
    }
  }
  if (bad) process.exit(1);
}

main();
