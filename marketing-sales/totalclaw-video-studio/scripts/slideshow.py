#!/usr/bin/env python3
"""
图片 → 幻灯片视频。

为每张图片渲染一段视频片段：
  - 自动 letterbox/pillarbox 到目标尺寸（不裁切，黑边补全）
  - Ken Burns 缓推效果（可选，--no-kenburns 关闭）
  - 片段之间用 xfade 转场拼接

用法:
    # 基础：每张图 3 秒，竖屏 720x1280
    python3 slideshow.py --images img1.jpg img2.jpg img3.jpg \\
        --output out.mp4 --width 720 --height 1280

    # 每张图指定不同时长（按 TTS 时长来）
    python3 slideshow.py --images img1.jpg img2.jpg \\
        --durations 4.2 3.5 \\
        --output out.mp4

    # 关掉 Ken Burns（静态图）
    python3 slideshow.py --images img1.jpg img2.jpg \\
        --output out.mp4 --no-kenburns

输出: H.264 mp4, 30fps, yuv420p（兼容所有平台）。
"""

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib import FFMPEG, FFPROBE

FPS = 30
TRANSITION_DUR = 0.8  # 转场时长（升级：0.5→0.8 让酷炫转场看得清）

# 酷炫转场循环，按顺序使用
COOL_TRANSITIONS = [
    "zoomin",       # 钩子之后用：冲击力强
    "circleopen",   # 圆形展开：揭秘感
    "pixelize",     # 像素化：数字感
    "radial",       # 雷达扫：节奏感
    "hblur",        # 水平模糊：柔和
    "slideup",      # 上滑：电影感
    "squeezeh",     # 水平挤压：俏皮
    "wipeleft",     # 左划：经典
]


def run(cmd, check=True):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if check and r.returncode != 0:
        print("ffmpeg 失败:", file=sys.stderr)
        print("CMD:", " ".join(str(c) for c in cmd), file=sys.stderr)  # cmd 含 _LazyBin(ffmpeg 惰性路径)，须 str() 否则 join 抛 TypeError 掩盖真错
        print(r.stderr, file=sys.stderr)
        sys.exit(r.returncode)
    return r


def probe_image(path: str) -> tuple:
    """返回 (width, height)。"""
    r = subprocess.run(
        [FFPROBE, "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=width,height",
         "-of", "json", path],
        capture_output=True, text=True, check=True,
    )
    data = json.loads(r.stdout)
    s = data["streams"][0]
    return s["width"], s["height"]


def render_clip(
    image: str, duration: float, width: int, height: int,
    output: str, kenburns: bool = True, direction: int = 0,
    punch: bool = False, vignette: bool = True, grade: bool = True,
):
    """把单张图渲染成一段视频。

    direction: 0=放大居中, 1=向右平移, 2=向左平移, 3=向下平移
    punch: 首帧快速 zoom-in（从 1.15x → 1.0x 前 0.4 秒内完成），制造冲击力
    vignette: 暗角
    grade: 色彩增强（饱和度 +10%、对比度轻提）
    """
    total_frames = int(duration * FPS)

    base_filter = (
        f"scale={width}:{height}:force_original_aspect_ratio=decrease,"
        f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2:black,"
        f"setsar=1"
    )

    if kenburns:
        if punch:
            # 首帧 punch: 前 0.4s 从 1.18x 快速回到 1.0x，之后缓推到 1.06x
            punch_frames = int(0.4 * FPS)
            zoom_expr = (
                f"if(lt(on,{punch_frames}),"
                f"1.18-0.18*on/{punch_frames},"
                f"1.0+0.06*(on-{punch_frames})/{total_frames-punch_frames})"
            )
        else:
            # 普通 Ken Burns
            zoom_expr = "min(zoom+0.0008,1.1)"

        zoom_filter = (
            f"scale={width*4}:{height*4}:force_original_aspect_ratio=decrease,"
            f"pad={width*4}:{height*4}:(ow-iw)/2:(oh-ih)/2:black,"
            f"zoompan="
            f"z='{zoom_expr}':"
            f"d={total_frames}:"
            f"s={width}x{height}:fps={FPS}:"
        )
        if direction == 0:
            zoom_filter += "x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
        elif direction == 1:
            zoom_filter += "x='iw/2-(iw/zoom/2)+on*2':y='ih/2-(ih/zoom/2)'"
        elif direction == 2:
            zoom_filter += "x='iw/2-(iw/zoom/2)-on*2':y='ih/2-(ih/zoom/2)'"
        else:
            zoom_filter += "x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)+on*2'"
        zoom_filter += ",setsar=1"
        vf = zoom_filter
    else:
        vf = base_filter + f",fps={FPS}"

    # 色彩增强：抖音/小红书 视频普遍偏鲜亮
    if grade:
        vf += ",eq=saturation=1.15:contrast=1.05:brightness=0.02"

    # 暗角：4 角轻微变暗，把视线引到中心
    if vignette:
        vf += ",vignette=PI/5"

    cmd = [
        FFMPEG, "-y",
        "-loop", "1", "-i", image,
        "-t", str(duration),
        "-vf", vf,
        "-c:v", "libx264", "-preset", "fast", "-crf", "20",
        "-pix_fmt", "yuv420p",
        "-r", str(FPS),
        output,
    ]
    run(cmd)


def concat_with_xfade(clips: list, output: str, durations: list,
                      transitions: list = None):
    """用 xfade 把多个片段拼接，每两段用不同酷炫转场。

    transitions: 自定义转场序列。默认 COOL_TRANSITIONS 循环。
    """
    if len(clips) == 1:
        shutil.copy(clips[0], output)
        return

    if transitions is None:
        transitions = COOL_TRANSITIONS

    inputs = []
    for c in clips:
        inputs += ["-i", c]

    # 链式 xfade，每段用不同 transition
    filter_parts = []
    last = "0:v"
    offset = 0.0
    for i in range(1, len(clips)):
        offset += durations[i-1] - TRANSITION_DUR
        out_label = f"v{i}"
        trans = transitions[(i - 1) % len(transitions)]
        filter_parts.append(
            f"[{last}][{i}:v]xfade=transition={trans}:"
            f"duration={TRANSITION_DUR}:offset={offset:.3f}[{out_label}]"
        )
        last = out_label
    filter_complex = ";".join(filter_parts)

    cmd = [
        FFMPEG, "-y",
        *inputs,
        "-filter_complex", filter_complex,
        "-map", f"[{last}]",
        "-c:v", "libx264", "-preset", "fast", "-crf", "20",
        "-pix_fmt", "yuv420p",
        "-r", str(FPS),
        output,
    ]
    run(cmd)


def main():
    parser = argparse.ArgumentParser(description="图片 → 幻灯片视频")
    parser.add_argument("--images", nargs="+", required=True, help="图片文件路径列表")
    parser.add_argument("--output", required=True, help="输出 mp4 路径")
    parser.add_argument("--width", type=int, default=720, help="目标宽（默认 720 竖屏）")
    parser.add_argument("--height", type=int, default=1280, help="目标高（默认 1280 竖屏）")
    parser.add_argument("--duration", type=float, default=3.0,
                        help="每张图默认时长（被 --durations 覆盖）")
    parser.add_argument("--durations", nargs="+", type=float,
                        help="每张图的精确时长列表，长度必须等于 --images")
    parser.add_argument("--no-kenburns", action="store_true", help="禁用 Ken Burns 缓推")
    parser.add_argument("--no-punch", action="store_true", help="禁用首帧 punch 冲击")
    parser.add_argument("--no-grade", action="store_true", help="禁用色彩增强")
    parser.add_argument("--no-vignette", action="store_true", help="禁用暗角")
    parser.add_argument("--transitions", default="cool",
                        choices=["cool", "fade", "cinematic"],
                        help="cool=循环 8 种酷炫 / fade=经典 / cinematic=电影感")
    parser.add_argument("--keep-temp", action="store_true", help="保留临时片段")
    args = parser.parse_args()

    images = [str(Path(p).resolve()) for p in args.images]
    for img in images:
        if not Path(img).exists():
            print(f"图片不存在: {img}", file=sys.stderr)
            sys.exit(1)

    if args.durations:
        if len(args.durations) != len(images):
            print("--durations 数量必须等于 --images 数量", file=sys.stderr)
            sys.exit(1)
        durations = args.durations
    else:
        durations = [args.duration] * len(images)

    # 确保每段至少比转场长（避免 xfade 报错）
    durations = [max(d, TRANSITION_DUR + 0.5) for d in durations]

    output = Path(args.output).resolve()
    output.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="slideshow_") as tmp:
        if args.keep_temp:
            tmp_path = output.parent / f"{output.stem}_clips"
            tmp_path.mkdir(exist_ok=True)
            tmp = str(tmp_path)
        # 转场选项
        if args.transitions == "fade":
            trans_seq = ["fade"]
        elif args.transitions == "cinematic":
            trans_seq = ["fade", "slideleft", "hblur", "fade", "circleopen"]
        else:
            trans_seq = COOL_TRANSITIONS

        clips = []
        for i, (img, dur) in enumerate(zip(images, durations)):
            clip = str(Path(tmp) / f"clip_{i:03d}.mp4")
            direction = i % 4
            # 首帧 punch（除非 --no-punch 或 --no-kenburns）
            is_punch = (i == 0) and (not args.no_punch) and (not args.no_kenburns)
            print(f"  [{i+1}/{len(images)}] {Path(img).name} → {dur:.2f}s "
                  f"(kenburns={'off' if args.no_kenburns else 'on'}, "
                  f"{'PUNCH' if is_punch else 'normal'})")
            render_clip(
                img, dur, args.width, args.height, clip,
                kenburns=not args.no_kenburns, direction=direction,
                punch=is_punch,
                vignette=not args.no_vignette,
                grade=not args.no_grade,
            )
            clips.append(clip)

        print(f"  拼接 {len(clips)} 段（{TRANSITION_DUR}s 转场, mode={args.transitions}）...")
        concat_with_xfade(clips, str(output), durations, transitions=trans_seq)

    total = sum(durations) - TRANSITION_DUR * (len(images) - 1)
    print(f"✓ 输出: {output} (~{total:.2f}s)")


if __name__ == "__main__":
    main()
