---
name: telegram-multilingual-voice-reply
description: |
  OpenClaw 的智能电报回复工作流程：如果用户发送文本，则用文本回复；如果用户发送语音注释/音频，则使用已安装的 mlx_audio（Apple Silicon 上默认的 Qwen3-ASR）进行本地转录，然后以相同的语言生成有意义的回复。发回带有标题的 Telegram 语音留言，以便用户收到一条包含语音+文本的消息（标题文本必须与语音内容完全匹配）。遵循输入语言（中文→中文，英文→英文），除非用户明确请求不同的语言。
description_en: "Smart Telegram reply Workflow for OpenClaw: if the user sends text, reply with text; if the user sends a voice note/audio, transcribe locally using installed mlx_audio (Qwen3-ASR by default on Apple Silicon), then generate a meaningful reply in the same language. Send back a Telegram voice note with a caption so the user receives one message with voice + text (the caption text must exactly match the voice content). Follow the input language (Chinese→Chinese, English→English) unless the user explicitly requests a different language."
description_ar: "سير عمل الرد الذكي على Telegram لـ OpenClaw: إذا أرسل المستخدم نصًا، فردّ بالنص؛ وإذا أرسل ملاحظة صوتية/صوتًا، فاستخدم mlx_audio المثبت (Qwen3-ASR الافتراضي على Apple Silicon) للنسخ المحلي، ثم أنشئ ردًا ذا معنى باللغة نفسها. أعد إرسال رسالة صوتية Telegram مع عنوان، ليحصل المستخدم على رسالة واحدة تجمع الصوت والنص (يجب أن يطابق نص العنوان محتوى الصوت تمامًا). اتبع لغة الإدخال (الصينية→الصينية، الإنجليزية→الإنجليزية) ما لم يطلب المستخدم صراحة لغة مختلفة."
description_ms: "Balasan telegram pintar untuk OpenClaw Aliran Kerja: jika pengguna menghantar teks, balas dengan teks; jika pengguna menghantar nota suara/audio, transkripsikan secara setempat menggunakan mlx_audio yang dipasang (lalai Qwen3-ASR pada Apple Silicon), kemudian jana balasan bermakna dalam bahasa yang sama. Hantar balik mesej suara Telegram dengan tajuk supaya pengguna menerima mesej yang mengandungi suara+teks (teks tajuk mesti sepadan sepenuhnya dengan kandungan suara). Ikut bahasa input (Cina→Cina, Inggeris→Inggeris) melainkan pengguna meminta bahasa lain secara jelas."
description_vi: "Quy trình trả lời Telegram thông minh của OpenClaw: nếu người dùng gửi văn bản, hãy trả lời bằng văn bản; nếu người dùng gửi ghi chú thoại/âm thanh, hãy phiên âm cục bộ bằng mlx_audio đã cài đặt (mặc định Qwen3-ASR trên Apple Silicon), sau đó tạo phản hồi có ý nghĩa bằng cùng ngôn ngữ. Gửi lại tin nhắn thoại Telegram kèm tiêu đề để người dùng nhận được một tin nhắn gồm thoại + văn bản (văn bản tiêu đề phải khớp chính xác với nội dung thoại). Tuân theo ngôn ngữ đầu vào (tiếng Trung→tiếng Trung, tiếng Anh→tiếng Anh), trừ khi người dùng yêu cầu rõ ràng ngôn ngữ khác."

---

# Telegram Multilingual Voice Reply（多语言语音智能回复）

目标：在 Telegram 跟 OpenClaw 聊天时实现“语音优先 + 多语言跟随”的智能回复：

- **你发文字** → 默认只发**文字回复**（不触发 ASR；默认也不触发 TTS）。
- **你发语音** → 本地 STT 转写后理解语义，生成“有意义的回复”。默认用 **一条 Voice Message + caption** 发送（语音+文字同条，且内容一致）。
- **语言跟随**：你用中文我用中文；你用英文我用英文；除非你明确要求指定语言（也支持方言/口吻要求，但 TTS 受模型限制）。

## Default models

- STT 默认：`mlx-community/Qwen3-ASR-0.6B-8bit`
- （可选）Forced alignment：`mlx-community/Qwen3-ForcedAligner-0.6B-8bit`

> 需要模型清单/更多上游用法：`references/qwen3-asr-notes.md`

## How to use (agent workflow)

### A) 输入是文字（text message）

- **永不触发 ASR**。
- 默认只发文字回复。
- 只有当用户明确说“用语音回复/发语音/voice reply”时：
  - 生成回复文本 `reply_text`
  - 生成 voice note（见下方“Telegram 单条消息”）
  - 发送 **一条** Voice Message（caption=`reply_text`，且与语音内容一致）

### B) 输入是语音（voice note / audio）

- 默认必走 ASR（否则无法“智能回复”）。
- 然后根据用户意图决定是否触发 TTS：
  - 用户说“只要文字/文字回复/不要语音” → **ASR + 文字回复**（不 TTS）。
  - 否则（默认真实场景） → **ASR + 生成回复 + 单条 voice+caption**（走 TTS）。

#### 语音→转写（本地、Apple Silicon）

```bash
python3 scripts/mlx_asr.py --audio /path/to/audio.ogg --language Chinese
```

> 注：Telegram 常见是 ogg/opus。`mlx_asr.py` 已支持 CLI fallback，并会在需要时用 ffmpeg 转 wav。

#### Telegram 单条消息（语音 + 文字在同一条）

Telegram 支持给 voice note 附带 caption，使得“语音条 + 下方文字”显示为**同一条消息**（你截图里的效果）。

1) 用 `scripts/mlx_tts_voice.py` 生成 Telegram 友好的 `.ogg/opus`：

```bash
python3 scripts/mlx_tts_voice.py --text "<reply_text>" --out /tmp/reply.ogg
```

2) 用 OpenClaw `message` 工具发送（voice note + caption）：
- `asVoice: true`
- `path/filePath`: 上一步生成的 `reply.ogg`
- `caption`: **同一段 reply_text**（必须与语音内容一致）

> 说明：OpenClaw 的 `tts` 工具通常会把语音作为单独消息发送，无法保证 caption 同条承载。

## Options / overrides

- 用户说“只用文字回复/不要语音” → 只发文字。
- 用户说“只用语音回复/不要文字” → 只发语音（仍然保持内容一致）。
- 用户说“用英文/用中文回复” → 覆盖默认语言跟随策略。

## Troubleshooting

- `failed to import mlx_audio`：当前 `python3` 环境里没有安装到 `mlx_audio`。请用安装 `mlx_audio` 的同一个解释器/venv 运行。
- 音频格式问题：Telegram 常见 voice note 是 `ogg/opus`。如转写失败，优先把音频转成 wav 再试（或确保系统具备相应解码能力）。
