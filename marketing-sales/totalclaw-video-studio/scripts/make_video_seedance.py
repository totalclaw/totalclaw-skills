#!/usr/bin/env python3
"""
Seedance 一条龙：spec.json → AI 生成动态 clip → 拼接 → BGM → 字幕 → 成品 mp4。

每个 scene 用 reference_image 做首帧 + prompt 运镜/魔幻描述（Seedance 里不含字幕/BGM），
本脚本负责生成后拼接 + 加 BGM + 烧字幕。

spec.json 格式:
{
  "ratio": "9:16", "resolution": "720p", "bgm_mood": "emotional",
  "scenes": [
    {
      "id": "01_hook",
      "reference_image": "/abs/path.jpg",
      "duration": 5,
      "prompt": "运镜 + 魔幻 morph 描述（关键：要 morph 到一个视觉上不同的场景，不要只'轻微动'）",
      "caption": "字幕文字（可选）"
    }
  ]
}

用法:
    python3 make_video_seedance.py --spec spec.json --output final.mp4 [--model fast|standard]
    python3 make_video_seedance.py --spec spec.json --output final.mp4 --resume  # clip 已生成，只拼

字幕时间轴由各 clip 时长自动算（每段留 0.4s 头、0.2s 尾）。
"""

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib import FFMPEG, probe_duration  # noqa

SCRIPTS = Path(__file__).resolve().parent


def run(cmd, **kw):
    r = subprocess.run(cmd, **kw)
    if r.returncode != 0:
        raise RuntimeError(f"failed: {cmd[:3]}")
    return r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", required=True)
    ap.add_argument("--output", required=True)
    ap.add_argument("--model", choices=["fast", "standard"], default="fast")
    ap.add_argument("--resume", action="store_true", help="clip 已生成，跳过 Seedance 只做拼接")
    ap.add_argument("--bgm-mood", default="", help="覆盖 spec 里的 bgm_mood")
    ap.add_argument("--max-minutes", type=int, default=15)
    args = ap.parse_args()

    spec_path = Path(args.spec).resolve()
    spec = json.loads(spec_path.read_text())
    scenes = spec["scenes"]
    output = Path(args.output).resolve()
    output.parent.mkdir(parents=True, exist_ok=True)

    workdir = output.parent / (output.stem + "_seedance_work")
    workdir.mkdir(exist_ok=True)
    clips_dir = workdir / "clips"
    clips_dir.mkdir(exist_ok=True)

    # 1) 生成 clip（gen_seedance.py）
    if not args.resume:
        print("[1/4] Seedance 生成 clip...")
        run([sys.executable, str(SCRIPTS / "gen_seedance.py"),
             "--prompts", str(spec_path),
             "--outdir", str(clips_dir),
             "--model", args.model,
             "--max-minutes", str(args.max_minutes)])
    else:
        print("[1/4] --resume：跳过生成")

    # 校验 clip 都在
    missing = [s["id"] for s in scenes if not (clips_dir / f"{s['id']}.mp4").exists()]
    if missing:
        sys.exit(f"❌ 缺少 clip: {missing}（先不带 --resume 生成）")

    # 2) concat（统一 30fps + 去音轨）
    print("[2/4] 拼接 clip...")
    listfile = workdir / "concat.txt"
    listfile.write_text("\n".join(f"file '{clips_dir / (s['id'] + '.mp4')}'" for s in scenes))
    base = workdir / "base.mp4"
    run([str(FFMPEG), "-y", "-f", "concat", "-safe", "0", "-i", str(listfile),
         "-c:v", "libx264", "-preset", "fast", "-crf", "20",
         "-pix_fmt", "yuv420p", "-r", "30", "-an", str(base)],
        capture_output=True)
    total = probe_duration(str(base))
    print(f"    base {total:.1f}s")

    # 3) BGM + 混音
    mood = args.bgm_mood or spec.get("bgm_mood", "emotional")
    print(f"[3/4] BGM ({mood}) + 混音...")
    bgm = workdir / "bgm.mp3"
    run([sys.executable, str(SCRIPTS / "fetch_bgm.py"),
         "--mood", mood, "--duration", str(total), "--output", str(bgm)],
        capture_output=True)
    mixed = workdir / "mixed.mp4"
    run([sys.executable, str(SCRIPTS / "mix_audio.py"),
         "--video", str(base), "--bgm", str(bgm),
         "--output", str(mixed), "--no-ducking"],
        capture_output=True)

    # 4) 字幕（从 scene.caption + clip 时长自动算时间轴）
    caps = []
    t = 0.0
    for s in scenes:
        dur = float(s.get("duration", 5))
        cap = s.get("caption", "").strip()
        if cap:
            caps.append({"start": round(t + 0.4, 2),
                         "end": round(t + dur - 0.2, 2),
                         "text": cap})
        t += dur
    if caps:
        print(f"[4/4] 烧 {len(caps)} 条字幕...")
        cap_json = workdir / "captions.json"
        cap_json.write_text(json.dumps(caps, ensure_ascii=False))
        run([sys.executable, str(SCRIPTS / "burn_subtitles.py"),
             "--video", str(mixed), "--json", str(cap_json),
             "--output", str(output)], capture_output=True)
    else:
        print("[4/4] 无字幕，直接输出")
        import shutil
        shutil.copy(mixed, output)

    print(f"\n✓ 成品: {output} ({probe_duration(str(output)):.1f}s)")
    # 顺手出 post_meta（给 upload.py）
    meta = {
        "title": spec.get("title", ""),
        "content": spec.get("content", ""),
        "tags": spec.get("tags", []),
        "media": str(output),
    }
    (workdir / "post_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
