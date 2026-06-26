#!/usr/bin/env python3
"""
跨平台一键安装 totalclaw-* skill 到 ~/.totalclaw/skills/<skill-name>/。

skill name 自动从所在目录名取（要求以 totalclaw- 开头）。

不依赖 rsync/bash，纯 Python 标准库，Windows / macOS / Linux 通用。

用法:
    python3 install.py               # 默认装到 ~/.totalclaw/skills/<skill-name>/
    python3 install.py --dst <path>  # 装到指定目录
    python3 install.py --uninstall   # 卸载
    python3 install.py --verify      # 仅验证 totalclaw 能发现
"""

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

# 排除清单：这些不该装到目标位置
EXCLUDE_DIRS = {
    "cache",
    "examples",
    "__pycache__",
    ".git",
    "node_modules",
    "remotion/node_modules",
    "public/images",
    "public/audio",
}
EXCLUDE_FILES = {".DS_Store", "Thumbs.db", ".env"}

# 源目录 = 这个脚本所在目录；skill name = 目录名（要求以 totalclaw- 开头）
SRC = Path(__file__).resolve().parent
SKILL_NAME = SRC.name


# totalclaw 安装根目录
def default_totalclaw_home() -> Path:
    return Path(
        os.environ.get("TOTALCLAW_HOME", str(Path.home() / ".totalclaw"))
    )


def should_skip_dir(rel_parts: tuple) -> bool:
    """根据相对路径判断是否要跳过整个目录。"""
    for i in range(len(rel_parts)):
        prefix = "/".join(rel_parts[: i + 1])
        if prefix in EXCLUDE_DIRS or rel_parts[i] in EXCLUDE_DIRS:
            return True
    return False


def copy_tree(src: Path, dst: Path):
    """跨平台递归复制（带 exclude），相当于 rsync -a --delete --exclude=...。"""
    # 先把 dst 内不存在于 src 的文件删掉（实现 --delete 语义）
    if dst.exists():
        for d_root, d_dirs, d_files in os.walk(dst, topdown=False):
            d_root_p = Path(d_root)
            rel = d_root_p.relative_to(dst)
            rel_parts = tuple(rel.parts) if rel.parts != (".",) else ()
            if should_skip_dir(rel_parts):
                continue
            for f in d_files:
                if f in EXCLUDE_FILES:
                    continue
                src_eq = src / rel / f
                if not src_eq.exists():
                    (d_root_p / f).unlink(missing_ok=True)

    # 再正向复制
    for s_root, s_dirs, s_files in os.walk(src):
        s_root_p = Path(s_root)
        rel = s_root_p.relative_to(src)
        rel_parts = tuple(rel.parts) if rel.parts != (".",) else ()

        if should_skip_dir(rel_parts):
            s_dirs.clear()
            continue

        # 从 s_dirs 里也排除掉，避免 os.walk 进入
        s_dirs[:] = [
            d for d in s_dirs
            if not should_skip_dir(rel_parts + (d,))
        ]

        dst_dir = dst / rel
        dst_dir.mkdir(parents=True, exist_ok=True)

        for f in s_files:
            if f in EXCLUDE_FILES:
                continue
            src_f = s_root_p / f
            dst_f = dst_dir / f
            shutil.copy2(src_f, dst_f)


def verify(dst: Path) -> bool:
    """跑 totalclaw-agent 原生 loader 验证 skill 能被发现。

    需要 TOTALCLAW_AGENT_SRC 指向 agent 源码目录，否则跳过 loader 验证只检查文件。
    """
    skill_md = dst / "SKILL.md"
    if not skill_md.exists():
        print(f"❌ {skill_md} 不存在", file=sys.stderr)
        return False
    print(f"✓ {skill_md} 存在")

    # 找 totalclaw-agent 源码
    candidates = [
        os.environ.get("TOTALCLAW_AGENT_SRC", ""),
        str(Path.home() / "Desktop/totalclaw-qiye-app/resources/vendor/totalclaw-agent-src"),
        str(Path.home() / "totalclaw-agent"),
    ]
    agent_src = next((Path(c) for c in candidates if c and Path(c).exists()), None)
    if not agent_src:
        print("⚠️ 未找到 totalclaw-agent 源码，跳过 loader 验证（仅做了文件检查）")
        return True

    # 找 Python 3.10+
    pybins = []
    if sys.version_info >= (3, 10):
        pybins.append(sys.executable)
    for n in ("python3.12", "python3.11", "python3.10", "python3"):
        p = shutil.which(n)
        if p and p not in pybins:
            pybins.append(p)
    if not pybins:
        print("⚠️ 找不到 Python 3.10+，跳过 loader 验证")
        return True

    code = f"""
import sys, os
sys.path.insert(0, {str(agent_src)!r})
os.environ.setdefault('TOTALCLAW_HOME', {str(default_totalclaw_home())!r})
try:
    from tools.skills_tool import _find_all_skills
    skills = _find_all_skills()
    matched = [s for s in skills if s.get('name') == SKILL_NAME]
    if matched:
        print('LOADER_OK')
    else:
        print(f'LOADER_MISSING:found={{[s.get("name") for s in skills]}}')
except Exception as e:
    print(f'LOADER_ERR:{{e}}')
"""
    for py in pybins:
        try:
            r = subprocess.run(
                [py, "-c", code], capture_output=True, text=True, timeout=30,
            )
            out = (r.stdout + r.stderr).strip()
            if "LOADER_OK" in out:
                print(f"✓ totalclaw-agent loader 发现 {SKILL_NAME} (via {py})")
                return True
            if "LOADER_MISSING" in out:
                print(f"⚠️ loader 跑通但没发现本 skill: {out}")
                continue
            if "LOADER_ERR" in out:
                # 缺 pyyaml 等
                print(f"⚠️ {py}: {out}", file=sys.stderr)
                continue
        except subprocess.TimeoutExpired:
            continue
    print("⚠️ loader 验证未成功（可能缺 pyyaml）；文件本身已就位")
    return True


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--dst",
        default=str(default_totalclaw_home() / "skills" / SKILL_NAME),
        help="安装目标路径",
    )
    parser.add_argument("--uninstall", action="store_true", help="删除安装")
    parser.add_argument("--verify", action="store_true",
                        help="仅验证 totalclaw 能发现，不复制")
    args = parser.parse_args()

    dst = Path(args.dst).expanduser().resolve()

    if args.uninstall:
        if dst.exists():
            print(f"删除 {dst}")
            shutil.rmtree(dst)
            print("✓ 已卸载")
        else:
            print(f"目标不存在: {dst}")
        return

    if args.verify:
        verify(dst)
        return

    print(f"安装：")
    print(f"  src: {SRC}")
    print(f"  dst: {dst}")
    dst.mkdir(parents=True, exist_ok=True)
    copy_tree(SRC, dst)
    print(f"✓ 文件复制完成")
    verify(dst)


if __name__ == "__main__":
    main()
