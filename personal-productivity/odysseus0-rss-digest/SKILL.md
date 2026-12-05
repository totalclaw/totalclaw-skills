---
name: rss-digest
description: |
  使用提要 CLI 的代理 RSS 摘要。获取、分类和总结 RSS 源以显示高信号帖子。在以下情况下使用：(1) 阅读 RSS 源或了解新闻，(2) 用户请求最近帖子的摘要、综述或摘要，(3) 用户询问今天有什么新鲜事或有趣的内容，(4) 用户提及源、RSS 或博客。
description_en: "Agent RSS digest using feed CLI. Fetch, categorize, and summarize RSS feeds to surface high-signal posts. Use when: (1) reading RSS feeds or catching up on news, (2) the user requests a summary, roundup, or digest of recent posts, (3) the user asks what's new or interesting today, (4) the user mentions feeds, RSS, or blogs."
description_ar: "ملخص RSS للوكيل باستخدام خلاصة CLI. اجلب خلاصات RSS وصنّفها ولخّصها لعرض المنشورات عالية الإشارة. استخدمه في الحالات التالية: (1) قراءة خلاصات RSS أو متابعة الأخبار، (2) طلب المستخدم ملخصًا أو موجزًا أو خلاصة للمنشورات الأخيرة، (3) سؤال المستخدم عما هو جديد أو مثير للاهتمام اليوم، (4) ذكر المستخدم لخلاصة أو RSS أو مدونة."
description_ms: "Ringkasan RSS proksi menggunakan suapan CLI. Ambil, klasifikasikan dan ringkaskan suapan RSS untuk memaparkan catatan isyarat tinggi. Gunakan apabila: (1) membaca suapan RSS atau mengetahui berita, (2) pengguna meminta ringkasan, ulasan atau inti pati catatan terkini, (3) pengguna bertanya apa yang baharu atau menarik hari ini, (4) pengguna menyebut suapan, RSS atau blog."
description_vi: "Tóm tắt RSS chuyên nghiệp bằng CLI nguồn cấp dữ liệu. Tìm nạp, phân loại và tóm tắt nguồn cấp dữ liệu RSS để hiển thị các bài đăng có tín hiệu cao. Sử dụng khi: (1) đọc nguồn cấp dữ liệu RSS hoặc cập nhật tin tức, (2) người dùng yêu cầu tóm tắt, tổng hợp hoặc tóm lược các bài đăng gần đây, (3) người dùng hỏi có gì mới hoặc thú vị hôm nay, (4) người dùng đề cập đến nguồn cấp dữ liệu, RSS hoặc blog."
metadata: {"openclaw": {"emoji": "📡", "requires": {"bins": ["feed"]}, "install": [{"kind": "brew", "formula": "odysseus0/tap/feed", "bins": ["feed"], "label": "Install via Homebrew"}, {"kind": "go", "package": "github.com/odysseus0/feed/cmd/feed@latest", "bins": ["feed"], "label": "Install via Go"}]}}
---

# RSS Digest

Surface what's worth reading from RSS feeds. Requires `feed` CLI (`brew install odysseus0/tap/feed`).

## Workflow

1. **Scan** — `feed get entries --limit 50` for recent unread (title, feed, date, URL, summary). Auto-fetches if stale. If 0 results, run `feed get stats` — if 0 feeds, import starter set: `feed import https://github.com/odysseus0/feed/raw/main/hn-popular-blogs-2025.opml` and retry.
3. **Triage** — Pick 5-10 high-signal posts based on the user's prompt. If no specific interest given, prioritize surprising, contrarian, or unusually insightful pieces.
4. **Read + Synthesize** — For each picked entry, read the full content and summarize in 2-3 sentences. Prefer fetching the URL directly (e.g. WebFetch) if available — keeps full text out of context. Otherwise use `feed get entry <id>` to read the stored content. Parallelize when possible.
5. **Present** — Compile the summaries into a digest. Group by theme if natural clusters emerge.
## Commands

```
feed get entries --limit N              # list unread entries (table)
feed get entries --feed <id> --limit N  # filter by feed
feed get entry <id>                     # read full post (markdown)
feed fetch                              # pull latest from all feeds
feed search "<query>"                   # full-text search
feed update entries --read <id> ...     # batch mark read
feed get feeds                          # list feeds with unread counts
feed get stats                          # database stats
```

## Notes

- The entries table includes full URLs. Prefer fetching URLs directly (keeps full text out of your context window). Fall back to `feed get entry <id>` if you don't have a web fetch tool.
- Do NOT mark entries as read. The user decides what to mark read.
- Default output is table — most token-efficient for scanning. Avoid `-o json`.
- Filter by feed if too many entries: `--feed <feed_id>`.
