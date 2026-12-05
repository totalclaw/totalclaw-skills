---
name: fullbackup
description: 使用现有的 backup-local.sh 脚本创建 OpenClaw 工作区和配置的完整本地备份。用于 Telegram 中的 /fullbackup 或当用户要求完整的本地备份时。
description_en: "Use the existing backup-local.sh script to create a full local backup of OpenClaw Workspace and the configuration. Used in /fullbackup in Telegram or when the user requests a full local backup."
description_ar: "استخدم البرنامج النصي Backup-local.sh الموجود لإنشاء نسخة احتياطية محلية كاملة لـ OpenClaw مساحة العمل والتكوين. يُستخدم في /fullbackup في Telegram أو عندما يطلب المستخدم نسخة احتياطية محلية كاملة."
description_ms: "Cipta sandaran setempat penuh bagi OpenClaw Ruang Kerja dan konfigurasi menggunakan skrip backup-local.sh sedia ada. Gunakan untuk /fullbackup dalam Telegram atau apabila pengguna meminta sandaran setempat penuh."
description_vi: "Tạo bản sao lưu cục bộ đầy đủ của OpenClaw Không gian làm việc và cấu hình bằng tập lệnh backup-local.sh hiện có. Sử dụng cho /fullbackup trong Telegram hoặc khi người dùng yêu cầu sao lưu cục bộ đầy đủ."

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

---

## 中文说明

# 完整备份（本地归档）

## 概述
运行本地完整备份脚本，并将归档文件存储在 `/root/.openclaw/backups` 中。

## 快速开始
运行随附的封装脚本：
```bash
bash /root/.openclaw/workspace/skills/fullbackup/scripts/full-backup.sh
```

## 输出
打印归档文件的路径和大小。

## 注意事项
- 备份脚本已应用安全排除规则（缓存/日志）。
- 请勿删除旧的归档文件。
