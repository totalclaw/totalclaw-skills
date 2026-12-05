---
name: perplexity
description: Search the web with AI-powered answers via Perplexity API. Returns grounded responses with citations. Supports batch queries.
description_zh: "通过 Perplexity API 使用 AI 驱动的答案进行网络搜索。返回带有引用的有据可依的回复。支持批量查询。"
description_ar: "ابحث في الويب بإجابات مدعومة بالذكاء الاصطناعي عبر Perplexity API. يعيد ردودًا موثقة بالمراجع. يدعم الاستعلامات الدفعية."
description_ms: "Cari web dengan jawapan berkuasa AI melalui Perplexity API. Memulangkan respons berasas dengan petikan. Menyokong pertanyaan kelompok."
description_vi: "Tìm kiếm web với câu trả lời do AI tạo qua API Perplexity. Trả về câu trả lời có căn cứ kèm trích dẫn. Hỗ trợ truy vấn hàng loạt."
homepage: https://docs.perplexity.ai
metadata: {"clawdbot":{"emoji":"🔮","requires":{"bins":["node"],"env":["PERPLEXITY_API_KEY"]},"primaryEnv":"PERPLEXITY_API_KEY"}}
---

# Perplexity Search

AI-powered web search that returns grounded answers with citations.

## Search

Single query:
```bash
node {baseDir}/scripts/search.mjs "what's happening in AI today"
```

Multiple queries (batch):
```bash
node {baseDir}/scripts/search.mjs "What is Perplexity?" "Latest AI news" "Best coffee in NYC"
```

## Options

- `--json`: Output raw JSON response

## Notes

- Requires `PERPLEXITY_API_KEY` environment variable
- Responses include citations when available
- Batch queries are processed in a single API call
