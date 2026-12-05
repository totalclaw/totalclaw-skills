---
name: cron-backup
description: 通过版本跟踪和清理设置计划的自动备份。当用户需要 (1) 安排目录或文件的定期备份，(2) 监视版本更改并在更新时备份，(3) 自动清理旧备份以节省空间，(4) 为配置文件、代码存储库或用户数据创建备份策略时使用。
description_en: "Automatic backups scheduled with version tracking and cleaning Settings. Use when users need to (1) schedule regular backups of directories or files, (2) monitor version changes and back up when updated, (3) automatically clean up old backups to save space, (4) create backup policies for configuration files, code repositories, or user data."
description_ar: "تمت جدولة عمليات النسخ الاحتياطي التلقائي مع تتبع الإصدار وتنظيفه الإعدادات. يُستخدم عندما يحتاج المستخدمون إلى (1) جدولة النسخ الاحتياطية المنتظمة للأدلة أو الملفات، (2) مراقبة تغييرات الإصدار وإجراء النسخ الاحتياطي عند التحديث، (3) تنظيف النسخ الاحتياطية القديمة تلقائيًا لتوفير المساحة، (4) إنشاء سياسات النسخ الاحتياطي لملفات التكوين أو مستودعات التعليمات البرمجية أو بيانات المستخدم."
description_ms: "Sandaran automatik Tetapan pelan melalui penjejakan versi dan pembersihan. Gunakan apabila pengguna perlu (1) menjadualkan sandaran berkala direktori atau fail, (2) memantau perubahan versi dan membuat sandaran semasa kemas kini, (3) membersihkan sandaran lama secara automatik untuk menjimatkan ruang, (4) mencipta strategi sandaran untuk fail konfigurasi, repositori kod atau data pengguna."
description_vi: "Thiết lập sao lưu tự động theo lịch với theo dõi phiên bản và dọn dẹp. Dùng khi người dùng cần (1) lên lịch sao lưu định kỳ thư mục hoặc tệp, (2) giám sát thay đổi phiên bản và sao lưu khi cập nhật, (3) tự động dọn dẹp bản sao lưu cũ để tiết kiệm dung lượng, (4) tạo chiến lược sao lưu cho tệp cấu hình, kho mã hoặc dữ liệu người dùng."

---

# Cron Backup

Automated backup scheduling with version detection and intelligent cleanup.

## Quick Start

### One-Time Backup
```bash
# Backup a directory with timestamp
./scripts/backup.sh /path/to/source /path/to/backup/dir

# Backup with custom name
./scripts/backup.sh /path/to/source /path/to/backup/dir my-backup
```

### Schedule Daily Backup
```bash
# Set up daily backup at 2 AM
./scripts/setup-cron.sh daily /path/to/source /path/to/backup/dir "0 2 * * *"
```

### Version-Aware Backup
```bash
# Backup only when version changes
./scripts/backup-versioned.sh /path/to/source /path/to/version/file /path/to/backup/dir
```

### Cleanup Old Backups
```bash
# Keep only last 7 days of backups
./scripts/cleanup.sh /path/to/backup/dir 7
```

## Core Capabilities

### 1. Directory Backup
- Creates timestamped tar.gz archives
- Preserves file permissions and structure
- Excludes common temp files (node_modules, .git, etc.)

### 2. Version-Triggered Backup
- Monitors version file or command output
- Backs up only when version changes
- Useful for software updates

### 3. Scheduled Execution
- Integrates with system cron
- Supports custom schedules
- Logs execution results

### 4. Automatic Cleanup
- Deletes backups older than N days
- Keeps minimum number of backups
- Prevents disk space exhaustion

## Scripts

All scripts are in `scripts/` directory:

- `backup.sh` - Single backup execution
- `backup-versioned.sh` - Version-triggered backup
- `setup-cron.sh` - Cron job setup
- `cleanup.sh` - Old backup cleanup
- `list-backups.sh` - List available backups

## Backup Naming Convention

Backups follow the pattern: `{name}_YYYYMMDD_HHMMSS.tar.gz`

Examples:
- `openclabak_20260204_101500.tar.gz`
- `myapp_20260204_000000.tar.gz`

## Workflow

### Setting Up Automated Backups

1. **Decide backup strategy**
   - What to backup (source directory)
   - Where to store (backup directory)
   - How often (schedule)
   - Retention policy (cleanup days)

2. **Run initial backup**
   ```bash
   ./scripts/backup.sh /source /backup
   ```

3. **Set up schedule**
   ```bash
   ./scripts/setup-cron.sh daily /source /backup "0 2 * * *"
   ```

4. **Configure cleanup**
   ```bash
   ./scripts/setup-cron.sh cleanup /backup "" "0 3 * * *" 7
   ```

### Version-Aware Backup Workflow

For software that changes version (like OpenClaw):

1. **Identify version source**
   - Command: `openclaw --version`
   - File: `/path/to/version.txt`

2. **Set up versioned backup**
   ```bash
   ./scripts/backup-versioned.sh /app /app/version.txt /backups/app
   ```

3. **Schedule version check**
   ```bash
   ./scripts/setup-cron.sh versioned /app /backups/app "0 */6 * * *"
   ```

## Common Patterns

### Pattern 1: Daily User Data Backup
```bash
# Backup workspace daily, keep 30 days
./scripts/setup-cron.sh daily /home/user/workspace /backups/workspace "0 2 * * *"
./scripts/setup-cron.sh cleanup /backups/workspace "" "0 3 * * *" 30
```

### Pattern 2: Version-Aware Application Backup
```bash
# Backup when application updates
./scripts/setup-cron.sh versioned /opt/myapp /backups/myapp "0 */6 * * *"
./scripts/setup-cron.sh cleanup /backups/myapp "" "0 4 * * 0" 10
```

### Pattern 3: Multi-Directory Backup
```bash
# Backup multiple directories
./scripts/backup.sh /home/user/.config /backups/config
./scripts/backup.sh /home/user/projects /backups/projects
```

## Cron Schedule Format

Standard cron format: `minute hour day month weekday`

Common schedules:
- Daily at 2 AM: `0 2 * * *`
- Every 6 hours: `0 */6 * * *`
- Weekly on Sunday: `0 0 * * 0`
- Every 30 minutes: `*/30 * * * *`

## Cleanup Policies

- **Time-based**: Keep backups for N days
- **Count-based**: Keep last N backups
- **Combined**: Default keeps 7 days minimum, but at least 3 backups

## Troubleshooting

- **Permission denied**: Ensure scripts are executable (`chmod +x scripts/*.sh`)
- **Cron not running**: Check cron service status (`systemctl status cron`)
- **Disk full**: Run cleanup manually or reduce retention period
- **Backup fails**: Check source directory exists and is readable
