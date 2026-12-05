---
name: feishu-voice-assistant
description: 使用 Duby TTS 向飞书聊天发送语音消息（音频）。
description_en: "Use Duby TTS to send voice messages (audio) to Feishu Chat."
description_ar: "استخدم Duby TTS لإرسال رسائل صوتية (صوتية) إلى Feishu Chat."
description_ms: "Hantar mesej suara (audio) ke sembang Feishu menggunakan Duby TTS."
description_vi: "Gửi tin nhắn thoại (âm thanh) đến trò chuyện Feishu bằng Duby TTS."
tags: [feishu, voice, tts, audio]
---

# Feishu Voice Assistant

Generate speech from text using Duby AI and send it as a native voice message (audio) to Feishu.

## Usage

### Send a Voice Message
```bash
node skills/feishu-voice-assistant/index.js --text "Hello, this is a voice message!" --target "$TARGET_USER_ID"
```

### Options
- `--text`: The text to convert to speech.
- `--target`: The Feishu user ID (`ou_...`) or chat ID (`oc_...`).
- `--voice`: (Optional) Duby Voice ID. Default is Xinduo.

## Dependencies
- `duby`: For TTS generation.
- `feishu-common`: For API authentication.
- `form-data`: For file uploads.

## Configuration
Requires `DUBY_API_KEY` and Feishu credentials in `.env`.
