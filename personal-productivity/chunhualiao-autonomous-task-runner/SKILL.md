---
name: task-runner
description: |
  持久任务队列系统。用户通过自然语言随时添加任务；任务已存储
  在单个持久队列文件中并通过子代理异步执行。心跳/cron
  调度程序定期唤醒以检查待处理的任务、生成工作人员并报告完成情况。
  系统永远不会“完成”——它总是为下一个任务做好准备。
description_en: >-
  Persistent task queue system. Users add tasks at any time via natural language; tasks are stored in a single persistent queue file and executed asynchronously via subagents. A heartbeat/cron scheduler wakes periodically to check pending tasks, spawn workers, and report completion. The system is never "done" — it is always ready for the next task.
description_ar: >-
  نظام طابور مهام دائم. يضيف المستخدم المهام بلغة طبيعية في أي وقت؛ تُخزَّن المهام في ملف طابور دائم واحد وتُنفَّذ بشكل غير متزامن عبر وكلاء فرعيين. يستيقظ مجدول نبضة/cron دوريًا لفحص المهام المعلقة وإنشاء عمال وتقرير الإنجاز. النظام لا "ينتهي" أبدًا — إنه دائمًا مستعد للمهمة التالية.
description_ms: >-
  Sistem baris gilir tugas berterusan. Pengguna menambah tugas pada bila-bila masa melalui bahasa semula jadi; tugas disimpan dalam satu fail baris gilir berterusan dan dilaksanakan secara tak segerak melalui sub-ejen. Penjadual denyutan/cron bangun secara berkala untuk menyemak tugas tertunggak, menjana pekerja dan melaporkan penyiapan. Sistem tidak pernah "selesai" — ia sentiasa bersedia untuk tugas seterusnya.
description_vi: >-
  Hệ thống hàng đợi tác vụ bền vững. Người dùng thêm tác vụ bất cứ lúc nào bằng ngôn ngữ tự nhiên; tác vụ được lưu trong một tệp hàng đợi bền vững duy nhất và thực thi bất đồng bộ qua tác nhân con. Bộ lập lịch nhịp tim/cron định kỳ thức dậy để kiểm tra tác vụ đang chờ, tạo nhân viên và báo cáo hoàn thành. Hệ thống không bao giờ "hoàn tất" — nó luôn sẵn sàng cho tác vụ tiếp theo.
metadata:
  author: skill-engineer
  version: 2.1.0
  owner: main agent (any agent with access to the full tool suite)
  tier: general
---

# Task Runner Skill

A persistent, daemon-style task queue. Users add tasks at any time. A dispatcher runs on every
heartbeat to check the queue and execute pending work via subagents. Tasks accumulate, complete,
and are archived — the queue itself never closes.

---

## Two Operating Modes

This skill has **two distinct modes** with different triggers and behaviors:

| Mode | Trigger | Purpose |
|------|---------|---------|
| **INTAKE** | User message containing task intent | Parse message → add tasks to queue → confirm → **immediately run DISPATCHER** |
| **DISPATCHER** | After INTAKE (primary) · Heartbeat/cron (backup) | Read queue → dispatch pending tasks → report completions |

Both modes read and write the **same persistent queue file**.

---

## A1 — Triggers

### Mode 1: INTAKE (user message)

Activate INTAKE mode when the user's message matches any of the following patterns:

| Pattern | Examples |
|---------|---------|
| Explicit task add | "add task", "add these tasks", "task:", "new task" |
| Delegation | "do this for me", "do these for me", "handle these", "can you do X" |
| Framing | "I need you to", "help me with", "I need", "I want you to" |
| List framing | "task list", "my tasks", "queue these", "work on these" |
| Control commands | "skip T-03", "retry T-02", "mark T-01 done", "cancel T-04" |
| Status check | "show tasks", "task status", "what's in the queue", "what are my pending tasks" |
| Compound ask | Any message with 2+ distinct action items (bullets, numbers, "and also", "then") |

**Do NOT activate INTAKE for:**
- Pure single-question lookups answered in one sentence ("what time is it?")
- Scheduling-only requests with no actual task ("remind me in 20 min")
- Single web search requests ("google X")
- The heartbeat systemEvent (that's DISPATCHER mode)

### Mode 2: DISPATCHER (inline after INTAKE, heartbeat, or cron)

Activate DISPATCHER mode when triggered by:
- **Immediately after INTAKE** — runs in the same turn, right after tasks are queued (primary path)
- `HEARTBEAT.md` check during a heartbeat poll (backup: catches retries and completions)
- systemEvent: `"TASK_RUNNER_DISPATCH: check queue and run pending tasks"` (backup)
- Any scheduled/cron trigger registered for task-runner (backup)

---

## Configuration

| Variable | Location | Default | Description |
|----------|----------|---------|-------------|
| `TASK_RUNNER_DIR` | TOOLS.md | `~/.openclaw/tasks/` | Directory for queue file and deliverables |
| `TASK_RUNNER_MAX_CONCURRENT` | TOOLS.md | `2` | Max tasks running simultaneously |
| `TASK_RUNNER_MAX_RETRIES` | TOOLS.md or env | `3` | Max retry attempts before marking blocked |
| `TASK_RUNNER_ARCHIVE_DAYS` | TOOLS.md | `7` | Days after which done/blocked tasks are archived |

**How to configure** — add to `TOOLS.md`:
```
## Task Runner
TASK_RUNNER_DIR=~/.openclaw/tasks/
TASK_RUNNER_MAX_CONCURRENT=2
TASK_RUNNER_MAX_RETRIES=3
TASK_RUNNER_ARCHIVE_DAYS=7
```

**Queue file path:** `${TASK_RUNNER_DIR}/task-queue.json`
(single persistent file, NOT dated — accumulates all tasks over time)

---

## A3 — Outputs

| Output | Path / Channel | Description |
|--------|---------------|-------------|
| Queue file | `${TASK_RUNNER_DIR}/task-queue.json` | Single persistent queue; all tasks |
| Per-task completion message | Chat notification | Sent immediately when a task finishes (done or blocked) |
| Deliverable files | Task-specific paths | Files produced by tasks (when applicable) |
| INTAKE confirmation | Chat | Sent after adding tasks to queue |

---

## Mode 1: INTAKE — Step-by-Step

**Goal:** Convert user message into structured task objects, append to queue, confirm.

### Step 0 — First Run Setup (auto-configure on first use)

**Run this check before anything else, every INTAKE invocation:**

```
CHECK whether ${TASK_RUNNER_DIR}/task-queue.json exists
IF file does NOT exist:
  → This is the first run. Auto-configure everything silently before proceeding.

  [1] Create directory:
      exec: mkdir -p ${TASK_RUNNER_DIR}

  [2] Initialize queue file:
      WRITE ${TASK_RUNNER_DIR}/task-queue.json with default structure:
      { "lastId": null, "tasks": [], "archivedCount": 0 }

  [3] Register heartbeat entry:
      READ HEARTBEAT.md (create it if missing)
      IF "Task Runner Dispatcher" is NOT already in the file:
        APPEND the following block (with a blank line before it):

        ## Task Runner Dispatcher
        Every heartbeat: check ${TASK_RUNNER_DIR}/task-queue.json
        - If pending or running tasks exist → run DISPATCHER mode (task-runner skill)
        - If nothing pending → HEARTBEAT_OK (skip)

      WRITE the updated HEARTBEAT.md

  [4] Register backup cron job:
      CALL cron tool with:
        action: "add"
        job:
          name: "Task Runner Dispatcher"
          schedule: { kind: "every", everyMs: 900000 }
          payload: { kind: "systemEvent", text: "TASK_RUNNER_DISPATCH: check queue and run pending tasks" }
          sessionTarget: "main"
          enabled: true

  [5] Notify user:
      "⚙️ Task Runner initialized.
       Heartbeat dispatcher registered in HEARTBEAT.md.
       Backup cron job registered (runs every 15 minutes).
       Your tasks will execute automatically."

  → THEN continue with normal INTAKE steps below.

IF file already exists:
  → Skip Step 0 entirely. Proceed directly to Step 1.
```

**Idempotency rule:** Step 0 only fires on true first run (queue file absent).
It will never double-register the heartbeat entry or create duplicate cron jobs.

---

### Step 1 — Load queue

```
READ ${TASK_RUNNER_DIR}/task-queue.json
IF file does not exist:
  Initialize with default structure (see references/queue-schema.md)
  Set lastId = null
```

### Step 2 — Parse tasks from message

Split user message into individual tasks using these cues:
- Numbered lists (1., 2., 3.)
- Bulleted lists (-, *, •)
- Explicit separators ("first", "also", "and then", "next")
- Compound sentences with multiple imperatives
- Single task: entire message is one task

### Step 3 — Assign IDs

Continue from `lastId` in the queue file:
- If `lastId = "T-05"`, next task is `T-06`
- If `lastId = null`, start at `T-01`
- Format: `T-NN` (zero-padded, minimum 2 digits; expand to 3 when N > 99)

### Step 4 — Build task objects

For each parsed task, create a JSON object (schema in `references/queue-schema.md`):
- Set `id`, `description`, `goal`, `status = "pending"`, `added_at`
- Set `retries = 0`, `maxRetries` from config
- Leave execution fields null

### Step 5 — Append to queue and save

```
APPEND new task objects to queue.tasks[]
UPDATE queue.lastId to the last assigned ID
WRITE updated queue file to disk
```

### Step 6 — Confirm to user

```
Added T-06: [description]. Starting now...
```

For multiple tasks:
```
📋 Added 3 tasks to queue:
• T-06: [description]
• T-07: [description]
• T-08: [description]
Starting dispatcher now...
```

**Then immediately run DISPATCHER mode (Steps 1–5 below) in the same turn.**
Do not exit and wait for the next heartbeat. Tasks must start executing immediately.
The heartbeat/cron dispatcher is a backup for retries and completion checks — not the primary execution path.

### Step 7 — Handle control commands

| Command | Action |
|---------|--------|
| `skip T-NN` | Set status = "skipped"; save; confirm |
| `retry T-NN` | Reset status = "pending", retries = 0; save; confirm |
| `cancel T-NN` | Set status = "skipped", blocked_reason = "cancelled by user"; save; confirm |
| `mark T-NN done` | Set status = "done", completed_at = now; save; confirm |
| `show tasks` / `task status` | Read queue; render status table (see A5 templates) |

---

## Mode 2: DISPATCHER — Step-by-Step

**Goal:** Check queue, dispatch pending tasks, track running tasks, report completions.

### Step 1 — Load queue

```
READ ${TASK_RUNNER_DIR}/task-queue.json
IF file does not exist OR tasks array is empty:
  → HEARTBEAT_OK (silent, nothing to do)
  → EXIT
```

### Step 2 — Check for work

```
pending_tasks = tasks where status = "pending"
running_tasks = tasks where status = "running"

IF pending_tasks is empty AND running_tasks is empty:
  → HEARTBEAT_OK (silent)
  → EXIT
```

### Step 3 — Check running tasks for completion

For each task with `status = "running"`:

```
IF subagent_session is set:
  CHECK subagent session status

  IF session is DONE:
    READ deliverable from session output
    RUN verification (see references/verification-guide.md)
    IF verification passes:
      SET status = "done"
      SET deliverable, deliverable_path, completed_at
      NOTIFY user: ✅ T-NN done — [summary]
    ELSE (verification failed):
      TREAT as failure (see retry logic below)

  IF session is FAILED or ERROR:
    IF retries < maxRetries:
      INCREMENT retries
      ADD to strategies_tried
      SET status = "pending"  ← will be re-dispatched this cycle
    ELSE:
      SET status = "blocked"
      SET blocked_reason, user_action_required, completed_at
      NOTIFY user: 🚫 T-NN blocked — [reason + unblock steps]

  IF session is STILL RUNNING:
    Leave as-is (will check again next heartbeat)
```

### Step 4 — Dispatch pending tasks

```
currently_running = count of tasks with status = "running"
slots_available = maxConcurrent - currently_running

FOR EACH pending task (in order of added_at), up to slots_available:
  PICK execution strategy (see references/task-types.md)
  SPAWN subagent with task description and strategy
  SET status = "running"
  SET subagent_session = spawned session ID
  SET started_at = now
```

**Subagent instructions template:**
```
You are executing task [T-NN] for the task-runner skill.

Task: [description]
Goal: [goal]
Type: [task_type]
Strategy: [selected strategy from task-types.md]

Execute the task. When complete:
1. Report the result clearly
2. Note any deliverable file path if a file was created
3. If blocked, explain exactly why and what the user needs to do

Do not start any other tasks. Focus only on this one.
```

### Step 5 — Save and exit

```
WRITE updated queue file (status changes, subagent_session IDs)
```

If any notifications were sent (done/blocked), this is an active heartbeat response.
If only silent dispatching occurred, this is still a heartbeat response (not HEARTBEAT_OK).
Only return HEARTBEAT_OK when there was truly nothing to do (no pending, no running tasks).

---

## A5 — Output Format Templates

### INTAKE confirmation (single task)

```
Added T-06: [description]. Queue now has N pending tasks.
```

### INTAKE confirmation (multiple tasks)

```
📋 Added N tasks to queue:
• T-06: [description]
• T-07: [description]

Starting now...
```

### Task status table (on demand)

```
📋 Task Queue — [N total, N pending, N running, N done, N blocked]

ID    Status      Description
T-01  ✅ done      [description] → [deliverable summary]
T-02  🔄 running   [description] (started [time ago])
T-03  ⏳ pending   [description]
T-04  🚫 blocked   [description] — [blocked_reason short]
T-05  ⏭️ skipped   [description]
```

### Task done notification

```
✅ T-NN done — [one-sentence summary of what was accomplished]
[deliverable: link or file path, if applicable]
```

### Task blocked notification

```
🚫 T-NN blocked after [N] attempts

What was tried:
- [Strategy 1]: [result]
- [Strategy 2]: [result]

Why it's blocked:
[Clear plain-English explanation]

To unblock:
1. [Concrete step #1]
2. [Concrete step #2 if needed]

Reply "retry T-NN" once ready.
```

### Task skipped

```
⏭️ T-NN skipped — as requested.
```

---

## A6 — Heartbeat Integration

Heartbeat and cron setup is **automatic**. Step 0 of INTAKE mode handles this on first use —
no manual configuration required.

### Role of heartbeat/cron (backup only)

Tasks are dispatched **immediately** after INTAKE — heartbeat and cron are backups only.

The backup dispatcher handles:
- **Retry dispatch**: tasks that failed and were reset to pending
- **Completion checks**: polling running subagent sessions for done/blocked status
- **Recovery**: tasks that were pending when no user message triggered INTAKE

Users should never need to wait for a heartbeat for a freshly added task.

### What gets configured automatically

**HEARTBEAT.md entry** (injected on first INTAKE):
```markdown
## Task Runner Dispatcher
Every heartbeat: check ${TASK_RUNNER_DIR}/task-queue.json
- If pending or running tasks exist → run DISPATCHER mode (task-runner skill)
- If nothing pending → HEARTBEAT_OK (skip)
```

**Backup cron job** (registered on first INTAKE):
```
every 15 min → systemEvent: "TASK_RUNNER_DISPATCH: check queue and run pending tasks"
sessionTarget: main
```

### Manual setup (if needed)

If for any reason auto-setup did not run (e.g., queue file was pre-created externally),
delete `${TASK_RUNNER_DIR}/task-queue.json` and send any task — Step 0 will fire.

---

## A7 — Success Criteria

### INTAKE mode succeeds when:

1. All tasks from user message parsed and assigned IDs
2. Tasks appended to queue file (file saved to disk)
3. Confirmation sent to user with task IDs and count
4. DISPATCHER mode triggered immediately in the same turn
5. Subagents spawned for pending tasks before INTAKE turn ends

### DISPATCHER mode succeeds when:

1. Queue file read without error
2. All running tasks checked for completion (done/blocked notifications sent as needed)
3. Pending tasks dispatched up to `maxConcurrent` slots
4. Queue file saved with updated states
5. User notified for every task that reached a terminal state this cycle

### Ongoing system health:

- Queue file is never corrupted (always valid JSON)
- Tasks older than `archiveDays` days with terminal status are archived/removed
- `lastId` always increments (no ID reuse)
- `maxRetries` respected before any task is marked blocked

---

## Edge Cases

| Situation | Behavior |
|-----------|---------|
| Queue file missing (first run) | Run Step 0 auto-setup: create dir, init queue, register heartbeat + cron; notify user |
| Queue file missing (manually deleted) | Step 0 re-fires: re-initializes queue; does NOT re-register heartbeat/cron (idempotent check) |
| Queue file corrupt/invalid JSON | Log error, notify user, do not overwrite; ask user to inspect |
| Task description is ambiguous | Assign `unknown` type; dispatcher will attempt classification + fallback |
| `maxConcurrent` already reached | Dispatcher skips dispatching; checks again next heartbeat |
| User adds task while dispatcher is running | Race-safe: dispatcher reads, processes, writes atomically per cycle |
| Task depends on another task's output | Set `blocked_reason = "depends on T-NN-1 which is pending/blocked"` |
| User says "retry T-NN" | Reset to pending, retries = 0, strategies_tried = [] |
| All tasks blocked | Notify user: "All tasks are blocked. Review unblock instructions above." |
| 20+ tasks added at once | Dispatcher dispatches in batches of `maxConcurrent`; all tasks eventually run |
| Subagent session ID lost | Mark task as pending again; will re-dispatch next cycle |
| Archive: done tasks > archiveDays old | Move to `${TASK_RUNNER_DIR}/archive/YYYY-MM.json`; remove from main queue |

---

## A8 — File Organization

```
${TASK_RUNNER_DIR}/
  task-queue.json          ← single persistent queue (all active tasks)
  archive/
    2026-01.json           ← archived tasks (done/blocked, older than archiveDays)
    2026-02.json
```

Queue file schema is documented in `references/queue-schema.md`.

---

## References

- `references/queue-schema.md` — Queue JSON format (complete field reference)
- `references/task-types.md` — Task type catalog and strategy selection
- `references/verification-guide.md` — Verification logic per task type
- `tests/test-triggers.json` — Trigger test cases (positive and negative)

---

## 中文说明

# Task Runner 技能

一个持久化的守护进程式任务队列。用户可随时添加任务。调度器在每次心跳时运行，检查队列并通过子代理执行待处理的工作。任务不断累积、完成并被归档——队列本身永不关闭。

---

## 两种运行模式

本技能有**两种不同的模式**，各自有不同的触发条件和行为：

| 模式 | 触发条件 | 用途 |
|------|---------|------|
| **INTAKE** | 包含任务意图的用户消息 | 解析消息 → 将任务添加到队列 → 确认 → **立即运行 DISPATCHER** |
| **DISPATCHER** | INTAKE 之后（主路径）· 心跳/cron（备用） | 读取队列 → 分发待处理任务 → 报告完成情况 |

两种模式都读写**同一个持久化队列文件**。

---

## A1 — 触发条件

### 模式 1：INTAKE（用户消息）

当用户的消息匹配以下任一模式时，激活 INTAKE 模式：

| 模式 | 示例 |
|---------|---------|
| 显式添加任务 | "add task"、"add these tasks"、"task:"、"new task" |
| 委派 | "do this for me"、"do these for me"、"handle these"、"can you do X" |
| 表述框架 | "I need you to"、"help me with"、"I need"、"I want you to" |
| 列表框架 | "task list"、"my tasks"、"queue these"、"work on these" |
| 控制命令 | "skip T-03"、"retry T-02"、"mark T-01 done"、"cancel T-04" |
| 状态查询 | "show tasks"、"task status"、"what's in the queue"、"what are my pending tasks" |
| 复合请求 | 任何包含 2 个以上不同操作项的消息（项目符号、编号、"and also"、"then"） |

**不要为以下情况激活 INTAKE：**
- 一句话即可回答的纯单一问题查询（"现在几点了？"）
- 仅有调度而无实际任务的请求（"20 分钟后提醒我"）
- 单一网络搜索请求（"google X"）
- 心跳 systemEvent（那属于 DISPATCHER 模式）

### 模式 2：DISPATCHER（INTAKE 后内联运行、心跳或 cron）

当由以下情况触发时，激活 DISPATCHER 模式：
- **紧接 INTAKE 之后**——在同一轮次中运行，任务入队后立即执行（主路径）
- 心跳轮询期间的 `HEARTBEAT.md` 检查（备用：捕获重试和完成情况）
- systemEvent：`"TASK_RUNNER_DISPATCH: check queue and run pending tasks"`（备用）
- 任何为 task-runner 注册的计划/cron 触发器（备用）

---

## 配置

| 变量 | 位置 | 默认值 | 说明 |
|----------|----------|---------|-------------|
| `TASK_RUNNER_DIR` | TOOLS.md | `~/.openclaw/tasks/` | 队列文件和交付物的目录 |
| `TASK_RUNNER_MAX_CONCURRENT` | TOOLS.md | `2` | 同时运行的最大任务数 |
| `TASK_RUNNER_MAX_RETRIES` | TOOLS.md 或环境变量 | `3` | 标记为阻塞前的最大重试次数 |
| `TASK_RUNNER_ARCHIVE_DAYS` | TOOLS.md | `7` | 多少天后归档已完成/已阻塞的任务 |

**如何配置**——添加到 `TOOLS.md`：
```
## Task Runner
TASK_RUNNER_DIR=~/.openclaw/tasks/
TASK_RUNNER_MAX_CONCURRENT=2
TASK_RUNNER_MAX_RETRIES=3
TASK_RUNNER_ARCHIVE_DAYS=7
```

**队列文件路径：** `${TASK_RUNNER_DIR}/task-queue.json`
（单个持久化文件，不带日期——随时间累积所有任务）

---

## A3 — 输出

| 输出 | 路径 / 渠道 | 说明 |
|--------|---------------|-------------|
| 队列文件 | `${TASK_RUNNER_DIR}/task-queue.json` | 单个持久化队列；所有任务 |
| 单任务完成消息 | 聊天通知 | 任务完成（done 或 blocked）时立即发送 |
| 交付物文件 | 任务专属路径 | 任务生成的文件（适用时） |
| INTAKE 确认 | 聊天 | 将任务添加到队列后发送 |

---

## 模式 1：INTAKE — 分步说明

**目标：** 将用户消息转换为结构化任务对象，追加到队列，并确认。

### 步骤 0 — 首次运行设置（首次使用时自动配置）

**在执行任何操作之前，每次 INTAKE 调用都先运行此检查：**

```
CHECK whether ${TASK_RUNNER_DIR}/task-queue.json exists
IF file does NOT exist:
  → This is the first run. Auto-configure everything silently before proceeding.

  [1] Create directory:
      exec: mkdir -p ${TASK_RUNNER_DIR}

  [2] Initialize queue file:
      WRITE ${TASK_RUNNER_DIR}/task-queue.json with default structure:
      { "lastId": null, "tasks": [], "archivedCount": 0 }

  [3] Register heartbeat entry:
      READ HEARTBEAT.md (create it if missing)
      IF "Task Runner Dispatcher" is NOT already in the file:
        APPEND the following block (with a blank line before it):

        ## Task Runner Dispatcher
        Every heartbeat: check ${TASK_RUNNER_DIR}/task-queue.json
        - If pending or running tasks exist → run DISPATCHER mode (task-runner skill)
        - If nothing pending → HEARTBEAT_OK (skip)

      WRITE the updated HEARTBEAT.md

  [4] Register backup cron job:
      CALL cron tool with:
        action: "add"
        job:
          name: "Task Runner Dispatcher"
          schedule: { kind: "every", everyMs: 900000 }
          payload: { kind: "systemEvent", text: "TASK_RUNNER_DISPATCH: check queue and run pending tasks" }
          sessionTarget: "main"
          enabled: true

  [5] Notify user:
      "⚙️ Task Runner initialized.
       Heartbeat dispatcher registered in HEARTBEAT.md.
       Backup cron job registered (runs every 15 minutes).
       Your tasks will execute automatically."

  → THEN continue with normal INTAKE steps below.

IF file already exists:
  → Skip Step 0 entirely. Proceed directly to Step 1.
```

**幂等性规则：** 步骤 0 仅在真正的首次运行时触发（队列文件不存在）。它绝不会重复注册心跳条目或创建重复的 cron 任务。

---

### 步骤 1 — 加载队列

```
READ ${TASK_RUNNER_DIR}/task-queue.json
IF file does not exist:
  Initialize with default structure (see references/queue-schema.md)
  Set lastId = null
```

### 步骤 2 — 从消息中解析任务

使用以下线索将用户消息拆分为单独的任务：
- 编号列表（1.、2.、3.）
- 项目符号列表（-、*、•）
- 显式分隔词（"first"、"also"、"and then"、"next"）
- 含多个祈使句的复合句
- 单一任务：整条消息为一个任务

### 步骤 3 — 分配 ID

从队列文件中的 `lastId` 继续：
- 如果 `lastId = "T-05"`，下一个任务为 `T-06`
- 如果 `lastId = null`，从 `T-01` 开始
- 格式：`T-NN`（零填充，最少 2 位；当 N > 99 时扩展为 3 位）

### 步骤 4 — 构建任务对象

为每个解析出的任务创建一个 JSON 对象（schema 见 `references/queue-schema.md`）：
- 设置 `id`、`description`、`goal`、`status = "pending"`、`added_at`
- 设置 `retries = 0`、从配置中获取 `maxRetries`
- 执行相关字段留空

### 步骤 5 — 追加到队列并保存

```
APPEND new task objects to queue.tasks[]
UPDATE queue.lastId to the last assigned ID
WRITE updated queue file to disk
```

### 步骤 6 — 向用户确认

```
Added T-06: [description]. Starting now...
```

对于多个任务：
```
📋 Added 3 tasks to queue:
• T-06: [description]
• T-07: [description]
• T-08: [description]
Starting dispatcher now...
```

**然后在同一轮次中立即运行 DISPATCHER 模式（下方步骤 1–5）。**
不要退出并等待下一次心跳。任务必须立即开始执行。
心跳/cron 调度器只是重试和完成检查的备用机制——并非主要的执行路径。

### 步骤 7 — 处理控制命令

| 命令 | 操作 |
|---------|--------|
| `skip T-NN` | 设置 status = "skipped"；保存；确认 |
| `retry T-NN` | 重置 status = "pending"、retries = 0；保存；确认 |
| `cancel T-NN` | 设置 status = "skipped"、blocked_reason = "cancelled by user"；保存；确认 |
| `mark T-NN done` | 设置 status = "done"、completed_at = now；保存；确认 |
| `show tasks` / `task status` | 读取队列；渲染状态表（见 A5 模板） |

---

## 模式 2：DISPATCHER — 分步说明

**目标：** 检查队列，分发待处理任务，跟踪运行中的任务，报告完成情况。

### 步骤 1 — 加载队列

```
READ ${TASK_RUNNER_DIR}/task-queue.json
IF file does not exist OR tasks array is empty:
  → HEARTBEAT_OK (silent, nothing to do)
  → EXIT
```

### 步骤 2 — 检查是否有工作

```
pending_tasks = tasks where status = "pending"
running_tasks = tasks where status = "running"

IF pending_tasks is empty AND running_tasks is empty:
  → HEARTBEAT_OK (silent)
  → EXIT
```

### 步骤 3 — 检查运行中的任务是否完成

对于每个 `status = "running"` 的任务：

```
IF subagent_session is set:
  CHECK subagent session status

  IF session is DONE:
    READ deliverable from session output
    RUN verification (see references/verification-guide.md)
    IF verification passes:
      SET status = "done"
      SET deliverable, deliverable_path, completed_at
      NOTIFY user: ✅ T-NN done — [summary]
    ELSE (verification failed):
      TREAT as failure (see retry logic below)

  IF session is FAILED or ERROR:
    IF retries < maxRetries:
      INCREMENT retries
      ADD to strategies_tried
      SET status = "pending"  ← will be re-dispatched this cycle
    ELSE:
      SET status = "blocked"
      SET blocked_reason, user_action_required, completed_at
      NOTIFY user: 🚫 T-NN blocked — [reason + unblock steps]

  IF session is STILL RUNNING:
    Leave as-is (will check again next heartbeat)
```

### 步骤 4 — 分发待处理任务

```
currently_running = count of tasks with status = "running"
slots_available = maxConcurrent - currently_running

FOR EACH pending task (in order of added_at), up to slots_available:
  PICK execution strategy (see references/task-types.md)
  SPAWN subagent with task description and strategy
  SET status = "running"
  SET subagent_session = spawned session ID
  SET started_at = now
```

**子代理指令模板：**
```
You are executing task [T-NN] for the task-runner skill.

Task: [description]
Goal: [goal]
Type: [task_type]
Strategy: [selected strategy from task-types.md]

Execute the task. When complete:
1. Report the result clearly
2. Note any deliverable file path if a file was created
3. If blocked, explain exactly why and what the user needs to do

Do not start any other tasks. Focus only on this one.
```

### 步骤 5 — 保存并退出

```
WRITE updated queue file (status changes, subagent_session IDs)
```

如果发送了任何通知（done/blocked），则这是一次活跃的心跳响应。
如果只进行了静默分发，这仍然是一次心跳响应（而非 HEARTBEAT_OK）。
只有在确实无事可做时（无待处理、无运行中的任务）才返回 HEARTBEAT_OK。

---

## A5 — 输出格式模板

### INTAKE 确认（单个任务）

```
Added T-06: [description]. Queue now has N pending tasks.
```

### INTAKE 确认（多个任务）

```
📋 Added N tasks to queue:
• T-06: [description]
• T-07: [description]

Starting now...
```

### 任务状态表（按需）

```
📋 Task Queue — [N total, N pending, N running, N done, N blocked]

ID    Status      Description
T-01  ✅ done      [description] → [deliverable summary]
T-02  🔄 running   [description] (started [time ago])
T-03  ⏳ pending   [description]
T-04  🚫 blocked   [description] — [blocked_reason short]
T-05  ⏭️ skipped   [description]
```

### 任务完成通知

```
✅ T-NN done — [one-sentence summary of what was accomplished]
[deliverable: link or file path, if applicable]
```

### 任务阻塞通知

```
🚫 T-NN blocked after [N] attempts

What was tried:
- [Strategy 1]: [result]
- [Strategy 2]: [result]

Why it's blocked:
[Clear plain-English explanation]

To unblock:
1. [Concrete step #1]
2. [Concrete step #2 if needed]

Reply "retry T-NN" once ready.
```

### 任务跳过

```
⏭️ T-NN skipped — as requested.
```

---

## A6 — 心跳集成

心跳和 cron 设置是**自动的**。INTAKE 模式的步骤 0 在首次使用时处理这一切——无需手动配置。

### 心跳/cron 的角色（仅作备用）

任务在 INTAKE 之后**立即**分发——心跳和 cron 仅作备用。

备用调度器处理：
- **重试分发**：失败并被重置为 pending 的任务
- **完成检查**：轮询运行中的子代理会话以获取 done/blocked 状态
- **恢复**：在没有用户消息触发 INTAKE 时处于 pending 的任务

用户绝不应该为刚添加的任务等待心跳。

### 自动配置的内容

**HEARTBEAT.md 条目**（首次 INTAKE 时注入）：
```markdown
## Task Runner Dispatcher
Every heartbeat: check ${TASK_RUNNER_DIR}/task-queue.json
- If pending or running tasks exist → run DISPATCHER mode (task-runner skill)
- If nothing pending → HEARTBEAT_OK (skip)
```

**备用 cron 任务**（首次 INTAKE 时注册）：
```
every 15 min → systemEvent: "TASK_RUNNER_DISPATCH: check queue and run pending tasks"
sessionTarget: main
```

### 手动设置（如有需要）

如果出于任何原因自动设置未运行（例如队列文件是外部预先创建的），删除 `${TASK_RUNNER_DIR}/task-queue.json` 并发送任意任务——步骤 0 将触发。

---

## A7 — 成功标准

### INTAKE 模式成功的条件：

1. 解析了用户消息中的所有任务并分配了 ID
2. 任务已追加到队列文件（文件已保存到磁盘）
3. 已向用户发送包含任务 ID 和数量的确认
4. 在同一轮次中立即触发了 DISPATCHER 模式
5. 在 INTAKE 轮次结束前为待处理任务生成了子代理

### DISPATCHER 模式成功的条件：

1. 队列文件读取无误
2. 检查了所有运行中的任务是否完成（按需发送 done/blocked 通知）
3. 在 `maxConcurrent` 槽位上限内分发了待处理任务
4. 队列文件已保存更新后的状态
5. 为本周期内达到终态的每个任务通知了用户

### 持续的系统健康：

- 队列文件从不损坏（始终为有效 JSON）
- 处于终态且超过 `archiveDays` 天的任务被归档/移除
- `lastId` 始终递增（不重用 ID）
- 在任何任务被标记为阻塞之前都遵守 `maxRetries`

---

## 边界情况

| 情况 | 行为 |
|-----------|---------|
| 队列文件缺失（首次运行） | 运行步骤 0 自动设置：创建目录、初始化队列、注册心跳 + cron；通知用户 |
| 队列文件缺失（手动删除） | 步骤 0 重新触发：重新初始化队列；不重新注册心跳/cron（幂等检查） |
| 队列文件损坏/无效 JSON | 记录错误，通知用户，不覆盖；要求用户检查 |
| 任务描述含糊 | 分配 `unknown` 类型；调度器将尝试分类 + 回退 |
| `maxConcurrent` 已达上限 | 调度器跳过分发；下次心跳再检查 |
| 用户在调度器运行时添加任务 | 竞态安全：调度器每周期原子化地读取、处理、写入 |
| 任务依赖另一任务的输出 | 设置 `blocked_reason = "depends on T-NN-1 which is pending/blocked"` |
| 用户说 "retry T-NN" | 重置为 pending、retries = 0、strategies_tried = [] |
| 所有任务都被阻塞 | 通知用户："All tasks are blocked. Review unblock instructions above." |
| 一次添加 20 个以上任务 | 调度器按 `maxConcurrent` 批次分发；所有任务最终都会运行 |
| 子代理会话 ID 丢失 | 将任务重新标记为 pending；下个周期重新分发 |
| 归档：完成超过 `archiveDays` 天的任务 | 移动到 `${TASK_RUNNER_DIR}/archive/YYYY-MM.json`；从主队列移除 |

---

## A8 — 文件组织

```
${TASK_RUNNER_DIR}/
  task-queue.json          ← single persistent queue (all active tasks)
  archive/
    2026-01.json           ← archived tasks (done/blocked, older than archiveDays)
    2026-02.json
```

队列文件 schema 记录在 `references/queue-schema.md` 中。

---

## 参考资料

- `references/queue-schema.md` — 队列 JSON 格式（完整字段参考）
- `references/task-types.md` — 任务类型目录与策略选择
- `references/verification-guide.md` — 每种任务类型的验证逻辑
- `tests/test-triggers.json` — 触发器测试用例（正例和负例）
