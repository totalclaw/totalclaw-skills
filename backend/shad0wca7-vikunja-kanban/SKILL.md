---
name: "shad0wca7-vikunja-kanban"
description: "Manage a Vikunja kanban board via API. Read status, create/move/complete tasks, and integrate with heartbeat and triage crons."
description_zh: "通过 API 管理 Vikunja 看板。读取状态、创建/移动/完成任务，并与心跳和分诊定时任务集成。"
description_ar: "إدارة لوحة كانبان Vikunja عبر API. اقرأ الحالة، وأنشئ المهام أو انقلها أو أكملها، ودمجها مع نبضات القلب ومهام الفرز المجدولة."
description_ms: "Urus papan kanban Vikunja melalui API. Baca status, cipta/gerakkan/selesaikan tugasan dan integrasikan dengan cron heartbeat dan triage."
description_vi: "Quản lý bảng kanban Vikunja qua API. Đọc trạng thái, tạo/di chuyển/hoàn thành nhiệm vụ và tích hợp với heartbeat và triage crons."
---

# Vikunja Kanban Skill

Manage a Vikunja kanban board via API. Read status, create/move/complete tasks, and integrate with heartbeat and triage crons.

## Config

Credentials stored in `secrets/vikunja.env`:
```
VIKUNJA_URL=https://your-vikunja-instance
VIKUNJA_TOKEN=${VIKUNJA_TOKEN}
VIKUNJA_PROJECT_ID=1
VIKUNJA_VIEW_ID=4
```

## Authentication

All scripts use a **long-lived API token** (expires 2030-01-01). No JWT login needed.
- Permissions: tasks (read_all, update, create, delete), projects (read_all, update, create)
- JWT login credentials kept in `secrets/vikunja.env` for reference only

## Bucket IDs

| ID | Name | Purpose |
|----|------|---------|
| 1 | 🔴 Urgent | Needs immediate attention |
| 2 | ⏳ Waiting On | Sent/requested, awaiting reply |
| 7 | ⚠️ System Issues | Infra/system problems |
| 8 | 🚧 Active Projects | In progress |
| 9 | 📅 Upcoming | Scheduled/future |
| 10 | 📥 Inbox | New items, untriaged |
| 3 | ✅ Done | Completed |

## Scripts

All scripts are in the skill's `scripts/` directory. Run from the skill root.

### Read the board
```bash
bash scripts/vikunja-status.sh              # All buckets
bash scripts/vikunja-status.sh "Urgent"     # Filter by bucket name
```

### Add a task
```bash
bash scripts/vikunja-add-task.sh "Title" "Description" BUCKET_ID [PRIORITY]
# Priority: 0=unset, 1=low, 2=medium, 3=high, 4=urgent
# Example: bash scripts/vikunja-add-task.sh "Fix DNS" "Check records" 1 4
```

### Move a task between buckets
```bash
bash scripts/vikunja-move-task.sh TASK_ID BUCKET_ID
# Example: bash scripts/vikunja-move-task.sh 15 3  # Move to Done
```

### Complete a task
```bash
bash scripts/vikunja-complete-task.sh TASK_ID
```

## Heartbeat Integration

The heartbeat cron reads from Vikunja:
```bash
bash scripts/vikunja-status.sh
```
- Check 🔴 Urgent for items aging >1h
- If Vikunja unreachable, fall back to `scripts/nc-status-board.sh read`

## Email Triage Integration

Email triage adds Action Required items to the Inbox bucket:
```bash
bash scripts/vikunja-add-task.sh "Email subject" "Brief description" 10 3
```

## API Reference

- **Base URL:** https://your-vikunja-instance/api/v1
- **Auth:** POST /login with username/password → JWT token (short-lived)
- **Tasks:** PUT /projects/{id}/tasks (create), POST /tasks/{id} (update)
- **Buckets:** POST /projects/{id}/views/{view}/buckets/{bucket}/tasks (move task)
- **Views:** GET /projects/{id}/views/{view}/tasks (list tasks by bucket)
- **Projects:** POST /projects/{id} (update title/settings), GET /projects (list all)
- **Sharing:** PUT /projects/{id}/users `{"username":"...", "right":N}` (add user)
- **Users:** GET /users?s=query (search), POST /user/password (self-service password change)

## Known API Bugs & Gotchas

### Sharing permissions ignored on creation
`PUT /projects/{id}/users` ignores the `right` field — always creates with permission=0 (read-only).
**Workaround:** Set permission directly in PostgreSQL:
```sql
UPDATE users_projects SET permission = 2 WHERE user_id = X AND project_id = Y;
```
Permission values: 0=read-only, 1=read+write, 2=admin

### Default Inbox project cannot be deleted
Every new user gets an auto-created "Inbox" project. `DELETE /projects/{id}` returns error 3012.
**Workaround:** Rename it: `POST /projects/{id}` with `{"title":"New Name"}`

### Password change is self-service only
No admin endpoint to change another user's password. Must login as the target user:
`POST /api/v1/user/password` with `{"old_password":"...", "new_password":"..."}`

### API token creation needs both tasks AND projects permissions
Tokens with only `tasks` permissions cannot read kanban views (returns 401).
Must include: `"permissions":{"tasks":["read_all","update","create","delete"],"projects":["read_all","update","create"]}`

### Token creation endpoint
`PUT /api/v1/tokens` to create, `GET /api/v1/tokens` to list, `DELETE /api/v1/tokens/{id}` to remove.
Required fields: `title`, `expires_at` (ISO-8601), `permissions` (object with permission groups).

## Notes

- **Long-lived API token** used (expires 2030) — no JWT login overhead
- Vikunja uses PUT for creation, POST for updates (unusual)
- Bucket IDs are specific to the Kanban view (view_id=4)
- Project name: "Kit Operations" (renamed from default "Inbox")
- Project shared: Kit (id:1, admin/owner), Alex (id:2, admin via DB fix)
- Token has tasks + projects permissions; covers all kanban operations
- Each user gets a default project that can't be deleted — rename to avoid confusion

---

## 中文说明

# Vikunja Kanban Skill

通过 API 管理 Vikunja 看板。读取状态、创建/移动/完成任务，并与 heartbeat 和 triage 定时任务集成。

## 配置

凭据存储在 `secrets/vikunja.env` 中：
```
VIKUNJA_URL=https://your-vikunja-instance
VIKUNJA_TOKEN=${VIKUNJA_TOKEN}
VIKUNJA_PROJECT_ID=1
VIKUNJA_VIEW_ID=4
```

## 认证

所有脚本使用**长期有效的 API 令牌**（2030-01-01 过期）。无需 JWT 登录。
- 权限：tasks（read_all、update、create、delete）、projects（read_all、update、create）
- `secrets/vikunja.env` 中保留 JWT 登录凭据仅供参考

## 桶 ID

| ID | Name | Purpose |
|----|------|---------|
| 1 | 🔴 Urgent | 需要立即关注 |
| 2 | ⏳ Waiting On | 已发送/已请求，等待回复 |
| 7 | ⚠️ System Issues | 基础设施/系统问题 |
| 8 | 🚧 Active Projects | 进行中 |
| 9 | 📅 Upcoming | 已排期/未来 |
| 10 | 📥 Inbox | 新项目，未分类 |
| 3 | ✅ Done | 已完成 |

## 脚本

所有脚本位于 skill 的 `scripts/` 目录中。从 skill 根目录运行。

### 读取看板
```bash
bash scripts/vikunja-status.sh              # All buckets
bash scripts/vikunja-status.sh "Urgent"     # Filter by bucket name
```

### 添加任务
```bash
bash scripts/vikunja-add-task.sh "Title" "Description" BUCKET_ID [PRIORITY]
# Priority: 0=unset, 1=low, 2=medium, 3=high, 4=urgent
# Example: bash scripts/vikunja-add-task.sh "Fix DNS" "Check records" 1 4
```

### 在桶之间移动任务
```bash
bash scripts/vikunja-move-task.sh TASK_ID BUCKET_ID
# Example: bash scripts/vikunja-move-task.sh 15 3  # Move to Done
```

### 完成任务
```bash
bash scripts/vikunja-complete-task.sh TASK_ID
```

## Heartbeat 集成

heartbeat 定时任务从 Vikunja 读取：
```bash
bash scripts/vikunja-status.sh
```
- 检查 🔴 Urgent 中存在超过 1 小时的项目
- 如果 Vikunja 不可达，回退到 `scripts/nc-status-board.sh read`

## 邮件分类集成

邮件分类将 Action Required 项目添加到 Inbox 桶：
```bash
bash scripts/vikunja-add-task.sh "Email subject" "Brief description" 10 3
```

## API 参考

- **Base URL:** https://your-vikunja-instance/api/v1
- **Auth:** POST /login，使用用户名/密码 → JWT 令牌（短期有效）
- **Tasks:** PUT /projects/{id}/tasks（创建），POST /tasks/{id}（更新）
- **Buckets:** POST /projects/{id}/views/{view}/buckets/{bucket}/tasks（移动任务）
- **Views:** GET /projects/{id}/views/{view}/tasks（按桶列出任务）
- **Projects:** POST /projects/{id}（更新标题/设置），GET /projects（列出全部）
- **Sharing:** PUT /projects/{id}/users `{"username":"...", "right":N}`（添加用户）
- **Users:** GET /users?s=query（搜索），POST /user/password（自助修改密码）

## 已知 API 缺陷与坑

### 创建时共享权限被忽略
`PUT /projects/{id}/users` 会忽略 `right` 字段 —— 始终以 permission=0（只读）创建。
**变通方案：** 直接在 PostgreSQL 中设置权限：
```sql
UPDATE users_projects SET permission = 2 WHERE user_id = X AND project_id = Y;
```
权限值：0=只读，1=读+写，2=管理员

### 默认 Inbox 项目无法删除
每个新用户都会获得一个自动创建的 "Inbox" 项目。`DELETE /projects/{id}` 返回错误 3012。
**变通方案：** 重命名它：`POST /projects/{id}`，使用 `{"title":"New Name"}`

### 密码修改仅限自助
没有用于修改其他用户密码的管理员端点。必须以目标用户身份登录：
`POST /api/v1/user/password`，使用 `{"old_password":"...", "new_password":"..."}`

### API 令牌创建需要同时具备 tasks 和 projects 权限
仅具有 `tasks` 权限的令牌无法读取看板视图（返回 401）。
必须包含：`"permissions":{"tasks":["read_all","update","create","delete"],"projects":["read_all","update","create"]}`

### 令牌创建端点
`PUT /api/v1/tokens` 创建，`GET /api/v1/tokens` 列出，`DELETE /api/v1/tokens/{id}` 移除。
必需字段：`title`、`expires_at`（ISO-8601）、`permissions`（含权限组的对象）。

## 说明

- 使用**长期有效的 API 令牌**（2030 过期）—— 无 JWT 登录开销
- Vikunja 使用 PUT 创建、POST 更新（不寻常）
- 桶 ID 特定于看板视图（view_id=4）
- 项目名称："Kit Operations"（从默认的 "Inbox" 重命名）
- 项目共享给：Kit（id:1，管理员/所有者）、Alex（id:2，通过数据库修复获得管理员权限）
- 令牌具有 tasks + projects 权限；覆盖所有看板操作
- 每个用户都会获得一个无法删除的默认项目 —— 重命名以避免混淆
