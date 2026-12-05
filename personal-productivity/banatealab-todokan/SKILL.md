---
name: todokan
version: 1.3.2
description: 通过 MCP 在 Todokan 中管理任务、看板、想法和评论
description_en: "Manage tasks, boards, ideas, and comments in Todokan by MCP"
description_ar: "إدارة المهام والمجالس والأفكار والتعليقات في Todokan بواسطة MCP"
description_ms: "Urus tugasan, papan kanban, idea dan komen dalam Todokan melalui MCP"
description_vi: "Quản lý tác vụ, bảng kanban, ý tưởng và bình luận trong Todokan thông qua MCP"
homepage: https://todokan.com
metadata: {"category":"productivity","tags":["tasks","kanban","mcp","planning","review"],"requires":{"env":["TODOKAN_API_KEY","TODOKAN_MCP_URL"],"mcp":true},"openclaw":{"homepage":"https://todokan.com","requires":{"env":["TODOKAN_API_KEY","TODOKAN_MCP_URL"]}}}
---

# Todokan — Kanban Task Management

Todokan is a kanban-style task manager. You can manage the user's tasks, boards, and projects through MCP tools.

## Prerequisites

- A Todokan MCP server must be available (see README for setup)
- Required env vars: `TODOKAN_API_KEY`, `TODOKAN_MCP_URL` (declared in skill metadata)

---

## Trigger — When to Activate This Skill

Activate the Todokan skill when the user has one of the following intents:

| Intent | Example |
|--------|---------|
| Create / edit / delete a task | "Create a task: review PR" |
| Show boards or tasks | "Show me my tasks", "What's on the dev board?" |
| Change status | "Mark task X as done" |
| Save research results | "Save this as a task / document in Todokan" |
| Briefing / summary from tasks | "Give me a briefing of my open tasks" |
| Attach a document to a task | "Write a note on task X" |
| Search topics across boards | "What did I note about the investor meeting?" |
| Retrieve changes since last check | "What's new since this morning?" |

**Do not** activate when the user is just talking about tasks in general without referencing Todokan.

---

## Tool Ordering

Follow this order to achieve consistent results:

### Reading (always orient first)

```
1. list_habitats            → Which workspaces exist?
2. list_boards              → Which boards exist? (note the IDs)
3. list_tasks               → Tasks on a board (with filters)
4. search_across_habitats   → Full-text search across boards/habitats
5. get_events_since         → Retrieve changes since a timestamp
6. list_board_labels        → Available labels + usage counts
7. list_task_documents      → Documents attached to a task
8. read_document            → Content of a document
```

### Writing (only after orientation + confirmation)

```
9.  create_task / create_board / create_habitat
10. update_task / update_task_by_title
11. create_document / add_document_to_task
12. delete_task              → Only after explicit confirmation
```

### AI-Assisted (optional)

```
13. propose_task_variants    → Generate 2-3 variants
14. confirm_task_fields      → Review fields before creation
```

**Golden rule:** Never write blindly. Always call `list_boards` first to discover IDs — never guess UUIDs.

---

## Mandatory Checks

Before executing write actions, clarify the following:

### Before `create_task`
- [ ] **Board**: Which board? (If unclear → show `list_boards`, let the user choose)
- [ ] **Title**: Short, precise, imperative (max 80 characters)
- [ ] **Priority**: low / normal / high — default to `normal` if unclear
- [ ] **Due date**: Only set if mentioned by the user

### Before `update_task`
- [ ] **Correct task?** State the title + board for confirmation
- [ ] **Which fields?** Only change the fields the user requested

### Before `delete_task`
- [ ] **Always ask for explicit confirmation** — "Should I permanently delete task '[Title]' on board '[Board]'? This cannot be undone."

### Before `create_document`
- [ ] **Clarify format**: markdown, text, or html
- [ ] **Link**: Attach to which task (or standalone)?

---

## Guardrails

### No Hallucination
- Use **only real data** from MCP tool responses. Never fabricate task IDs, board names, or content.
- If a tool call fails or returns empty data: inform the user, do not improvise.
- When in doubt, show the actual results and ask.

### No Sensitive Data
- Do not store passwords, API keys, tokens, or personal data in task titles or descriptions.
- If the user mentions sensitive information, warn them: "This may contain sensitive data — should I really store it in Todokan?"

### Source Attribution
- When storing content from external research (web, files, other tools) in Todokan, note the source in the task description or document:
  ```
  Source: [URL or filename]
  Created by: Agent on [date]
  ```

### Scope Awareness
- **Worker endpoint** (`/mcp-worker`): Read-only + comments (`add_comment`). No task/board CUD, no document creation.
- **Planner endpoint** (`/mcp`): Full access. Still ask before destructive actions.
- On scope errors: explain to the user that the current endpoint does not have the required permissions.

### Idempotency
- On network errors: do not blindly retry the same action. First check whether the action was already performed (`list_tasks`).

---

## Output Format

### Briefing (summary of existing tasks)

```markdown
## Briefing: [Board Name] — [Date]

**Open (todo):** X tasks
**In progress (doing):** Y tasks
**Completed (done):** Z tasks

### Urgent (high priority)
- [ ] [Task Title] — due [Date]
- [ ] [Task Title] — due [Date]

### In Progress
- [~] [Task Title] — since [Date]

### Next Steps
[1-2 sentences recommendation based on the data]
```

### Draft (preview before task creation)

```markdown
## Task Draft

| Field       | Value                         |
|-------------|-------------------------------|
| Board       | [Board Name]                  |
| Title       | [Title, max 80 chars]         |
| Description | [Description, max 500 chars]  |
| Status      | todo                          |
| Priority    | [low / normal / high]         |
| Due         | [YYYY-MM-DD or —]             |
| Labels      | [label1, label2]              |

Should I create this task?
```

### Document Draft

```markdown
## Document Draft

**Title:** [Title]
**Format:** markdown
**Linked to:** [Task Title] on [Board Name]

---
[Document content]
---

Should I create this document?
```

---

## Data Model

```
Habitat (workspace/project)
  └── Board (kanban board, type: "task" or "thought")
       └── Task (individual item with status, priority, labels, due date)
            └── Document (attached notes/docs in markdown, text, or html)
```

- **Habitats** group boards. A user can have multiple habitats.
- **Boards** are kanban boards. Type `task` for actionable items, `thought` for ideas/notes.
- **Tasks** live on a board and move through status columns.
- **Documents** are rich text attached to tasks.

## Status Values

| Status | Meaning |
|--------|---------|
| `todo` | Not started |
| `doing` | In progress |
| `done` | Completed |

## Priority Values

| Priority | Meaning |
|----------|---------|
| `low` | Low priority |
| `normal` | Default priority |
| `high` | High/urgent priority |

## Available MCP Tools

### Reading Data
- `list_habitats` — List all workspaces
- `list_boards` — List all boards (returns id, name, version)
- `list_tasks` — List tasks with filters: `boardId`, `status`, `label`/`labels`, `limit`, `cursor`
- `search_across_habitats` — Full-text search over habitats/boards/tasks in one call
- `get_events_since` — Unified feed since timestamp (task events + comments + documents)
- `list_board_labels` — Get unique labels on a board with usage counts
- `list_task_documents` — Get documents attached to a task
- `read_document` — Read a document's content
- `list_task_comments` — List comments on a task

### Creating & Modifying (Planner endpoint only)
- `create_habitat` — Create a new workspace (`name`)
- `create_board` — Create a new board (`name`, optional `habitatId`, `boardType`)
- `create_task` — Create a task (`title`, `boardId` or `boardName`, optional `description`, `dueDate`, `priority`, `labels`)
- `update_task` — Update a task by ID (`taskId`, plus fields to change)
- `update_task_by_title` — Update a task by exact title match (`titleExact`, `boardId` or `boardName`)
- `delete_task` — Permanently delete a task (`taskId`)
- `create_document` — Create a document (optional `relatedTaskId` to attach)
- `add_document_to_task` — Attach a new document to a task
- `add_comment` — Add a comment to a task

### AI-Assisted Creation
- `propose_task_variants` — Generate 2-3 task variants (short/standard/detailed) from a rough description
- `confirm_task_fields` — Preview a variant's fields before creating it

## AI Visibility Gate

By default, the MCP server only returns tasks where `aiEnabled: true`. Tasks with `aiEnabled: false` are invisible to MCP agents — they will not appear in `list_tasks`, `search_across_habitats`, `get_events_since`, or `get_task`.

Users control this via a **"Send to AI"** button on each task card. When clicked, it sets `aiEnabled: true`, `assignee: 'ai'`, and `status: 'doing'`.

- To see only AI-assigned tasks: `list_tasks { "assignee": "ai" }`
- To see all AI-enabled tasks: `list_tasks {}` (default — only AI-enabled tasks are returned)
- To explicitly include non-AI tasks: `list_tasks { "aiEnabled": false }` (override, useful for reporting)

## OAuth & Authentication

- **OAuth 2.1 with PKCE** (RS256 JWT)
- **Token lifetime:** 30 days, no refresh token
- **Planner** (`/mcp`): Full CRUD access — all scopes
- **Worker** (`/mcp-worker`): `boards:read`, `tasks:read`, `labels:read`, `docs:read`, `comments:read`, `comments:write`
- **No rate limiting** — still be conservative with calls
- **Activity logging**: Every tool call is logged server-side

## Common Workflows

### List all tasks on a board
1. `list_boards` to find the board ID
2. `list_tasks` with `boardId` to get tasks

### Create a task
```
create_task { "title": "Review PR #42", "boardName": "Development", "priority": "high", "dueDate": "2026-03-01" }
```

### Move a task to done
```
update_task { "taskId": "<uuid>", "status": "done" }
```

### Add labels to a task
```
update_task { "taskId": "<uuid>", "labels": ["bug", "frontend"] }
```

### Find tasks by label
```
list_tasks { "boardId": "<uuid>", "labels": ["bug"] }
```

### Search across all habitats
```
search_across_habitats { "query": "investor meeting", "limit": 20 }
```

### Poll event feed (agent loop)
```
get_events_since { "since": "2026-02-24T08:00:00Z", "limit": 200 }
```

## Tips

- Always call `list_boards` first to discover available board IDs — don't guess UUIDs.
- Use `boardName` instead of `boardId` when the user refers to boards by name.
- Due dates use `YYYY-MM-DD` format.
- Task titles are max 80 characters, descriptions max 500 characters.
- Labels are free-form strings (max 10 per task).
- The `update_task` tool requires the task's UUID. Use `list_tasks` to find it, or `update_task_by_title` if you only know the title.

---

## 中文说明

# Todokan — 看板式任务管理

Todokan 是一款看板式任务管理工具。你可以通过 MCP 工具管理用户的任务、看板和项目。

## 前置条件

- 必须有一个可用的 Todokan MCP 服务器（设置方法见 README）
- 必需的环境变量：`TODOKAN_API_KEY`、`TODOKAN_MCP_URL`（在技能元数据中声明）

---

## 触发 — 何时激活此技能

当用户具有以下意图之一时，激活 Todokan 技能：

| 意图 | 示例 |
|--------|---------|
| 创建/编辑/删除任务 | "Create a task: review PR" |
| 显示看板或任务 | "Show me my tasks"、"What's on the dev board?" |
| 更改状态 | "Mark task X as done" |
| 保存研究结果 | "Save this as a task / document in Todokan" |
| 从任务生成简报/摘要 | "Give me a briefing of my open tasks" |
| 将文档附加到任务 | "Write a note on task X" |
| 跨看板搜索主题 | "What did I note about the investor meeting?" |
| 检索自上次以来的变更 | "What's new since this morning?" |

当用户只是泛泛地谈论任务而未提及 Todokan 时，**不要**激活。

---

## 工具调用顺序

遵循此顺序以获得一致的结果：

### 读取（始终先做定位）

```
1. list_habitats            → Which workspaces exist?
2. list_boards              → Which boards exist? (note the IDs)
3. list_tasks               → Tasks on a board (with filters)
4. search_across_habitats   → Full-text search across boards/habitats
5. get_events_since         → Retrieve changes since a timestamp
6. list_board_labels        → Available labels + usage counts
7. list_task_documents      → Documents attached to a task
8. read_document            → Content of a document
```

### 写入（仅在定位 + 确认之后）

```
9.  create_task / create_board / create_habitat
10. update_task / update_task_by_title
11. create_document / add_document_to_task
12. delete_task              → Only after explicit confirmation
```

### AI 辅助（可选）

```
13. propose_task_variants    → Generate 2-3 variants
14. confirm_task_fields      → Review fields before creation
```

**黄金法则：** 切勿盲目写入。务必先调用 `list_boards` 以发现 ID——切勿猜测 UUID。

---

## 强制检查

在执行写入操作前，请明确以下事项：

### `create_task` 之前
- [ ] **看板**：哪个看板？（若不明确 → 显示 `list_boards`，让用户选择）
- [ ] **标题**：简短、精确、祈使语气（最多 80 个字符）
- [ ] **优先级**：low / normal / high — 若不明确则默认为 `normal`
- [ ] **截止日期**：仅在用户提及时设置

### `update_task` 之前
- [ ] **是正确的任务吗？** 说明标题 + 看板以供确认
- [ ] **哪些字段？** 只更改用户请求的字段

### `delete_task` 之前
- [ ] **始终请求明确确认** — "Should I permanently delete task '[Title]' on board '[Board]'? This cannot be undone."

### `create_document` 之前
- [ ] **明确格式**：markdown、text 或 html
- [ ] **关联**：附加到哪个任务（还是独立文档）？

---

## 防护栏

### 不允许幻觉
- 只使用 MCP 工具响应中的**真实数据**。切勿编造任务 ID、看板名称或内容。
- 如果工具调用失败或返回空数据：告知用户，不要即兴发挥。
- 有疑问时，展示实际结果并询问。

### 不存储敏感数据
- 不要在任务标题或描述中存储密码、API 密钥、令牌或个人数据。
- 如果用户提及敏感信息，警告他们："This may contain sensitive data — should I really store it in Todokan?"

### 来源标注
- 当将外部研究（网页、文件、其他工具）的内容存储到 Todokan 时，在任务描述或文档中注明来源：
  ```
  Source: [URL or filename]
  Created by: Agent on [date]
  ```

### 范围意识
- **Worker 端点**（`/mcp-worker`）：只读 + 评论（`add_comment`）。不能对任务/看板进行增删改，不能创建文档。
- **Planner 端点**（`/mcp`）：完全访问。破坏性操作前仍需询问。
- 出现范围错误时：向用户解释当前端点没有所需权限。

### 幂等性
- 出现网络错误时：不要盲目重试同一操作。先检查该操作是否已执行（`list_tasks`）。

---

## 输出格式

### 简报（现有任务摘要）

```markdown
## Briefing: [Board Name] — [Date]

**Open (todo):** X tasks
**In progress (doing):** Y tasks
**Completed (done):** Z tasks

### Urgent (high priority)
- [ ] [Task Title] — due [Date]
- [ ] [Task Title] — due [Date]

### In Progress
- [~] [Task Title] — since [Date]

### Next Steps
[1-2 sentences recommendation based on the data]
```

### 草稿（任务创建前的预览）

```markdown
## Task Draft

| Field       | Value                         |
|-------------|-------------------------------|
| Board       | [Board Name]                  |
| Title       | [Title, max 80 chars]         |
| Description | [Description, max 500 chars]  |
| Status      | todo                          |
| Priority    | [low / normal / high]         |
| Due         | [YYYY-MM-DD or —]             |
| Labels      | [label1, label2]              |

Should I create this task?
```

### 文档草稿

```markdown
## Document Draft

**Title:** [Title]
**Format:** markdown
**Linked to:** [Task Title] on [Board Name]

---
[Document content]
---

Should I create this document?
```

---

## 数据模型

```
Habitat (workspace/project)
  └── Board (kanban board, type: "task" or "thought")
       └── Task (individual item with status, priority, labels, due date)
            └── Document (attached notes/docs in markdown, text, or html)
```

- **Habitats**（栖息地）将看板分组。一个用户可以拥有多个栖息地。
- **Boards**（看板）是看板式面板。类型 `task` 用于可执行项，`thought` 用于想法/笔记。
- **Tasks**（任务）位于某个看板上，并在状态列之间移动。
- **Documents**（文档）是附加到任务的富文本。

## 状态值

| 状态 | 含义 |
|--------|---------|
| `todo` | 未开始 |
| `doing` | 进行中 |
| `done` | 已完成 |

## 优先级值

| 优先级 | 含义 |
|----------|---------|
| `low` | 低优先级 |
| `normal` | 默认优先级 |
| `high` | 高/紧急优先级 |

## 可用的 MCP 工具

### 读取数据
- `list_habitats` — 列出所有工作区
- `list_boards` — 列出所有看板（返回 id、name、version）
- `list_tasks` — 按过滤条件列出任务：`boardId`、`status`、`label`/`labels`、`limit`、`cursor`
- `search_across_habitats` — 一次调用即可对栖息地/看板/任务进行全文搜索
- `get_events_since` — 自某时间戳以来的统一动态流（任务事件 + 评论 + 文档）
- `list_board_labels` — 获取某看板上的唯一标签及其使用计数
- `list_task_documents` — 获取附加到某任务的文档
- `read_document` — 读取文档的内容
- `list_task_comments` — 列出某任务上的评论

### 创建与修改（仅限 Planner 端点）
- `create_habitat` — 创建新工作区（`name`）
- `create_board` — 创建新看板（`name`，可选 `habitatId`、`boardType`）
- `create_task` — 创建任务（`title`、`boardId` 或 `boardName`，可选 `description`、`dueDate`、`priority`、`labels`）
- `update_task` — 按 ID 更新任务（`taskId`，加上要更改的字段）
- `update_task_by_title` — 按精确标题匹配更新任务（`titleExact`、`boardId` 或 `boardName`）
- `delete_task` — 永久删除任务（`taskId`）
- `create_document` — 创建文档（可选 `relatedTaskId` 以附加）
- `add_document_to_task` — 将新文档附加到任务
- `add_comment` — 向任务添加评论

### AI 辅助创建
- `propose_task_variants` — 从粗略描述生成 2-3 个任务变体（简短/标准/详细）
- `confirm_task_fields` — 在创建之前预览某个变体的字段

## AI 可见性闸门

默认情况下，MCP 服务器只返回 `aiEnabled: true` 的任务。`aiEnabled: false` 的任务对 MCP 代理不可见——它们不会出现在 `list_tasks`、`search_across_habitats`、`get_events_since` 或 `get_task` 中。

用户通过每张任务卡片上的 **"Send to AI"** 按钮来控制这一点。点击后，它会设置 `aiEnabled: true`、`assignee: 'ai'` 和 `status: 'doing'`。

- 仅查看分配给 AI 的任务：`list_tasks { "assignee": "ai" }`
- 查看所有启用了 AI 的任务：`list_tasks {}`（默认 — 仅返回启用了 AI 的任务）
- 显式包含非 AI 任务：`list_tasks { "aiEnabled": false }`（覆盖，便于报告）

## OAuth 与认证

- **采用 PKCE 的 OAuth 2.1**（RS256 JWT）
- **令牌有效期：** 30 天，无刷新令牌
- **Planner**（`/mcp`）：完整 CRUD 访问 — 所有作用域
- **Worker**（`/mcp-worker`）：`boards:read`、`tasks:read`、`labels:read`、`docs:read`、`comments:read`、`comments:write`
- **无速率限制** — 仍应谨慎调用
- **活动日志**：每次工具调用都会在服务器端记录

## 常见工作流程

### 列出某看板上的所有任务
1. `list_boards` 找到看板 ID
2. `list_tasks` 配合 `boardId` 获取任务

### 创建任务
```
create_task { "title": "Review PR #42", "boardName": "Development", "priority": "high", "dueDate": "2026-03-01" }
```

### 将任务移动到已完成
```
update_task { "taskId": "<uuid>", "status": "done" }
```

### 为任务添加标签
```
update_task { "taskId": "<uuid>", "labels": ["bug", "frontend"] }
```

### 按标签查找任务
```
list_tasks { "boardId": "<uuid>", "labels": ["bug"] }
```

### 跨所有栖息地搜索
```
search_across_habitats { "query": "investor meeting", "limit": 20 }
```

### 轮询事件动态流（代理循环）
```
get_events_since { "since": "2026-02-24T08:00:00Z", "limit": 200 }
```

## 提示

- 务必先调用 `list_boards` 以发现可用的看板 ID——不要猜测 UUID。
- 当用户以名称指代看板时，使用 `boardName` 而非 `boardId`。
- 截止日期使用 `YYYY-MM-DD` 格式。
- 任务标题最多 80 个字符，描述最多 500 个字符。
- 标签是自由格式的字符串（每个任务最多 10 个）。
- `update_task` 工具需要任务的 UUID。使用 `list_tasks` 查找它，或者在只知道标题时使用 `update_task_by_title`。
