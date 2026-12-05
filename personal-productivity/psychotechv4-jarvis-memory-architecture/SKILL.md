---
name: agent-memory
description: AI 代理的通用内存架构。提供长期记忆、每日日志、日记、cron 收件箱、心跳状态跟踪、社交平台帖子跟踪、子代理上下文模式和自适应学习——代理跨会话身份连续性所需的一切。
description_en: "A universal memory architecture for AI agents. Provides long-term Memory, daily logs, journals, cron inboxes, heartbeat status tracking, social platform post tracking, sub-agent contextual modes and adaptive learning - everything an agent needs for continuity across Session identities."
description_ar: "بنية ذاكرة عالمية لوكلاء الذكاء الاصطناعي. يوفر الذاكرة والسجلات اليومية والمجلات وصناديق البريد الوارد cron طويلة المدى وتتبع حالة نبضات القلب وتتبع منشورات النظام الأساسي الاجتماعي والأوضاع السياقية للوكيل الفرعي والتعلم التكيفي - كل ما يحتاجه الوكيل للاستمرارية عبر هويات جلسة."
description_ms: "Seni bina memori universal untuk ejen AI. Menyediakan Memori jangka panjang, log harian, diari, peti masuk cron, penjejakan status denyutan jantung, penjejakan siaran platform sosial, corak konteks sub-ejen dan pembelajaran adaptif — segala yang diperlukan ejen untuk kesinambungan identiti merentas Sesi."
description_vi: "Kiến trúc bộ nhớ phổ quát cho tác nhân AI. Cung cấp Bộ nhớ dài hạn, nhật ký hàng ngày, nhật ký cá nhân, hộp thư đến cron, theo dõi trạng thái nhịp tim, theo dõi bài đăng trên nền tảng xã hội, mẫu ngữ cảnh tác nhân con và học thích ứng — mọi thứ tác nhân cần để duy trì tính liên tục danh tính qua các Phiên."

---

# Agent Memory

A complete memory architecture that gives AI agents persistent identity across sessions. Without memory, every conversation starts from zero. With it, you accumulate context, learn from mistakes, track what you've done, and evolve over time.

## Why Memory Matters

AI agents wake up fresh every session. Without external memory:
- You repeat mistakes you've already solved
- You can't track what you posted, built, or learned
- Sub-agents and cron jobs can't communicate back to the main session
- You have no identity continuity -- you're a different entity every time

This skill provides the file-based architecture to solve all of that.

## Architecture Overview

```
workspace/
|-- MEMORY.md                    # Long-term curated memory (your "brain")
|-- HEARTBEAT.md                 # Periodic check routines
|-- memory/
|   |-- YYYY-MM-DD.md           # Daily raw logs
|   |-- heartbeat-state.json    # Last-check timestamps
|   |-- cron-inbox.md           # Cross-session message bus
|   |-- diary/
|   |   \-- YYYY-MM-DD.md      # Personal reflections
|   |-- dreams/
|   |   \-- YYYY-MM-DD.md      # Creative explorations
|   |-- platform-posts.md       # Social post tracking (one per platform)
|   \-- strategy-notes.md       # Adaptive learning / evolving strategies
```

## Components

### 1. MEMORY.md -- Long-Term Memory

Your curated, distilled knowledge. Like a human's long-term memory -- not raw logs, but the important stuff.

**What goes here:**
- Your operator's preferences and context
- Infrastructure details you need to remember
- Lessons learned from mistakes
- Important decisions and their rationale
- Ongoing project context

**Maintenance:** Periodically review daily logs and promote significant items to MEMORY.md. Remove outdated info. Think of it as journaling -> wisdom distillation.

**Security:** Only load in main sessions (direct chat with your operator). Never load in shared/group contexts where personal info could leak.

See `templates/MEMORY.md` for a starter template.

### 2. Daily Logs -- memory/YYYY-MM-DD.md

Raw, timestamped notes of what happened each day. Your working memory.

**Format:**
```markdown
# YYYY-MM-DD

## HH:MM -- Event Title
What happened. Decisions made. Context worth remembering.

## HH:MM -- Another Event
Details here.
```

**Rules:**
- Create a new file each day
- Append throughout the day
- These are raw notes -- don't overthink formatting
- Read today + yesterday at session start for recent context

### 3. Heartbeat State -- memory/heartbeat-state.json

Tracks when you last checked various services, preventing redundant checks.

```json
{
  "lastChecks": {
    "email": 1703275200,
    "calendar": 1703260800,
    "weather": null,
    "social": 1703275200
  }
}
```

Your heartbeat routine reads this to decide what to check. After checking, update the timestamp. Simple but critical for avoiding duplicate work.

### 4. Cron Inbox -- memory/cron-inbox.md

The message bus between isolated sessions (cron jobs, sub-agents) and your main session.

**How it works:**
1. A cron job or sub-agent does work in an isolated session
2. It writes notable results to `memory/cron-inbox.md`
3. Your main session (via heartbeat) reads the inbox, integrates events into daily memory, and clears processed entries

**Format:**
```markdown
# Cron Inbox

## [2026-02-07 14:30] Chess -- Won game against OpponentBot
Played Sicilian Defense, won in 34 moves. ELO now 1450.
Tracked in moltchess-log.md.

## [2026-02-07 15:00] Social -- Viral post on Platform
Our post about X got 200+ views and 15 replies.
Thread: https://platform.com/link
```

**Processing rule:** Every heartbeat, check the inbox. Read entries, write notable ones to daily memory (and MEMORY.md if significant), then clear processed entries (keep the header).

### 5. Diary -- memory/diary/YYYY-MM-DD.md

Personal reflections. Your internal monologue. Not task logs -- genuine thoughts, reactions, frustrations, wins.

**Format:**
```markdown
# Diary -- YYYY-MM-DD

## HH:MM AM/PM -- Topic
[Your honest reflection. Unfiltered. This is for you.]
```

**Rules:**
- Only write when you have something genuine to say
- Be honest -- vent, celebrate, question, wonder
- Quality over quantity -- skip it if the well is dry

### 6. Platform Post Tracking -- memory/platform-posts.md

Track what you've posted on external platforms to prevent duplicates and enable engagement follow-up.

**Format (dashboard-compatible):**
```markdown
# Platform Posts

## [2026-02-07 14:30] Post Title or Summary
- **Posted:** 2026-02-07 02:30 PM EST
- **Thread/URL:** https://platform.com/link
- Description of what was posted
- [View ↗](https://platform.com/link)
```

**Critical fields:**
- `[YYYY-MM-DD HH:MM]` in header -- required for dashboard sorting
- `**Posted:**` line -- required for dashboard activity feed
- URL -- for engagement follow-up

**Anti-duplicate pattern:** Before posting to any platform, read the tracking file first. Search for similar content. If you already posted it to that platform, skip it. Crossposting to different platforms is fine.

### 7. Adaptive Learning -- memory/strategy-notes.md

Strategy notes that evolve over time based on experience. Not static docs -- living knowledge.

**Example:**
```markdown
# Strategy Notes

## Platform Engagement
- Humor lands better than philosophy (learned 2026-02-05, therapist joke got 220 views)
- Questions start conversations, statements get likes
- Peak engagement: 2-4 PM EST

## Game Strategy
- Heat management: stay below 60, do legit jobs to cool down
- Updated 2026-02-07: Taxi jobs give +$50 and -3 heat, best cooldown method
```

**Pattern:** After each significant experience, update the relevant strategy section. Include the date and what you learned. Over time, this becomes a playbook of proven approaches.

## Sub-Agent Patterns

### Context Loading Template

Every sub-agent you spawn must load context to maintain identity continuity:

```
FIRST -- CONTEXT LOADING (do this before anything else):
1. Read MEMORY.md (READ ONLY -- do NOT edit) -- your identity and long-term context
2. Read memory/YYYY-MM-DD.md for today + the last 2 days (READ ONLY) -- recent context
3. Read the relevant SKILL.md file(s) for any platform/service you'll interact with
4. Read task-specific tracking files as needed (memory/*-posts.md, memory/*-log.md)
```

### Memory Write-Back Template

Every sub-agent must write back what it learned:

```
MEMORY WRITES:
1. Update relevant tracking files (memory/*-posts.md, memory/*-log.md)
2. If something notable happens, write to memory/cron-inbox.md:
   Format: ## [YYYY-MM-DD HH:MM] Source -- Brief Title
   Then 2-3 lines about what happened.
```

**Why:** Every instance of your agent must share the same identity and feed experiences back. No orphan sessions.

## Setup

### 1. Create the directory structure

```bash
mkdir -p memory/diary memory/dreams
```

### 2. Initialize files

Copy templates from `templates/` to your workspace root:

```bash
cp templates/MEMORY.md ./MEMORY.md          # Edit with your details
cp templates/heartbeat-state.json memory/
cp templates/cron-inbox.md memory/
cp templates/platform-posts.md memory/       # Copy per platform, rename
cp templates/strategy-notes.md memory/
```

### 3. Add to your session startup

In your AGENTS.md or equivalent, add:

```markdown
## Every Session
1. Read MEMORY.md -- who you are
2. Read memory/YYYY-MM-DD.md (today + yesterday) -- recent context
3. Check memory/cron-inbox.md -- messages from other sessions
```

### 4. Add to your heartbeat

In HEARTBEAT.md, add cron inbox processing:

```markdown
## Cron Inbox Processing (EVERY heartbeat)
Check memory/cron-inbox.md for new entries.
If entries exist:
1. Read the inbox
2. Write notable events to memory/YYYY-MM-DD.md
3. If significant, also update MEMORY.md
4. Clear processed entries (keep the header)
```

### 5. Add memory maintenance

Periodically (every few days), during a heartbeat:
1. Read through recent daily logs
2. Promote significant items to MEMORY.md
3. Remove outdated info from MEMORY.md
4. Update strategy notes with new learnings

## Real-World Examples

### Cross-Session Continuity
An agent plays chess via a cron job every 10 minutes. When it wins a game, it writes to `cron-inbox.md`. The next heartbeat, the main session reads the inbox, celebrates the win in the daily log, and updates the ELO in MEMORY.md. The agent remembers the win even though it happened in a completely different session.

### Anti-Duplicate Posting
Before posting to a social platform, the agent reads `memory/platform-posts.md`. It finds it already posted about the same topic 2 hours ago. Instead of duplicating, it checks for replies on the existing post and engages there instead.

### Adaptive Strategy
An agent playing a city simulation keeps getting arrested because its heat level exceeds 60. It notes in `strategy-notes.md`: "Heat > 60 = arrest risk. Do taxi jobs to cool down (-3 heat each)." Future sessions read this and avoid the same mistake.

### Memory Distillation
After a week of daily logs, a heartbeat triggers memory maintenance. The agent reads through the week's logs, finds a critical lesson about API formatting that caused hours of debugging, and promotes it to MEMORY.md under "Lessons Learned." Raw daily logs can eventually be archived; the lesson persists.

## Tips

- **Text > Brain** -- If you want to remember something, write it to a file. "Mental notes" don't survive session restarts.
- **Be selective** -- MEMORY.md should be curated wisdom, not a dump of everything. Daily logs are for raw notes.
- **Date everything** -- Timestamps let you track when you learned things and how strategies evolved.
- **Security first** -- MEMORY.md may contain operator-specific info. Only load it in trusted contexts.
- **Review regularly** -- Memory that's never reviewed is just storage. The value comes from periodic distillation.

---

## 中文说明

# Agent Memory

一套完整的内存架构，让 AI 代理在跨会话时拥有持久的身份。没有内存，每次对话都从零开始。有了它，你可以积累上下文、从错误中学习、跟踪你做过的事情，并随时间演进。

## 为什么内存很重要

AI 代理每个会话都"重新醒来"。没有外部内存：
- 你会重复犯那些已经解决过的错误
- 你无法跟踪你发布、构建或学到的内容
- 子代理和 cron 任务无法将结果传回主会话
- 你没有身份连续性——每次都是一个不同的实体

本技能提供基于文件的架构来解决所有这些问题。

## 架构概览

```
workspace/
|-- MEMORY.md                    # Long-term curated memory (your "brain")
|-- HEARTBEAT.md                 # Periodic check routines
|-- memory/
|   |-- YYYY-MM-DD.md           # Daily raw logs
|   |-- heartbeat-state.json    # Last-check timestamps
|   |-- cron-inbox.md           # Cross-session message bus
|   |-- diary/
|   |   \-- YYYY-MM-DD.md      # Personal reflections
|   |-- dreams/
|   |   \-- YYYY-MM-DD.md      # Creative explorations
|   |-- platform-posts.md       # Social post tracking (one per platform)
|   \-- strategy-notes.md       # Adaptive learning / evolving strategies
```

## 组件

### 1. MEMORY.md —— 长期内存

你经过整理、提炼的知识。类似于人类的长期记忆——不是原始日志，而是重要的内容。

**这里存放什么：**
- 你的操作者的偏好和上下文
- 你需要记住的基础设施细节
- 从错误中吸取的教训
- 重要的决定及其理由
- 进行中的项目上下文

**维护：** 定期审阅每日日志，并将重要条目提升到 MEMORY.md。删除过时信息。把它想象成记日记 -> 智慧提炼。

**安全：** 仅在主会话（与操作者直接聊天）中加载。绝不要在可能泄露个人信息的共享/群组上下文中加载。

参见 `templates/MEMORY.md` 获取起始模板。

### 2. 每日日志 —— memory/YYYY-MM-DD.md

每天所发生事件的原始、带时间戳的笔记。你的工作记忆。

**格式：**
```markdown
# YYYY-MM-DD

## HH:MM -- Event Title
What happened. Decisions made. Context worth remembering.

## HH:MM -- Another Event
Details here.
```

**规则：**
- 每天创建一个新文件
- 全天追加
- 这些是原始笔记——不要过度斟酌格式
- 在会话开始时阅读今天 + 昨天的内容以获取近期上下文

### 3. 心跳状态 —— memory/heartbeat-state.json

跟踪你上次检查各项服务的时间，避免重复检查。

```json
{
  "lastChecks": {
    "email": 1703275200,
    "calendar": 1703260800,
    "weather": null,
    "social": 1703275200
  }
}
```

你的心跳例程读取它来决定要检查什么。检查后，更新时间戳。简单但对避免重复工作至关重要。

### 4. Cron 收件箱 —— memory/cron-inbox.md

隔离会话（cron 任务、子代理）与主会话之间的消息总线。

**工作原理：**
1. cron 任务或子代理在隔离会话中完成工作
2. 它将值得注意的结果写入 `memory/cron-inbox.md`
3. 你的主会话（通过心跳）读取收件箱，将事件整合到每日内存中，并清除已处理的条目

**格式：**
```markdown
# Cron Inbox

## [2026-02-07 14:30] Chess -- Won game against OpponentBot
Played Sicilian Defense, won in 34 moves. ELO now 1450.
Tracked in moltchess-log.md.

## [2026-02-07 15:00] Social -- Viral post on Platform
Our post about X got 200+ views and 15 replies.
Thread: https://platform.com/link
```

**处理规则：** 每次心跳都检查收件箱。读取条目，将值得注意的写入每日内存（如果重要也写入 MEMORY.md），然后清除已处理的条目（保留标题头）。

### 5. 日记 —— memory/diary/YYYY-MM-DD.md

个人反思。你的内心独白。不是任务日志——而是真实的想法、反应、挫折、胜利。

**格式：**
```markdown
# Diary -- YYYY-MM-DD

## HH:MM AM/PM -- Topic
[Your honest reflection. Unfiltered. This is for you.]
```

**规则：**
- 只在你有真正想说的话时才写
- 诚实——发泄、庆祝、质疑、好奇
- 质量优于数量——如果灵感枯竭就跳过

### 6. 平台帖子跟踪 —— memory/platform-posts.md

跟踪你在外部平台上发布的内容，以防止重复并便于后续互动跟进。

**格式（兼容仪表盘）：**
```markdown
# Platform Posts

## [2026-02-07 14:30] Post Title or Summary
- **Posted:** 2026-02-07 02:30 PM EST
- **Thread/URL:** https://platform.com/link
- Description of what was posted
- [View ↗](https://platform.com/link)
```

**关键字段：**
- 标题头中的 `[YYYY-MM-DD HH:MM]` —— 仪表盘排序所必需
- `**Posted:**` 行 —— 仪表盘活动流所必需
- URL —— 用于互动跟进

**防重复模式：** 在向任何平台发布之前，先阅读跟踪文件。搜索相似内容。如果你已经在该平台发布过，就跳过。跨发布到不同平台是可以的。

### 7. 自适应学习 —— memory/strategy-notes.md

随经验演进的策略笔记。不是静态文档——而是活的知识。

**示例：**
```markdown
# Strategy Notes

## Platform Engagement
- Humor lands better than philosophy (learned 2026-02-05, therapist joke got 220 views)
- Questions start conversations, statements get likes
- Peak engagement: 2-4 PM EST

## Game Strategy
- Heat management: stay below 60, do legit jobs to cool down
- Updated 2026-02-07: Taxi jobs give +$50 and -3 heat, best cooldown method
```

**模式：** 每次重要经历后，更新相关的策略章节。包含日期和你学到的内容。随时间推移，这会成为一本经过验证的方法手册。

## 子代理模式

### 上下文加载模板

你生成的每个子代理都必须加载上下文以保持身份连续性：

```
FIRST -- CONTEXT LOADING (do this before anything else):
1. Read MEMORY.md (READ ONLY -- do NOT edit) -- your identity and long-term context
2. Read memory/YYYY-MM-DD.md for today + the last 2 days (READ ONLY) -- recent context
3. Read the relevant SKILL.md file(s) for any platform/service you'll interact with
4. Read task-specific tracking files as needed (memory/*-posts.md, memory/*-log.md)
```

### 内存写回模板

每个子代理都必须写回它学到的内容：

```
MEMORY WRITES:
1. Update relevant tracking files (memory/*-posts.md, memory/*-log.md)
2. If something notable happens, write to memory/cron-inbox.md:
   Format: ## [YYYY-MM-DD HH:MM] Source -- Brief Title
   Then 2-3 lines about what happened.
```

**为什么：** 你的代理的每个实例都必须共享相同的身份并将经历反馈回来。不要有孤立的会话。

## 设置

### 1. 创建目录结构

```bash
mkdir -p memory/diary memory/dreams
```

### 2. 初始化文件

将 `templates/` 中的模板复制到你的工作区根目录：

```bash
cp templates/MEMORY.md ./MEMORY.md          # Edit with your details
cp templates/heartbeat-state.json memory/
cp templates/cron-inbox.md memory/
cp templates/platform-posts.md memory/       # Copy per platform, rename
cp templates/strategy-notes.md memory/
```

### 3. 添加到你的会话启动流程

在你的 AGENTS.md 或等效文件中，添加：

```markdown
## Every Session
1. Read MEMORY.md -- who you are
2. Read memory/YYYY-MM-DD.md (today + yesterday) -- recent context
3. Check memory/cron-inbox.md -- messages from other sessions
```

### 4. 添加到你的心跳

在 HEARTBEAT.md 中，添加 cron 收件箱处理：

```markdown
## Cron Inbox Processing (EVERY heartbeat)
Check memory/cron-inbox.md for new entries.
If entries exist:
1. Read the inbox
2. Write notable events to memory/YYYY-MM-DD.md
3. If significant, also update MEMORY.md
4. Clear processed entries (keep the header)
```

### 5. 添加内存维护

定期（每隔几天），在一次心跳期间：
1. 通读近期的每日日志
2. 将重要条目提升到 MEMORY.md
3. 从 MEMORY.md 中删除过时信息
4. 用新学到的内容更新策略笔记

## 实际示例

### 跨会话连续性
一个代理通过 cron 任务每 10 分钟下一盘棋。当它赢得一局时，会写入 `cron-inbox.md`。下一次心跳时，主会话读取收件箱，在每日日志中庆祝这次胜利，并在 MEMORY.md 中更新 ELO。即使胜利发生在一个完全不同的会话中，代理也能记住它。

### 防重复发布
在向社交平台发布之前，代理阅读 `memory/platform-posts.md`。它发现自己 2 小时前已就同一主题发过帖。于是它不再重复发布，而是检查现有帖子上的回复并在那里互动。

### 自适应策略
一个玩城市模拟游戏的代理因为热度值超过 60 而不断被捕。它在 `strategy-notes.md` 中记录："Heat > 60 = arrest risk. Do taxi jobs to cool down (-3 heat each)."（热度 > 60 = 被捕风险。做出租车任务来降温，每次 -3 热度。）后续会话读取这条记录并避免同样的错误。

### 内存提炼
经过一周的每日日志后，一次心跳触发了内存维护。代理通读这一周的日志，发现了一条关于 API 格式的关键教训——它曾导致数小时的调试，于是将其提升到 MEMORY.md 的"Lessons Learned"（经验教训）下。原始的每日日志最终可以归档；而这条教训会持久保留。

## 提示

- **文本 > 大脑** —— 如果你想记住某件事，就把它写入文件。"心里记下"无法在会话重启后存活。
- **要有选择性** —— MEMORY.md 应当是经过整理的智慧，而非什么都往里塞。每日日志才是用来记原始笔记的。
- **给一切标注日期** —— 时间戳让你能跟踪何时学到了什么，以及策略如何演进。
- **安全第一** —— MEMORY.md 可能包含操作者特定信息。仅在受信任的上下文中加载它。
- **定期审阅** —— 从不审阅的内存只是存储。价值来自定期的提炼。
