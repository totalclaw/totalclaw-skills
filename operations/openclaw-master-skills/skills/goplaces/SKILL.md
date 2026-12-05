---
name: goplaces
description: Query Google Places API (New) via the goplaces CLI for text search, place details, resolve, and reviews. Use for human-friendly place lookup or JSON output for scripts.
description_zh: "通过 goplaces CLI 查询 Google Places API（新版），进行文本搜索、地点详情、解析和评论。用于人性化的地点查找，或为脚本输出 JSON。"
description_ar: "استعلم عن Google Places API (New) عبر goplaces CLI للبحث النصي وتفاصيل الأماكن والتحقق والمراجعات. استخدمها للبحث عن الأماكن بطريقة ملائمة للبشر أو لإخراج JSON للسكربتات."
description_ms: "Tanya API Google Places (Baharu) melalui CLI goplaces untuk carian teks, butiran tempat, penyelesaian, dan ulasan. Gunakan untuk carian tempat mesra manusia atau output JSON untuk skrip."
description_vi: "Truy vấn API Google Places (New) qua CLI goplaces để tìm kiếm văn bản, chi tiết địa điểm, phân giải và đánh giá. Dùng để tra cứu địa điểm thân thiện với con người hoặc đầu ra JSON cho script."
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
