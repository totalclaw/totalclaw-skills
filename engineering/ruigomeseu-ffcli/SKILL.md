---
name: ffcli
description: 查询Fireflies.ai会议数据。在搜索会议、查看记录、阅读 AI 摘要、提取操作项或查找通话中讨论的内容时使用。触发“会议记录”、“记录”、“会议行动项目”、“讨论内容”、“萤火虫”、“会议摘要”。
description_en: >-
  Query Fireflies.ai meeting data. Use when searching for meetings, viewing transcripts, reading AI summaries, extracting action items, or finding what was discussed in the call. Trigger "Meeting Minutes", "Records", "Meeting Action Items", "Discussion Content", "Fireflies", "Meeting Summary".
description_ar: >-
  الاستعلام عن بيانات اجتماع Fireflies.ai. يُستخدم عند البحث عن الاجتماعات، أو عرض النصوص، أو قراءة ملخصات الذكاء الاصطناعي، أو استخراج عناصر العمل، أو العثور على ما تمت مناقشته في المكالمة. قم بتشغيل "محضر الاجتماع"، "السجلات"، "بنود إجراءات الاجتماع"، "محتوى المناقشة"، "اليراعات"، "ملخص الاجتماع".
description_ms: >-
  Cari data mesyuarat Fireflies.ai. Gunakan semasa mencari mesyuarat, melihat transkrip, membaca ringkasan AI, mengekstrak item tindakan atau mencari kandungan yang dibincangkan dalam panggilan. Pencetus "nota mesyuarat", "transkrip", "item tindakan mesyuarat", "kandungan perbincangan", "fireflies", "ringkasan mesyuarat".
description_vi: >-
  Truy vấn dữ liệu cuộc họp Fireflies.ai. Sử dụng khi tìm kiếm cuộc họp, xem bản ghi, đọc tóm tắt AI, trích xuất mục hành động hoặc tìm nội dung được thảo luận trong cuộc gọi. Kích hoạt "biên bản cuộc họp", "bản ghi", "mục hành động cuộc họp", "nội dung thảo luận", "fireflies", "tóm tắt cuộc họp".
metadata: {"openclaw":{"requires":{"bins":["ffcli"],"env":["FIREFLIES_API_KEY"]},"primaryEnv":"FIREFLIES_API_KEY","install":[{"id":"brew","kind":"brew","formula":"ruigomeseu/tap/ffcli","bins":["ffcli"],"label":"Install ffcli (Homebrew tap)"},{"id":"npm","kind":"node","package":"@ruigomeseu/ffcli","bins":["ffcli"],"label":"Install ffcli (npm)"}]}}
---

# ffcli — Fireflies.ai CLI

Query meeting recordings, transcripts, and AI summaries from Fireflies.ai.

## Setup

Install via Homebrew or npm:

```bash
brew install ruigomeseu/tap/ffcli
# or
npm install -g @ruigomeseu/ffcli
```

Authenticate with your Fireflies API key (get it from [Settings → Developer Settings](https://app.fireflies.ai/settings)):

```bash
ffcli auth <your-api-key>    # Store key locally (~/.config/ffcli/)
ffcli auth --check           # Verify it works
```

Alternatively, set the `FIREFLIES_API_KEY` environment variable (takes precedence over stored config). In OpenClaw, configure it via `skills.entries.ffcli.apiKey` in `openclaw.json`.

**Note:** `ffcli` is a third-party CLI by @ruigomeseu (Homebrew tap or npm). Verify the source before installing: check the [npm package](https://www.npmjs.com/package/@ruigomeseu/ffcli) or [Homebrew tap repo](https://github.com/ruigomeseu/homebrew-tap) for code review and publish history.

## Commands

### List meetings
```bash
ffcli list --limit 10 --md                           # Recent meetings
ffcli list --from 2026-02-01 --to 2026-02-12 --md    # Date range
ffcli list --participant vinney@opennode.com --md     # By participant
ffcli list --search "standup" --md                    # By title keyword
ffcli list --limit 5 --include-summaries              # With AI summaries (JSON)
```

### Show meeting detail
```bash
ffcli show <id> --md                    # Full detail (markdown)
ffcli show <id> --summary-only --md     # Just AI summary
ffcli show <id> --transcript-only --md  # Just transcript
ffcli show <id> --include-transcript --md  # Detail + transcript
```

### User info
```bash
ffcli me --md                           # Account info, transcript count
```

### Scripting patterns
```bash
# Action items from recent meetings
ffcli list --limit 10 --include-summaries | jq '.[].summary.action_items'

# All meeting IDs from a date range
ffcli list --from 2026-02-01 --to 2026-02-07 | jq -r '.[].id'

# Export a summary to file
ffcli show <id> --summary-only --md > meeting-summary.md
```

## Notes
- Default output is JSON. Use `--md` for readable output.
- `--include-summaries` on `list` adds AI summaries (increases response size).
- Meeting IDs are needed for `show` — get them from `list` first.
- Dates are UTC in JSON output.
