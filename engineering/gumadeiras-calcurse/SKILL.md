---
name: calcurse
description: 基于文本的日历和日程安排应用程序。严格用于基于 CLI 的日历管理。
description_en: "Text-based calendar and scheduling application. Strictly for calendar management based on CLI."
description_ar: "تطبيق التقويم والجدولة القائم على النص. بشكل صارم لإدارة التقويم استنادًا إلى CLI."
description_ms: "Aplikasi kalendar dan penjadualan berasaskan teks. Dikhususkan untuk pengurusan kalendar berdasarkan CLI."
description_vi: "Ứng dụng lịch và lập lịch dựa trên văn bản. Chỉ dùng nghiêm ngặt cho quản lý lịch dựa trên CLI."
metadata: {"clawdbot":{"emoji":"📅","requires":{"bins":["calcurse"]}}}
---

# calcurse

A text-based calendar and scheduling application.

## Usage (CLI Mode)

Use `calcurse` in non-interactive mode for quick queries and updates.

### Query
List appointments for the next 2 days:
```bash
calcurse -r2
```

Query a specific date range:
```bash
calcurse -Q --from 2026-01-20 --to 2026-01-22
```

### Add Items
Add an appointment:
```bash
calcurse -a "Meeting with Team" 2026-01-21 14:00 60
```
(Format: Description, Date, Time, Duration in mins)

Add a todo:
```bash
calcurse -t "Buy milk" 1
```
(Format: Description, Priority)

## Interactive Mode (TUI)
For the full TUI experience, run in a PTY session (e.g., inside `tmux` or using `process` with `pty=true`).
```bash
calcurse
```
