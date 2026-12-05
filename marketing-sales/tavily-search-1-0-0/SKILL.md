---
name: tavily
description: 通过 Tavily API 进行人工智能优化的网络搜索。为 AI 代理返回简洁、相关的结果。
description_en: "AI-optimized web search with Tavily API. Return concise, relevant results to AI agents."
description_ar: "بحث الويب المحسّن بالذكاء الاصطناعي باستخدام Tavily API. قم بإرجاع النتائج المختصرة وذات الصلة إلى وكلاء الذكاء الاصطناعي."
description_ms: "Carian web dioptimumkan AI melalui Tavily API. Kembalikan hasil ringkas dan relevan untuk ejen AI."
description_vi: "Tìm kiếm web tối ưu cho AI qua Tavily API. Trả về kết quả ngắn gọn, liên quan cho tác nhân AI."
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

---

## 中文说明

# Tavily Search

使用 Tavily API 进行 AI 优化的网络搜索。专为 AI 代理设计——返回干净、相关的内容。

## 搜索

```bash
node {baseDir}/scripts/search.mjs "query"
node {baseDir}/scripts/search.mjs "query" -n 10
node {baseDir}/scripts/search.mjs "query" --deep
node {baseDir}/scripts/search.mjs "query" --topic news
```

## 选项

- `-n <count>`：结果数量（默认：5，最大：20）
- `--deep`：使用高级搜索进行更深入的研究（更慢，更全面）
- `--topic <topic>`：搜索主题——`general`（默认）或 `news`
- `--days <n>`：用于 news 主题，限制为最近 n 天

## 从 URL 提取内容

```bash
node {baseDir}/scripts/extract.mjs "https://example.com/article"
```

注意：
- 需要来自 https://tavily.com 的 `TAVILY_API_KEY`
- Tavily 针对 AI 进行了优化——返回干净、相关的摘要
- 对于复杂的研究问题使用 `--deep`
- 对于时事使用 `--topic news`
