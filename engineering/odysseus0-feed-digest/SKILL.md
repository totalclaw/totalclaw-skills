---
name: feed-digest
description: |
  使用 feed CLI 的代理 feed 摘要。获取、分类和汇总 RSS/Atom/JSON 源以显示高信号帖子。在以下情况下使用：(1) 阅读源或了解新闻，(2) 用户请求最近帖子的摘要、综述或摘要，(3) 用户询问今天有什么新鲜事或有趣的内容，(4) 用户提及源、RSS、博客或订阅。
description_en: "Use feed CLI agent feed digest. Fetch, categorize, and summarize RSS/Atom/JSON feeds to surface high-signal posts. Use when: (1) reading feeds or catching up on news, (2) users request a summary, roundup, or digest of recent posts, (3) users ask what's new or interesting today, (4) users mention feeds, RSS, blogs, or subscriptions."
description_ar: "ملخص خلاصات الوكيل باستخدام feed CLI. اجلب وصنّف ولخّص خلاصات RSS/Atom/JSON لعرض المنشورات عالية الإشارة. استخدمه في الحالات التالية: (1) قراءة الخلاصات أو متابعة الأخبار، (2) طلب المستخدم ملخصًا أو مراجعة أو خلاصة للمنشورات الأخيرة، (3) سؤال المستخدم عما هو جديد أو مثير للاهتمام اليوم، (4) ذكر المستخدم للخلاصات أو RSS أو المدونات أو الاشتراكات."
description_ms: "Ringkasan suapan agen menggunakan feed CLI. Dapatkan, klasifikasikan dan ringkaskan suapan RSS/Atom/JSON untuk memaparkan siaran bernilai tinggi. Gunakan apabila: (1) membaca suapan atau mengetahui berita, (2) pengguna meminta ringkasan, ulasan atau intisari siaran terkini, (3) pengguna bertanya apa yang baharu atau menarik hari ini, (4) pengguna menyebut suapan, RSS, blog atau langganan."
description_vi: "Tóm tắt nguồn cấp của agent bằng feed CLI. Tìm nạp, phân loại và tổng hợp các nguồn RSS/Atom/JSON để hiển thị các bài viết có tín hiệu cao. Sử dụng khi: (1) đọc nguồn cấp hoặc cập nhật tin tức, (2) người dùng yêu cầu tóm tắt, tổng hợp hoặc tóm lược các bài viết gần đây, (3) người dùng hỏi hôm nay có gì mới hoặc thú vị, (4) người dùng đề cập đến nguồn cấp, RSS, blog hoặc đăng ký."
metadata: {"openclaw": {"emoji": "📡", "requires": {"bins": ["feed"]}, "install": [{"kind": "brew", "formula": "odysseus0/tap/feed", "bins": ["feed"], "label": "Install via Homebrew"}, {"kind": "go", "package": "github.com/odysseus0/feed/cmd/feed@latest", "bins": ["feed"], "label": "Install via Go"}]}}
---

# RSS Digest

Surface what's worth reading from your feeds. Requires `feed` CLI (`brew install odysseus0/tap/feed`).

## Workflow

1. **Fetch** — `feed fetch` to pull latest entries.
2. **Scan** — `feed get entries --limit 50` for recent unread (title, feed, date, summary).
3. **Triage** — Pick 5-10 high-signal posts. Prioritize: AI progress, systems engineering, developer tools, anything surprising or contrarian.
4. **Read** — `feed get entry <id>` for each pick (full post as Markdown).
5. **Synthesize** — For each post: title, source, 2-3 sentence summary of why it matters. Group by theme if natural clusters emerge.
6. **Mark read** — `feed update entries --read <id1> <id2> ...` to mark triaged entries as read.

## Commands

```
feed fetch                              # pull latest from all feeds
feed get entries --limit N              # list unread entries (table)
feed get entries --feed <id> --limit N  # filter by feed
feed get entry <id>                     # read full post (Markdown)
feed search "<query>"                   # full-text search
feed update entries --read <id> ...     # batch mark read
feed get feeds                          # list feeds with unread counts
feed get stats                          # database stats
```

## Notes

- Default output is table — most token-efficient for scanning. Avoid `-o json`.
- `feed get entry <id>` returns Markdown — read this for the actual post content.
- Filter by feed if too many entries: `--feed <feed_id>`.
