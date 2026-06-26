#!/usr/bin/env python3
"""
字幕烧录到视频上（小红书/抖音风格）。

写成 .ass 格式直接把样式包进去，避免 ffmpeg force_style 的转义坑。

输入：
  --subtitles "s|e|文字,s|e|文字"      内联
  --srt path.srt                        SRT 文件（会转 .ass）
  --json path.json                      [{start, end|duration, text}]

用法:
    python3 burn_subtitles.py --video in.mp4 --json subs.json --output out.mp4
    python3 burn_subtitles.py --video in.mp4 --srt subs.srt --style bar --output out.mp4
"""

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib import FFMPEG, FFPROBE, find_chinese_font_name


# ---------- 解析输入 ----------

def parse_inline(raw: str) -> list:
    entries = []
    for item in raw.split(","):
        item = item.strip()
        if not item:
            continue
        parts = item.split("|")
        if len(parts) == 3:
            entries.append((float(parts[0]), float(parts[1]), parts[2].strip()))
        elif len(parts) == 2:
            s = float(parts[0])
            entries.append((s, s + max(2.0, len(parts[1]) * 0.3), parts[1].strip()))
    return entries


def parse_json(path: Path) -> list:
    raw = json.loads(path.read_text())
    entries = []
    for it in raw:
        text = it.get("text", "").strip()
        if "end" in it:
            entries.append((float(it["start"]), float(it["end"]), text))
        elif "duration" in it:
            entries.append((float(it["start"]),
                            float(it["start"]) + float(it["duration"]), text))
        else:
            raise ValueError(f"JSON 条目缺少 end/duration: {it}")
    return entries


def parse_srt(path: Path) -> list:
    """简单解析 SRT。"""
    text = path.read_text(encoding="utf-8")
    entries = []
    blocks = text.strip().split("\n\n")
    for blk in blocks:
        lines = blk.strip().split("\n")
        if len(lines) < 3:
            continue
        ts = lines[1]
        if " --> " not in ts:
            continue
        start_s, end_s = ts.split(" --> ")
        start = srt_ts_to_sec(start_s.strip())
        end = srt_ts_to_sec(end_s.strip())
        body = "\n".join(lines[2:]).strip()
        entries.append((start, end, body))
    return entries


def srt_ts_to_sec(s: str) -> float:
    s = s.replace(",", ".")
    h, m, rest = s.split(":")
    return int(h) * 3600 + int(m) * 60 + float(rest)


# ---------- 生成 .ass ----------

def fmt_ass_ts(t: float) -> str:
    """秒 → ass 时间戳 h:mm:ss.cc"""
    h = int(t // 3600); t -= h * 3600
    m = int(t // 60);    t -= m * 60
    s = int(t)
    cs = int((t - s) * 100)
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"


STYLE_DEF = {
    # outline: 白字 + 黑描边 + 深阴影（默认）
    "outline": {
        "Fontsize": 44,
        "BorderStyle": 1,
        "Outline": 4,
        "Shadow": 3,
        "BackColour": "&H00000000",
    },
    # bar: 半透明黑底白字
    "bar": {
        "Fontsize": 40,
        "BorderStyle": 4,
        "Outline": 0,
        "Shadow": 0,
        "BackColour": "&HA0000000",  # 更深一点的底
    },
    # neon: 霓虹荧光（适合首帧钩子 / CTA）
    "neon": {
        "Fontsize": 48,
        "BorderStyle": 1,
        "Outline": 5,
        "Shadow": 4,
        "BackColour": "&H00000000",
    },
}


# ASS 动画 inline tags（按 entry index 循环用，增加视觉变化）
def anim_tag(index: int, style: str = "outline") -> str:
    """返回一段 ASS inline 标签，包含 fade + scale pop + 旋转抖动 等。"""
    # 6 种动画模式循环（除最后一条 CTA，单独处理）
    modes = [
        # 0: fade + 大幅 scale pop（钩子用）
        r"{\fad(200,300)\fscx70\fscy70\t(0,350,\fscx108\fscy108)\t(350,500,\fscx100\fscy100)\blur1.2}",
        # 1: fade + 左侧推入
        r"{\fad(250,250)\move(-200,0,0,0,0,400,200)\blur1.2}",
        # 2: fade + 缩放轻弹
        r"{\fad(250,250)\fscx80\fscy120\t(0,300,\fscx100\fscy100)\blur1.2}",
        # 3: fade + 上滑
        r"{\fad(250,250)\an2\t(0,400,\fscx105\fscy105)\t(400,500,\fscx100\fscy100)\blur1.2}",
        # 4: fade + 旋转入场
        r"{\fad(250,250)\frz-8\t(0,400,\frz0)\fscx85\fscy85\t(0,400,\fscx100\fscy100)\blur1.2}",
        # 5: fade + 右侧推入
        r"{\fad(250,250)\move(200,0,0,0,0,400,200)\blur1.2}",
    ]
    return modes[index % len(modes)]


def cta_tag() -> str:
    """最后一帧 CTA 用：强烈呼吸 + 持续脉冲。"""
    return (
        r"{\fad(300,200)"
        r"\fscx80\fscy80\t(0,400,\fscx108\fscy108)\t(400,700,\fscx100\fscy100)"
        # 持续轻微脉冲（不依赖外部 Effect 字段）
        r"\blur1.5\bord5}"
    )


def write_ass(entries: list, path: Path, style: str = "outline",
              font: str = "", video_width: int = 720,
              video_height: int = 1280):
    if not font:
        font = find_chinese_font_name()
    s = STYLE_DEF.get(style, STYLE_DEF["outline"])
    style_line = (
        f"Style: Default,{font},{s['Fontsize']},"
        f"&H00FFFFFF,&H000000FF,&H00000000,{s['BackColour']},"  # primary, secondary, outline, back
        f"1,0,0,0,100,100,0,0,"  # bold,italic,underline,strikeout, scale, spacing, angle
        f"{s['BorderStyle']},{s['Outline']},{s['Shadow']},"
        f"2,40,40,140,1"  # alignment(2=bottom center), marginL, marginR, marginV, encoding
    )
    header = f"""[Script Info]
Title: video-studio subtitles
ScriptType: v4.00+
PlayResX: {video_width}
PlayResY: {video_height}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
{style_line}

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    events = []
    n = len(entries)
    for i, (s_t, e_t, text) in enumerate(entries):
        # 剥掉 emoji（libass 渲染成 ☐ 破框；emoji 属于上传文案，平台原生渲染）
        text = strip_emoji(text)
        # 转义 ass 特殊字符
        text = text.replace("\n", "\\N").replace(",", "，")
        # 最后一条 = CTA，用特别动画
        if i == n - 1 and n > 1:
            tag = cta_tag()
        else:
            tag = anim_tag(i, style=style)
        events.append(
            f"Dialogue: 0,{fmt_ass_ts(s_t)},{fmt_ass_ts(e_t)},Default,,0,0,0,,{tag}{text}"
        )
    path.write_text(header + "\n".join(events) + "\n", encoding="utf-8")


def strip_emoji(text: str) -> str:
    """移除 emoji（含变体选择符/ZWJ），保留中英文标点。libass 渲染彩色 emoji 会变 ☐。"""
    import re
    emoji_pattern = re.compile(
        "["
        "\U0001F300-\U0001FAFF"  # 杂项符号/表情/补充
        "\U00002600-\U000027BF"  # 杂项符号/装饰
        "\U0001F1E6-\U0001F1FF"  # 区域旗帜
        "\U00002190-\U000021FF"  # 箭头
        "\U0000FE00-\U0000FE0F"  # 变体选择符
        "\U0000200D"             # ZWJ
        "\U000020E3"             # keycap
        "]+",
        flags=re.UNICODE,
    )
    return emoji_pattern.sub("", text).strip()


def has_audio(video: str) -> bool:
    r = subprocess.run(
        [FFPROBE, "-v", "error", "-select_streams", "a", "-show_entries",
         "stream=codec_type", "-of", "csv=p=0", video],
        capture_output=True, text=True,
    )
    return "audio" in r.stdout


def probe_dim(video: str) -> tuple:
    r = subprocess.run(
        [FFPROBE, "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=width,height",
         "-of", "json", video],
        capture_output=True, text=True, check=True,
    )
    data = json.loads(r.stdout)
    s = data["streams"][0]
    return int(s["width"]), int(s["height"])


def burn(video: str, entries: list, style: str, output: str,
         font: str = "") -> bool:
    if not entries:
        print("⚠️ 没有有效的字幕条目", file=sys.stderr)
        return False

    w, h = probe_dim(video)

    with tempfile.TemporaryDirectory(prefix="burnsub_") as tmp:
        ass = Path(tmp) / "subs.ass"
        write_ass(entries, ass, style=style, font=font,
                  video_width=w, video_height=h)
        print(f"  📝 {len(entries)} 条字幕 → {ass.name}")

        # ffmpeg subtitles filter 直接读 ass，无需 force_style
        cmd = [FFMPEG, "-y", "-i", video,
               "-vf", f"subtitles={ass}",
               "-c:v", "libx264", "-preset", "fast", "-crf", "20",
               "-pix_fmt", "yuv420p"]
        if has_audio(video):
            cmd += ["-c:a", "copy"]
        cmd += [output]

        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode != 0:
            print(f"❌ 字幕烧录失败:\n{r.stderr[-800:]}", file=sys.stderr)
            return False

    print(f"  ✓ {output}")
    return True


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--video", required=True)
    parser.add_argument("--subtitles", help="inline: 'start|end|text,...'")
    parser.add_argument("--srt", help="SRT 文件")
    parser.add_argument("--json", help="JSON [{start, end|duration, text}]")
    parser.add_argument("--style", default="outline", choices=["outline", "bar"])
    parser.add_argument("--font", default="", help="留空自动检测中文字体")
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    if args.json:
        entries = parse_json(Path(args.json))
    elif args.srt:
        entries = parse_srt(Path(args.srt))
    elif args.subtitles:
        entries = parse_inline(args.subtitles)
    else:
        parser.error("需要 --subtitles / --srt / --json 之一")

    ok = burn(args.video, entries, args.style, args.output, font=args.font)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
