---
name: telnyx-stt
description: 使用 Telnyx Speech-to-Text API 将音频文件转录为文本。当您需要将录音、语音消息或语音内容转换为文本时使用。
description_en: "Transcribe audio files to text using Telnyx Speech-to-Text API. Use when you need to convert recordings, voice messages or voice content to text."
description_ar: "قم بنسخ الملفات الصوتية إلى نص باستخدام Telnyx Speech-to-Text API. استخدمه عندما تحتاج إلى تحويل التسجيلات أو الرسائل الصوتية أو المحتوى الصوتي إلى نص."
description_ms: "Transkripsikan fail audio kepada teks menggunakan Telnyx Speech-to-Text API. Gunakan apabila anda perlu menukar rakaman, mesej suara atau kandungan pertuturan kepada teks."
description_vi: "Chuyển tệp âm thanh thành văn bản bằng Telnyx Speech-to-Text API. Dùng khi bạn cần chuyển bản ghi âm, tin nhắn thoại hoặc nội dung giọng nói thành văn bản."
metadata: {"openclaw":{"emoji":"🎤","requires":{"bins":["python3"],"env":["TELNYX_API_KEY"]},"primaryEnv":"TELNYX_API_KEY"}}
---

# Telnyx Speech-to-Text

Transcribe audio files to text using the Telnyx STT API (powered by Whisper).

## Usage

To transcribe an audio file, run:

```bash
{baseDir}/scripts/telnyx-stt.py /path/to/audio.mp3
```

The script outputs the transcribed text to stdout.

## Supported Formats

- MP3
- WAV
- OGG
- M4A
- WebM

## Example

```bash
{baseDir}/scripts/telnyx-stt.py /tmp/voice-message.ogg
```

Output:
```
Hello, this is a test transcription.
```

## Environment

Requires `TELNYX_API_KEY` environment variable to be set.
