---
name: qqmail
description: 通过IMAP/SMTP管理QQ邮箱（QQ邮箱）。当用户想要从QQ邮箱中阅读、发送、搜索或管理电子邮件时使用。支持阅读收件箱、发送带附件的电子邮件、按主题/发件人/日期搜索以及列出文件夹。
description_en: "Manage QQ mailbox (QQ mailbox) through IMAP/SMTP. Used when users want to read, send, search or manage emails from QQ mailbox. Supports reading your inbox, sending emails with attachments, searching by subject/sender/date, and listing folders."
description_ar: "إدارة صندوق بريد QQ (صندوق بريد QQ) من خلال IMAP/SMTP. يُستخدم عندما يريد المستخدمون قراءة رسائل البريد الإلكتروني أو إرسالها أو البحث فيها أو إدارتها من صندوق بريد QQ. يدعم قراءة البريد الوارد الخاص بك، وإرسال رسائل البريد الإلكتروني مع المرفقات، والبحث حسب الموضوع/المرسل/التاريخ، وإدراج المجلدات."
description_ms: "Urus peti mel QQ (QQ Mail) melalui IMAP/SMTP. Gunakan apabila pengguna ingin membaca, menghantar, mencari atau mengurus e-mel daripada peti mel QQ. Menyokong pembacaan peti masuk, penghantaran e-mel dengan lampiran, carian mengikut subjek/pengirim/tarikh serta penyenaraian folder."
description_vi: "Quản lý hộp thư QQ (QQ Mail) qua IMAP/SMTP. Sử dụng khi người dùng muốn đọc, gửi, tìm kiếm hoặc quản lý email từ hộp thư QQ. Hỗ trợ đọc hộp thư đến, gửi email kèm tệp đính kèm, tìm kiếm theo chủ đề/người gửi/ngày và liệt kê thư mục."
metadata: {"openclaw": {"requires": {"bins": ["python3"]}, "os": ["win32", "linux", "darwin"], "primaryEnv": "QQMAIL_AUTH_CODE"}}
---

# QQ Mail Manager

Manage QQ邮箱 via standard IMAP/SMTP protocols using Python scripts.

## Prerequisites

The user must enable IMAP/SMTP in QQ Mail settings and obtain an authorization code (授权码):
1. Log in to mail.qq.com → Settings (设置) → Account (账户)
2. Enable IMAP/SMTP service
3. Generate an authorization code (授权码) — this is NOT the QQ password

## Configuration

The skill reads credentials from environment variables:
- `QQMAIL_USER` — QQ email address (e.g. `123456789@qq.com`)
- `QQMAIL_AUTH_CODE` — Authorization code from QQ Mail settings (授权码)

## Available Operations

### Read recent emails
```bash
python3 {baseDir}/scripts/qqmail.py inbox --limit 10
```
Shows: sender, subject, date, and a text preview of each email.

### Read a specific email by index
```bash
python3 {baseDir}/scripts/qqmail.py read --index 1
```
Shows the full email content (text body).

### Send an email
```bash
python3 {baseDir}/scripts/qqmail.py send --to "recipient@example.com" --subject "Hello" --body "Email content here"
```

### Send with attachment
```bash
python3 {baseDir}/scripts/qqmail.py send --to "recipient@example.com" --subject "Report" --body "See attached" --attachment "/path/to/file.pdf"
```

### Search emails
```bash
python3 {baseDir}/scripts/qqmail.py search --subject "keyword"
python3 {baseDir}/scripts/qqmail.py search --from "sender@example.com"
python3 {baseDir}/scripts/qqmail.py search --since "2026-01-01"
python3 {baseDir}/scripts/qqmail.py search --subject "meeting" --since "2026-02-01" --limit 5
```

### List mail folders
```bash
python3 {baseDir}/scripts/qqmail.py folders
```

### Read from a specific folder
```bash
python3 {baseDir}/scripts/qqmail.py inbox --folder "Sent Messages" --limit 5
```

## Error Handling

- If authentication fails: verify QQMAIL_USER and QQMAIL_AUTH_CODE are set correctly.
- If IMAP is not enabled: guide the user to enable it in QQ Mail settings.
- Connection errors may indicate network issues or proxy requirements.

## Notes

- QQ Mail IMAP server: `imap.qq.com:993` (SSL)
- QQ Mail SMTP server: `smtp.qq.com:465` (SSL)
- All scripts use Python 3 standard library only (no pip install needed).
- Email content is decoded with charset detection for proper Chinese display.
