---
name: openai-whisper
description: 使用 Whisper CLI 进行本地语音转文本（无 API 密钥）。
description_en: "Use Whisper CLI for native speech-to-text (without API key)."
description_ar: "استخدم Whisper CLI لتحويل الكلام الأصلي إلى نص (بدون مفتاح API)."
description_ms: "Guna Whisper CLI untuk penukaran pertuturan ke teks secara setempat (tanpa kunci API)."
description_vi: "Sử dụng Whisper CLI để chuyển giọng nói thành văn bản cục bộ (không cần khóa API)."
homepage: https://openai.com/research/whisper
metadata:
  {
    "openclaw":
      {
        "emoji": "🎙️",
        "requires": { "bins": ["whisper"] },
        "install":
          [
            {
              "id": "brew",
              "kind": "brew",
              "formula": "openai-whisper",
              "bins": ["whisper"],
              "label": "Install OpenAI Whisper (brew)",
            },
          ],
      },
  }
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
