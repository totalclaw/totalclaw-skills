---
name: jable
description: 根据最近时间窗口（默认 48 小时）内的点赞获取 Jable 最新更新视频并进行排名。当要求提取 Jable 最近更新、按喜欢/受欢迎程度排序并以格式化列表返回前 N 个链接时使用。
description_en: "Get Jable's latest updated videos and rank them based on likes within the most recent time window (default 48 hours). Used when asked to extract Jable's most recent updates, sort by likes/popularity, and return the top N links in a formatted list."
description_ar: "احصل على أحدث مقاطع الفيديو المحدثة لـ Jable وقم بتصنيفها بناءً على الإعجابات خلال النافذة الزمنية الأحدث (48 ساعة افتراضية). يُستخدم عندما يُطلب منك استخراج آخر تحديثات Jable، والفرز حسب الإعجابات/الشعبية، وإرجاع أهم روابط N في قائمة منسقة."
description_ms: "Dapatkan video kemas kini terkini Jable berdasarkan suka dalam tetingkap masa terkini (lalai 48 jam) dan susun kedudukannya. Gunakan apabila diminta mengekstrak kemas kini terkini Jable, menyusun mengikut suka/populariti dan mengembalikan N pautan teratas sebagai senarai berformat."
description_vi: "Lấy video cập nhật mới nhất của Jable dựa trên lượt thích trong cửa sổ thời gian gần đây (mặc định 48 giờ) và xếp hạng. Dùng khi được yêu cầu trích xuất cập nhật mới nhất của Jable, sắp xếp theo lượt thích/độ phổ biến và trả về N liên kết hàng đầu dưới dạng danh sách có định dạng."
user-invocable: true
---

# Jable

Use this skill to produce "recent + top liked" lists from Jable quickly and repeatably.

## Install

From ClawHub:

```bash
clawhub install jable
```

(If you keep it in GitHub instead, clone/copy this folder into your OpenClaw workspace as `skills/jable/`.)

## Quick Start

Run:

```bash
python3 skills/jable/scripts/top_liked_recent.py --hours 48 --top 3 --pages 10
```

Parameters:
- `--hours`: recent window in hours (default `48`)
- `--top`: number of items to output (default `3`)
- `--pages`: number of `latest-updates` pages to scan for like counts (default `10`)

## Workflow

1. Read publish times from `https://jable.tv/rss/`.
2. Read like counts from `https://jable.tv/latest-updates/` pages.
3. Keep only videos inside the requested recent window.
4. Sort by likes descending.
5. Return top N with title, likes, and URL.

## Usage (in chat)

Ask for a list like:
- “Pull Jable latest updates and show top 5 by likes from last 24h”

## Output Format

Use this style when replying to users:

```text
1️⃣ <title>
❤️ <likes>
🔗 <url>

2️⃣ <title>
❤️ <likes>
🔗 <url>
```

## Notes

- If a recent RSS item does not appear in scanned latest pages, it may miss like data and be skipped.
- Increase `--pages` when needed.
