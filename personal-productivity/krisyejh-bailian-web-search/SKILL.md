---
name: bailian-web-search
description: 通过百联（阿里巴巴 ModelStdio）API 进行人工智能优化的网络搜索。返回法学硕士的多源、简洁的网络搜索结果。
description_en: "AI-optimized web search via Bailian (Alibaba ModelStdio) API. Returns multi-source, concise web search results for Master of Laws."
description_ar: "بحث الويب المحسّن بالذكاء الاصطناعي عبر Bailian (Alibaba ModelStdio) API. إرجاع نتائج بحث ويب موجزة ومتعددة المصادر عن درجة الماجستير في القانون."
description_ms: "Carian web dioptimumkan AI melalui Bailian (Alibaba ModelStdio) API. Memulangkan hasil carian web berbilang sumber dan ringkas untuk LLM."
description_vi: "Tìm kiếm web tối ưu hóa bằng AI qua Bách Liên (Alibaba ModelStdio) API. Trả về kết quả tìm kiếm web đa nguồn, súc tích cho LLM."
homepage: https://bailian.console.aliyun.com/cn-beijing?tab=app#/mcp-market/detail/WebSearch
metadata: {"clawdbot":{"emoji":"🔍","requires":{"bins":["bash","curl","jq"],"env":["DASHSCOPE_API_KEY"]},"primaryEnv":"DASHSCOPE_API_KEY"}}
---

# Bailian Web Search

AI-optimized web search using Bailian WebSearch(Enable_search) API. Designed for AI agents - returns clean, relevant content.

## Search

```bash
{baseDir}/scripts/mcp-websearch.sh "query"
{baseDir}/scripts/mcp-websearch.sh  "query"  10
```

## Options

- `<count>`: Number of results (default: 5, max: 20)
- `<query>`: User Query for Websearch
