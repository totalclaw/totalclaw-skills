#!/usr/bin/env python3
"""
生成手机框 HTML 预览文件。

用浏览器打开 → 看上传到小红书/抖音/视频号后的大概样子。

用法:
    python3 preview.py \\
        --title "标题" \\
        --content "正文" \\
        --tags "标签1,标签2" \\
        --media video.mp4 \\
        --output preview.html
"""

import argparse
import base64
import html
import sys
from pathlib import Path

TPL = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>{title} · 预览</title>
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, "PingFang SC", "Hiragino Sans GB", sans-serif; }}
  body {{ background: linear-gradient(135deg, #f5f5f5 0%, #ebebeb 100%); min-height: 100vh; display: flex; justify-content: center; padding: 40px 20px; }}
  .phone {{ width: 380px; background: #fff; border-radius: 36px; box-shadow: 0 30px 80px rgba(0,0,0,0.2); overflow: hidden; }}
  .notch {{ width: 100%; height: 32px; background: #000; display: flex; align-items: center; justify-content: center; }}
  .notch::after {{ content: ""; width: 120px; height: 22px; background: #000; border-bottom-left-radius: 18px; border-bottom-right-radius: 18px; box-shadow: 0 0 0 1px #1a1a1a; }}
  .media {{ width: 100%; aspect-ratio: 9 / 16; background: #000; display: flex; align-items: center; justify-content: center; overflow: hidden; }}
  .media video, .media img {{ width: 100%; height: 100%; object-fit: cover; }}
  .info {{ padding: 16px 20px 28px; }}
  .title {{ font-size: 16px; font-weight: 700; line-height: 1.4; margin-bottom: 10px; color: #1a1a1a; }}
  .content {{ font-size: 14px; line-height: 1.7; color: #444; white-space: pre-wrap; }}
  .tags {{ margin-top: 12px; }}
  .tag {{ display: inline-block; color: #ff2742; font-size: 13px; margin-right: 6px; margin-bottom: 4px; }}
  .meta {{ margin-top: 20px; padding-top: 16px; border-top: 1px solid #f0f0f0; font-size: 12px; color: #999; }}
</style>
</head>
<body>
<div class="phone">
  <div class="notch"></div>
  <div class="media">{media_html}</div>
  <div class="info">
    <div class="title">{title_html}</div>
    <div class="content">{content_html}</div>
    <div class="tags">{tags_html}</div>
    <div class="meta">video-studio 本地预览</div>
  </div>
</div>
</body>
</html>
"""


def media_to_html(media_path: str) -> str:
    p = Path(media_path).resolve()
    if not p.exists():
        return f'<div style="color:#fff">媒体不存在: {html.escape(str(p))}</div>'
    ext = p.suffix.lower()
    # 用 base64 内嵌，避免本地文件 file:// 路径问题
    data = p.read_bytes()
    b64 = base64.b64encode(data).decode("ascii")
    if ext in (".mp4", ".mov", ".webm"):
        mime = "video/mp4" if ext != ".webm" else "video/webm"
        return (
            f'<video controls autoplay muted loop playsinline>'
            f'<source src="data:{mime};base64,{b64}" type="{mime}">'
            f'</video>'
        )
    elif ext in (".jpg", ".jpeg", ".png", ".gif", ".webp"):
        mime = f"image/{ext[1:].replace('jpg','jpeg')}"
        return f'<img src="data:{mime};base64,{b64}" alt="preview">'
    return f'<div style="color:#fff">不支持的媒体: {ext}</div>'


def build_preview(title: str, content: str, tags: list, media: str, output: str):
    title_html = html.escape(title)
    content_html = html.escape(content)
    tags_html = "".join(
        f'<span class="tag">#{html.escape(t)}</span>' for t in tags
    )
    media_html = media_to_html(media) if media else ""

    page = TPL.format(
        title=title_html or "未命名",
        title_html=title_html,
        content_html=content_html,
        tags_html=tags_html,
        media_html=media_html,
    )
    Path(output).write_text(page, encoding="utf-8")
    print(f"✓ {output}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--title", required=True)
    parser.add_argument("--content", default="")
    parser.add_argument("--tags", default="")
    parser.add_argument("--media", default="", help="视频或图片文件")
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    content = args.content.replace("\\n", "\n")
    tags = [t.strip() for t in args.tags.split(",") if t.strip()] if args.tags else []
    build_preview(args.title, content, tags, args.media, args.output)


if __name__ == "__main__":
    main()
