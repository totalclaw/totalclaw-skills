---
name: fullbackup
description: 使用现有的 backup-local.sh 脚本创建 OpenClaw 工作区和配置的完整本地备份。用于 Telegram 中的 /fullbackup 或当用户要求完整的本地备份时。

---

# Full Backup (local archive)

## Overview
Run the local full-backup script and store the archive in `/root/.openclaw/backups`.

## Quick start
Run the bundled wrapper:
```bash
bash /root/.openclaw/workspace/skills/fullbackup/scripts/full-backup.sh
```

## Output
Print the archive path and size.

## Notes
- The backup script already applies safe exclusions (caches/logs).
- Do not delete older archives.
