---
name: agent-team-builder
description: |
  指导用户在 OpenClaw 上构建自定义多代理团队 — 从角色设计开始
  工作区文件、路由绑定、通道配置和协作规则。
  每当用户提到建立人工智能团队、多代理设置、
  多代理协作、代理角色、OpenClaw 团队配置或想要
  创建多个协同工作的代理。当用户说类似的话时也会触发
  “设置我的代理”、“创建代理团队”、“配置多代理”、“我想要多个代理”
  人工智能助手一起工作”，或参考团队协调、代理路由、
  代理之间的通信，或 OpenClaw 中的工作区隔离。
description_en: >-
  Guide users to build a custom multi-agent team on OpenClaw — starting from role design, workspace files, routing bindings, channel configuration, and collaboration rules. Use whenever the user mentions building an AI team, multi-agent setup, multi-agent collaboration, agent roles, OpenClaw team configuration, or wants to create multiple agents working together. Also triggers when the user says things like "set up my agents", "create an agent team", "configure multi-agent", "I want multiple agents working together", or references team coordination, agent routing, communication between agents, or workspace isolation in OpenClaw.
description_ar: >-
  وجّه المستخدم لبناء فريق متعدد الوكلاء مخصص على OpenClaw — بدءًا من تصميم الأدوار وملفات مساحة العمل وربط التوجيه وتكوين القنوات وقواعد التعاون. يُشغَّل كلما ذكر المستخدم بناء فريق ذكاء اصطناعي، أو إعداد متعدد الوكلاء، أو تعاون متعدد الوكلاء، أو أدوار الوكلاء، أو تكوين فريق OpenClaw، أو أراد إنشاء عدة وكلاء يعملون معًا. يُشغَّل أيضًا عندما يقول المستخدم عبارات مثل "أعدّ وكيلي"، "أنشئ فريق وكلاء"، "كوّن متعدد الوكلاء"، "أريد عدة وكلاء"، "مساعدو ذكاء اصطناعي يعملون معًا"، أو يشير إلى تنسيق الفريق، أو توجيه الوكلاء، أو التواصل بين الوكلاء، أو عزل مساحة العمل في OpenClaw.
description_ms: >-
  Bimbing pengguna membina pasukan berbilang ejen tersuai pada OpenClaw — bermula dengan reka bentuk Peranan, fail Ruang Kerja, pengikatan penghalaan, konfigurasi saluran dan peraturan kerjasama. Picu setiap kali pengguna menyebut membina pasukan AI, Tetapan berbilang ejen, kerjasama berbilang ejen, Peranan ejen, konfigurasi pasukan OpenClaw atau ingin mencipta berbilang ejen yang bekerjasama. Juga picu apabila pengguna berkata perkara seperti "Tetapan ejen saya", "cipta pasukan ejen", "konfigurasikan berbilang ejen", "saya mahu berbilang ejen" bekerjasama sebagai pembantu AI, atau merujuk kepada penyelarasan pasukan, penghalaan ejen, komunikasi antara ejen, atau pengasingan Ruang Kerja dalam OpenClaw.
description_vi: >-
  Hướng dẫn người dùng xây dựng nhóm đa đại lý tùy chỉnh trên OpenClaw — bắt đầu từ thiết kế Vai trò tệp Không gian làm việc, liên kết định tuyến, cấu hình kênh và quy tắc cộng tác. Sử dụng mỗi khi người dùng nhắc đến việc lập nhóm AI, Cài đặt đa đại lý, cộng tác đa đại lý, Vai trò đại lý, cấu hình nhóm OpenClaw hoặc muốn tạo nhiều đại lý cùng làm việc. Cũng kích hoạt khi người dùng nói những câu như "Cài đặt đại lý của tôi", "tạo nhóm đại lý", "cấu hình đa đại lý", "tôi muốn nhiều đại lý" trợ lý AI cùng làm việc, hoặc tham chiếu phối hợp nhóm, định tuyến đại lý, giao tiếp giữa các đại lý, hoặc cách ly Không gian làm việc trong OpenClaw.

---

# Agent Team Builder for OpenClaw

Build a custom multi-agent collaboration team on OpenClaw — step by step, with correct
architecture, workspace files, routing config, and collaboration rules.

> **Important**: This skill is based on verified OpenClaw documentation (docs.openclaw.ai)
> and the official GitHub repo (github.com/openclaw/openclaw). All configuration patterns,
> file names, and architecture decisions reflect the actual OpenClaw system as of early 2026.

---

## How This Skill Works

This is an interactive, guided workflow. You walk the user through 8 phases:

1. **Team Design** — Define roles, responsibilities, and collaboration model
2. **Architecture Planning** — Single Gateway + multi-agent + channel strategy
3. **Agent & Workspace Setup** — Create agents, workspace files, identity
4. **Routing & Bindings** — Wire messages to the right agent
5. **Collaboration Rules** — Group chat strategy, mention gates, ping-pong limits
6. **Agent-to-Agent Communication** — sessions_send, sessions_spawn, allowlists
7. **Team Shared Memory** — Cross-agent knowledge sharing mechanism
8. **Memory, Operations & Delivery** — Per-agent memory, heartbeat, cost control, final config

At each phase, ask the user questions, validate their choices, then generate the
corresponding configuration and workspace files.

---

## Phase 1: Team Design

### Goal
Help the user define their agent team composition.

### Questions to Ask

1. **What is your primary use case?**
   - Personal productivity (schedule, research, writing)
   - Software development (code, review, deploy)
   - Content creation (writing, editing, publishing)
   - Business operations (strategy, analysis, execution)
   - Custom / mixed

2. **How many agents do you want?** (recommend 2–5 to start; more adds complexity)

3. **For each agent, define:**
   - `id`: short lowercase identifier (e.g., `planner`, `coder`, `writer`)
   - `name`: display name (e.g., "🧠 Planner")
   - `role`: one-sentence description of what this agent does
   - `mode`: Does it lead (orchestrator) or follow (specialist)?

4. **Do you want an orchestrator agent?**
   - An orchestrator monitors all group messages and dispatches to specialists
   - Specialists only respond when explicitly @-mentioned
   - This is the recommended pattern for 3+ agents

### Guidance

**Recommended team templates** (user can customize):

**Dev Team (4 agents)**:
- `planner` — Task decomposition, prioritization, project tracking
- `coder` — Code implementation, debugging, technical execution
- `reviewer` — Code review, quality assurance, testing
- `writer` — Documentation, commit messages, technical writing

**Content Team (3 agents)**:
- `strategist` — Content strategy, audience analysis, topic planning
- `creator` — Writing, editing, creative output
- `critic` — Quality review, fact-checking, style consistency

**Business Team (4 agents)**:
- `chief` — Overall coordination, decision synthesis
- `analyst` — Data analysis, market research, risk assessment
- `builder` — Technical implementation, automation
- `communicator` — External communication, reports, presentations

**Solo+ (2 agents)**:
- `main` — General-purpose assistant (default agent)
- `research` — Deep research, analysis, background tasks

---

## Phase 2: Architecture Planning

### Key Architecture Facts (from official docs)

Explain these to the user clearly:

1. **Single Gateway, Multiple Agents**
   - One `openclaw gateway` process hosts ALL agents
   - Each agent has its own workspace, session store, and memory index
   - Agents are defined in `agents.list[]` in `~/.openclaw/openclaw.json`
   - No need to run multiple Gateway processes

2. **Isolation is real**
   - Each agent gets: workspace directory, `agentDir` for auth/state, session transcripts under `~/.openclaw/agents/<agentId>/sessions/`, memory index database
   - **Never reuse `agentDir` across agents** — causes auth/session collisions

3. **Channel Strategy**
   Ask the user which channels they want to use:
   - **Discord**: Best for visible multi-agent group collaboration. Each agent needs its own bot account (Discord Developer Portal → one bot per agent). Enable Message Content Intent for each bot.
   - **Telegram**: Each agent needs its own bot via BotFather. Good for controlled/private channels.
   - **WhatsApp**: Each agent maps to a phone number/account. Good for personal use.
   - **Slack, Signal, iMessage, etc.**: All supported. See channel guides in docs.

4. **Discord is recommended for group collaboration** because:
   - Each bot has a visible identity in the server
   - @mention mechanics work naturally
   - Conversation threading is visible
   - Multiple bots can coexist in one guild/server

### Questions to Ask

1. Which channel(s) will you use? (can be multiple)
2. For group collaboration, which channel will be the "main stage"?
3. Do you want the same agents on multiple channels, or different agents per channel?

---

## Phase 3: Agent & Workspace Setup

### Creating Agents

For each agent, the user should run:

```bash
openclaw agents add <agent-id>
```

Or define them in `~/.openclaw/openclaw.json`:

```json5
{
  agents: {
    list: [
      { id: "planner", workspace: "~/.openclaw/workspace-planner" },
      { id: "coder", workspace: "~/.openclaw/workspace-coder" },
      { id: "reviewer", workspace: "~/.openclaw/workspace-reviewer" },
    ],
  },
}
```

### Workspace Files

Each agent's workspace follows this **standard structure** (per official docs):

| File | Purpose | Loaded When |
|------|---------|-------------|
| `AGENTS.md` | Operating instructions, memory rules, behavior priorities | Every session |
| `SOUL.md` | Persona, tone, boundaries | Every session |
| `USER.md` | Who the user is, how to address them | Every session |
| `IDENTITY.md` | Agent name, vibe, emoji (created during bootstrap) | Every session |
| `TOOLS.md` | Notes about local tools/conventions (guidance only, does NOT control tool access) | Every session |
| `HEARTBEAT.md` | Optional tiny checklist for heartbeat runs | Heartbeat only |
| `BOOT.md` | Optional startup checklist on gateway restart | Gateway start |
| `BOOTSTRAP.md` | One-time first-run ritual, deleted after completion | First run only |
| `memory/YYYY-MM-DD*.md` | Daily memory logs (append-only) | On demand |
| `MEMORY.md` | Curated long-term memory | **Private sessions only** |

> **Critical correction**: The official workspace does NOT include files named
> `ROLE-COLLAB-RULES.md`, `TEAM-RULEBOOK.md`, `TEAM-DIRECTORY.md`, or
> `GROUP_MEMORY.md` as standard OpenClaw files. These are custom additions.
> If the user wants collaboration rules, they should be embedded in `AGENTS.md`
> and `SOUL.md`, which are the files OpenClaw actually loads every session.

### Generate Workspace Files

For each agent, generate these files based on the user's team design.

**SOUL.md template** — Customize per agent:

```markdown
# Soul of [Agent Name]

## Identity
- Name: [Display Name]
- Role: [One-line role description]
- Emoji: [Emoji identifier]

## Personality
[2-3 sentences describing tone, communication style]

## Responsibilities
[Bullet list of what this agent owns]

## Boundaries
- [What this agent should NOT do]
- [When to defer to other agents]

## Private Chat Mode
[How to behave in 1:1 conversations — act as full-service expert]

## Group Chat Mode
[How to behave in group — follow team protocol, incremental contributions only]
```

**AGENTS.md template** — Customize per agent:

```markdown
# Operating Manual for [Agent Name]

## Core Behavior
- Always read IDENTITY.md and USER.md at session start
- In group chats, only respond when @-mentioned (unless you are the orchestrator)
- Write important decisions to memory/YYYY-MM-DD.md

## Memory Protocol
- Read today's and yesterday's daily log at session start
- Use memory_search for semantic recall before answering complex questions
- Write durable facts to MEMORY.md only in private sessions
- Never load MEMORY.md in group contexts

## Collaboration Protocol
- When your task is done, summarize your output clearly
- If a task is outside your role, say so and suggest which agent to @
- Never engage in back-and-forth with other agents without user involvement

## Quality Standards
[Role-specific quality requirements]
```

**IDENTITY.md template**:

```markdown
# [Agent Name]

- id: [agent-id]
- name: [Display Name]
- emoji: [Emoji]
- role: [Role description]
- capabilities: [What this agent can do]
```

---

## Phase 4: Routing & Bindings

### How Bindings Work

Bindings route inbound messages to agents. They are evaluated in order — **first match wins**.
More specific bindings should come before general ones.

Each binding matches on: `channel`, `accountId`, `chatType`, `peer`, `guild/team` IDs.

### Discord Configuration

Each Discord bot = one `accountId`. Bind each to an agent:

```json5
{
  bindings: [
    { agentId: "planner", match: { channel: "discord", accountId: "planner-bot" } },
    { agentId: "coder", match: { channel: "discord", accountId: "coder-bot" } },
    { agentId: "reviewer", match: { channel: "discord", accountId: "reviewer-bot" } },
  ],
  channels: {
    discord: {
      accounts: {
        "planner-bot": {
          token: "${DISCORD_TOKEN_PLANNER}",
          guilds: {
            "<guild-id>": {
              channels: {
                "<collab-channel-id>": { allow: true },
              },
            },
          },
        },
        "coder-bot": {
          token: "${DISCORD_TOKEN_CODER}",
          // ... similar guild/channel config
        },
        // ... other bots
      },
    },
  },
}
```

### Telegram Configuration

Each Telegram bot = one `accountId`:

```json5
{
  bindings: [
    { agentId: "planner", match: { channel: "telegram", accountId: "default" } },
    { agentId: "coder", match: { channel: "telegram", accountId: "coder" } },
  ],
  channels: {
    telegram: {
      accounts: {
        default: { botToken: "${TELEGRAM_TOKEN_PLANNER}" },
        coder: { botToken: "${TELEGRAM_TOKEN_CODER}" },
      },
    },
  },
}
```

### Questions to Ask

1. For Discord: Have you created bot accounts in the Discord Developer Portal?
2. Do you want all agents in the same guild channel, or separate channels?
3. For each agent, what's their account identifier?

---

## Phase 5: Collaboration Rules

### Group Chat Strategy

**The recommended pattern** for multi-agent group collaboration:

**Orchestrator agent**: `requireMention: false` (sees all messages)
- Monitors all group messages
- Decides when to dispatch tasks
- Does NOT respond to everything — stays silent by default, intervenes when needed

**Specialist agents**: `requireMention: true` (only responds when @-mentioned)
- Each specialist has `mentionPatterns` for reliable triggering
- Only acts when explicitly called upon

```json5
// In the orchestrator's account config:
guilds: {
  "<guild-id>": {
    channels: {
      "<channel-id>": { allow: true, requireMention: false },
    },
  },
},

// In specialist accounts:
guilds: {
  "<guild-id>": {
    channels: {
      "<channel-id>": { allow: true, requireMention: true },
    },
  },
},
```

### Mention Patterns

Configure per-agent mention patterns so users can reliably summon agents:

```json5
// Per agent in agents.list[]:
{
  id: "coder",
  groupChat: {
    mentionPatterns: ["@coder", "@engineer", "@Coder Bot"],
  },
}
```

### Agent-to-Agent Ping-Pong Limit (Group Chat Safety)

In group chat, you also want to prevent agents from endlessly replying to each other.
This is controlled by `session.agentToAgent.maxPingPongTurns` (range 0–5).
For group chat safety, set to `0` or `1`. Full agent communication setup is in Phase 6.

```json5
{
  session: {
    agentToAgent: {
      maxPingPongTurns: 1,  // 0 = no reply-back, 1 = one exchange max
    },
  },
}
```

### Group Policy

```json5
// Per channel:
channels: {
  discord: {
    groupPolicy: "allowlist",  // recommended: explicit control
    // or "open" for more permissive setups
  },
},
```

---

## Phase 6: Agent-to-Agent Communication

OpenClaw provides two primitives for inter-agent communication, both **disabled by default**.
Read `references/agent-communication.md` for full configuration details and patterns.

### Quick Summary

**1. Enable the master switch** (global, not per-agent):
```json5
{ tools: { agentToAgent: { enabled: true, allow: ["planner", "coder", "reviewer", "writer"] } } }
```

**2. Two communication primitives**:

| Primitive | Use Case | Behavior |
|-----------|----------|----------|
| `sessions_send` | Direct agent-to-agent conversation | Synchronous, supports ping-pong (0–5 turns) |
| `sessions_spawn` | Delegate task to another agent | Async, isolated session, announces result back |

**3. Per-agent allowlists** for `sessions_spawn`:
```json5
{ id: "planner", subagents: { allowAgents: ["coder", "reviewer", "writer"] } }
```

**4. Session visibility** — orchestrator needs `"all"`, specialists use default `"tree"`:
```json5
{ tools: { sessions: { visibility: "all" } } }  // For orchestrator only
```

**5. Loop detection** — always enable as safety net:
```json5
{ tools: { loopDetection: { enabled: true, detectors: { pingPong: true, genericRepeat: true } } } }
```

### Questions to Ask

1. Which agents need to talk to each other? (Draw the communication graph)
2. Synchronous exchanges (`sessions_send`) or async delegation (`sessions_spawn`)?
3. Should the orchestrator spawn tasks to ALL other agents?
4. Max ping-pong turns? (0 = safest, 2 = practical, 5 = max)

---

## Phase 7: Team Shared Memory

Each agent has its own isolated workspace and memory. There is **no built-in
cross-agent shared memory**. Read `references/team-shared-memory.md` for full
implementation details, setup scripts, and file templates.

### The Design

Create a shared directory symlinked into every agent's workspace:

```
~/.openclaw/team-shared/           ← Single source of truth
├── TEAM-KNOWLEDGE.md              ← Durable facts, preferences, quality standards
├── TEAM-DECISIONS.md              ← Decision log with date/context/rationale
├── TEAM-STATUS.md                 ← Current priorities, active tasks, blockers
├── TEAM-DIRECTORY.md              ← Agent IDs, session keys, mention patterns
└── projects/
    ├── INDEX.md                   ← Registry of all active projects
    └── <project-name>.md          ← Per-project context doc

~/.openclaw/workspace-planner/team-shared → symlink to above
~/.openclaw/workspace-coder/team-shared   → symlink to above
~/.openclaw/workspace-reviewer/team-shared → symlink to above
```

### Quick Setup

```bash
mkdir -p ~/.openclaw/team-shared/projects
# Create shared files (see references/team-shared-memory.md for templates)
# Then symlink into each workspace:
for agent in planner coder reviewer writer; do
  ln -s ~/.openclaw/team-shared ~/.openclaw/workspace-$agent/team-shared
done
```

### Why This Pattern

- All agents read/write via `memory_get` and file tools — no special API needed
- Changes by one agent are immediately visible to others on next turn
- **Not auto-loaded** into bootstrap — avoids prompt cache invalidation on every update
- Agents read on demand per AGENTS.md instructions, keeping token costs low

### AGENTS.md Rules (Add to Every Agent)

```markdown
## Team Shared Memory Protocol
- Before significant tasks: read team-shared/TEAM-STATUS.md
- After completing tasks: update TEAM-STATUS.md with outcome
- For team decisions: append to TEAM-DECISIONS.md with date + rationale
- For project work: read/update team-shared/projects/<project>.md
- NEVER write private user information to team-shared files
```

### Memory Search Limitation

`memory_search` only indexes the current agent's workspace. Symlinked dirs may not
be indexed. Use `memory_get` (targeted file read) for shared files — it always works.

---

## Phase 8: Memory, Operations & Delivery

### Memory Architecture

OpenClaw's memory is **file-based Markdown** with semantic search.

**Two standard layers** (per official docs):

1. **Daily logs** (`memory/YYYY-MM-DD.md`) — append-only, day-to-day decisions and context
2. **Long-term memory** (`MEMORY.md`) — curated durable facts, **only loaded in private sessions**

**Memory tools available to agents**:
- `memory_search` — semantic recall over indexed snippets (hybrid BM25 + vector search)
- `memory_get` — targeted read of a specific file/line range

> **Critical correction**: The article mentions `GROUP_MEMORY.md` as a standard file.
> This is NOT a standard OpenClaw workspace file. The official approach is:
> - `MEMORY.md` loads only in private/main sessions (never in groups)
> - Group chats have their own isolated session state
> - For cross-session context sharing, use a `projects/` directory pattern
>   with self-contained docs readable from any session

### Memory Configuration

```json5
{
  agents: {
    defaults: {
      compaction: {
        reserveTokensFloor: 20000,
        memoryFlush: {
          enabled: true,
          softThresholdTokens: 4000,
        },
      },
      memorySearch: {
        enabled: true,
        // Auto-selects: local → OpenAI → Gemini → BM25 fallback
      },
    },
  },
}
```

### Cost Control Tips

1. **Model tiering**: Use expensive models (Opus) for the orchestrator, cheaper models (Sonnet/Haiku) for specialists
2. **Heartbeat budget**: Keep HEARTBEAT.md short to avoid token burn
3. **Bootstrap file limits**: Default `bootstrapMaxChars: 20000` per file, `bootstrapTotalMaxChars: 150000` total
4. **Memory flush**: Enable auto-flush before compaction to preserve context

```json5
{
  agents: {
    list: [
      {
        id: "planner",
        model: { primary: "anthropic/claude-sonnet-4-20250514" },
      },
      {
        id: "coder",
        model: { primary: "anthropic/claude-sonnet-4-20250514" },
      },
    ],
  },
}
```

### Per-Agent Tool Policies

Each agent can have its own tool allow/deny list:

```json5
{
  id: "coder",
  tools: {
    allow: ["exec", "read", "write", "edit", "apply_patch", "browser"],
    deny: ["cron"],
  },
  sandbox: {
    mode: "all",
    scope: "agent",
  },
}
```

---

## Phase 9: Generate & Deliver

After collecting all information, generate:

1. **`openclaw.json`** — Complete configuration (see `references/openclaw-team-example.json5` for full template)
2. **Workspace files** — SOUL.md, AGENTS.md, IDENTITY.md, USER.md, TOOLS.md for each agent
3. **Team shared directory** — TEAM-KNOWLEDGE.md, TEAM-DECISIONS.md, TEAM-STATUS.md, TEAM-DIRECTORY.md
4. **Symlink setup script** — Creates `team-shared/` symlinks in every workspace
5. **Setup script** — Shell commands to create agents, wire channels, verify
6. **Quick-start guide** — How to test the team

### Verification Commands

```bash
# List all agents and their bindings
openclaw agents list --bindings

# Check channel connectivity
openclaw channels status --probe

# Validate configuration
openclaw doctor

# Restart gateway to apply changes
openclaw gateway restart
```

---

## Common Corrections & Pitfalls

When guiding users, proactively correct these common misconceptions:

### Architecture Misconceptions

1. **"Each agent needs its own Gateway process"** → Wrong. One Gateway hosts all agents.
   Multiple agents share the same server process and config file.

2. **"Workspaces are sandboxed by default"** → Wrong. Agents can access other host
   locations via absolute paths unless `sandbox` is explicitly enabled per-agent.

3. **"TOOLS.md controls tool access"** → Wrong. TOOLS.md is guidance text only.
   Actual tool access is controlled by `agents.list[].tools.allow/deny` in config.

### File Name Misconceptions

4. **Custom files like `ROLE-COLLAB-RULES.md`, `TEAM-RULEBOOK.md`, `GROUP_MEMORY.md`**
   → These are NOT standard OpenClaw files. Put collaboration rules in `AGENTS.md`
   and `SOUL.md` which are loaded every session. Custom files won't auto-load.

5. **"MEMORY.md loads everywhere"** → Wrong. MEMORY.md only loads in private/main
   sessions, never in group contexts. This is a privacy protection.

### Routing Misconceptions

6. **"bindings map `channel + accountId → agentId`"** → Partially correct but
   oversimplified. Bindings can match on channel, accountId, chatType, peer (kind + id),
   and guild/team IDs. They are evaluated in order, first match wins.

7. **"You need N×M bindings for N agents × M channels"** → Not necessarily. You can
   use channel-wide defaults and only add specific bindings for exceptions.

### Collaboration Misconceptions

8. **"agentToAgent ping-pong set to 0 means agents can't communicate"** → It means
   agents can't do reply-back ping-pong via `sessions_send`. They can still use
   `sessions_spawn` for sub-agent tasks, and the orchestrator can still @-mention
   others in group chats.

9. **"Discord is the only platform for multi-agent collaboration"** → Any channel works.
   Discord is convenient because each bot has visible identity and @mention is natural.
   Feishu, Slack, and others support similar patterns.

---

## Reference: Official Workspace File List

From docs.openclaw.ai/concepts/agent-workspace:

- `AGENTS.md` — Operating instructions (loaded every session)
- `SOUL.md` — Persona, tone, boundaries (loaded every session)
- `USER.md` — User profile (loaded every session)
- `IDENTITY.md` — Agent name/emoji (created during bootstrap)
- `TOOLS.md` — Tool notes, guidance only (loaded every session)
- `HEARTBEAT.md` — Heartbeat checklist (optional)
- `BOOT.md` — Startup checklist (optional)
- `BOOTSTRAP.md` — First-run ritual (deleted after completion)
- `memory/YYYY-MM-DD*.md` — Daily memory logs
- `MEMORY.md` — Long-term memory (private sessions only)
- `skills/` — Workspace-specific skills

For the complete multi-agent reference, read:
- `references/architecture-corrections.md` — Common misconceptions and corrections
- `references/openclaw-team-example.json5` — Full example configuration file

---

## 中文说明

# OpenClaw 的 Agent Team Builder

在 OpenClaw 上构建自定义的多代理协作团队 —— 一步步来，配以正确的架构、工作区文件、路由配置和协作规则。

> **重要提示**：本技能基于经过验证的 OpenClaw 官方文档（docs.openclaw.ai）
> 和官方 GitHub 仓库（github.com/openclaw/openclaw）。所有配置模式、
> 文件名和架构决策均反映截至 2026 年初实际的 OpenClaw 系统。

---

## 本技能的工作方式

这是一个交互式的引导工作流。你需要带领用户走过 8 个阶段：

1. **团队设计** —— 定义角色、职责和协作模型
2. **架构规划** —— 单一 Gateway + 多代理 + 通道策略
3. **代理与工作区设置** —— 创建代理、工作区文件、身份标识
4. **路由与绑定** —— 将消息连接到正确的代理
5. **协作规则** —— 群聊策略、@提及门控、来回交互上限
6. **代理间通信** —— sessions_send、sessions_spawn、白名单
7. **团队共享记忆** —— 跨代理的知识共享机制
8. **记忆、运维与交付** —— 每个代理的记忆、心跳、成本控制、最终配置

在每个阶段，向用户提问、验证他们的选择，然后生成对应的配置和工作区文件。

---

## 阶段 1：团队设计

### 目标
帮助用户定义其代理团队的组成。

### 需要询问的问题

1. **你的主要使用场景是什么？**
   - 个人生产力（日程、研究、写作）
   - 软件开发（编码、评审、部署）
   - 内容创作（写作、编辑、发布）
   - 业务运营（战略、分析、执行）
   - 自定义 / 混合

2. **你想要多少个代理？**（建议从 2–5 个开始；更多会增加复杂度）

3. **为每个代理定义：**
   - `id`：简短的小写标识符（例如 `planner`、`coder`、`writer`）
   - `name`：显示名称（例如 "🧠 Planner"）
   - `role`：一句话描述该代理的职责
   - `mode`：它是主导（编排者）还是跟随（专员）？

4. **你想要一个编排者代理吗？**
   - 编排者监控所有群组消息并分派给专员
   - 专员仅在被显式 @提及 时才响应
   - 这是 3 个以上代理时的推荐模式

### 指导

**推荐的团队模板**（用户可自定义）：

**开发团队（4 个代理）**：
- `planner` —— 任务拆解、优先级排序、项目跟踪
- `coder` —— 代码实现、调试、技术执行
- `reviewer` —— 代码评审、质量保证、测试
- `writer` —— 文档、提交信息、技术写作

**内容团队（3 个代理）**：
- `strategist` —— 内容策略、受众分析、选题规划
- `creator` —— 写作、编辑、创意产出
- `critic` —— 质量评审、事实核查、风格一致性

**业务团队（4 个代理）**：
- `chief` —— 总体协调、决策综合
- `analyst` —— 数据分析、市场研究、风险评估
- `builder` —— 技术实现、自动化
- `communicator` —— 对外沟通、报告、演示

**Solo+（2 个代理）**：
- `main` —— 通用助手（默认代理）
- `research` —— 深度研究、分析、后台任务

---

## 阶段 2：架构规划

### 关键架构事实（来自官方文档）

向用户清晰地解释这些内容：

1. **单一 Gateway，多个代理**
   - 一个 `openclaw gateway` 进程托管所有代理
   - 每个代理拥有自己的工作区、会话存储和记忆索引
   - 代理在 `~/.openclaw/openclaw.json` 的 `agents.list[]` 中定义
   - 无需运行多个 Gateway 进程

2. **隔离是真实存在的**
   - 每个代理获得：工作区目录、用于认证/状态的 `agentDir`、位于 `~/.openclaw/agents/<agentId>/sessions/` 下的会话记录、记忆索引数据库
   - **切勿在代理之间复用 `agentDir`** —— 这会导致认证/会话冲突

3. **通道策略**
   询问用户想使用哪些通道：
   - **Discord**：最适合可见的多代理群组协作。每个代理需要自己的机器人账户（Discord Developer Portal → 每个代理一个机器人）。为每个机器人启用 Message Content Intent。
   - **Telegram**：每个代理需要通过 BotFather 创建自己的机器人。适合受控/私密通道。
   - **WhatsApp**：每个代理映射到一个电话号码/账户。适合个人使用。
   - **Slack、Signal、iMessage 等**：均受支持。详见文档中的通道指南。

4. **群组协作推荐使用 Discord**，因为：
   - 每个机器人在服务器中有可见的身份
   - @提及机制可自然工作
   - 对话线程可见
   - 多个机器人可在同一个 guild/服务器中共存

### 需要询问的问题

1. 你将使用哪个（些）通道？（可以是多个）
2. 对于群组协作，哪个通道将作为"主舞台"？
3. 你想在多个通道上使用相同的代理，还是每个通道使用不同的代理？

---

## 阶段 3：代理与工作区设置

### 创建代理

对于每个代理，用户应运行：

```bash
openclaw agents add <agent-id>
```

或在 `~/.openclaw/openclaw.json` 中定义它们：

```json5
{
  agents: {
    list: [
      { id: "planner", workspace: "~/.openclaw/workspace-planner" },
      { id: "coder", workspace: "~/.openclaw/workspace-coder" },
      { id: "reviewer", workspace: "~/.openclaw/workspace-reviewer" },
    ],
  },
}
```

### 工作区文件

每个代理的工作区遵循以下**标准结构**（依据官方文档）：

| 文件 | 用途 | 加载时机 |
|------|---------|-------------|
| `AGENTS.md` | 操作说明、记忆规则、行为优先级 | 每次会话 |
| `SOUL.md` | 人设、语气、边界 | 每次会话 |
| `USER.md` | 用户是谁、如何称呼他们 | 每次会话 |
| `IDENTITY.md` | 代理名称、气质、emoji（在引导期间创建） | 每次会话 |
| `TOOLS.md` | 关于本地工具/约定的说明（仅作指导，不控制工具访问） | 每次会话 |
| `HEARTBEAT.md` | 用于心跳运行的可选小型清单 | 仅心跳 |
| `BOOT.md` | gateway 重启时的可选启动清单 | Gateway 启动时 |
| `BOOTSTRAP.md` | 一次性首次运行仪式，完成后删除 | 仅首次运行 |
| `memory/YYYY-MM-DD*.md` | 每日记忆日志（仅追加） | 按需 |
| `MEMORY.md` | 精选的长期记忆 | **仅私聊会话** |

> **关键纠正**：官方工作区并不包含名为
> `ROLE-COLLAB-RULES.md`、`TEAM-RULEBOOK.md`、`TEAM-DIRECTORY.md` 或
> `GROUP_MEMORY.md` 的标准 OpenClaw 文件。这些是自定义添加项。
> 如果用户想要协作规则，应将其嵌入到 `AGENTS.md`
> 和 `SOUL.md` 中，这两个文件才是 OpenClaw 实际每次会话都会加载的。

### 生成工作区文件

为每个代理，基于用户的团队设计生成这些文件。

**SOUL.md 模板** —— 按代理自定义：

```markdown
# Soul of [Agent Name]

## Identity
- Name: [Display Name]
- Role: [One-line role description]
- Emoji: [Emoji identifier]

## Personality
[2-3 sentences describing tone, communication style]

## Responsibilities
[Bullet list of what this agent owns]

## Boundaries
- [What this agent should NOT do]
- [When to defer to other agents]

## Private Chat Mode
[How to behave in 1:1 conversations — act as full-service expert]

## Group Chat Mode
[How to behave in group — follow team protocol, incremental contributions only]
```

**AGENTS.md 模板** —— 按代理自定义：

```markdown
# Operating Manual for [Agent Name]

## Core Behavior
- Always read IDENTITY.md and USER.md at session start
- In group chats, only respond when @-mentioned (unless you are the orchestrator)
- Write important decisions to memory/YYYY-MM-DD.md

## Memory Protocol
- Read today's and yesterday's daily log at session start
- Use memory_search for semantic recall before answering complex questions
- Write durable facts to MEMORY.md only in private sessions
- Never load MEMORY.md in group contexts

## Collaboration Protocol
- When your task is done, summarize your output clearly
- If a task is outside your role, say so and suggest which agent to @
- Never engage in back-and-forth with other agents without user involvement

## Quality Standards
[Role-specific quality requirements]
```

**IDENTITY.md 模板**：

```markdown
# [Agent Name]

- id: [agent-id]
- name: [Display Name]
- emoji: [Emoji]
- role: [Role description]
- capabilities: [What this agent can do]
```

---

## 阶段 4：路由与绑定

### 绑定的工作方式

绑定将入站消息路由到代理。它们按顺序求值 —— **首次匹配胜出**。
更具体的绑定应排在通用绑定之前。

每条绑定匹配于：`channel`、`accountId`、`chatType`、`peer`、`guild/team` ID。

### Discord 配置

每个 Discord 机器人 = 一个 `accountId`。将每个绑定到一个代理：

```json5
{
  bindings: [
    { agentId: "planner", match: { channel: "discord", accountId: "planner-bot" } },
    { agentId: "coder", match: { channel: "discord", accountId: "coder-bot" } },
    { agentId: "reviewer", match: { channel: "discord", accountId: "reviewer-bot" } },
  ],
  channels: {
    discord: {
      accounts: {
        "planner-bot": {
          token: "${DISCORD_TOKEN_PLANNER}",
          guilds: {
            "<guild-id>": {
              channels: {
                "<collab-channel-id>": { allow: true },
              },
            },
          },
        },
        "coder-bot": {
          token: "${DISCORD_TOKEN_CODER}",
          // ... similar guild/channel config
        },
        // ... other bots
      },
    },
  },
}
```

### Telegram 配置

每个 Telegram 机器人 = 一个 `accountId`：

```json5
{
  bindings: [
    { agentId: "planner", match: { channel: "telegram", accountId: "default" } },
    { agentId: "coder", match: { channel: "telegram", accountId: "coder" } },
  ],
  channels: {
    telegram: {
      accounts: {
        default: { botToken: "${TELEGRAM_TOKEN_PLANNER}" },
        coder: { botToken: "${TELEGRAM_TOKEN_CODER}" },
      },
    },
  },
}
```

### 需要询问的问题

1. 对于 Discord：你是否已在 Discord Developer Portal 中创建了机器人账户？
2. 你想让所有代理位于同一个 guild 频道，还是分开的频道？
3. 对于每个代理，他们的账户标识符是什么？

---

## 阶段 5：协作规则

### 群聊策略

多代理群组协作的**推荐模式**：

**编排者代理**：`requireMention: false`（看到所有消息）
- 监控所有群组消息
- 决定何时分派任务
- 并不对所有内容做出响应 —— 默认保持沉默，在需要时介入

**专员代理**：`requireMention: true`（仅在被 @提及 时响应）
- 每个专员都有 `mentionPatterns` 以可靠触发
- 仅在被显式呼叫时才行动

```json5
// In the orchestrator's account config:
guilds: {
  "<guild-id>": {
    channels: {
      "<channel-id>": { allow: true, requireMention: false },
    },
  },
},

// In specialist accounts:
guilds: {
  "<guild-id>": {
    channels: {
      "<channel-id>": { allow: true, requireMention: true },
    },
  },
},
```

### 提及模式

为每个代理配置提及模式，以便用户可以可靠地召唤代理：

```json5
// Per agent in agents.list[]:
{
  id: "coder",
  groupChat: {
    mentionPatterns: ["@coder", "@engineer", "@Coder Bot"],
  },
}
```

### 代理间来回交互上限（群聊安全）

在群聊中，你还希望防止代理之间无休止地相互回复。
这由 `session.agentToAgent.maxPingPongTurns`（范围 0–5）控制。
为了群聊安全，将其设为 `0` 或 `1`。完整的代理通信设置见阶段 6。

```json5
{
  session: {
    agentToAgent: {
      maxPingPongTurns: 1,  // 0 = no reply-back, 1 = one exchange max
    },
  },
}
```

### 群组策略

```json5
// Per channel:
channels: {
  discord: {
    groupPolicy: "allowlist",  // recommended: explicit control
    // or "open" for more permissive setups
  },
},
```

---

## 阶段 6：代理间通信

OpenClaw 为代理间通信提供两个原语，二者均**默认禁用**。
阅读 `references/agent-communication.md` 以了解完整的配置细节和模式。

### 快速摘要

**1. 启用主开关**（全局，非按代理）：
```json5
{ tools: { agentToAgent: { enabled: true, allow: ["planner", "coder", "reviewer", "writer"] } } }
```

**2. 两个通信原语**：

| 原语 | 使用场景 | 行为 |
|-----------|----------|----------|
| `sessions_send` | 代理间直接对话 | 同步，支持来回交互（0–5 轮） |
| `sessions_spawn` | 将任务委派给另一个代理 | 异步，独立会话，将结果回报 |

**3. 用于 `sessions_spawn` 的每代理白名单**：
```json5
{ id: "planner", subagents: { allowAgents: ["coder", "reviewer", "writer"] } }
```

**4. 会话可见性** —— 编排者需要 `"all"`，专员使用默认的 `"tree"`：
```json5
{ tools: { sessions: { visibility: "all" } } }  // For orchestrator only
```

**5. 循环检测** —— 始终作为安全网启用：
```json5
{ tools: { loopDetection: { enabled: true, detectors: { pingPong: true, genericRepeat: true } } } }
```

### 需要询问的问题

1. 哪些代理需要相互交谈？（绘制通信图）
2. 同步交换（`sessions_send`）还是异步委派（`sessions_spawn`）？
3. 编排者是否应向所有其他代理派生任务？
4. 最大来回交互轮数？（0 = 最安全，2 = 实用，5 = 最大）

---

## 阶段 7：团队共享记忆

每个代理都有自己隔离的工作区和记忆。**没有内置的
跨代理共享记忆**。阅读 `references/team-shared-memory.md` 以了解完整的
实现细节、设置脚本和文件模板。

### 设计方案

创建一个共享目录，并将其符号链接到每个代理的工作区中：

```
~/.openclaw/team-shared/           ← Single source of truth
├── TEAM-KNOWLEDGE.md              ← Durable facts, preferences, quality standards
├── TEAM-DECISIONS.md              ← Decision log with date/context/rationale
├── TEAM-STATUS.md                 ← Current priorities, active tasks, blockers
├── TEAM-DIRECTORY.md              ← Agent IDs, session keys, mention patterns
└── projects/
    ├── INDEX.md                   ← Registry of all active projects
    └── <project-name>.md          ← Per-project context doc

~/.openclaw/workspace-planner/team-shared → symlink to above
~/.openclaw/workspace-coder/team-shared   → symlink to above
~/.openclaw/workspace-reviewer/team-shared → symlink to above
```

### 快速设置

```bash
mkdir -p ~/.openclaw/team-shared/projects
# Create shared files (see references/team-shared-memory.md for templates)
# Then symlink into each workspace:
for agent in planner coder reviewer writer; do
  ln -s ~/.openclaw/team-shared ~/.openclaw/workspace-$agent/team-shared
done
```

### 为何采用这种模式

- 所有代理通过 `memory_get` 和文件工具读写 —— 无需特殊 API
- 一个代理的更改会在下一轮立即对其他代理可见
- **不会自动加载**到引导中 —— 避免每次更新都使提示缓存失效
- 代理按 AGENTS.md 的指示按需读取，使 token 成本保持较低

### AGENTS.md 规则（添加到每个代理）

```markdown
## Team Shared Memory Protocol
- Before significant tasks: read team-shared/TEAM-STATUS.md
- After completing tasks: update TEAM-STATUS.md with outcome
- For team decisions: append to TEAM-DECISIONS.md with date + rationale
- For project work: read/update team-shared/projects/<project>.md
- NEVER write private user information to team-shared files
```

### 记忆搜索的限制

`memory_search` 只索引当前代理的工作区。符号链接的目录可能不会
被索引。对于共享文件，请使用 `memory_get`（定向文件读取）—— 它始终有效。

---

## 阶段 8：记忆、运维与交付

### 记忆架构

OpenClaw 的记忆是**基于文件的 Markdown**，并带有语义搜索。

**两个标准层**（依据官方文档）：

1. **每日日志**（`memory/YYYY-MM-DD.md`）—— 仅追加，记录日常的决策和上下文
2. **长期记忆**（`MEMORY.md`）—— 精选的持久事实，**仅在私聊会话中加载**

**代理可用的记忆工具**：
- `memory_search` —— 在已索引的片段上进行语义召回（混合 BM25 + 向量搜索）
- `memory_get` —— 对特定文件/行范围的定向读取

> **关键纠正**：文章提到 `GROUP_MEMORY.md` 是标准文件。
> 这并**不是**标准的 OpenClaw 工作区文件。官方做法是：
> - `MEMORY.md` 仅在私聊/主会话中加载（群组中绝不加载）
> - 群聊拥有自己隔离的会话状态
> - 对于跨会话的上下文共享，使用 `projects/` 目录模式，
>   配以可从任意会话读取的自包含文档

### 记忆配置

```json5
{
  agents: {
    defaults: {
      compaction: {
        reserveTokensFloor: 20000,
        memoryFlush: {
          enabled: true,
          softThresholdTokens: 4000,
        },
      },
      memorySearch: {
        enabled: true,
        // Auto-selects: local → OpenAI → Gemini → BM25 fallback
      },
    },
  },
}
```

### 成本控制技巧

1. **模型分层**：为编排者使用昂贵的模型（Opus），为专员使用更便宜的模型（Sonnet/Haiku）
2. **心跳预算**：保持 HEARTBEAT.md 简短，以避免 token 消耗
3. **引导文件限制**：默认每个文件 `bootstrapMaxChars: 20000`，总计 `bootstrapTotalMaxChars: 150000`
4. **记忆刷新**：在压缩之前启用自动刷新以保留上下文

```json5
{
  agents: {
    list: [
      {
        id: "planner",
        model: { primary: "anthropic/claude-sonnet-4-20250514" },
      },
      {
        id: "coder",
        model: { primary: "anthropic/claude-sonnet-4-20250514" },
      },
    ],
  },
}
```

### 每代理工具策略

每个代理都可以有自己的工具允许/拒绝列表：

```json5
{
  id: "coder",
  tools: {
    allow: ["exec", "read", "write", "edit", "apply_patch", "browser"],
    deny: ["cron"],
  },
  sandbox: {
    mode: "all",
    scope: "agent",
  },
}
```

---

## 阶段 9：生成与交付

在收集完所有信息后，生成：

1. **`openclaw.json`** —— 完整配置（完整模板见 `references/openclaw-team-example.json5`）
2. **工作区文件** —— 每个代理的 SOUL.md、AGENTS.md、IDENTITY.md、USER.md、TOOLS.md
3. **团队共享目录** —— TEAM-KNOWLEDGE.md、TEAM-DECISIONS.md、TEAM-STATUS.md、TEAM-DIRECTORY.md
4. **符号链接设置脚本** —— 在每个工作区中创建 `team-shared/` 符号链接
5. **设置脚本** —— 用于创建代理、连接通道、验证的 Shell 命令
6. **快速入门指南** —— 如何测试团队

### 验证命令

```bash
# List all agents and their bindings
openclaw agents list --bindings

# Check channel connectivity
openclaw channels status --probe

# Validate configuration
openclaw doctor

# Restart gateway to apply changes
openclaw gateway restart
```

---

## 常见纠正与陷阱

在指导用户时，主动纠正这些常见误解：

### 架构误解

1. **"每个代理都需要自己的 Gateway 进程"** → 错误。一个 Gateway 托管所有代理。
   多个代理共享同一个服务器进程和配置文件。

2. **"工作区默认是沙箱化的"** → 错误。除非按代理显式启用 `sandbox`，
   否则代理可以通过绝对路径访问其他主机位置。

3. **"TOOLS.md 控制工具访问"** → 错误。TOOLS.md 仅是指导文本。
   实际的工具访问由配置中的 `agents.list[].tools.allow/deny` 控制。

### 文件名误解

4. **像 `ROLE-COLLAB-RULES.md`、`TEAM-RULEBOOK.md`、`GROUP_MEMORY.md` 这样的自定义文件**
   → 这些并**不是**标准的 OpenClaw 文件。请将协作规则放入 `AGENTS.md`
   和 `SOUL.md`，它们每次会话都会加载。自定义文件不会自动加载。

5. **"MEMORY.md 在任何地方都加载"** → 错误。MEMORY.md 仅在私聊/主
   会话中加载，群组上下文中绝不加载。这是一项隐私保护。

### 路由误解

6. **"绑定将 `channel + accountId → agentId` 映射"** → 部分正确但
   过于简化。绑定可以匹配 channel、accountId、chatType、peer（kind + id）
   以及 guild/team ID。它们按顺序求值，首次匹配胜出。

7. **"对于 N 个代理 × M 个通道，你需要 N×M 条绑定"** → 不一定。你可以
   使用通道级默认配置，仅为例外情况添加特定绑定。

### 协作误解

8. **"agentToAgent 来回交互设为 0 意味着代理无法通信"** → 它意味着
   代理无法通过 `sessions_send` 进行来回往返。它们仍然可以使用
   `sessions_spawn` 执行子代理任务，编排者在群聊中仍然可以 @提及
   其他代理。

9. **"Discord 是多代理协作的唯一平台"** → 任何通道都可以。
   Discord 之所以方便，是因为每个机器人有可见的身份，@提及很自然。
   飞书、Slack 等也支持类似的模式。

---

## 参考：官方工作区文件列表

来自 docs.openclaw.ai/concepts/agent-workspace：

- `AGENTS.md` —— 操作说明（每次会话加载）
- `SOUL.md` —— 人设、语气、边界（每次会话加载）
- `USER.md` —— 用户档案（每次会话加载）
- `IDENTITY.md` —— 代理名称/emoji（在引导期间创建）
- `TOOLS.md` —— 工具说明，仅作指导（每次会话加载）
- `HEARTBEAT.md` —— 心跳清单（可选）
- `BOOT.md` —— 启动清单（可选）
- `BOOTSTRAP.md` —— 首次运行仪式（完成后删除）
- `memory/YYYY-MM-DD*.md` —— 每日记忆日志
- `MEMORY.md` —— 长期记忆（仅私聊会话）
- `skills/` —— 工作区专属技能

完整的多代理参考，请阅读：
- `references/architecture-corrections.md` —— 常见误解与纠正
- `references/openclaw-team-example.json5` —— 完整的示例配置文件
