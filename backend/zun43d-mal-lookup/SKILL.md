---
name: mal-lookup
version: 1.3.0
description: 直接 MyAnimeList 查找工具。使用 MAL 的内部端点绕过 Jikan/API 问题。
description_en: "Direct MyAnimeList lookup tool. Bypass Jikan/API issue using MAL's internal endpoint."
description_ar: "أداة البحث المباشر في MyAnimeList. تجاوز مشكلة Jikan/API باستخدام نقطة النهاية الداخلية لـ MAL."
description_ms: "Alat carian MyAnimeList terus. Guna titik akhir dalaman MAL untuk memintas isu Jikan/API."
description_vi: "Công cụ tra cứu MyAnimeList trực tiếp. Dùng endpoint nội bộ của MAL để vượt qua vấn đề Jikan/API."
metadata:
  openclaw:
    emoji: "🎌"
    requires:
      bins: ["curl", "jq", "grep", "awk"]
    tags: ["anime", "manga", "mal", "search", "list"]
---

# MAL Lookup

Directly query MyAnimeList.net to search for anime/manga or retrieve user lists.
This skill uses MAL's internal `load.json` and `prefix.json` endpoints.

## Usage

**Search:**
`mal search anime "frieren"`
`mal search manga "berserk"`

**Advanced Search (Genre + Score):**
`mal advanced action 8` (Top Action anime with score > 8)
`mal advanced psychological 0` (All Psychological anime sorted by score)

**Get User List:**
`mal list anime zun43d`
`mal list manga zun43d reading`

**Charts:**
`mal top` (Top Airing Anime)
`mal season 2024 spring` (Seasonal Chart)

## Commands

| Command | Description |
|---------|-------------|
| `mal search <type> <query>` | Search for anime/manga by title. |
| `mal advanced <genre> [min]` | Search anime by genre and minimum score. |
| `mal list <type> <user> [status]` | Fetch a user's list. |
| `mal top` | Get top 10 currently airing anime. |
| `mal season <year> <season>` | Get top 10 anime from a specific season. |

### Supported Genres
action, adventure, comedy, drama, sci_fi, mystery, psychological, thriller, romance, slice_of_life, horror, fantasy, sports, mecha, music...
