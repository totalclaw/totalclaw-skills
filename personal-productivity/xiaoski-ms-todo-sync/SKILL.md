---
name: ms-todo-sync
description: |
  通过 Microsoft Graph API 管理 Microsoft To Do 任务的 CLI 技能。
  支持列出、创建、完成、删除、搜索任务和列表，
  查看过期/今天/待处理的任务，并导出数据。
description_en: "CLI skill for managing Microsoft To Do tasks via Microsoft Graph API. Supports listing, creating, completing, deleting, searching tasks and lists, viewing overdue/today/pending tasks, and exporting data."
description_ar: "مهارة CLI لإدارة مهام Microsoft To Do عبر Microsoft Graph API. تدعم سرد المهام والقوائم وإنشائها وإكمالها وحذفها والبحث فيها، وعرض المهام المتأخرة/اليوم/المعلقة، وتصدير البيانات."
description_ms: "Urus CLI Kemahiran tugasan Microsoft To Do melalui Microsoft Graph API. Menyokong senarai, cipta, selesai, padam, cari tugasan dan senarai, lihat tugasan tertunggak/hari ini/tertunda, dan eksport data."
description_vi: "Quản lý CLI Kỹ năng tác vụ Microsoft To Do qua Microsoft Graph API. Hỗ trợ liệt kê, tạo, hoàn thành, xóa, tìm kiếm tác vụ và danh sách, xem tác vụ quá hạn/hôm nay/đang chờ và xuất dữ liệu."
metadata:
  version: 1.0.2
  author: xiaoski@qq.com
  license: MIT License
  tags: [productivity, task-management, microsoft-todo, cli]
  category: productivity
---

# ms-todo-sync

A Microsoft To Do command-line client for managing tasks and lists via Microsoft Graph API.

## Prerequisites

1. **Python >= 3.9** must be installed.
2. **uv** (Python package manager) must be installed. Install via `pip install uv` or see https://docs.astral.sh/uv/.
3. **Working directory**: All commands MUST be run from the root of this skill (the directory containing this SKILL.md file).
4. **Network access**: Requires internet access to Microsoft Graph API endpoints.
5. **Authentication**: First-time use requires interactive login via browser. See [Authentication](#authentication) section.
   - **Token cache**: `~/.mstodo_token_cache.json` (persists across sessions, auto-refreshed)
   - **Device flow cache**: `~/.mstodo_device_flow.json` (temporary)

## Installation & Setup

### First-Time Setup

Before using this skill for the first time, dependencies must be installed:

```bash
# Navigate to skill directory
cd <path-to-ms-todo-sync>

# Install dependencies using uv (recommended - creates isolated environment)
uv sync

# Alternative: Install dependencies with pip (uses global/active Python environment)
pip install -r requirements.txt
```

**Dependencies:**
- Requires `msal` (Microsoft Authentication Library) and `requests`
- Specified in `requirements.txt`
- `uv` creates an isolated virtual environment to avoid conflicts

### Environment Verification

After installation, verify the setup:

```bash
# Check if uv can find the script
uv run scripts/ms-todo-sync.py --help

# Expected: Command help text should be displayed
```

**Troubleshooting:**
- If `uv: command not found`, install uv: `pip install uv`
- If `Python not found`, install Python 3.9 or higher from https://python.org
- If script fails with import errors, ensure dependencies are installed: `uv sync` or `pip install -r requirements.txt`

### Security Notes

- Uses official Microsoft Graph API via Microsoft's `msal` library
- All code is plain Python (.py files), readable and auditable
- Tokens stored locally in `~/.mstodo_token_cache.json`
- All API calls go directly to Microsoft endpoints

## Command Reference

All commands follow this pattern:

```
uv run scripts/ms-todo-sync.py [GLOBAL_OPTIONS] <command> [COMMAND_OPTIONS]
```

### Global Options

| Option | Description |
|--------|-------------|
| `-v, --verbose` | Show detailed information (IDs, dates, notes). **Must be placed BEFORE the subcommand.** |
| `--debug` | Enable debug mode to display API requests and responses. Useful for troubleshooting. **Must be placed BEFORE the subcommand.** |

> ⚠️ **Common mistake**: Global options MUST come before the subcommand.
> - ✅ `uv run scripts/ms-todo-sync.py -v lists`
> - ✅ `uv run scripts/ms-todo-sync.py --debug add "Task"`
> - ❌ `uv run scripts/ms-todo-sync.py lists -v`

---

### Authentication

Authentication uses a two-step device code flow designed for non-interactive/agent environments.

#### `login get` — Get verification code

```bash
uv run scripts/ms-todo-sync.py login get
```

**Output example:**
```
✓ Verification code generated

Please visit the following link to log in:
https://microsoft.com/devicelogin

Enter verification code: ABC123XYZ

Verify with command: ms-todo-sync.py login verify
```

**Agent behavior**: Present the URL and verification code to the user. Wait for the user to confirm they have completed the browser login before proceeding.

#### `login verify` — Complete login

```bash
uv run scripts/ms-todo-sync.py login verify
```

**Output on success:**
```
✓ Authentication successful! Login information saved, you will be logged in automatically next time.
```

**Output on failure:**
```
✗ Authentication failed: <error description>
```

> ⚠️ **This command blocks** until Microsoft's server confirms the user completed browser authentication. Do NOT run this until the user confirms they have completed the browser step.

**Exit code**: 0 on success, 1 on failure.

#### `logout` — Clear saved login

```bash
uv run scripts/ms-todo-sync.py logout
```

Only use when the user explicitly asks to switch accounts or clear login data. Under normal circumstances, the token is cached and login is automatic.

---

### List Management

#### `lists` — List all task lists

```bash
uv run scripts/ms-todo-sync.py lists
uv run scripts/ms-todo-sync.py -v lists  # with IDs and dates
```

**Output example:**
```
📋 Task Lists (3 total):

1. Tasks
2. Work
3. Shopping
```

#### `create-list` — Create a new list

```bash
uv run scripts/ms-todo-sync.py create-list "<name>"
```

| Argument | Required | Description |
|----------|----------|-------------|
| `name` | Yes | Name of the new list |

Output: `✓ List created: <name>`

#### `delete-list` — Delete a list

```bash
uv run scripts/ms-todo-sync.py delete-list "<name>" [-y]
```

| Argument/Option | Required | Description |
|-----------------|----------|-------------|
| `name` | Yes | Name of the list to delete |
| `-y, --yes` | No | Skip confirmation prompt |

> ⚠️ **This is a destructive operation**. Without `-y`, the command will prompt for confirmation. Consider asking the user before deleting important lists.

Output: `✓ List deleted: <name>`

---

### Task Operations

#### `add` — Add a new task

```bash
uv run scripts/ms-todo-sync.py add "<title>" [options]
```

| Option | Required | Default | Description |
|--------|----------|---------|-------------|
| `title` | Yes | — | Task title (positional argument) |
| `-l, --list` | No | (default list) | Target list name. If not specified, uses your Microsoft To Do default list. |
| `-p, --priority` | No | `normal` | Priority: `low`, `normal`, `high` |
| `-d, --due` | No | — | Due date. Accepts days from now (`3` or `3d`) or date (`2026-02-15`). **Note:** Only date is supported, not time. |
| `-r, --reminder` | No | — | Reminder datetime. Formats: `3h` (hours), `2d` (days), `2026-02-15 14:30` (date+time with space, needs quotes), `2026-02-15T14:30:00` (ISO format), `2026-02-15` (date only, defaults to 09:00). |
| `-R, --recurrence` | No | — | Recurrence pattern. Formats: `daily` (every day), `weekdays` (Mon-Fri), `weekly` (every week), `monthly` (every month). With interval: `daily:2` (every 2 days), `weekly:3` (every 3 weeks), `monthly:2` (every 2 months). **Note:** Automatically sets start date. |
| `-D, --description` | No | — | Task description/notes |
| `-t, --tags` | No | — | Comma-separated tags (e.g., `"work,urgent"`) |

**Behavior:** If the specified list doesn't exist, it will be automatically created.

**Output example:**
```
✓ List created: Work
✓ Task added: Complete report
```

#### `complete` — Mark a task as completed

```bash
uv run scripts/ms-todo-sync.py complete "<title>" [-l "<list>"]
```

| Option | Required | Default | Description |
|--------|----------|---------|-------------|
| `title` | Yes | — | Exact task title |
| `-l, --list` | No | (default list) | List name where the task resides. If not specified, uses your default list. |

Output: `✓ Task completed: <title>`

#### `delete` — Delete a task

```bash
uv run scripts/ms-todo-sync.py delete "<title>" [-l "<list>"] [-y]
```

| Option | Required | Default | Description |
|--------|----------|---------|-------------|
| `title` | Yes | — | Exact task title |
| `-l, --list` | No | (default list) | List name. If not specified, uses your default list. |
| `-y, --yes` | No | — | Skip confirmation prompt |

> ⚠️ **This is a destructive operation**. Without `-y`, the command will prompt for confirmation. For routine cleanup or when user intent is clear, `-y` can be used to avoid blocking.

Output: `✓ Task deleted: <title>`

---

### Task Views

#### `tasks` — List tasks in a specific list

```bash
uv run scripts/ms-todo-sync.py tasks "<list>" [-a]
```

| Option | Required | Default | Description |
|--------|----------|---------|-------------|
| `list` | Yes | — | List name (positional argument) |
| `-a, --all` | No | — | Include completed tasks (default: only incomplete) |

**Output example:**
```
📋 Tasks in list "Work" (2 total):

1. [In Progress] Write documentation ⭐
2. [In Progress] Review PR
```

#### `pending` — All incomplete tasks across all lists

```bash
uv run scripts/ms-todo-sync.py pending [-g]
```

| Option | Required | Description |
|--------|----------|-------------|
| `-g, --group` | No | Group results by list |

**Output example (with `-g`):**
```
📋 All incomplete tasks (3 total):

📂 Work:
  [In Progress] Write documentation ⭐
  [In Progress] Review PR

📂 Shopping:
  [In Progress] Buy groceries
```

#### `today` — Tasks due today

```bash
uv run scripts/ms-todo-sync.py today
```

Lists incomplete tasks with due date matching today. Output: `📅 No tasks due today` if none found.

#### `overdue` — Overdue tasks

```bash
uv run scripts/ms-todo-sync.py overdue
```

**Output example:**
```
⚠️  Overdue tasks (1 total):

[In Progress] Submit report ⭐
   List: Work
   Overdue: 3 days
```

#### `detail` — View full task details

```bash
uv run scripts/ms-todo-sync.py detail "<title>" [-l "<list>"]
```

| Option | Required | Default | Description |
|--------|----------|---------|-------------|
| `title` | Yes | — | Task title (supports **partial/fuzzy match**) |
| `-l, --list` | No | (default list) | List name. If not specified, uses your default list. |

When multiple tasks match, returns the most recently modified **incomplete** task. If all matches are completed, returns the most recently modified completed task.

#### `search` — Search tasks by keyword

```bash
uv run scripts/ms-todo-sync.py search "<keyword>"
```

Searches across all lists in both task titles and notes (case-insensitive).

**Output example:**
```
🔍 Search results (1 found):

[In Progress] Write documentation ⭐
   List: Work
```

#### `stats` — Task statistics

```bash
uv run scripts/ms-todo-sync.py stats
```

**Output example:**
```
📊 Task Statistics:

  Total lists: 3
  Total tasks: 15
  Completed: 10
  Pending: 5
  High priority: 2
  Overdue: 1

  Completion rate: 66.7%
```

#### `export` — Export all tasks to JSON

```bash
uv run scripts/ms-todo-sync.py export [-o "<filename>"]
```

| Option | Required | Default | Description |
|--------|----------|---------|-------------|
| `-o, --output` | No | `todo_export.json` | Output file path |

Output: `✓ Tasks exported to: <filename>`

---

## Error Handling

### Exit Codes

| Code | Meaning |
|------|---------|
| `0` | Success |
| `1` | Failure (not logged in, API error, invalid arguments, etc.) |

### Common Error Messages

| Error | Cause | Resolution |
|-------|-------|------------|
| `❌ Not logged in` | No cached token or token expired | Run `login get` then `login verify` |
| `ModuleNotFoundError: No module named 'msal'` | Dependencies not installed | Run `uv sync` or `pip install -r requirements.txt` |
| `❌ List not found: <name>` | Specified list does not exist | Check list name with `lists` command |
| `❌ Task not found: <name>` | No task with exact matching title | Check task title with `tasks` or `search` |
| `❌ Error: <message>` | API or network error | Retry; check network; use `--debug` for details |

---

## Agent Usage Guidelines

### Critical Rules

1. **Working directory**: Always `cd` to the directory containing this SKILL.md before running commands.
2. **Dependency installation**: Before first use or when encountering import errors, run `uv sync` to ensure all dependencies are installed.
3. **Task list organization**: When adding tasks:
   - First, run `lists` to see available task lists
   - If user doesn't specify a list, tasks will be added to their **default list** (wellknownListName: "defaultList")
   - Intelligently categorize tasks into appropriate lists (e.g., "Work", "Personal", "Shopping")
   - If user mentions a context (work, home, shopping, etc.), use or create an appropriate list
   - Lists will be auto-created if they don't exist, so feel free to use meaningful list names
4. **Destructive operations**: For `delete` and `delete-list` commands:
   - These commands will prompt for confirmation by default (blocking behavior)
   - Use `-y` flag to skip confirmation ONLY when:
     - User has explicitly requested to delete without confirmation
     - The deletion intent is unambiguous and confirmed through conversation
   - When in doubt, ask the user for confirmation instead of using `-y`
5. **Global option placement**: `-v` and `--debug` must come BEFORE the subcommand, not after.
6. **Do not retry `login verify` automatically**: This command blocks waiting for user browser interaction. Only call it after the user confirms completion.
7. **Check login status first**: Before performing any task operations, run a lightweight command (e.g., `lists`) to verify authentication. Handle the "Not logged in" error gracefully.

### Recommended Workflow for Agents

```
1. cd <skill_directory>
2. uv sync                                       # Ensure dependencies are installed (first time or after updates)
3. uv run scripts/ms-todo-sync.py lists          # Test auth & see available lists
   → If fails with exit code 1 ("Not logged in"):
     a. uv run scripts/ms-todo-sync.py login get  # Get code
     b. Present URL + code to user
     c. Wait for user confirmation
     d. uv run scripts/ms-todo-sync.py login verify
4. When adding tasks:
   → Analyze task context from user's description
   → Choose or create appropriate list name:
     - Work-related → "Work" list
     - Personal errands → "Personal" list  
     - Shopping items → "Shopping" list
     - Project-specific → Use project name as list
   → Add task with appropriate list via `-l` option
5. Verify results (e.g., list tasks after adding)
```

**Example task categorization:**
- \"Buy milk\" → Shopping list (or default list if no context)
- \"Prepare report for meeting\" → Work list
- \"Call dentist\" → Personal list (or default list)
- \"Review PR for auth service\" → Work or project-specific list

**Note:** If no list is specified, tasks are added to the user's default Microsoft To Do list.

### Task Title Matching

- `complete` and `delete` require **exact title match**.
- `detail` and `search` support **partial/fuzzy keyword match** (case-insensitive).
- When in doubt, use `search` first to find the exact title, then use it in subsequent commands.

### Default List Behavior

When `-l` is not specified, the tool uses your Microsoft To Do default list (typically "Tasks"). To target a specific list, provide the `-l` option.

---

## Quick Examples

```bash
# Check existing lists first
uv run scripts/ms-todo-sync.py lists

# Add task to specific list (list auto-created if needed)
uv run scripts/ms-todo-sync.py add "Report" -l "Work" -p high -d 3 -D "Q4 financials"

# Add task to default list (no -l option)
uv run scripts/ms-todo-sync.py add "Buy milk"

# Add task with reminder in 2 hours
uv run scripts/ms-todo-sync.py add "Call client" -r 2h

# Add task with specific reminder date and time
uv run scripts/ms-todo-sync.py add "Meeting" -d 2026-03-15 -r "2026-03-15 14:30"

# Add recurring tasks
uv run scripts/ms-todo-sync.py add "Daily standup" -l "Work" -R daily -d 7
uv run scripts/ms-todo-sync.py add "Weekly review" -R weekly -d 2026-02-17
uv run scripts/ms-todo-sync.py add "Gym" -R weekdays -l "Personal"  
uv run scripts/ms-todo-sync.py add "Monthly report" -R monthly -p high -d 30

# Search then complete (use exact title from search results)
uv run scripts/ms-todo-sync.py search "report"
uv run scripts/ms-todo-sync.py complete "Report" -l "Work"

# Delete (use -y only when user intent is clear)
uv run scripts/ms-todo-sync.py delete "Old task" -y

# Views
uv run scripts/ms-todo-sync.py -v pending -g          # all pending, grouped
uv run scripts/ms-todo-sync.py -v detail "report"      # task detail with fuzzy match
uv run scripts/ms-todo-sync.py export -o "backup.json"  # export all
```

---

## 中文说明

# ms-todo-sync

一个 Microsoft To Do 命令行客户端，通过 Microsoft Graph API 管理任务和列表。

## 前置条件

1. 必须安装 **Python >= 3.9**。
2. 必须安装 **uv**（Python 包管理器）。通过 `pip install uv` 安装，或参见 https://docs.astral.sh/uv/。
3. **工作目录**：所有命令都必须在本技能的根目录（即包含此 SKILL.md 文件的目录）下运行。
4. **网络访问**：需要访问 Microsoft Graph API 端点的互联网连接。
5. **身份验证**：首次使用需通过浏览器进行交互式登录。参见 [Authentication](#authentication) 章节。
   - **令牌缓存**：`~/.mstodo_token_cache.json`（跨会话持久保存，自动刷新）
   - **设备流缓存**：`~/.mstodo_device_flow.json`（临时）

## 安装与设置

### 首次设置

首次使用本技能前，必须安装依赖：

```bash
# Navigate to skill directory
cd <path-to-ms-todo-sync>

# Install dependencies using uv (recommended - creates isolated environment)
uv sync

# Alternative: Install dependencies with pip (uses global/active Python environment)
pip install -r requirements.txt
```

**依赖项：**
- 需要 `msal`（Microsoft Authentication Library）和 `requests`
- 在 `requirements.txt` 中指定
- `uv` 会创建一个隔离的虚拟环境以避免冲突

### 环境验证

安装后，验证设置：

```bash
# Check if uv can find the script
uv run scripts/ms-todo-sync.py --help

# Expected: Command help text should be displayed
```

**故障排查：**
- 若提示 `uv: command not found`，请安装 uv：`pip install uv`
- 若提示 `Python not found`，请从 https://python.org 安装 Python 3.9 或更高版本
- 若脚本因导入错误失败，请确保已安装依赖：`uv sync` 或 `pip install -r requirements.txt`

### 安全说明

- 通过 Microsoft 的 `msal` 库使用官方 Microsoft Graph API
- 所有代码均为纯 Python（.py 文件），可读且可审计
- 令牌本地存储于 `~/.mstodo_token_cache.json`
- 所有 API 调用都直接发往 Microsoft 端点

## 命令参考

所有命令遵循以下模式：

```
uv run scripts/ms-todo-sync.py [GLOBAL_OPTIONS] <command> [COMMAND_OPTIONS]
```

### 全局选项

| 选项 | 说明 |
|--------|-------------|
| `-v, --verbose` | 显示详细信息（ID、日期、备注）。**必须置于子命令之前。** |
| `--debug` | 启用调试模式以显示 API 请求和响应。用于故障排查。**必须置于子命令之前。** |

> ⚠️ **常见错误**：全局选项必须位于子命令之前。
> - ✅ `uv run scripts/ms-todo-sync.py -v lists`
> - ✅ `uv run scripts/ms-todo-sync.py --debug add "Task"`
> - ❌ `uv run scripts/ms-todo-sync.py lists -v`

---

### 身份验证

身份验证采用两步式设备代码流，专为非交互式/智能体环境设计。

#### `login get` — 获取验证码

```bash
uv run scripts/ms-todo-sync.py login get
```

**输出示例：**
```
✓ Verification code generated

Please visit the following link to log in:
https://microsoft.com/devicelogin

Enter verification code: ABC123XYZ

Verify with command: ms-todo-sync.py login verify
```

**智能体行为**：将 URL 和验证码呈现给用户。等待用户确认已完成浏览器登录后再继续。

#### `login verify` — 完成登录

```bash
uv run scripts/ms-todo-sync.py login verify
```

**成功时输出：**
```
✓ Authentication successful! Login information saved, you will be logged in automatically next time.
```

**失败时输出：**
```
✗ Authentication failed: <error description>
```

> ⚠️ **此命令会阻塞**，直到 Microsoft 服务器确认用户已完成浏览器身份验证。在用户确认已完成浏览器步骤之前，请勿运行此命令。

**退出码**：成功为 0，失败为 1。

#### `logout` — 清除已保存的登录信息

```bash
uv run scripts/ms-todo-sync.py logout
```

仅在用户明确要求切换账户或清除登录数据时使用。正常情况下，令牌会被缓存，登录是自动的。

---

### 列表管理

#### `lists` — 列出所有任务列表

```bash
uv run scripts/ms-todo-sync.py lists
uv run scripts/ms-todo-sync.py -v lists  # with IDs and dates
```

**输出示例：**
```
📋 Task Lists (3 total):

1. Tasks
2. Work
3. Shopping
```

#### `create-list` — 创建新列表

```bash
uv run scripts/ms-todo-sync.py create-list "<name>"
```

| 参数 | 是否必填 | 说明 |
|----------|----------|-------------|
| `name` | 是 | 新列表的名称 |

输出：`✓ List created: <name>`

#### `delete-list` — 删除列表

```bash
uv run scripts/ms-todo-sync.py delete-list "<name>" [-y]
```

| 参数/选项 | 是否必填 | 说明 |
|-----------------|----------|-------------|
| `name` | 是 | 要删除的列表名称 |
| `-y, --yes` | 否 | 跳过确认提示 |

> ⚠️ **这是一项破坏性操作**。若不带 `-y`，命令会提示确认。删除重要列表前请考虑先征询用户。

输出：`✓ List deleted: <name>`

---

### 任务操作

#### `add` — 添加新任务

```bash
uv run scripts/ms-todo-sync.py add "<title>" [options]
```

| 选项 | 是否必填 | 默认值 | 说明 |
|--------|----------|---------|-------------|
| `title` | 是 | — | 任务标题（位置参数） |
| `-l, --list` | 否 | （默认列表） | 目标列表名称。若未指定，使用你的 Microsoft To Do 默认列表。 |
| `-p, --priority` | 否 | `normal` | 优先级：`low`、`normal`、`high` |
| `-d, --due` | 否 | — | 截止日期。接受从现在起的天数（`3` 或 `3d`）或日期（`2026-02-15`）。**注意：** 仅支持日期，不支持时间。 |
| `-r, --reminder` | 否 | — | 提醒时间。格式：`3h`（小时）、`2d`（天）、`2026-02-15 14:30`（带空格的日期+时间，需加引号）、`2026-02-15T14:30:00`（ISO 格式）、`2026-02-15`（仅日期，默认为 09:00）。 |
| `-R, --recurrence` | 否 | — | 重复模式。格式：`daily`（每天）、`weekdays`（周一至周五）、`weekly`（每周）、`monthly`（每月）。带间隔：`daily:2`（每 2 天）、`weekly:3`（每 3 周）、`monthly:2`（每 2 个月）。**注意：** 会自动设置开始日期。 |
| `-D, --description` | 否 | — | 任务描述/备注 |
| `-t, --tags` | 否 | — | 逗号分隔的标签（例如 `"work,urgent"`） |

**行为：** 如果指定的列表不存在，将自动创建。

**输出示例：**
```
✓ List created: Work
✓ Task added: Complete report
```

#### `complete` — 将任务标记为已完成

```bash
uv run scripts/ms-todo-sync.py complete "<title>" [-l "<list>"]
```

| 选项 | 是否必填 | 默认值 | 说明 |
|--------|----------|---------|-------------|
| `title` | 是 | — | 精确的任务标题 |
| `-l, --list` | 否 | （默认列表） | 任务所在的列表名称。若未指定，使用你的默认列表。 |

输出：`✓ Task completed: <title>`

#### `delete` — 删除任务

```bash
uv run scripts/ms-todo-sync.py delete "<title>" [-l "<list>"] [-y]
```

| 选项 | 是否必填 | 默认值 | 说明 |
|--------|----------|---------|-------------|
| `title` | 是 | — | 精确的任务标题 |
| `-l, --list` | 否 | （默认列表） | 列表名称。若未指定，使用你的默认列表。 |
| `-y, --yes` | 否 | — | 跳过确认提示 |

> ⚠️ **这是一项破坏性操作**。若不带 `-y`，命令会提示确认。对于日常清理或用户意图明确的情况，可使用 `-y` 以避免阻塞。

输出：`✓ Task deleted: <title>`

---

### 任务视图

#### `tasks` — 列出指定列表中的任务

```bash
uv run scripts/ms-todo-sync.py tasks "<list>" [-a]
```

| 选项 | 是否必填 | 默认值 | 说明 |
|--------|----------|---------|-------------|
| `list` | 是 | — | 列表名称（位置参数） |
| `-a, --all` | 否 | — | 包含已完成任务（默认：仅未完成） |

**输出示例：**
```
📋 Tasks in list "Work" (2 total):

1. [In Progress] Write documentation ⭐
2. [In Progress] Review PR
```

#### `pending` — 所有列表中的所有未完成任务

```bash
uv run scripts/ms-todo-sync.py pending [-g]
```

| 选项 | 是否必填 | 说明 |
|--------|----------|-------------|
| `-g, --group` | 否 | 按列表对结果分组 |

**输出示例（带 `-g`）：**
```
📋 All incomplete tasks (3 total):

📂 Work:
  [In Progress] Write documentation ⭐
  [In Progress] Review PR

📂 Shopping:
  [In Progress] Buy groceries
```

#### `today` — 今天到期的任务

```bash
uv run scripts/ms-todo-sync.py today
```

列出截止日期为今天的未完成任务。若无，则输出：`📅 No tasks due today`。

#### `overdue` — 过期任务

```bash
uv run scripts/ms-todo-sync.py overdue
```

**输出示例：**
```
⚠️  Overdue tasks (1 total):

[In Progress] Submit report ⭐
   List: Work
   Overdue: 3 days
```

#### `detail` — 查看完整任务详情

```bash
uv run scripts/ms-todo-sync.py detail "<title>" [-l "<list>"]
```

| 选项 | 是否必填 | 默认值 | 说明 |
|--------|----------|---------|-------------|
| `title` | 是 | — | 任务标题（支持**部分/模糊匹配**） |
| `-l, --list` | 否 | （默认列表） | 列表名称。若未指定，使用你的默认列表。 |

当多个任务匹配时，返回最近修改的**未完成**任务。如果所有匹配项都已完成，则返回最近修改的已完成任务。

#### `search` — 按关键词搜索任务

```bash
uv run scripts/ms-todo-sync.py search "<keyword>"
```

在所有列表中搜索任务标题和备注（不区分大小写）。

**输出示例：**
```
🔍 Search results (1 found):

[In Progress] Write documentation ⭐
   List: Work
```

#### `stats` — 任务统计

```bash
uv run scripts/ms-todo-sync.py stats
```

**输出示例：**
```
📊 Task Statistics:

  Total lists: 3
  Total tasks: 15
  Completed: 10
  Pending: 5
  High priority: 2
  Overdue: 1

  Completion rate: 66.7%
```

#### `export` — 将所有任务导出为 JSON

```bash
uv run scripts/ms-todo-sync.py export [-o "<filename>"]
```

| 选项 | 是否必填 | 默认值 | 说明 |
|--------|----------|---------|-------------|
| `-o, --output` | 否 | `todo_export.json` | 输出文件路径 |

输出：`✓ Tasks exported to: <filename>`

---

## 错误处理

### 退出码

| 码 | 含义 |
|------|---------|
| `0` | 成功 |
| `1` | 失败（未登录、API 错误、参数无效等） |

### 常见错误信息

| 错误 | 原因 | 解决方法 |
|-------|-------|------------|
| `❌ Not logged in` | 无缓存令牌或令牌已过期 | 运行 `login get` 再运行 `login verify` |
| `ModuleNotFoundError: No module named 'msal'` | 未安装依赖 | 运行 `uv sync` 或 `pip install -r requirements.txt` |
| `❌ List not found: <name>` | 指定的列表不存在 | 用 `lists` 命令检查列表名称 |
| `❌ Task not found: <name>` | 没有标题精确匹配的任务 | 用 `tasks` 或 `search` 检查任务标题 |
| `❌ Error: <message>` | API 或网络错误 | 重试；检查网络；使用 `--debug` 查看详情 |

---

## 智能体使用指南

### 关键规则

1. **工作目录**：运行命令前始终 `cd` 到包含此 SKILL.md 的目录。
2. **依赖安装**：首次使用前或遇到导入错误时，运行 `uv sync` 以确保所有依赖均已安装。
3. **任务列表组织**：添加任务时：
   - 首先运行 `lists` 查看可用的任务列表
   - 如果用户未指定列表，任务将被添加到其**默认列表**（wellknownListName: "defaultList"）
   - 智能地将任务分类到合适的列表（例如 "Work"、"Personal"、"Shopping"）
   - 如果用户提到了某个场景（工作、家庭、购物等），使用或创建一个合适的列表
   - 列表若不存在会被自动创建，因此可放心使用有意义的列表名称
4. **破坏性操作**：对于 `delete` 和 `delete-list` 命令：
   - 这些命令默认会提示确认（阻塞行为）
   - 仅在以下情况下使用 `-y` 标志跳过确认：
     - 用户已明确要求无需确认即删除
     - 删除意图明确无歧义且已通过对话确认
   - 拿不准时，请向用户征询确认，而不要使用 `-y`
5. **全局选项位置**：`-v` 和 `--debug` 必须位于子命令之前，而非之后。
6. **不要自动重试 `login verify`**：此命令会阻塞等待用户的浏览器交互。仅在用户确认完成后才调用它。
7. **先检查登录状态**：执行任何任务操作前，运行一个轻量命令（例如 `lists`）以验证身份。优雅地处理"Not logged in"错误。

### 智能体推荐工作流

```
1. cd <skill_directory>
2. uv sync                                       # Ensure dependencies are installed (first time or after updates)
3. uv run scripts/ms-todo-sync.py lists          # Test auth & see available lists
   → If fails with exit code 1 ("Not logged in"):
     a. uv run scripts/ms-todo-sync.py login get  # Get code
     b. Present URL + code to user
     c. Wait for user confirmation
     d. uv run scripts/ms-todo-sync.py login verify
4. When adding tasks:
   → Analyze task context from user's description
   → Choose or create appropriate list name:
     - Work-related → "Work" list
     - Personal errands → "Personal" list  
     - Shopping items → "Shopping" list
     - Project-specific → Use project name as list
   → Add task with appropriate list via `-l` option
5. Verify results (e.g., list tasks after adding)
```

**任务分类示例：**
- \"Buy milk\" → Shopping 列表（若无上下文则为默认列表）
- \"Prepare report for meeting\" → Work 列表
- \"Call dentist\" → Personal 列表（或默认列表）
- \"Review PR for auth service\" → Work 或项目专用列表

**注意：** 若未指定列表，任务将被添加到用户的 Microsoft To Do 默认列表。

### 任务标题匹配

- `complete` 和 `delete` 要求**精确标题匹配**。
- `detail` 和 `search` 支持**部分/模糊关键词匹配**（不区分大小写）。
- 拿不准时，先用 `search` 找到精确标题，再在后续命令中使用它。

### 默认列表行为

当未指定 `-l` 时，工具使用你的 Microsoft To Do 默认列表（通常是 "Tasks"）。要指定某个列表，请提供 `-l` 选项。

---

## 快速示例

```bash
# Check existing lists first
uv run scripts/ms-todo-sync.py lists

# Add task to specific list (list auto-created if needed)
uv run scripts/ms-todo-sync.py add "Report" -l "Work" -p high -d 3 -D "Q4 financials"

# Add task to default list (no -l option)
uv run scripts/ms-todo-sync.py add "Buy milk"

# Add task with reminder in 2 hours
uv run scripts/ms-todo-sync.py add "Call client" -r 2h

# Add task with specific reminder date and time
uv run scripts/ms-todo-sync.py add "Meeting" -d 2026-03-15 -r "2026-03-15 14:30"

# Add recurring tasks
uv run scripts/ms-todo-sync.py add "Daily standup" -l "Work" -R daily -d 7
uv run scripts/ms-todo-sync.py add "Weekly review" -R weekly -d 2026-02-17
uv run scripts/ms-todo-sync.py add "Gym" -R weekdays -l "Personal"  
uv run scripts/ms-todo-sync.py add "Monthly report" -R monthly -p high -d 30

# Search then complete (use exact title from search results)
uv run scripts/ms-todo-sync.py search "report"
uv run scripts/ms-todo-sync.py complete "Report" -l "Work"

# Delete (use -y only when user intent is clear)
uv run scripts/ms-todo-sync.py delete "Old task" -y

# Views
uv run scripts/ms-todo-sync.py -v pending -g          # all pending, grouped
uv run scripts/ms-todo-sync.py -v detail "report"      # task detail with fuzzy match
uv run scripts/ms-todo-sync.py export -o "backup.json"  # export all
```
