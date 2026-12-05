---
name: x-research
description: |
  X/Twitter 研究技能由 TwitterAPI.io 提供支持。代理搜索、档案分析、
  线索阅读、关注列表和来源简报。当要求搜索 X/Twitter 时使用，
  检查人们对某个主题的看法、监控帐户或研究加密/技术
  关于 X 的叙述。
description_en: "X/Twitter research skill powered by TwitterAPI.io. Agent search, profile analysis, lead reading, following lists, and source briefings. Use when asked to search X/Twitter, check what people think about a topic, monitor accounts, or research crypto/tech narratives on X."
description_ar: "مهارة البحث في X/Twitter مدعومة بـ TwitterAPI.io. بحث الوكيل، تحليل الملفات الشخصية، قراءة الخيوط، قوائم المتابعة، وإحاطات المصادر. تُستخدم عند طلب البحث في X/Twitter، أو فحص آراء الناس حول موضوع ما، أو مراقبة الحسابات، أو البحث في روايات العملات المشفرة/التقنية على X."
description_ms: "Penyelidikan X/Twitter Kemahiran dikuasakan oleh TwitterAPI.io. Carian ejen, analisis profil, bacaan petunjuk, senarai ikutan dan taklimat sumber. Gunakan apabila diminta mencari X/Twitter, menyemak pendapat orang tentang sesuatu topik, memantau akaun atau menyelidik naratif kripto/teknologi di X."
description_vi: "Kỹ năng nghiên cứu X/Twitter được hỗ trợ bởi TwitterAPI.io. Agent tìm kiếm, phân tích hồ sơ, đọc khách hàng tiềm năng, danh sách theo dõi và tóm tắt nguồn. Sử dụng khi được yêu cầu tìm kiếm X/Twitter, kiểm tra quan điểm của mọi người về một chủ đề, giám sát tài khoản hoặc nghiên cứu các câu chuyện về tiền mã hóa/công nghệ trên X."
metadata:
  {
    "openclaw":
      {
        "emoji": "🐦",
        "requires": { "bins": ["node", "npx"] },
        "primaryEnv": "TWITTERAPI_KEY",
        "envHint": "Get your API key from https://twitterapi.io — pay-per-use, no subscription needed"
      },
    "clawhub":
      {
        "category": "research",
        "tags": ["twitter", "x", "research", "search", "social-media"],
        "website": "https://twitterapi.io"
      }
  }
---

# X Research

General-purpose X/Twitter research agent powered by [TwitterAPI.io](https://twitterapi.io). Search, filter, monitor — all from the terminal. No X Developer Portal account needed.

For API details: read `references/twitterapi-io.md`.

## Why TwitterAPI.io?

| | X API Official | TwitterAPI.io |
|---|---|---|
| **Cost** | $100+/mo (Basic plan) | ~$0.15/1k tweets (pay-per-use) |
| **Setup** | Developer Portal application | Just an API key |
| **Rate limit** | 10 req/15min | 200 QPS |
| **Archive** | 7 days (recent) | Full archive |

## Setup

1. Get a TwitterAPI.io key from [twitterapi.io](https://twitterapi.io)

2. Set the env var:
```bash
export TWITTERAPI_KEY="your-key-here"
```
Or add to your `.env` file.

3. Node.js 18+ required (for native `fetch`). No `npm install` needed — zero dependencies.

## CLI Tool

All commands run from the scripts directory:

```bash
cd <skill-dir>/scripts
```

### Search

```bash
npx tsx x-search.ts search "<query>" [options]
```

**Options:**
- `--sort likes|retweets|impressions|recent` — sort order (default: likes)
- `--since 1h|3h|12h|1d|7d` — time filter
- `--min-likes N` — filter minimum likes
- `--min-impressions N` — filter minimum views
- `--pages N` — pages to fetch, 1-5 (default: 1)
- `--limit N` — max results to display (default: 15)
- `--quick` — fast mode: 1 page, max 10 results, noise filter, 1hr cache
- `--from <username>` — shorthand for `from:username` in query
- `--quality` — filter low-engagement tweets (≥10 likes)
- `--no-replies` — exclude replies
- `--save` — save results to file
- `--type Top|Latest` — search mode (default: Latest; Top returns algorithmic ranking)
- `--json` — raw JSON output
- `--markdown` — markdown formatted output

Auto-adds `-is:retweet` unless query already includes it. Cost estimate shown after each search.

**Examples:**
```bash
npx tsx x-search.ts search "AI agents Base chain" --sort likes --limit 10
npx tsx x-search.ts search "BNKR" --quick
npx tsx x-search.ts search "from:frankdegods" --sort recent
npx tsx x-search.ts search "(opus OR claude) trading" --pages 2 --save
npx tsx x-search.ts search "$SOL memecoin" --min-likes 50 --since 1d
```

**Search operators** (passed through to X):

| Operator | Example | Notes |
|----------|---------|-------|
| keyword | `bun 2.0` | Implicit AND |
| `OR` | `bun OR deno` | Must be uppercase |
| `-` | `-is:retweet` | Negation |
| `()` | `(fast OR perf)` | Grouping |
| `from:` | `from:elonmusk` | Posts by user |
| `to:` | `to:elonmusk` | Replies to user |
| `#` | `#buildinpublic` | Hashtag |
| `$` | `$AAPL` | Cashtag |
| `lang:` | `lang:en` | Language filter |
| `is:retweet` | `-is:retweet` | Filter retweets |
| `is:reply` | `-is:reply` | Filter replies |
| `has:media` | `has:media` | Contains media |
| `has:links` | `has:links` | Contains links |
| `min_faves:` | `min_faves:100` | Min likes (native) |

### Profile

```bash
npx tsx x-search.ts profile <username> [--count N] [--replies] [--json]
```

Fetches user info and recent tweets. Excludes replies by default.

### Single Tweet

```bash
npx tsx x-search.ts tweet <tweet_id> [--json]
```

### Thread

```bash
npx tsx x-search.ts thread <tweet_id>
```

Fetches root tweet, author thread continuations, and replies in chronological order.

### Replies

```bash
npx tsx x-search.ts replies <tweet_id> [--sort likes|recent] [--limit N]
```

Get replies to a specific tweet, sorted by engagement.

### Quote Tweets

```bash
npx tsx x-search.ts quotes <tweet_id> [--sort likes|recent] [--limit N]
```

See who quoted a tweet and what they said.

### Mentions

```bash
npx tsx x-search.ts mentions <username> [--since 1d|7d] [--sort recent|likes] [--limit N]
```

Get tweets that mention a user. Great for tracking what people are saying about someone.

### Followers / Following

```bash
npx tsx x-search.ts followers <username> [--limit N]
npx tsx x-search.ts following <username> [--limit N]
```

List a user's followers or who they follow. Shows name, follower count, and bio snippet.

### Search Users

```bash
npx tsx x-search.ts users "<query>" [--limit N]
```

Search for user accounts by keyword.

### Trending

```bash
npx tsx x-search.ts trending [--woeid N] [--count N]
```

Get trending topics. Default: worldwide (woeid=1). Common WOEIDs: US=23424977, UK=23424975, Italy=23424853.

### Community

```bash
npx tsx x-search.ts community <id>           # Community info
npx tsx x-search.ts community tweets <id>    # Community tweets
```

Research X Communities by ID.

### Watchlist

```bash
npx tsx x-search.ts watchlist                       # Show all
npx tsx x-search.ts watchlist add <user> [note]     # Add account
npx tsx x-search.ts watchlist remove <user>          # Remove account
npx tsx x-search.ts watchlist check                  # Check recent from all
```

Watchlist stored in `data/watchlist.json`. Use for periodic monitoring — check if key accounts posted anything notable.

### Cache

```bash
npx tsx x-search.ts cache clear    # Clear all cached results
```

Default 15-minute TTL. Quick mode uses 1-hour TTL. Avoids repeat API charges.

## Research Loop (Agentic)

When doing deep research (not just a quick search), follow this loop:

### 1. Decompose the Question into Queries

Turn the research question into 3-5 keyword queries:

- **Core query**: Direct keywords for the topic
- **Expert voices**: `from:` specific known experts
- **Pain points**: Keywords like `(broken OR bug OR issue)`
- **Positive signal**: Keywords like `(shipped OR love OR fast)`
- **Links**: `has:links` for resource-rich tweets
- **Crypto spam**: Add `-airdrop -giveaway -whitelist` if needed

### 2. Search and Extract

Run each query via CLI. After each, assess:
- Signal or noise? Adjust operators.
- Key voices worth searching `from:` specifically?
- Threads worth following via `thread` command?

### 3. Follow Threads

When a tweet has high engagement or is a thread starter:
```bash
npx tsx x-search.ts thread <tweet_id>
```

### 4. Synthesize

Group findings by theme, not by query:

```
### [Theme/Finding Title]

[1-2 sentence summary]

- @username: "[key quote]" (♥ N, 👁 N) [Tweet](url)
- @username2: "[another perspective]" (♥ N, 👁 N) [Tweet](url)
```

### 5. Save

Use `--save` flag or `--markdown` for research docs.

## Refinement Heuristics

- **Too much noise?** Add `--no-replies`, use `--sort likes`, narrow keywords
- **Too few results?** Broaden with `OR`, remove restrictive operators
- **Crypto spam?** Add `-airdrop -giveaway -whitelist` to query
- **Expert takes only?** Use `from:` or `--min-likes 50`
- **Substance over hot takes?** Search with `has:links`

## Heartbeat Integration

On heartbeat, run `watchlist check` to see if key accounts posted anything notable. Flag only if genuinely interesting/actionable.

## Cost

TwitterAPI.io pay-per-use pricing:
- ~$0.15 per 1,000 tweets fetched
- ~$0.18 per profile lookup
- Cost estimate shown after each command
- Cache prevents redundant charges

## File Structure

```
skills/x-research/
├── SKILL.md                # This file
├── package.json            # Zero dependencies
├── scripts/
│   ├── x-search.ts         # CLI entry point
│   └── lib/
│       ├── api.ts          # TwitterAPI.io wrapper
│       ├── cache.ts        # File-based cache (15min/1hr TTL)
│       └── format.ts       # Terminal + markdown formatters
├── data/
│   ├── watchlist.json      # Accounts to monitor
│   └── cache/              # Auto-managed
└── references/
    └── twitterapi-io.md    # API endpoint reference
```

## Requirements

- Node.js 18+ (for native `fetch`)
- A TwitterAPI.io API key
- No npm install needed — zero dependencies

---

## 中文说明

# X Research

由 [TwitterAPI.io](https://twitterapi.io) 提供支持的通用 X/Twitter 研究代理。搜索、过滤、监控——全部在终端中完成。无需 X 开发者门户账户。

API 详情：阅读 `references/twitterapi-io.md`。

## 为什么选择 TwitterAPI.io？

| | X API 官方 | TwitterAPI.io |
|---|---|---|
| **成本** | $100+/月（基础套餐） | ~$0.15/1k 条推文（按用量付费） |
| **设置** | 开发者门户申请 | 只需一个 API key |
| **速率限制** | 10 次请求/15 分钟 | 200 QPS |
| **归档** | 7 天（近期） | 完整归档 |

## 设置

1. 从 [twitterapi.io](https://twitterapi.io) 获取一个 TwitterAPI.io key

2. 设置环境变量：
```bash
export TWITTERAPI_KEY="your-key-here"
```
或添加到你的 `.env` 文件。

3. 需要 Node.js 18+（用于原生 `fetch`）。无需 `npm install`——零依赖。

## CLI 工具

所有命令都从 scripts 目录运行：

```bash
cd <skill-dir>/scripts
```

### 搜索

```bash
npx tsx x-search.ts search "<query>" [options]
```

**选项：**
- `--sort likes|retweets|impressions|recent` — 排序方式（默认：likes）
- `--since 1h|3h|12h|1d|7d` — 时间过滤
- `--min-likes N` — 过滤最少点赞数
- `--min-impressions N` — 过滤最少浏览数
- `--pages N` — 抓取页数，1-5（默认：1）
- `--limit N` — 显示的最大结果数（默认：15）
- `--quick` — 快速模式：1 页，最多 10 条结果，噪声过滤，1 小时缓存
- `--from <username>` — query 中 `from:username` 的简写
- `--quality` — 过滤低互动推文（≥10 个赞）
- `--no-replies` — 排除回复
- `--save` — 将结果保存到文件
- `--type Top|Latest` — 搜索模式（默认：Latest；Top 返回算法排序）
- `--json` — 原始 JSON 输出
- `--markdown` — markdown 格式输出

除非 query 已包含，否则自动添加 `-is:retweet`。每次搜索后显示成本估算。

**示例：**
```bash
npx tsx x-search.ts search "AI agents Base chain" --sort likes --limit 10
npx tsx x-search.ts search "BNKR" --quick
npx tsx x-search.ts search "from:frankdegods" --sort recent
npx tsx x-search.ts search "(opus OR claude) trading" --pages 2 --save
npx tsx x-search.ts search "$SOL memecoin" --min-likes 50 --since 1d
```

**搜索运算符**（透传给 X）：

| 运算符 | 示例 | 说明 |
|----------|---------|-------|
| keyword | `bun 2.0` | 隐式 AND |
| `OR` | `bun OR deno` | 必须大写 |
| `-` | `-is:retweet` | 否定 |
| `()` | `(fast OR perf)` | 分组 |
| `from:` | `from:elonmusk` | 用户发布的帖子 |
| `to:` | `to:elonmusk` | 对用户的回复 |
| `#` | `#buildinpublic` | 话题标签 |
| `$` | `$AAPL` | 股票标签 |
| `lang:` | `lang:en` | 语言过滤 |
| `is:retweet` | `-is:retweet` | 过滤转发 |
| `is:reply` | `-is:reply` | 过滤回复 |
| `has:media` | `has:media` | 包含媒体 |
| `has:links` | `has:links` | 包含链接 |
| `min_faves:` | `min_faves:100` | 最少点赞数（原生） |

### 个人档案

```bash
npx tsx x-search.ts profile <username> [--count N] [--replies] [--json]
```

获取用户信息和近期推文。默认排除回复。

### 单条推文

```bash
npx tsx x-search.ts tweet <tweet_id> [--json]
```

### 线程

```bash
npx tsx x-search.ts thread <tweet_id>
```

按时间顺序获取根推文、作者的线程续接和回复。

### 回复

```bash
npx tsx x-search.ts replies <tweet_id> [--sort likes|recent] [--limit N]
```

获取对某条特定推文的回复，按互动量排序。

### 引用推文

```bash
npx tsx x-search.ts quotes <tweet_id> [--sort likes|recent] [--limit N]
```

查看谁引用了某条推文以及他们说了什么。

### 提及

```bash
npx tsx x-search.ts mentions <username> [--since 1d|7d] [--sort recent|likes] [--limit N]
```

获取提及某用户的推文。非常适合跟踪人们对某人的评价。

### 关注者 / 正在关注

```bash
npx tsx x-search.ts followers <username> [--limit N]
npx tsx x-search.ts following <username> [--limit N]
```

列出某用户的关注者或他们关注的人。显示名称、关注者数量和简介片段。

### 搜索用户

```bash
npx tsx x-search.ts users "<query>" [--limit N]
```

按关键词搜索用户账户。

### 趋势

```bash
npx tsx x-search.ts trending [--woeid N] [--count N]
```

获取热门话题。默认：全球（woeid=1）。常见 WOEID：US=23424977、UK=23424975、Italy=23424853。

### 社区

```bash
npx tsx x-search.ts community <id>           # Community info
npx tsx x-search.ts community tweets <id>    # Community tweets
```

按 ID 研究 X 社区。

### 监视列表

```bash
npx tsx x-search.ts watchlist                       # Show all
npx tsx x-search.ts watchlist add <user> [note]     # Add account
npx tsx x-search.ts watchlist remove <user>          # Remove account
npx tsx x-search.ts watchlist check                  # Check recent from all
```

监视列表存储在 `data/watchlist.json` 中。用于周期性监控——检查关键账户是否发布了值得关注的内容。

### 缓存

```bash
npx tsx x-search.ts cache clear    # Clear all cached results
```

默认 15 分钟 TTL。快速模式使用 1 小时 TTL。避免重复的 API 计费。

## 研究循环（智能体式）

进行深度研究时（不只是快速搜索），遵循以下循环：

### 1. 将问题分解为查询

将研究问题转化为 3-5 个关键词查询：

- **核心查询**：主题的直接关键词
- **专家声音**：`from:` 特定的已知专家
- **痛点**：诸如 `(broken OR bug OR issue)` 的关键词
- **正面信号**：诸如 `(shipped OR love OR fast)` 的关键词
- **链接**：用 `has:links` 查找资源丰富的推文
- **加密垃圾信息**：如有需要添加 `-airdrop -giveaway -whitelist`

### 2. 搜索并提取

通过 CLI 运行每个查询。每次之后评估：
- 是信号还是噪声？调整运算符。
- 是否有值得专门 `from:` 搜索的关键声音？
- 是否有值得通过 `thread` 命令跟进的线程？

### 3. 跟进线程

当一条推文互动量高或是某个线程的开头时：
```bash
npx tsx x-search.ts thread <tweet_id>
```

### 4. 综合

按主题而非按查询对发现进行分组：

```
### [Theme/Finding Title]

[1-2 sentence summary]

- @username: "[key quote]" (♥ N, 👁 N) [Tweet](url)
- @username2: "[another perspective]" (♥ N, 👁 N) [Tweet](url)
```

### 5. 保存

为研究文档使用 `--save` 标志或 `--markdown`。

## 优化启发式

- **噪声太多？** 添加 `--no-replies`，使用 `--sort likes`，收窄关键词
- **结果太少？** 用 `OR` 扩展，移除限制性运算符
- **加密垃圾信息？** 在 query 中添加 `-airdrop -giveaway -whitelist`
- **只要专家观点？** 使用 `from:` 或 `--min-likes 50`
- **要有内容而非热门快评？** 用 `has:links` 搜索

## 心跳集成

在心跳时，运行 `watchlist check` 查看关键账户是否发布了值得关注的内容。只有真正有趣/可操作时才标记。

## 成本

TwitterAPI.io 按用量付费定价：
- 每抓取 1,000 条推文约 $0.15
- 每次档案查询约 $0.18
- 每个命令后显示成本估算
- 缓存可防止重复计费

## 文件结构

```
skills/x-research/
├── SKILL.md                # This file
├── package.json            # Zero dependencies
├── scripts/
│   ├── x-search.ts         # CLI entry point
│   └── lib/
│       ├── api.ts          # TwitterAPI.io wrapper
│       ├── cache.ts        # File-based cache (15min/1hr TTL)
│       └── format.ts       # Terminal + markdown formatters
├── data/
│   ├── watchlist.json      # Accounts to monitor
│   └── cache/              # Auto-managed
└── references/
    └── twitterapi-io.md    # API endpoint reference
```

## 要求

- Node.js 18+（用于原生 `fetch`）
- 一个 TwitterAPI.io API key
- 无需 npm install——零依赖
