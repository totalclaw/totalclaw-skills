---
name: posthog-query
description: 使用 PostHog CLI 对 PostHog 产品分析数据运行 SQL 查询。在检查浏览量、事件计数、趋势或来自 PostHog 的任何分析数据时使用。
description_en: "Use PostHog CLI to run the SQL query against PostHog Product Analytics data. Use when checking page views, event counts, trends, or any analytics data from PostHog."
description_ar: "استخدم PostHog CLI لتشغيل الاستعلام SQL مقابل بيانات PostHog Product Analytics. يُستخدم عند التحقق من مشاهدات الصفحة أو عدد الأحداث أو الاتجاهات أو أي بيانات تحليلية من PostHog."
description_ms: "Gunakan PostHog CLI untuk menjalankan pertanyaan SQL pada data analitik produk PostHog. Gunakan apabila menyemak paparan halaman, kiraan peristiwa, trend atau sebarang data analitik daripada PostHog."
description_vi: "Sử dụng PostHog CLI để chạy truy vấn SQL trên dữ liệu phân tích sản phẩm PostHog. Sử dụng khi kiểm tra lượt xem, số lượng sự kiện, xu hướng hoặc bất kỳ dữ liệu phân tích nào từ PostHog."
metadata: {"openclaw": {"emoji": "🦔", "requires": {"bins": ["posthog-cli"]}, "install": "npm install -g posthog-cli"}}
---

# PostHog Query Skill

Run HogQL (ClickHouse-compatible SQL) queries against PostHog via the CLI.

## One-Time Setup

```bash
posthog-cli login  # authenticate interactively; stores token in ~/.posthog/credentials.json
```

Requires API key scope: `query:read`.

## Command

```bash
posthog-cli exp query run "<SQL>"
```

Results are printed as JSON lines to stdout. The CLI reads auth from `~/.posthog/credentials.json` (set up via `posthog-cli login`).

## Property Access Syntax

Use bracket notation for event properties — dot notation with quoted keys does not work:

```sql
-- ✅ Correct
properties['$current_url']
properties['$browser']

-- ❌ Wrong
properties.'$current_url'
```

## Examples

**Count all pageviews:**
```bash
posthog-cli exp query run "SELECT count() as pageviews FROM events WHERE event = '\$pageview'"
```

**Filter by URL:**
```bash
posthog-cli exp query run "SELECT count() as pageviews FROM events WHERE event = '\$pageview' AND properties['\$current_url'] LIKE 'https://example.com/%'"
```

**7-day daily trend:**
```bash
posthog-cli exp query run "SELECT toDate(timestamp) as date, count() as pageviews FROM events WHERE event = '\$pageview' AND timestamp >= now() - INTERVAL 7 DAY GROUP BY date ORDER BY date"
```

**Recent events:**
```bash
posthog-cli exp query run "SELECT event, timestamp FROM events ORDER BY timestamp DESC LIMIT 10"
```

## Other Subcommands

- `posthog-cli exp query editor` — interactive query editor
- `posthog-cli exp query check "<SQL>"` — syntax/type check without running
- Append `--debug` to `run` to get the full JSON response (columns, types, cache info)

## Notes

- HogQL is ClickHouse-compatible SQL — standard ClickHouse functions apply
- Shell-escape `$` in event names: `'\$pageview'` or use double quotes carefully
- The `--debug` flag returns full metadata including column types and cache status
