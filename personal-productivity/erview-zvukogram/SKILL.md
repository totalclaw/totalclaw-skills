---
name: zvukogram
description: 通过具有 SSML 支持的 Zvukogram API 进行文本转语音。当您需要从文本生成语音、创建播客、语音通知或处理音频时使用。支持速度控制、重音标记、英文单词转录、音频片段合并。
description_en: "Text-to-speech via Zvukogram API with SSML support. Use when you need to generate speech from text, create podcasts, voice notifications, or process audio. Supports speed control, accent marks, English word transcription, and audio clip merging."
description_ar: "تحويل النص إلى كلام عبر Zvukogram API مع دعم SSML. استخدمه عندما تحتاج إلى إنشاء كلام من النص، أو إنشاء ملفات بودكاست، أو إشعارات صوتية، أو معالجة الصوت. يدعم التحكم في السرعة وعلامات التشكيل ونسخ الكلمات الإنجليزية ودمج المقاطع الصوتية."
description_ms: "Teks ke pertuturan melalui Zvukogram API dengan sokongan SSML. Gunakan apabila anda perlu menjana pertuturan daripada teks, mencipta podcast, pemberitahuan suara atau memproses audio. Menyokong kawalan kelajuan, penanda aksen, transkripsi perkataan Inggeris, penggabungan segmen audio."
description_vi: "Chuyển văn bản thành giọng nói thông qua Zvukogram API có hỗ trợ SSML. Sử dụng khi bạn cần tạo giọng nói từ văn bản, tạo podcast, thông báo bằng giọng nói hoặc xử lý âm thanh. Hỗ trợ điều khiển tốc độ, dấu trọng âm, phiên âm từ tiếng Anh, hợp nhất đoạn âm thanh."
requires:
  env: [ZVUKOGRAM_TOKEN, ZVUKOGRAM_EMAIL]
  credentials: zvukogram_api
---

# Zvukogram TTS

Speech generation via Zvukogram API with SSML markup support.

## Requirements

To use this skill, you need:
- **Zvukogram API token** — get it at https://zvukogram.com/
- **Zvukogram account email**

### Setup

Create file `~/.config/zvukogram/config.json`:
```bash
mkdir -p ~/.config/zvukogram
```

```json
{
  "token": "your_api_token_here",
  "email": "your_email@example.com"
}
```

Or use environment variables:
```bash
export ZVUKOGRAM_TOKEN=your_api_token_here
export ZVUKOGRAM_EMAIL=your_email@example.com
```

## Quick Start

```bash
# Simple TTS
python3 scripts/tts.py --text "Hello, world!" --voice Алена --output hello.mp3

# With +20% speed
python3 scripts/tts.py --text "Fast text" --voice Алена --speed 1.2 --output fast.mp3

# Check balance
python3 scripts/balance.py
```

## Features

- **TTS generation** — text to speech
- **SSML support** — stress marks, pauses, speed
- **Audio merging** — combine fragments via ffmpeg
- **Transcription** — proper pronunciation of English words

## SSML Markup

### Stress Marks
Use `+` before stressed vowel:
```
З+амок — stress on "a"
зам+ок — stress on "o"
```

### Aliases (Transcription)
```xml
<sub alias="Оупен Эй Ай">OpenAI</sub>
<sub alias="Самсунг">Samsung</sub>
<sub alias="Ал+ьтман">Альтман</sub>
```

### Speed
```xml
<prosody rate="1.2">20% faster</prosody>
<prosody rate="fast">Fast text</prosody>
```

### Pauses
```xml
<break time="500ms"/>
```

## Available Voices

- **Алена** — female, neutral (recommended)
- **Андрей** — male, neutral (recommended)
- **Александра** — female, soft
- **Антон** — male, business

Full list: see [references/VOICES.md](references/VOICES.md)

## Examples

See [references/EXAMPLES.md](references/EXAMPLES.md) for:
- Dialogs and podcasts
- News voiceover
- Voice notifications
- Long texts

## Transcription

See [references/TRANSCRIPTION.md](references/TRANSCRIPTION.md) for proper pronunciation:
- OpenAI → Оупен Эй Ай
- GPT → Джи Пи Ти
- Samsung → Самсунг
- Altman → Ал+ьтман

## SSML Reference

- Full, agent-readable reference (recommended): [references/SSML.md](references/SSML.md)
- Quick lookup: [references/SSML_CHEATSHEET.md](references/SSML_CHEATSHEET.md)
- Official Zvukogram SSML docs: https://zvukogram.com/node/ssml/

## Troubleshooting

See [references/TROUBLESHOOTING.md](references/TROUBLESHOOTING.md) for:
- API errors
- Audio issues
- Diagnostics

## API Limitations

- Max 1000 characters per request (`/text`)
- Up to 1M characters via `/longtext`
- Do not rely on `<voice>` / `<speak>` wrappers for API usage. For multi-voice, generate and merge fragments (one request per voice).

## Links

- API docs: https://zvukogram.com/node/api/
- Voice rating: https://zvukogram.com/rating/
- Support: https://t.me/zvukogram
