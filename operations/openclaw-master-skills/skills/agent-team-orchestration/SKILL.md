---
name: agent-team-orchestration
description: "编排具有明确角色、任务生命周期、交接协议和评审工作流的多 agent 团队。在以下场景使用：(1) 搭建由 2 个及以上具备不同专长的 agent 组成的团队，(2) 定义任务路由与生命周期（inbox → spec → build → review → done），(3) 在 agent 之间创建交接协议，(4) 建立评审与质量门，(5) 管理 agent 之间的异步通信与产物共享。"
description_en: "Orchestrate multi-agent teams with explicit roles, task lifecycles, handoff protocols, and review workflows. Use when: (1) setting up a team of 2+ agents with different specialties, (2) defining task routing and lifecycle (inbox → spec → build → review → done), (3) creating handoff protocols between agents, (4) establishing review and quality gates, (5) managing asynchronous communication and artifact sharing between agents."
description_ar: "نسّق فرقًا متعددة الوكلاء بأدوار واضحة ودورة حياة المهام وبروتوكولات التسليم وسير عمل المراجعة. استخدمه في: (1) بناء فريق من وكيلين أو أكثر بخبرات مختلفة، (2) تعريف توجيه المهام ودورة حياتها (inbox → spec → build → review → done)، (3) إنشاء بروتوكولات تسليم بين الوكلاء، (4) إنشاء بوابات مراجعة وجودة، (5) إدارة التواصل غير المتزامن ومشاركة المخرجات بين الوكلاء."
description_ms: "Orkestrasi pasukan berbilang agen dengan peranan jelas, kitaran hayat tugas, protokol penyerahan dan aliran kerja semakan. Digunakan untuk: (1) membina pasukan 2 atau lebih agen dengan kepakaran berbeza, (2) mentakrifkan penghalaan dan kitaran hayat tugas (inbox → spec → build → review → done), (3) mencipta protokol penyerahan antara agen, (4) mewujudkan semakan dan gerbang kualiti, (5) mengurus komunikasi tak segerak dan perkongsian artifak antara agen."
description_vi: "Điều phối các nhóm đa tác nhân với vai trò rõ ràng, vòng đời nhiệm vụ, giao thức bàn giao và quy trình đánh giá. Dùng khi: (1) lập nhóm từ 2 tác nhân trở lên với chuyên môn khác nhau, (2) định nghĩa định tuyến nhiệm vụ và vòng đời (inbox → spec → build → review → done), (3) tạo giao thức bàn giao giữa các tác nhân, (4) thiết lập đánh giá và cổng chất lượng, (5) quản lý giao tiếp bất đồng bộ và chia sẻ sản phẩm giữa các tác nhân."
---

# Agent Team Orchestration

Production playbook for running multi-agent teams with clear roles, structured task flow, and quality gates.

## Quick Start: Minimal 2-Agent Team

A builder and a reviewer. The simplest useful team.

### 1. Define Roles

```
Orchestrator (you) — Route tasks, track state, report results
Builder agent     — Execute work, produce artifacts
```

### 2. Spawn a Task

```
1. Create task record (file, DB, or task board)
2. Spawn builder with:
   - Task ID and description
   - Output path for artifacts
   - Handoff instructions (what to produce, where to put it)
3. On completion: review artifacts, mark done, report
```

### 3. Add a Reviewer

```
Builder produces artifact → Reviewer checks it → Orchestrator ships or returns
```

That's the core loop. Everything below scales this pattern.

## Core Concepts

### Roles

Every agent has one primary role. Overlap causes confusion.

| Role | Purpose | Model guidance |
|------|---------|---------------|
| **Orchestrator** | Route work, track state, make priority calls | High-reasoning model (handles judgment) |
| **Builder** | Produce artifacts — code, docs, configs | Can use cost-effective models for mechanical work |
| **Reviewer** | Verify quality, push back on gaps | High-reasoning model (catches what builders miss) |
| **Ops** | Cron jobs, standups, health checks, dispatching | Cheapest model that's reliable |

→ *Read [references/team-setup.md](references/team-setup.md) when defining a new team or adding agents.*

### Task States

Every task moves through a defined lifecycle:

```
Inbox → Assigned → In Progress → Review → Done | Failed
```

**Rules:**
- Orchestrator owns state transitions — don't rely on agents to update their own status
- Every transition gets a comment (who, what, why)
- Failed is a valid end state — capture why and move on

→ *Read [references/task-lifecycle.md](references/task-lifecycle.md) when designing task flows or debugging stuck tasks.*

### Handoffs

When work passes between agents, the handoff message includes:

1. **What was done** — summary of changes/output
2. **Where artifacts are** — exact file paths
3. **How to verify** — test commands or acceptance criteria
4. **Known issues** — anything incomplete or risky
5. **What's next** — clear next action for the receiving agent

Bad handoff: *"Done, check the files."*
Good handoff: *"Built auth module at `/shared/artifacts/auth/`. Run `npm test auth` to verify. Known issue: rate limiting not implemented yet. Next: reviewer checks error handling edge cases."*

### Reviews

Cross-role reviews prevent quality drift:

- **Builders review specs** — "Is this feasible? What's missing?"
- **Reviewers check builds** — "Does this match the spec? Edge cases?"
- **Orchestrator reviews priorities** — "Is this the right work right now?"

Skip the review step and quality degrades within 3-5 tasks. Every time.

→ *Read [references/communication.md](references/communication.md) when setting up agent communication channels.*
→ *Read [references/patterns.md](references/patterns.md) for proven multi-step workflows.*

## Reference Files

| File | Read when... |
|------|-------------|
| [team-setup.md](references/team-setup.md) | Defining agents, roles, models, workspaces |
| [task-lifecycle.md](references/task-lifecycle.md) | Designing task states, transitions, comments |
| [communication.md](references/communication.md) | Setting up async/sync communication, artifact paths |
| [patterns.md](references/patterns.md) | Implementing specific workflows (spec→build→test, parallel research, escalation) |

## Common Pitfalls

### Spawning without clear artifact output paths
Agent produces great work, but you can't find it. Always specify the exact output path in the spawn prompt. Use a shared artifacts directory with predictable structure.

### No review step = quality drift
"It's a small change, skip review." Do this three times and you have compounding errors. Every artifact gets at least one set of eyes that didn't produce it.

### Agents not commenting on task progress
Silent agents create coordination blind spots. Require comments at: start, blocker, handoff, completion. If an agent goes silent, assume it's stuck.

### Not verifying agent capabilities before assigning
Assigning browser-based testing to an agent without browser access. Assigning image work to a text-only model. Check capabilities before routing.

### Orchestrator doing execution work
The orchestrator routes and tracks — it doesn't build. The moment you start "just quickly doing this one thing," you've lost oversight of the rest of the team.

## When NOT to Use This Skill

- **Single-agent setups** — Just follow standard AGENTS.md conventions. Team orchestration adds overhead that solo agents don't need.
- **One-off task delegation** — Use `sessions_spawn` directly. This skill is for sustained workflows with multiple handoffs.
- **Simple question routing** — If you're just forwarding a question to a specialist, that's a message, not a workflow.

This skill is for **sustained team workflows** — recurring collaboration patterns where agents depend on each other's output over multiple tasks.

---

## 中文说明

# Agent 团队编排

用于运行多 agent 团队的生产级操作手册，团队具有清晰的角色、结构化的任务流程和质量门。

## 快速上手：最小化的 2-agent 团队

一个构建者和一个评审者。这是最简单且有用的团队。

### 1. 定义角色

```
Orchestrator (you) — Route tasks, track state, report results
Builder agent     — Execute work, produce artifacts
```

### 2. 派生任务

```
1. Create task record (file, DB, or task board)
2. Spawn builder with:
   - Task ID and description
   - Output path for artifacts
   - Handoff instructions (what to produce, where to put it)
3. On completion: review artifacts, mark done, report
```

### 3. 加入一个评审者

```
Builder produces artifact → Reviewer checks it → Orchestrator ships or returns
```

这就是核心循环。下面的一切都是对这一模式的扩展。

## 核心概念

### 角色

每个 agent 都有一个主要角色。角色重叠会造成混乱。

| 角色 | 用途 | 模型建议 |
|------|---------|---------------|
| **Orchestrator** | 路由工作、跟踪状态、做优先级决策 | 高推理能力模型（处理判断） |
| **Builder** | 产出产物——代码、文档、配置 | 机械性工作可使用高性价比模型 |
| **Reviewer** | 验证质量、对缺口提出质疑 | 高推理能力模型（捕捉构建者遗漏之处） |
| **Ops** | 定时任务、站会、健康检查、调度 | 最便宜且可靠的模型 |

→ *在定义新团队或添加 agent 时阅读 [references/team-setup.md](references/team-setup.md)。*

### 任务状态

每个任务都会经历一个既定的生命周期：

```
Inbox → Assigned → In Progress → Review → Done | Failed
```

**规则：**
- Orchestrator 拥有状态转换权——不要依赖 agent 自行更新其状态
- 每次转换都附带一条注释（谁、做了什么、为什么）
- Failed 是有效的终止状态——记录原因然后继续

→ *在设计任务流程或调试卡住的任务时阅读 [references/task-lifecycle.md](references/task-lifecycle.md)。*

### 交接

当工作在 agent 之间传递时，交接消息应包含：

1. **做了什么** —— 变更/产出的摘要
2. **产物在哪里** —— 确切的文件路径
3. **如何验证** —— 测试命令或验收标准
4. **已知问题** —— 任何未完成或有风险之处
5. **接下来做什么** —— 给接收方 agent 的明确下一步行动

糟糕的交接：*"Done, check the files."*
良好的交接：*"Built auth module at `/shared/artifacts/auth/`. Run `npm test auth` to verify. Known issue: rate limiting not implemented yet. Next: reviewer checks error handling edge cases."*

### 评审

跨角色评审可防止质量漂移：

- **构建者评审规格** —— "这可行吗？缺了什么？"
- **评审者检查构建** —— "这是否符合规格？边界情况呢？"
- **Orchestrator 评审优先级** —— "现在做这件事对吗？"

跳过评审步骤，质量会在 3-5 个任务内下降。每次都是如此。

→ *在搭建 agent 通信渠道时阅读 [references/communication.md](references/communication.md)。*
→ *查看 [references/patterns.md](references/patterns.md) 获取经过验证的多步骤工作流。*

## 参考文件

| 文件 | 何时阅读…… |
|------|-------------|
| [team-setup.md](references/team-setup.md) | 定义 agent、角色、模型、工作区 |
| [task-lifecycle.md](references/task-lifecycle.md) | 设计任务状态、转换、注释 |
| [communication.md](references/communication.md) | 搭建异步/同步通信、产物路径 |
| [patterns.md](references/patterns.md) | 实现特定工作流（spec→build→test、并行研究、升级） |

## 常见陷阱

### 派生任务时未指定明确的产物输出路径
agent 产出了很棒的成果，但你找不到它。务必在派生提示中指定确切的输出路径。使用结构可预测的共享产物目录。

### 没有评审步骤 = 质量漂移
"这是个小改动，跳过评审。"这样做三次，你就会得到不断累积的错误。每个产物都至少要经过一双非产出者的眼睛审视。

### agent 不对任务进度发表注释
沉默的 agent 会造成协调盲点。要求在以下节点发表注释：开始、阻塞、交接、完成。如果某个 agent 沉默了，就假设它卡住了。

### 分配任务前未核实 agent 能力
把基于浏览器的测试分配给没有浏览器访问权的 agent。把图像工作分配给纯文本模型。路由之前先检查能力。

### Orchestrator 亲自做执行工作
Orchestrator 负责路由和跟踪——它不做构建。一旦你开始"就快速做一下这一件小事"，你就失去了对团队其余部分的监督。

## 何时不应使用本技能

- **单 agent 配置** —— 只需遵循标准的 AGENTS.md 约定。团队编排带来的额外开销是单 agent 不需要的。
- **一次性任务委派** —— 直接使用 `sessions_spawn`。本技能适用于具有多次交接的持续性工作流。
- **简单的问题路由** —— 如果你只是把一个问题转发给某位专家，那是一条消息，而非一个工作流。

本技能适用于**持续性的团队工作流**——agent 在多个任务中依赖彼此产出的循环协作模式。
