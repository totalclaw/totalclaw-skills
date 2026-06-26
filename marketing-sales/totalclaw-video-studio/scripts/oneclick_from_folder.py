#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""全平台运营 · 一键成片（素材文件夹 → 9:16 成片 →〔可选〕发布）

固定流程、确定性出片，给「解决方案」卡片当后端用。每步都打 JSON 进度行到 stdout，
app 侧解析显示进度；最后一行是结果 JSON。

流程（写死，不靠模型自由发挥）：
  1) scan    扫描素材目录里的图片（jpg/jpeg/png/webp/heic/bmp），按文件名排序
  2) stage   复制到临时工作目录、重命名为 ASCII 顺序名（img001.* …）——绕开中文/空格/emoji
             文件名让 ffmpeg / slideshow 崩的坑，同时把顺序固定下来
  3) render  调用 slideshow.py（FFmpeg Ken Burns + 转场 + 调色）合成 9:16 竖屏 mp4
  4) publish 〔可选 --publish redbook,douyin,...〕调用 upload.py 发布；该步【会等人扫码登录】
             —— 持久化 Chrome profile，首次/掉登录时停在登录页等你扫码，绝不因没登录就失败跳过

用法：
  python3 oneclick_from_folder.py --material-dir /path/to/素材 \
      [--output /path/out.mp4] [--per-image 2.5] [--title "标题"] \
      [--bgm /path/bgm.mp3] [--publish redbook,douyin] [--no-kenburns]

进度行：{"stage":"scan|stage|render|publish","done":int,"total":int,"msg":str}
结果行：{"ok":true,"video_path":"...","duration":float,"n_images":int,"published":{...}}
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".heic", ".heif"}


def emit(stage, done=0, total=0, msg=""):
    """打一行进度 JSON（app 侧逐行解析）。flush 保证实时。"""
    sys.stdout.write(json.dumps({"stage": stage, "done": done, "total": total, "msg": msg}, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def result(obj):
    sys.stdout.write("RESULT " + json.dumps(obj, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def scan_images(material_dir):
    """扫描素材目录（顶层 + 一层子目录）里的图片，按 (相对路径) 排序，顺序稳定。"""
    found = []
    for root, _dirs, files in os.walk(material_dir):
        # 只下钻一层，避免把无关深层目录也卷进来
        depth = os.path.relpath(root, material_dir).count(os.sep)
        if depth > 1:
            continue
        for fn in files:
            if os.path.splitext(fn)[1].lower() in IMAGE_EXTS:
                found.append(os.path.join(root, fn))
    found.sort(key=lambda p: os.path.relpath(p, material_dir).lower())
    return found


def stage_images(images, work_dir):
    """复制到 work_dir，重命名 imgNNN.ext（ASCII、定序）。返回新路径列表。
    HEIC 等 ffmpeg 不一定吃 —— 用 sips（macOS）/ ffmpeg 转 png 兜底。"""
    staged = []
    for i, src in enumerate(images, 1):
        ext = os.path.splitext(src)[1].lower()
        if ext in (".heic", ".heif"):
            dst = os.path.join(work_dir, f"img{i:03d}.png")
            ok = _convert_to_png(src, dst)
            if not ok:
                continue
        else:
            dst = os.path.join(work_dir, f"img{i:03d}{ext}")
            try:
                shutil.copy2(src, dst)
            except Exception:
                continue
        staged.append(dst)
    return staged


def _convert_to_png(src, dst):
    # macOS sips 优先（无需额外依赖），失败再试 ffmpeg
    for cmd in (["sips", "-s", "format", "png", src, "--out", dst],
                ["ffmpeg", "-y", "-i", src, dst]):
        try:
            r = subprocess.run(cmd, capture_output=True)
            if r.returncode == 0 and os.path.exists(dst):
                return True
        except FileNotFoundError:
            continue
    return False


def render(staged, output, width, height, per_image, kenburns, bgm):
    cmd = [sys.executable, os.path.join(HERE, "slideshow.py"),
           "--images", *staged, "--output", output,
           "--width", str(width), "--height", str(height),
           "--duration", str(per_image)]
    if not kenburns:
        cmd.append("--no-kenburns")
    # slideshow.py 用相对 import (from lib import ...)，必须在 scripts 目录下跑
    r = subprocess.run(cmd, cwd=HERE, capture_output=True, text=True)
    if r.returncode != 0 or not os.path.exists(output):
        return False, (r.stderr or r.stdout or "slideshow 失败")[-600:]
    # 可选 BGM：有就混进去（mix_audio.py 在则用，否则 ffmpeg 直混）
    if bgm and os.path.exists(bgm):
        _mux_bgm(output, bgm)
    return True, ""


def _has_ffmpeg():
    """ffmpeg + ffprobe 都在 PATH 才算就绪（合成与时长探测都要）。"""
    return bool(shutil.which("ffmpeg") and shutil.which("ffprobe"))


def _mux_bgm(video, bgm):
    tmp = video + ".bgm.mp4"
    cmd = ["ffmpeg", "-y", "-i", video, "-i", bgm, "-c:v", "copy", "-c:a", "aac",
           "-shortest", "-map", "0:v:0", "-map", "1:a:0", tmp]
    try:
        r = subprocess.run(cmd, capture_output=True)
        if r.returncode == 0 and os.path.exists(tmp):
            shutil.move(tmp, video)
        else:
            print("[!] BGM 混流失败，成片保留无音频", file=sys.stderr)
    except Exception as e:
        print(f"[!] BGM 混流异常: {e}", file=sys.stderr)


def probe_duration(path):
    try:
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                            "-of", "default=nw=1:nk=1", path], capture_output=True, text=True)
        return round(float(r.stdout.strip()), 2)
    except Exception:
        return 0.0


def publish(video, platforms, title, caption):
    """调用 upload.py 发布。该步【会等人扫码登录】——upload.py 用持久化 profile，
    没登录时停在登录页等扫码（5 分钟），我们不传任何会提前杀进程的超时，登录就是要等人。"""
    up = os.path.join(HERE, "upload.py")
    if not os.path.exists(up):
        return {"ok": False, "error": "upload.py 不存在"}
    # upload.py 的 --title / --content 是【必填】参数，没填也得传（空标题/空正文），否则 argparse 直接报错。
    cmd = [sys.executable, up, "--platform", ",".join(platforms), "--media", video, "--auto-publish",
           "--title", title or "精彩分享", "--content", caption or ""]
    emit("publish", 0, len(platforms), "打开浏览器…若未登录请扫码，流程会一直等你登录")
    # 不设 timeout：发布要等人扫码登录，绝不能因为等登录就被杀
    r = subprocess.run(cmd, cwd=HERE)
    return {"ok": r.returncode == 0, "exit": r.returncode, "platforms": platforms}


def main():
    ap = argparse.ArgumentParser(description="素材文件夹 → 一键成片 →〔可选〕发布")
    ap.add_argument("--material-dir", required=True)
    ap.add_argument("--output", default="")
    ap.add_argument("--width", type=int, default=720)
    ap.add_argument("--height", type=int, default=1280)
    ap.add_argument("--per-image", type=float, default=2.5, help="每张图时长(秒)")
    ap.add_argument("--title", default="")
    ap.add_argument("--caption", default="")
    ap.add_argument("--bgm", default="")
    ap.add_argument("--no-kenburns", action="store_true")
    ap.add_argument("--publish", default="", help="逗号分隔平台：redbook,douyin,wxchannels；空=不发布")
    a = ap.parse_args()

    mat = os.path.abspath(os.path.expanduser(a.material_dir))
    if not os.path.isdir(mat):
        result({"ok": False, "error": f"素材目录不存在: {mat}"})
        sys.exit(1)
    if not _has_ffmpeg():
        result({"ok": False, "error": "未找到 ffmpeg/ffprobe，无法合成视频（开发机：brew install ffmpeg；装机包需打包 ffmpeg 二进制）"})
        sys.exit(1)

    # 1) scan
    emit("scan", 0, 0, "扫描素材目录…")
    images = scan_images(mat)
    if not images:
        result({"ok": False, "error": "素材目录里没找到图片(jpg/png/webp/heic…)"})
        sys.exit(1)
    emit("scan", len(images), len(images), f"找到 {len(images)} 张图片")

    work = tempfile.mkdtemp(prefix="oneclick_")
    try:
        # 2) stage（中文/空格名 → ASCII 定序名）
        emit("stage", 0, len(images), "整理素材(规范命名)…")
        staged = stage_images(images, work)
        skipped = len(images) - len(staged)
        if not staged:
            result({"ok": False, "error": "素材整理失败(无可用图片)"})
            sys.exit(1)
        emit("stage", len(staged), len(staged), f"已整理 {len(staged)} 张" + (f"（{skipped} 张不支持已跳过）" if skipped else ""))

        # 3) render
        out = a.output or os.path.join(mat, f"成片-{time.strftime('%Y%m%d-%H%M%S')}.mp4")
        emit("render", 0, 1, "FFmpeg 合成 9:16 竖屏成片…")
        ok, err = render(staged, out, a.width, a.height, a.per_image, not a.no_kenburns, a.bgm)
        if not ok:
            result({"ok": False, "error": "成片失败: " + err})
            sys.exit(1)
        dur = probe_duration(out)
        emit("render", 1, 1, f"成片完成 {dur}s")

        # 4) publish（可选；会等人扫码登录）
        published = None
        platforms = [p.strip() for p in a.publish.split(",") if p.strip()]
        if platforms:
            published = publish(out, platforms, a.title, a.caption)
            emit("publish", len(platforms), len(platforms), "发布流程结束")

        result({"ok": True, "video_path": out, "duration": dur,
                "n_images": len(staged), "published": published})
    finally:
        shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    main()
