---
name: apple-mail-search
description: macOS 上的 Apple Mail 搜索具有快速元数据和全文查找功能。用于按主题/发件人/收件人/日期在 Mail.app 中查找邮件、打开邮件以及阅读全文。
description_en: "Apple Mail search on macOS features fast metadata and full-text lookup capabilities. Use to find messages in Mail.app by subject/sender/recipient/date, open messages, and read the full text."
description_ar: "يتميز بحث Apple Mail على macOS ببيانات وصفية سريعة وإمكانات بحث عن النص الكامل. يُستخدم للعثور على الرسائل في Mail.app حسب الموضوع/المرسل/المستلم/التاريخ، وفتح الرسائل، وقراءة النص الكامل."
description_ms: "Carian Apple Mail pada macOS mempunyai carian metadata pantas dan carian teks penuh. Digunakan untuk mencari e-mel mengikut subjek/pengirim/penerima/tarikh dalam Mail.app, membuka e-mel dan membaca teks penuh."
description_vi: "Tìm kiếm Apple Mail trên macOS có tính năng tìm nhanh siêu dữ liệu và toàn văn. Dùng để tìm email theo chủ đề/người gửi/người nhận/ngày trong Mail.app, mở email và đọc toàn văn."
homepage: https://clawdhub.com/gumadeiras/apple-mail-search-safe
repository: https://github.com/gumadeiras/fruitmail-cli
metadata: {"clawdbot":{"emoji":"📧","requires":{"bins":["fruitmail"]},"install":[{"id":"node","kind":"node","package":"apple-mail-search-cli","bins":["fruitmail"],"label":"Install fruitmail CLI (npm)"}]}}
---

# Fruitmail (Fast & Safe)

Fast SQLite-based search for Apple Mail.app with full body content support.

## Installation

```bash
npm install -g apple-mail-search-cli
```

## Usage

```bash
# Complex search
fruitmail search --subject "invoice" --days 30 --unread

# Search by sender
fruitmail sender "@amazon.com"

# List unread emails
fruitmail unread

# Read full email body (supports --json)
fruitmail body 94695

# Open in Mail.app
fruitmail open 94695

# Database stats
fruitmail stats
```

## Commands

| Command | Description |
|---------|-------------|
| `search` | Complex search with filters |
| `sender <query>` | Search by sender email |
| `unread` | List unread emails |
| `body <id>` | Read full email body (AppleScript) |
| `open <id>` | Open email in Mail.app |
| `stats` | Database statistics |

## Search Options

```
--subject <text>   Search subject lines
--days <n>         Last N days
--unread           Only unread emails
--limit <n>        Max results (default: 20)
--json             Output as JSON
--copy             Copy DB before query (safest mode)
```

## Examples

```bash
# Find bank statements from last month
fruitmail search --subject "statement" --days 30

# Get unread emails as JSON
fruitmail unread --json | jq '.[] | .subject'

# Find emails from Amazon
fruitmail sender "@amazon.com" --limit 50
```

## Performance

| Method | Time for 130k emails |
|--------|---------------------|
| AppleScript (full iteration) | 8+ minutes |
| SQLite (this tool) | **~50ms** |

## Technical Details

- **Database:** `~/Library/Mail/V{9,10,11}/MailData/Envelope Index`
- **Query method:** SQLite (read-only) + AppleScript (body content)
- **Safety:** Read-only mode prevents modification; optional `--copy` mode available

## Notes

- **macOS only** — queries Apple Mail.app's local database
- **Read-only** — can search/read but cannot compose/send
- **To send emails:** Use the `himalaya` skill (IMAP/SMTP)

## Source

https://github.com/gumadeiras/fruitmail-cli
