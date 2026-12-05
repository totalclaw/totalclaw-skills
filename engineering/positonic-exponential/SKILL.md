---
name: exponential
version: 1.0.0
description: |
  通过“exponential”CLI 管理 Exponential 中的任务、项目和工作区。在创建、列出或更新操作/任务、查看项目、检查今天的任务、管理看板或任何指数生产力工作流程时使用。触发“创建任务”、“我的盘子里有什么”、“列出操作”、“更新任务”、“指数”、“每日计划”或项目管理请求。
description_en: >-
  Manage tasks, projects and workspaces in Exponential via "exponential" CLI. Use when creating, listing or updating actions/tasks, viewing projects, checking today's tasks, managing boards or any Exponential productivity workflow. Triggers on "create task", "what's on my plate", "list actions", "update task", "exponential", "daily plan" or project management requests.
description_ar: >-
  إدارة المهام والمشاريع ومساحات العمل في Exponential عبر "exponential" CLI. استخدمها عند إنشاء أو سرد أو تحديث الإجراءات/المهام أو عرض المشاريع أو فحص مهام اليوم أو إدارة لوحة كانبان أو أي سير عمل إنتاجية في Exponential. تُفعّل مع "إنشاء مهمة" و"ما في صحني" و"سرد الإجراءات" و"تحديث مهمة" و"exponential" و"الخطة اليومية" أو طلبات إدارة المشاريع.
description_ms: >-
  Urus tugasan, projek dan Ruang Kerja dalam Exponential melalui "exponential" CLI. Gunakan semasa mencipta, menyenaraikan atau mengemas kini tindakan/tugasan, melihat projek, menyemak tugasan hari ini, mengurus papan kanban atau sebarang Aliran Kerja produktiviti Exponential. Picu "cipta tugasan", "apa dalam pinggan saya", "senaraikan tindakan", "kemas kini tugasan", "exponential", "pelan harian" atau permintaan pengurusan projek.
description_vi: >-
  Quản lý tác vụ, dự án và Không gian làm việc trong Exponential thông qua "exponential" CLI. Sử dụng khi tạo, liệt kê hoặc cập nhật thao tác/tác vụ, xem dự án, kiểm tra tác vụ hôm nay, quản lý bảng kanban hoặc bất kỳ quy trình năng suất Exponential Quy trình nào. Kích hoạt "tạo tác vụ", "có gì trong đĩa của tôi", "liệt kê thao tác", "cập nhật tác vụ", "exponential", "kế hoạch hàng ngày" hoặc yêu cầu quản lý dự án.

---

# Exponential CLI Skill

Exponential is an AI-native productivity platform. This skill uses the `exponential` CLI to manage actions (tasks), projects, and workspaces.

## Prerequisites

```bash
npm install -g exponential-cli
exponential auth login --token <JWT> --api-url https://www.exponential.im
```

Verify: `exponential --help` should show available commands.

## Commands

### Actions (Tasks)

**List actions:**
```bash
exponential actions list [--project <id>] [--status <BACKLOG|TODO|IN_PROGRESS|IN_REVIEW|DONE>] [--assignee <id>]
```

**Today's actions:**
```bash
exponential actions today [--workspace <id>]
```

**Date range:**
```bash
exponential actions range --start 2026-01-01 --end 2026-01-31 [--workspace <id>]
```

**Kanban board:**
```bash
exponential actions kanban [--project <id>] [--status <status>] [--assignee <id>]
```

**Create action:**
```bash
exponential actions create -n "Task name" [-d "Description"] [-p <projectId>] [--priority "1st Priority"] [--due 2026-03-01] [--effort 60]
```

**Update action:**
```bash
exponential actions update --id <actionId> [-n "New name"] [-d "New desc"] [-p <projectId>] [--priority "2nd Priority"] [--status COMPLETED] [--kanban DONE] [--due 2026-03-15]
```
Clear a due date: `--due null`

### Projects

```bash
exponential projects list
```

### Workspaces

```bash
exponential workspaces list
```

## Priority Values

`Quick` | `Scheduled` | `1st Priority` | `2nd Priority` | `3rd Priority` | `4th Priority` | `5th Priority` | `Errand` | `Remember` | `Watch` | `Someday Maybe`

## Kanban Statuses

`BACKLOG` | `TODO` | `IN_PROGRESS` | `IN_REVIEW` | `DONE` | `CANCELLED`

## Action Statuses

`ACTIVE` | `COMPLETED` | `CANCELLED`

## Output

- **TTY** (interactive): pretty-printed with colors
- **Piped/scripted**: JSON output (auto-detected)
- Force JSON: `--json`
- Force pretty: `--pretty`

## JSON Output Shape

Actions list:
```json
{
  "actions": [{ "id": "...", "name": "...", "status": "ACTIVE", "priority": "1st Priority", "kanbanStatus": "TODO", "project": { "id": "...", "name": "..." }, "dueDate": null }],
  "total": 1,
  "filters": {}
}
```

Single action (create/update):
```json
{ "id": "...", "name": "...", "status": "ACTIVE", "priority": "Quick", "kanbanStatus": "TODO", "project": { "id": "...", "name": "..." } }
```

## Workflow Patterns

**Create tasks for a project:**
1. `exponential projects list` → find the project ID
2. `exponential actions create -n "Task" -p <projectId> --priority "1st Priority"`

**Triage daily work:**
1. `exponential actions today` → see what's due
2. `exponential actions update --id <id> --kanban IN_PROGRESS` → start working
3. `exponential actions update --id <id> --kanban DONE` → mark complete

**Review project board:**
1. `exponential actions kanban --project <id>` → see full board
2. Filter by status: `--status IN_PROGRESS`
