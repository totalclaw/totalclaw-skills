---
name: imsg
description: iMessage/SMS CLI 用于列出聊天、历史记录、观看和发送。
description_en: "iMessage/SMS CLI Used to list chats, history, watched, and sent."
description_ar: "iMessage/SMS CLI يستخدم لسرد الدردشات والمحفوظات والمشاهدة والمرسلة."
description_ms: "iMessage/SMS CLI untuk menyenaraikan sembang, sejarah, menonton dan menghantar."
description_vi: "iMessage/SMS CLI dùng để liệt kê cuộc trò chuyện, lịch sử, xem và gửi."
homepage: https://imsg.to
metadata: {"clawdbot":{"emoji":"📨","os":["darwin"],"requires":{"bins":["imsg"]},"install":[{"id":"brew","kind":"brew","formula":"steipete/tap/imsg","bins":["imsg"],"label":"Install imsg (brew)"}]}}
---

# imsg

Use `imsg` to read and send Messages.app iMessage/SMS on macOS.

Requirements
- Messages.app signed in
- Full Disk Access for your terminal
- Automation permission to control Messages.app (for sending)

Common commands
- List chats: `imsg chats --limit 10 --json`
- History: `imsg history --chat-id 1 --limit 20 --attachments --json`
- Watch: `imsg watch --chat-id 1 --attachments`
- Send: `imsg send --to "+14155551212" --text "hi" --file /path/pic.jpg`

Notes
- `--service imessage|sms|auto` controls delivery.
- Confirm recipient + message before sending.
