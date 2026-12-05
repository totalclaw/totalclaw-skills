---
name: voice-recognition
description: 使用 OpenAI Whisper CLI 进行本地语音转文本。支持中文、英文等100多种语言，并提供翻译和摘要。
description_en: "Use OpenAI Whisper CLI for native speech-to-text. Supports more than 100 languages ​​including Chinese and English, and provides translation and summary."
description_ar: "استخدم OpenAI Whisper CLI لتحويل الكلام الأصلي إلى نص. يدعم أكثر من 100 لغة بما في ذلك الصينية والإنجليزية، ويوفر الترجمة والملخص."
description_ms: "Gunakan OpenAI Whisper CLI untuk pertuturan-ke-teks setempat. Menyokong lebih 100 bahasa termasuk Cina, Inggeris dan menyediakan terjemahan serta ringkasan."
description_vi: "Sử dụng OpenAI Whisper CLI để chuyển giọng nói thành văn bản cục bộ. Hỗ trợ hơn 100 ngôn ngữ bao gồm tiếng Trung, tiếng Anh, đồng thời cung cấp tính năng dịch và tóm tắt."
version: 1.0.0
---

# Voice Recognition (Whisper)

Local speech-to-text with OpenAI Whisper CLI.

## Features

- **Local processing** - No API key needed, free
- **Multi-language** - Chinese, English, 100+ languages
- **Translation** - Translate to English
- **Summarization** - Generate quick summary

## Usage

### Basic

```bash
# Chinese recognition
python3 /Users/liyi/.openclaw/workspace/scripts/voice识别_升级版.py audio.m4a

# Force Chinese
python3 /Users/liyi/.openclaw/workspace/scripts/voice识别_升级版.py audio.m4a --zh

# English recognition  
python3 /Users/liyi/.openclaw/workspace/scripts/voice识别_升级版.py audio.m4a --en

# Translate to English
python3 /Users/liyi/.openclaw/workspace/scripts/voice识别_升级版.py audio.m4a --translate

# With summary
python3 /Users/liyi/.openclaw/workspace/scripts/voice识别_升级版.py audio.m4a --summarize
```

### Quick Command (add to ~/.zshrc)

```bash
alias voice="python3 /Users/liyi/.openclaw/workspace/scripts/voice识别_升级版.py"
```

Then use:

```bash
voice ~/Downloads/audio.m4a --zh
```

## Requirements

- OpenAI Whisper CLI: `brew install openai-whisper`
- Python 3.10+

## Files

- `scripts/voice识别_升级版.py` - Main script
- `scripts/voice_tool_README.md` - Documentation

## Supported Formats

- MP3, M4A, WAV, OGG, FLAC, WebM

## Language Support

100+ languages including:
- Chinese (zh)
- English (en)
- Japanese (ja)
- Korean (ko)
- And more...

## Notes

- Default model: `medium` (balance of speed and accuracy)
- First run downloads model to `~/.cache/whisper`
- Processing time varies by audio length and model size
