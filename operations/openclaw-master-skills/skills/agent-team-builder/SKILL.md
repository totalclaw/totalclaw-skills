---
name: agent-team-builder
description: >
  指导用户在 OpenClaw 上搭建自定义的多智能体团队——从角色设计到工作区文件、
  路由绑定、渠道配置和协作规则。每当用户提到搭建 AI 团队、多智能体配置、
  多智能体协作、智能体角色、OpenClaw 团队配置，或希望创建多个协同工作的智能体时，
  都可使用本技能。当用户说出诸如 "set up my agents"、"create an agent team"、
  "configure multi-agent"、"I want multiple AI assistants working together"，
  或提及 OpenClaw 中的团队协调、智能体路由、智能体间通信或工作区隔离时，也应触发本技能。
description_en: >-
  Guide users in building custom multi-agent teams on TotalClaw — from role design to workspace files, routing bindings, channel configuration, and collaboration rules. Use this skill whenever the user mentions building an AI team, multi-agent configuration, multi-agent collaboration, agent roles, TotalClaw team configuration, or wants to create multiple agents that work together. Also trigger when the user says things like "set up my agents", "create an agent team", "configure multi-agent", "I want multiple AI assistants working together", or mentions team coordination, agent routing, inter-agent communication, or workspace isolation in TotalClaw.
description_ar: >-
  يرشد المستخدم في بناء فريق متعدد الوكلاء مخصص على TotalClaw — من تصميم الأدوار إلى ملفات مساحة العمل وربط التوجيه وإعداد القنوات وقواعد التعاون. يُستخدم هذا المهارة كلما ذكر المستخدم بناء فريق ذكاء اصطناعي أو إعداد متعدد الوكلاء أو تعاون متعدد الوكلاء أو أدوار الوكلاء أو إعداد فريق TotalClaw، أو أراد إنشاء عدة وكلاء يعملون معًا. يجب تفعيلها أيضًا عندما يقول المستخدم عبارات مثل "set up my agents" أو "create an agent team" أو "configure multi-agent" أو "I want multiple AI assistants working together"، أو يذكر تنسيق الفريق أو توجيه الوكلاء أو التواصل بين الوكلاء أو عزل مساحة العمل في TotalClaw.
description_ms: >-
  Bimbing pengguna menyediakan pasukan berbilang ejen tersuai pada TotalClaw — daripada reka bentuk peranan hingga fail ruang kerja, pengikatan penghalaan, konfigurasi saluran dan peraturan kerjasama. Gunakan kemahiran ini apabila pengguna menyebut penyediaan pasukan AI, konfigurasi berbilang ejen, kerjasama berbilang ejen, peranan ejen, konfigurasi pasukan TotalClaw, atau ingin mencipta beberapa ejen yang bekerjasama. Kemahiran ini juga patut dicetuskan apabila pengguna berkata seperti "set up my agents", "create an agent team", "configure multi-agent", "I want multiple AI assistants working together", atau menyebut penyelarasan pasukan, penghalaan ejen, komunikasi antara ejen atau pengasingan ruang kerja dalam TotalClaw.
description_vi: >-
  Hướng dẫn người dùng thiết lập một nhóm đa tác nhân tùy chỉnh trên TotalClaw — từ thiết kế vai trò đến tệp không gian làm việc, liên kết định tuyến, cấu hình kênh và quy tắc cộng tác. Kỹ năng này có thể được dùng mỗi khi người dùng nhắc đến việc thiết lập nhóm AI, cấu hình đa tác nhân, cộng tác đa tác nhân, vai trò tác nhân, cấu hình nhóm TotalClaw, hoặc mong muốn tạo nhiều tác nhân phối hợp làm việc cùng nhau. Kỹ năng này cũng nên được kích hoạt khi người dùng nói những câu như "set up my agents", "create an agent team", "configure multi-agent", "I want multiple AI assistants working together", hoặc khi đề cập đến phối hợp nhóm, định tuyến tác nhân, giao tiếp giữa các tác nhân hay cách ly không gian làm việc trong TotalClaw.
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

# 面向 OpenClaw 的智能体团队构建器

在 OpenClaw 上搭建自定义的多智能体协作团队——分步进行，采用正确的架构、工作区文件、路由配置和协作规则。

> **重要**：本技能基于经过验证的 OpenClaw 文档（docs.openclaw.ai）
> 和官方 GitHub 仓库（github.com/openclaw/openclaw）。所有配置模式、
> 文件名和架构决策均反映截至 2026 年初实际的 OpenClaw 系统。

---

## 本技能的运作方式

这是一个交互式的引导流程。你将带领用户经历 8 个阶段：

1. **团队设计** — 定义角色、职责和协作模型
2. **架构规划** — 单网关 + 多智能体 + 渠道策略
3. **智能体与工作区设置** — 创建智能体、工作区文件、身份
4. **路由与绑定** — 将消息接入正确的智能体
5. **协作规则** — 群聊策略、提及门控、来回限制
6. **智能体间通信** — sessions_send、sessions_spawn、允许列表
7. **团队共享记忆** — 跨智能体的知识共享机制
8. **记忆、运维与交付** — 单智能体记忆、心跳、成本控制、最终配置

在每个阶段，向用户提问、验证其选择，然后生成对应的配置和工作区文件。

---

## 阶段 1：团队设计

### 目标
帮助用户定义其智能体团队的构成。

### 应提的问题

1. **你的主要使用场景是什么？**
   - 个人生产力（日程、研究、写作）
   - 软件开发（编码、评审、部署）
   - 内容创作（写作、编辑、发布）
   - 业务运营（战略、分析、执行）
   - 自定义 / 混合

2. **你想要多少个智能体？**（建议从 2–5 个开始；更多会增加复杂度）

3. **为每个智能体定义：**
   - `id`：简短的小写标识符（例如 `planner`、`coder`、`writer`）
   - `name`：显示名称（例如 "🧠 Planner"）
   - `role`：一句话描述该智能体的职责
   - `mode`：它是主导（编排者）还是跟随（专家）？

4. **你想要一个编排者智能体吗？**
   - 编排者监控所有群组消息并分派给专家
   - 专家仅在被明确 @ 提及时才响应
   - 对于 3 个以上的智能体，这是推荐模式

### 指引

**推荐的团队模板**（用户可自定义）：

**开发团队（4 个智能体）**：
- `planner` — 任务拆解、优先级排序、项目跟踪
- `coder` — 代码实现、调试、技术执行
- `reviewer` — 代码评审、质量保证、测试
- `writer` — 文档、提交信息、技术写作

**内容团队（3 个智能体）**：
- `strategist` — 内容策略、受众分析、选题规划
- `creator` — 写作、编辑、创意产出
- `critic` — 质量评审、事实核查、风格一致性

**业务团队（4 个智能体）**：
- `chief` — 总体协调、决策综合
- `analyst` — 数据分析、市场研究、风险评估
- `builder` — 技术实现、自动化
- `communicator` — 对外沟通、报告、演示

**Solo+（2 个智能体）**：
- `main` — 通用助手（默认智能体）
- `research` — 深度研究、分析、后台任务

---

## 阶段 2：架构规划

### 关键架构事实（来自官方文档）

向用户清晰解释以下内容：

1. **单网关，多智能体**
   - 一个 `openclaw gateway` 进程托管所有智能体
   - 每个智能体拥有自己的工作区、会话存储和记忆索引
   - 智能体在 `~/.openclaw/openclaw.json` 的 `agents.list[]` 中定义
   - 无需运行多个网关进程

2. **隔离是真实存在的**
   - 每个智能体都有：工作区目录、用于认证/状态的 `agentDir`、位于 `~/.openclaw/agents/<agentId>/sessions/` 下的会话记录、记忆索引数据库
   - **切勿在多个智能体之间复用 `agentDir`** — 会导致认证/会话冲突

3. **渠道策略**
   询问用户想使用哪些渠道：
   - **Discord**：最适合可见的多智能体群组协作。每个智能体需要自己的机器人账号（Discord Developer Portal → 每个智能体一个机器人）。为每个机器人启用 Message Content Intent。
   - **Telegram**：每个智能体需要通过 BotFather 创建自己的机器人。适合受控/私密渠道。
   - **WhatsApp**：每个智能体映射到一个电话号码/账号。适合个人使用。
   - **Slack、Signal、iMessage 等**：均受支持。参见文档中的渠道指南。

4. **群组协作推荐使用 Discord**，原因：
   - 每个机器人在服务器中都有可见身份
   - @ 提及机制自然可用
   - 对话线程可见
   - 多个机器人可在同一个 guild/服务器中共存

### 应提的问题

1. 你将使用哪些渠道？（可多选）
2. 对于群组协作，哪个渠道将作为"主舞台"？
3. 你想在多个渠道上使用相同的智能体，还是每个渠道使用不同的智能体？

---

## 阶段 3：智能体与工作区设置

### 创建智能体

对每个智能体，用户应运行：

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

每个智能体的工作区遵循以下**标准结构**（依据官方文档）：

| 文件 | 用途 | 加载时机 |
|------|---------|-------------|
| `AGENTS.md` | 操作指令、记忆规则、行为优先级 | 每次会话 |
| `SOUL.md` | 人设、语气、边界 | 每次会话 |
| `USER.md` | 用户是谁、如何称呼 | 每次会话 |
| `IDENTITY.md` | 智能体名称、风格、表情（在引导期间创建） | 每次会话 |
| `TOOLS.md` | 关于本地工具/惯例的说明（仅作指引，不控制工具访问） | 每次会话 |
| `HEARTBEAT.md` | 可选的心跳运行小型清单 | 仅心跳 |
| `BOOT.md` | 网关重启时的可选启动清单 | 网关启动 |
| `BOOTSTRAP.md` | 一次性的首次运行仪式，完成后删除 | 仅首次运行 |
| `memory/YYYY-MM-DD*.md` | 每日记忆日志（仅追加） | 按需 |
| `MEMORY.md` | 经过整理的长期记忆 | **仅私密会话** |

> **关键纠正**：官方工作区并不包含名为
> `ROLE-COLLAB-RULES.md`、`TEAM-RULEBOOK.md`、`TEAM-DIRECTORY.md` 或
> `GROUP_MEMORY.md` 的标准 OpenClaw 文件。这些是自定义补充。
> 如果用户想要协作规则，应将其嵌入 `AGENTS.md`
> 和 `SOUL.md` 中——这才是 OpenClaw 实际每次会话都会加载的文件。

### 生成工作区文件

针对每个智能体，根据用户的团队设计生成这些文件。

**SOUL.md 模板** — 按智能体定制：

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

**AGENTS.md 模板** — 按智能体定制：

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

绑定将入站消息路由到智能体。它们按顺序求值——**首个匹配胜出**。
更具体的绑定应排在更通用的绑定之前。

每条绑定可匹配：`channel`、`accountId`、`chatType`、`peer`、`guild/team` ID。

### Discord 配置

每个 Discord 机器人 = 一个 `accountId`。将每个绑定到一个智能体：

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

### 应提的问题

1. 对于 Discord：你是否已在 Discord Developer Portal 中创建机器人账号？
2. 你想让所有智能体在同一个 guild 频道，还是分开的频道？
3. 每个智能体的账号标识符是什么？

---

## 阶段 5：协作规则

### 群聊策略

**多智能体群组协作的推荐模式**：

**编排者智能体**：`requireMention: false`（看到所有消息）
- 监控所有群组消息
- 决定何时分派任务
- 不对所有消息都响应——默认保持沉默，需要时才介入

**专家智能体**：`requireMention: true`（仅在被 @ 提及时响应）
- 每个专家有 `mentionPatterns` 以便可靠触发
- 仅在被明确呼叫时才行动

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

为每个智能体配置提及模式，以便用户可靠地召唤智能体：

```json5
// Per agent in agents.list[]:
{
  id: "coder",
  groupChat: {
    mentionPatterns: ["@coder", "@engineer", "@Coder Bot"],
  },
}
```

### 智能体间来回限制（群聊安全）

在群聊中，你还希望防止智能体之间无休止地互相回复。
这由 `session.agentToAgent.maxPingPongTurns`（范围 0–5）控制。
为保障群聊安全，设为 `0` 或 `1`。完整的智能体通信设置见阶段 6。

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

## 阶段 6：智能体间通信

OpenClaw 提供两种用于智能体间通信的原语，二者**默认均禁用**。
完整的配置细节和模式请阅读 `references/agent-communication.md`。

### 快速摘要

**1. 启用总开关**（全局，非按智能体）：
```json5
{ tools: { agentToAgent: { enabled: true, allow: ["planner", "coder", "reviewer", "writer"] } } }
```

**2. 两种通信原语**：

| 原语 | 使用场景 | 行为 |
|-----------|----------|------|
| `sessions_send` | 智能体间直接对话 | 同步，支持来回（0–5 轮） |
| `sessions_spawn` | 将任务委派给另一个智能体 | 异步、隔离会话，结果回报 |

**3. 用于 `sessions_spawn` 的按智能体允许列表**：
```json5
{ id: "planner", subagents: { allowAgents: ["coder", "reviewer", "writer"] } }
```

**4. 会话可见性** — 编排者需要 `"all"`，专家使用默认的 `"tree"`：
```json5
{ tools: { sessions: { visibility: "all" } } }  // For orchestrator only
```

**5. 循环检测** — 始终作为安全网启用：
```json5
{ tools: { loopDetection: { enabled: true, detectors: { pingPong: true, genericRepeat: true } } } }
```

### 应提的问题

1. 哪些智能体需要互相对话？（画出通信图）
2. 同步交流（`sessions_send`）还是异步委派（`sessions_spawn`）？
3. 编排者是否应向所有其他智能体派发任务？
4. 最大来回轮数？（0 = 最安全，2 = 实用，5 = 上限）

---

## 阶段 7：团队共享记忆

每个智能体都有自己隔离的工作区和记忆。**没有内置的
跨智能体共享记忆**。完整的实现细节、设置脚本和文件模板请阅读
`references/team-shared-memory.md`。

### 设计方案

创建一个共享目录，软链接到每个智能体的工作区：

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

### 为何采用此模式

- 所有智能体通过 `memory_get` 和文件工具读写——无需特殊 API
- 一个智能体的更改在下一轮即对其他智能体立即可见
- **不自动加载**到引导中——避免每次更新都使提示缓存失效
- 智能体按 AGENTS.md 指令按需读取，从而保持低 token 成本

### AGENTS.md 规则（添加到每个智能体）

```markdown
## Team Shared Memory Protocol
- Before significant tasks: read team-shared/TEAM-STATUS.md
- After completing tasks: update TEAM-STATUS.md with outcome
- For team decisions: append to TEAM-DECISIONS.md with date + rationale
- For project work: read/update team-shared/projects/<project>.md
- NEVER write private user information to team-shared files
```

### 记忆搜索的限制

`memory_search` 仅索引当前智能体的工作区。软链接目录可能不会
被索引。对共享文件请使用 `memory_get`（定向文件读取）——它始终有效。

---

## 阶段 8：记忆、运维与交付

### 记忆架构

OpenClaw 的记忆是**基于文件的 Markdown**，并带语义搜索。

**两个标准层级**（依据官方文档）：

1. **每日日志**（`memory/YYYY-MM-DD.md`）— 仅追加，记录日常决策和上下文
2. **长期记忆**（`MEMORY.md`）— 经整理的持久事实，**仅在私密会话中加载**

**智能体可用的记忆工具**：
- `memory_search` — 对已索引片段的语义检索（BM25 + 向量混合搜索）
- `memory_get` — 对特定文件/行范围的定向读取

> **关键纠正**：该文章将 `GROUP_MEMORY.md` 列为标准文件。
> 这**不是**标准的 OpenClaw 工作区文件。官方做法是：
> - `MEMORY.md` 仅在私密/主会话中加载（绝不在群组中）
> - 群聊有其自身隔离的会话状态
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

1. **模型分层**：编排者使用昂贵模型（Opus），专家使用更便宜的模型（Sonnet/Haiku）
2. **心跳预算**：保持 HEARTBEAT.md 简短，避免 token 消耗
3. **引导文件限制**：默认每个文件 `bootstrapMaxChars: 20000`，总计 `bootstrapTotalMaxChars: 150000`
4. **记忆刷写**：在压缩前启用自动刷写以保留上下文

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

### 按智能体的工具策略

每个智能体可以有自己的工具允许/拒绝列表：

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

收集完所有信息后，生成：

1. **`openclaw.json`** — 完整配置（完整模板见 `references/openclaw-team-example.json5`）
2. **工作区文件** — 每个智能体的 SOUL.md、AGENTS.md、IDENTITY.md、USER.md、TOOLS.md
3. **团队共享目录** — TEAM-KNOWLEDGE.md、TEAM-DECISIONS.md、TEAM-STATUS.md、TEAM-DIRECTORY.md
4. **软链接设置脚本** — 在每个工作区创建 `team-shared/` 软链接
5. **设置脚本** — 用于创建智能体、接入渠道、验证的 Shell 命令
6. **快速入门指南** — 如何测试团队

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

1. **"每个智能体需要自己的网关进程"** → 错误。一个网关托管所有智能体。
   多个智能体共享同一个服务器进程和配置文件。

2. **"工作区默认是沙箱化的"** → 错误。除非按智能体显式启用 `sandbox`，
   否则智能体可通过绝对路径访问其他主机位置。

3. **"TOOLS.md 控制工具访问"** → 错误。TOOLS.md 只是指引文本。
   实际工具访问由配置中的 `agents.list[].tools.allow/deny` 控制。

### 文件名误解

4. **像 `ROLE-COLLAB-RULES.md`、`TEAM-RULEBOOK.md`、`GROUP_MEMORY.md` 这样的自定义文件**
   → 它们**不是**标准的 OpenClaw 文件。把协作规则放进每次会话都加载的 `AGENTS.md`
   和 `SOUL.md`。自定义文件不会自动加载。

5. **"MEMORY.md 到处都加载"** → 错误。MEMORY.md 仅在私密/主会话中加载，
   绝不在群组上下文中。这是一种隐私保护。

### 路由误解

6. **"绑定映射 `channel + accountId → agentId`"** → 部分正确但
   过于简化。绑定可匹配 channel、accountId、chatType、peer（kind + id），
   以及 guild/team ID。它们按顺序求值，首个匹配胜出。

7. **"N 个智能体 × M 个渠道需要 N×M 条绑定"** → 不一定。你可以
   使用渠道级默认值，仅对例外情况添加特定绑定。

### 协作误解

8. **"将 agentToAgent 来回设为 0 意味着智能体无法通信"** → 它意味着
   智能体无法通过 `sessions_send` 进行回复式来回。它们仍可使用
   `sessions_spawn` 处理子智能体任务，编排者仍可在群聊中 @ 提及
   其他人。

9. **"Discord 是多智能体协作的唯一平台"** → 任何渠道都行。
   Discord 方便之处在于每个机器人都有可见身份且 @ 提及自然。
   飞书、Slack 等也支持类似模式。

---

## 参考：官方工作区文件列表

来自 docs.openclaw.ai/concepts/agent-workspace：

- `AGENTS.md` — 操作指令（每次会话加载）
- `SOUL.md` — 人设、语气、边界（每次会话加载）
- `USER.md` — 用户画像（每次会话加载）
- `IDENTITY.md` — 智能体名称/表情（在引导期间创建）
- `TOOLS.md` — 工具说明，仅作指引（每次会话加载）
- `HEARTBEAT.md` — 心跳清单（可选）
- `BOOT.md` — 启动清单（可选）
- `BOOTSTRAP.md` — 首次运行仪式（完成后删除）
- `memory/YYYY-MM-DD*.md` — 每日记忆日志
- `MEMORY.md` — 长期记忆（仅私密会话）
- `skills/` — 工作区专属技能

完整的多智能体参考请阅读：
- `references/architecture-corrections.md` — 常见误解与纠正
- `references/openclaw-team-example.json5` — 完整示例配置文件
