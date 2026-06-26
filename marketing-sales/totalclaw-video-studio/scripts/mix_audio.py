#!/usr/bin/env python3
"""
三轨音频混合：原视频音轨 + BGM + 旁白（带侧链 ducking）。

ducking = 旁白响起时，BGM 自动压低（基于 sidechaincompress filter）。

用法:
    # 基础：视频 + BGM + 旁白
    python3 mix_audio.py \\
        --video in.mp4 \\
        --bgm bgm.mp3 \\
        --narration narration.mp3 \\
        --output out.mp4

    # 只配 BGM 不要旁白
    python3 mix_audio.py --video in.mp4 --bgm bgm.mp3 --output out.mp4

    # 调音量（dB，相对原始）
    python3 mix_audio.py --video in.mp4 --bgm b.mp3 --narration n.mp3 \\
        --orig-vol -14 --bgm-vol -18 --narration-vol 0 --output out.mp4

    # 关 ducking
    python3 mix_audio.py --video in.mp4 --bgm b.mp3 --narration n.mp3 \\
        --no-ducking --output out.mp4

    # 单段旁白 + 时间偏移（mode A 用：每句旁白单独传，自带延迟）
    python3 mix_audio.py --video in.mp4 --bgm b.mp3 \\
        --narration-list "0.3:s1.mp3,4.0:s2.mp3,8.5:s3.mp3" \\
        --output out.mp4
"""

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib import FFMPEG, FFPROBE


def probe_duration(path: str) -> float:
    r = subprocess.run(
        [FFPROBE, "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", path],
        capture_output=True, text=True, check=True,
    )
    return float(r.stdout.strip())


def has_audio(path: str) -> bool:
    r = subprocess.run(
        [FFPROBE, "-v", "error", "-select_streams", "a", "-show_entries",
         "stream=codec_type", "-of", "csv=p=0", path],
        capture_output=True, text=True,
    )
    return "audio" in r.stdout


def db_to_amp(db: float) -> float:
    """dB → 线性振幅。"""
    return 10 ** (db / 20.0)


def parse_narration_list(raw: str) -> list:
    """'0.3:s1.mp3,4.0:s2.mp3' → [(0.3,'s1.mp3'),...]"""
    items = []
    for it in raw.split(","):
        it = it.strip()
        if not it:
            continue
        offset, path = it.split(":", 1)
        items.append((float(offset), path.strip()))
    return items


def mix(
    video, bgm, narration,
    narration_list, output,
    orig_vol, bgm_vol, narration_vol,
    ducking,
):
    """构造 filter_complex 并跑 ffmpeg。"""
    inputs = ["-i", video]
    next_idx = 1
    bgm_idx = None
    narr_idx = None
    narr_list_idx = []

    if bgm:
        inputs += ["-i", bgm]
        bgm_idx = next_idx
        next_idx += 1
    if narration:
        inputs += ["-i", narration]
        narr_idx = next_idx
        next_idx += 1
    for _, p in narration_list:
        inputs += ["-i", p]
        narr_list_idx.append(next_idx)
        next_idx += 1

    parts = []
    mix_tags = []

    # 原视频音轨
    if has_audio(video):
        parts.append(f"[0:a]volume={db_to_amp(orig_vol):.4f}[orig]")
        mix_tags.append("[orig]")
    else:
        # 没音轨：用 anullsrc 占位（避免 ffmpeg 报错）
        video_dur = probe_duration(video)
        parts.append(
            f"anullsrc=channel_layout=stereo:sample_rate=44100:d={video_dur}[silent]"
        )
        mix_tags.append("[silent]")

    # 旁白
    narr_out = None
    if narr_idx is not None:
        parts.append(f"[{narr_idx}:a]volume={db_to_amp(narration_vol):.4f}[narr]")
        narr_out = "[narr]"
    elif narr_list_idx:
        # 多段旁白：每段加 adelay 延迟，然后 amix
        delay_tags = []
        for i, (offset, _) in enumerate(narration_list):
            ms = int(offset * 1000)
            parts.append(
                f"[{narr_list_idx[i]}:a]"
                f"adelay={ms}|{ms},"
                f"volume={db_to_amp(narration_vol):.4f}"
                f"[ndelay{i}]"
            )
            delay_tags.append(f"[ndelay{i}]")
        parts.append(
            f"{''.join(delay_tags)}amix=inputs={len(delay_tags)}:"
            f"duration=longest:normalize=0[narr]"
        )
        narr_out = "[narr]"

    # BGM（带 ducking）
    if bgm_idx is not None:
        if ducking and narr_out:
            # 复制旁白做 sidechain（amix 后再不能复用旁白链，所以这里 split）
            parts.append(
                f"{narr_out}asplit=2[narr_use][narr_sc]"
            )
            narr_out = "[narr_use]"
            parts.append(
                f"[{bgm_idx}:a]volume={db_to_amp(bgm_vol):.4f}[bgm_pre]"
            )
            # sidechaincompress: BGM 被压缩，narr_sc 作为触发
            parts.append(
                "[bgm_pre][narr_sc]sidechaincompress="
                "threshold=0.05:ratio=8:attack=20:release=500:"
                "makeup=1[bgm]"
            )
        else:
            parts.append(f"[{bgm_idx}:a]volume={db_to_amp(bgm_vol):.4f}[bgm]")
        mix_tags.append("[bgm]")

    if narr_out:
        mix_tags.append(narr_out)

    # 最终混音
    parts.append(
        f"{''.join(mix_tags)}amix=inputs={len(mix_tags)}:"
        f"duration=first:normalize=0[aout]"
    )

    filter_complex = ";".join(parts)

    cmd = [
        FFMPEG, "-y",
        *inputs,
        "-filter_complex", filter_complex,
        "-map", "0:v",
        "-map", "[aout]",
        "-c:v", "copy",
        "-c:a", "aac", "-b:a", "192k",
        "-shortest",
        output,
    ]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print("filter_complex:", filter_complex, file=sys.stderr)
        print(r.stderr[-1500:], file=sys.stderr)
        raise RuntimeError("ffmpeg 混音失败")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--video", required=True)
    parser.add_argument("--bgm")
    parser.add_argument("--narration", help="单文件旁白")
    parser.add_argument("--narration-list",
                        help="多段旁白：'offset_sec:path,...'")
    parser.add_argument("--output", required=True)
    parser.add_argument("--orig-vol", type=float, default=-14.0,
                        help="原视频音轨音量 dB（默认 -14）")
    parser.add_argument("--bgm-vol", type=float, default=-18.0,
                        help="BGM 音量 dB（默认 -18）")
    parser.add_argument("--narration-vol", type=float, default=0.0,
                        help="旁白音量 dB（默认 0）")
    parser.add_argument("--no-ducking", action="store_true",
                        help="关闭 BGM 侧链压缩")
    args = parser.parse_args()

    narration_list = parse_narration_list(args.narration_list) if args.narration_list else []

    if not args.bgm and not args.narration and not narration_list:
        parser.error("至少需要 --bgm / --narration / --narration-list 之一")

    mix(
        args.video, args.bgm, args.narration, narration_list, args.output,
        args.orig_vol, args.bgm_vol, args.narration_vol,
        ducking=not args.no_ducking,
    )
    print(f"✓ {args.output}")


if __name__ == "__main__":
    main()
