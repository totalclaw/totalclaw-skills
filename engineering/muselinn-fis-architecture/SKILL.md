---
name: fis-architecture
description: 通过 JSON 票证和 A2A 协调来编排多代理工作流程。在 Cyber​​​​Mao（主要）和 Worker 代理（工程师/研究员/作家）之间委派任务时使用。
description_en: "Orchestrate multi-agent Workflow processes through JSON tickets and A2A coordination. Used when delegating tasks between CyberMao (primary) and Worker agents (engineers/researchers/writers)."
description_ar: "قم بتنسيق عمليات سير العمل متعددة الوكلاء من خلال تذاكر JSON وتنسيق A2A. يُستخدم عند تفويض المهام بين CyberMao (أساسي) ووكلاء العمال (المهندسين/الباحثين/الكتاب)."
description_ms: "Orkestrasi aliran kerja berbilang ejen melalui tiket JSON dan penyelarasan A2A. Gunakan apabila mewakilkan tugasan antara CyberMao (utama) dan ejen Worker (jurutera/penyelidik/penulis)."
description_vi: "Điều phối quy trình đa tác nhân qua phiếu JSON và phối hợp A2A. Dùng khi ủy thác tác vụ giữa Cyber​​​​Mao (chính) và các tác nhân Worker (kỹ sư/nhà nghiên cứu/nhà văn)."
metadata:
  openclaw:
    emoji: 🏗️
    always: false
homepage: https://github.com/linn/fis-architecture
---

# FIS Architecture 3.2 Pro

Multi-agent workflow framework for **CyberMao (Main) → Worker** coordination using JSON tickets and Discord Forum threads.

---

## When to Use This Skill

**Use FIS when:**
- CyberMao (Main) needs to delegate complex tasks to specialized Workers
- A task requires domain expertise (coding, research, writing)
- You need to track task status across multiple sessions
- Multi-step workflows require coordination between agents

**Agent Roles:**
| Role | Agent ID | Expertise |
|------|----------|-----------|
| **Architect** | `main` | Coordination, task routing, user communication |
| **Coding** | `engineer` | Python, gprMax, algorithms, data analysis |
| **Research** | `researcher` | Theory, literature, simulation planning |
| **Writing** | `writer` | Documentation, LaTeX, visualization |

---

## Discord Bot Permissions (REQUIRED)

Each agent's Discord bot **must** have these permissions configured in the Discord server. Without them, Thread creation and messaging will fail silently.

**Required Bot Permissions:**
- **Send Messages** — reply in channels and threads
- **Send Messages in Threads** — post inside Forum threads
- **Create Public Threads** — create new Forum posts programmatically
- **Read Message History** — read thread context
- **Embed Links** — send rich embeds in reports
- **Attach Files** — upload deliverables

**How to configure:**
1. Go to Discord Server Settings → Roles
2. For each bot role (CyberMao, Researcher, Engineer, Writer), enable the permissions above
3. Ensure each Forum channel grants these permissions to the relevant bot roles

**Verify with:**
```json
{ "action": "threadCreate", "channelId": "<forum_channel_id>", "name": "Permission Test" }
```
If the bot lacks permissions, the `discord` tool will return an error.

---

## Tool Configuration

| Tool | Purpose | Path |
|------|---------|------|
| `fis_lifecycle_pro.py` | Ticket lifecycle (create/status/complete/list) | `scripts/fis_lifecycle_pro.py` |
| `fis_coordinator.py` | Generate delegation templates (CyberMao only) | `scripts/fis_coordinator.py` |
| `fis_worker_toolkit.py` | Spawn sub-agents, generate reports (Workers only) | `scripts/fis_worker_toolkit.py` |

**Python Environment:** Requires Python 3.8+ with standard library only (no external dependencies).

---

## Core Workflow

### Step 1: CyberMao Delegates Task

```bash
# Generate ticket + Thread template + A2A command
python3 scripts/fis_coordinator.py delegate \
  --agent engineer \
  --task "Implement GPR signal filter" \
  --forum coding
```

**Output:**
- Ticket ID: `TASK_YYYYMMDD_XXX_AGENT`
- Thread template content
- `sessions_send` command to notify Worker

### Step 2: CyberMao Creates Forum Thread

Use the `discord` tool to create a Thread in the appropriate Forum channel:

```json
{
  "action": "threadCreate",
  "channelId": "<forum_channel_id>",
  "name": "TASK_xxx: Implement GPR signal filter"
}
```

The response returns the new Thread ID. Then notify the Worker with the Thread ID:

```bash
python3 scripts/fis_coordinator.py notify \
  --ticket-id TASK_xxx \
  --thread-id <new_thread_id>
```

Execute the generated `sessions_send` command to notify the Worker.

### Step 3: Worker Executes Task

```bash
# Check ticket
python3 scripts/fis_lifecycle_pro.py list

# Update status
python3 scripts/fis_lifecycle_pro.py status \
  --ticket-id TASK_xxx --status doing

# Optional: Spawn sub-agent for complex sub-tasks
python3 scripts/fis_worker_toolkit.py spawn \
  --parent-ticket TASK_xxx \
  --subtask "Analyze algorithm complexity"
```

Worker replies in the Forum Thread using the `discord` tool:

```json
{
  "action": "threadReply",
  "channelId": "<thread_id>",
  "content": "Task received. Starting execution."
}
```

### Step 4: Worker Reports Completion

```bash
# Generate completion report
python3 scripts/fis_worker_toolkit.py report \
  --parent-ticket TASK_xxx \
  --summary "Successfully implemented GPR filter" \
  --deliverables filter.py test_results.json
```

Execute the generated `sessions_send` command to notify CyberMao.

### Step 5: CyberMao Finalizes

```bash
# View report
python3 scripts/fis_coordinator.py report --ticket-id TASK_xxx

# Mark complete
python3 scripts/fis_lifecycle_pro.py complete --ticket-id TASK_xxx
```

Archive the Thread and report to User in #daily-chat.

---

## Architecture

```
User/Linn
    ↓
CyberMao (Main) - Architect, coordinator
    ↓ sessions_send + discord threadCreate
Worker (Engineer/Researcher/Writer) - Domain experts
    ↓ (optional) sessions_spawn mode="run"
SubAgent (temporary, background) - Complex sub-tasks
```

**Key Principles:**
1. **A2A via sessions_send** — Main calls Workers, Workers report back
2. **Ticket tracking** — All tasks have JSON tickets in `fis-hub/`
3. **Programmatic Thread creation** — CyberMao creates Forum Threads via `discord` tool's `threadCreate` action
4. **SubAgent background mode** — `sessions_spawn` with `mode="run"`, no new Thread

---

## Commands Reference

### fis_lifecycle_pro.py

```bash
# Create ticket
python3 scripts/fis_lifecycle_pro.py create \
  --agent engineer --task "Description" --channel-type coding

# Update status (todo/doing/done)
python3 scripts/fis_lifecycle_pro.py status \
  --ticket-id TASK_xxx --status doing --note "Progress update"

# Mark complete
python3 scripts/fis_lifecycle_pro.py complete --ticket-id TASK_xxx

# List active tickets
python3 scripts/fis_lifecycle_pro.py list

# Archive old tickets
python3 scripts/fis_lifecycle_pro.py archive
```

### fis_coordinator.py (CyberMao only)

```bash
# Delegate and generate templates
python3 scripts/fis_coordinator.py delegate \
  --agent researcher --task "GPR theory analysis" --forum theory

# Notify Worker after Thread is created
python3 scripts/fis_coordinator.py notify \
  --ticket-id TASK_xxx --thread-id <discord_thread_id>

# View detailed report
python3 scripts/fis_coordinator.py report --ticket-id TASK_xxx
```

### fis_worker_toolkit.py (Workers only)

```bash
# Spawn sub-agent (background, no Thread)
python3 scripts/fis_worker_toolkit.py spawn \
  --parent-ticket TASK_xxx --subtask "Complex sub-task description"

# Generate completion report
python3 scripts/fis_worker_toolkit.py report \
  --parent-ticket TASK_xxx \
  --summary "Completion summary" \
  --deliverables file1.py file2.json
```

---

## Channel Mapping

| Category | Forum Channel | Worker | Tool Flag |
|----------|--------------|--------|-----------|
| RESEARCH | 🔬-theory-derivation | @Researcher | `--forum theory` |
| RESEARCH | 📊-gpr-simulation | @Researcher | `--forum simulation` |
| DEVELOPMENT | 💻-coding | @Engineer | `--forum coding` |
| WRITING | 📝-drafts | @Writer | `--forum drafts` |

---

## Error Handling

**If ticket creation fails:**
- Check Python version: `python3 --version` (need 3.8+)
- Verify `fis-hub/` directory exists and is writable
- Check disk space

**If Thread creation fails:**
- Verify the bot has **Create Public Threads** permission in the target Forum channel
- Check that `channelId` points to a Forum channel (not a regular text channel)
- Confirm the bot is a member of the server with correct roles

**If A2A fails:**
- Verify `openclaw.json` has `agentToAgent.enabled: true`
- Confirm Worker agent ID is in `allow` list
- Check Worker session is active

**If sub-agent spawn fails:**
- Ensure `mode="run"` is used (not `mode="session"`)
- Verify task description is clear and specific

---

## Quality Standards

1. **One Task = One Ticket** — Never reuse ticket IDs
2. **Status Updates Required** — Workers must update status (TODO → DOING → DONE)
3. **Thread Per Task** — Each task gets its own Forum Thread (created via `threadCreate`)
4. **A2A Confirmation** — Always confirm receipt via sessions_send
5. **Archive After Complete** — Archive Thread after task completion

---

## Configuration

Required in `~/.openclaw/openclaw.json`:

```json
{
  "tools": {
    "agentToAgent": {
      "enabled": true,
      "allow": ["main", "researcher", "engineer", "writer"]
    }
  }
}
```

---

## Testing

### Quick A2A Test

```python
# Test connectivity
sessions_send(sessionKey="engineer", message="A2A test")
```

### Thread Creation Test

```json
{ "action": "threadCreate", "channelId": "<forum_channel_id>", "name": "FIS Test Thread" }
```

### Full Workflow Test

```bash
# 1. Create task
python3 scripts/fis_coordinator.py delegate \
  --agent researcher --task "Test task" --forum theory

# 2. Create Forum Thread via discord tool threadCreate

# 3. Notify Worker with Thread ID
python3 scripts/fis_coordinator.py notify \
  --ticket-id TASK_xxx --thread-id <thread_id>

# 4. Execute A2A command

# 5. Complete
python3 scripts/fis_lifecycle_pro.py complete --ticket-id TASK_xxx
```

---

*FIS 3.2 Pro | Multi-Agent Workflow Framework*

---

## 中文说明

# FIS Architecture 3.2 Pro

使用 JSON 票证和 Discord 论坛线程进行 **CyberMao (Main) → Worker** 协调的多代理工作流框架。

---

## 何时使用本技能

**在以下情况使用 FIS：**
- CyberMao (Main) 需要将复杂任务委派给专门的 Worker
- 任务需要领域专长（编码、研究、写作）
- 你需要跨多个会话跟踪任务状态
- 多步骤工作流需要代理之间的协调

**代理角色：**
| 角色 | 代理 ID | 专长 |
|------|----------|-----------|
| **Architect** | `main` | 协调、任务路由、用户沟通 |
| **Coding** | `engineer` | Python、gprMax、算法、数据分析 |
| **Research** | `researcher` | 理论、文献、仿真规划 |
| **Writing** | `writer` | 文档、LaTeX、可视化 |

---

## Discord Bot 权限（必需）

每个代理的 Discord bot **必须** 在 Discord 服务器中配置以下权限。没有它们，线程创建和消息发送将静默失败。

**必需的 Bot 权限：**
- **Send Messages** — 在频道和线程中回复
- **Send Messages in Threads** — 在论坛线程内发帖
- **Create Public Threads** — 以编程方式创建新的论坛帖子
- **Read Message History** — 读取线程上下文
- **Embed Links** — 在报告中发送富嵌入内容
- **Attach Files** — 上传交付物

**如何配置：**
1. 前往 Discord Server Settings → Roles
2. 对每个 bot 角色（CyberMao、Researcher、Engineer、Writer），启用上述权限
3. 确保每个论坛频道都为相关 bot 角色授予这些权限

**用以下方式验证：**
```json
{ "action": "threadCreate", "channelId": "<forum_channel_id>", "name": "Permission Test" }
```
如果 bot 缺少权限，`discord` 工具将返回错误。

---

## 工具配置

| 工具 | 用途 | 路径 |
|------|---------|------|
| `fis_lifecycle_pro.py` | 票证生命周期（创建/状态/完成/列出） | `scripts/fis_lifecycle_pro.py` |
| `fis_coordinator.py` | 生成委派模板（仅 CyberMao） | `scripts/fis_coordinator.py` |
| `fis_worker_toolkit.py` | 派生子代理、生成报告（仅 Worker） | `scripts/fis_worker_toolkit.py` |

**Python 环境：** 需要 Python 3.8+，仅使用标准库（无外部依赖）。

---

## 核心工作流

### 步骤 1：CyberMao 委派任务

```bash
# Generate ticket + Thread template + A2A command
python3 scripts/fis_coordinator.py delegate \
  --agent engineer \
  --task "Implement GPR signal filter" \
  --forum coding
```

**输出：**
- 票证 ID：`TASK_YYYYMMDD_XXX_AGENT`
- 线程模板内容
- 用于通知 Worker 的 `sessions_send` 命令

### 步骤 2：CyberMao 创建论坛线程

使用 `discord` 工具在相应的论坛频道中创建线程：

```json
{
  "action": "threadCreate",
  "channelId": "<forum_channel_id>",
  "name": "TASK_xxx: Implement GPR signal filter"
}
```

响应会返回新的线程 ID。然后用线程 ID 通知 Worker：

```bash
python3 scripts/fis_coordinator.py notify \
  --ticket-id TASK_xxx \
  --thread-id <new_thread_id>
```

执行生成的 `sessions_send` 命令以通知 Worker。

### 步骤 3：Worker 执行任务

```bash
# Check ticket
python3 scripts/fis_lifecycle_pro.py list

# Update status
python3 scripts/fis_lifecycle_pro.py status \
  --ticket-id TASK_xxx --status doing

# Optional: Spawn sub-agent for complex sub-tasks
python3 scripts/fis_worker_toolkit.py spawn \
  --parent-ticket TASK_xxx \
  --subtask "Analyze algorithm complexity"
```

Worker 使用 `discord` 工具在论坛线程中回复：

```json
{
  "action": "threadReply",
  "channelId": "<thread_id>",
  "content": "Task received. Starting execution."
}
```

### 步骤 4：Worker 报告完成

```bash
# Generate completion report
python3 scripts/fis_worker_toolkit.py report \
  --parent-ticket TASK_xxx \
  --summary "Successfully implemented GPR filter" \
  --deliverables filter.py test_results.json
```

执行生成的 `sessions_send` 命令以通知 CyberMao。

### 步骤 5：CyberMao 收尾

```bash
# View report
python3 scripts/fis_coordinator.py report --ticket-id TASK_xxx

# Mark complete
python3 scripts/fis_lifecycle_pro.py complete --ticket-id TASK_xxx
```

归档线程并在 #daily-chat 中向用户报告。

---

## 架构

```
User/Linn
    ↓
CyberMao (Main) - Architect, coordinator
    ↓ sessions_send + discord threadCreate
Worker (Engineer/Researcher/Writer) - Domain experts
    ↓ (optional) sessions_spawn mode="run"
SubAgent (temporary, background) - Complex sub-tasks
```

**关键原则：**
1. **通过 sessions_send 实现 A2A** — Main 调用 Worker，Worker 回报
2. **票证跟踪** — 所有任务在 `fis-hub/` 中都有 JSON 票证
3. **以编程方式创建线程** — CyberMao 通过 `discord` 工具的 `threadCreate` 操作创建论坛线程
4. **子代理后台模式** — 使用 `sessions_spawn` 配合 `mode="run"`，不创建新线程

---

## 命令参考

### fis_lifecycle_pro.py

```bash
# Create ticket
python3 scripts/fis_lifecycle_pro.py create \
  --agent engineer --task "Description" --channel-type coding

# Update status (todo/doing/done)
python3 scripts/fis_lifecycle_pro.py status \
  --ticket-id TASK_xxx --status doing --note "Progress update"

# Mark complete
python3 scripts/fis_lifecycle_pro.py complete --ticket-id TASK_xxx

# List active tickets
python3 scripts/fis_lifecycle_pro.py list

# Archive old tickets
python3 scripts/fis_lifecycle_pro.py archive
```

### fis_coordinator.py（仅 CyberMao）

```bash
# Delegate and generate templates
python3 scripts/fis_coordinator.py delegate \
  --agent researcher --task "GPR theory analysis" --forum theory

# Notify Worker after Thread is created
python3 scripts/fis_coordinator.py notify \
  --ticket-id TASK_xxx --thread-id <discord_thread_id>

# View detailed report
python3 scripts/fis_coordinator.py report --ticket-id TASK_xxx
```

### fis_worker_toolkit.py（仅 Worker）

```bash
# Spawn sub-agent (background, no Thread)
python3 scripts/fis_worker_toolkit.py spawn \
  --parent-ticket TASK_xxx --subtask "Complex sub-task description"

# Generate completion report
python3 scripts/fis_worker_toolkit.py report \
  --parent-ticket TASK_xxx \
  --summary "Completion summary" \
  --deliverables file1.py file2.json
```

---

## 频道映射

| 类别 | 论坛频道 | Worker | 工具标志 |
|----------|--------------|--------|-----------|
| RESEARCH | 🔬-theory-derivation | @Researcher | `--forum theory` |
| RESEARCH | 📊-gpr-simulation | @Researcher | `--forum simulation` |
| DEVELOPMENT | 💻-coding | @Engineer | `--forum coding` |
| WRITING | 📝-drafts | @Writer | `--forum drafts` |

---

## 错误处理

**如果票证创建失败：**
- 检查 Python 版本：`python3 --version`（需要 3.8+）
- 验证 `fis-hub/` 目录存在且可写
- 检查磁盘空间

**如果线程创建失败：**
- 验证 bot 在目标论坛频道中拥有 **Create Public Threads** 权限
- 检查 `channelId` 指向的是论坛频道（而非普通文本频道）
- 确认 bot 是服务器成员且具有正确的角色

**如果 A2A 失败：**
- 验证 `openclaw.json` 中 `agentToAgent.enabled: true`
- 确认 Worker 代理 ID 在 `allow` 列表中
- 检查 Worker 会话处于活动状态

**如果子代理派生失败：**
- 确保使用 `mode="run"`（而非 `mode="session"`）
- 验证任务描述清晰且具体

---

## 质量标准

1. **一个任务 = 一个票证** — 切勿复用票证 ID
2. **必须更新状态** — Worker 必须更新状态（TODO → DOING → DONE）
3. **每任务一个线程** — 每个任务获得自己的论坛线程（通过 `threadCreate` 创建）
4. **A2A 确认** — 始终通过 sessions_send 确认接收
5. **完成后归档** — 任务完成后归档线程

---

## 配置

`~/.openclaw/openclaw.json` 中必需：

```json
{
  "tools": {
    "agentToAgent": {
      "enabled": true,
      "allow": ["main", "researcher", "engineer", "writer"]
    }
  }
}
```

---

## 测试

### 快速 A2A 测试

```python
# Test connectivity
sessions_send(sessionKey="engineer", message="A2A test")
```

### 线程创建测试

```json
{ "action": "threadCreate", "channelId": "<forum_channel_id>", "name": "FIS Test Thread" }
```

### 完整工作流测试

```bash
# 1. Create task
python3 scripts/fis_coordinator.py delegate \
  --agent researcher --task "Test task" --forum theory

# 2. Create Forum Thread via discord tool threadCreate

# 3. Notify Worker with Thread ID
python3 scripts/fis_coordinator.py notify \
  --ticket-id TASK_xxx --thread-id <thread_id>

# 4. Execute A2A command

# 5. Complete
python3 scripts/fis_lifecycle_pro.py complete --ticket-id TASK_xxx
```

---

*FIS 3.2 Pro | Multi-Agent Workflow Framework*
