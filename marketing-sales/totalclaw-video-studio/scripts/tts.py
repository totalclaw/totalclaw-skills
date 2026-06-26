#!/usr/bin/env python3
"""
统一 TTS 入口。

优先 Index-TTS-2（音色稳定，单句 ~1-2s），失败/未装则降级 ChatTTS（对话感强，~5-10s）。
都本地，零 API key。

用法:
    # 单句生成
    python3 tts.py --text "你好世界" --output out.mp3

    # 指定引擎
    python3 tts.py --text "你好" --engine chattts --output out.mp3

    # 批量按句生成（输入 JSON: [{"id":"01","text":"..."}, ...]）
    python3 tts.py --script script.json --output-dir audio/

    # 列出可用引擎
    python3 tts.py --list-engines

输出: mp3。同一段文本结果按 sha1 缓存在 cache/tts/。
"""

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib import FFMPEG, FFPROBE, cache_dir, load_config as lib_load_config

CACHE = cache_dir("tts")


def load_config() -> dict:
    return lib_load_config()


def cache_key(text: str, engine: str, voice: str) -> Path:
    h = hashlib.sha1(f"{engine}|{voice}|{text}".encode("utf-8")).hexdigest()[:16]
    return CACHE / f"{engine}_{h}.mp3"


# ---------- Index-TTS-2 ----------

def have_indextts() -> bool:
    try:
        import indextts  # noqa: F401
        return True
    except ImportError:
        return False


def synth_indextts(text: str, output: Path, voice: str = "default"):
    """用 Index-TTS-2 生成。"""
    import torch
    from indextts.infer_v2 import IndexTTS2

    device = "mps" if torch.backends.mps.is_available() else "cpu"
    # DeepSpeed 在 Mac 上不可用
    tts = IndexTTS2(
        cfg_path=os.environ.get("INDEXTTS_CFG", "checkpoints/config.yaml"),
        model_dir=os.environ.get("INDEXTTS_MODEL_DIR", "checkpoints"),
        use_fp16=False,
        device=device,
        use_deepspeed=False,
    )
    # voice 可以是参考音频路径；没有就用内置默认音色
    ref_audio = voice if Path(voice).exists() else None

    tmp_wav = output.with_suffix(".wav")
    tts.infer(
        spk_audio_prompt=ref_audio,
        text=text,
        output_path=str(tmp_wav),
    )
    # wav → mp3
    subprocess.run(
        [FFMPEG, "-y", "-i", str(tmp_wav),
         "-codec:a", "libmp3lame", "-b:a", "192k", str(output)],
        check=True, capture_output=True,
    )
    tmp_wav.unlink(missing_ok=True)


# ---------- ChatTTS ----------

def have_chattts() -> bool:
    try:
        import ChatTTS  # noqa: F401
        return True
    except ImportError:
        return False


def synth_chattts(text: str, output: Path, voice: str = "default"):
    """用 ChatTTS 生成。"""
    import ChatTTS
    import torch
    import torchaudio

    chat = ChatTTS.Chat()
    chat.load(compile=False, device=("mps" if torch.backends.mps.is_available() else "cpu"))

    # voice 是 seed 数字，用来锁定同一说话人
    try:
        seed = int(voice) if voice.isdigit() else 1234
    except (AttributeError, ValueError):
        seed = 1234
    torch.manual_seed(seed)
    rand_spk = chat.sample_random_speaker()

    params = ChatTTS.Chat.InferCodeParams(spk_emb=rand_spk)
    wavs = chat.infer([text], params_infer_code=params)

    tmp_wav = output.with_suffix(".wav")
    torchaudio.save(str(tmp_wav), torch.from_numpy(wavs[0]).unsqueeze(0), 24000)

    subprocess.run(
        [FFMPEG, "-y", "-i", str(tmp_wav),
         "-codec:a", "libmp3lame", "-b:a", "192k", str(output)],
        check=True, capture_output=True,
    )
    tmp_wav.unlink(missing_ok=True)


# ---------- 调度 ----------

ENGINES = {
    "index-tts-2": (have_indextts, synth_indextts),
    "chattts":     (have_chattts,  synth_chattts),
}


def synth(text: str, output: Path, engine: str = "auto", voice: str = "default",
          force: bool = False) -> Path:
    """返回最终 mp3 路径（可能来自缓存）。"""
    cfg = load_config()
    if engine == "auto":
        engine = cfg.get("tts_engine", "index-tts-2")

    # 缓存
    cached = cache_key(text, engine, voice)
    if cached.exists() and not force:
        shutil.copy(cached, output)
        return output

    # 自动降级
    if engine not in ENGINES:
        raise ValueError(f"未知引擎: {engine}（可选: {list(ENGINES)}）")
    have, do = ENGINES[engine]
    if not have():
        # 尝试备选
        for alt, (alt_have, alt_do) in ENGINES.items():
            if alt != engine and alt_have():
                print(f"[!] {engine} 未安装，降级到 {alt}", file=sys.stderr)
                engine, do = alt, alt_do
                cached = cache_key(text, engine, voice)
                if cached.exists() and not force:
                    shutil.copy(cached, output)
                    return output
                break
        else:
            raise RuntimeError(
                f"未找到可用 TTS 引擎。请运行: pip install indextts  或  pip install ChatTTS"
            )

    output.parent.mkdir(parents=True, exist_ok=True)
    do(text, output, voice)
    # 写缓存
    shutil.copy(output, cached)
    return output


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--text", help="单句文本")
    parser.add_argument("--script", help="JSON 文件，格式 [{id, text}, ...]")
    parser.add_argument("--output", help="单句输出 mp3 路径")
    parser.add_argument("--output-dir", help="批量输出目录（与 --script 配合）")
    parser.add_argument("--engine", default="auto",
                        choices=["auto", "index-tts-2", "chattts"])
    parser.add_argument("--voice", default="default",
                        help="Index-TTS-2: 参考音频路径; ChatTTS: 数字 seed")
    parser.add_argument("--force", action="store_true", help="忽略缓存")
    parser.add_argument("--list-engines", action="store_true")
    parser.add_argument("--json", action="store_true",
                        help="输出 JSON 结果（含每段时长）")
    args = parser.parse_args()

    if args.list_engines:
        for name, (have, _) in ENGINES.items():
            mark = "✓" if have() else "✗"
            print(f"  {mark}  {name}")
        return

    if args.script and args.output_dir:
        script = json.loads(Path(args.script).read_text())
        out_dir = Path(args.output_dir)
        out_dir.mkdir(parents=True, exist_ok=True)
        results = []
        for item in script:
            seg_id = item["id"]
            text = item["text"]
            output = out_dir / f"{seg_id}.mp3"
            print(f"  [{seg_id}] {text[:30]}...", file=sys.stderr)
            synth(text, output, engine=args.engine, voice=args.voice, force=args.force)
            # 拿时长
            r = subprocess.run(
                [FFPROBE, "-v", "error", "-show_entries", "format=duration",
                 "-of", "csv=p=0", str(output)],
                capture_output=True, text=True, check=True,
            )
            duration = float(r.stdout.strip())
            results.append({"id": seg_id, "text": text, "path": str(output),
                            "duration": duration})
        if args.json:
            print(json.dumps(results, ensure_ascii=False, indent=2))
        return

    if not args.text or not args.output:
        parser.error("需要 --text 和 --output（单句模式），或 --script 和 --output-dir（批量）")

    output = Path(args.output)
    synth(args.text, output, engine=args.engine, voice=args.voice, force=args.force)
    r = subprocess.run(
        [FFPROBE, "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(output)],
        capture_output=True, text=True, check=True,
    )
    duration = float(r.stdout.strip())
    print(f"✓ {output} ({duration:.2f}s)")


if __name__ == "__main__":
    main()
