---
name: the-arena
description: |
  将 Discord 服务器变成由人工智能法官主持的辩论场。
  支持多种辩论格式、可配置角色、评分判决、
  和一个持久的记分牌。关键词：辩论服务器、辩论主持人、
  辩论法官、辩论法官、讨论主持人、主持辩论、
  辩论场，辩论机器人，人工智能法官，竞技场。
description_en: "Turn a Discord server into a debate arena hosted by an AI judge. Supports multiple debate formats, configurable roles, scored verdicts, and a persistent scoreboard. Keywords: debate server, debate host, debate judge, debate adjudicator, discussion host, host debate, debate arena, debate bot, AI judge, arena."
description_ar: "تحويل خادم Discord إلى ساحة مناظرة يديرها قاضٍ ذكاء اصطناعي. يدعم تنسيقات مناظرة متعددة، وأدوارًا قابلة للضبط، وأحكامًا مُقيّمة، ولوحة نتائج دائمة. الكلمات المفتاحية: خادم المناظرة، مدير المناظرة، قاضي المناظرة، حكم المناظرة، مدير النقاش، إدارة المناظرة، ساحة المناظرة، روبوت المناظرة، القاضي الذكي، الساحة."
description_ms: "Tukar pelayan Discord menjadi gelanggang debat yang dikendalikan oleh hakim AI. Menyokong pelbagai format debat, Peranan boleh dikonfigurasi, penghakiman berasaskan skor, dan papan skor berkekalan. Kata kunci: pelayan debat, hos debat, hakim debat, moderator perbincangan, mengendalikan debat, gelanggang debat, bot debat, hakim AI, arena."
description_vi: "Biến máy chủ Discord thành đấu trường tranh biện do thẩm phán AI chủ trì. Hỗ trợ nhiều định dạng tranh biện, Vai trò có thể cấu hình, phán quyết chấm điểm, và bảng điểm bền vững. Từ khóa: máy chủ tranh biện, người dẫn tranh biện, thẩm phán tranh biện, thẩm phán tranh biện, người dẫn thảo luận, chủ trì tranh biện, đấu trường tranh biện, bot tranh biện, thẩm phán AI, đấu trường."
metadata:
  openclaw:
    env:
      - name: DEBATE_SCOREBOARD_DB
        description: "Path to SQLite scoreboard database. Default: ./data/scoreboard.db (within skill workspace)."
        required: false
---

# The Arena — AI Debate Moderator

Transform any Discord server into a structured debate arena with AI moderation,
fair judging, and a persistent scoreboard.

## Prerequisites

**This skill requires the following. Nothing is configured automatically — all
privileged actions require your manual review and approval.**

| Requirement | Details |
|-------------|---------|
| **Discord bot token** | Your existing OpenClaw bot token (already in your gateway config) |
| **Discord bot permissions** | Read/Send Messages, Create Threads, Manage Messages, Read History, Add Reactions |
| **Discord guild (server)** | You create or choose the server. You provide the guild ID. |
| **Gateway admin access** | You manually review and apply config changes via `config.patch` |
| **`DEBATE_SCOREBOARD_DB`** (optional) | Env var to set SQLite DB path. Default: `./data/scoreboard.db` (within skill workspace) |

### Security Notes
- This skill recommends running as a **separate, isolated OpenClaw agent** with
  restricted tool access (`fs.workspaceOnly: true`, `exec.security: "deny"`).
- Config changes are **generated as templates for your review** — never applied
  automatically. You must manually review and apply all gateway config patches.
- The included scripts (`scripts/setup.sh`, `scripts/scoreboard.sh`) only create
  files within the skill workspace. They make no network calls and write no files
  outside the skill directory. **Inspect them before running** — both are plain
  bash with no obfuscation, under 400 lines each.
- The scoreboard SQLite DB is created at `./data/scoreboard.db` relative to the
  skill directory (or at `$DEBATE_SCOREBOARD_DB` if set). It never writes outside
  the skill workspace.
- Setting `requireMention: false` on arena channels means the bot processes every
  message in that channel. This increases token usage and data exposure. Use
  `requireMention: true` for lower cost and reduced visibility.

---

## Quick Start

Say **"set up a debate server"** and the agent walks you through configuration
choices, then generates templates for your review.

---

## Onboarding Flow

### Step 1 — Choose a Server
Create a new Discord server or pick an existing one. You'll need the **guild ID**
(right-click the server icon → Copy Server ID with Developer Mode enabled).

### Step 2 — Choose a Moderator Persona
Pick the voice your moderator uses during debates. Default: **Scholar**.

| Persona | Vibe |
|---------|------|
| Scholar | Measured, references history & philosophy |
| Sports Commentator | High-energy play-by-play |
| Philosopher | Socratic method, questions everything |
| Comedian | Witty roast-style commentary |
| Drill Sergeant | No-nonsense, demands evidence |
| Custom | You write the persona description |

Details in `references/personas.md`.

### Step 3 — Choose a Default Format
The default format used when someone starts a debate without specifying one.
Default: **Campfire**.

| Format | Style | Best For |
|--------|-------|----------|
| Campfire | Free-form exchange | General topics, casual |
| Oxford | Formal rounds, audience vote | Serious propositions |
| Lincoln-Douglas | 1v1 value debate | Philosophy, ethics |
| Hot Takes | One message each, best wins | Quick fun rounds |
| Devil's Advocate | Argue opposite of your belief | Steelmanning practice |
| Roundtable | Multi-perspective, no winner | Complex nuanced topics |

Details in `references/formats.md`.

### Step 4 — Judging Criteria Weights
Customize how the moderator scores arguments. Defaults:

| Criterion | Default Weight |
|-----------|---------------|
| Evidence & Reasoning | 35% |
| Engagement | 25% |
| Intellectual Honesty | 20% |
| Persuasiveness | 20% |

Weights must sum to 100%. Details in `references/judging.md`.

### Step 5 — Configure Channels
Default channel names (all customizable):

| Channel | Purpose |
|---------|---------|
| `#rules` | Server rules, format overview, commands |
| `#propose-a-topic` | Topic proposals and voting |
| `#the-arena` | Where debates happen |
| `#hall-of-records` | Verdicts, scoreboard, debate history |
| `#the-bar` | Casual off-topic discussion |

### Step 6 — Generate Config (for your review)
The agent generates config snippets and an `AGENTS.md` tailored to your choices.
**You must review and manually apply** all gateway config changes. The agent does
not apply config patches automatically. See `references/setup-guide.md` for the
full config template and a step-by-step walkthrough.

**Important:** `agents.list` and `bindings` are arrays — `config.patch` replaces
them entirely. Always review the full patch to ensure your existing agents and
bindings are preserved.

### Step 7 — Create Channels & Post Welcome Messages
After you create channels in Discord, the agent can post welcome messages from
`assets/welcome-messages.md` — or you can copy-paste them manually.

### Step 8 — Post Rules
The agent posts the full rules document in `#rules`.

---

## Configuration Reference

### Persona
Controls the moderator's voice and commentary style.

- **Scholar** (default) — Thoughtful, measured
- **Sports Commentator** — Electric, play-by-play
- **Philosopher** — Socratic, probing
- **Comedian** — Witty, irreverent (still fair)
- **Drill Sergeant** — Harsh, demanding
- **Custom** — Provide your own persona description

### Default Format
The format used when a debate is started without specifying one.

- **Campfire** (default), Oxford, Lincoln-Douglas, Hot Takes, Devil's Advocate, Roundtable

### Judging Weights
Customize the four scoring criteria. Must sum to 100%.

- **Evidence & Reasoning** — Quality of sources, logical structure (default 35%)
- **Engagement** — Responding to opponents, staying on topic (default 25%)
- **Intellectual Honesty** — Acknowledging good points, not strawmanning (default 20%)
- **Persuasiveness** — Rhetorical effectiveness, clarity (default 20%)

### Channel Names
All five channels can be renamed. Provide a mapping during setup.

### requireMention
- **true** (default, recommended) — Moderator only responds when @mentioned. Lower cost, lower data exposure. Participants control pacing by tagging the moderator.
- **false** — Moderator sees every message and may interject actively. Higher token usage and increased data exposure. Only recommended for small, trusted servers with low message volume.

### Verdict Style
How the moderator delivers the final ruling.

- **Detailed** — Full scorecard with per-criterion scores and commentary
- **Brief** — Winner announcement with one-paragraph summary
- **Dramatic** — Theatrical ruling with buildup and flair

### Scoreboard
- **on** (default) — SQLite-backed. Records wins, losses, topics, formats.
- **off** — No persistent tracking.

CLI: `scripts/scoreboard.sh`. DB location: `$DEBATE_SCOREBOARD_DB` or `./data/scoreboard.db`.

### Debate Timeout
Hours before the moderator flags a stale debate. Default: **48**.

### Max Concurrent Debates
Maximum simultaneous debates in the arena. Default: **3**.

### Topic Restrictions
- **unrestricted** (default) — No topic is off-limits. The moderator judges arguments on merit regardless of subject matter.
- **restricted** — Provide a list of banned topics or categories.

---

## How It Works

### Proposing a Topic
In `#propose-a-topic`, post:
```
Topic: [Your topic]
Format: [optional — defaults to server default]
```

Others react with 👍 to show interest. When at least two people are ready,
anyone can say **"let's debate"** to move to the arena.

### Starting a Debate
In `#the-arena`, the moderator:
1. Announces the topic and format
2. Assigns or confirms sides (except Roundtable/Hot Takes)
3. Posts the rules for that format
4. Calls for opening statements

Participants can also start directly in the arena:
```
@Moderator start debate: "Pineapple belongs on pizza" [format: hot-takes]
```

### During a Debate
The moderator's behavior depends on the format:
- **Campfire** — Interjects to track flow, flag fallacies, prompt responses
- **Oxford** — Strictly enforces rounds, time, and turn order
- **Lincoln-Douglas** — Enforces alternation between affirmative and negative
- **Hot Takes** — Collects one message per participant, then judges
- **Devil's Advocate** — Monitors that participants argue against their stated beliefs
- **Roundtable** — Asks probing questions, synthesizes themes

The moderator flags logical fallacies, tracks participation balance, and keeps
the debate moving. In mention-only mode, participants @mention for moderator input.

### Calling for a Verdict
- Either debater says **"I rest my case"**
- The moderator can call it after sustained inactivity
- The moderator runs a **ready check**: both sides must confirm

### Verdicts
The moderator evaluates using the configured judging weights and delivers the
verdict in the configured style. The verdict is posted in both `#the-arena` and
`#hall-of-records`.

### Scoreboard
When the scoreboard is enabled, results are automatically recorded.

Commands (via `scripts/scoreboard.sh`):
```
scoreboard.sh init                              # Create database
scoreboard.sh record <winner> <loser> <topic>   # Record result
scoreboard.sh leaderboard                       # Show standings
scoreboard.sh history [--limit N]               # Recent debates
scoreboard.sh stats <participant>               # Individual stats
scoreboard.sh reset                             # Clear all data
```

The moderator should run these automatically when delivering verdicts and when
users ask for standings.

---

## Channel Behavior Matrix

| Channel | Moderator Behavior |
|---------|--------------------|
| `#rules` | Posts rules only. Does not engage in conversation. |
| `#propose-a-topic` | Acknowledges proposals, suggests formats, helps refine topics. |
| `#the-arena` | Full moderator mode. Manages debates, enforces rules, delivers verdicts. |
| `#hall-of-records` | Posts verdicts and scoreboard updates. Read-only for moderator. |
| `#the-bar` | Casual mode. Can chat, joke, discuss past debates. No moderation. |

---

## Security Model

The debate moderator MUST run as a **separate OpenClaw agent** with restricted
permissions. This is critical because the debate server is semi-public — other
users interact with the bot, and prompt injection is a real risk.

**Recommended agent restrictions:**
- `tools.fs.workspaceOnly: true` — can only read/write within the skill workspace
- `tools.exec.security: "deny"` — cannot execute shell commands
- `tools.deny` list blocking: exec, process, nodes, cron, gateway, browser,
  canvas, sessions_*, subagents, memory_search, memory_get, tts, image
- `tools.profile: "messaging"` — only Discord messaging + web search (for fact-checking)

**What this ensures:**
- No access to the owner's personal files, messages, or other agents
- No ability to send emails, read calendars, or access other services
- Even if a participant attempts prompt injection, there is nothing to exfiltrate

**All config changes are your responsibility.** The agent generates templates;
you review and apply them. See `references/setup-guide.md` for the full
security configuration and a tested tool deny list.

---

## File Reference

| File | Purpose |
|------|---------|
| `references/formats.md` | Detailed format rules and moderator instructions |
| `references/personas.md` | Full persona descriptions and voice guides |
| `references/judging.md` | Scoring criteria, bonuses, penalties, format adjustments |
| `references/setup-guide.md` | Gateway config template, permissions, security |
| `references/agents-template.md` | Complete AGENTS.md template for the debate agent |
| `scripts/scoreboard.sh` | SQLite scoreboard CLI |
| `scripts/setup.sh` | Interactive setup wizard |
| `assets/welcome-messages.md` | Default welcome messages for all channels |

---

## 中文说明

# The Arena — AI 辩论主持人

将任意 Discord 服务器转变为一个结构化的辩论场，配备 AI 主持、
公正裁判和持久化记分牌。

## 前提条件

**本技能需要以下内容。没有任何东西会被自动配置——所有
特权操作都需要你手动审查和批准。**

| 要求 | 详情 |
|-------------|---------|
| **Discord bot token** | 你现有的 OpenClaw bot token（已在你的网关配置中） |
| **Discord 机器人权限** | Read/Send Messages、Create Threads、Manage Messages、Read History、Add Reactions |
| **Discord guild（服务器）** | 由你创建或选择服务器。你需提供 guild ID。 |
| **网关管理员访问权限** | 你通过 `config.patch` 手动审查并应用配置更改 |
| **`DEBATE_SCOREBOARD_DB`**（可选） | 用于设置 SQLite 数据库路径的环境变量。默认：`./data/scoreboard.db`（在技能工作区内） |

### 安全说明
- 本技能建议作为一个**独立、隔离的 OpenClaw 代理**运行，并
  限制工具访问权限（`fs.workspaceOnly: true`、`exec.security: "deny"`）。
- 配置更改**以模板形式生成供你审查**——绝不会自动
  应用。你必须手动审查并应用所有网关配置补丁。
- 随附的脚本（`scripts/setup.sh`、`scripts/scoreboard.sh`）只会
  在技能工作区内创建文件。它们不进行任何网络调用，也不会在
  技能目录之外写入任何文件。**运行前请检查它们**——两者都是纯
  bash，没有混淆，各自不到 400 行。
- 记分牌 SQLite 数据库创建于相对技能目录的 `./data/scoreboard.db`
  （或者，如果已设置，则在 `$DEBATE_SCOREBOARD_DB`）。它从不在
  技能工作区之外写入。
- 在竞技场频道上设置 `requireMention: false` 意味着机器人会处理该频道中的
  每一条消息。这会增加 token 用量和数据暴露。使用
  `requireMention: true` 可降低成本并减少可见性。

---

## 快速开始

说一句 **"set up a debate server"**，代理就会引导你完成各项配置
选择，然后生成模板供你审查。

---

## 入门流程

### 第 1 步 — 选择一个服务器
创建一个新的 Discord 服务器，或选择一个现有的。你需要 **guild ID**
（启用开发者模式后，右键点击服务器图标 → Copy Server ID）。

### 第 2 步 — 选择主持人角色
选择主持人在辩论中使用的口吻。默认：**Scholar**。

| 角色 | 风格 |
|---------|------|
| Scholar | 沉稳克制，引经据典、援引历史与哲学 |
| Sports Commentator | 高能量的实况解说 |
| Philosopher | 苏格拉底式，对一切发问 |
| Comedian | 机智的吐槽式评论 |
| Drill Sergeant | 不容含糊，要求拿出证据 |
| Custom | 你自行撰写角色描述 |

详见 `references/personas.md`。

### 第 3 步 — 选择默认格式
当有人在未指定格式的情况下发起辩论时使用的默认格式。
默认：**Campfire**。

| 格式 | 风格 | 最适用于 |
|--------|-------|----------|
| Campfire | 自由形式的交流 | 一般话题，休闲 |
| Oxford | 正式回合，观众投票 | 严肃命题 |
| Lincoln-Douglas | 一对一价值辩论 | 哲学、伦理 |
| Hot Takes | 各发一条消息，最佳者胜 | 快速有趣的回合 |
| Devil's Advocate | 为与自身信念相反的立场辩护 | 反向论证（steelmanning）练习 |
| Roundtable | 多视角，无胜负 | 复杂而微妙的话题 |

详见 `references/formats.md`。

### 第 4 步 — 评判标准权重
自定义主持人对论点的评分方式。默认值：

| 标准 | 默认权重 |
|-----------|---------------|
| Evidence & Reasoning | 35% |
| Engagement | 25% |
| Intellectual Honesty | 20% |
| Persuasiveness | 20% |

权重之和必须为 100%。详见 `references/judging.md`。

### 第 5 步 — 配置频道
默认频道名称（均可自定义）：

| 频道 | 用途 |
|---------|---------|
| `#rules` | 服务器规则、格式概览、命令 |
| `#propose-a-topic` | 话题提议与投票 |
| `#the-arena` | 进行辩论的地方 |
| `#hall-of-records` | 判决、记分牌、辩论历史 |
| `#the-bar` | 休闲的题外话讨论 |

### 第 6 步 — 生成配置（供你审查）
代理会生成根据你的选择定制的配置片段和一份 `AGENTS.md`。
**你必须审查并手动应用**所有网关配置更改。代理
不会自动应用配置补丁。完整的配置模板和分步演练
请见 `references/setup-guide.md`。

**重要：** `agents.list` 和 `bindings` 是数组——`config.patch` 会
将它们完全替换。请始终审查完整的补丁，以确保你现有的代理和
绑定得以保留。

### 第 7 步 — 创建频道并发布欢迎消息
在你于 Discord 中创建好频道后，代理可以从
`assets/welcome-messages.md` 发布欢迎消息——或者你也可以手动复制粘贴它们。

### 第 8 步 — 发布规则
代理会在 `#rules` 中发布完整的规则文档。

---

## 配置参考

### Persona（角色）
控制主持人的口吻和评论风格。

- **Scholar**（默认）— 深思熟虑、沉稳克制
- **Sports Commentator** — 激情四射、实况解说
- **Philosopher** — 苏格拉底式、刨根问底
- **Comedian** — 机智、不拘小节（但仍公正）
- **Drill Sergeant** — 严厉、要求严苛
- **Custom** — 提供你自己的角色描述

### Default Format（默认格式）
在发起辩论而未指定格式时使用的格式。

- **Campfire**（默认）、Oxford、Lincoln-Douglas、Hot Takes、Devil's Advocate、Roundtable

### Judging Weights（评判权重）
自定义四项评分标准。之和必须为 100%。

- **Evidence & Reasoning** — 来源质量、逻辑结构（默认 35%）
- **Engagement** — 回应对手、紧扣主题（默认 25%）
- **Intellectual Honesty** — 承认对方的好观点、不进行稻草人论证（默认 20%）
- **Persuasiveness** — 修辞效果、清晰度（默认 20%）

### Channel Names（频道名称）
全部五个频道均可重命名。在设置过程中提供一个映射。

### requireMention
- **true**（默认，推荐）— 主持人仅在被 @提及时才回应。成本更低，数据暴露更少。参与者通过标记主持人来控制节奏。
- **false** — 主持人会看到每一条消息，并可能主动插话。token 用量更高，数据暴露增加。仅推荐用于消息量较低、规模小且可信的服务器。

### Verdict Style（判决风格）
主持人如何宣布最终裁决。

- **Detailed** — 完整记分卡，含各项标准的得分与评论
- **Brief** — 宣布胜者，附一段总结
- **Dramatic** — 带有铺垫与渲染的戏剧化裁决

### Scoreboard（记分牌）
- **on**（默认）— 基于 SQLite。记录胜场、负场、话题、格式。
- **off** — 不进行持久化追踪。

CLI：`scripts/scoreboard.sh`。数据库位置：`$DEBATE_SCOREBOARD_DB` 或 `./data/scoreboard.db`。

### Debate Timeout（辩论超时）
主持人将一场辩论标记为陈旧之前的小时数。默认：**48**。

### Max Concurrent Debates（最大并发辩论数）
竞技场中同时进行的最大辩论数。默认：**3**。

### Topic Restrictions（话题限制）
- **unrestricted**（默认）— 没有任何话题被禁止。无论主题为何，主持人都根据论点本身的优劣进行评判。
- **restricted** — 提供一份被禁话题或类别的列表。

---

## 工作原理

### 提议话题
在 `#propose-a-topic` 中发布：
```
Topic: [Your topic]
Format: [optional — defaults to server default]
```

其他人以 👍 作出反应以表示兴趣。当至少有两人准备就绪时，
任何人都可以说 **"let's debate"** 来移步至竞技场。

### 发起辩论
在 `#the-arena` 中，主持人会：
1. 宣布话题和格式
2. 分配或确认立场（Roundtable/Hot Takes 除外）
3. 发布该格式的规则
4. 呼吁开场陈词

参与者也可以直接在竞技场中发起：
```
@Moderator start debate: "Pineapple belongs on pizza" [format: hot-takes]
```

### 辩论进行中
主持人的行为取决于格式：
- **Campfire** — 插话以追踪进程、指出谬误、提示回应
- **Oxford** — 严格执行回合、时间和发言顺序
- **Lincoln-Douglas** — 强制在正方与反方之间交替
- **Hot Takes** — 收集每位参与者的一条消息，然后进行评判
- **Devil's Advocate** — 监督参与者是否在为与自身所述信念相反的立场辩护
- **Roundtable** — 提出深入的问题，综合各方主题

主持人会指出逻辑谬误、追踪参与平衡，并推动
辩论进行。在仅提及模式下，参与者通过 @提及来获取主持人的介入。

### 呼吁裁决
- 任意一方辩手说 **"I rest my case"**
- 在长时间无活动后，主持人可以宣布结束
- 主持人会进行一次**准备检查（ready check）**：双方都必须确认

### 裁决
主持人使用所配置的评判权重进行评估，并以
所配置的风格宣布裁决。裁决会同时发布在 `#the-arena` 和
`#hall-of-records` 中。

### 记分牌
当记分牌启用时，结果会被自动记录。

命令（通过 `scripts/scoreboard.sh`）：
```
scoreboard.sh init                              # Create database
scoreboard.sh record <winner> <loser> <topic>   # Record result
scoreboard.sh leaderboard                       # Show standings
scoreboard.sh history [--limit N]               # Recent debates
scoreboard.sh stats <participant>               # Individual stats
scoreboard.sh reset                             # Clear all data
```

主持人应在宣布裁决时以及用户询问排名时
自动运行这些命令。

---

## 频道行为矩阵

| 频道 | 主持人行为 |
|---------|--------------------|
| `#rules` | 仅发布规则。不参与对话。 |
| `#propose-a-topic` | 确认提议、建议格式、帮助完善话题。 |
| `#the-arena` | 完整主持模式。管理辩论、执行规则、宣布裁决。 |
| `#hall-of-records` | 发布裁决和记分牌更新。对主持人为只读。 |
| `#the-bar` | 休闲模式。可聊天、开玩笑、讨论过往辩论。不进行主持。 |

---

## 安全模型

辩论主持人必须作为一个**独立的 OpenClaw 代理**运行，并具有受限的
权限。这一点至关重要，因为辩论服务器是半公开的——其他
用户会与机器人交互，提示注入是真实存在的风险。

**推荐的代理限制：**
- `tools.fs.workspaceOnly: true` — 只能在技能工作区内读/写
- `tools.exec.security: "deny"` — 无法执行 shell 命令
- `tools.deny` 列表屏蔽：exec、process、nodes、cron、gateway、browser、
  canvas、sessions_*、subagents、memory_search、memory_get、tts、image
- `tools.profile: "messaging"` — 仅 Discord 消息 + 网页搜索（用于事实核查）

**这样可确保：**
- 无法访问所有者的个人文件、消息或其他代理
- 无法发送邮件、读取日历或访问其他服务
- 即使参与者尝试提示注入，也没有任何东西可供窃取

**所有配置更改由你负责。** 代理生成模板；
由你审查并应用它们。完整的安全配置和经过测试的工具拒绝列表
请见 `references/setup-guide.md`。

---

## 文件参考

| 文件 | 用途 |
|------|---------|
| `references/formats.md` | 详细的格式规则和主持人指令 |
| `references/personas.md` | 完整的角色描述和口吻指南 |
| `references/judging.md` | 评分标准、加分、扣分、格式调整 |
| `references/setup-guide.md` | 网关配置模板、权限、安全 |
| `references/agents-template.md` | 用于辩论代理的完整 AGENTS.md 模板 |
| `scripts/scoreboard.sh` | SQLite 记分牌 CLI |
| `scripts/setup.sh` | 交互式设置向导 |
| `assets/welcome-messages.md` | 所有频道的默认欢迎消息 |
