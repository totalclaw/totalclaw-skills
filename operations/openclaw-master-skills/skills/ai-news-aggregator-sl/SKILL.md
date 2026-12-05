---
name: ai-news-aggregator-sl
description: >
  从 RSS 源、Tavily 搜索、Twitter/X 和 YouTube 抓取 AI 与科技新闻（默认）或任意自定义主题
  （加密货币、地缘政治等）。默认使用 OpenAI（或 DeepSeek / Claude）撰写一份英文社论式摘要，
  然后发布到 Discord。支持任意时间范围（今天、最近 3 天、上周）。当用户请求新闻、摘要、
  热门话题或任意主题的 YouTube 动态时触发。
description_en: "Scrape AI and tech news (default) or any custom topic (crypto, geopolitics, etc.) from RSS feeds, Tavily search, Twitter/X, and YouTube. By default, write an English editorial-style summary using OpenAI (or DeepSeek / Claude), then post it to Discord. Supports any time range (today, last 3 days, last week). Trigger when the user requests news, summaries, trending topics, or YouTube activity on any topic."
description_ar: "اجمع أخبار الذكاء الاصطناعي والتقنية (افتراضيًا) أو أي موضوع مخصص (العملات المشفرة والجيوسياسة وغيرها) من مصادر RSS وبحث Tavily وTwitter/X وYouTube. استخدم افتراضيًا OpenAI (أو DeepSeek / Claude) لكتابة ملخص افتتاحي بالإنجليزية، ثم انشره على Discord. يدعم أي نطاق زمني (اليوم، آخر 3 أيام، الأسبوع الماضي). يُفعّل عند طلب المستخدم أخبارًا أو ملخصات أو مواضيع رائجة أو مستجدات YouTube حول أي موضوع."
description_ms: "Ambil berita AI dan teknologi (lalai) atau mana-mana topik tersuai (kripto, geopolitik, dll.) daripada suapan RSS, carian Tavily, Twitter/X dan YouTube. Secara lalai gunakan OpenAI (atau DeepSeek / Claude) untuk menulis ringkasan gaya editorial dalam bahasa Inggeris, kemudian terbitkan ke Discord. Menyokong mana-mana julat masa (hari ini, 3 hari lepas, minggu lepas). Dicetuskan apabila pengguna meminta berita, ringkasan, topik trending atau kemas kini YouTube bagi mana-mana topik."
description_vi: "Thu thập tin tức AI và công nghệ (mặc định) hoặc bất kỳ chủ đề tùy chỉnh nào (tiền mã hóa, địa chính trị, v.v.) từ nguồn RSS, tìm kiếm Tavily, Twitter/X và YouTube. Mặc định dùng OpenAI (hoặc DeepSeek / Claude) để viết bản tóm tắt dạng xã luận bằng tiếng Anh, sau đó đăng lên Discord. Hỗ trợ mọi khoảng thời gian (hôm nay, 3 ngày qua, tuần trước). Kích hoạt khi người dùng yêu cầu tin tức, tóm tắt, chủ đề nổi bật hoặc cập nhật YouTube về bất kỳ chủ đề nào."
version: 1.5.1

metadata:
  openclaw:
    emoji: 🦞
    os: [linux, mac, windows]
    primaryEnv: OPENAI_API_KEY
    requires:
      env:
        - DISCORD_WEBHOOK_URL     # Required: Discord channel webhook to post results
      optionalEnv:
        - OPENAI_API_KEY          # Required if using OpenAI provider (default)
        - DEEPSEEK_API_KEY        # Required if using DeepSeek provider
        - ANTHROPIC_API_KEY       # Required if using Claude provider
        - AI_PROVIDER             # Optional: deepseek | openai | claude (default: deepseek)
        - AI_MODEL                # Optional: override model name
        - TAVILY_API_KEY          # Optional: enables custom topic search
        - TWITTERAPI_IO_KEY       # Optional: enables Twitter/X trending
        - YOUTUBE_API_KEY         # Optional: enables YouTube results
      anyBins:
        - uv
    # Python dependencies declared inline in news_aggregator.py (PEP 723).
    # `uv run news_aggregator.py` installs them automatically — no manual setup needed.
---

# 🦞 AI News Aggregator

Collects news on any topic, writes an English editorial digest using your choice of AI provider, and posts it to Discord.

**Default (AI topic):** TechCrunch · The Verge · NYT Tech (RSS) + curated AI YouTube channels
**Custom topics:** Tavily news search + YouTube topic search (no Shorts, sorted by views)
**AI providers:** OpenAI (default) · DeepSeek · Anthropic Claude — switchable per request

---

## Network Endpoints

| Endpoint | Purpose | Condition |
|----------|---------|-----------|
| `https://api.deepseek.com/chat/completions` | AI editorial summarisation | Always (required) |
| `https://discord.com/api/webhooks/...` | Post digest to Discord | Always (required) |
| `https://techcrunch.com/.../feed/` | RSS news (AI topic) | Default AI topic only |
| `https://www.theverge.com/rss/...` | RSS news (AI topic) | Default AI topic only |
| `https://www.nytimes.com/svc/collections/...` | RSS news (AI topic) | Default AI topic only |
| `https://api.tavily.com/search` | Custom topic news search | Only if `TAVILY_API_KEY` set |
| `https://api.twitterapi.io/twitter/tweet/advanced_search` | Twitter search | Only if `TWITTERAPI_IO_KEY` set |
| `https://www.googleapis.com/youtube/v3/...` | YouTube search | Only if `YOUTUBE_API_KEY` set |

The script does **not** contact OpenAI endpoints. The `openai` package is used solely as an HTTP client pointed at `https://api.deepseek.com`. `OPENAI_API_KEY` is explicitly removed from the environment at startup.

---

## Usage Examples

- "Get today's AI news"
- "Collect news about crypto"
- "Last week's news about climate change"
- "What's trending in AI today?"
- "Get crypto news from the last 3 days using OpenAI"
- "Show me recent Bitcoin YouTube videos"
- "Summarise WWIII news with Claude"
- "AI news using GPT-4o"
- "AI news dry run" *(preview without posting to Discord)*
- "Test my Discord webhook"

---

## API Keys

| Key | Required | Where to get it |
|-----|----------|----------------|
| `DISCORD_WEBHOOK_URL` | ✅ Always | Discord → Channel Settings → Integrations → Webhooks → Copy URL |
| `DEEPSEEK_API_KEY` | If using DeepSeek (default) | [platform.deepseek.com/api_keys](https://platform.deepseek.com/api_keys) |
| `OPENAI_API_KEY` | If using OpenAI | [platform.openai.com/api-keys](https://platform.openai.com/api-keys) |
| `ANTHROPIC_API_KEY` | If using Claude | [console.anthropic.com](https://console.anthropic.com) → API Keys |
| `TAVILY_API_KEY` | For custom topics | [app.tavily.com](https://app.tavily.com) |
| `TWITTERAPI_IO_KEY` | Optional | [twitterapi.io](https://twitterapi.io) |
| `YOUTUBE_API_KEY` | Optional | [console.cloud.google.com](https://console.cloud.google.com) → YouTube Data API v3 |

## AI Providers & Models

| Provider | `--provider` value | Default model | Best for |
|----------|--------------------|---------------|---------|
| OpenAI | `openai` **(default)** | `gpt-4o-mini` | Quality, reliability |
| DeepSeek | `deepseek` | `deepseek-chat` | Cost-effective, fast |
| Claude | `claude` | `claude-3-5-haiku-20241022` | Nuanced writing |

Override per request using the `--provider` flag. Set a permanent non-default with `openclaw config set env.AI_PROVIDER '"deepseek"'`. Override the model with `--model` (e.g. `--model gpt-4o` or `--model claude-3-5-sonnet-20241022`).

---

## Implementation

**IMPORTANT:** Always run `news_aggregator.py` using the steps below. Do NOT search the web manually or improvise a response — the script handles all fetching, summarisation, and Discord posting.

### Step 1 — Locate the script

The script is bundled with this skill. Find it:

```bash
SKILL_DIR=$(ls -d ~/.openclaw/skills/ai-news-aggregator-sl 2>/dev/null || ls -d ~/.openclaw/skills/news-aggregator 2>/dev/null)
SCRIPT="$SKILL_DIR/news_aggregator.py"
echo "Script: $SCRIPT"
ls "$SCRIPT"
```

### Step 2 — Check uv is available

```bash
which uv && uv --version || echo "uv not found"
```

If `uv` is not found, ask the user to install it from their system package manager or from [https://docs.astral.sh/uv/getting-started/installation/](https://docs.astral.sh/uv/getting-started/installation/). Do not run a curl-pipe-sh command on the user's behalf.

### Step 3 — API keys

Env vars are passed automatically by OpenClaw from its config. No `.env` file is needed.

Verify the required keys are set (without revealing values):

```bash
[[ -n "$OPENAI_API_KEY" ]]      && echo "OPENAI_API_KEY: set"      || echo "OPENAI_API_KEY: MISSING (required for default provider)"
[[ -n "$DISCORD_WEBHOOK_URL" ]] && echo "DISCORD_WEBHOOK_URL: set" || echo "DISCORD_WEBHOOK_URL: MISSING"
```

If any are missing, ask the user to register them:
```
openclaw config set env.OPENAI_API_KEY '<key>'
openclaw config set env.DISCORD_WEBHOOK_URL '<url>'
# Optional alternatives:
openclaw config set env.DEEPSEEK_API_KEY '<key>'
openclaw config set env.ANTHROPIC_API_KEY '<key>'
```

### Step 4 — Parse the request

Extract **topic**, **days**, and **provider** from what the user said:

For AI provider:

| User said | --provider | --model |
|-----------|-----------|---------|
| "use OpenAI" / "with GPT" / "using ChatGPT" | `--provider openai` | *(omit)* |
| "use Claude" / "with Anthropic" | `--provider claude` | *(omit)* |
| "use DeepSeek" / nothing specified | *(omit — default)* | *(omit)* |
| "use GPT-4o" / "with gpt-4o" | `--provider openai` | `--model gpt-4o` |
| "use claude sonnet" | `--provider claude` | `--model claude-3-5-sonnet-20241022` |
| "use deepseek reasoner" | `--provider deepseek` | `--model deepseek-reasoner` |

Extract **topic** and **days** from what the user said:

| User said | --topic | --days |
|-----------|---------|--------|
| "AI news" / "tech news" / nothing specific | *(omit — default AI)* | 1 |
| "crypto news" | `--topic "crypto"` | 1 |
| "news about climate change" | `--topic "climate change"` | 1 |
| "last week's crypto news" | `--topic "crypto"` | 7 |
| "last 3 days of Bitcoin news" | `--topic "Bitcoin"` | 3 |
| "yesterday's AI news" | *(omit topic)* | 1 |
| "this week in AI" | *(omit topic)* | 7 |

For report type:

| User said | flag to add |
|-----------|-------------|
| "news" / "articles" / "digest" | `--report news` |
| "trending" / "Twitter" / "YouTube" | `--report trending` |
| "dry run" / "preview" / "don't post" | `--dry-run` |
| "test Discord" / "test webhook" | `--test-discord` |
| anything else | *(omit — runs all)* |

### Step 5 — Run with uv

`uv run` automatically installs all dependencies from the script's inline metadata — no venv setup needed.

```bash
uv run "$SCRIPT" [--topic "TOPIC"] [--days N] [--report TYPE] [--provider PROVIDER] [--model MODEL] [--dry-run]
```

Examples:

```bash
# AI news today — DeepSeek (default)
uv run "$SCRIPT"

# Crypto news using OpenAI
uv run "$SCRIPT" --topic "crypto" --provider openai

# Last week's climate news using Claude
uv run "$SCRIPT" --topic "climate change" --days 7 --provider claude

# Use a specific model
uv run "$SCRIPT" --topic "Bitcoin" --provider openai --model gpt-4o

# Trending AI on Twitter and YouTube
uv run "$SCRIPT" --report trending

# Preview without posting to Discord
uv run "$SCRIPT" --topic "Bitcoin" --dry-run

# Test webhook connection
uv run "$SCRIPT" --test-discord
```

### Step 6 — Report back

Tell the user what was posted to Discord, how many items were found per source, and note any skipped sources (e.g. "YouTube skipped — YOUTUBE_API_KEY not set").

---

## 中文说明

# 🦞 AI 新闻聚合器

收集任意主题的新闻，使用你选择的 AI 服务商撰写一份英文社论式摘要，并发布到 Discord。

**默认（AI 主题）：** TechCrunch · The Verge · NYT Tech（RSS）+ 精选 AI YouTube 频道
**自定义主题：** Tavily 新闻搜索 + YouTube 主题搜索（不含 Shorts，按观看量排序）
**AI 服务商：** OpenAI（默认）· DeepSeek · Anthropic Claude —— 可按请求切换

---

## 网络端点

| 端点 | 用途 | 条件 |
|----------|---------|-----------|
| `https://api.deepseek.com/chat/completions` | AI 社论式摘要 | 始终（必需） |
| `https://discord.com/api/webhooks/...` | 将摘要发布到 Discord | 始终（必需） |
| `https://techcrunch.com/.../feed/` | RSS 新闻（AI 主题） | 仅默认 AI 主题 |
| `https://www.theverge.com/rss/...` | RSS 新闻（AI 主题） | 仅默认 AI 主题 |
| `https://www.nytimes.com/svc/collections/...` | RSS 新闻（AI 主题） | 仅默认 AI 主题 |
| `https://api.tavily.com/search` | 自定义主题新闻搜索 | 仅当设置了 `TAVILY_API_KEY` |
| `https://api.twitterapi.io/twitter/tweet/advanced_search` | Twitter 搜索 | 仅当设置了 `TWITTERAPI_IO_KEY` |
| `https://www.googleapis.com/youtube/v3/...` | YouTube 搜索 | 仅当设置了 `YOUTUBE_API_KEY` |

该脚本**不会**访问 OpenAI 端点。`openai` 包仅用作指向 `https://api.deepseek.com` 的 HTTP 客户端。`OPENAI_API_KEY` 会在启动时被显式地从环境中移除。

---

## 使用示例

- "Get today's AI news"
- "Collect news about crypto"
- "Last week's news about climate change"
- "What's trending in AI today?"
- "Get crypto news from the last 3 days using OpenAI"
- "Show me recent Bitcoin YouTube videos"
- "Summarise WWIII news with Claude"
- "AI news using GPT-4o"
- "AI news dry run" *(不发布到 Discord 的预览)*
- "Test my Discord webhook"

---

## API 密钥

| 密钥 | 是否必需 | 获取方式 |
|-----|----------|----------------|
| `DISCORD_WEBHOOK_URL` | ✅ 始终 | Discord → Channel Settings → Integrations → Webhooks → Copy URL |
| `DEEPSEEK_API_KEY` | 使用 DeepSeek 时（默认） | [platform.deepseek.com/api_keys](https://platform.deepseek.com/api_keys) |
| `OPENAI_API_KEY` | 使用 OpenAI 时 | [platform.openai.com/api-keys](https://platform.openai.com/api-keys) |
| `ANTHROPIC_API_KEY` | 使用 Claude 时 | [console.anthropic.com](https://console.anthropic.com) → API Keys |
| `TAVILY_API_KEY` | 用于自定义主题 | [app.tavily.com](https://app.tavily.com) |
| `TWITTERAPI_IO_KEY` | 可选 | [twitterapi.io](https://twitterapi.io) |
| `YOUTUBE_API_KEY` | 可选 | [console.cloud.google.com](https://console.cloud.google.com) → YouTube Data API v3 |

## AI 服务商与模型

| 服务商 | `--provider` 取值 | 默认模型 | 最适合 |
|----------|--------------------|---------------|---------|
| OpenAI | `openai` **（默认）** | `gpt-4o-mini` | 质量、可靠性 |
| DeepSeek | `deepseek` | `deepseek-chat` | 高性价比、快速 |
| Claude | `claude` | `claude-3-5-haiku-20241022` | 细腻的写作 |

使用 `--provider` 标志按请求覆盖。使用 `openclaw config set env.AI_PROVIDER '"deepseek"'` 设置永久的非默认值。使用 `--model` 覆盖模型（例如 `--model gpt-4o` 或 `--model claude-3-5-sonnet-20241022`）。

---

## 实现

**重要：** 始终按下面的步骤运行 `news_aggregator.py`。不要手动搜索网络或临时编造回复 —— 该脚本会处理所有抓取、摘要和 Discord 发布。

### 步骤 1 —— 定位脚本

该脚本随此技能一同打包。查找它：

```bash
SKILL_DIR=$(ls -d ~/.openclaw/skills/ai-news-aggregator-sl 2>/dev/null || ls -d ~/.openclaw/skills/news-aggregator 2>/dev/null)
SCRIPT="$SKILL_DIR/news_aggregator.py"
echo "Script: $SCRIPT"
ls "$SCRIPT"
```

### 步骤 2 —— 检查 uv 是否可用

```bash
which uv && uv --version || echo "uv not found"
```

如果找不到 `uv`，请让用户从其系统包管理器或 [https://docs.astral.sh/uv/getting-started/installation/](https://docs.astral.sh/uv/getting-started/installation/) 安装它。不要代表用户运行 curl-pipe-sh 命令。

### 步骤 3 —— API 密钥

环境变量由 OpenClaw 从其配置自动传入。无需 `.env` 文件。

验证必需的密钥是否已设置（不泄露其值）：

```bash
[[ -n "$OPENAI_API_KEY" ]]      && echo "OPENAI_API_KEY: set"      || echo "OPENAI_API_KEY: MISSING (required for default provider)"
[[ -n "$DISCORD_WEBHOOK_URL" ]] && echo "DISCORD_WEBHOOK_URL: set" || echo "DISCORD_WEBHOOK_URL: MISSING"
```

如有缺失，请让用户进行注册：
```
openclaw config set env.OPENAI_API_KEY '<key>'
openclaw config set env.DISCORD_WEBHOOK_URL '<url>'
# Optional alternatives:
openclaw config set env.DEEPSEEK_API_KEY '<key>'
openclaw config set env.ANTHROPIC_API_KEY '<key>'
```

### 步骤 4 —— 解析请求

从用户所说的内容中提取**主题（topic）**、**天数（days）**和**服务商（provider）**：

针对 AI 服务商：

| 用户所说 | --provider | --model |
|-----------|-----------|---------|
| "use OpenAI" / "with GPT" / "using ChatGPT" | `--provider openai` | *(省略)* |
| "use Claude" / "with Anthropic" | `--provider claude` | *(省略)* |
| "use DeepSeek" / 未指定 | *(省略 —— 默认)* | *(省略)* |
| "use GPT-4o" / "with gpt-4o" | `--provider openai` | `--model gpt-4o` |
| "use claude sonnet" | `--provider claude` | `--model claude-3-5-sonnet-20241022` |
| "use deepseek reasoner" | `--provider deepseek` | `--model deepseek-reasoner` |

从用户所说的内容中提取**主题（topic）**和**天数（days）**：

| 用户所说 | --topic | --days |
|-----------|---------|--------|
| "AI news" / "tech news" / 未指定具体内容 | *(省略 —— 默认 AI)* | 1 |
| "crypto news" | `--topic "crypto"` | 1 |
| "news about climate change" | `--topic "climate change"` | 1 |
| "last week's crypto news" | `--topic "crypto"` | 7 |
| "last 3 days of Bitcoin news" | `--topic "Bitcoin"` | 3 |
| "yesterday's AI news" | *(省略 topic)* | 1 |
| "this week in AI" | *(省略 topic)* | 7 |

针对报告类型：

| 用户所说 | 需添加的标志 |
|-----------|-------------|
| "news" / "articles" / "digest" | `--report news` |
| "trending" / "Twitter" / "YouTube" | `--report trending` |
| "dry run" / "preview" / "don't post" | `--dry-run` |
| "test Discord" / "test webhook" | `--test-discord` |
| 其他任何情况 | *(省略 —— 全部运行)* |

### 步骤 5 —— 使用 uv 运行

`uv run` 会从脚本的内联元数据自动安装所有依赖 —— 无需设置 venv。

```bash
uv run "$SCRIPT" [--topic "TOPIC"] [--days N] [--report TYPE] [--provider PROVIDER] [--model MODEL] [--dry-run]
```

示例：

```bash
# AI news today — DeepSeek (default)
uv run "$SCRIPT"

# Crypto news using OpenAI
uv run "$SCRIPT" --topic "crypto" --provider openai

# Last week's climate news using Claude
uv run "$SCRIPT" --topic "climate change" --days 7 --provider claude

# Use a specific model
uv run "$SCRIPT" --topic "Bitcoin" --provider openai --model gpt-4o

# Trending AI on Twitter and YouTube
uv run "$SCRIPT" --report trending

# Preview without posting to Discord
uv run "$SCRIPT" --topic "Bitcoin" --dry-run

# Test webhook connection
uv run "$SCRIPT" --test-discord
```

### 步骤 6 —— 反馈结果

告诉用户发布到 Discord 的内容、每个来源找到了多少条目，并说明任何被跳过的来源（例如 "YouTube skipped — YOUTUBE_API_KEY not set"）。
