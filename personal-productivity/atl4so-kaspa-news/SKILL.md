---
name: kaspa-news
description: |
  Kaspa 新闻 — 让您的 Claw 在一个地方了解有关 Kaspa 的一切：最新新闻、核心开发更新、生态系统启动、社区讲座和每周报告摘要。当有人询问 Kaspa 现在发生了什么时使用，包括开发者/构建者活动、热门推文、视频和 Reddit 更新。无需 API 密钥。
description_en: "Kaspa News — keep your Claw informed about everything Kaspa in one place: latest news, core dev updates, ecosystem launches, community talks, and weekly report summaries. Use when someone asks what's happening with Kaspa right now, including developer/builder activity, trending tweets, videos, and Reddit updates. No API key required."
description_ar: "أخبار Kaspa — أبقِ Claw على اطلاع بكل ما يتعلق بـ Kaspa في مكان واحد: آخر الأخبار، وتحديثات التطوير الأساسية، وإطلاقات النظام البيئي، ومحاضرات المجتمع، وملخصات التقارير الأسبوعية. يُستخدم عندما يسأل أحد عما يحدث في Kaspa الآن، بما في ذلك نشاط المطورين/البناة، والتغريدات الرائجة، والفيديوهات، وتحديثات Reddit. لا حاجة إلى مفتاح API."
description_ms: "Berita Kaspa — biarkan Claw anda mengetahui segala-galanya tentang Kaspa di satu tempat: berita terkini, kemas kini pembangunan teras, pelancaran ekosistem, ceramah komuniti dan ringkasan laporan mingguan. Gunakan apabila seseorang bertanya tentang apa yang berlaku dengan Kaspa sekarang, termasuk aktiviti pembangun/pembina, tweet popular, video dan kemas kini Reddit. Tiada kunci API diperlukan."
description_vi: "Tin tức Kaspa — Giúp Claw của bạn nắm mọi thứ về Kaspa ở một nơi: tin tức mới nhất, cập nhật phát triển cốt lõi, khởi chạy hệ sinh thái, bài giảng cộng đồng và tóm tắt báo cáo hàng tuần. Dùng khi ai đó hỏi Kaspa đang diễn ra gì, bao gồm hoạt động nhà phát triển/nhà xây dựng, tweet nổi bật, video và cập nhật Reddit. Không cần khóa API."
metadata: {"clawdbot":{"requires":{"bins":["python3","jq"]}}}
---

# Kaspa News Skill

Query the public kaspa.news API for Kaspa ecosystem intelligence. No API keys needed.

## Quick Start

```bash
SCRIPT="~/.openclaw/workspace/skills/kaspa-news/scripts/kaspa-news.sh"

$SCRIPT focused           # Curated community tweets
$SCRIPT builders           # Ecosystem/builder tweets
$SCRIPT top                # Most viewed tweets
$SCRIPT developers         # Core dev tweets (includes replies)
$SCRIPT videos             # YouTube videos
$SCRIPT reddit             # r/kaspa posts
$SCRIPT pulse              # Latest AI pulse report
```

## Requirements

- `python3` with `requests` module
- `jq`
- Internet access to `https://kaspa.news/api`
- **No API keys, no tokens, no auth** — all endpoints are public

---

## Commands Reference

### `focused` — Curated Community Tweets
Community-curated tweets. Excludes replies. Best for "what's the Kaspa community talking about?"

```bash
$SCRIPT focused              # Latest 10
$SCRIPT focused -n 5         # Latest 5
$SCRIPT focused --since 12   # Last 12 hours only
```

### `builders` — Ecosystem/Builder Tweets
Projects building on Kaspa (labeled "Ecosystem" on kaspa.news frontend). Excludes replies.

```bash
$SCRIPT builders             # Latest 10
$SCRIPT builders -n 20       # Latest 20
```

### `top` — Highest Engagement Tweets
Sorted by view count (most views first). **This is the only command that shows view counts** (👁️).

```bash
$SCRIPT top                  # Top 10 by views
$SCRIPT top -n 3             # Top 3
```

### `developers` — Developer Tweets
Tweets from known Kaspa core developers. **Includes replies** (unlike other tweet commands). Shows dev discussions and technical debates.

The script has a built-in list of known dev usernames, but **this is only for the default `developers` command filter**. Per-user searches (see below) work for ANY username.

```bash
$SCRIPT developers           # Latest 10 dev tweets
$SCRIPT developers -n 15     # Latest 15
```

### `videos` — YouTube Videos
Latest Kaspa-related YouTube videos with view/like counts.

```bash
$SCRIPT videos               # Latest 10
$SCRIPT videos --since 48    # Last 2 days
```

### `reddit` — Reddit Posts
Latest posts from r/kaspa with upvote scores.

```bash
$SCRIPT reddit               # Latest 10
$SCRIPT reddit -n 5          # Latest 5
```

### `pulse` — AI Pulse Report
AI-generated intelligence report summarizing recent Kaspa ecosystem activity. Single latest report.

```bash
$SCRIPT pulse                # Latest report (text summary)
$SCRIPT pulse --sources      # With clickable source links to tweets
$SCRIPT pulse --json         # Full JSON (for custom parsing)
```

---

## Global Options

| Option | Description | Default |
|--------|-------------|---------|
| `-n, --limit N` | Number of items to show | 10 |
| `--since HOURS` | Only items from last N hours | all |
| `--json` | Raw JSON output (for scripting/parsing) | off |
| `--sources` | Show source links in pulse reports | off |
| `-h, --help` | Show help text | — |

---

## Script Output Format

The script outputs **plain text**. Here's exactly what each command produces:

### Tweet Commands (focused, builders, developers)

```
🎯 Focused Tweets

📝 @DailyKaspa (1h)
Nearly $10 million in short positions are stacked around the 0.037 level...
[SOURCE](https://x.com/DailyKaspa/status/2024047412226978031)

💬 @KaspaHub (10h)
Better late than never, I guess.
[SOURCE](https://x.com/KaspaHub/status/2023918673216311580)

↩️ @hashdag (1h)
@asaefstroem @maxibitcat could be, not ruling that out...
[SOURCE](https://x.com/hashdag/status/2024050945718399078)
```

### Top Command (includes view counts)

```
🔥 Top Tweets

📝 @BSCNews (23h) — 👁️ 22179
🚨JUST IN: $KAS, $PI, $ASTER AMONG PROJECTS WITH MOST BULLISH SENTIMENT...
[SOURCE](https://x.com/BSCNews/status/2023709720901534048)

💬 @kaspaunchained (14h) — 👁️ 10663
Private messaging on Kaspa L1. Encrypted payloads riding the BlockDAG...
[SOURCE](https://x.com/kaspaunchained/status/2023845437577257447)
```

### Videos

```
📺 Kaspa Videos

📺 Kaspa Crypto Prediction | Why We Went Bearish?
  📡 Crypto MindSet | 👁️ 80 | ❤️ 3 | 6h
  🔗 https://youtube.com/watch?v=NgO5iW1B_t4
```

### Reddit

```
🟠 Kaspa Reddit

🟠 Did Fred Thiel Dump his Kaspa Bag?
  👤 u/Weekly-Fudge1909 | ⬆️ 10 | 2h
  🔗 https://reddit.com/r/kaspa/comments/1r7o9oi
```

### Pulse

```
📊 Kaspa Pulse Reports

[REPORT HERE](https://kaspa.news/pulse/d6167911-21ab-4135-bccb-a4baf4e4480f)

📊 From Silverscript to TangFi...
  🕐 13h | 🤖 gpt-5.2

  Silverscript compiler goes live on Testnet 12, delivering first high-level
  contract language for Kaspa...
```

---

## 🎨 PRESENTATION RULES (MANDATORY FOR ALL AGENTS)

The script outputs plain text. When you present this to a user, follow these rules **exactly**. This is the approved format — do not deviate.

### Tweet Type Emojis

| Emoji | Meaning |
|-------|---------|
| 📝 | Regular tweet |
| 💬 | Quote tweet (user's own comment only — NOT the quoted source tweet) |
| ↩️ | Reply |

### What the Script Already Does (don't redo these)
- ✅ Picks correct emoji (📝/💬/↩️)
- ✅ Shows relative time ("10h", "1d", "5m" — no "ago")
- ✅ Expands t.co links to real URLs
- ✅ Strips trailing t.co image links
- ✅ Decodes HTML entities (&amp; → &, &gt; → >)
- ✅ Truncates at 300 chars
- ✅ Adds [SOURCE](url) link on every tweet
- ✅ Shows 👁️ views ONLY on `top` command

### What YOU (the presenting agent) Must Do

#### X/Twitter Linkification
Convert plain text @handles, #hashtags, and $CASHTAGS into clickable links:

- `@username` → `[@username](https://x.com/username)` — links to X profile
- `#hashtag` → `[#hashtag](https://x.com/search?q=%23hashtag)` — links to X search
- `$KAS` → `[$KAS](https://x.com/search?q=%24KAS)` — links to X search

**Important:**
- Only linkify REAL handles/hashtags/cashtags
- `#2`, `#4`, `#10BPS` (numbers) are NOT hashtags — leave as-is
- `@` inside email addresses are NOT handles — leave as-is
- Link to **x.com** (NOT twitter.com, NOT Telegram)

#### Pulse Report Formatting
When presenting pulse reports, reformat the summary into grouped sections:

```
📊 **Latest Kaspa Pulse Report** (date)

**"Report Title Here"**

━━━ Core Development ━━━

🔧 **Silverscript** — First high-level smart contract language, live on TN12.

📐 **Covenants** — Enable programmable spending conditions on UTXO.

━━━ Ecosystem ━━━

💵 **TangFi** — Bridging stablecoins (USDT/USDC) to Kaspa L1.

🔐 **Private Messaging** — Encrypted payloads on BlockDAG at 10 BPS.

━━━ Milestones ━━━

📈 600M total transactions on Kaspa mainnet.
```

**Pulse formatting rules:**
- Group by category with `━━━ Category ━━━` separators
- Bold project/feature names
- One line per item, max 1-2 sentences
- Use emojis as bullet prefixes (🔧💵🔐💬🌉⚡🏦📊📈💎🎤📱)
- Key people to name: @hashdag (Yonatan Sompolinsky), @michaelsuttonil (Michael Sutton), @OriNewman (Ori Newman)

---

## 🔍 Per-User Tweet Search

When someone asks for tweets from a **specific person** (e.g., "show me @michaelsuttonil tweets from last 2 weeks"), this works for **ANY username** — not limited to the 9 built-in dev names.

### How to Query

Fetch ALL endpoints and merge (always go wide):

```bash
# Fetch all 4 tweet sources
$SCRIPT focused --json -n 999 > /tmp/focused.json
$SCRIPT builders --json -n 999 > /tmp/builders.json
$SCRIPT top --json -n 999 > /tmp/top.json
$SCRIPT developers --json -n 999 > /tmp/devs.json

# Merge, deduplicate by url, filter by username + date range (safe)
TARGET_USER="michaelsuttonil"
cat /tmp/*.json | jq -s --arg user "$TARGET_USER" 'add | unique_by(.url) | [.[] | select(.author_username == $user)]'
```

Or use the `--json` output and filter with jq/python inline.

**Security note:** never interpolate raw user input directly into jq programs. Always pass user values via `--arg` / `--argjson`.

### How to Present Per-User Results

Group by date (newest first). Standalone posts first, then replies.

```
📅 Feb 17 — Smart contracts and Silverscript progress

📝 @michaelsuttonil
Full tweet text here exactly as-is...
[SOURCE](https://x.com/michaelsuttonil/status/123)

💬 @michaelsuttonil
Quote comment here (user's own words only)...
[SOURCE](https://x.com/michaelsuttonil/status/456)

↩️ To @hashdag: "Reply text shown in quotes..."
[SOURCE](https://x.com/michaelsuttonil/status/789)

---

📅 Feb 16 — TN12 testing and validator discussion

📝 @michaelsuttonil
Another tweet...
[SOURCE](url)
```

**Per-user format rules:**
- `📅 Feb 17` date headers with em dash + brief theme summary
- `---` separator between date groups
- Standalone posts first (📝/💬), replies below (↩️)
- Replies: `↩️ To @recipient: "quoted reply text..."`
- Omit trivial replies ("100%", "sure", "thanks") unless notable
- End with brief editorial summary of themes across the period
- **Always search the FULL time range asked** — never shorten it
- **Show everything found** — don't pre-filter or narrow results

---

## ❌ DO NOT (hard rules)

These are locked rules. Violating any of these = wrong output.

| Rule | Why |
|------|-----|
| ❌ Don't edit, trim, rewrite, or summarize tweet text | Show user's exact words |
| ❌ Don't merge same-author tweets together | Every tweet is separate |
| ❌ Don't show the quoted tweet's source text | Quote tweets show ONLY the user's own comment |
| ❌ Don't show sentiment percentages (bullish/bearish %) | User explicitly forbids this |
| ❌ Don't show "N tweets analyzed" counts | User explicitly forbids this |
| ❌ Don't show model name in pulse output to users | Internal detail |
| ❌ Don't add bold to @usernames in tweet output | Script format is final |
| ❌ Don't add extra emojis or separator lines to tweets | Script format is final |
| ❌ Don't add "(latest N)" to section headers | Clean headers only |
| ❌ Don't add type labels like "— 📝 Tweet" after time | Emoji prefix is enough |
| ❌ Don't use markdown tables for tweets | Use the line-by-line format |
| ❌ Don't say "according to the pulse report" | Just present the info directly |
| ❌ Don't add engagement metrics (❤️/🔁) to any command except `top` | Only `top` shows 👁️ |
| ❌ Don't link @handles to Telegram | Always link to x.com |
| ❌ Don't strip [SOURCE] links | They're always shown |

---

## ✅ DO (best practices)

| Practice | Detail |
|----------|--------|
| ✅ Run the script, present its output | Don't fabricate or cache old data |
| ✅ Linkify @handles → x.com profiles | `[@user](https://x.com/user)` |
| ✅ Linkify #hashtags → x.com search | `[#kaspa](https://x.com/search?q=%23kaspa)` |
| ✅ Linkify $CASHTAGS → x.com search | `[$KAS](https://x.com/search?q=%24KAS)` |
| ✅ Group pulse reports by category | Use ━━━ separators |
| ✅ Bold project names in pulse | Makes scanning easy |
| ✅ Keep it scannable on mobile | Short lines, emojis, no walls of text |
| ✅ For per-user search: go wide | Search ALL endpoints, full time range |
| ✅ Use `--json` for custom filtering | Then format manually |

---

## Trigger Phrases

Use this skill when the user says anything like:
- "kaspa news", "what's happening in kaspa", "kaspa tweets"
- "kaspa pulse", "kaspa report", "kaspa update"
- "kaspa devs", "what are kaspa developers saying"
- "kaspa videos", "kaspa youtube"
- "kaspa reddit"
- "show me tweets from @someone" (per-user search)
- "top kaspa tweets", "trending kaspa"
- Any mention of kaspa.news

---

## Architecture Notes

- **API base**: `https://kaspa.news/api` (fixed; no env override)
- **API returns cached data** — query params like `?limit=` are ignored server-side
- **All filtering is client-side** — script fetches full dataset, filters with jq
- **No auth needed** — all endpoints are public, no API keys
- **No runtime env vars required**
- **Script outputs plain text** — the presenting agent handles linkification
- **FORMAT_LOCK.md** in the skill directory is the canonical format specification

---

## 中文说明

# Kaspa News Skill

查询公开的 kaspa.news API 以获取 Kaspa 生态情报。无需 API 密钥。

## 快速开始

```bash
SCRIPT="~/.openclaw/workspace/skills/kaspa-news/scripts/kaspa-news.sh"

$SCRIPT focused           # Curated community tweets
$SCRIPT builders           # Ecosystem/builder tweets
$SCRIPT top                # Most viewed tweets
$SCRIPT developers         # Core dev tweets (includes replies)
$SCRIPT videos             # YouTube videos
$SCRIPT reddit             # r/kaspa posts
$SCRIPT pulse              # Latest AI pulse report
```

## 环境要求

- 带 `requests` 模块的 `python3`
- `jq`
- 可访问 `https://kaspa.news/api` 的网络
- **无需 API 密钥、无需令牌、无需鉴权** —— 所有端点均为公开

---

## 命令参考

### `focused` —— 精选社区推文
社区精选推文。排除回复。最适合回答“Kaspa 社区在讨论什么？”

```bash
$SCRIPT focused              # Latest 10
$SCRIPT focused -n 5         # Latest 5
$SCRIPT focused --since 12   # Last 12 hours only
```

### `builders` —— 生态/建设者推文
在 Kaspa 上构建的项目（在 kaspa.news 前端标记为 "Ecosystem"）。排除回复。

```bash
$SCRIPT builders             # Latest 10
$SCRIPT builders -n 20       # Latest 20
```

### `top` —— 互动量最高的推文
按浏览量排序（浏览最多优先）。**这是唯一显示浏览量的命令**（👁️）。

```bash
$SCRIPT top                  # Top 10 by views
$SCRIPT top -n 3             # Top 3
```

### `developers` —— 开发者推文
来自已知 Kaspa 核心开发者的推文。**包含回复**（与其他推文命令不同）。展示开发者讨论和技术辩论。

脚本内置了一份已知开发者用户名列表，但**这仅用于默认的 `developers` 命令过滤**。按用户检索（见下文）适用于任意用户名。

```bash
$SCRIPT developers           # Latest 10 dev tweets
$SCRIPT developers -n 15     # Latest 15
```

### `videos` —— YouTube 视频
带浏览/点赞数的最新 Kaspa 相关 YouTube 视频。

```bash
$SCRIPT videos               # Latest 10
$SCRIPT videos --since 48    # Last 2 days
```

### `reddit` —— Reddit 帖子
来自 r/kaspa 的最新帖子，带点赞分数。

```bash
$SCRIPT reddit               # Latest 10
$SCRIPT reddit -n 5          # Latest 5
```

### `pulse` —— AI Pulse 报告
由 AI 生成的情报报告，总结近期 Kaspa 生态活动。单条最新报告。

```bash
$SCRIPT pulse                # Latest report (text summary)
$SCRIPT pulse --sources      # With clickable source links to tweets
$SCRIPT pulse --json         # Full JSON (for custom parsing)
```

---

## 全局选项

| 选项 | 说明 | 默认 |
|--------|-------------|---------|
| `-n, --limit N` | 显示的条目数量 | 10 |
| `--since HOURS` | 仅过去 N 小时内的条目 | all |
| `--json` | 原始 JSON 输出（用于脚本化/解析） | off |
| `--sources` | 在 pulse 报告中显示来源链接 | off |
| `-h, --help` | 显示帮助文本 | — |

---

## 脚本输出格式

脚本输出**纯文本**。以下是每个命令确切的产出：

### 推文命令（focused、builders、developers）

```
🎯 Focused Tweets

📝 @DailyKaspa (1h)
Nearly $10 million in short positions are stacked around the 0.037 level...
[SOURCE](https://x.com/DailyKaspa/status/2024047412226978031)

💬 @KaspaHub (10h)
Better late than never, I guess.
[SOURCE](https://x.com/KaspaHub/status/2023918673216311580)

↩️ @hashdag (1h)
@asaefstroem @maxibitcat could be, not ruling that out...
[SOURCE](https://x.com/hashdag/status/2024050945718399078)
```

### Top 命令（包含浏览量）

```
🔥 Top Tweets

📝 @BSCNews (23h) — 👁️ 22179
🚨JUST IN: $KAS, $PI, $ASTER AMONG PROJECTS WITH MOST BULLISH SENTIMENT...
[SOURCE](https://x.com/BSCNews/status/2023709720901534048)

💬 @kaspaunchained (14h) — 👁️ 10663
Private messaging on Kaspa L1. Encrypted payloads riding the BlockDAG...
[SOURCE](https://x.com/kaspaunchained/status/2023845437577257447)
```

### 视频

```
📺 Kaspa Videos

📺 Kaspa Crypto Prediction | Why We Went Bearish?
  📡 Crypto MindSet | 👁️ 80 | ❤️ 3 | 6h
  🔗 https://youtube.com/watch?v=NgO5iW1B_t4
```

### Reddit

```
🟠 Kaspa Reddit

🟠 Did Fred Thiel Dump his Kaspa Bag?
  👤 u/Weekly-Fudge1909 | ⬆️ 10 | 2h
  🔗 https://reddit.com/r/kaspa/comments/1r7o9oi
```

### Pulse

```
📊 Kaspa Pulse Reports

[REPORT HERE](https://kaspa.news/pulse/d6167911-21ab-4135-bccb-a4baf4e4480f)

📊 From Silverscript to TangFi...
  🕐 13h | 🤖 gpt-5.2

  Silverscript compiler goes live on Testnet 12, delivering first high-level
  contract language for Kaspa...
```

---

## 🎨 展示规则（所有 Agent 必须遵守）

脚本输出纯文本。当你向用户呈现时，**严格**遵循以下规则。这是经批准的格式 —— 不得偏离。

### 推文类型表情

| 表情 | 含义 |
|-------|---------|
| 📝 | 普通推文 |
| 💬 | 引用推文（仅用户自己的评论 —— 不含被引用的源推文） |
| ↩️ | 回复 |

### 脚本已经完成的工作（不要重做）
- ✅ 选择正确的表情（📝/💬/↩️）
- ✅ 显示相对时间（"10h"、"1d"、"5m" —— 不带 "ago"）
- ✅ 将 t.co 链接展开为真实 URL
- ✅ 去除尾部的 t.co 图片链接
- ✅ 解码 HTML 实体（&amp; → &，&gt; → >）
- ✅ 在 300 字符处截断
- ✅ 在每条推文上添加 [SOURCE](url) 链接
- ✅ 仅在 `top` 命令上显示 👁️ 浏览量

### 你（呈现方 Agent）必须做的工作

#### X/Twitter 链接化
将纯文本的 @handle、#hashtag 和 $CASHTAG 转换为可点击链接：

- `@username` → `[@username](https://x.com/username)` —— 链接到 X 个人主页
- `#hashtag` → `[#hashtag](https://x.com/search?q=%23hashtag)` —— 链接到 X 搜索
- `$KAS` → `[$KAS](https://x.com/search?q=%24KAS)` —— 链接到 X 搜索

**重要：**
- 仅将真实的 handle/hashtag/cashtag 链接化
- `#2`、`#4`、`#10BPS`（数字）不是 hashtag —— 保持原样
- 邮箱地址中的 `@` 不是 handle —— 保持原样
- 链接到 **x.com**（不是 twitter.com，也不是 Telegram）

#### Pulse 报告格式
呈现 pulse 报告时，将摘要重新整理为分组小节：

```
📊 **Latest Kaspa Pulse Report** (date)

**"Report Title Here"**

━━━ Core Development ━━━

🔧 **Silverscript** — First high-level smart contract language, live on TN12.

📐 **Covenants** — Enable programmable spending conditions on UTXO.

━━━ Ecosystem ━━━

💵 **TangFi** — Bridging stablecoins (USDT/USDC) to Kaspa L1.

🔐 **Private Messaging** — Encrypted payloads on BlockDAG at 10 BPS.

━━━ Milestones ━━━

📈 600M total transactions on Kaspa mainnet.
```

**Pulse 格式规则：**
- 按类别分组，使用 `━━━ Category ━━━` 分隔符
- 加粗项目/特性名称
- 每个条目一行，最多 1-2 句
- 用表情作为列表项前缀（🔧💵🔐💬🌉⚡🏦📊📈💎🎤📱）
- 需要点名的关键人物：@hashdag（Yonatan Sompolinsky）、@michaelsuttonil（Michael Sutton）、@OriNewman（Ori Newman）

---

## 🔍 按用户检索推文

当有人请求**特定个人**的推文（例如“显示过去 2 周 @michaelsuttonil 的推文”）时，这对**任意用户名**有效 —— 不限于 9 个内置开发者名字。

### 如何查询

获取所有端点并合并（始终广撒网）：

```bash
# Fetch all 4 tweet sources
$SCRIPT focused --json -n 999 > /tmp/focused.json
$SCRIPT builders --json -n 999 > /tmp/builders.json
$SCRIPT top --json -n 999 > /tmp/top.json
$SCRIPT developers --json -n 999 > /tmp/devs.json

# Merge, deduplicate by url, filter by username + date range (safe)
TARGET_USER="michaelsuttonil"
cat /tmp/*.json | jq -s --arg user "$TARGET_USER" 'add | unique_by(.url) | [.[] | select(.author_username == $user)]'
```

或使用 `--json` 输出，并通过内联 jq/python 过滤。

**安全提示：** 切勿将原始用户输入直接插入 jq 程序。始终通过 `--arg` / `--argjson` 传递用户值。

### 如何呈现按用户的结果

按日期分组（最新优先）。先是独立帖子，然后是回复。

```
📅 Feb 17 — Smart contracts and Silverscript progress

📝 @michaelsuttonil
Full tweet text here exactly as-is...
[SOURCE](https://x.com/michaelsuttonil/status/123)

💬 @michaelsuttonil
Quote comment here (user's own words only)...
[SOURCE](https://x.com/michaelsuttonil/status/456)

↩️ To @hashdag: "Reply text shown in quotes..."
[SOURCE](https://x.com/michaelsuttonil/status/789)

---

📅 Feb 16 — TN12 testing and validator discussion

📝 @michaelsuttonil
Another tweet...
[SOURCE](url)
```

**按用户格式规则：**
- `📅 Feb 17` 日期标题，配 em dash + 简短主题概述
- 日期组之间用 `---` 分隔
- 先独立帖子（📝/💬），回复在下（↩️）
- 回复：`↩️ To @recipient: "quoted reply text..."`
- 省略琐碎回复（"100%"、"sure"、"thanks"），除非值得关注
- 末尾对该时段的主题做简短编辑性总结
- **始终检索所要求的完整时间范围** —— 切勿缩短
- **展示找到的全部内容** —— 不要预过滤或收窄结果

---

## ❌ 禁止（硬性规则）

这些是锁定的规则。违反任何一条 = 输出错误。

| 规则 | 原因 |
|------|-----|
| ❌ 不要编辑、删减、改写或概括推文文本 | 展示用户的原话 |
| ❌ 不要把同一作者的推文合并 | 每条推文都独立 |
| ❌ 不要展示被引用推文的源文本 | 引用推文只展示用户自己的评论 |
| ❌ 不要展示情绪百分比（看涨/看跌 %） | 用户明确禁止 |
| ❌ 不要展示“已分析 N 条推文”计数 | 用户明确禁止 |
| ❌ 不要在 pulse 输出中向用户展示模型名称 | 内部细节 |
| ❌ 不要给推文输出中的 @username 加粗 | 脚本格式为最终格式 |
| ❌ 不要给推文添加额外表情或分隔行 | 脚本格式为最终格式 |
| ❌ 不要给小节标题添加 "(latest N)" | 仅保留干净标题 |
| ❌ 不要在时间后添加类似 "— 📝 Tweet" 的类型标签 | 表情前缀已足够 |
| ❌ 不要对推文使用 markdown 表格 | 使用逐行格式 |
| ❌ 不要说 "according to the pulse report" | 直接呈现信息即可 |
| ❌ 不要给除 `top` 外的任何命令添加互动指标（❤️/🔁） | 只有 `top` 显示 👁️ |
| ❌ 不要把 @handle 链接到 Telegram | 始终链接到 x.com |
| ❌ 不要去掉 [SOURCE] 链接 | 它们始终显示 |

---

## ✅ 应做（最佳实践）

| 实践 | 细节 |
|----------|--------|
| ✅ 运行脚本，呈现其输出 | 不要编造或缓存旧数据 |
| ✅ 将 @handle 链接化 → x.com 主页 | `[@user](https://x.com/user)` |
| ✅ 将 #hashtag 链接化 → x.com 搜索 | `[#kaspa](https://x.com/search?q=%23kaspa)` |
| ✅ 将 $CASHTAG 链接化 → x.com 搜索 | `[$KAS](https://x.com/search?q=%24KAS)` |
| ✅ 将 pulse 报告按类别分组 | 使用 ━━━ 分隔符 |
| ✅ 在 pulse 中加粗项目名称 | 便于快速浏览 |
| ✅ 保持在移动端可快速浏览 | 短行、表情、不要大段文字 |
| ✅ 按用户检索时：广撒网 | 检索所有端点、完整时间范围 |
| ✅ 用 `--json` 进行自定义过滤 | 然后手动格式化 |

---

## 触发短语

当用户说出类似内容时，使用本 skill：
- "kaspa news"、"what's happening in kaspa"、"kaspa tweets"
- "kaspa pulse"、"kaspa report"、"kaspa update"
- "kaspa devs"、"what are kaspa developers saying"
- "kaspa videos"、"kaspa youtube"
- "kaspa reddit"
- "show me tweets from @someone"（按用户检索）
- "top kaspa tweets"、"trending kaspa"
- 任何提及 kaspa.news 的情形

---

## 架构说明

- **API 基址**：`https://kaspa.news/api`（固定；无环境变量覆盖）
- **API 返回缓存数据** —— 类似 `?limit=` 的查询参数在服务端会被忽略
- **所有过滤都在客户端进行** —— 脚本获取完整数据集，再用 jq 过滤
- **无需鉴权** —— 所有端点均为公开，无 API 密钥
- **无需运行时环境变量**
- **脚本输出纯文本** —— 由呈现方 Agent 处理链接化
- skill 目录中的 **FORMAT_LOCK.md** 是规范的格式说明
