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

---

## 中文说明

将 Telegram 消息中的 `<media:*>` 占位符解析为可下载的文件。

## 何时使用

当你在 Telegram 消息中看到 `<media:image>`、`<media:document>`、`<media:video>`、`<media:sticker>`、`<media:voice>` 或 `<media:animation>`（尤其是在引用回复的上下文或群组历史记录中），并且需要实际查看/分析其内容时。

## 工作原理

1. 通过 Bot API 临时转发目标消息以获取文件元数据
2. 从 Telegram 服务器下载文件
3. 删除转发的副本（清理）
4. 返回本地文件路径，供 `image` 工具或 `exec` 使用

## 用法

```bash
python3 scripts/fetch_media.py \
  --bot-token "$BOT_TOKEN" \
  --chat-id CHAT_ID \
  --message-id MESSAGE_ID \
  [--out /tmp] \
  [--forward-to SELF_CHAT_ID]
```

### 参数

- `--bot-token` — Telegram Bot API 令牌（从 OpenClaw 配置读取：`channels.telegram.botToken`）
- `--chat-id` — 消息所在的聊天（来自消息上下文，例如 `-1001234567890`）
- `--message-id` — 包含媒体的消息 ID（来自消息上下文中的 `[id:XXXXX]`）
- `--out` — 输出目录（默认：`/tmp`）
- `--forward-to` — 临时转发的目标聊天 ID（默认：与 `--chat-id` 相同）。使用机器人所有者的私聊 ID，可避免在群组中出现可见的转发。

### 从消息上下文中提取参数

OpenClaw 将 Telegram 消息格式化为：
```
[Telegram GroupName id:CHAT_ID topic:N ...] User (USER_ID): <media:image> [id:MSG_ID chat:CHAT_ID]
```

从该格式中提取 `CHAT_ID` 和 `MSG_ID`。

## 工作流程

1. 从消息上下文中提取 `chat_id` 和 `message_id`
2. 读取机器人令牌：`cat ~/.openclaw/openclaw.json | python3 -c "import sys,json; print(json.load(sys.stdin)['channels']['telegram']['botToken'])"`
3. 运行抓取脚本
4. 将返回的文件路径与 `image` 工具配合使用以进行视觉分析

## 支持的媒体类型

照片、文档、视频、动图（GIF）、贴纸、语音消息、视频留言、音频文件。

## 限制

- 机器人必须是包含目标消息的聊天的成员
- 超过 20MB 的文件无法通过 Bot API 下载
- 临时转发在删除前可能会短暂出现在转发目标聊天中
- 将 `--forward-to` 设为私聊（例如机器人所有者的私信），可避免在群聊中出现可见的转发
