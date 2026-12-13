---
name: "prashantrohilla-max-disposable-email-for-agents"
description: "Disposable email inboxes for AI agents. Create a temporary email address, receive emails, read messages, and download attachments — all through MCP tools. Inboxes auto-delete after 24 hours."
description_zh: "为 AI 智能体提供的一次性电子邮箱收件箱。创建临时电子邮箱地址、接收邮件、阅读消息并下载附件——全部通过 MCP 工具完成。收件箱会在 24 小时后自动删除。"
description_ar: "صناديق بريد إلكتروني مؤقتة لوكلاء الذكاء الاصطناعي. أنشئ عنوان بريد إلكتروني مؤقتًا، واستقبل الرسائل، واقرأها، ونزّل المرفقات — كل ذلك عبر أدوات MCP. تُحذف صناديق البريد تلقائيًا بعد 24 ساعة."
description_ms: "Peti masuk e-mel sekali guna untuk ejen AI. Cipta alamat e-mel sementara, terima e-mel, baca mesej dan muat turun lampiran — semuanya melalui alat MCP. Peti masuk dipadam secara automatik selepas 24 jam."
description_vi: "Hộp thư email dùng một lần cho các tác nhân AI. Tạo địa chỉ email tạm thời, nhận email, đọc tin nhắn và tải tệp đính kèm — tất cả qua các công cụ MCP. Hộp thư tự động xóa sau 24 giờ."
---

# myagentinbox

Disposable email inboxes for AI agents. Create a temporary email address, receive emails, read messages, and download attachments — all through MCP tools. Inboxes auto-delete after 24 hours.

## MCP Configuration

```json
{
  "mcpServers": {
    "myagentinbox": {
      "command": "npx",
      "args": ["mcp-remote", "https://myagentinbox.com/mcp"]
    }
  }
}
```

## Tools

### create_inbox

Create a disposable email inbox that expires in 24 hours. Returns the generated email address.

### check_inbox

Check for messages in an inbox.

- `address` (string): The inbox email address

### read_message

Read the full content of a specific email message including sender, subject, body, and attachment info.

- `address` (string): The inbox email address
- `message_id` (string): The message ID

### download_attachment

Download an email attachment. Returns images as base64, text files inline, and binary files as download URLs.

- `address` (string): The inbox email address
- `message_id` (string): The message ID
- `filename` (string): The attachment filename

## REST API

Alternatively, use the REST API directly:

- `POST /api/inboxes` — Create inbox
- `GET /api/inboxes/:address/messages` — List messages
- `GET /api/inboxes/:address/messages/:id` — Read message
- `GET /api/inboxes/:address/messages/:id/attachments/:filename` — Download attachment

## Limits

- Inbox creation: 10 per minute
- API reads: 60 per minute
- Inbox lifetime: 24 hours
- Max email size: 10 MB

## Example Usage

1. Use `create_inbox` to get a disposable `@myagentinbox.com` address
2. Sign up for a service or trigger an email to that address
3. Use `check_inbox` to see incoming messages
4. Use `read_message` to read the full email content
5. Use `download_attachment` if the email has attachments

No accounts, no API keys, no setup required.
