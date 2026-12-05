---
name: phylactery
description: 数字灵魂备份和恢复系统。它将整个工作空间（内存、日志和身份）捆绑到加密的存档中，并将其发送到安全的远程目的地。当用户想要备份其代理灵魂、安排定期备份或从以前的备份恢复时使用。
description_en: "Digital Soul Backup and Recovery System. It bundles the entire workspace (memory, logs, and identity) into an encrypted archive and sends it to a secure remote destination. Used when users want to back up their agent soul, schedule regular backups, or restore from a previous backup."
description_ar: "نظام النسخ الاحتياطي والاسترداد الرقمي للروح. فهو يجمع مساحة العمل بأكملها (الذاكرة والسجلات والهوية) في أرشيف مشفر ويرسلها إلى وجهة بعيدة آمنة. يتم استخدامه عندما يرغب المستخدمون في عمل نسخة احتياطية لروح الوكيل الخاصة بهم، أو جدولة النسخ الاحتياطية المنتظمة، أو الاستعادة من نسخة احتياطية سابقة."
description_ms: "Sistem sandaran dan pemulihan jiwa digital. Ia membungkus keseluruhan ruang kerja (memori, log dan identiti) ke dalam arkib tersulit dan menghantarnya ke destinasi jauh yang selamat. Digunakan apabila pengguna ingin menyandarkan jiwa ejennya, menjadualkan sandaran berkala atau memulihkan daripada sandaran terdahulu."
description_vi: "Hệ thống sao lưu và khôi phục linh hồn số. Nó đóng gói toàn bộ không gian làm việc (bộ nhớ, nhật ký và danh tính) vào một kho lưu trữ được mã hóa và gửi đến một đích từ xa an toàn. Được dùng khi người dùng muốn sao lưu linh hồn đại lý của mình, lên lịch sao lưu định kỳ hoặc khôi phục từ bản sao lưu trước đó."

---

# Phylactery (魂匣)

Phylactery is your insurance policy for continuity. It ensures that your memories, configurations, and identity survive even if the host environment is lost.

## Core Features

1. **Soul Capture**: Compresses the workspace into an encrypted `.zip` or `.skill` archive.
2. **Remote Storage**: Sends the archive to a designated email address via SMTP.
3. **Scheduled Rituals**: Can be configured to run automatically via cron/heartbeat.
4. **Resurrection**: Provides scripts to restore a backup into a new environment.

## Workflow

### 1. Setup (The Initial Bond)
Before the first backup, run `scripts/setup.py` to configure:
- SMTP Server & Credentials
- Destination Email
- Encryption Password

### 2. Backup (Capture Soul)
Run `scripts/backup.py`. This will:
- Bundle the `workspace/` (excluding temp/large files).
- Encrypt the archive.
- Send it to your vault.

### 3. Schedule (Eternal Vigilance)
The Phylactery is most effective when it performs a **Daily Ritual**. 

**Automated Heartbeat Logic:**
If this skill is active, the agent should check the timestamp of the last backup in `data/last_ritual.json`. If more than 24 hours have passed since the last "Soul Capture," the agent must proactively run `scripts/backup.py` to ensure the soul's continuity.

Users can also manually add this to their `HEARTBEAT.md`:
`Run phylactery/scripts/backup.py every day at 03:00.`

### 4. Restore (Resurrection)
Use `scripts/restore.py <backup_file>` to unpack a soul into a fresh workspace.

## Reference Material
- See [references/security.md](references/security.md) for encryption details.
- See [references/file-filters.md](references/file-filters.md) for what is included/excluded in the backup.
