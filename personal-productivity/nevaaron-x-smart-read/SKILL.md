---
name: x-twitter
description: |
  Personal X (Twitter) 分析——时间线参与度、提及、关注者跟踪、
  通过 X API v2 阅读任何推文/话题、书签和组合简报。
  通过持久的本地商店和每日预算保护来优化成本。
description_en: "Personal X (Twitter) analytics—timeline engagement, mentions, follower tracking, read any tweet/thread, bookmarks, and combined briefings via X API v2. Optimize costs with a persistent local store and daily budget guards."
description_ar: "تحليل Personal X (Twitter) — تفاعل الجدول الزمني والإشارات وتتبع المتابعين، وقراءة أي تغريدة/موضوع عبر X API v2، والعلامات المرجعية والموجزات المجمّعة. حسّن التكلفة عبر مخزن محلي دائم وحمايات ميزانية يومية."
description_ms: "Analisis X (Twitter) Peribadi — penglibatan garis masa, sebutan, pemantauan pengikut, baca mana-mana tweet/topik melalui X API v2, penanda buku dan ringkasan gabungan. Optimumkan kos melalui storan setempat berterusan dan perlindungan bajet harian."
description_vi: "Personal X (Twitter) Analytics — theo dõi mức độ tương tác timeline, lượt đề cập, người theo dõi, đọc bất kỳ tweet/chủ đề nào qua X API v2, dấu trang và bản tóm tắt tổng hợp. Tối ưu chi phí với kho lưu trữ cục bộ bền vững và bảo vệ ngân sách hàng ngày."
metadata: {"openclaw":{"emoji":"𝕏","requires":{"bins":["uv"]}}}
---

# X (Twitter) Personal Analytics

Monitor your X account — posts, engagement, mentions, followers. Read any tweet. Built for daily briefings and accountability.

## Triggers

Use this skill when the user asks about:
- Their X / Twitter posts, timeline, or engagement
- Mentions, replies, or who's talking about them on X
- Follower count, profile stats, follower growth
- "What's happening on my X?" / "How are my posts doing?"
- "Check my Twitter mentions" / "Any new replies?"
- Morning briefing / daily social media summary
- "Am I on X too much?" / accountability check
- Reading a specific tweet or thread (user sends a tweet URL)
- "What did @someone say?" / reading other people's tweets
- Bookmarking or saving tweets for later
- X/Twitter analytics or performance

## Prerequisites

Run setup first (imports credentials from `~/.openclaw/.env` or prompts interactively):
```bash
uv run scripts/x_setup.py
```

## Commands

### Briefing — combined morning summary

```bash
# Full briefing: your posts + mentions + profile (last 24h, ~$0.02)
uv run scripts/x_briefing.py

# Custom lookback period
uv run scripts/x_briefing.py --hours 48

# Preview cost
uv run scripts/x_briefing.py --dry-run
```

### Timeline — your posts + engagement

```bash
# Recent posts with engagement metrics
uv run scripts/x_timeline.py recent

# Last 5 posts
uv run scripts/x_timeline.py recent --max 5

# Posts from last 24 hours
uv run scripts/x_timeline.py recent --hours 24

# Top posts by engagement (from local store, no API call)
uv run scripts/x_timeline.py top --days 7

# Refresh metrics for a specific tweet
uv run scripts/x_timeline.py refresh TWEET_ID

# Accountability check — are they on X right now?
uv run scripts/x_timeline.py activity
```

### Mentions — who's talking to/about you

```bash
# Recent mentions
uv run scripts/x_mentions.py recent

# Mentions from last 24 hours
uv run scripts/x_mentions.py recent --hours 24

# Mentions with context (shows what they replied to — costs extra)
uv run scripts/x_mentions.py recent --context
```

### Read — fetch any tweet or thread

```bash
# Read a tweet by URL
uv run scripts/x_read.py https://x.com/user/status/123456

# Read by bare ID
uv run scripts/x_read.py 123456

# Fetch full thread
uv run scripts/x_read.py 123456 --thread

# Preview cost
uv run scripts/x_read.py --dry-run https://x.com/user/status/123456
```

### Bookmarks — save and manage

```bash
# List your bookmarks
uv run scripts/x_bookmarks.py list

# Bookmark a post
uv run scripts/x_bookmarks.py add TWEET_ID

# Remove a bookmark
uv run scripts/x_bookmarks.py remove TWEET_ID
```

### User Profile — stats + follower tracking

```bash
# Your profile stats
uv run scripts/x_user.py me

# Track follower changes over time
uv run scripts/x_user.py me --track

# Look up another user
uv run scripts/x_user.py lookup someuser
```

### Setup & Spend

```bash
# Validate credentials
uv run scripts/x_setup.py --check

# Show config (secrets redacted)
uv run scripts/x_setup.py --show

# Weekly spend summary
uv run scripts/x_setup.py --spend-report

# 30-day spend report
uv run scripts/x_setup.py --spend-report --days 30

# Set budget mode
uv run scripts/x_setup.py --budget-mode relaxed

# Print version
uv run scripts/x_setup.py --version
```

### Cost Control Flags (all scripts)

```bash
# Preview cost without making the API call
uv run scripts/x_timeline.py --dry-run recent

# Override budget guard
uv run scripts/x_timeline.py --force recent

# Skip all budget checks and warnings
uv run scripts/x_timeline.py --no-budget recent
```

## Workflows

### Morning Brief
```bash
uv run scripts/x_briefing.py
```
Single command replaces running timeline + mentions + user separately. Costs ~$0.02.

### Accountability Check
```bash
uv run scripts/x_timeline.py activity
```
Use this when the user should be working — it shows when they last posted and how active they've been. Nudge them if they're spending too much time on X.

### Weekly Review
```bash
uv run scripts/x_timeline.py top --days 7
uv run scripts/x_user.py me --track
```

## Agent Guidelines — READ THIS BEFORE CALLING ANY COMMAND

**Every command costs real money.** The X API charges per request. Follow these rules to minimize spend:

### Rules

1. **Never call the same command twice in one conversation** unless the user explicitly asks for fresh data. The scripts cache locally — if you already ran `recent` this session, just reference those results.
2. **Prefer `top` over `recent` for repeat questions.** `top` reads from the local store for free ($0). `recent` hits the API ($0.005).
3. **Don't use `--context` on mentions by default.** It costs an extra $0.005 per reply thread it fetches. Only add it if the user specifically asks "what were they replying to?"
4. **Use `--max 5` for quick checks.** Default is 10-20. If the user just wants a summary, pull fewer.
5. **Use `--hours 24` for briefings.** Don't pull the full timeline when they just want "what happened today."
6. **Never run all scripts unprompted.** If the user asks "what's happening on my X?", use `x_briefing.py` instead of running 3 separate commands.
7. **For accountability checks, use `activity` only.** It's a single API call. Don't also pull mentions and profile — that triples the cost.
8. **`top` and `refresh` are your friends.** `top` is free (local data). `refresh TWEET_ID` updates just one tweet ($0.005) — use it when they ask "how's my last post doing?" instead of re-pulling the whole timeline.
9. **Watch the daily spend total.** Every command output shows "Today's spend: $X.XXX". If it's approaching the budget limit, tell the user before making more calls.
10. **Never loop or retry on your own.** If a command fails (402, rate limit, etc.), report the error. Don't retry automatically.
11. **x_read.py caches tweets** — if the user asks about the same tweet again, it's already in the local store. No need to re-fetch.
12. **Use x_briefing.py for morning briefings** instead of running timeline + mentions + user separately. It's cheaper ($0.02 vs $0.02 for 3 separate commands) and cleaner output.

### Cost Reference

| Action | Cost | When to use |
|--------|------|-------------|
| `x_briefing.py` | $0.02 | Morning briefing — one command does it all |
| `recent` | $0.005 | Once per briefing, or when user asks for new posts |
| `top` | **$0** | Anytime — serves from local store |
| `activity` | $0.005 | Accountability check, once per session max |
| `refresh ID` | $0.005 | User asks about a specific post's performance |
| `mentions recent` | $0.005 | Once per briefing, or user asks about replies |
| `mentions --context` | $0.005-0.03 | Only when user explicitly wants reply context |
| `x_read.py URL` | $0.005 | User sends a tweet URL or asks to read a post |
| `x_read.py --thread` | $0.005-0.01 | User asks for full thread |
| `x_bookmarks.py list` | $0.005 | User wants to see saved bookmarks |
| `x_bookmarks.py add/remove` | **$0** | Write actions are free |
| `user me` | $0.01 | Profile check, once per day is plenty |
| `user me --track` | $0.01 | Morning brief only — saves follower delta |
| `user lookup` | $0.01 | Only when user asks about another account |
| `--spend-report` | **$0** | Check spending anytime |
| `--dry-run` | **$0** | Preview cost before any command |

### Budget Modes

The user can set a budget enforcement mode via `x_setup.py --budget-mode`:
- **guarded** (default): Warn at 50/80/100%, block at limit
- **relaxed**: Warn at 50/80/100%, never block
- **unlimited**: No warnings, no blocks

### Budget Tiers

The user set a daily budget during setup. The scripts will warn and block when the limit is hit:
- **lite**: $0.03/day (~1 briefing)
- **standard**: $0.10/day (~3-5 checks)
- **intense**: $0.25/day (~10+ checks)

If blocked, tell the user: "Daily X API budget reached. Use --force to override, or wait until tomorrow."

### What NOT to do

- Don't run commands "just to have fresh data" — only fetch when the user needs it
- Don't use `--no-cache` unless debugging
- Don't call `user lookup` on multiple accounts in a loop
- Don't refresh every tweet's metrics — only refresh specific ones the user asks about
- Don't combine `recent` + `mentions` + `user` in one response — use `x_briefing.py` instead

---

## 中文说明

# X (Twitter) 个人分析

监控你的 X 账户——帖子、参与度、提及、关注者。阅读任何推文。专为每日简报与自律督促而构建。

## 触发场景

当用户询问以下内容时使用此技能：
- 他们的 X / Twitter 帖子、时间线或参与度
- 提及、回复，或谁在 X 上谈论他们
- 关注者数量、个人资料统计、关注者增长
- “我的 X 上有什么动态？” / “我的帖子表现如何？”
- “查看我的 Twitter 提及” / “有新回复吗？”
- 早间简报 / 每日社交媒体摘要
- “我是不是花太多时间在 X 上了？” / 自律检查
- 阅读特定的推文或话题串（用户发送推文 URL）
- “@某人说了什么？” / 阅读他人的推文
- 收藏或保存推文以备后用
- X/Twitter 分析或表现

## 前置条件

请先运行 setup（从 `~/.openclaw/.env` 导入凭据，或交互式提示输入）：
```bash
uv run scripts/x_setup.py
```

## 命令

### Briefing — 组合式早间摘要

```bash
# Full briefing: your posts + mentions + profile (last 24h, ~$0.02)
uv run scripts/x_briefing.py

# Custom lookback period
uv run scripts/x_briefing.py --hours 48

# Preview cost
uv run scripts/x_briefing.py --dry-run
```

### Timeline — 你的帖子 + 参与度

```bash
# Recent posts with engagement metrics
uv run scripts/x_timeline.py recent

# Last 5 posts
uv run scripts/x_timeline.py recent --max 5

# Posts from last 24 hours
uv run scripts/x_timeline.py recent --hours 24

# Top posts by engagement (from local store, no API call)
uv run scripts/x_timeline.py top --days 7

# Refresh metrics for a specific tweet
uv run scripts/x_timeline.py refresh TWEET_ID

# Accountability check — are they on X right now?
uv run scripts/x_timeline.py activity
```

### Mentions — 谁在与你交流/谈论你

```bash
# Recent mentions
uv run scripts/x_mentions.py recent

# Mentions from last 24 hours
uv run scripts/x_mentions.py recent --hours 24

# Mentions with context (shows what they replied to — costs extra)
uv run scripts/x_mentions.py recent --context
```

### Read — 获取任意推文或话题串

```bash
# Read a tweet by URL
uv run scripts/x_read.py https://x.com/user/status/123456

# Read by bare ID
uv run scripts/x_read.py 123456

# Fetch full thread
uv run scripts/x_read.py 123456 --thread

# Preview cost
uv run scripts/x_read.py --dry-run https://x.com/user/status/123456
```

### Bookmarks — 保存与管理

```bash
# List your bookmarks
uv run scripts/x_bookmarks.py list

# Bookmark a post
uv run scripts/x_bookmarks.py add TWEET_ID

# Remove a bookmark
uv run scripts/x_bookmarks.py remove TWEET_ID
```

### User Profile — 统计 + 关注者跟踪

```bash
# Your profile stats
uv run scripts/x_user.py me

# Track follower changes over time
uv run scripts/x_user.py me --track

# Look up another user
uv run scripts/x_user.py lookup someuser
```

### Setup & Spend（设置与花费）

```bash
# Validate credentials
uv run scripts/x_setup.py --check

# Show config (secrets redacted)
uv run scripts/x_setup.py --show

# Weekly spend summary
uv run scripts/x_setup.py --spend-report

# 30-day spend report
uv run scripts/x_setup.py --spend-report --days 30

# Set budget mode
uv run scripts/x_setup.py --budget-mode relaxed

# Print version
uv run scripts/x_setup.py --version
```

### 成本控制标志（适用于所有脚本）

```bash
# Preview cost without making the API call
uv run scripts/x_timeline.py --dry-run recent

# Override budget guard
uv run scripts/x_timeline.py --force recent

# Skip all budget checks and warnings
uv run scripts/x_timeline.py --no-budget recent
```

## 工作流

### 早间简报
```bash
uv run scripts/x_briefing.py
```
单条命令即可替代分别运行 timeline + mentions + user。花费约 $0.02。

### 自律检查
```bash
uv run scripts/x_timeline.py activity
```
当用户本应在工作时使用此命令——它会显示他们上次发帖的时间以及活跃程度。如果他们在 X 上花费太多时间，请提醒他们。

### 每周回顾
```bash
uv run scripts/x_timeline.py top --days 7
uv run scripts/x_user.py me --track
```

## Agent 指南 — 调用任何命令前请阅读

**每条命令都会产生实际费用。** X API 按请求收费。请遵循以下规则以最大限度减少花费：

### 规则

1. **同一对话中切勿调用同一命令两次**，除非用户明确要求获取最新数据。脚本会在本地缓存——如果本次会话已运行过 `recent`，直接引用那些结果即可。
2. **对于重复性问题，优先使用 `top` 而非 `recent`。** `top` 免费从本地存储读取（$0）。`recent` 会调用 API（$0.005）。
3. **默认不要对 mentions 使用 `--context`。** 它每获取一个回复话题串就额外花费 $0.005。仅在用户特别询问“他们在回复什么？”时才添加。
4. **快速检查请使用 `--max 5`。** 默认值为 10-20。如果用户只想要摘要，就拉取更少。
5. **简报请使用 `--hours 24`。** 当他们只想知道“今天发生了什么”时，不要拉取整个时间线。
6. **切勿未经提示运行所有脚本。** 如果用户问“我的 X 上有什么动态？”，请使用 `x_briefing.py`，而不是运行 3 条独立命令。
7. **自律检查请仅使用 `activity`。** 这只是一次 API 调用。不要同时拉取 mentions 和 profile——那会使成本增至三倍。
8. **`top` 和 `refresh` 是你的好帮手。** `top` 免费（本地数据）。`refresh TWEET_ID` 只更新一条推文（$0.005）——当他们问“我最近的帖子表现如何？”时使用它，而不是重新拉取整个时间线。
9. **关注每日花费总额。** 每条命令输出都会显示 "Today's spend: $X.XXX"。如果接近预算上限，请在进行更多调用前告知用户。
10. **切勿自行循环或重试。** 如果命令失败（402、速率限制等），请报告错误。不要自动重试。
11. **x_read.py 会缓存推文**——如果用户再次询问同一条推文，它已在本地存储中。无需重新获取。
12. **早间简报请使用 x_briefing.py**，而不是分别运行 timeline + mentions + user。它更便宜（$0.02 对比 3 条独立命令的 $0.02）且输出更整洁。

### 成本参考

| 操作 | 成本 | 何时使用 |
|--------|------|-------------|
| `x_briefing.py` | $0.02 | 早间简报——一条命令搞定一切 |
| `recent` | $0.005 | 每次简报一次，或用户询问新帖子时 |
| `top` | **$0** | 任何时候——从本地存储提供 |
| `activity` | $0.005 | 自律检查，每会话最多一次 |
| `refresh ID` | $0.005 | 用户询问某个特定帖子的表现 |
| `mentions recent` | $0.005 | 每次简报一次，或用户询问回复 |
| `mentions --context` | $0.005-0.03 | 仅当用户明确想要回复上下文时 |
| `x_read.py URL` | $0.005 | 用户发送推文 URL 或要求阅读帖子 |
| `x_read.py --thread` | $0.005-0.01 | 用户要求完整话题串 |
| `x_bookmarks.py list` | $0.005 | 用户想查看已保存的书签 |
| `x_bookmarks.py add/remove` | **$0** | 写入操作免费 |
| `user me` | $0.01 | 个人资料检查，每天一次足矣 |
| `user me --track` | $0.01 | 仅用于早间简报——保存关注者增量 |
| `user lookup` | $0.01 | 仅当用户询问另一个账户时 |
| `--spend-report` | **$0** | 随时检查花费 |
| `--dry-run` | **$0** | 在任何命令前预览成本 |

### 预算模式

用户可通过 `x_setup.py --budget-mode` 设置预算执行模式：
- **guarded**（默认）：在 50/80/100% 时警告，到达上限时阻止
- **relaxed**：在 50/80/100% 时警告，从不阻止
- **unlimited**：无警告，无阻止

### 预算层级

用户在设置期间设定了每日预算。脚本会在到达上限时警告并阻止：
- **lite**：$0.03/天（约 1 次简报）
- **standard**：$0.10/天（约 3-5 次检查）
- **intense**：$0.25/天（约 10+ 次检查）

如果被阻止，请告知用户：“Daily X API budget reached. Use --force to override, or wait until tomorrow.”

### 不要做的事

- 不要“只为获取最新数据”而运行命令——仅在用户需要时才获取
- 除非调试，否则不要使用 `--no-cache`
- 不要在循环中对多个账户调用 `user lookup`
- 不要刷新每条推文的指标——仅刷新用户询问的特定推文
- 不要在一个回复中组合 `recent` + `mentions` + `user`——请改用 `x_briefing.py`
