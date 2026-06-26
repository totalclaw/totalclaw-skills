#!/usr/bin/env python3
"""
whisper.cpp 封装：视频/音频 → 带时间戳的转写 JSON。

用法:
    # 直接转视频（自动抽音轨）
    python3 transcribe.py --input video.mp4 --output transcript.json

    # 转音频
    python3 transcribe.py --input audio.mp3 --output transcript.json

    # 指定模型大小（默认从 config.json 读）
    python3 transcribe.py --input video.mp4 --model medium --output out.json

    # 指定语言（默认 auto 检测；中文 zh 准确度更高）
    python3 transcribe.py --input video.mp4 --lang zh --output out.json

输出 JSON:
    {
      "language": "zh",
      "text": "完整文本",
      "segments": [
        {"id": 0, "start": 0.0, "end": 3.2, "text": "片段一"},
        ...
      ]
    }
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib import FFMPEG, cache_dir, load_config as lib_load_config

CACHE = cache_dir("whisper")

# whisper.cpp 官方模型下载地址（Hugging Face）
MODEL_URLS = {
    "tiny":     "https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-tiny.bin",
    "base":     "https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-base.bin",
    "small":    "https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-small.bin",
    "medium":   "https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-medium.bin",
    "large-v3": "https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-large-v3.bin",
}


def load_config() -> dict:
    return lib_load_config()


def find_whisper_cli() -> str:
    """找 whisper.cpp 可执行文件。"""
    for name in ("whisper-cli", "whisper-cpp", "main"):
        p = shutil.which(name)
        if p:
            return p
    raise RuntimeError(
        "未找到 whisper.cpp。请安装：brew install whisper-cpp"
    )


def model_path(name: str) -> Path:
    if name not in MODEL_URLS:
        raise ValueError(f"未知模型: {name}（可选: {list(MODEL_URLS)}）")
    return CACHE / f"ggml-{name}.bin"


def download_model(name: str):
    """下载 whisper.cpp 模型到 cache/whisper/。"""
    path = model_path(name)
    if path.exists():
        return path
    url = MODEL_URLS[name]
    print(f"[i] 下载 whisper 模型 {name}（首次较慢）...", file=sys.stderr)
    tmp = path.with_suffix(".tmp")
    with urllib.request.urlopen(url) as r:
        total = int(r.headers.get("Content-Length", 0))
        with tmp.open("wb") as f:
            shown_mb = 0
            while True:
                chunk = r.read(1024 * 1024)
                if not chunk:
                    break
                f.write(chunk)
                done = f.tell()
                mb = done // (1024 * 1024)
                if mb >= shown_mb + 10:
                    shown_mb = mb
                    if total:
                        print(f"    {mb}MB / {total // (1024*1024)}MB", file=sys.stderr)
    tmp.rename(path)
    return path


def extract_audio(input_path: str, output_wav: str):
    """从视频/音频抽 16kHz 单声道 wav（whisper.cpp 标准输入格式）。"""
    cmd = [
        FFMPEG, "-y", "-i", input_path,
        "-ar", "16000", "-ac", "1", "-c:a", "pcm_s16le",
        output_wav,
    ]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stderr, file=sys.stderr)
        raise RuntimeError("ffmpeg 抽音轨失败")


def run_whisper(cli: str, wav: str, model: str, lang: str, out_prefix: str):
    """跑 whisper.cpp，输出 JSON。"""
    cmd = [
        cli,
        "-m", str(model_path(model)),
        "-f", wav,
        "-of", out_prefix,        # 输出文件前缀
        "-oj",                     # 输出 JSON
        "--no-prints",             # 减少噪音
    ]
    if lang != "auto":
        cmd += ["-l", lang]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stdout, file=sys.stderr)
        print(r.stderr, file=sys.stderr)
        raise RuntimeError(f"whisper.cpp 失败（返回码 {r.returncode}）")


def parse_whisper_json(json_path: str) -> dict:
    """把 whisper.cpp 的输出 JSON 转成我们的标准格式。"""
    raw = json.loads(Path(json_path).read_text())
    # whisper.cpp 格式: { result: {language}, transcription: [{ timestamps:{from,to}, text }] }
    language = raw.get("result", {}).get("language", "")
    segments = []
    full_text = []
    for i, seg in enumerate(raw.get("transcription", [])):
        ts = seg.get("offsets", {})
        # whisper.cpp 时间戳是毫秒
        start = ts.get("from", 0) / 1000.0
        end = ts.get("to", 0) / 1000.0
        text = seg.get("text", "").strip()
        segments.append({"id": i, "start": start, "end": end, "text": text})
        full_text.append(text)
    return {
        "language": language,
        "text": " ".join(full_text),
        "segments": segments,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="视频或音频文件")
    parser.add_argument("--output", required=True, help="输出 JSON 路径")
    parser.add_argument("--model", default="", help="tiny/base/small/medium/large-v3")
    parser.add_argument("--lang", default="auto", help="语言代码，如 zh / en / ja，默认自动")
    args = parser.parse_args()

    cfg = load_config()
    model = args.model or cfg.get("whisper_model", "medium")

    cli = find_whisper_cli()
    download_model(model)

    input_path = str(Path(args.input).resolve())
    output_path = Path(args.output).resolve()
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="transcribe_") as tmp:
        wav = str(Path(tmp) / "audio.wav")
        print(f"[i] 抽音轨...", file=sys.stderr)
        extract_audio(input_path, wav)

        print(f"[i] 转写（模型 {model}, 语言 {args.lang}）...", file=sys.stderr)
        prefix = str(Path(tmp) / "out")
        run_whisper(cli, wav, model, args.lang, prefix)

        result = parse_whisper_json(prefix + ".json")
        output_path.write_text(json.dumps(result, ensure_ascii=False, indent=2))

    print(f"✓ {output_path} ({len(result['segments'])} 段)")


if __name__ == "__main__":
    main()
