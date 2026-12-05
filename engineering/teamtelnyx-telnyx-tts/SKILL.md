---
name: telnyx-tts
description: 使用 Telnyx 文本转语音 API 从文本生成语音音频。当您需要将文本转换为语音、创建语音消息或生成音频内容时使用。
description_en: "Generate speech audio from text using Telnyx text-to-speech API. Use when you need to convert text to speech, create voice messages, or generate audio content."
description_ar: "قم بإنشاء صوت الكلام من النص باستخدام Telnyx تحويل النص إلى كلام API. استخدمه عندما تحتاج إلى تحويل النص إلى كلام، أو إنشاء رسائل صوتية، أو إنشاء محتوى صوتي."
description_ms: "Hasilkan audio pertuturan daripada teks menggunakan Telnyx teks-ke-pertuturan API. Gunakan apabila anda perlu menukar teks kepada pertuturan, mencipta mesej suara atau menghasilkan kandungan audio."
description_vi: "Tạo âm thanh giọng nói từ văn bản bằng Telnyx Text-to-Speech API. Dùng khi bạn cần chuyển văn bản thành giọng nói, tạo tin nhắn thoại hoặc tạo nội dung âm thanh."
metadata: {"openclaw":{"emoji":"🔊","requires":{"bins":["python3"],"env":["TELNYX_API_KEY"]},"primaryEnv":"TELNYX_API_KEY"}}
---

# Telnyx Text-to-Speech

Generate high-quality speech audio from text using the Telnyx TTS API.

## Usage

To convert text to speech, run the script:

```bash
{baseDir}/scripts/telnyx-tts.py "Your text here" -o /tmp/output.mp3
```

The script outputs the path to the generated audio file on success.

## Options

- `-o, --output PATH`: Output file path (default: output.mp3)
- `--voice VOICE`: Voice ID (default: Telnyx.NaturalHD.astra)

## Available Voices

Telnyx provides multiple voice options:

- **Telnyx NaturalHD**: Premium voices with refined prosody
  - `Telnyx.NaturalHD.astra` (default)
  - `Telnyx.NaturalHD.luna`
  - `Telnyx.NaturalHD.andersen_johan`
- **Telnyx KokoroTTS**: Budget-friendly for high-volume
  - `Telnyx.KokoroTTS.af`
  - `Telnyx.KokoroTTS.am`

## Example

Generate speech and return as media:

```bash
{baseDir}/scripts/telnyx-tts.py "Hello! This is a test of Telnyx text to speech." -o /tmp/tts-output.mp3
```

Then return the audio file:
```
MEDIA: /tmp/tts-output.mp3
```

For Telegram voice notes, the audio will be sent as a voice message.

## Environment

Requires `TELNYX_API_KEY` environment variable to be set.
