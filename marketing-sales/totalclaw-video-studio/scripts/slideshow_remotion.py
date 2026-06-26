#!/usr/bin/env python3
"""
Remotion 版幻灯片渲染：真正的动态合成 / 抖音爆款级视效。

输入 JSON spec → 拷图片+bgm 到 remotion/public/ → npx remotion render → 输出 mp4

JSON spec 示例（spec.json）:
{
  "slides": [
    {"src": "/abs/path/img1.jpg", "durationSec": 3.2, "zoom": "in"},
    {"src": "/abs/path/img2.jpg", "durationSec": 3.2, "zoom": "out"}
  ],
  "captions": [
    {"startSec": 0.3, "endSec": 3.0, "text": "钩子", "style": "hook"},
    {"startSec": 3.5, "endSec": 6.3, "text": "下午茶 ¥88", "highlight": "¥88"},
    {"startSec": 15.9, "endSec": 19.4, "text": "📍 店名｜地址", "style": "cta"}
  ],
  "bgmSrc": "/abs/path/bgm.mp3",
  "width": 1080,
  "height": 1920
}

用法:
    python3 slideshow_remotion.py --spec spec.json --output final.mp4

依赖检查:
    需要 node + npm + remotion/ 目录已经 npm install 过
    首次跑 `cd <SKILL_DIR>/remotion && npm install`
"""

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib import skill_root

REMOTION_DIR = skill_root() / "remotion"
PUBLIC_DIR = REMOTION_DIR / "public"


def check_remotion() -> bool:
    if not REMOTION_DIR.exists():
        print(f"❌ remotion 目录不存在: {REMOTION_DIR}", file=sys.stderr)
        return False
    if not (REMOTION_DIR / "node_modules").exists():
        print(f"❌ remotion 依赖未装。先跑：", file=sys.stderr)
        print(f"   cd {REMOTION_DIR} && npm install", file=sys.stderr)
        return False
    if not shutil.which("npx"):
        print(f"❌ npx 不可用。先装 node.js", file=sys.stderr)
        return False
    return True


def stage_assets(spec: dict, work_dir: Path) -> dict:
    """把 spec 里所有绝对路径资源复制到 remotion/public/，改成相对路径。"""
    PUBLIC_DIR.mkdir(parents=True, exist_ok=True)
    (PUBLIC_DIR / "images").mkdir(exist_ok=True)
    (PUBLIC_DIR / "audio").mkdir(exist_ok=True)

    def _resolve(src_str: str) -> Path:
        """src 可能是绝对路径，或 remotion/public/ 下的相对路径。"""
        p = Path(src_str)
        if p.is_absolute() and p.exists():
            return p
        # 已经在 public/ 下？直接当 staticFile 路径用
        in_pub = PUBLIC_DIR / src_str
        if in_pub.exists():
            return in_pub
        # 当前目录或工作目录的相对路径
        if p.exists():
            return p.resolve()
        raise FileNotFoundError(f"找不到资源: {src_str}")

    new_spec = dict(spec)
    slides = []
    for i, s in enumerate(spec.get("slides", [])):
        src = _resolve(s["src"])
        # 如果 src 已经在 public/ 下，直接用其相对路径，不复制
        try:
            rel = src.relative_to(PUBLIC_DIR)
            new_src = str(rel)
        except ValueError:
            dst = PUBLIC_DIR / "images" / f"slide_{i:03d}{src.suffix}"
            shutil.copy(src, dst)
            new_src = f"images/slide_{i:03d}{src.suffix}"
        slides.append({**s, "src": new_src})
    new_spec["slides"] = slides

    bgm = spec.get("bgmSrc")
    if bgm:
        bgm_p = _resolve(bgm)
        try:
            rel = bgm_p.relative_to(PUBLIC_DIR)
            new_spec["bgmSrc"] = str(rel)
        except ValueError:
            dst = PUBLIC_DIR / "audio" / f"bgm{bgm_p.suffix}"
            shutil.copy(bgm_p, dst)
            new_spec["bgmSrc"] = f"audio/bgm{bgm_p.suffix}"

    # 自动算总时长（如未给）
    if "totalDurationSec" not in new_spec:
        total = sum(s.get("durationSec", 3.0) for s in slides)
        new_spec["totalDurationSec"] = total

    new_spec.setdefault("width", 1080)
    new_spec.setdefault("height", 1920)

    # 写到 remotion/ 下方便 debug
    props_file = work_dir / "props.json"
    props_file.write_text(json.dumps(new_spec, ensure_ascii=False, indent=2))
    return new_spec, props_file


def render(props_file: Path, output: Path):
    output.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        "npx", "remotion", "render",
        "src/index.ts", "SlideshowVideo",
        str(output.resolve()),
        f"--props={props_file.resolve()}",
    ]
    print(f"[i] cd {REMOTION_DIR} && {' '.join(cmd)}", file=sys.stderr)
    r = subprocess.run(cmd, cwd=str(REMOTION_DIR))
    if r.returncode != 0:
        raise RuntimeError(f"Remotion render 失败：返回码 {r.returncode}")


def snap_to_beat(spec: dict, bpm: float, beats_per_cut: int = 4) -> dict:
    """把每张图的 durationSec 对齐到最近的 BGM 节拍倍数。

    chill 90BPM × 4拍/切 = 2.67s/图
    upbeat 110BPM × 4拍/切 = 2.18s/图
    energetic 128BPM × 4拍/切 = 1.88s/图

    同时把 captions 的 startSec/endSec 也按比例 rescale。
    """
    if not bpm or bpm <= 0:
        return spec

    beat_sec = 60.0 / bpm
    cut_sec = beat_sec * beats_per_cut
    print(f"[i] 卡点 BPM={bpm}, 每切={cut_sec:.3f}s ({beats_per_cut} 拍)", file=sys.stderr)

    new_spec = dict(spec)
    slides = []
    total_old = 0.0
    total_new = 0.0
    breakpoints_old = [0.0]
    breakpoints_new = [0.0]

    for s in spec.get("slides", []):
        old_dur = float(s.get("durationSec", 3.0))
        n_cuts = max(1, round(old_dur / cut_sec))
        new_dur = n_cuts * cut_sec
        slides.append({**s, "durationSec": round(new_dur, 4)})
        total_old += old_dur
        total_new += new_dur
        breakpoints_old.append(total_old)
        breakpoints_new.append(total_new)
    new_spec["slides"] = slides
    new_spec["totalDurationSec"] = round(total_new, 4)

    # 用分段线性映射把 captions / priceTags 时间轴重新对齐
    def remap(t: float) -> float:
        for i in range(len(breakpoints_old) - 1):
            if t >= breakpoints_old[i] and t <= breakpoints_old[i + 1]:
                local = (t - breakpoints_old[i]) / max(0.001, breakpoints_old[i + 1] - breakpoints_old[i])
                return breakpoints_new[i] + local * (breakpoints_new[i + 1] - breakpoints_new[i])
        return t * total_new / max(0.001, total_old)

    new_spec["captions"] = [
        {**c, "startSec": round(remap(c["startSec"]), 3),
         "endSec": round(remap(c["endSec"]), 3)}
        for c in spec.get("captions", [])
    ]
    if "priceTags" in spec:
        new_spec["priceTags"] = [
            {**p, "startSec": round(remap(p["startSec"]), 3),
             "endSec": round(remap(p["endSec"]), 3)}
            for p in spec.get("priceTags", [])
        ]

    return new_spec


# 各 mood 默认 BPM
MOOD_BPM = {
    "chill": 90, "lofi": 90, "emotional": 75, "corporate": 90,
    "upbeat": 110, "energetic": 128, "dramatic": 100,
}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--spec", required=True, help="JSON 规格文件")
    parser.add_argument("--output", required=True, help="输出 mp4 路径")
    parser.add_argument("--work-dir", default="",
                        help="中间产物目录（默认 output 同目录）")
    parser.add_argument("--beat-snap", action="store_true",
                        help="把图片切换点贴 BGM 节拍上（CapCut 同款）")
    parser.add_argument("--bpm", type=float, default=0,
                        help="BGM BPM；不填则按 mood 推断；mood 也不在则不卡点")
    parser.add_argument("--mood", default="chill",
                        help="BGM mood，用于推断默认 BPM")
    parser.add_argument("--beats-per-cut", type=int, default=4,
                        help="每多少拍切一次（默认 4，更紧凑用 2）")
    args = parser.parse_args()

    if not check_remotion():
        sys.exit(1)

    spec = json.loads(Path(args.spec).read_text(encoding="utf-8"))
    output = Path(args.output).resolve()
    work_dir = Path(args.work_dir).resolve() if args.work_dir else output.parent
    work_dir.mkdir(parents=True, exist_ok=True)

    # 节拍对齐
    if args.beat_snap:
        bpm = args.bpm if args.bpm > 0 else MOOD_BPM.get(args.mood, 90)
        spec = snap_to_beat(spec, bpm, beats_per_cut=args.beats_per_cut)

    _, props_file = stage_assets(spec, work_dir)
    render(props_file, output)

    print(f"\n✓ {output}")


if __name__ == "__main__":
    main()
