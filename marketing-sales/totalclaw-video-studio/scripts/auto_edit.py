#!/usr/bin/env python3
"""
视频自动剪辑：三阶段。

  analyze      抽音轨+转写+场景检测+关键帧 → analysis.json
  auto-plan    用转写启发式生成 plan.json（零 LLM）
  build        按 plan.json 切片+TTS+BGM+字幕 → 最终 mp4

支持任何能写 JSON 的 agent（Claude / Cursor / Codex / Gemini / 无 LLM 用户）。

analysis.json 自描述格式（含每帧附近的转写文本，无需视觉模型也可决策）：
  {
    "input": "/abs/path/video.mp4",
    "duration": 24.97,
    "transcript": {"language": "zh", "text": "...", "segments": [...]},
    "keyframes": [
      {
        "time": 1.2,
        "path": "/abs/path/keyframes/frame_000_001.20.jpg",
        "context_text": "这附近的转写文字（±2 秒）"
      }
    ],
    "scene_timestamps": [...]
  }

plan.json schema（任何 agent 都能直接产出）:
  {
    "segments": [{"start": 1.2, "end": 4.5}, ...],      # 必填：保留的片段
    "narration": [{"start": 0.0, "text": "..."}, ...],  # 可选：新旁白
    "captions":  [{"start": 0.0, "end": 2.5, "text": "..."}, ...],  # 可选
    "bgm_mood": "upbeat",                                # 可选，默认 chill
    "platform_size": [720, 1280],                        # 可选，默认 720x1280
    "title": "...", "content": "...", "tags": [...]      # 上传用，可选
  }

用法:
    # 阶段 1（强制）
    python3 auto_edit.py analyze --input v.mp4 --workdir ./work

    # 阶段 2 - 方式 A：让 agent 看 analysis.json 和 keyframes 后写 plan.json
    # 阶段 2 - 方式 B：零 LLM，启发式生成 plan
    python3 auto_edit.py auto-plan --workdir ./work [--max-duration 60]

    # 阶段 3
    python3 auto_edit.py build --workdir ./work --output final.mp4
"""

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib import FFMPEG, FFPROBE, probe_duration

SCRIPTS = Path(__file__).resolve().parent


def run(cmd, check=True, capture=True):
    r = subprocess.run(cmd, capture_output=capture, text=True)
    if check and r.returncode != 0:
        print((r.stderr or "")[-1500:], file=sys.stderr)
        raise RuntimeError(f"command failed: {cmd[0]}")
    return r


# ---------- Phase 1: analyze ----------

def detect_scenes(input_video: str, workdir: Path, threshold: float = 0.3) -> list:
    """ffmpeg select 场景检测。"""
    log = workdir / "scenes.txt"
    cmd = [
        FFMPEG, "-y", "-i", input_video,
        "-vf", f"select='gt(scene,{threshold})',metadata=print:file={log}",
        "-an", "-f", "null", "-",
    ]
    run(cmd)
    timestamps = [0.0]
    if log.exists():
        for line in log.read_text().splitlines():
            if "pts_time" in line:
                for token in line.split():
                    if token.startswith("pts_time:"):
                        timestamps.append(float(token.split(":", 1)[1]))
                        break
    return sorted(set(timestamps))


def sample_uniform(duration: float, n: int) -> list:
    """均匀采样 n 个时间点。"""
    if n <= 0:
        return []
    return [duration * (i + 0.5) / n for i in range(n)]


def extract_keyframes(input_video: str, timestamps: list, out_dir: Path) -> list:
    out_dir.mkdir(parents=True, exist_ok=True)
    frames = []
    for i, t in enumerate(timestamps):
        out = out_dir / f"frame_{i:03d}_{t:06.2f}.jpg"
        cmd = [
            FFMPEG, "-y", "-ss", f"{t}", "-i", input_video,
            "-vframes", "1", "-q:v", "3", str(out),
        ]
        run(cmd)
        frames.append({"time": t, "path": str(out.resolve())})
    return frames


def context_text_near(transcript: dict, t: float, window: float = 2.0) -> str:
    """提取 t 附近 ±window 秒的转写文本，给无视觉 agent 用作参考。"""
    excerpt = []
    for seg in transcript.get("segments", []):
        if seg["end"] >= t - window and seg["start"] <= t + window:
            excerpt.append(seg["text"].strip())
    return " ".join(excerpt).strip()


def analyze(input_video: str, workdir: Path, max_keyframes: int = 20,
            scene_threshold: float = 0.3) -> Path:
    workdir.mkdir(parents=True, exist_ok=True)
    print(f"[i] 总时长检测...", flush=True)
    total_dur = probe_duration(input_video)

    print(f"[i] 转写（whisper）...", flush=True)
    transcript_json = workdir / "transcript.json"
    run([sys.executable, str(SCRIPTS / "transcribe.py"),
         "--input", input_video,
         "--output", str(transcript_json),
         "--lang", "zh"], capture=False)
    transcript = json.loads(transcript_json.read_text())

    print(f"[i] 场景切换检测（threshold={scene_threshold}）...", flush=True)
    scene_ts = detect_scenes(input_video, workdir, threshold=scene_threshold)
    print(f"    {len(scene_ts)} 个场景切换点", flush=True)

    # 关键帧：场景点 + 若不够则均匀补足
    chosen = sorted(set([t for t in scene_ts if 0 <= t < total_dur]))
    if len(chosen) < min(max_keyframes // 2, 6):
        extra = [t for t in sample_uniform(total_dur, max_keyframes - len(chosen))
                 if all(abs(t - c) > 1.0 for c in chosen)]
        chosen = sorted(chosen + extra)[:max_keyframes]
    elif len(chosen) > max_keyframes:
        step = len(chosen) / max_keyframes
        chosen = [chosen[int(i * step)] for i in range(max_keyframes)]

    print(f"[i] 抽 {len(chosen)} 个关键帧...", flush=True)
    frames = extract_keyframes(input_video, chosen, workdir / "keyframes")
    for f in frames:
        f["context_text"] = context_text_near(transcript, f["time"])

    analysis = {
        "input": str(Path(input_video).resolve()),
        "duration": total_dur,
        "transcript": transcript,
        "keyframes": frames,
        "scene_timestamps": scene_ts,
    }
    out = workdir / "analysis.json"
    out.write_text(json.dumps(analysis, ensure_ascii=False, indent=2))
    print(f"\n✓ analysis.json -> {out}")
    print(f"  keyframes/    -> {workdir / 'keyframes'} ({len(frames)} 帧)")
    print(f"\n→ 下一步选一种方式生成 plan.json:")
    print(f"  方式 A (零 LLM): python3 auto_edit.py auto-plan --workdir '{workdir}'")
    print(f"  方式 B (LLM):    让 agent 读 analysis.json + keyframes 然后写 plan.json")
    print(f"\n  之后跑: python3 auto_edit.py build --workdir '{workdir}' --output final.mp4")
    return out


# ---------- Phase 2a: auto-plan（零 LLM 启发式）----------

def auto_plan(workdir: Path, max_duration: float = 60.0,
              bgm_mood: str = "chill", platform_size: tuple = (720, 1280)):
    """从 analysis.json 启发式生成 plan.json。

    策略:
      - 用转写片段做"自然剪辑边界"：相邻 segment 如果间隔 >1s，说明有自然停顿，是好剪辑点
      - 累计到 max_duration 就停
      - 每个保留的片段同时作为字幕
      - 转写文字作为旁白（用 TTS 重读，因为原音轨可能不清晰）
    """
    analysis_path = workdir / "analysis.json"
    if not analysis_path.exists():
        raise RuntimeError(f"{analysis_path} 不存在，先跑 analyze")
    analysis = json.loads(analysis_path.read_text())

    segments_src = analysis["transcript"]["segments"]
    selected = []
    captions = []
    narration = []
    accumulated = 0.0
    timeline = 0.0  # 最终视频的时间轴

    for seg in segments_src:
        dur = seg["end"] - seg["start"]
        if dur < 0.3 or not seg["text"].strip():
            continue
        if accumulated + dur > max_duration:
            break
        selected.append({"start": seg["start"], "end": seg["end"]})
        captions.append({
            "start": timeline, "end": timeline + dur,
            "text": seg["text"].strip(),
        })
        narration.append({
            "start": timeline + 0.1,  # 稍延迟避免一开始就讲话
            "text": seg["text"].strip(),
        })
        timeline += dur
        accumulated += dur

    if not selected:
        # 兜底：保留前 max_duration 秒
        selected = [{"start": 0.0, "end": min(max_duration, analysis["duration"])}]

    plan = {
        "segments": selected,
        "narration": narration,
        "captions": captions,
        "bgm_mood": bgm_mood,
        "platform_size": list(platform_size),
        "title": "",
        "content": "",
        "tags": [],
    }
    plan_path = workdir / "plan.json"
    plan_path.write_text(json.dumps(plan, ensure_ascii=False, indent=2))
    print(f"✓ plan.json -> {plan_path}")
    print(f"  保留 {len(selected)} 个片段，总时长 {accumulated:.1f}s")
    print(f"  字幕 {len(captions)} 条 / 旁白 {len(narration)} 段")
    return plan_path


# ---------- Phase 2b: write_plan_template（无 plan 时给个起点）----------

def write_plan_template(workdir: Path, duration: float):
    template = {
        "_schema": {
            "segments":      "必填：保留的片段 [{start, end}]，原视频时间轴",
            "narration":     "可选：新旁白 [{start, text}]，最终视频时间轴",
            "captions":      "可选：字幕 [{start, end, text}]，最终视频时间轴",
            "bgm_mood":      "可选：energetic/chill/upbeat/emotional/dramatic/corporate/lofi",
            "platform_size": "可选：[720,1280] 小红书 / [1080,1920] 抖音视频号",
            "title":         "可选：上传标题",
            "content":       "可选：上传正文",
            "tags":          "可选：上传标签 [...]",
        },
        "segments": [
            {"start": 0.0, "end": min(5.0, duration), "_note": "示例，请替换"},
        ],
        "narration": [],
        "captions": [],
        "bgm_mood": "chill",
        "platform_size": [720, 1280],
        "title": "",
        "content": "",
        "tags": [],
    }
    p = workdir / "plan_template.json"
    p.write_text(json.dumps(template, ensure_ascii=False, indent=2))
    return p


# ---------- Phase 3: build ----------

def cut_and_concat(input_video: str, segments: list, target_w: int,
                   target_h: int, workdir: Path) -> Path:
    pieces = []
    for i, seg in enumerate(segments):
        s, e = seg["start"], seg["end"]
        out = workdir / f"piece_{i:03d}.mp4"
        cmd = [
            FFMPEG, "-y", "-ss", f"{s}", "-to", f"{e}", "-i", input_video,
            "-vf",
            f"scale={target_w}:{target_h}:force_original_aspect_ratio=decrease,"
            f"pad={target_w}:{target_h}:(ow-iw)/2:(oh-ih)/2:black,setsar=1",
            "-c:v", "libx264", "-preset", "fast", "-crf", "20",
            "-pix_fmt", "yuv420p", "-r", "30",
            "-c:a", "aac", "-b:a", "128k", "-ar", "44100", "-ac", "1",
            str(out),
        ]
        run(cmd)
        pieces.append(out)

    listfile = workdir / "concat.txt"
    listfile.write_text("\n".join(f"file '{p}'" for p in pieces))
    combined = workdir / "combined.mp4"
    run([FFMPEG, "-y", "-f", "concat", "-safe", "0",
         "-i", str(listfile),
         "-c:v", "libx264", "-preset", "fast", "-crf", "20",
         "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "128k",
         str(combined)])
    return combined


def generate_narrations(narration: list, workdir: Path) -> list:
    out_dir = workdir / "narration"
    out_dir.mkdir(parents=True, exist_ok=True)
    items = []
    for i, n in enumerate(narration):
        out = out_dir / f"narr_{i:03d}.mp3"
        run([sys.executable, str(SCRIPTS / "tts.py"),
             "--text", n["text"], "--output", str(out)], capture=False)
        items.append((float(n["start"]), str(out)))
    return items


def build(workdir: Path, output: str, input_video: str = None):
    plan_path = workdir / "plan.json"
    if not plan_path.exists():
        raise RuntimeError(f"plan.json 不存在: {plan_path}。先 auto-plan 或自己写一个")
    plan = json.loads(plan_path.read_text())

    if not input_video:
        analysis = json.loads((workdir / "analysis.json").read_text())
        input_video = analysis["input"]

    target_w, target_h = plan.get("platform_size", [720, 1280])
    print(f"[i] Phase 3: build {target_w}x{target_h}", flush=True)

    print(f"[i] 切片 + 拼接（{len(plan['segments'])} 段）...", flush=True)
    combined = cut_and_concat(
        input_video, plan["segments"], target_w, target_h, workdir,
    )

    total_dur = probe_duration(str(combined))

    bgm_out = workdir / "bgm.mp3"
    print(f"[i] BGM ({plan.get('bgm_mood', 'chill')}, {total_dur:.1f}s)...", flush=True)
    run([sys.executable, str(SCRIPTS / "fetch_bgm.py"),
         "--mood", plan.get("bgm_mood", "chill"),
         "--duration", str(total_dur),
         "--output", str(bgm_out)], capture=False)

    narration_items = []
    if plan.get("narration"):
        print(f"[i] 旁白 TTS ({len(plan['narration'])} 段)...", flush=True)
        narration_items = generate_narrations(plan["narration"], workdir)

    print(f"[i] 三轨混音...", flush=True)
    mixed = workdir / "mixed.mp4"
    cmd = [sys.executable, str(SCRIPTS / "mix_audio.py"),
           "--video", str(combined),
           "--bgm", str(bgm_out),
           "--output", str(mixed)]
    if narration_items:
        narr_list = ",".join(f"{o}:{p}" for o, p in narration_items)
        cmd += ["--narration-list", narr_list]
    run(cmd, capture=False)

    final_path = Path(output).resolve()
    final_path.parent.mkdir(parents=True, exist_ok=True)
    if plan.get("captions"):
        print(f"[i] 烧字幕...", flush=True)
        cap_json = workdir / "captions.json"
        cap_json.write_text(json.dumps(plan["captions"], ensure_ascii=False))
        run([sys.executable, str(SCRIPTS / "burn_subtitles.py"),
             "--video", str(mixed),
             "--json", str(cap_json),
             "--output", str(final_path)], capture=False)
    else:
        shutil.copy(mixed, final_path)

    print(f"\n✓ 最终视频: {final_path} ({probe_duration(str(final_path)):.2f}s)")

    meta = {
        "title": plan.get("title", ""),
        "content": plan.get("content", ""),
        "tags": plan.get("tags", []),
        "media": str(final_path),
    }
    (workdir / "post_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2))


def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p1 = sub.add_parser("analyze")
    p1.add_argument("--input", required=True)
    p1.add_argument("--workdir", required=True)
    p1.add_argument("--max-keyframes", type=int, default=20)
    p1.add_argument("--scene-threshold", type=float, default=0.3)

    p2 = sub.add_parser("auto-plan", help="启发式生成 plan.json（零 LLM）")
    p2.add_argument("--workdir", required=True)
    p2.add_argument("--max-duration", type=float, default=60.0)
    p2.add_argument("--bgm-mood", default="chill")
    p2.add_argument("--width", type=int, default=720)
    p2.add_argument("--height", type=int, default=1280)

    p3 = sub.add_parser("build")
    p3.add_argument("--workdir", required=True)
    p3.add_argument("--output", required=True)
    p3.add_argument("--input", help="覆盖 analysis.json 里的 input 路径")

    args = parser.parse_args()
    workdir = Path(args.workdir).resolve()

    if args.cmd == "analyze":
        analyze(args.input, workdir,
                max_keyframes=args.max_keyframes,
                scene_threshold=args.scene_threshold)
    elif args.cmd == "auto-plan":
        auto_plan(workdir, max_duration=args.max_duration,
                  bgm_mood=args.bgm_mood,
                  platform_size=(args.width, args.height))
    elif args.cmd == "build":
        build(workdir, args.output, input_video=args.input)


if __name__ == "__main__":
    main()
