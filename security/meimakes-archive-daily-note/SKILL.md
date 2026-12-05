---
name: archive-daily-note
description: 使用 Obsidian CLI 移动命令自动将昨天的 Obsidian 每日笔记移动到过去/存档文件夹中以保留 wiki 链接。
description_en: "Use the Obsidian CLI move command to automatically move yesterday's Obsidian daily notes to the past/archives folder to preserve the wiki link."
description_ar: "استخدم أمر Obsidian CLI move لنقل ملاحظات Obsidian اليومية بالأمس تلقائيًا إلى مجلد الماضي/الأرشيف للحفاظ على رابط wiki."
description_ms: "Gunakan arahan mudah alih Obsidian CLI untuk memindahkan nota harian Obsidian semalam secara automatik ke folder lampau/arkib bagi mengekalkan pautan wiki."
description_vi: "Sử dụng lệnh di chuyển Obsidian CLI để tự động chuyển ghi chú hàng ngày Obsidian của hôm qua vào thư mục quá khứ/lưu trữ nhằm giữ nguyên liên kết wiki."
metadata: {"openclaw":{"requires":{"bins":["obsidian"]}}}
---

# Archive Daily Note Skill

Automatically moves yesterday's Obsidian daily note into a `past-days/` archive folder.

## What It Does

Runs daily (e.g., at 12:05 AM) to move the previous day's note from the vault root into `past-days/`. Uses `obsidian move` to preserve wiki-links.

## Cron Setup

Schedule as an isolated cron job running shortly after midnight:

```
Schedule: 5 0 * * * (daily at 00:05)
Target: isolated
```

**Prompt:**
```
Move yesterday's Obsidian daily note into the past-days/ folder.
The note is at the vault root named like 'MM-DD-YYYY DayOfWeek.md'.
Use `obsidian move` so links stay updated.
If it's already in past-days or doesn't exist, skip silently.
```

## Requirements

- Obsidian CLI (`obsidian move` command)
- Daily notes named in `MM-DD-YYYY DayOfWeek.md` format
- A `past-days/` folder in the vault

## Behavior

- **Idempotent**: Safe to run multiple times; skips if already archived or missing
- **Link-safe**: Uses Obsidian's move command to update all internal links
- **Silent**: No output on skip — only reports if something goes wrong
