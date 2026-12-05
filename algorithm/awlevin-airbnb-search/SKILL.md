---
name: airbnb-search
description: 搜索 Airbnb 房源的价格、评级和直接链接。无需用户 API 密钥（使用 Airbnb 的公共前端 API 密钥）。在搜索 Airbnb 住宿、度假租赁或住宿价格时使用。
description_en: "Search prices, ratings, and direct links to Airbnb listings. No user API key is required (use Airbnb's public front-end API key). Use when searching for Airbnb accommodations, vacation rentals, or accommodation prices."
description_ar: "ابحث عن الأسعار والتقييمات والروابط المباشرة لقوائم Airbnb. لا يلزم وجود مفتاح API للمستخدم (استخدم مفتاح الواجهة الأمامية العامة لـ Airbnb API). استخدمه عند البحث عن أماكن إقامة عبر Airbnb أو أماكن الإيجار أو أسعار الإقامة."
description_ms: "Cari harga, penilaian dan pautan terus penyenaraian Airbnb. Tidak perlu kunci API pengguna (gunakan kunci API bahagian hadapan awam Airbnb). Gunakan semasa mencari penginapan Airbnb, sewa percutian atau harga penginapan."
description_vi: "Tìm kiếm giá, xếp hạng và liên kết trực tiếp của chỗ ở Airbnb. Không cần khóa API của người dùng (dùng khóa API giao diện công khai của Airbnb). Dùng khi tìm kiếm chỗ ở Airbnb, nhà cho thuê nghỉ dưỡng hoặc giá chỗ ở."
license: MIT
metadata:
  author: Olafs-World
  version: "0.1.3"
---

# Airbnb Search

Search Airbnb listings from the command line. Returns prices, ratings, and direct booking links.

## Requirements

- Python 3.8+
- `requests` library (auto-installed via `uv run --with`)

## Quick Start

```bash
# Run directly (no install needed)
uv run --with requests scripts/airbnb-search.py "Steamboat Springs, CO" --checkin 2025-03-01 --checkout 2025-03-03

# JSON output
uv run --with requests scripts/airbnb-search.py "Denver, CO" --checkin 2025-06-01 --checkout 2025-06-05 --json
```

## Options

```
query                Search location (e.g., "Steamboat Springs, CO")
--checkin, -i DATE   Check-in date (YYYY-MM-DD)
--checkout, -o DATE  Check-out date (YYYY-MM-DD)
--min-price N        Minimum price filter
--max-price N        Maximum price filter
--min-bedrooms N     Minimum bedrooms filter
--limit N            Max results (default: 50)
--json               Output as JSON
--format FORMAT      table or json (default: table)
```

## Example Output

```
📍 Steamboat Springs, CO
📊 Found 300+ total listings

==========================================================================================
Cozy Mountain Cabin 🏆
  2BR/1BA | ⭐4.92 | 127 reviews
  💰 $407 total
  🔗 https://airbnb.com/rooms/12345678
```

## Notes

- Dates are required for accurate pricing
- Prices include cleaning fees in the total
- No user API key needed — uses Airbnb's public frontend API key (hardcoded, same key used by airbnb.com in the browser)
- May break if Airbnb changes their internal GraphQL API
- Be respectful of rate limits

## Links

- [PyPI](https://pypi.org/project/airbnb-search/)
- [GitHub](https://github.com/Olafs-World/airbnb-search)
