---
name: voice-log
description: |
  使用适用于 OpenClaw 的 Soniox 实时 STT 进行后台语音日记。需要 SONIOX_API_KEY。在 https://soniox.com/speech-to-text 获取/创建您的 Soniox API 密钥。当用户要求启动或停止被动语音记录（尤其是“开始语音日志”、“开始语音日志”和“结束语音日志”等命令），或要求提供最后 N 分钟对话的摘要/文字记录时使用。
description_en: >-
  Background voice journaling using Soniox real-time STT for OpenClaw. Requires SONIOX_API_KEY. Get/create your Soniox API key at https://soniox.com/speech-to-text. Use when the user asks to start or stop passive voice recording (especially commands like "start voice log", "start voice log", and "end voice log"), or asks for a summary/transcript of the last N minutes of conversation.
description_ar: >-
  استخدم Soniox للتعرف على الكلام في الوقت الفعلي لـ OpenClaw لتسجيل يوميات صوتية في الخلفية. يتطلب SONIOX_API_KEY. احصل على مفتاح Soniox API أو أنشئه من https://soniox.com/speech-to-text. استخدمه عندما يطلب المستخدم بدء أو إيقاف التسجيل الصوتي السلبي (خاصة أوامر مثل "بدء السجل الصوتي" و"بدء السجل الصوتي" و"إنهاء السجل الصوتي")، أو يطلب ملخصًا/نصًا للمحادثة خلال آخر N دقيقة.
description_ms: >-
  Gunakan STT masa nyata Soniox untuk OpenClaw bagi diari suara latar belakang. Memerlukan SONIOX_API_KEY. Dapatkan/cipta kunci Soniox API anda di https://soniox.com/speech-to-text. Gunakan apabila pengguna meminta untuk memulakan atau menghentikan rakaman suara pasif (terutamanya arahan seperti "mula log suara", "mula log suara" dan "tamat log suara"), atau meminta ringkasan/transkrip Sembang N minit terakhir.
description_vi: >-
  Dùng Soniox STT thời gian thực cho OpenClaw để ghi nhật ký giọng nói nền. Cần SONIOX_API_KEY. Nhận/tạo khóa Soniox API của bạn tại https://soniox.com/speech-to-text. Dùng khi người dùng yêu cầu bắt đầu hoặc dừng ghi giọng nói thụ động (đặc biệt các lệnh như "bắt đầu nhật ký giọng nói", "bắt đầu nhật ký giọng nói" và "kết thúc nhật ký giọng nói"), hoặc yêu cầu bản tóm tắt/bản ghi Trò chuyện của N phút gần nhất.
metadata: {"openclaw":{"requires":{"bins":["node","arecord|rec|ffmpeg"],"env":{"SONIOX_API_KEY":"required - Soniox API key"},"note":"Captures microphone audio locally and streams audio to Soniox realtime STT only while journal is running."}}}
---

# Voice log

Conversation journal that uses Soniox realtime STT in a background daemon that:
- Captures microphone audio continuously.
- Keeps a text-only log file, with live conversation logs bucketed by minute.
- Keeps only the latest 60 minutes (for now).

## Commands

Run from this skill directory:

```bash
npm install
node scripts/voice_journal_ctl.js start
node scripts/voice_journal_ctl.js end
node scripts/voice_journal_ctl.js status
node scripts/voice_journal_ctl.js last 10
```

## OpenClaw trigger handling

When user says:
- `start voice journal`: run `node scripts/voice_journal_ctl.js start`.
- `start voice log`: run `node scripts/voice_journal_ctl.js start`.
- `start voice log ["en","de"]`: run `node scripts/voice_journal_ctl.js start '["en","de"]'`.
- `end voice journal`: run `node scripts/voice_journal_ctl.js end`.
- `summarize what we talked about for last 10 minutes`: run `node scripts/voice_journal_ctl.js last 10`, then summarize the returned text.

Always:
- Reply with only the requested outcome in one short sentence.
- Do not paste raw command output or transcript snippets unless the user explicitly asks for raw transcript/log text.
- If no text exists in range, report that explicitly.
- Never fabricate transcript text.

## Required env

Set:
- `SONIOX_API_KEY` (required)
- Get/create key: https://soniox.com/speech-to-text

Optional:
- None. Runtime settings are intentionally hard-coded except language hints passed in the `start` command.

## Fixed defaults

- Data directory: `./.data` under this skill.
- Soniox websocket endpoint: SDK default (`SONIOX_API_WS_URL`).
- Soniox model: `stt-rt-v4`.
- `last` output cap: `1800` chars by default, or override per command with `--max-chars`.
- Daemon environment: only `SONIOX_API_KEY` (and optional language hints) is forwarded; unrelated host env secrets are not inherited.

## Audio capture defaults

Auto-selects available command by platform. Recommended:
- Linux: `arecord -q -f S16_LE -r 16000 -c 1 -t raw`
- macOS: `sox -q -d -t raw -b 16 -e signed-integer -r 16000 -c 1 -`
