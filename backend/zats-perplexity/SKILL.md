---
name: perplexity
description: 通过 Perplexity API 在网络上搜索人工智能驱动的答案。返回带有引用的接地响应。支持批量查询。
description_en: "Search the web for AI-powered answers by Perplexity API. Returns a grounded response with a reference. Support batch query."
description_ar: "ابحث في الويب عن إجابات مدعومة بالذكاء الاصطناعي بواسطة Perplexity API. إرجاع استجابة مؤرضة مع مرجع. دعم الاستعلام الدفعي."
description_ms: "Cari jawapan dikuasakan AI di web melalui Perplexity API. Memulangkan respons berasas dengan petikan. Menyokong pertanyaan kelompok."
description_vi: "Tìm kiếm câu trả lời do AI tạo ra trên web qua Perplexity API. Trả về phản hồi có căn cứ kèm trích dẫn. Hỗ trợ truy vấn hàng loạt."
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
