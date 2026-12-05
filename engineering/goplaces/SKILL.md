---
name: goplaces
description: 通过 goplaces CLI 查询 Google Places API（新），以进行文本搜索、地点详细信息、解析和评论。用于脚本的人性化位置查找或 JSON 输出。
description_en: "Query Google Places API (new) via goplaces CLI for text search, place details, parsing, and reviews. Human-friendly location lookup or JSON output for scripts."
description_ar: "الاستعلام عن أماكن Google API (جديد) عبر goplaces CLI للبحث عن النص وتفاصيل المكان والتحليل والمراجعات. البحث عن الموقع المناسب للإنسان أو إخراج JSON للنصوص البرمجية."
description_ms: "Cari Google Places API (baharu) melalui goplaces CLI untuk carian teks, butiran tempat, penyelesaian dan ulasan. Untuk carian lokasi yang mesra manusia atau output JSON untuk skrip."
description_vi: "Truy vấn Google Places API (mới) qua goplaces CLI để tìm kiếm văn bản, chi tiết địa điểm, phân giải và đánh giá. Dùng cho tra cứu vị trí thân thiện với con người hoặc đầu ra JSON cho script."
homepage: https://github.com/steipete/goplaces
metadata: {"clawdbot":{"emoji":"📍","requires":{"bins":["goplaces"],"env":["GOOGLE_PLACES_API_KEY"]},"primaryEnv":"GOOGLE_PLACES_API_KEY","install":[{"id":"brew","kind":"brew","formula":"steipete/tap/goplaces","bins":["goplaces"],"label":"Install goplaces (brew)"}]}}
---

# goplaces

Modern Google Places API (New) CLI. Human output by default, `--json` for scripts.

Install
- Homebrew: `brew install steipete/tap/goplaces`

Config
- `GOOGLE_PLACES_API_KEY` required.
- Optional: `GOOGLE_PLACES_BASE_URL` for testing/proxying.

Common commands
- Search: `goplaces search "coffee" --open-now --min-rating 4 --limit 5`
- Bias: `goplaces search "pizza" --lat 40.8 --lng -73.9 --radius-m 3000`
- Pagination: `goplaces search "pizza" --page-token "NEXT_PAGE_TOKEN"`
- Resolve: `goplaces resolve "Soho, London" --limit 5`
- Details: `goplaces details <place_id> --reviews`
- JSON: `goplaces search "sushi" --json`

Notes
- `--no-color` or `NO_COLOR` disables ANSI color.
- Price levels: 0..4 (free → very expensive).
- Type filter sends only the first `--type` value (API accepts one).
