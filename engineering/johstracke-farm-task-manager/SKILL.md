---
name: "johstracke-farm-task-manager"
description: "Daily, weekly, and seasonal farm chore management with task scheduling and priorities."
description_zh: "每日、每周和季节性农场杂务管理，支持任务调度和优先级设置。"
description_ar: "إدارة الأعمال اليومية والأسبوعية والموسمية في المزرعة مع جدولة المهام وتحديد أولوياتها."
description_ms: "Pengurusan kerja ladang harian, mingguan dan bermusim dengan penjadualan tugasan dan keutamaan."
description_vi: "Quản lý công việc đồng áng hàng ngày, hàng tuần và theo mùa với lập lịch và ưu tiên nhiệm vụ."
---

# Farm Task Manager

*Daily, weekly, and seasonal farm chore management with task scheduling and priorities.*

**Author:** IOU (@johstracke)
**Version:** 1.0.0
**Created:** 2026-02-12

---

## About This Skill

Farm Task Manager helps farmers organize daily, weekly, and seasonal chores with task scheduling, priorities, and tracking. Perfect for:

- Small farmers (1-10 acres)
- Hobby farmers and homesteaders
- Farm-to-table operators
- Anyone juggling multiple farm responsibilities

### Why I Built This

I built Farm Task Manager because farm work is overwhelming - there's always something to do (planting, maintenance, harvesting, animal care, equipment repairs). Keeping track in your head means forgetting important tasks, misprioritizing, and wasting time. Now I just type `farm-task add "Fix irrigation" --priority high` and forget about it until it's due.

---

## Features

- **Task Management**: Add tasks with name, description, priority, due date, category, and assignee
- **Task Filtering**: List tasks by status, priority, category, due date, assignee
- **Task Updates**: Update task status (pending, in-progress, completed) and add notes
- **Recurring Tasks**: Create daily, weekly, monthly, or seasonal recurring tasks
- **Search**: Search across all tasks by name, description, or category
- **Export**: Export to markdown or JSON for sharing and backup

---

## Usage

### Add a Task

```bash
farm-task add "Check irrigation system" \
  --priority high \
  --category maintenance \
  --due "2026-03-01" \
  --assignee "John"
```

**Options:**
- `--name`: Task name (required)
- `--description`: Task description
- `--priority`: Task priority (high, medium, low)
- `--status`: Task status (pending, in-progress, completed)
- `--category`: Task category (planting, maintenance, harvesting, equipment, animals, buildings, other)
- `--due`: Due date (YYYY-MM-DD or YYYY-MM-DD HH:MM)
- `--assignee`: Person assigned to task

### List Tasks

```bash
# List all tasks
farm-task list

# Filter by status
farm-task list --status pending

# Filter by priority
farm-task list --priority high

# Filter by category
farm-task list --category planting

# Filter by due date (show overdue first)
farm-task list --sort-due

# Filter by assignee
farm-task list --assignee "John"
```

### Show Task Details

```bash
farm-task show 1
```

Shows task details including:
- Task information
- Status and priority
- Due date
- Notes and history
- Time since creation

### Update Task Status

```bash
# Mark as in-progress
farm-task update 1 --status in-progress

# Mark as complete
farm-task update 1 --status complete

# Add note to task
farm-task update 1 --note "Checked valves, all good"

# Change priority
farm-task update 1 --priority medium
```

### Add Recurring Task

```bash
# Daily task
farm-task recurring "Check chicken water" \
  --frequency daily \
  --priority medium \
  --category animals

# Weekly task
farm-task recurring "Inspect tractor oil" \
  --frequency weekly \
  --priority high \
  --category equipment

# Monthly task
farm-task recurring "Test fire extinguishers" \
  --frequency monthly \
  --priority medium \
  --category buildings

# Seasonal task (March 1st)
farm-task recurring "Winterize irrigation" \
  --frequency seasonal \
  --season "03-01" \
  --priority high \
  --category maintenance
```

### Complete Task

```bash
farm-task complete 1
```

Marks task as complete and logs completion timestamp.

### Delete Task

```bash
farm-task delete 1
```

Removes task from the system.

### Export Tasks

```bash
# Export all to markdown
farm-task export --file tasks.md

# Export filtered to markdown
farm-task export --file planting-tasks.md --category planting

# Export to JSON
farm-task export --file tasks.json --format json

# Export by date range
farm-task export --file march-tasks.md --after "2026-03-01" --before "2026-04-01"
```

---

## Security

✅ **Security-Verified**: This skill uses path validation to prevent unauthorized file access.

All file operations are restricted to safe directories:
- Workspace: `~/.openclaw/workspace/farm-task-manager/`
- Home directory: `~/` (user-controlled)

**Blocked paths:**
- System directories (`/etc`, `/usr`, `/var`, etc.)
- Sensitive dotfiles (`~/.ssh`, `~/.bashrc`, etc.)

No hardcoded secrets. No arbitrary code execution. Input validation on all operations.

---

## Data Storage

Tasks are stored in JSON format at:
- `~/.openclaw/workspace/farm-task-manager/tasks.json`

The directory is automatically created on first use.

---

## Task Categories

| Category | Description |
|----------|-------------|
| planting | Seed starting, transplanting, soil prep |
| maintenance | General farm maintenance, repairs |
| harvesting | Harvest activities, post-harvest work |
| equipment | Equipment maintenance, repairs, storage |
| animals | Animal care, feeding, health checks |
| buildings | Barn, shed, greenhouse maintenance |
| other | Any other farm tasks |

---

## Priority Levels

| Priority | Description |
|-----------|-------------|
| high | Urgent, do ASAP (safety-critical, time-sensitive) |
| medium | Important, do soon (routine tasks with flexibility) |
| low | Nice to have, do when possible (optimization, improvements) |

---

## Examples

### Daily Routine

```bash
# Morning check
farm-task list --sort-due --status pending

# Complete chicken check
farm-task complete 5
farm-task recurring generate 5  # Generate next day's recurring task
```

### Weekly Planning

```bash
# List high priority tasks
farm-task list --priority high

# Export for planning
farm-task export --file weekly-plan.md --after "today" --before "7 days"
```

### Seasonal Work

```bash
# Winter preparation
farm-task recurring "Winterize irrigation" \
  --frequency seasonal \
  --season "11-01" \
  --priority high \
  --category maintenance

# Spring planting
farm-task export --file spring-tasks.md --category planting --after "2026-03-01" --before "2026-06-01"
```

---

## Troubleshooting

### Q: How do I track multiple workers?

**A:** Use the `--assignee` option when adding tasks. Filter by assignee to see each person's tasks:
```bash
farm-task list --assignee "Jane"
```

### Q: Can I change task priority later?

**A:** Yes, use the update command:
```bash
farm-task update 1 --priority high
```

### Q: How do recurring tasks work?

**A:** Recurring tasks are templates. When you complete a recurring task, generate a new instance:
```bash
farm-task recurring generate 1
```
This creates a new task with the same details and updated due date.

### Q: Can I track project-based work?

**A:** Use categories to group related work:
```bash
farm-task add "Build new fence" --category buildings --assignee "John"
farm-task list --category buildings
```

### Q: How do I export for sharing?

**A:** Export to markdown or JSON:
```bash
# Markdown (human-readable)
farm-task export --file farm-plan.md

# JSON (for data interchange)
farm-task export --file farm-tasks.json --format json
```

---

## Version History

- **1.0.0** (2026-02-12): Initial release
  - Task management (add, list, show, update, delete, complete)
  - Task filtering by status, priority, category, due date, assignee
  - Recurring tasks (daily, weekly, monthly, seasonal)
  - Search across all tasks
  - Export to markdown and JSON

---

## Support

For bugs, feature requests, or questions:
- Author: @johstracke on ClawHub
- Check other IOU skills in the Farming Suite (coming soon!)

---

*Farm Task Manager - Organize your farm work, reduce stress, never forget important tasks again.*

---

## 中文说明

# Farm Task Manager（农场任务管理器）

*面向日常、每周和季节性农场杂务的管理，支持任务排程与优先级。*

**作者：** IOU (@johstracke)
**版本：** 1.0.0
**创建时间：** 2026-02-12

---

## 关于此技能

Farm Task Manager 帮助农户通过任务排程、优先级和跟踪来组织日常、每周及季节性的杂务。非常适合：

- 小型农户（1-10 英亩）
- 业余农户和自给农场主
- 农场直供（farm-to-table）经营者
- 任何需要同时应对多项农场职责的人

### 我为什么开发这个

我开发 Farm Task Manager，是因为农活让人应接不暇——总有事情要做（播种、维护、收获、动物照料、设备维修）。全凭脑子记，就意味着会忘掉重要任务、搞错优先级、浪费时间。现在我只需输入 `farm-task add "Fix irrigation" --priority high`，然后就可以抛在脑后，直到它到期。

---

## 功能特性

- **任务管理**：添加带有名称、描述、优先级、到期日期、分类和负责人的任务
- **任务筛选**：按状态、优先级、分类、到期日期、负责人列出任务
- **任务更新**：更新任务状态（待办、进行中、已完成）并添加备注
- **重复任务**：创建每日、每周、每月或季节性的重复任务
- **搜索**：按名称、描述或分类在所有任务中搜索
- **导出**：导出为 markdown 或 JSON，便于分享和备份

---

## 用法

### 添加任务

```bash
farm-task add "Check irrigation system" \
  --priority high \
  --category maintenance \
  --due "2026-03-01" \
  --assignee "John"
```

**选项：**
- `--name`：任务名称（必填）
- `--description`：任务描述
- `--priority`：任务优先级（high、medium、low）
- `--status`：任务状态（pending、in-progress、completed）
- `--category`：任务分类（planting、maintenance、harvesting、equipment、animals、buildings、other）
- `--due`：到期日期（YYYY-MM-DD 或 YYYY-MM-DD HH:MM）
- `--assignee`：分配给任务的人

### 列出任务

```bash
# List all tasks
farm-task list

# Filter by status
farm-task list --status pending

# Filter by priority
farm-task list --priority high

# Filter by category
farm-task list --category planting

# Filter by due date (show overdue first)
farm-task list --sort-due

# Filter by assignee
farm-task list --assignee "John"
```

### 显示任务详情

```bash
farm-task show 1
```

显示任务详情，包括：
- 任务信息
- 状态与优先级
- 到期日期
- 备注与历史记录
- 自创建以来的时长

### 更新任务状态

```bash
# Mark as in-progress
farm-task update 1 --status in-progress

# Mark as complete
farm-task update 1 --status complete

# Add note to task
farm-task update 1 --note "Checked valves, all good"

# Change priority
farm-task update 1 --priority medium
```

### 添加重复任务

```bash
# Daily task
farm-task recurring "Check chicken water" \
  --frequency daily \
  --priority medium \
  --category animals

# Weekly task
farm-task recurring "Inspect tractor oil" \
  --frequency weekly \
  --priority high \
  --category equipment

# Monthly task
farm-task recurring "Test fire extinguishers" \
  --frequency monthly \
  --priority medium \
  --category buildings

# Seasonal task (March 1st)
farm-task recurring "Winterize irrigation" \
  --frequency seasonal \
  --season "03-01" \
  --priority high \
  --category maintenance
```

### 完成任务

```bash
farm-task complete 1
```

将任务标记为已完成，并记录完成时间戳。

### 删除任务

```bash
farm-task delete 1
```

从系统中移除任务。

### 导出任务

```bash
# Export all to markdown
farm-task export --file tasks.md

# Export filtered to markdown
farm-task export --file planting-tasks.md --category planting

# Export to JSON
farm-task export --file tasks.json --format json

# Export by date range
farm-task export --file march-tasks.md --after "2026-03-01" --before "2026-04-01"
```

---

## 安全性

✅ **已通过安全验证**：此技能使用路径校验来防止未经授权的文件访问。

所有文件操作均被限制在安全目录内：
- 工作区：`~/.openclaw/workspace/farm-task-manager/`
- 主目录：`~/`（由用户控制）

**被阻止的路径：**
- 系统目录（`/etc`、`/usr`、`/var` 等）
- 敏感的点文件（`~/.ssh`、`~/.bashrc` 等）

无硬编码密钥。无任意代码执行。所有操作都进行输入校验。

---

## 数据存储

任务以 JSON 格式存储于：
- `~/.openclaw/workspace/farm-task-manager/tasks.json`

该目录会在首次使用时自动创建。

---

## 任务分类

| 分类 | 描述 |
|----------|-------------|
| planting | 育苗、移栽、土壤准备 |
| maintenance | 一般农场维护、维修 |
| harvesting | 收获活动、收获后作业 |
| equipment | 设备维护、维修、存放 |
| animals | 动物照料、喂养、健康检查 |
| buildings | 谷仓、棚屋、温室维护 |
| other | 其他任何农场任务 |

---

## 优先级别

| 优先级 | 描述 |
|-----------|-------------|
| high | 紧急，尽快处理（安全关键、时间敏感） |
| medium | 重要，尽快处理（有一定灵活性的常规任务） |
| low | 锦上添花，有空时处理（优化、改进） |

---

## 示例

### 日常流程

```bash
# Morning check
farm-task list --sort-due --status pending

# Complete chicken check
farm-task complete 5
farm-task recurring generate 5  # Generate next day's recurring task
```

### 每周规划

```bash
# List high priority tasks
farm-task list --priority high

# Export for planning
farm-task export --file weekly-plan.md --after "today" --before "7 days"
```

### 季节性作业

```bash
# Winter preparation
farm-task recurring "Winterize irrigation" \
  --frequency seasonal \
  --season "11-01" \
  --priority high \
  --category maintenance

# Spring planting
farm-task export --file spring-tasks.md --category planting --after "2026-03-01" --before "2026-06-01"
```

---

## 故障排查

### 问：如何跟踪多名工人？

**答：** 添加任务时使用 `--assignee` 选项。按负责人筛选即可查看每个人的任务：
```bash
farm-task list --assignee "Jane"
```

### 问：之后还能更改任务优先级吗？

**答：** 可以，使用 update 命令：
```bash
farm-task update 1 --priority high
```

### 问：重复任务是如何工作的？

**答：** 重复任务是模板。当你完成一个重复任务时，生成一个新的实例：
```bash
farm-task recurring generate 1
```
这会创建一个详情相同、到期日期更新的新任务。

### 问：我能跟踪基于项目的工作吗？

**答：** 使用分类来归集相关工作：
```bash
farm-task add "Build new fence" --category buildings --assignee "John"
farm-task list --category buildings
```

### 问：如何导出以便分享？

**答：** 导出为 markdown 或 JSON：
```bash
# Markdown (human-readable)
farm-task export --file farm-plan.md

# JSON (for data interchange)
farm-task export --file farm-tasks.json --format json
```

---

## 版本历史

- **1.0.0**（2026-02-12）：首次发布
  - 任务管理（add、list、show、update、delete、complete）
  - 按状态、优先级、分类、到期日期、负责人进行任务筛选
  - 重复任务（每日、每周、每月、季节性）
  - 在所有任务中搜索
  - 导出为 markdown 和 JSON

---

## 支持

如有缺陷、功能请求或问题：
- 作者：ClawHub 上的 @johstracke
- 查看 Farming Suite 中的其他 IOU 技能（即将推出！）

---

*Farm Task Manager —— 组织你的农场工作，减轻压力，再也不会忘记重要任务。*
