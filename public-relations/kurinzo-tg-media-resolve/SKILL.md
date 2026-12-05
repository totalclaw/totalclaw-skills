---
name: tg-media-resolve
description: |
  将 Telegram <media:image>、<media:document>、<media:video> 和其他媒体占位符解析为实际文件以进行视觉/分析。当 Telegram 消息包含您看不到的媒体占位符（例如 <media:image>）时使用 - 通常在引用/回复的消息或群聊历史记录中。通过 Telegram Bot API 下载媒体并返回本地文件路径以供图像工具或进一步处理。
description_en: "Resolve Telegram <media:image>, <media:document>, <media:video>, and other media placeholders into actual files for visual/analysis. Use when a Telegram message contains media placeholders you cannot see (e.g., <media:image>) — typically in quoted/replied messages or group chat history. Download media via Telegram Bot API and return the local file path for image tools or further processing."
description_ar: "حل عناصر Telegram <media:image> و<media:document> و<media:video> وغيرها من عناصر الوسائط النائبة إلى ملفات فعلية للعرض/التحليل. استخدمه عندما تحتوي رسالة Telegram على عناصر وسائط نائبة لا تراها (مثل <media:image>) — عادةً في الرسائل المقتبسة/المردود عليها أو سجل الدردشة الجماعية. نزّل الوسائط عبر Telegram Bot API وأعد مسار الملف المحلي لأدوات الصور أو المعالجة الإضافية."
description_ms: "Huraikan Telegram <media:image>, <media:document>, <media:video> dan pemegang tempat media lain kepada fail sebenar untuk visual/analisis. Gunakan apabila mesej Telegram mengandungi pemegang tempat media yang anda tidak dapat lihat (contohnya <media:image>) - biasanya dalam mesej yang dipetik/dibalas atau sejarah sembang kumpulan. Muat turun media melalui Telegram Bot API dan kembalikan laluan fail setempat untuk alat imej atau pemprosesan lanjut."
description_vi: "Phân giải Telegram <media:image>, <media:document>, <media:video> và các trình giữ chỗ phương tiện khác thành tệp thực để phân tích/hình ảnh. Sử dụng khi tin nhắn Telegram chứa trình giữ chỗ phương tiện mà bạn không thể thấy (ví dụ: <media:image>) - thường trong tin nhắn được trích dẫn/trả lời hoặc lịch sử trò chuyện nhóm. Tải phương tiện xuống qua Telegram Bot API và trả về đường dẫn tệp cục bộ cho các công cụ hình ảnh hoặc xử lý tiếp theo."

---

# Telegram Media Resolver

Resolves `<media:*>` placeholders from Telegram messages into downloadable files.

## When to use

When you see `<media:image>`, `<media:document>`, `<media:video>`, `<media:sticker>`, `<media:voice>`, or `<media:animation>` in a Telegram message (especially in reply-quoted context or group history) and need to actually see/analyze the content.

## How it works

1. Temporarily forwards the target message via Bot API to get file metadata
2. Downloads the file from Telegram servers
3. Deletes the forwarded copy (cleanup)
4. Returns local file path for use with `image` tool or `exec`

## Usage

```bash
python3 scripts/fetch_media.py \
  --bot-token "$BOT_TOKEN" \
  --chat-id CHAT_ID \
  --message-id MESSAGE_ID \
  [--out /tmp] \
  [--forward-to SELF_CHAT_ID]
```

### Parameters

- `--bot-token` — Telegram Bot API token (read from OpenClaw config: `channels.telegram.botToken`)
- `--chat-id` — Chat where the message lives (from message context, e.g. `-1001234567890`)
- `--message-id` — ID of the message containing media (from `[id:XXXXX]` in message context)
- `--out` — Output directory (default: `/tmp`)
- `--forward-to` — Chat ID for temporary forward (default: same as `--chat-id`). Use bot owner's DM chat ID to avoid visible forwards in groups.

### Extracting parameters from message context

OpenClaw formats Telegram messages like:
```
[Telegram GroupName id:CHAT_ID topic:N ...] User (USER_ID): <media:image> [id:MSG_ID chat:CHAT_ID]
```

Extract `CHAT_ID` and `MSG_ID` from this format.

## Workflow

1. Extract `chat_id` and `message_id` from the message context
2. Read bot token: `cat ~/.openclaw/openclaw.json | python3 -c "import sys,json; print(json.load(sys.stdin)['channels']['telegram']['botToken'])"`
3. Run fetch script
4. Use returned file path with `image` tool for vision analysis

## Supported media types

Photos, documents, videos, animations (GIFs), stickers, voice messages, video notes, audio files.

## Limitations

- Bot must be a member of the chat containing the target message
- Files over 20MB cannot be downloaded via Bot API
- The temporary forward may briefly appear in the forward-to chat before deletion
- Use `--forward-to` with a private chat (e.g. bot owner's DM) to avoid visible forwards in group chats
