#!/usr/bin/env python3
"""
BGM 获取：Pixabay API（若有 key）→ 本地库（兜底）。

多级策略：
  1. 若 PIXABAY_API_KEY 在环境变量或 config.json，用官方 API 搜并下载
  2. 否则从 assets/bgm_local/<mood>/ 随机挑一首
  3. 全都不行 → 调 generate_bgm.py 程序合成一段（最差但永远不失败）

用法:
    python3 fetch_bgm.py --mood upbeat --duration 30 --output bgm.mp3
    python3 fetch_bgm.py --keywords "chill,acoustic" --duration 45 --output bgm.mp3
    python3 fetch_bgm.py --list-cache
    python3 fetch_bgm.py --seed-local  # 预先生成本地库（每种情绪一首兜底）

预设 mood: energetic / chill / upbeat / emotional / dramatic / corporate / lofi

获取 Pixabay key（可选，免费）:
    1. 注册 https://pixabay.com/accounts/register/
    2. https://pixabay.com/api/docs/ 拿 key
    3. echo 'PIXABAY_API_KEY=your_key' >> ~/Desktop/video-studio/.env
"""

import argparse
import hashlib
import json
import os
import random
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib import FFMPEG, FFPROBE, cache_dir, assets_dir, skill_root

CACHE = cache_dir("bgm")
LOCAL_LIB = assets_dir("bgm_local")
ENV_FILE = skill_root() / ".env"
CONFIG = skill_root() / "config.json"

MOOD_KEYWORDS = {
    "energetic":  ["energetic", "upbeat", "workout"],
    "chill":      ["chill", "lofi", "calm"],
    "upbeat":     ["upbeat", "happy", "positive"],
    "emotional":  ["emotional", "cinematic", "piano"],
    "dramatic":   ["dramatic", "epic", "tension"],
    "corporate":  ["corporate", "background", "tech"],
    "lofi":       ["lofi", "chill beats"],
}

MOODS = list(MOOD_KEYWORDS.keys())


def load_env() -> dict:
    env = dict(os.environ)
    if ENV_FILE.exists():
        for line in ENV_FILE.read_text().splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            env.setdefault(k.strip(), v.strip().strip('"').strip("'"))
    return env


def cache_key(query: str, duration: float) -> Path:
    h = hashlib.sha1(f"{query}|{int(duration)}".encode()).hexdigest()[:12]
    safe = re.sub(r"[^a-zA-Z0-9_-]", "_", query)[:30]
    return CACHE / f"{safe}_{h}.mp3"


# ---------- Pixabay 官方 API ----------

def pixabay_api_search(query: str, api_key: str) -> list:
    """Pixabay 官方 music API。返回 [(title, mp3_url, duration), ...]"""
    url = (
        "https://pixabay.com/api/videos/music/"
        f"?key={api_key}&q={urllib.parse.quote(query)}&per_page=20"
    )
    try:
        with urllib.request.urlopen(url, timeout=20) as r:
            data = json.loads(r.read())
    except urllib.error.URLError as e:
        print(f"[!] Pixabay API 失败: {e}", file=sys.stderr)
        return []
    hits = data.get("hits", [])
    return [
        {"url": h.get("audio", ""), "title": h.get("tags", "untitled")}
        for h in hits if h.get("audio")
    ]


def download(url: str, output: Path, timeout: int = 60) -> bool:
    try:
        with urllib.request.urlopen(url, timeout=timeout) as r:
            output.write_bytes(r.read())
        return True
    except urllib.error.URLError as e:
        print(f"[!] 下载失败: {e}", file=sys.stderr)
        return False


# ---------- 本地兜底 ----------

def local_pick(mood: str) -> Path:
    """从本地库 mood 子目录随便选一首。"""
    mood_dir = LOCAL_LIB / mood
    candidates = list(mood_dir.glob("*.mp3")) if mood_dir.exists() else []
    if not candidates:
        # 平摊查所有 mood
        candidates = list(LOCAL_LIB.rglob("*.mp3"))
    if not candidates:
        return None
    return random.choice(candidates)


def seed_local_library():
    """每种 mood 用 generate_bgm.py 合成一首兜底曲。"""
    gen = Path(__file__).parent / "generate_bgm.py"
    if not gen.exists():
        print("[!] generate_bgm.py 不存在，跳过", file=sys.stderr)
        return
    style_map = {
        "energetic": "energetic",
        "chill":     "chill",
        "upbeat":    "upbeat",
        "emotional": "emotional",
        "dramatic":  "emotional",
        "corporate": "chill",
        "lofi":      "chill",
    }
    for mood in MOODS:
        out_dir = LOCAL_LIB / mood
        out_dir.mkdir(parents=True, exist_ok=True)
        out = out_dir / f"procedural_{mood}.mp3"
        if out.exists():
            print(f"  [skip] {out}")
            continue
        tmp_wav = out.with_suffix(".wav")
        style = style_map.get(mood, "chill")
        print(f"  [gen] {out}")
        subprocess.run(
            ["python3", str(gen), "--style", style,
             "--duration", "60", "--output", str(tmp_wav)],
            check=True,
        )
        subprocess.run(
            [FFMPEG, "-y", "-i", str(tmp_wav),
             "-codec:a", "libmp3lame", "-b:a", "128k", str(out)],
            check=True, capture_output=True,
        )
        tmp_wav.unlink(missing_ok=True)


# ---------- 时长适配 ----------

def fit_duration(input_mp3: Path, duration: float, output: Path):
    """裁/循环到指定时长，加淡入淡出。"""
    r = subprocess.run(
        [FFPROBE, "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(input_mp3)],
        capture_output=True, text=True, check=True,
    )
    orig = float(r.stdout.strip())

    fade_in = 1.0
    fade_out = 2.0

    if orig >= duration:
        cmd = [
            FFMPEG, "-y", "-i", str(input_mp3),
            "-t", f"{duration}",
            "-af", f"afade=t=in:st=0:d={fade_in},"
                   f"afade=t=out:st={duration-fade_out}:d={fade_out}",
            "-codec:a", "libmp3lame", "-b:a", "192k",
            str(output),
        ]
    else:
        loops = int(duration // orig) + 1
        cmd = [
            FFMPEG, "-y", "-stream_loop", str(loops), "-i", str(input_mp3),
            "-t", f"{duration}",
            "-af", f"afade=t=in:st=0:d={fade_in},"
                   f"afade=t=out:st={duration-fade_out}:d={fade_out}",
            "-codec:a", "libmp3lame", "-b:a", "192k",
            str(output),
        ]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stderr, file=sys.stderr)
        raise RuntimeError("ffmpeg 裁 BGM 失败")


# ---------- 主流程 ----------

def fetch(mood: str, keywords: list, duration: float, output: Path) -> Path:
    query = " ".join(keywords)
    cached = cache_key(query, duration)
    if cached.exists():
        shutil.copy(cached, output)
        return output

    env = load_env()
    api_key = env.get("PIXABAY_API_KEY", "").strip()

    chosen = None

    # 1) Pixabay API
    if api_key:
        print(f"[i] Pixabay API: {query}", file=sys.stderr)
        results = pixabay_api_search(query, api_key)
        if results:
            pick = random.choice(results[:5])
            raw = CACHE / f"_raw_pixabay_{int(duration)}.mp3"
            if download(pick["url"], raw):
                chosen = raw

    # 2) 本地
    if chosen is None and mood:
        local = local_pick(mood)
        if local:
            print(f"[i] 用本地库: {local.name}", file=sys.stderr)
            chosen = local

    # 3) 程序合成
    if chosen is None:
        print(f"[i] 无 Pixabay key + 本地库空，程序合成一段...", file=sys.stderr)
        gen = Path(__file__).parent / "generate_bgm.py"
        if not gen.exists():
            raise RuntimeError("generate_bgm.py 不存在")
        tmp_wav = CACHE / "_proc.wav"
        style = mood if mood in {"energetic", "chill", "upbeat", "emotional"} else "chill"
        subprocess.run(
            ["python3", str(gen), "--style", style,
             "--duration", str(duration), "--output", str(tmp_wav)],
            check=True,
        )
        tmp_mp3 = CACHE / "_proc.mp3"
        subprocess.run(
            [FFMPEG, "-y", "-i", str(tmp_wav),
             "-codec:a", "libmp3lame", "-b:a", "128k", str(tmp_mp3)],
            check=True, capture_output=True,
        )
        tmp_wav.unlink(missing_ok=True)
        chosen = tmp_mp3

    fit_duration(chosen, duration, output)
    shutil.copy(output, cached)
    return output


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mood", choices=MOODS, help="预设情绪")
    parser.add_argument("--keywords", help="自定义关键词（逗号分隔）")
    parser.add_argument("--duration", type=float, default=30.0)
    parser.add_argument("--output")
    parser.add_argument("--list-cache", action="store_true")
    parser.add_argument("--seed-local", action="store_true",
                        help="为每种 mood 生成一首兜底曲（首次安装时跑）")
    args = parser.parse_args()

    if args.list_cache:
        for p in sorted(CACHE.glob("*.mp3")):
            print(f"  {p.name}")
        return

    if args.seed_local:
        seed_local_library()
        return

    if not args.output:
        parser.error("需要 --output")

    if args.mood:
        keywords = MOOD_KEYWORDS[args.mood]
        mood = args.mood
    elif args.keywords:
        keywords = [k.strip() for k in args.keywords.split(",")]
        mood = "chill"
    else:
        parser.error("需要 --mood 或 --keywords")

    output = Path(args.output).resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    fetch(mood, keywords, args.duration, output)
    print(f"✓ {output}")


if __name__ == "__main__":
    main()
