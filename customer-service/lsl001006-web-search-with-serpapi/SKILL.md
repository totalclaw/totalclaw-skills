---
name: serpapi-search
description: 使用 SerpAPI 和可定制引擎（Google、Google AI Mode、Bing 等）搜索网络。当用户需要通过 SerpAPI 进行网络搜索结果时使用。
description_en: "Search the web using SerpAPI and customizable Engine (Google, Google AI Mode, Bing, etc.). Used when the user needs web search results via SerpAPI."
description_ar: "ابحث في الويب باستخدام SerpAPI ومحرك القابل للتخصيص (Google، وGoogle AI Mode، وBing، وما إلى ذلك). يُستخدم عندما يحتاج المستخدم إلى نتائج بحث الويب عبر SerpAPI."
description_ms: "Cari web menggunakan SerpAPI dan Enjin yang boleh disesuaikan (Google, Google AI Mode, Bing, dll.). Digunakan apabila pengguna memerlukan hasil carian web melalui SerpAPI."
description_vi: "Tìm kiếm web bằng SerpAPI và Công cụ có thể tùy chỉnh (Google, Google AI Mode, Bing, v.v.). Dùng khi người dùng cần kết quả tìm kiếm web thông qua SerpAPI."
metadata:
  { "openclaw": { "requires": { "python": true, "pip": ["serpapi"] }, "entrypoint": "serpapi_search.py" } }
---

# SerpAPI Search Skill

## Description
Use SerpAPI to fetch search results with support for multiple engines (Google, Google AI Mode, Bing, Yahoo, etc.). Requires a SerpAPI key.

## Parameters
- `query` (required): Search query string.
- `engine` (optional): Search engine (default: `google`). Options: `google`, `google_ai_mode`, `google_images`, `google_maps`, `youtube`

## Example Usage
```python
# Search with Google
serpapi_search(query="2026年2月24日A股市场表现", engine="google")

# Use Google AI Mode
serpapi_search(query="AI最新进展", engine="google_ai_mode")

# Use Google Image for image search
serpapi_search(query="Sunflowers", engine="google_images")
```

## Setup
1. Replace the API key in `serpapi_search.py` with your SerpAPI key.
2. Install dependencies: `pip install serpapi`

## Notes
- Results are returned as text blocks from SerpAPI response.
- API key can be set via environment variable `SERPAPI_API_KEY` for security.