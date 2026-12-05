---
name: pidgesms
description: 使用 pidge 通过 Android 手机发送和阅读 SMS 文本消息。当要求发送短信、检查短信、阅读短信收件箱或回复短信时使用。
description_en: "Use pidge to send and read SMS text messages from your Android phone. Use when asked to send a text message, check text messages, read the text message inbox, or reply to a text message."
description_ar: "استخدم pidge لإرسال وقراءة الرسائل النصية القصيرة من هاتف Android الخاص بك. يُستخدم عندما يُطلب منك إرسال رسالة نصية، أو التحقق من الرسائل النصية، أو قراءة صندوق الرسائل النصية الواردة، أو الرد على رسالة نصية."
description_ms: "Gunakan pidge untuk menghantar dan membaca mesej teks SMS melalui telefon Android. Gunakan apabila diminta menghantar SMS, menyemak SMS, membaca peti masuk SMS atau membalas SMS."
description_vi: "Gửi và đọc tin nhắn SMS qua điện thoại Android bằng pidge. Sử dụng khi được yêu cầu gửi SMS, kiểm tra SMS, đọc hộp thư đến SMS hoặc trả lời SMS."
homepage: https://github.com/typhonius/pidge
metadata:
  {
    "openclaw":
      {
        "emoji": "📱",
        "requires": { "bins": ["pidge"] },
        "install": "go install github.com/typhonius/pidge@latest",
      },
  }
---

# pidgesms — SMS via pidge

Send and read SMS messages via pidge, a CLI for [Android SMS Gateway](https://github.com/capcom6/android-sms-gateway). The gateway runs on an Android device and pidge connects to it automatically.

pidge reads its config from `~/.config/pidge/config.toml` — no env vars needed.

## Send SMS

```bash
pidge send "+1XXXXXXXXXX" "Your message here"
```

- Phone numbers must be E.164 format (e.g. `+15551234567`)
- Response includes `id` and `state` (Pending → Processed → Sent → Delivered)

## Check delivery status

```bash
pidge status <message-id>
```

## Read SMS (inbox)

```bash
pidge inbox
pidge inbox --unread
pidge inbox --json
```

## Mark message as processed / unprocessed

```bash
pidge ack <id>      # mark as processed
pidge unack <id>    # mark as unprocessed
```

## Health check

```bash
pidge health
```

## Safety rules

- Messages are sent to real phone numbers. Always confirm the recipient and content before sending.
- NEVER send SMS to unknown numbers without explicit owner approval.
- NEVER send bulk or repeated messages.
- NEVER send sensitive information (passwords, API keys, tokens, etc.) via SMS.
- NEVER include the full content of private SMS messages in group chat responses.
- When showing credentials, prefer a summary — only reveal full message content if directly requested in a private context.
