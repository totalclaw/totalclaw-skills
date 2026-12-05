---
name: web_search
description: |
  通过 Perplexity 进行 Web 搜索和 URL 获取（默认：sonar，可选：sonar-pro）。在搜索 Web、查找信息、获取 URL 内容或配置 Web 搜索设置时使用。涵盖 web_search 工具（Perplexity direct API）和 web_fetch 工具（HTML 到 markdown 提取）。
description_en: "Web search and URL fetching via Perplexity (default: sonar, optional: sonar-pro). Use when searching the web, finding information, fetching URL content, or configuring web search settings. Covers the web_search tool (Perplexity direct API) and the web_fetch tool (HTML to markdown extraction)."
description_ar: "البحث على الويب وجلب URL عبر Perplexity (الافتراضي: sonar، اختياري: sonar-pro). يُستخدم عند البحث على الويب، أو العثور على معلومات، أو جلب محتوى URL، أو تهيئة إعدادات البحث على الويب. يغطي أداة web_search (Perplexity direct API) وأداة web_fetch (استخراج HTML إلى markdown)."
description_ms: "Carian Web dan pengambilan URL melalui Perplexity (lalai: sonar, pilihan: sonar-pro). Gunakan semasa mencari Web, mendapatkan maklumat, mengambil kandungan URL atau mengkonfigurasi tetapan carian Web. Merangkumi alat web_search (Perplexity direct API) dan alat web_fetch (pengekstrakan HTML ke markdown)."
description_vi: "Tìm kiếm web và lấy URL qua Perplexity (mặc định: sonar, tùy chọn: sonar-pro). Dùng khi tìm kiếm web, tìm thông tin, lấy nội dung URL hoặc cấu hình cài đặt tìm kiếm web. Bao gồm công cụ web_search (Perplexity direct API) và công cụ web_fetch (trích xuất HTML sang markdown)."
homepage: https://github.com/aligurelli/clawd/tree/main/skills/web_search
metadata: {"clawdbot":{"emoji":"🔎"}}
---

# Web Search Skill

Web search via Perplexity (default: sonar) and URL content fetching. Sonar-pro is optional for deeper analysis.

## Credentials

This skill uses the Perplexity key configured in your OpenClaw setup. No shared or third-party keys are used.

If your environment is not already configured, set `PERPLEXITY_API_KEY` or configure the key in OpenClaw config.

**Recommended default (cost-effective):**
```json5
{
  tools: {
    web: {
      search: {
        provider: "perplexity",
        perplexity: {
          apiKey: "<your-perplexity-api-key>",
          baseUrl: "https://api.perplexity.ai",
          model: "sonar"
        }
      }
    }
  }
}
```

**Optional deep mode (higher quality, higher cost):**
```json5
{
  tools: {
    web: {
      search: {
        perplexity: {
          model: "sonar-pro"
        }
      }
    }
  }
}
```

Use `sonar-pro` only when you explicitly need deeper analysis.

Get your API key at: https://www.perplexity.ai/settings/api

## Data Handling

- All search queries are sent to Perplexity's API (`https://api.perplexity.ai`)
- `web_fetch` fetched page contents are processed locally by OpenClaw (not sent to Perplexity)
- This instruction-only skill does not persist data by itself; query handling/retention is governed by OpenClaw + Perplexity policies
- Search queries are sent to Perplexity; do not include secrets or private data in queries
- Your own Perplexity API key and account terms apply

## web_search

Search the web. Returns AI-synthesized answers with citations.

Parameters:
- `query` (required) — search query
- `count` (1-10) — number of results
- `country` — 2-letter code: TR, US, DE, ALL
- `search_lang` — result language: tr, en, de, fr
- `freshness` — time filter: pd (day), pw (week), pm (month), py (year)

### Including Social Platform Results

For market research or user feedback queries, add social platform names naturally to the query. This makes Perplexity include results from Reddit, Twitter, Quora etc. alongside normal web results — no filtering, no restriction, just broader coverage.

```
web_search(query="cell tower finder app complaints features users want reddit twitter quora")
```

Perplexity will pull from both regular websites AND social platforms in one search.

For cases where you ONLY want a specific platform, use `site:` operator:
```
web_search(query="site:reddit.com best stud finder app")
```

Examples:
```
web_search(query="latest Flutter updates", freshness="pw")
web_search(query="İstanbul hava durumu", country="TR", search_lang="tr")
web_search(query="AI news", count=5, freshness="pd")
web_search(query="GLP-1 tracker app wish features complaints reddit twitter quora")
```

## web_fetch

Fetch URL content as markdown/text. No JS execution. Content is extracted locally.

Parameters:
- `url` (required) — HTTP/HTTPS URL
- `extractMode` — markdown (default) or text
- `maxChars` — truncation limit

## Perplexity Models (User Choice)

- `sonar` (default) — fast Q&A + web search, cost-effective
- `sonar-pro` — multi-step reasoning + web search (use when deeper analysis is needed)
- `sonar-reasoning-pro` — deep chain-of-thought research (expensive, use sparingly)

Set the model in config based on your budget/quality preference.
