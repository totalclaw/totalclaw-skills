# 🚀 Agent Autonomy Kit

[![GitHub](https://img.shields.io/badge/GitHub-reflectt-blue?logo=github)](https://github.com/reflectt/agent-autonomy-kit)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Part of Team Reflectt](https://img.shields.io/badge/Team-Reflectt-purple)](https://github.com/reflectt)

**Stop waiting for prompts. Keep working.**

Most AI agents sit idle between human messages. This kit turns your agent into a self-directed worker that continuously makes progress on meaningful tasks.

---

## The Problem

Agents waste tokens by waiting:
- Heartbeats check "anything need attention?" and reply `HEARTBEAT_OK`
- Team members sit idle until spawned
- Work stops when the human stops prompting
- Subscription limits (tokens/hour, tokens/day) go unused

## The Solution

A proactive work system:
1. **Task Queue** — Always have work ready to pull
2. **Proactive Heartbeat** — Do work, don't just check for work
3. **Team Coordination** — Agents communicate and hand off tasks
4. **Continuous Operation** — Work until limits hit, then sleep

---

## Core Concepts

### 1. The Task Queue

Instead of waiting for prompts, agents pull from a persistent task queue.

**Location:** `tasks/QUEUE.md` (or GitHub Projects)

```markdown
# Task Queue

## Ready (can be picked up)
- [ ] Research competitor X pricing
- [ ] Write blog post draft on memory systems
- [ ] Review and improve procedure docs

## In Progress
- [ ] @kai: Building autonomy skill
- [ ] @rhythm: Updating process docs

## Blocked
- [ ] Deploy to production (needs: Ryan's approval)

## Done Today
- [x] Memory system shipped
- [x] Team spawning documented
```

**Rules:**
- Any agent can pick up a "Ready" task
- Mark yourself when you start: `@agentname: task`
- Move to Done when complete
- Add new tasks as you discover them

### 2. Proactive Heartbeat

Transform heartbeat from "check for alerts" to "do meaningful work."

**HEARTBEAT.md template:**

```markdown
# Heartbeat Routine

## 1. Check for urgent items (30 seconds)
- Unread messages from human?
- Blocked tasks needing escalation?
- System health issues?

If urgent: handle immediately.
If not: continue to work mode.

## 2. Work Mode (use remaining time)

Pull from task queue:
1. Check `tasks/QUEUE.md` for Ready items
2. Pick the highest-priority task you can do
3. Do meaningful work on it
4. Update status when done or blocked

## 3. Before finishing
- Log what you did to daily memory
- Update task queue
- If task incomplete, note progress for next heartbeat
```

### 3. Team Coordination

Agents communicate through Discord (or configured channel):
- Progress updates
- Handoffs ("@rhythm this is ready for review")
- Blockers ("stuck on X, need help")
- Discoveries ("found interesting thing, adding to queue")

### 4. Token Budget Awareness

Know your limits, use them wisely:

```markdown
## Token Strategy

**Daily budget:** ~X tokens (Claude Max)
**Heartbeat cost:** ~2-5k tokens per run
**Runs available:** ~Y per day

**Priority:**
1. Human requests (always first)
2. Urgent tasks (time-sensitive)
3. High-impact tasks (move needles)
4. Maintenance tasks (improvements)

When approaching limits:
- Wrap up current task
- Write detailed handoff notes
- Sleep until reset
```

---

## Installation

### Git Clone (Recommended)
```bash
# Clone into your skills folder
git clone https://github.com/reflectt/agent-autonomy-kit.git skills/agent-autonomy-kit
```

Then follow the setup steps below.

---

## Setup

### 1. Create the task queue

```bash
mkdir -p tasks
cat > tasks/QUEUE.md << 'EOF'
# Task Queue

## Ready
<!-- Add tasks here that any agent can pick up -->

## In Progress
<!-- Tasks currently being worked on -->

## Blocked
<!-- Tasks waiting on something -->

## Done Today
<!-- Completed tasks (clear daily) -->
EOF
```

### 2. Update HEARTBEAT.md

Replace passive checking with proactive work:

```markdown
# Heartbeat Routine

## Quick Checks (if urgent, handle immediately)
- [ ] Human messages waiting?
- [ ] Critical blockers?

## Work Mode
1. Read `tasks/QUEUE.md`
2. Pick highest-priority Ready task
3. Do the work
4. Update queue and daily memory
5. If time remains, pick another task

## End of Heartbeat
- Log progress to `memory/YYYY-MM-DD.md`
- Post update to team channel if significant
```

### 3. Configure continuous operation

Set heartbeat to run frequently:

```json5
{
  agents: {
    defaults: {
      heartbeat: {
        every: "15m",  // More frequent = more work done
        target: "last",
        activeHours: { start: "06:00", end: "23:00" }
      }
    }
  }
}
```

### 4. Set up team channel (optional)

Configure Discord/Slack for team communication:

```json5
{
  channels: {
    discord: {
      // ... existing config ...
      groups: {
        "team-reflectt": {
          policy: "allow",
          channels: ["team-chat-channel-id"]
        }
      }
    }
  }
}
```

---

## Workflow Example

### Morning (6:00 AM)
1. Heartbeat fires
2. Agent checks: no urgent human messages
3. Agent reads task queue: "Research competitor X pricing"
4. Agent does the research, writes findings
5. Agent updates queue: moves task to Done, adds follow-up tasks discovered
6. Agent posts to team channel: "Competitor research done, see tasks/competitor-analysis.md"

### Throughout the Day
- Heartbeat fires every 15-30 minutes
- Each time: check for urgent → do work → update queue → log progress
- Human messages always get priority
- Team coordinates via channel

### Evening (11:00 PM)
- Last heartbeat of active hours
- Agent wraps up current task
- Writes detailed notes for tomorrow
- Goes dormant until morning

---

## Anti-Patterns

❌ **Passive heartbeats** — "HEARTBEAT_OK" wastes the opportunity to work
❌ **No task queue** — Agents don't know what to work on
❌ **Solo operation** — No coordination means duplicated effort
❌ **Ignoring limits** — Getting rate-limited mid-task loses context
❌ **No handoff notes** — Next session starts from scratch

---

## Metrics to Track

In `memory/metrics.md`:

```markdown
# Autonomy Metrics

## This Week
- Tasks completed: X
- Heartbeats used productively: Y%
- Token utilization: Z%
- Human interventions needed: N

## Patterns
- Most productive hours: morning
- Common blockers: waiting for human approval
- Tasks that work well async: research, writing, code review
```

---

## Related Kits

This kit works best with its companions:

### [Agent Memory Kit](https://github.com/reflectt/agent-memory-kit)
**Required foundation.** Provides the memory system this kit builds on:
- Task progress logged to daily memory (episodic)
- Procedures for common tasks (procedural)
- Learnings added to MEMORY.md (semantic)
- Failures tracked in feedback.md (feedback loops)

### [Agent Team Kit](https://github.com/reflectt/agent-team-kit)
**For multi-agent setups.** Coordinates autonomous agents working together:
- Role-based work distribution
- Self-service task queues
- Team communication patterns

---

## Origin

Created by Team Reflectt after realizing their Claude Max subscription tokens were going unused. The agent would complete a task and wait for the next prompt, leaving hours of potential work on the table.

Now the team works continuously, coordinating via Discord, pulling from a shared task queue, and only sleeping when the token limits are reached.

---

## Cron Jobs for Autonomy

Set up automated reporting and work triggers:

### Daily Progress Report (10 PM)
```bash
openclaw cron add \
  --name "Daily Progress Report" \
  --cron "0 22 * * *" \
  --tz "America/Vancouver" \
  --session isolated \
  --message "Generate daily progress report. Read tasks/QUEUE.md for completed tasks. Summarize: completed, in progress, blockers, tomorrow's plan."
```

### Morning Kickoff (7 AM)
```bash
openclaw cron add \
  --name "Morning Kickoff" \
  --cron "0 7 * * *" \
  --tz "America/Vancouver" \
  --session main \
  --system-event "Morning kickoff: Review task queue, pick top priorities, spawn team members for parallel work." \
  --wake now
```

### Overnight Work Check (3 AM)
```bash
openclaw cron add \
  --name "Overnight Work" \
  --cron "0 3 * * *" \
  --tz "America/Vancouver" \
  --session isolated \
  --message "Overnight work session. Pull tasks from queue that don't need human input. Do research, writing, or analysis. Log progress."
```

These run automatically — no human prompt needed.

---

*Idle agents are wasted agents. Keep working.*

---

## 中文说明

# 🚀 Agent Autonomy Kit（代理自主工具包）

[![GitHub](https://img.shields.io/badge/GitHub-reflectt-blue?logo=github)](https://github.com/reflectt/agent-autonomy-kit)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Part of Team Reflectt](https://img.shields.io/badge/Team-Reflectt-purple)](https://github.com/reflectt)

**别再等提示词了。继续工作。**

大多数 AI 代理在两条人类消息之间处于空闲。这个工具包把你的代理变成一个自我驱动的工作者，持续在有意义的任务上取得进展。

---

## 问题

代理因等待而浪费 token：
- 心跳（Heartbeat）检查"有什么需要关注的吗？"然后回复 `HEARTBEAT_OK`
- 团队成员在被唤起之前一直闲着
- 人类停止提示，工作就停下
- 订阅额度（token/小时、token/天）未被用完

## 解决方案

一套主动工作系统：
1. **任务队列** — 始终有现成的工作可拉取
2. **主动心跳** — 去做工作，而不只是检查有没有工作
3. **团队协调** — 代理之间沟通并交接任务
4. **持续运行** — 一直工作到触及额度上限，然后休眠

---

## 核心概念

### 1. 任务队列

代理不再等待提示词，而是从一个持久化的任务队列中拉取任务。

**位置：** `tasks/QUEUE.md`（或 GitHub Projects）

```markdown
# Task Queue

## Ready (can be picked up)
- [ ] Research competitor X pricing
- [ ] Write blog post draft on memory systems
- [ ] Review and improve procedure docs

## In Progress
- [ ] @kai: Building autonomy skill
- [ ] @rhythm: Updating process docs

## Blocked
- [ ] Deploy to production (needs: Ryan's approval)

## Done Today
- [x] Memory system shipped
- [x] Team spawning documented
```

**规则：**
- 任何代理都可以领取一个"Ready"任务
- 开始时把自己标记上：`@agentname: task`
- 完成后移到 Done
- 在过程中发现新任务就添加进去

### 2. 主动心跳

把心跳从"检查告警"转变为"做有意义的工作"。

**HEARTBEAT.md 模板：**

```markdown
# Heartbeat Routine

## 1. Check for urgent items (30 seconds)
- Unread messages from human?
- Blocked tasks needing escalation?
- System health issues?

If urgent: handle immediately.
If not: continue to work mode.

## 2. Work Mode (use remaining time)

Pull from task queue:
1. Check `tasks/QUEUE.md` for Ready items
2. Pick the highest-priority task you can do
3. Do meaningful work on it
4. Update status when done or blocked

## 3. Before finishing
- Log what you did to daily memory
- Update task queue
- If task incomplete, note progress for next heartbeat
```

### 3. 团队协调

代理通过 Discord（或所配置的频道）进行沟通：
- 进度更新
- 交接（"@rhythm this is ready for review"）
- 阻塞项（"stuck on X, need help"）
- 发现（"found interesting thing, adding to queue"）

### 4. Token 预算意识

了解你的额度，明智地使用：

```markdown
## Token Strategy

**Daily budget:** ~X tokens (Claude Max)
**Heartbeat cost:** ~2-5k tokens per run
**Runs available:** ~Y per day

**Priority:**
1. Human requests (always first)
2. Urgent tasks (time-sensitive)
3. High-impact tasks (move needles)
4. Maintenance tasks (improvements)

When approaching limits:
- Wrap up current task
- Write detailed handoff notes
- Sleep until reset
```

---

## 安装

### Git 克隆（推荐）
```bash
# Clone into your skills folder
git clone https://github.com/reflectt/agent-autonomy-kit.git skills/agent-autonomy-kit
```

然后按照下面的搭建步骤操作。

---

## 搭建

### 1. 创建任务队列

```bash
mkdir -p tasks
cat > tasks/QUEUE.md << 'EOF'
# Task Queue

## Ready
<!-- Add tasks here that any agent can pick up -->

## In Progress
<!-- Tasks currently being worked on -->

## Blocked
<!-- Tasks waiting on something -->

## Done Today
<!-- Completed tasks (clear daily) -->
EOF
```

### 2. 更新 HEARTBEAT.md

用主动工作取代被动检查：

```markdown
# Heartbeat Routine

## Quick Checks (if urgent, handle immediately)
- [ ] Human messages waiting?
- [ ] Critical blockers?

## Work Mode
1. Read `tasks/QUEUE.md`
2. Pick highest-priority Ready task
3. Do the work
4. Update queue and daily memory
5. If time remains, pick another task

## End of Heartbeat
- Log progress to `memory/YYYY-MM-DD.md`
- Post update to team channel if significant
```

### 3. 配置持续运行

将心跳设置为频繁运行：

```json5
{
  agents: {
    defaults: {
      heartbeat: {
        every: "15m",  // More frequent = more work done
        target: "last",
        activeHours: { start: "06:00", end: "23:00" }
      }
    }
  }
}
```

### 4. 设置团队频道（可选）

配置 Discord/Slack 用于团队沟通：

```json5
{
  channels: {
    discord: {
      // ... existing config ...
      groups: {
        "team-reflectt": {
          policy: "allow",
          channels: ["team-chat-channel-id"]
        }
      }
    }
  }
}
```

---

## 工作流示例

### 早晨（6:00 AM）
1. 心跳触发
2. 代理检查：没有紧急的人类消息
3. 代理读取任务队列："Research competitor X pricing"
4. 代理做调研，写下发现
5. 代理更新队列：把任务移到 Done，添加发现的后续任务
6. 代理向团队频道发帖："Competitor research done, see tasks/competitor-analysis.md"

### 全天
- 心跳每 15-30 分钟触发一次
- 每次都：检查紧急项 → 做工作 → 更新队列 → 记录进度
- 人类消息总是获得优先
- 团队通过频道协调

### 傍晚（11:00 PM）
- 活跃时段的最后一次心跳
- 代理收尾当前任务
- 为明天写下详细笔记
- 进入休眠直到早晨

---

## 反模式

❌ **被动心跳** — "HEARTBEAT_OK"白白浪费了工作的机会
❌ **没有任务队列** — 代理不知道该做什么
❌ **单兵作战** — 没有协调意味着重复劳动
❌ **无视额度** — 任务中途被限流会丢失上下文
❌ **没有交接笔记** — 下一个会话从零开始

---

## 需要跟踪的指标

在 `memory/metrics.md` 中：

```markdown
# Autonomy Metrics

## This Week
- Tasks completed: X
- Heartbeats used productively: Y%
- Token utilization: Z%
- Human interventions needed: N

## Patterns
- Most productive hours: morning
- Common blockers: waiting for human approval
- Tasks that work well async: research, writing, code review
```

---

## 相关工具包

本工具包与它的配套组件搭配使用效果最佳：

### [Agent Memory Kit](https://github.com/reflectt/agent-memory-kit)
**必备基础。** 提供本工具包所依赖的记忆系统：
- 任务进度记录到每日记忆（情景记忆）
- 常见任务的流程（程序性记忆）
- 经验教训添加到 MEMORY.md（语义记忆）
- 失败记录在 feedback.md 中（反馈回路）

### [Agent Team Kit](https://github.com/reflectt/agent-team-kit)
**用于多代理配置。** 协调协同工作的自主代理：
- 基于角色的工作分配
- 自助式任务队列
- 团队沟通模式

---

## 起源

由 Team Reflectt 创建，起因是他们意识到自己的 Claude Max 订阅 token 没被用上。代理完成一个任务后就会等待下一条提示词，让数小时的潜在工作白白溜走。

如今该团队持续工作，通过 Discord 协调，从共享任务队列中拉取任务，只有在触及 token 额度上限时才休眠。

---

## 用于自主运行的 Cron 任务

设置自动化报告和工作触发器：

### 每日进度报告（晚 10 点）
```bash
openclaw cron add \
  --name "Daily Progress Report" \
  --cron "0 22 * * *" \
  --tz "America/Vancouver" \
  --session isolated \
  --message "Generate daily progress report. Read tasks/QUEUE.md for completed tasks. Summarize: completed, in progress, blockers, tomorrow's plan."
```

### 晨间启动（早 7 点）
```bash
openclaw cron add \
  --name "Morning Kickoff" \
  --cron "0 7 * * *" \
  --tz "America/Vancouver" \
  --session main \
  --system-event "Morning kickoff: Review task queue, pick top priorities, spawn team members for parallel work." \
  --wake now
```

### 夜间工作检查（凌晨 3 点）
```bash
openclaw cron add \
  --name "Overnight Work" \
  --cron "0 3 * * *" \
  --tz "America/Vancouver" \
  --session isolated \
  --message "Overnight work session. Pull tasks from queue that don't need human input. Do research, writing, or analysis. Log progress."
```

这些会自动运行 — 无需人类提示。

---

*空闲的代理就是被浪费的代理。继续工作。*
