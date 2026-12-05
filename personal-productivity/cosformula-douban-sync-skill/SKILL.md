---
name: douban-sync
description: 将豆瓣 (豆瓣) 书籍/电影/音乐/游戏收藏导出并同步到本地 CSV 文件（兼容 Obsidian）。当用户想要导出豆瓣阅读/观看/收听/游戏历史记录，通过RSS设置增量同步，或在本地管理豆瓣数据时使用。
description_en: "Export and sync Douban (Douban) book/movie/music/game collection to local CSV files (compatible with Obsidian). Used when users want to export Douban reading/watching/listening/game history, set up incremental sync via RSS, or manage Douban data locally."
description_ar: "تصدير ومزامنة مجموعة الكتب/الأفلام/الموسيقى/الألعاب Douban (Douban) إلى ملفات CSV المحلية (متوافقة مع Obsidian). يُستخدم عندما يرغب المستخدمون في تصدير سجل Douban للقراءة/المشاهدة/الاستماع/اللعبة، أو إعداد مزامنة تزايدية عبر RSS، أو إدارة بيانات Douban محليًا."
description_ms: "Eksport dan selaraskan koleksi buku/filem/muzik/permainan Douban (Douban) ke fail CSV tempatan (serasi dengan Obsidian). Digunakan apabila pengguna ingin mengeksport sejarah bacaan/tontonan/dengaran/permainan Douban, menyelaraskan secara inkremental melalui RSSSettings, atau mengurus data Douban secara tempatan."
description_vi: "Xuất và đồng bộ bộ sưu tập sách/phim/nhạc/trò chơi Douban (Douban) sang tệp CSV cục bộ (tương thích với Obsidian). Dùng khi người dùng muốn xuất lịch sử đọc/xem/nghe/chơi Douban, đồng bộ tăng dần qua RSSSettings, hoặc quản lý dữ liệu Douban cục bộ."
metadata: {"openclaw": {"requires": {"env": ["DOUBAN_USER"]}, "primaryEnv": "DOUBAN_USER"}}
---

# Douban Sync

Export Douban collections (books, movies, music, games) to CSV and keep them in sync via RSS.

## Two Modes

### 1. Full Export (first time)

Use the browser tool to scrape all collection pages. Requires the user to be logged into Douban.

```
browser → douban.com/people/{USER_ID}/{category}?start=0&sort=time&mode=list
```

Categories and URL paths:
- Books: `book.douban.com/people/{ID}/collect` (读过), `/do` (在读), `/wish` (想读)
- Movies: `movie.douban.com/people/{ID}/collect` (看过), `/do` (在看), `/wish` (想看)
- Music: `music.douban.com/people/{ID}/collect` (听过), `/do` (在听), `/wish` (想听)
- Games: `www.douban.com/people/{ID}/games?action=collect` (玩过), `=do` (在玩), `=wish` (想玩)

Each page shows up to 30 items in list mode (some pages may have fewer due to delisted entries). Paginate with `?start=0,30,60...` — the script uses the paginator's "next" button to determine whether to continue.

**Rate limiting:** Wait 2-3 seconds between pages. If blocked, wait 30 seconds and retry.

**Scripts:**
- `scripts/douban-scraper.mjs` — HTTP-only, no browser needed (may get rate-limited)
- `scripts/douban-browser-scraper.mjs` — via Puppeteer CDP, needs a running browser
- `scripts/douban-extract.mjs` — generates a browser console script for manual extraction

### 2. Incremental Sync (daily, via RSS)

Run `scripts/douban-rss-sync.mjs` — no login needed.

```bash
node scripts/douban-rss-sync.mjs
```

**Setup:** Set environment variables:
- `DOUBAN_USER` (required): Douban user ID
- `DOUBAN_OUTPUT_DIR` (optional): Output root directory, default `~/douban-sync`

**Recommended:** Add a daily cron job for automatic sync.

## Output Format

Four CSV files per user in the output directory:

```
douban-sync/
└── {user_id}/
    ├── 书.csv
    ├── 影视.csv
    ├── 音乐.csv
    └── 游戏.csv
```

CSV columns:
```csv
title,url,date,rating,status,comment
"书名","https://book.douban.com/subject/12345/","2026-01-15","★★★★★","读过","短评内容"
```

- `status`: 读过/在读/想读, 看过/在看/想看, 听过/在听/想听, 玩过/在玩/想玩

## Deduplication

Both full export and RSS sync deduplicate by Douban URL — safe to run multiple times.
