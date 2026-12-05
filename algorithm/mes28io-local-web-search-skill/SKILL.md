---
name: local-web-search
description: 通过 DuckDuckGo HTML 抓取进行免费本地网络搜索，无需 API 密钥。当 web_search 工具不可用或缺少 API 密钥，并且您需要具有源信任评分、重试/退避处理和适合管道的 JSON 输出的快速查询结果时使用。
description_en: "Free local web search with DuckDuckGo HTML scraping, no API key required. Use when the web_search tool is unavailable or is missing the API key, and you need fast query results with source trust scores, retry/backoff handling, and JSON output suitable for pipelines."
description_ar: "بحث محلي مجاني على الويب باستخدام DuckDuckGo HTML، لا يلزم وجود مفتاح API. يُستخدم عندما تكون أداة web_search غير متاحة أو تفتقد المفتاح API، وتحتاج إلى نتائج استعلام سريعة مع درجات ثقة المصدر، ومعالجة إعادة المحاولة/التراجع، وإخراج JSON المناسب لخطوط الأنابيب."
description_ms: "Carian web tempatan percuma melalui pengikisan HTML DuckDuckGo, tanpa kunci API. Gunakan apabila alat web_search tidak tersedia atau tiada kunci API, dan anda memerlukan hasil carian pantas dengan penilaian kepercayaan sumber, pengendalian cuba semula/backoff dan output JSON yang sesuai untuk saluran paip."
description_vi: "Tìm kiếm web cục bộ miễn phí qua thu thập HTML DuckDuckGo, không cần khóa API. Dùng khi công cụ web_search không khả dụng hoặc thiếu khóa API, và bạn cần kết quả truy vấn nhanh với điểm tin cậy nguồn, xử lý thử lại/giảm dần và đầu ra JSON phù hợp cho pipeline."

---

# Local Web Search

Run local search without paid APIs.

## Command

```bash
./skills/local-web-search/scripts/local_search.py "<query>" --max 8
```

## Output

Returns JSON with:
- query
- count
- disclaimer
- security
- results[] {title, url, snippet, trust{score,tier,reason}}

## Trust Scoring

- high: docs/papers/.gov/.edu/authoritative domains
- medium: reputable publications/default domains
- low: user-generated platforms (e.g., dev.to, medium, substack)

Use trust score for ranking/filtering only; always verify key claims with primary sources.

## Security

- No environment/token exfiltration
- No external writes
- Outbound HTTPS GET only to search endpoint

## Reliability

- Handles transient errors with exponential backoff + jitter
- Public scraping behavior can change; parser may need updates
