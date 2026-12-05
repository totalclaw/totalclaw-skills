---
name: z.ai-web-search
description: 通过 Z.AI Web 搜索 API 进行 AI 优化的网络搜索。返回 LLM 处理的结构化结果（标题、URL、摘要）。
description_en: "AI-optimized web search with Z.AI Web Search API. Returns the structured results of LLM processing (title, URL, summary)."
description_ar: "بحث الويب المحسّن بالذكاء الاصطناعي باستخدام بحث الويب Z.AI API. إرجاع النتائج المنظمة لمعالجة LLM (العنوان، URL، الملخص)."
description_ms: "Carian web dioptimumkan AI melalui Z.AI Web Search API. Memulangkan hasil berstruktur yang diproses LLM (tajuk, URL, ringkasan)."
description_vi: "Tìm kiếm web tối ưu cho AI qua Z.AI Web Search API. Trả về kết quả có cấu trúc được LLM xử lý (tiêu đề, URL, tóm tắt)."
homepage: https://docs.z.ai/guides/tools/web-search
metadata: {"clawdbot":{"emoji":"🔍","requires":{"bins":["node"],"env":["ZAI_API_KEY"]},"primaryEnv":"ZAI_API_KEY"}}
---

# Z.AI Web Search

AI-optimized web search using Z.AI Web Search API. Designed for LLMs – returns structured results with titles, URLs, summaries, site names and favicons.

## Search

```bash
node {baseDir}/scripts/search.mjs "query"
node {baseDir}/scripts/search.mjs "query" -n 15
node {baseDir}/scripts/search.mjs "query" --domain sohu.com
node {baseDir}/scripts/search.mjs "query" --recency oneWeek
node {baseDir}/scripts/search.mjs "query" --days 7
```

## Options

- `-n <count>`: Number of results (default: 10, max: 50)
- `--domain <domain>`: Limit results to specified domain (e.g. `sohu.com`, `www.example.com`)
- `--recency <filter>`: Time range – `oneDay`, `oneWeek`, `oneMonth`, `oneYear`, `noLimit` (default)
- `--days <n>`: Shorthand for recency (1→oneDay, 7→oneWeek, 30→oneMonth, 365→oneYear)

## Extract content from URL

```bash
node {baseDir}/scripts/extract.mjs "https://example.com/article"
```

Note: Z.AI does not provide an extract API. This script uses native fetch to retrieve pages and strips HTML for basic text extraction. For richer content, use search results (they include summaries).

## Setup

- Get API key at [Z.AI Platform](https://chat.z.ai)
- Set `ZAI_API_KEY` in your environment
- Docs: [Web Search Guide](https://docs.z.ai/guides/tools/web-search)
