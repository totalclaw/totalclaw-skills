---
name: gousto
description: 搜索并浏览 9,000 多个 Gousto 食谱。通过官方 API 获取完整的食材和分步烹饪说明。
description_en: "Search and browse over 9,000 Gousto recipes. Get complete ingredients and step-by-step cooking instructions via the official API."
description_ar: "ابحث وتصفح أكثر من 9000 وصفة لغوستو. احصل على المكونات الكاملة وتعليمات الطبخ خطوة بخطوة عبر الموقع الرسمي API."
description_ms: "Cari dan layari lebih 9,000 resipi Gousto. Dapatkan bahan penuh dan arahan memasak langkah demi langkah melalui API rasmi."
description_vi: "Tìm kiếm và duyệt hơn 9.000 công thức Gousto. Nhận nguyên liệu đầy đủ và hướng dẫn nấu từng bước qua API chính thức."
homepage: https://github.com/dhruvkelawala/gousto-agent-skill
metadata: {"openclaw":{"emoji":"🍳","requires":{"bins":["curl","jq"]}}}
---

# Gousto Recipe Skill

Search and browse 9,000+ Gousto recipes from the command line.

## Quick Start

```bash
# First time: build the cache (~3 min)
./scripts/update-cache.sh

# Search recipes
./scripts/search.sh chicken
./scripts/search.sh "beef curry"

# Get full recipe with ingredients & steps
./scripts/recipe.sh honey-soy-chicken-with-noodles
```

## Scripts

| Script | Purpose |
|--------|---------|
| `search.sh <query>` | Search recipes by title (uses local cache) |
| `recipe.sh <slug>` | Get full recipe details with ingredients and cooking steps |
| `update-cache.sh` | Rebuild local cache from Gousto API (~3 min) |

## API Details

**Official Gousto API** (recipe listing):
```
https://production-api.gousto.co.uk/cmsreadbroker/v1/recipes?limit=50&offset=0
```
- Returns metadata: title, rating, prep_time, url
- Paginate with `offset` parameter (NOT `skip` — that's broken!)
- ~9,300 recipes total

**Official Gousto API** (single recipe):
```
https://production-api.gousto.co.uk/cmsreadbroker/v1/recipe/{slug}
```
- Full recipe with ingredients, cooking steps, nutritional info
- HTML in steps is stripped to plain text by the script

## Cache Format

`data/recipes.json` — array of objects:
```json
{
  "title": "Chicken Tikka Masala",
  "slug": "chicken-tikka-masala",
  "rating": 4.8,
  "rating_count": 12543,
  "prep_time": 35,
  "uid": "blt123..."
}
```

## Notes

- Cache is gitignored — run `update-cache.sh` after cloning
- Search is instant (local jq filter)
- Recipe fetch requires network (vfjr.dev proxy)
