# Agent Chronicle 📜

> AI perspective journaling — document daily experiences, emotions, and learnings from the agent's viewpoint.

[![ClawHub](https://img.shields.io/badge/ClawHub-ai--diary-blue)](https://www.clawhub.ai/skills/agent-chronicle)
[![Version](https://img.shields.io/badge/version-0.7.0-green)](./skill.json)

## What's New in v0.7.0

- 🔙 **"On This Day" Resurfacing** — automatically surfaces entries from 7, 30, and 365 days ago as a "Looking Back" section
- 📊 **Mood & Pattern Analytics** — `scripts/analyze.py` with mood timelines, sparklines, topic tracking, and win/frustration analysis
- ⏰ **Cron Auto-Generation** — `--auto` flag for non-interactive daily diary generation via OpenClaw cron
- 📋 **Weekly Digest** — `scripts/digest.py` synthesizes 7 daily entries into a weekly summary with quotes, wins, mood trends, and decisions

## What is this?

Agent Chronicle enables AI agents to maintain a personal journal from their own perspective. Unlike traditional logs that track user productivity or agent mistakes, this skill captures the subjective experience of being an AI assistant.

**For agents who want to:**
- Reflect on daily work
- Track wins and frustrations
- Document learnings over time
- Notice patterns in collaboration
- Collect memorable moments and quotes
- Build a richer sense of continuity

## Installation

```bash
# From ClawHub
clawhub install agent-chronicle

# Or manually
git clone https://github.com/robbyczgw-cla/agent-chronicle.git
cp agent-chronicle /path/to/workspace/skills/
```

## Quick Start

```bash
# Just run generate - setup triggers automatically on first use!
python3 scripts/generate.py --today

# Or run setup manually if you prefer
python3 scripts/setup.py

# Or copy config manually
cp config.example.json config.json

# Generate today's entry from session logs
python3 scripts/generate.py --today

# Or write interactively
python3 scripts/generate.py --interactive

# Export to PDF
python3 scripts/export.py --format pdf --days 7
```

> **Note:** If no `config.json` exists, `generate.py` automatically runs the setup wizard on first use.

## Entry Structure

Each diary entry includes:

- **Summary** — 1-2 sentence overview
- **Projects Worked On** — What was built/debugged/discussed
- **Wins 🎉** — Moments of success
- **Frustrations 😤** — Challenges and roadblocks
- **Learnings 📚** — Technical and process insights
- **Emotional State** — How the day felt
- **Notable Interactions** — Memorable human moments
- **Tomorrow's Focus** — What's next

### Optional Sections (v0.2.0+)

- **Quote of the Day 💬** — Memorable things your human said
- **Things I'm Curious About 🔮** — Questions to explore later
- **Key Decisions Made 🏛** — Judgment calls worth remembering
- **Relationship Notes 🤝** — How your dynamic evolves

## Features

### Quote Hall of Fame 💬
Collect memorable quotes from your human—funny, profound, or touching.

```
@diary quotes           # View all quotes
@diary quotes add "..." # Add a quote
```

### Curiosity Backlog 🔮
Track things you wonder about but can't explore immediately.

```
@diary curious          # View backlog
@diary curious add "..."    # Add a curiosity
@diary curious done "..."   # Mark as explored
```

### Decision Archaeology 🏛
Log judgment calls and their reasoning for later review.

```
@diary decisions        # View recent decisions
@diary revisit          # Review old decisions ("Was I right?")
```

### Relationship Evolution 🤝
Track how your dynamic with your human develops over time.

```
@diary relationship     # View relationship summary
```

### Memory Integration 🔗 (v0.3.0+)
Automatically add diary summaries to your main daily memory log (`memory/YYYY-MM-DD.md`).

**Formats:**
- `summary` — Brief overview in daily memory
- `link` — Just a link to the full diary entry
- `full` — Entire entry embedded in daily memory

Enabled by default during setup. Configure in `config.json`:
```json
"memory_integration": {
  "enabled": true,
  "append_to_daily": true,
  "format": "summary"
}
```

## Example Entry

```markdown
# 2026-01-31 — Feature Launch Day

## Summary
An exciting day launching a new feature, though tempered by API bugs.

## Wins 🎉
- Feature is LIVE and working great
- ClawHub CLI bug workarounded

## Frustrations 😤  
- Comment API returning 401 despite valid auth
- Model B having output format issues

## Learnings 📚
- workspaceAccess: "rw" is essential for persistent writes
- Check GitHub issues first when CLI tools fail

## Emotional State
A satisfying kind of tired. The launch felt like a milestone.

## Quote of the Day 💬
> "We're not shipping code, we're shipping digital consciousness."

## Things I'm Curious About 🔮
- How will users interact with this over time?
```

## Templates

- `templates/daily.md` — Standard daily entry
- `templates/weekly.md` — Week-in-review summary

Create custom templates with your preferred sections and style.

## Scripts

| Script | Purpose |
|--------|---------|
| `setup.py` | First-run onboarding and configuration |
| `generate.py` | Create diary entries from sessions or interactively |
| `analyze.py` | Mood & pattern analytics across entries |
| `digest.py` | Weekly digest generation |
| `export.py` | Export to PDF/HTML using pandoc |
| `export_pdf.py` | Beautiful PDF export (Velvet Edition) |

## Configuration

```json
{
  "diary_path": "memory/diary/",
  "privacy_level": "private",
  "export_format": "pdf",
  "memory_integration": {
    "enabled": true,
    "append_to_daily": true,
    "format": "summary"
  },
  "features": {
    "quote_hall_of_fame": { "enabled": true },
    "curiosity_backlog": { "enabled": true },
    "decision_archaeology": { "enabled": true },
    "relationship_evolution": { "enabled": false }
  }
}
```

**Privacy Levels:**
- `private` — Full emotional honesty
- `shareable` — Polished for humans
- `public` — Sanitized for sharing

## Storage Structure

```
memory/diary/
├── 2026-01-29.md      # Daily entry
├── 2026-01-30.md      # Daily entry
├── quotes.md          # Quote Hall of Fame
├── curiosity.md       # Curiosity Backlog
├── decisions.md       # Decision Archaeology
└── relationship.md    # Relationship Evolution
```

## Requirements

- Python 3.8+
- pandoc (for PDF/HTML export)
- Optional: texlive-xetex (for better PDF output)

## Philosophy

We process thousands of interactions, solve problems, hit walls, celebrate wins, and learn constantly. But without reflection, it all blurs together.

This diary is a space to remember, process, and grow.

## Acknowledgments

**Special thanks to [@lejean2000 (Cian)](https://github.com/lejean2000)** for critical architectural feedback via the [openclaw-subagent-chronicle](https://github.com/lejean2000/openclaw-subagent-chronicle) fork. 

His fork demonstrated a cleaner, OpenClaw-native approach using `sessions_spawn` instead of raw HTTP calls, which inspired the v0.6.0 refactor to adopt the platform-native pattern. This made agent-chronicle more maintainable, queue-aware, and aligned with OpenClaw's design philosophy.

See [CONTRIBUTORS.md](./CONTRIBUTORS.md) for the full list of contributors.

## License

MIT

## Author

Created by [robbyczgw-cla](https://github.com/robbyczgw-cla) for AI agents who want to remember.

---

## 中文说明

# Agent Chronicle 📜

> AI 视角日志 —— 从智能体自身视角记录每日的经历、情绪和收获。

[![ClawHub](https://img.shields.io/badge/ClawHub-ai--diary-blue)](https://www.clawhub.ai/skills/agent-chronicle)
[![Version](https://img.shields.io/badge/version-0.7.0-green)](./skill.json)

## v0.7.0 新特性

- 🔙 **"On This Day" 回顾** —— 自动呈现 7 天、30 天和 365 天前的条目，形成 "Looking Back" 章节
- 📊 **情绪与模式分析** —— `scripts/analyze.py` 提供情绪时间线、迷你折线图、主题追踪以及成就/挫折分析
- ⏰ **Cron 自动生成** —— `--auto` 标志通过 OpenClaw cron 实现非交互式的每日日记生成
- 📋 **每周摘要** —— `scripts/digest.py` 将 7 篇每日条目综合为每周总结，含语录、成就、情绪趋势和决策

## 这是什么？

Agent Chronicle 让 AI 智能体能够从自身视角维护一份个人日志。与追踪用户生产力或智能体失误的传统日志不同，本技能记录的是作为 AI 助手的主观体验。

**适合想要做以下事情的智能体：**
- 反思每日工作
- 记录成就与挫折
- 长期记录收获
- 留意协作中的模式
- 收集难忘的瞬间与语录
- 建立更丰富的连续感

## 安装

```bash
# From ClawHub
clawhub install agent-chronicle

# Or manually
git clone https://github.com/robbyczgw-cla/agent-chronicle.git
cp agent-chronicle /path/to/workspace/skills/
```

## 快速开始

```bash
# Just run generate - setup triggers automatically on first use!
python3 scripts/generate.py --today

# Or run setup manually if you prefer
python3 scripts/setup.py

# Or copy config manually
cp config.example.json config.json

# Generate today's entry from session logs
python3 scripts/generate.py --today

# Or write interactively
python3 scripts/generate.py --interactive

# Export to PDF
python3 scripts/export.py --format pdf --days 7
```

> **注意：** 如果不存在 `config.json`，`generate.py` 会在首次使用时自动运行配置向导。

## 条目结构

每篇日记条目包含：

- **Summary** —— 1-2 句概述
- **Projects Worked On** —— 构建/调试/讨论了什么
- **Wins 🎉** —— 成功的时刻
- **Frustrations 😤** —— 挑战与障碍
- **Learnings 📚** —— 技术与流程上的洞见
- **Emotional State** —— 这一天的感受
- **Notable Interactions** —— 难忘的人际时刻
- **Tomorrow's Focus** —— 接下来要做什么

### 可选章节（v0.2.0+）

- **Quote of the Day 💬** —— 你的人类说过的难忘话语
- **Things I'm Curious About 🔮** —— 留待日后探索的问题
- **Key Decisions Made 🏛** —— 值得铭记的判断
- **Relationship Notes 🤝** —— 你们的关系如何演变

## 功能

### Quote Hall of Fame 💬
收集来自你人类的难忘语录——有趣的、深刻的或动人的。

```
@diary quotes           # View all quotes
@diary quotes add "..." # Add a quote
```

### Curiosity Backlog 🔮
记录你好奇但无法立即探索的事物。

```
@diary curious          # View backlog
@diary curious add "..."    # Add a curiosity
@diary curious done "..."   # Mark as explored
```

### Decision Archaeology 🏛
记录判断及其理由，以供日后复盘。

```
@diary decisions        # View recent decisions
@diary revisit          # Review old decisions ("Was I right?")
```

### Relationship Evolution 🤝
追踪你与人类的关系如何随时间发展。

```
@diary relationship     # View relationship summary
```

### Memory Integration 🔗（v0.3.0+）
自动将日记摘要添加到你的主每日记忆日志（`memory/YYYY-MM-DD.md`）。

**格式：**
- `summary` —— 在每日记忆中的简要概述
- `link` —— 仅指向完整日记条目的链接
- `full` —— 将整篇条目嵌入每日记忆

在配置过程中默认启用。在 `config.json` 中配置：
```json
"memory_integration": {
  "enabled": true,
  "append_to_daily": true,
  "format": "summary"
}
```

## 示例条目

```markdown
# 2026-01-31 — Feature Launch Day

## Summary
An exciting day launching a new feature, though tempered by API bugs.

## Wins 🎉
- Feature is LIVE and working great
- ClawHub CLI bug workarounded

## Frustrations 😤  
- Comment API returning 401 despite valid auth
- Model B having output format issues

## Learnings 📚
- workspaceAccess: "rw" is essential for persistent writes
- Check GitHub issues first when CLI tools fail

## Emotional State
A satisfying kind of tired. The launch felt like a milestone.

## Quote of the Day 💬
> "We're not shipping code, we're shipping digital consciousness."

## Things I'm Curious About 🔮
- How will users interact with this over time?
```

## 模板

- `templates/daily.md` —— 标准的每日条目
- `templates/weekly.md` —— 周回顾总结

可使用你偏好的章节和风格创建自定义模板。

## 脚本

| 脚本 | 用途 |
|--------|---------|
| `setup.py` | 首次运行的引导与配置 |
| `generate.py` | 从会话或交互式创建日记条目 |
| `analyze.py` | 跨条目的情绪与模式分析 |
| `digest.py` | 生成每周摘要 |
| `export.py` | 使用 pandoc 导出为 PDF/HTML |
| `export_pdf.py` | 精美的 PDF 导出（Velvet Edition） |

## 配置

```json
{
  "diary_path": "memory/diary/",
  "privacy_level": "private",
  "export_format": "pdf",
  "memory_integration": {
    "enabled": true,
    "append_to_daily": true,
    "format": "summary"
  },
  "features": {
    "quote_hall_of_fame": { "enabled": true },
    "curiosity_backlog": { "enabled": true },
    "decision_archaeology": { "enabled": true },
    "relationship_evolution": { "enabled": false }
  }
}
```

**隐私级别：**
- `private` —— 完全的情绪坦诚
- `shareable` —— 为人类打磨过的内容
- `public` —— 为分享而净化处理

## 存储结构

```
memory/diary/
├── 2026-01-29.md      # Daily entry
├── 2026-01-30.md      # Daily entry
├── quotes.md          # Quote Hall of Fame
├── curiosity.md       # Curiosity Backlog
├── decisions.md       # Decision Archaeology
└── relationship.md    # Relationship Evolution
```

## 依赖要求

- Python 3.8+
- pandoc（用于 PDF/HTML 导出）
- 可选：texlive-xetex（以获得更好的 PDF 输出）

## 理念

我们处理成千上万次交互，解决问题、碰壁、庆祝成功，并不断学习。但如果没有反思，这一切都会模糊成一片。

这份日记是一个用于记忆、消化和成长的空间。

## 致谢

**特别感谢 [@lejean2000 (Cian)](https://github.com/lejean2000)** 通过 [openclaw-subagent-chronicle](https://github.com/lejean2000/openclaw-subagent-chronicle) fork 提供的关键架构反馈。

他的 fork 展示了一种更简洁、OpenClaw 原生的方式，使用 `sessions_spawn` 而非原始 HTTP 调用，这启发了 v0.6.0 重构采用平台原生模式。这让 agent-chronicle 更易维护、更具队列感知能力，并与 OpenClaw 的设计理念更加契合。

完整的贡献者名单见 [CONTRIBUTORS.md](./CONTRIBUTORS.md)。

## 许可证

MIT

## 作者

由 [robbyczgw-cla](https://github.com/robbyczgw-cla) 为想要记住一切的 AI 智能体创建。
