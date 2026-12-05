---
name: desearch-ai-search
description: 由人工智能驱动的搜索，可聚合和总结多个来源的结果，包括网络、X/Twitter、Reddit、黑客新闻、YouTube、ArXiv 和维基百科。当您需要来自互联网和社交平台的综合答案或精选链接时，请使用此选项。
description_en: "AI-powered search that aggregates and summarizes results from multiple sources, including the web, X/Twitter, Reddit, Hacker News, YouTube, ArXiv, and Wikipedia. Use this option when you need comprehensive answers or curated links from the internet and social platforms."
description_ar: "بحث مدعوم بالذكاء الاصطناعي يقوم بتجميع النتائج من مصادر متعددة وتلخيصها، بما في ذلك الويب وX/Twitter وReddit وHacker News وYouTube وArXiv وWikipedia. استخدم هذا الخيار عندما تحتاج إلى إجابات شاملة أو روابط منظمة من الإنترنت ومنصات التواصل الاجتماعي."
description_ms: "Carian dikuasakan AI yang mengagregat dan meringkaskan hasil daripada berbilang sumber, termasuk web, X/Twitter, Reddit, Hacker News, YouTube, ArXiv dan Wikipedia. Gunakan apabila anda memerlukan jawapan menyeluruh atau pautan pilihan daripada internet dan platform sosial."
description_vi: "Tìm kiếm do AI hỗ trợ, tổng hợp và tóm tắt kết quả từ nhiều nguồn, gồm web, X/Twitter, Reddit, Hacker News, YouTube, ArXiv và Wikipedia. Dùng khi bạn cần câu trả lời tổng hợp hoặc liên kết tuyển chọn từ internet và các nền tảng xã hội."
metadata: {"clawdbot":{"emoji":"🔎","homepage":"https://desearch.ai","requires":{"env":["DESEARCH_API_KEY"]}}}
---

# AI Search By Desearch

AI-powered multi-source search that aggregates results from web, Reddit, Hacker News, YouTube, ArXiv, Wikipedia, and X/Twitter — returning either 
summarized answers or curated links.

## Quick Start

1. Get an API key from https://console.desearch.ai
2. Set environment variable: `export DESEARCH_API_KEY='your-key-here'`

## Usage

```bash
# AI contextual search (summarized results from multiple sources)
desearch.py ai_search "What is Bittensor?" --tools web,reddit,youtube

# AI web link search (curated links from specific sources)
desearch.py ai_web "machine learning papers" --tools arxiv,web,wikipedia

# AI X/Twitter link search (curated post links)
desearch.py ai_x "crypto market trends" --count 20
```

## Commands

| Command | Description |
|---------|-------------|
| `ai_search` | AI-summarized search across multiple sources. Returns aggregated results with context. |
| `ai_web` | AI-curated link search. Returns the most relevant links from chosen sources. |
| `ai_x` | AI-powered X/Twitter search. Returns the most relevant post links for a topic. |

## Options

| Option | Description | Applies to |
|--------|-------------|------------|
| `--tools`, `-t` | Sources to search: `web`, `hackernews`, `reddit`, `wikipedia`, `youtube`, `arxiv`, `twitter` (comma-separated) | Both |
| `--count`, `-n` | Number of results (default: 10, max: 200) | All |
| `--date-filter` | Time filter: `PAST_24_HOURS`, `PAST_2_DAYS`, `PAST_WEEK`, `PAST_2_WEEKS`, `PAST_MONTH`, `PAST_2_MONTHS`, `PAST_YEAR`, `PAST_2_YEARS` | `ai_search` |

## Examples

### Research a topic with AI summary
```bash
desearch.py ai_search "What are the latest developments in quantum computing?" --tools web,arxiv,reddit
```

### Find academic papers
```bash
desearch.py ai_web "transformer architecture improvements 2026" --tools arxiv,web
```

### Get recent news from multiple sources
```bash
desearch.py ai_search "AI regulation news" --tools web,hackernews,reddit --date-filter PAST_WEEK
```

### Find YouTube tutorials
```bash
desearch.py ai_web "learn rust programming" --tools youtube,web
```

### AI-curated X/Twitter links on a topic
```bash
desearch.py ai_x "latest AI breakthroughs" --count 20
```

## Response

### Example (truncated)
```json
{
  "tweets": [
    {
      "id": "2023465890369728573",
      "text": "Superposition allows qubits to encode multiple possibilities...",
      "url": "https://x.com/rukky_003/status/2023465890369728573",
      "created_at": "2026-02-16T18:33:57.000Z",
      "like_count": 5,
      "retweet_count": 0,
      "view_count": 155,
      "reply_count": 0,
      "quote_count": 2,
      "lang": "en",
      "is_retweet": false,
      "is_quote_tweet": true,
      "media": [],
      "user": {
        "id": "1316260427190472704",
        "username": "rukky_003",
        "name": "RuqoCrypto 🧠",
        "url": "https://x.com/rukky_003",
        "followers_count": 2424,
        "verified": false,
        "is_blue_verified": true
      }
    }
  ],
  "search": [
    {
      "title": "What Is Quantum Computing? | IBM",
      "link": "https://www.ibm.com/think/topics/quantum-computing",
      "snippet": "Quantum computers take advantage of quantum mechanics..."
    }
  ],
  "miner_link_scores": {
    "2023465890369728573": "HIGH",
    "https://www.ibm.com/think/topics/quantum-computing": "MEDIUM"
  },
  "completion": "Quantum computing uses qubits that leverage superposition and entanglement to compute in fundamentally different ways than classical computers..."
}
```

### Notes
- `miner_link_scores` keys are tweet IDs for Twitter results and full URLs for web results. Values are `"HIGH"`, `"MEDIUM"`, or `"LOW"`.
- `media` is always an array; empty `[]` when no media is attached.
- `completion` is always a string; empty string `""` if summarization fails.

### Errors
Status 401, Unauthorized (e.g., missing/invalid API key)
```json
{
  "detail": "Invalid or missing API key"
}
```

Status 402, Payment Required (e.g., balance depleted)
```json
{
  "detail": "Insufficient balance, please add funds to your account to continue using the service."
}
```


## Resources
- [API Reference](https://desearch.ai/docs/api-reference/post-desearch-ai-search)
- [Desearch Console](https://console.desearch.ai)

---

## 中文说明

# Desearch AI 搜索

由 AI 驱动的多源搜索，可聚合来自 web、Reddit、Hacker News、YouTube、ArXiv、Wikipedia 和 X/Twitter 的结果——返回总结后的答案或精选链接。

## 快速开始

1. 从 https://console.desearch.ai 获取 API 密钥
2. 设置环境变量：`export DESEARCH_API_KEY='your-key-here'`

## 用法

```bash
# AI contextual search (summarized results from multiple sources)
desearch.py ai_search "What is Bittensor?" --tools web,reddit,youtube

# AI web link search (curated links from specific sources)
desearch.py ai_web "machine learning papers" --tools arxiv,web,wikipedia

# AI X/Twitter link search (curated post links)
desearch.py ai_x "crypto market trends" --count 20
```

## 命令

| 命令 | 说明 |
|---------|-------------|
| `ai_search` | 跨多个来源的 AI 总结式搜索。返回带上下文的聚合结果。 |
| `ai_web` | AI 精选链接搜索。从所选来源返回最相关的链接。 |
| `ai_x` | AI 驱动的 X/Twitter 搜索。返回某个主题最相关的帖子链接。 |

## 选项

| 选项 | 说明 | 适用于 |
|--------|-------------|------------|
| `--tools`, `-t` | 要搜索的来源：`web`、`hackernews`、`reddit`、`wikipedia`、`youtube`、`arxiv`、`twitter`（逗号分隔） | 两者 |
| `--count`, `-n` | 结果数量（默认：10，最大：200） | 全部 |
| `--date-filter` | 时间筛选：`PAST_24_HOURS`、`PAST_2_DAYS`、`PAST_WEEK`、`PAST_2_WEEKS`、`PAST_MONTH`、`PAST_2_MONTHS`、`PAST_YEAR`、`PAST_2_YEARS` | `ai_search` |

## 示例

### 用 AI 总结调研某个主题
```bash
desearch.py ai_search "What are the latest developments in quantum computing?" --tools web,arxiv,reddit
```

### 查找学术论文
```bash
desearch.py ai_web "transformer architecture improvements 2026" --tools arxiv,web
```

### 从多个来源获取近期新闻
```bash
desearch.py ai_search "AI regulation news" --tools web,hackernews,reddit --date-filter PAST_WEEK
```

### 查找 YouTube 教程
```bash
desearch.py ai_web "learn rust programming" --tools youtube,web
```

### 某个主题的 AI 精选 X/Twitter 链接
```bash
desearch.py ai_x "latest AI breakthroughs" --count 20
```

## 响应

### 示例（已截断）
```json
{
  "tweets": [
    {
      "id": "2023465890369728573",
      "text": "Superposition allows qubits to encode multiple possibilities...",
      "url": "https://x.com/rukky_003/status/2023465890369728573",
      "created_at": "2026-02-16T18:33:57.000Z",
      "like_count": 5,
      "retweet_count": 0,
      "view_count": 155,
      "reply_count": 0,
      "quote_count": 2,
      "lang": "en",
      "is_retweet": false,
      "is_quote_tweet": true,
      "media": [],
      "user": {
        "id": "1316260427190472704",
        "username": "rukky_003",
        "name": "RuqoCrypto 🧠",
        "url": "https://x.com/rukky_003",
        "followers_count": 2424,
        "verified": false,
        "is_blue_verified": true
      }
    }
  ],
  "search": [
    {
      "title": "What Is Quantum Computing? | IBM",
      "link": "https://www.ibm.com/think/topics/quantum-computing",
      "snippet": "Quantum computers take advantage of quantum mechanics..."
    }
  ],
  "miner_link_scores": {
    "2023465890369728573": "HIGH",
    "https://www.ibm.com/think/topics/quantum-computing": "MEDIUM"
  },
  "completion": "Quantum computing uses qubits that leverage superposition and entanglement to compute in fundamentally different ways than classical computers..."
}
```

### 注意事项
- `miner_link_scores` 的键对于 Twitter 结果是推文 ID，对于 web 结果是完整 URL。值为 `"HIGH"`、`"MEDIUM"` 或 `"LOW"`。
- `media` 始终是数组；未附加媒体时为空 `[]`。
- `completion` 始终是字符串；总结失败时为空字符串 `""`。

### 错误
状态 401，未授权（例如，缺失/无效的 API 密钥）
```json
{
  "detail": "Invalid or missing API key"
}
```

状态 402，需要付款（例如，余额耗尽）
```json
{
  "detail": "Insufficient balance, please add funds to your account to continue using the service."
}
```


## 资源
- [API Reference](https://desearch.ai/docs/api-reference/post-desearch-ai-search)
- [Desearch Console](https://console.desearch.ai)
