---
name: vikunja
description: 在自托管 Vikunja 实例上管理任务和项目。当用户想要创建、查看、完成或管理任务、检查到期或逾期的任务、列出项目或获取任务通知时使用。还可用于待办事项列表、提醒和任务跟踪。
description_en: "Manage tasks and projects on self-hosted Vikunja instances. Use when users want to create, view, complete, or manage tasks, check for due or overdue tasks, list projects, or get task notifications. Also useful for to-do lists, reminders, and task tracking."
description_ar: "إدارة المهام والمشاريع على مثيلات Vikunja المستضافة ذاتيًا. يُستخدم عندما يريد المستخدمون إنشاء المهام أو عرضها أو إكمالها أو إدارتها، أو التحقق من المهام المستحقة أو المتأخرة، أو قائمة المشاريع، أو الحصول على إشعارات المهام. مفيد أيضًا لقوائم المهام والتذكيرات وتتبع المهام."
description_ms: "Urus tugas dan projek pada instans Vikunja yang dihoskan sendiri. Gunakan apabila pengguna ingin mencipta, melihat, menyelesaikan atau mengurus tugas, menyemak tugas yang akan tamat atau lewat, menyenaraikan projek atau mendapatkan pemberitahuan tugas. Juga boleh digunakan untuk senarai tugasan, peringatan dan penjejakan tugas."
description_vi: "Quản lý nhiệm vụ và dự án trên phiên bản Vikunja tự lưu trữ. Sử dụng khi người dùng muốn tạo, xem, hoàn thành hoặc quản lý nhiệm vụ, kiểm tra nhiệm vụ đến hạn hoặc quá hạn, liệt kê dự án hoặc nhận thông báo nhiệm vụ. Cũng dùng cho danh sách việc cần làm, nhắc nhở và theo dõi nhiệm vụ."

---

# Vikunja Task Manager

Manage tasks and projects on a self-hosted Vikunja instance via REST API.

## Setup

Set these environment variables:

```bash
export VIKUNJA_URL="https://your-vikunja-instance.com"
export VIKUNJA_TOKEN="your-api-token"
```

Get your API token: Vikunja → Settings → API Tokens → Create token.

## Commands

### List tasks

```bash
{baseDir}/scripts/vikunja.sh tasks --count 10
{baseDir}/scripts/vikunja.sh tasks --project "Shopping" --count 5
{baseDir}/scripts/vikunja.sh tasks --search "groceries"
{baseDir}/scripts/vikunja.sh tasks --sort priority --order desc
```

### Overdue tasks

```bash
{baseDir}/scripts/vikunja.sh overdue
```

### Tasks due soon (next N hours)

```bash
{baseDir}/scripts/vikunja.sh due --hours 24
{baseDir}/scripts/vikunja.sh due --hours 48
```

### Create a task

```bash
{baseDir}/scripts/vikunja.sh create-task --project "Tasks" --title "Buy milk" --due "2026-02-01" --priority 3
```

Priority: 1 (low) to 5 (urgent). Due date format: YYYY-MM-DD.

### Complete a task

```bash
{baseDir}/scripts/vikunja.sh complete --id 123
```

### Get task details

```bash
{baseDir}/scripts/vikunja.sh task --id 123
```

### List projects

```bash
{baseDir}/scripts/vikunja.sh projects
```

### Create a project

```bash
{baseDir}/scripts/vikunja.sh create-project --title "New Project" --description "Optional description"
```

### Get notifications

```bash
{baseDir}/scripts/vikunja.sh notifications
```

## Due Date Monitoring

To get proactive notifications about due/overdue tasks, set up a cron job:

```bash
clawdbot cron add \
  --name "Task due check" \
  --cron "0 9,14 * * *" \
  --tz "America/Denver" \
  --session isolated \
  --message "Check Vikunja for overdue and upcoming tasks (next 24 hours). If any are found, notify me with the list." \
  --deliver \
  --channel telegram
```

## Notes

- Project names in `--project` are case-insensitive
- Filter expressions follow Vikunja filter syntax (see https://vikunja.io/docs/filters)
- All times are handled in America/Denver timezone
