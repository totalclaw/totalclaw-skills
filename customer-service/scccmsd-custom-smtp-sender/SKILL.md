---
name: custom-smtp-sender
description: 利用“/home/bb/.openclaw/smtp-config.json”中现有的 SMTP 配置发送支持 Markdown、HTML 文本和附件的电子邮件的技能。包括重试逻辑和日志记录。
description_en: >-
  Leverage the existing SMTP configuration in "/home/bb/.openclaw/smtp-config.json" to send Skill for emails that support Markdown, HTML text, and attachments. Includes retry logic and logging.
description_ar: >-
  استفد من تكوين SMTP الموجود في "/home/bb/.openclaw/smtp-config.json" لإرسال مهارة لرسائل البريد الإلكتروني التي تدعم Markdown ونص HTML والمرفقات. يتضمن منطق إعادة المحاولة والتسجيل.
description_ms: >-
  Gunakan Kemahiran sedia ada dalam "/home/bb/.openclaw/smtp-config.json" untuk menghantar e-mel sokongan Markdown, teks HTML dan lampiran. Termasuk logik cuba semula dan pengelogan.
description_vi: >-
  Sử dụng cấu hình SMTP hiện có trong "/home/bb/.openclaw/smtp-config.json" để gửi email hỗ trợ Markdown, văn bản HTML và tệp đính kèm thông qua Kỹ năng. Bao gồm logic thử lại và ghi nhật ký.

---

# Custom SMTP Sender

Custom skill to send emails with advanced options including HTML/Markdown conversion, attachments, and retry handling. Integrates existing configuration, ensuring secure and reliable operations.

## Features
- **HTML/Markdown support**: Compose emails using markdown converted to HTML.
- **Attachments**: Include one or more files easily.
- **Retries**: Attempts to resend in case of temporary failures.
- **Logging**: Maintains a log of sent emails and errors for auditing.

## Prerequisites
- **SMTP Configuration File**: `smtp-config.json` located at `/home/bb/.openclaw/`

Example:
```json
{
  "server": "smtp.exmail.qq.com",
  "port": 465,
  "username": "your-email@example.com",
  "password": "your-password",
  "emailFrom": "your-email@example.com",
  "useTLS": true
}
```

Ensure file permissions are secured (chmod 600).

## Usage
Send a basic email:
```bash
custom-smtp-sender send --to "recipient@example.com" --subject "Hello" --body "你好"
```

Send an HTML email with an attachment:
```bash
custom-smtp-sender send \
  --to "recipient@example.com" \
  --subject "Weekly Report" \
  --body "**Important updates inside.** See attached." \
  --html \
  --attachments path/to/file.pdf
```

## Error Handling
The tool retries up to 3 times on failure, logging each attempt. Networking or credential issues are reported in detail.

## Future Expansion
- Support for CC/BCC fields
- Scheduling emails (cron integration)
- Email templates

Set up your SMTP-service once, and you’re ready to integrate email into your workflow!