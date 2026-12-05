---
name: gitbackup
description: 创建 OpenClaw 工作区存储库的本地 Git 捆绑包备份。在 Telegram 中运行 /gitbackup 或用户要求将 Git 历史记录/引用备份到本地文件时使用。
description_en: "Create a local Git bundle backup of the OpenClaw Workspace repository. Used when running /gitbackup in Telegram or when the user requests that Git history/references be backed up to a local file."
description_ar: "قم بإنشاء نسخة احتياطية محلية لحزمة Git لمستودع OpenClaw مساحة العمل. يُستخدم عند تشغيل /gitbackup في Telegram أو عندما يطلب المستخدم نسخ سجل/مراجع Git احتياطيًا إلى ملف محلي."
description_ms: "Cipta sandaran berkas Git setempat bagi repositori OpenClaw Ruang Kerja. Gunakan apabila menjalankan /gitbackup dalam Telegram atau apabila pengguna meminta sandaran sejarah/rujukan Git ke fail setempat."
description_vi: "Tạo bản sao lưu gói Git cục bộ của kho lưu trữ OpenClaw Không gian làm việc. Sử dụng khi chạy /gitbackup trong Telegram hoặc khi người dùng yêu cầu sao lưu lịch sử/tham chiếu Git vào tệp cục bộ."

---

# Git Backup (local bundle)

## Overview
Create a self-contained Git bundle of the workspace repo and store it in `/root/.openclaw/backups`.

## Quick start
Run the bundled script:
```bash
bash /root/.openclaw/workspace/skills/gitbackup/scripts/git-backup.sh
```

## Output
Print the bundle path and size. The bundle filename includes UTC timestamp.

## Notes
- If the workspace is not a Git repo, exit with a clear error.
- Do not delete older bundles.
