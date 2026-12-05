---
name: slack
description: 当您需要通过 slack 工具从 Clawdbot 控制 Slack 时使用，包括对 Slack 通道或 DM 中的消息做出反应或固定/取消固定项目。
description_en: "Use when you need to control Slack from Clawdbot via the slack tool, including reacting to messages in the Slack channel or DMs or pinning/unpinning items."
description_ar: "يُستخدم عندما تحتاج إلى التحكم في Slack من Clawdbot عبر أداة Slack، بما في ذلك الرد على الرسائل في قناة Slack أو الرسائل المباشرة أو تثبيت/إلغاء تثبيت العناصر."
description_ms: "Gunakan apabila anda perlu mengawal Slack daripada Clawdbot melalui alat slack, termasuk bertindak balas atau menyemat/menyahpin item dalam saluran atau DM Slack."
description_vi: "Dùng khi bạn cần điều khiển Slack từ Clawdbot thông qua công cụ slack, bao gồm thả cảm xúc hoặc ghim/bỏ ghim mục trong tin nhắn ở kênh hoặc DM Slack."

---

# Slack Actions

## Overview

Use `slack` to react, manage pins, send/edit/delete messages, and fetch member info. The tool uses the bot token configured for Clawdbot.

## Inputs to collect

- `channelId` and `messageId` (Slack message timestamp, e.g. `1712023032.1234`).
- For reactions, an `emoji` (Unicode or `:name:`).
- For message sends, a `to` target (`channel:<id>` or `user:<id>`) and `content`.

Message context lines include `slack message id` and `channel` fields you can reuse directly.

## Actions

### Action groups

| Action group | Default | Notes |
| --- | --- | --- |
| reactions | enabled | React + list reactions |
| messages | enabled | Read/send/edit/delete |
| pins | enabled | Pin/unpin/list |
| memberInfo | enabled | Member info |
| emojiList | enabled | Custom emoji list |

### React to a message

```json
{
  "action": "react",
  "channelId": "C123",
  "messageId": "1712023032.1234",
  "emoji": "✅"
}
```

### List reactions

```json
{
  "action": "reactions",
  "channelId": "C123",
  "messageId": "1712023032.1234"
}
```

### Send a message

```json
{
  "action": "sendMessage",
  "to": "channel:C123",
  "content": "Hello from Clawdbot"
}
```

### Edit a message

```json
{
  "action": "editMessage",
  "channelId": "C123",
  "messageId": "1712023032.1234",
  "content": "Updated text"
}
```

### Delete a message

```json
{
  "action": "deleteMessage",
  "channelId": "C123",
  "messageId": "1712023032.1234"
}
```

### Read recent messages

```json
{
  "action": "readMessages",
  "channelId": "C123",
  "limit": 20
}
```

### Pin a message

```json
{
  "action": "pinMessage",
  "channelId": "C123",
  "messageId": "1712023032.1234"
}
```

### Unpin a message

```json
{
  "action": "unpinMessage",
  "channelId": "C123",
  "messageId": "1712023032.1234"
}
```

### List pinned items

```json
{
  "action": "listPins",
  "channelId": "C123"
}
```

### Member info

```json
{
  "action": "memberInfo",
  "userId": "U123"
}
```

### Emoji list

```json
{
  "action": "emojiList"
}
```

## Ideas to try

- React with ✅ to mark completed tasks.
- Pin key decisions or weekly status updates.
