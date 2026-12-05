---
name: tavily
description: AI-optimized web search via Tavily API. Returns concise, relevant results for AI agents.
description_zh: "通过 Tavily API 进行 AI 优化的网络搜索。为 AI 代理返回简洁、相关的结果。"
description_ar: "بحث ويب محسّن بالذكاء الاصطناعي عبر Tavily API. يعيد نتائج موجزة وذات صلة لوكلاء الذكاء الاصطناعي."
description_ms: "Carian web dioptimumkan AI melalui Tavily API. Memulangkan hasil yang ringkas dan relevan untuk ejen AI."
description_vi: "Tìm kiếm web tối ưu cho AI qua API Tavily. Trả về kết quả ngắn gọn, liên quan cho agent AI."
homepage: https://tavily.com
metadata: {"clawdbot":{"emoji":"🔍","requires":{"bins":["node"],"env":["TAVILY_API_KEY"]},"primaryEnv":"TAVILY_API_KEY"}}
---

# Tavily Search

AI-optimized web search using Tavily API. Designed for AI agents - returns clean, relevant content.

## Search

```bash
node {baseDir}/scripts/search.mjs "query"
node {baseDir}/scripts/search.mjs "query" -n 10
node {baseDir}/scripts/search.mjs "query" --deep
node {baseDir}/scripts/search.mjs "query" --topic news
```

## Options

- `-n <count>`: Number of results (default: 5, max: 20)
- `--deep`: Use advanced search for deeper research (slower, more comprehensive)
- `--topic <topic>`: Search topic - `general` (default) or `news`
- `--days <n>`: For news topic, limit to last n days

## Extract content from URL

```bash
node {baseDir}/scripts/extract.mjs "https://example.com/article"
```

Notes:
- Needs `TAVILY_API_KEY` from https://tavily.com
- Tavily is optimized for AI - returns clean, relevant snippets
- Use `--deep` for complex research questions
- Use `--topic news` for current events
