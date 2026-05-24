#!/usr/bin/env python3
"""
Copy claw-skills/workspace -> totalclaw-skills (by category),
translate YAML frontmatter `description` to zh-CN, generate README.md.
"""
from __future__ import annotations

import json
import re
import shutil
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from threading import Lock

try:
    from deep_translator import GoogleTranslator
except ImportError:
    print("Run: .venv/bin/pip install deep-translator", file=sys.stderr)
    sys.exit(1)

ROOT = Path(__file__).resolve().parents[1]
SRC = Path(__file__).resolve().parents[2] / "claw-skills" / "workspace"
DST = ROOT
CACHE_FILE = ROOT / "scripts" / ".translation_cache.json"
PROGRESS_FILE = ROOT / "scripts" / ".build_progress.json"

CATEGORY_ZH: dict[str, str] = {
    "admin": "行政、前台、后勤",
    "admin-finance": "行政 / 财务",
    "ai-ml": "机器学习、深度学习、NLP",
    "algorithm": "算法 / AI",
    "backend": "后端 / 全栈",
    "business": "商业",
    "consulting": "咨询、顾问",
    "copywriting": "文案",
    "customer-service": "客服",
    "data": "数据分析师、BI、ETL",
    "design": "设计师",
    "devops": "DevOps / 运维",
    "education": "培训、教育",
    "engineering": "研发 / 工程",
    "frontend": "前端",
    "hardware": "硬件工程师、嵌入式",
    "healthcare": "医疗、制药",
    "hr": "人力资源",
    "investment": "投资、融资",
    "legal": "法务",
    "manufacturing": "生产管理、制造",
    "marketing-sales": "市场 / 销售",
    "network": "网络工程师、通信",
    "operations": "运营",
    "other": "未分类",
    "patent": "专利",
    "personal-productivity": "个人效率",
    "presentation": "演示文稿",
    "product": "产品经理",
    "public-relations": "公关、媒体",
    "quality": "测试工程师、QA",
    "research": "研究",
    "security": "安全",
    "semiconductor": "芯片设计、IC半导体",
    "supply-chain": "采购、物流、供应链",
    "trademark": "商标、品牌",
    "translation": "翻译",
}

# Files that may contain YAML frontmatter with description
DESC_FILE_NAMES = {"SKILL.md", "skill.md", "AGENTS.md", "agents.md"}

FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.DOTALL)
DESC_LINE_RE = re.compile(r"^description:\s*(.*)$", re.MULTILINE)
HAS_CJK_RE = re.compile(r"[\u4e00-\u9fff]")

cache_lock = Lock()
translate_lock = Lock()  # GoogleTranslator is not thread-safe
translator = GoogleTranslator(source="auto", target="zh-CN")


def load_cache() -> dict[str, str]:
    if CACHE_FILE.exists():
        return json.loads(CACHE_FILE.read_text(encoding="utf-8"))
    return {}


def save_cache(cache: dict[str, str]) -> None:
    CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)
    CACHE_FILE.write_text(json.dumps(cache, ensure_ascii=False, indent=0), encoding="utf-8")


def parse_description_block(fm: str) -> tuple[str | None, int, int]:
    """Return (description text, start offset in fm, end offset in fm) or (None,0,0)."""
    lines = fm.splitlines(keepends=True)
    i = 0
    while i < len(lines):
        m = re.match(r"^description:\s*(.*)$", lines[i])
        if not m:
            i += 1
            continue
        rest = m.group(1).rstrip("\n")
        start = sum(len(lines[j]) for j in range(i))
        if rest in (">", "|", ">-", "|-"):
            block = []
            i += 1
            while i < len(lines):
                if lines[i].startswith(" ") or lines[i].startswith("\t"):
                    block.append(lines[i].lstrip())
                    i += 1
                elif lines[i].strip() == "" and i + 1 < len(lines) and (
                    lines[i + 1].startswith(" ") or lines[i + 1].startswith("\t")
                ):
                    block.append("")
                    i += 1
                else:
                    break
            text = "".join(block).strip()
            end = sum(len(lines[j]) for j in range(i))
            return text, start, end
        if rest.startswith('"') and rest.endswith('"') and len(rest) >= 2:
            text = rest[1:-1].replace('\\"', '"')
        elif rest.startswith("'") and rest.endswith("'") and len(rest) >= 2:
            text = rest[1:-1]
        else:
            text = rest
        end = start + len(lines[i])
        return text.strip(), start, end
    return None, 0, 0


def format_description_yaml(text: str) -> str:
    """Emit description line(s) for frontmatter."""
    text = text.replace("\r\n", "\n").strip()
    if not text:
        return "description: \"\"\n"
    if "\n" in text or len(text) > 120:
        lines = text.split("\n")
        out = "description: |\n"
        for line in lines:
            out += f"  {line}\n"
        return out
    if any(c in text for c in '":#[]{}&*!|>@%`'):
        escaped = text.replace("\\", "\\\\").replace('"', '\\"')
        return f'description: "{escaped}"\n'
    return f"description: {text}\n"


def translate_text(text: str, cache: dict[str, str], *, force: bool = False) -> str:
    text = text.strip()
    if not text:
        return text
    if (
        not force
        and HAS_CJK_RE.search(text)
        and len(HAS_CJK_RE.findall(text)) > max(3, len(text) // 8)
    ):
        return text
    with cache_lock:
        if text in cache and not force:
            return cache[text]
    # Chunk long text
    if len(text) <= 4500:
        chunks = [text]
    else:
        chunks = []
        buf = ""
        for part in re.split(r"(?<=[.!?。！？])\s+", text):
            if len(buf) + len(part) < 4000:
                buf = (buf + " " + part).strip()
            else:
                if buf:
                    chunks.append(buf)
                buf = part
        if buf:
            chunks.append(buf)
    translated_parts = []
    with translate_lock:
        for chunk in chunks:
            for attempt in range(4):
                try:
                    part = translator.translate(chunk)
                    if part:
                        translated_parts.append(part)
                        break
                except Exception:
                    time.sleep(1.5 * (attempt + 1))
            else:
                translated_parts.append(chunk)
            time.sleep(0.12)
    result = " ".join(translated_parts).strip() if translated_parts else text
    with cache_lock:
        cache[text] = result
    return result


def replace_description_in_frontmatter(fm: str, new_desc: str) -> str:
    desc, start, end = parse_description_block(fm)
    if desc is None:
        return "description: |\n  " + new_desc.replace("\n", "\n  ") + "\n" + fm
    new_block = format_description_yaml(new_desc)
    return fm[:start] + new_block + fm[end:]


def process_file(
    path: Path, cache: dict[str, str], dry_run: bool = False, *, force: bool = False
) -> bool:
    raw = path.read_text(encoding="utf-8", errors="replace")
    m = FRONTMATTER_RE.match(raw)
    if not m:
        return False
    fm = m.group(1)
    desc, _, _ = parse_description_block(fm)
    if desc is None:
        return False
    zh = translate_text(desc, cache, force=force)
    if zh == desc:
        return False
    new_fm = replace_description_in_frontmatter(fm, zh)
    new_raw = raw[: m.start(1)] + new_fm + raw[m.end(1) :]
    if not dry_run:
        path.write_text(new_raw, encoding="utf-8")
    return True


def sync_workspace(*, incremental: bool = False) -> int:
    """Copy skills from claw-skills/workspace. Returns number of dirs copied."""
    if not SRC.is_dir():
        raise SystemExit(f"Source not found: {SRC}")
    copied = 0
    for cat in sorted(SRC.iterdir()):
        if not cat.is_dir() or cat.name.startswith("."):
            continue
        dest_cat = DST / cat.name
        dest_cat.mkdir(parents=True, exist_ok=True)
        for skill in cat.iterdir():
            if not skill.is_dir() or skill.name.startswith("."):
                continue
            dest_skill = dest_cat / skill.name
            if incremental and dest_skill.exists():
                continue
            if dest_skill.exists():
                shutil.rmtree(dest_skill)
            shutil.copytree(
                skill,
                dest_skill,
                ignore=shutil.ignore_patterns(".DS_Store", "__pycache__", ".git"),
            )
            copied += 1
    return copied


def collect_skills() -> list[tuple[str, str, str, str]]:
    """category, skill_dir, name, description_zh"""
    rows = []
    for cat_dir in sorted(DST.iterdir()):
        if not cat_dir.is_dir() or cat_dir.name in ("scripts", ".venv", ".git"):
            continue
        cat = cat_dir.name
        for skill_dir in sorted(cat_dir.iterdir()):
            if not skill_dir.is_dir():
                continue
            skill_md = skill_dir / "SKILL.md"
            if not skill_md.exists():
                continue
            raw = skill_md.read_text(encoding="utf-8", errors="replace")
            m = FRONTMATTER_RE.match(raw)
            name = skill_dir.name
            desc = ""
            if m:
                d, _, _ = parse_description_block(m.group(1))
                desc = d or ""
                nm = re.search(r"^name:\s*(.+)$", m.group(1), re.MULTILINE)
                if nm:
                    name = nm.group(1).strip().strip('"').strip("'")
            rows.append((cat, skill_dir.name, name, desc))
    return rows


def write_readme(rows: list[tuple[str, str, str, str]]) -> None:
    by_cat: dict[str, list[tuple[str, str, str]]] = {}
    for cat, slug, name, desc in rows:
        by_cat.setdefault(cat, []).append((slug, name, desc))

    lines = [
        "# TotalClaw Skills 技能库",
        "",
        f"> 由 [claw-skills/workspace](../claw-skills/workspace) 按职业分类同步，"
        f"`description` 已译为简体中文。生成时间：{datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}。",
        "",
        f"**技能总数：{len(rows)}** · **分类数：{len(by_cat)}**",
        "",
        "## 开源协议",
        "",
        "本仓库采用 [Apache License 2.0](LICENSE)，与上游 [claw-skills](../claw-skills) 项目一致。",
        "",
        "各 skill 目录可能包含来自原作者的独立许可文件（如 `LICENSE`、`LICENSE.txt`），"
        "使用时请同时遵守对应上游许可；若与仓库根目录协议冲突，以各 skill 自带许可为准。",
        "",
        "## 目录",
        "",
    ]
    for cat in sorted(by_cat.keys()):
        zh = CATEGORY_ZH.get(cat, cat)
        lines.append(f"- [{zh}（{cat}）](#{cat}) — {len(by_cat[cat])} 个")
    lines.append("")
    lines.append("---")
    lines.append("")

    for cat in sorted(by_cat.keys()):
        zh = CATEGORY_ZH.get(cat, cat)
        skills = by_cat[cat]
        lines.append(f"## {cat}")
        lines.append("")
        lines.append(f"**{zh}** · 共 {len(skills)} 个技能")
        lines.append("")
        lines.append("| 目录 | 名称 | 简介（中文） |")
        lines.append("|------|------|--------------|")
        for slug, name, desc in skills:
            desc_cell = (desc or "—").replace("|", "\\|").replace("\n", " ")
            if len(desc_cell) > 200:
                desc_cell = desc_cell[:197] + "…"
            lines.append(f"| `{slug}` | {name} | {desc_cell} |")
        lines.append("")

    (DST / "README.md").write_text("\n".join(lines), encoding="utf-8")


def find_desc_files() -> list[Path]:
    """Only skill-root SKILL.md (and skill.md) — avoid nested README/AGENTS noise."""
    files = []
    for cat_dir in sorted(DST.iterdir()):
        if not cat_dir.is_dir() or cat_dir.name in ("scripts", ".venv", ".git"):
            continue
        for skill_dir in sorted(cat_dir.iterdir()):
            if not skill_dir.is_dir() or skill_dir.name.startswith("."):
                continue
            for name in ("SKILL.md", "skill.md"):
                p = skill_dir / name
                if p.is_file():
                    files.append(p)
                    break
    return files


def main() -> None:
    import argparse

    ap = argparse.ArgumentParser()
    ap.add_argument("--skip-sync", action="store_true", help="Skip copy from claw-skills")
    ap.add_argument(
        "--incremental",
        action="store_true",
        help="Only copy skills not yet present in totalclaw-skills",
    )
    ap.add_argument("--readme-only", action="store_true", help="Only regenerate README.md")
    ap.add_argument(
        "--reapply",
        action="store_true",
        help="Re-sync from source, fix cache, re-apply all translations",
    )
    ap.add_argument("--skip-translate", action="store_true", help="Only sync + README")
    ap.add_argument("--workers", type=int, default=4, help="Parallel file IO (translation is serialized)")
    ap.add_argument("--limit", type=int, default=0, help="Max files to translate (0=all)")
    args = ap.parse_args()

    if args.readme_only:
        rows = collect_skills()
        write_readme(rows)
        print(f"README.md written ({len(rows)} skills).")
        return

    if args.reapply:
        print("Re-sync from claw-skills/workspace …")
        sync_workspace()
        cache = load_cache()
        tor_marker = "Tor SOCKS5"
        fixed = 0
        for key in list(cache.keys()):
            val = cache.get(key) or ""
            if tor_marker in val and "tor" not in key.lower() and ".onion" not in key.lower():
                cache.pop(key, None)
                translate_text(key, cache, force=True)
                fixed += 1
        if fixed:
            print(f"Fixed {fixed} corrupted cache entries.")
            save_cache(cache)
        files = find_desc_files()
        updated = sum(1 for fp in files if process_file(fp, cache))
        save_cache(cache)
        rows = collect_skills()
        write_readme(rows)
        print(f"Reapply done: {updated}/{len(files)} files, README ({len(rows)} skills).")
        return

    if not args.skip_sync:
        label = "Incremental sync" if args.incremental else "Syncing workspace"
        print(f"{label} -> totalclaw-skills ...")
        n = sync_workspace(incremental=args.incremental)
        print(f"Sync done ({n} skill dirs copied).")

    cache = load_cache()
    files = find_desc_files()
    print(f"Found {len(files)} files with frontmatter description")

    if not args.skip_translate:
        to_process = files[: args.limit] if args.limit else files

        # Phase 1: collect unique descriptions, translate once each
        unique: dict[str, None] = {}
        file_descs: list[tuple[Path, str]] = []
        for fp in to_process:
            raw = fp.read_text(encoding="utf-8", errors="replace")
            m = FRONTMATTER_RE.match(raw)
            if not m:
                continue
            desc, _, _ = parse_description_block(m.group(1))
            if desc:
                unique.setdefault(desc.strip(), None)
                file_descs.append((fp, desc.strip()))

        print(f"Translating {len(unique)} unique descriptions …")
        for i, text in enumerate(unique.keys(), 1):
            if text in cache:
                continue
            translate_text(text, cache)
            if i % 50 == 0:
                save_cache(cache)
                print(f"  cache {i}/{len(unique)}")
        save_cache(cache)

        # Phase 2: apply cached translations to files
        updated = 0
        for fp, _ in file_descs:
            if process_file(fp, cache):
                updated += 1
        save_cache(cache)
        print(f"Translation done: {updated}/{len(file_descs)} files updated.")

    rows = collect_skills()
    write_readme(rows)
    print(f"README.md written ({len(rows)} skills).")
    PROGRESS_FILE.write_text(
        json.dumps(
            {
                "finished_at": datetime.now(timezone.utc).isoformat(),
                "skill_count": len(rows),
                "cache_entries": len(cache),
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
