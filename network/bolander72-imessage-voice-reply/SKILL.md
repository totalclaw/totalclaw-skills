---
name: imessage-voice-reply
version: 1.0.1
description: |
  使用本地 Kokoro-ONNX TTS 在 iMessage 中发送语音消息回复。生成与波形内联播放的原生 iMessage 语音气泡 (CAF/Opus)，而不是文件附件。当在 iMessage 中接收语音消息并想要通过语音回复、启用语音间 iMessage 对话或发送音频响应时使用。零成本——所有 TTS 在本地运行。需要在 OpenClaw 中配置 BlueBubbles 通道。
description_en: "Send voice message replies in iMessage using local Kokoro-ONNX TTS. Generates native iMessage voice bubbles (CAF/Opus) that play inline with the waveform, rather than file attachments. Use when receiving voice messages in iMessage and wanting to reply by voice, enabling voice-to-voice iMessage conversations, or sending audio responses. Zero cost — all TTS runs locally. Requires the BlueBubbles channel configured in OpenClaw."
description_ar: "أرسل ردودًا صوتية في iMessage باستخدام Kokoro-ONNX TTS المحلي. أنشئ فقاعات صوتية أصلية في iMessage (CAF/Opus) تُشغّل مضمّنة مع الموجة الصوتية بدلًا من مرفقات الملفات. استخدمه عند تلقي رسالة صوتية في iMessage والرغبة في الرد بالصوت أو تمكين محادثات iMessage الصوتية أو إرسال ردود صوتية. بتكلفة صفرية — كل TTS يعمل محليًا. يتطلب قناة BlueBubbles مهيأة في OpenClaw."
description_ms: "Gunakan Kokoro-ONNX TTS tempatan untuk menghantar balasan mesej suara dalam iMessage. Menjana gelembung suara iMessage asli (CAF/Opus) yang dimainkan sebaris dengan bentuk gelombang, bukan lampiran fail. Digunakan apabila menerima mesej suara dalam iMessage dan ingin membalas melalui suara, mendayakan Sembang iMessage antara suara atau menghantar respons audio. Kos sifar—semua TTS berjalan secara tempatan. Memerlukan saluran BlueBubbles dikonfigurasikan dalam OpenClaw."
description_vi: "Sử dụng Kokoro-ONNX TTS cục bộ để gửi trả lời bằng tin nhắn thoại trong iMessage. Tạo bong bóng thoại iMessage gốc (CAF/Opus) phát nội tuyến với dạng sóng, thay vì tệp đính kèm. Dùng khi nhận tin nhắn thoại trong iMessage và muốn trả lời bằng giọng nói, bật Trò chuyện iMessage giữa các tin nhắn thoại hoặc gửi phản hồi âm thanh. Không tốn phí — mọi TTS chạy cục bộ. Cần cấu hình kênh BlueBubbles trong OpenClaw."

---

# iMessage Voice Reply

Generate and send native iMessage voice messages using local Kokoro TTS. Voice messages appear as inline playable bubbles with waveforms — identical to voice messages recorded in Messages.app.

## How It Works

```
Your text response → Kokoro TTS (local) → afconvert (native Apple encoder) → CAF/Opus → BlueBubbles → iMessage voice bubble
```

## Setup

```bash
bash ${baseDir}/scripts/setup.sh
```

Installs: kokoro-onnx, soundfile, numpy. Downloads Kokoro models (~136MB) to `~/.cache/kokoro-onnx/`.

Requires: BlueBubbles channel configured in OpenClaw (`channels.bluebubbles`).

## Generating and Sending a Voice Reply

### Step 1: Generate audio

Write the response text to a temp file, then pass it via `--text-file` to avoid shell injection:

```bash
echo "Your response text here" > /tmp/voice_text.txt
${baseDir}/.venv/bin/python ${baseDir}/scripts/generate_voice_reply.py --text-file /tmp/voice_text.txt --output /tmp/voice_reply.caf
```

Alternatively, pass text directly (ensure proper shell escaping):

```bash
${baseDir}/.venv/bin/python ${baseDir}/scripts/generate_voice_reply.py --text "Your response text here" --output /tmp/voice_reply.caf
```

Options:
- `--voice af_heart` — Kokoro voice (default: af_heart)
- `--speed 1.15` — Playback speed (default: 1.15)
- `--lang en-us` — Language code (default: en-us)

**Security note:** The Python script uses argparse and subprocess.run with list arguments (no shell=True). Input is handled safely within the script. When calling from a shell, prefer `--text-file` for untrusted input to avoid shell metacharacter issues.

### Step 2: Send via BlueBubbles

Use the `message` tool:

```json
{
  "action": "sendAttachment",
  "channel": "bluebubbles",
  "target": "+1XXXXXXXXXX",
  "path": "/tmp/voice_reply.caf",
  "filename": "Audio Message.caf",
  "contentType": "audio/x-caf",
  "asVoice": true
}
```

**Critical parameters for native voice bubble:**
- `filename` must be `"Audio Message.caf"`
- `contentType` must be `"audio/x-caf"`
- `asVoice` must be `true`

All three are required for iMessage to render the message as an inline voice bubble with waveform instead of a file attachment.

## Voice Options

| Language | Female | Male |
|----------|--------|------|
| English | af_heart ⭐ | am_puck |
| Spanish | ef_dora | em_alex |
| French | ff_siwis | — |
| Japanese | jf_alpha | jm_beta |
| Chinese | zf_xiaobei | zm_yunjian |

## When to Reply with Voice

Reply with a voice message when:
- The user sent you a voice message (voice-for-voice)
- The user explicitly asks for an audio/voice response

Always include a text reply alongside the voice message for accessibility.

## Audio Format

- **macOS:** CAF container, Opus codec, 48kHz mono, 32kbps — encoded by Apple's native `afconvert`. Identical to what Messages.app produces.
- **Fallback:** MP3 via ffmpeg (works but may not render as native voice bubble on all iMessage versions).

## Cost

$0. Kokoro TTS runs entirely locally. No API calls for voice generation.

## Troubleshooting

**Voice message shows as file attachment** — Ensure all three parameters are set: `filename="Audio Message.caf"`, `contentType="audio/x-caf"`, `asVoice=true`.

**First word clipped** — The script prepends 150ms silence automatically. If still clipped, increase the silence pad in the script.

**Kokoro model not found** — Run `bash ${baseDir}/scripts/setup.sh`.

**afconvert not found** — Only available on macOS. Script falls back to ffmpeg/MP3 on Linux.
