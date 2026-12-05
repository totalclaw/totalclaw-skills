---
name: zai-tts
description: |
  通过“uvx zai-tts”命令使用 GLM-TTS 服务进行文本到语音转换，以从文本生成音频。在以下情况下使用：(1) 用户使用“tts”触发器或关键字请求音频/语音输出。 (2) 内容需要说出来而不是阅读（多任务处理、可访问性、播客、驾驶、烹饪）。 (3)使用预先克隆的声音进行语音。
description_en: >-
  Text-to-speech conversion using the GLM-TTS service via the "uvx zai-tts" command to generate audio from text. Use when: (1) the user requests audio/voice output using the "tts" trigger or keyword. (2) content needs to be spoken rather than read (multitasking, accessibility, podcasts, driving, cooking). (3) using a pre-cloned voice for speech.
description_ar: >-
  تحويل النص إلى كلام باستخدام خدمة GLM-TTS عبر أمر "uvx zai-tts" لتوليد صوت من النص. استخدمها في الحالات التالية: (1) يطلب المستخدم مخرجات صوتية/كلامية باستخدام محفّز أو كلمة مفتاحية "tts". (2) يحتاج المحتوى إلى أن يُنطق بدلًا من قراءته (تعدد المهام، إمكانية الوصول، البودكاست، القيادة، الطهي). (3) استخدام صوت مستنسخ مسبقًا للكلام.
description_ms: >-
  Gunakan perkhidmatan GLM-TTS melalui arahan "uvx zai-tts" untuk penukaran teks ke pertuturan bagi menjana audio daripada teks. Gunakan apabila: (1) pengguna meminta output audio/pertuturan menggunakan pencetus atau kata kunci "tts". (2) kandungan perlu diucapkan dan bukan dibaca (multitugas, kebolehcapaian, podcast, memandu, memasak). (3) menggunakan suara yang telah diklon terlebih dahulu untuk pertuturan.
description_vi: >-
  Chuyển văn bản thành giọng nói bằng dịch vụ GLM-TTS thông qua lệnh "uvx zai-tts" để tạo âm thanh từ văn bản. Sử dụng khi: (1) Người dùng yêu cầu đầu ra âm thanh/giọng nói bằng trình kích hoạt hoặc từ khóa "tts". (2) Nội dung cần được nói thay vì đọc (đa nhiệm, khả năng truy cập, podcast, lái xe, nấu ăn). (3) Sử dụng giọng nói đã được nhân bản trước.
homepage: https://github.com/aahl/zai-tts
metadata:
  {
    "openclaw":
      {
        "emoji": "🗣️",
        "requires": { "bins": ["uvx"], "env": ["ZAI_AUDIO_USERID", "ZAI_AUDIO_TOKEN"] },
        "primaryEnv": "ZAI_AUDIO_TOKEN",
        "install":
          [
            {
              "id": "userid",
              "kind": "input",
              "label": "User ID",
              "description": "Login `audio.z.ai` and executing `JSON.parse(localStorage['auth-storage']).state.user.userId` in the console via F12 Developer Tools",
              "secret": false,
              "envVar": "ZAI_AUDIO_USERID",
            },
            {
              "id": "token",
              "kind": "input",
              "label": "Auth Token",
              "description": "Login `audio.z.ai` and executing `JSON.parse(localStorage['auth-storage']).state.token` in the console via F12 Developer Tools",
              "secret": true,
              "envVar": "ZAI_AUDIO_TOKEN",
            },
            {
              "id": "uv-brew",
              "kind": "brew",
              "formula": "uv",
              "bins": ["uvx"],
              "label": "Install uvx (brew)",
            },
            {
              "id": "uv-pip",
              "kind": "pip",
              "formula": "uv",
              "bins": ["uvx"],
              "label": "Install uvx (pip)",
            },
          ],
      },
  }
---

# Zai-TTS

Generate high-quality text-to-speech audio using GLM-TTS service via the `uvx zai-tts` command.
Before using this skill, you need to configure the environment variables `ZAI_AUDIO_USERID` and `ZAI_AUDIO_TOKEN`,
which can be obtained by login `audio.z.ai` and executing `localStorage['auth-storage']` in the console via F12 Developer Tools.

## Usage
```shell
uvx zai-tts -t "{msg}" -o {tempdir}/{filename}.wav
uvx zai-tts -f path/to/file.txt -o {tempdir}/{filename}.wav
```

## Changing speed, volume
```shell
uvx zai-tts -t "{msg}" -o {tempdir}/{filename}.wav --speed 1.5
uvx zai-tts -t "{msg}" -o {tempdir}/{filename}.wav --speed 1.5 --volume 2
```

## Changing the voice
```shell
uvx zai-tts -t "{msg}" -o {tempdir}/{filename}.wav --voice system_002
```

## Available voices
`system_001`: Lila.  A cheerful, standard-pronunciation female voice
`system_002`: Chloe. A gentle, elegant, intelligent female voice
`system_003`: Ethan. A sunny, standard-pronunciation male voice

Retrieve all available voices using shell commands:
```shell
uvx zai-tts -l
```
If you want to use custom voices, please complete voice cloning on the website `audio.z.ai` first.
