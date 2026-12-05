---
name: google-tasks
version: 1.0.0
description: |
  使用 Google 任务 API 获取、显示、创建和删除 Google 任务。当用户要求检查、查看、列出、获取、添加、创建、移除或删除其 Google 任务、待办事项列表或任务项时使用。使用带有curl 和jq 的bash 脚本自动处理OAuth 身份验证。
description_en: "Use Google Tasks API to fetch, display, create, and delete Google Tasks. Use when users ask to check, view, list, get, add, create, remove, or delete their Google Tasks, to-do lists, or task items. Automate OAuth authentication with bash scripts using curl and jq."
description_ar: "استخدم مهام Google API للحصول على مهام Google وعرضها وإنشائها وحذفها. يُستخدم عندما يطلب المستخدم التحقق من مهام Google أو قوائم المهام أو عناصر المهام الخاصة به أو عرضها أو سردها أو الحصول عليها أو إضافتها أو إنشائها أو إزالتها أو حذفها. استخدم نص bash مع curl وjq للتعامل تلقائيًا مع مصادقة OAuth."
description_ms: "Dapatkan, paparkan, cipta dan padam Google Tugasan menggunakan API Google Tugasan. Gunakan apabila pengguna meminta untuk menyemak, melihat, menyenaraikan, mendapatkan, menambah, mencipta, membuang atau memadam Google Tugasan, senarai tugasan atau item tugasan mereka. Gunakan skrip bash dengan curl dan jq untuk mengendalikan OAuth pengesahan identiti secara automatik."
description_vi: "Lấy, hiển thị, tạo và xóa Google Tasks bằng API Google Tasks. Sử dụng khi người dùng yêu cầu kiểm tra, xem, liệt kê, lấy, thêm, tạo, gỡ bỏ hoặc xóa Google Tasks, danh sách việc cần làm hoặc mục công việc của họ. Tự động xử lý xác thực OAuth bằng script bash với curl và jq."
author: OpenClaw Community
keywords: [google-tasks, tasks, todo, productivity, bash, oauth]
license: MIT
---

# Google Tasks Skill

Manage Google Tasks from all task lists using lightweight bash scripts.

## Quick Start

### View tasks
```bash
bash scripts/get_tasks.sh
```

### Create a task
```bash
# Using default list (configured in google-tasks-config.sh)
bash scripts/create_task.sh "Task title" ["due-date"] ["notes"]

# Specifying list name
bash scripts/create_task.sh "List Name" "Task title" ["due-date"] ["notes"]
```

Examples:
```bash
# Simple task (uses default list)
bash scripts/create_task.sh "Buy groceries"

# Task with due date (uses default list)
bash scripts/create_task.sh "Finish report" "2026-02-10"

# Task with specific list
bash scripts/create_task.sh "Work" "Finish report" "2026-02-10"

# Task with list, due date, and notes
bash scripts/create_task.sh "Personal" "Call mom" "2026-02-05" "Ask about her health"
```

**Default list configuration:**
Edit `google-tasks-config.sh` to set your default list:
```bash
DEFAULT_LIST="Private"  # Change to your preferred default
```

### Delete a task
```bash
bash scripts/delete_task.sh "List Name" <task-number-or-title>
```

Examples:
```bash
# Delete by task number (position in list)
bash scripts/delete_task.sh "Work" 2

# Delete by task title
bash scripts/delete_task.sh "Inbox" "Buy groceries"
```

## Requirements

- `jq` - JSON processor (usually pre-installed)
- `curl` - HTTP client (usually pre-installed)
- Valid `token.json` with OAuth access token
- **Scopes required:** `https://www.googleapis.com/auth/tasks` (read + write)

## First-Time Setup

If `token.json` doesn't exist:

1. User needs OAuth credentials (`credentials.json`) - See [setup.md](references/setup.md)
2. Run the Node.js authentication flow first to generate `token.json`
3. Then the bash script can be used for all subsequent calls

## Output Format

```
📋 Your Google Tasks:

📌 List Name
──────────────────────────────────────────────────
  1. ⬜ Task title (due: YYYY-MM-DD)
     Note: Task notes if present
  2. ⬜ Another task

📌 Another List
──────────────────────────────────────────────────
  (no tasks)
```

## File Locations

- `token.json` - Access/refresh tokens (workspace root)
- `google-tasks-config.sh` - Configuration file (default list setting)
- `scripts/get_tasks.sh` - Bash script to view tasks
- `scripts/create_task.sh` - Bash script to create tasks
- `scripts/delete_task.sh` - Bash script to delete tasks
- `references/setup.md` - Detailed setup guide

## Implementation

The bash script uses:
- Google Tasks REST API directly
- `curl` for HTTP requests
- `jq` for JSON parsing
- Bearer token authentication from `token.json`

No Python dependencies required.

## Troubleshooting

**Token expired:**
```
Error: Invalid credentials
```
Delete `token.json` and re-authenticate.

**Missing jq:**
```
bash: jq: command not found
```
Install jq: `apt-get install jq` or `brew install jq`

For more details, see [setup.md](references/setup.md).
