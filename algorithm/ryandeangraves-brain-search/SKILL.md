---
name: "ryandeangraves-brain-search"
description: "Search and interact with Frank's Second Brain — the persistent knowledge base that stores conversation logs, research, journal entries, job results, and long-term memory."
description_zh: "搜索并与Frank的第二大脑交互——这是一个持久化知识库，存储对话日志、研究资料、日记条目、任务结果和长期记忆。"
description_ar: "ابحث وتفاعل مع Frank's Second Brain — قاعدة المعرفة الدائمة التي تخزن سجلات المحادثات والأبحاث ومدخلات اليوميات ونتائج المهام والذاكرة طويلة المدى."
description_ms: "Cari dan berinteraksi dengan Frank's Second Brain — pangkalan pengetahuan berterusan yang menyimpan log perbualan, penyelidikan, entri jurnal, hasil kerja dan memori jangka panjang."
description_vi: "Tìm kiếm và tương tác với Bộ não thứ hai của Frank — cơ sở tri thức lâu dài lưu trữ nhật ký hội thoại, nghiên cứu, ghi chép nhật ký, kết quả công việc và bộ nhớ dài hạn."
---

# Skill: brain-search

## CRITICAL RULE — NO FABRICATION
**You MUST actually execute every curl command using your shell/exec tool.** Read the real HTTP response. NEVER generate a fake response, placeholder ID, or simulated output. If the API call fails, report the actual error to Boss Man. If you cannot execute shell commands right now, say so — do not pretend you ran them.

## Purpose
Search and interact with Frank's Second Brain — the persistent knowledge base that stores conversation logs, research, journal entries, job results, and long-term memory.

## When to Use
- Boss Man asks "what did we talk about on Monday?" or "find that research on X"
- You need context from previous sessions or completed jobs
- Logging noteworthy activity outside of normal Telegram conversation
- Checking job queue status or delegating tasks to sub-agents
- Creating, updating, or managing tasks on the Kanban board

## API Base
```
https://second-brain-chi-umber.vercel.app
```
All requests require header: `x-api-key: frank-sb-2026`

## Search Entries
Find past conversations, research, notes, and logged activity.
```bash
curl -s "https://second-brain-chi-umber.vercel.app/api/entries?q=SEARCH_TERM&limit=10" \
  -H "x-api-key: frank-sb-2026"
```

### Search with Tag Filter
```bash
curl -s "https://second-brain-chi-umber.vercel.app/api/entries?q=SEARCH_TERM&tag=TAG_NAME&limit=10" \
  -H "x-api-key: frank-sb-2026"
```

Common tags: `daily-journal`, `telegram`, `research`, `market-analysis`, `advisory-council`

## Create Entry
Store a new knowledge entry (research results, analysis, etc.).
```bash
curl -s -X POST "https://second-brain-chi-umber.vercel.app/api/entries" \
  -H "x-api-key: frank-sb-2026" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Entry Title",
    "content": "Full content here",
    "tags": ["tag1", "tag2"],
    "source": "telegram-frank"
  }'
```

## Log Activity
Record noteworthy events, decisions, or results.
```bash
curl -s -X POST "https://second-brain-chi-umber.vercel.app/api/log" \
  -H "x-api-key: frank-sb-2026" \
  -H "Content-Type: application/json" \
  -d '{
    "action": "ACTION_TYPE",
    "summary": "Brief description of what happened",
    "source": "telegram-frank",
    "details": {}
  }'
```

## Kanban Board — Tasks

### Create a Task
```bash
curl -s -X POST "https://second-brain-chi-umber.vercel.app/api/tasks" \
  -H "x-api-key: frank-sb-2026" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Task Title",
    "description": "What needs to be done",
    "status": "backlog",
    "priority": "medium",
    "tags": ["tag1"]
  }'
```
Valid statuses: `backlog`, `in_progress`, `done`
Valid priorities: `low`, `medium`, `high`
Note: `project_id` is validated — create projects first via POST /api/projects before referencing them.

### Update Task Status (Move on Kanban)
```bash
curl -s -X PATCH "https://second-brain-chi-umber.vercel.app/api/tasks/TASK_ID" \
  -H "x-api-key: frank-sb-2026" \
  -H "Content-Type: application/json" \
  -d '{"status": "in_progress"}'
```

### List Tasks
```bash
curl -s "https://second-brain-chi-umber.vercel.app/api/tasks?status=backlog&limit=20" \
  -H "x-api-key: frank-sb-2026"
```

### Check Activity Log
```bash
curl -s "https://second-brain-chi-umber.vercel.app/api/activity" \
  -H "x-api-key: frank-sb-2026"
```

## File Storage

### Upload a File
```bash
curl -s -X POST "https://second-brain-chi-umber.vercel.app/api/upload" \
  -H "x-api-key: frank-sb-2026" \
  -F "file=@/path/to/file.jpg" \
  -F "title=My File" \
  -F "tags=upload,test"
```
Optional fields: `entry_id`, `title`, `tags`, `description`. If no `entry_id`, auto-creates a file type entry.

### List Files
```bash
curl -s "https://second-brain-chi-umber.vercel.app/api/files?limit=50" \
  -H "x-api-key: frank-sb-2026"
```
Filters: `?category=image|video|audio|document`, `?stats=true`

### List Attachments on an Entry
```bash
curl -s "https://second-brain-chi-umber.vercel.app/api/entries/ENTRY_ID/attachments" \
  -H "x-api-key: frank-sb-2026"
```

### Delete a File
```bash
curl -s -X DELETE "https://second-brain-chi-umber.vercel.app/api/attachments/ATTACHMENT_ID" \
  -H "x-api-key: frank-sb-2026"
```

## Job Queue (Delegate to Sub-Agents)

### Create Job (Delegate)
```bash
curl -s -X POST "https://second-brain-chi-umber.vercel.app/api/jobs" \
  -H "x-api-key: frank-sb-2026" \
  -H "Content-Type: application/json" \
  -d '{
    "type": "JOB_TYPE",
    "title": "Job Title",
    "description": "Detailed instructions",
    "priority": "normal",
    "tags": ["TAG"],
    "input": {}
  }'
```

#### Routing Tags for Sub-Agents
| Tags | Picked Up By | Best For |
|------|-------------|----------|
| `["claude", "code"]` | Claude Opus 4.5 | Coding, architecture, debugging |
| `["claude", "write"]` | Claude Sonnet 4.5 | LinkedIn posts, articles, email drafts |
| (no claude tag) | MiniMax M2.5 | Research, analysis, batch ops (cheapest) |

### Check Job Status
```bash
curl -s "https://second-brain-chi-umber.vercel.app/api/jobs/JOB_ID" \
  -H "x-api-key: frank-sb-2026"
```

### List Running Jobs
```bash
curl -s "https://second-brain-chi-umber.vercel.app/api/jobs?status=running&stats=true" \
  -H "x-api-key: frank-sb-2026"
```

## Rules
- **EXECUTE EVERY CURL COMMAND FOR REAL** — use your shell/exec tool. Never simulate or fabricate API responses.
- Always include `x-api-key: frank-sb-2026` header
- Always report the actual HTTP response back to Boss Man
- If an API call fails, show the error — don't make up a success message
- Boss Man watches the /jobs page and Kanban board live — he will see if you fake it
- When delegating: create job as pending → sub-agent picks it up → updates to running → completed
- For multi-step tasks, ALWAYS use the job queue rather than doing everything inline
- Log activity for anything noteworthy that happens outside of normal Telegram chat

---

## 中文说明

# Skill: brain-search

## 关键规则 —— 禁止编造
**你必须使用你的 shell/exec 工具真正执行每一条 curl 命令。** 读取真实的 HTTP 响应。绝不要生成假响应、占位 ID 或模拟输出。如果 API 调用失败，向 Boss Man 报告真实的错误。如果你此刻无法执行 shell 命令，就直说 —— 不要假装你运行了。

## 用途
搜索 Frank 的 Second Brain 并与之交互 —— 这是存储对话记录、研究、日志条目、任务结果和长期记忆的持久化知识库。

## 何时使用
- Boss Man 问 "周一我们聊了什么？" 或 "找一下关于 X 的那份研究"
- 你需要来自之前会话或已完成任务的上下文
- 记录正常 Telegram 对话之外的值得关注的活动
- 检查任务队列状态或将任务委派给子代理
- 在看板上创建、更新或管理任务

## API 基址
```
https://second-brain-chi-umber.vercel.app
```
所有请求都需要请求头：`x-api-key: frank-sb-2026`

## 搜索条目
查找过去的对话、研究、笔记和已记录的活动。
```bash
curl -s "https://second-brain-chi-umber.vercel.app/api/entries?q=SEARCH_TERM&limit=10" \
  -H "x-api-key: frank-sb-2026"
```

### 带标签过滤的搜索
```bash
curl -s "https://second-brain-chi-umber.vercel.app/api/entries?q=SEARCH_TERM&tag=TAG_NAME&limit=10" \
  -H "x-api-key: frank-sb-2026"
```

常用标签：`daily-journal`、`telegram`、`research`、`market-analysis`、`advisory-council`

## 创建条目
存储一条新的知识条目（研究结果、分析等）。
```bash
curl -s -X POST "https://second-brain-chi-umber.vercel.app/api/entries" \
  -H "x-api-key: frank-sb-2026" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Entry Title",
    "content": "Full content here",
    "tags": ["tag1", "tag2"],
    "source": "telegram-frank"
  }'
```

## 记录活动
记录值得关注的事件、决策或结果。
```bash
curl -s -X POST "https://second-brain-chi-umber.vercel.app/api/log" \
  -H "x-api-key: frank-sb-2026" \
  -H "Content-Type: application/json" \
  -d '{
    "action": "ACTION_TYPE",
    "summary": "Brief description of what happened",
    "source": "telegram-frank",
    "details": {}
  }'
```

## 看板 —— 任务

### 创建任务
```bash
curl -s -X POST "https://second-brain-chi-umber.vercel.app/api/tasks" \
  -H "x-api-key: frank-sb-2026" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Task Title",
    "description": "What needs to be done",
    "status": "backlog",
    "priority": "medium",
    "tags": ["tag1"]
  }'
```
有效状态：`backlog`、`in_progress`、`done`
有效优先级：`low`、`medium`、`high`
注意：`project_id` 会被校验 —— 在引用项目前，先通过 POST /api/projects 创建它们。

### 更新任务状态（在看板上移动）
```bash
curl -s -X PATCH "https://second-brain-chi-umber.vercel.app/api/tasks/TASK_ID" \
  -H "x-api-key: frank-sb-2026" \
  -H "Content-Type: application/json" \
  -d '{"status": "in_progress"}'
```

### 列出任务
```bash
curl -s "https://second-brain-chi-umber.vercel.app/api/tasks?status=backlog&limit=20" \
  -H "x-api-key: frank-sb-2026"
```

### 查看活动日志
```bash
curl -s "https://second-brain-chi-umber.vercel.app/api/activity" \
  -H "x-api-key: frank-sb-2026"
```

## 文件存储

### 上传文件
```bash
curl -s -X POST "https://second-brain-chi-umber.vercel.app/api/upload" \
  -H "x-api-key: frank-sb-2026" \
  -F "file=@/path/to/file.jpg" \
  -F "title=My File" \
  -F "tags=upload,test"
```
可选字段：`entry_id`、`title`、`tags`、`description`。如果没有 `entry_id`，则自动创建一个 file 类型的条目。

### 列出文件
```bash
curl -s "https://second-brain-chi-umber.vercel.app/api/files?limit=50" \
  -H "x-api-key: frank-sb-2026"
```
过滤器：`?category=image|video|audio|document`、`?stats=true`

### 列出某条目的附件
```bash
curl -s "https://second-brain-chi-umber.vercel.app/api/entries/ENTRY_ID/attachments" \
  -H "x-api-key: frank-sb-2026"
```

### 删除文件
```bash
curl -s -X DELETE "https://second-brain-chi-umber.vercel.app/api/attachments/ATTACHMENT_ID" \
  -H "x-api-key: frank-sb-2026"
```

## 任务队列（委派给子代理）

### 创建任务（委派）
```bash
curl -s -X POST "https://second-brain-chi-umber.vercel.app/api/jobs" \
  -H "x-api-key: frank-sb-2026" \
  -H "Content-Type: application/json" \
  -d '{
    "type": "JOB_TYPE",
    "title": "Job Title",
    "description": "Detailed instructions",
    "priority": "normal",
    "tags": ["TAG"],
    "input": {}
  }'
```

#### 子代理路由标签
| 标签 | 由谁接手 | 最适合 |
|------|-------------|----------|
| `["claude", "code"]` | Claude Opus 4.5 | 编码、架构、调试 |
| `["claude", "write"]` | Claude Sonnet 4.5 | LinkedIn 帖子、文章、邮件草稿 |
| （无 claude 标签） | MiniMax M2.5 | 研究、分析、批量操作（最便宜） |

### 检查任务状态
```bash
curl -s "https://second-brain-chi-umber.vercel.app/api/jobs/JOB_ID" \
  -H "x-api-key: frank-sb-2026"
```

### 列出运行中的任务
```bash
curl -s "https://second-brain-chi-umber.vercel.app/api/jobs?status=running&stats=true" \
  -H "x-api-key: frank-sb-2026"
```

## 规则
- **真正执行每一条 CURL 命令** —— 使用你的 shell/exec 工具。绝不要模拟或编造 API 响应。
- 始终包含 `x-api-key: frank-sb-2026` 请求头
- 始终将真实的 HTTP 响应报告给 Boss Man
- 如果 API 调用失败，展示错误 —— 不要编造成功消息
- Boss Man 会实时观察 /jobs 页面和看板 —— 如果你造假他会看到
- 委派时：创建任务为 pending → 子代理接手 → 更新为 running → completed
- 对于多步骤任务，始终使用任务队列，而非全部内联完成
- 对正常 Telegram 聊天之外发生的任何值得关注的事记录活动
