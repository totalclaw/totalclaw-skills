---
name: openclaw-backup
description: 备份和恢复 OpenClaw 数据。当用户要求创建备份、设置自动备份计划、从备份恢复或管理备份轮换时使用。处理 ~/.openclaw 目录归档并进行适当的排除。
description_en: "Back up and restore OpenClaw data. Used when the user requests to create backups, Settings automate backup schedules, restore from backups, or manage backup rotations. Process ~/.openclaw directory archives and make appropriate exclusions."
description_ar: "النسخ الاحتياطي واستعادة بيانات OpenClaw. يتم استخدامه عندما يطلب المستخدم إنشاء نسخ احتياطية، أو الإعدادات لأتمتة جداول النسخ الاحتياطي، أو الاستعادة من النسخ الاحتياطية، أو إدارة عمليات النسخ الاحتياطي. معالجة أرشيفات دليل ~/.openclaw وإجراء الاستثناءات المناسبة."
description_ms: "Sandarkan dan pulihkan data OpenClaw. Digunakan apabila pengguna meminta untuk mencipta sandaran, Tetapan jadual sandaran automatik, memulihkan daripada sandaran atau menguruskan pusingan sandaran. Kendalikan arkib direktori ~/.openclaw dengan pengecualian yang sesuai."
description_vi: "Sao lưu và khôi phục dữ liệu OpenClaw. Dùng khi người dùng yêu cầu tạo bản sao lưu, lên lịch sao lưu tự động Cài đặt, khôi phục từ bản sao lưu hoặc quản lý luân chuyển bản sao lưu. Xử lý lưu trữ thư mục ~/.openclaw với loại trừ phù hợp."

---

# OpenClaw Backup

Backup and restore OpenClaw configuration, credentials, and workspace.

## Create Backup

Run the backup script:

```bash
./scripts/backup.sh [backup_dir]
```

Default backup location: `~/openclaw-backups/`

Output: `openclaw-YYYY-MM-DD_HHMM.tar.gz`

## What Gets Backed Up

- `openclaw.json` — main config
- `credentials/` — API keys, tokens
- `agents/` — agent configs, auth profiles
- `workspace/` — memory, SOUL.md, user files
- `telegram/` — session data
- `cron/` — scheduled tasks

## Excluded

- `completions/` — cache, regenerated automatically
- `*.log` — logs

## Setup Daily Backup with Cron

Use OpenClaw cron for daily backups with notification:

```json
{
  "name": "daily-backup",
  "schedule": {"kind": "cron", "expr": "0 3 * * *", "tz": "UTC"},
  "payload": {
    "kind": "agentTurn",
    "message": "Run ~/.openclaw/backup.sh and report result to user."
  },
  "sessionTarget": "isolated",
  "delivery": {"mode": "announce"}
}
```

## Restore

See [references/restore.md](references/restore.md) for step-by-step restore instructions.

Quick restore:

```bash
openclaw gateway stop
mv ~/.openclaw ~/.openclaw-old
tar -xzf ~/openclaw-backups/openclaw-YYYY-MM-DD_HHMM.tar.gz -C ~
openclaw gateway start
```

## Rotation

Script keeps last 7 backups automatically.
