---
name: firefly
description: |
  从 Firefly AI (fireflies.ai) 获取会议记录、摘要和行动项目。
  当用户询问会议、记录、会议记录、行动项目、
  或任何与 fireflies.ai 相关的内容。支持列出最近的会议、拉全
  文字记录、获取摘要以及按关键字搜索。
description_en: "Fetch meeting notes, summaries, and action items from Firefly AI (fireflies.ai). Use when the user asks about meetings, notes, meeting notes, action items, or anything related to fireflies.ai. Supports listing recent meetings, pulling full transcripts, getting summaries, and searching by keyword."
description_ar: "جلب محاضر الاجتماعات والملخصات وبنود العمل من Firefly AI (fireflies.ai). يُستخدم عندما يسأل المستخدم عن الاجتماعات، المحاضر، محاضر الاجتماعات، بنود العمل أو أي شيء متعلق بـ fireflies.ai. يدعم سرد الاجتماعات الأخيرة، جلب النص الكامل، الحصول على الملخصات والبحث بالكلمات المفتاحية."
description_ms: "Dapatkan nota mesyuarat, ringkasan dan item tindakan daripada Firefly AI (fireflies.ai). Apabila pengguna bertanya tentang mesyuarat, nota, minit mesyuarat, item tindakan atau apa-apa berkaitan fireflies.ai. Menyokong penyenaraian mesyuarat terkini, pengambilan transkrip penuh, mendapatkan ringkasan dan carian mengikut kata kunci."
description_vi: "Lấy biên bản cuộc họp, bản tóm tắt và mục hành động từ Firefly AI (fireflies.ai). Sử dụng khi người dùng hỏi về cuộc họp, biên bản, biên bản cuộc họp, mục hành động hoặc bất kỳ nội dung nào liên quan đến fireflies.ai. Hỗ trợ liệt kê các cuộc họp gần đây, lấy toàn bộ bản ghi, lấy bản tóm tắt và tìm kiếm theo từ khóa."

---

# Firefly AI Integration

Pull meeting data from Firefly AI via their GraphQL API.

## Setup

Requires `FIREFLY_API_KEY` environment variable. Store in gateway env config.

## Usage

Run the script at `scripts/firefly.cjs` with Node.js:

```bash
FIREFLY_API_KEY=<key> node scripts/firefly.cjs <command> [options]
```

### Commands

- **list** — List recent meetings. Options: `--days <n>` (default 14), `--limit <n>` (default 50)
- **transcript** — Full transcript with timestamps. Requires `--id <meeting_id>`
- **summary** — Meeting summary, overview, and action items. Requires `--id <meeting_id>`
- **search** — Search by keyword in titles/content. Requires `--keyword <text>`, optional `--limit <n>`

### Workflow

1. Use `list` to find meetings and get IDs
2. Use `summary` or `transcript` with the ID to get details
3. Use `search` to find meetings by topic

### For custom queries

Build GraphQL queries directly against `https://api.fireflies.ai/graphql`. See `references/api.md` for full schema and available fields.

### Large transcripts

Full transcripts can be very long (2000+ sentences). When a user asks for a transcript:
- Save to a file in the workspace if they want to keep it
- Summarize or extract relevant sections if they want specific info
- Show a preview (first ~50 lines) and ask if they want more
