---
name: openai-whisper
description: Local speech-to-text with the Whisper CLI (no API key).
description_zh: "使用Whisper CLI进行本地语音转文字（无需API密钥）。"
description_ar: "تحويل الكلام إلى نص محليًا باستخدام Whisper CLI (بدون مفتاح API)."
description_ms: "Pertuturan-ke-teks setempat dengan Whisper CLI (tanpa kunci API)."
description_vi: "Chuyển giọng nói thành văn bản cục bộ với Whisper CLI (không cần API key)."
homepage: https://openai.com/research/whisper
metadata: {"clawdbot":{"emoji":"🎙️","requires":{"bins":["whisper"]},"install":[{"id":"brew","kind":"brew","formula":"openai-whisper","bins":["whisper"],"label":"Install OpenAI Whisper (brew)"}]}}
---

# Whisper (CLI)

Use `whisper` to transcribe audio locally.

Quick start
- `whisper /path/audio.mp3 --model medium --output_format txt --output_dir .`
- `whisper /path/audio.m4a --task translate --output_format srt`

Notes
- Models download to `~/.cache/whisper` on first run.
- `--model` defaults to `turbo` on this install.
- Use smaller models for speed, larger for accuracy.
