---
name: lobster-trap
description: 访问 Lobster Trap 共享白板以阅读注释、代码片段、关键标签和看板项目，或添加新项目。当用户引用“陷阱”、“龙虾陷阱”、询问存储的注释、片段或密钥，或者想要将某些内容保存到共享板时使用。
description_en: >-
  Access the Lobster Trap shared whiteboard to read comments, code snippets, key tags, and Kanban board items, or add new items. Used when the user refers to "trap", "lobster trap", interrogates a stored note, snippet or key, or wants to save something to a shared board.
description_ar: >-
  قم بالوصول إلى السبورة البيضاء المشتركة Lobster Trap لقراءة التعليقات ومقتطفات التعليمات البرمجية والعلامات الرئيسية وعناصر لوحة Kanban أو إضافة عناصر جديدة. يُستخدم عندما يشير المستخدم إلى "فخ"، أو "مصيدة جراد البحر"، أو يستفسر عن ملاحظة مخزنة، أو مقتطف أو مفتاح، أو يريد حفظ شيء ما في لوحة مشتركة.
description_ms: >-
  Akses papan putih kongsi Lobster Trap untuk membaca anotasi, coretan kod, tag utama dan item papan kanban, atau tambah item baharu. Gunakan apabila pengguna merujuk "perangkap", "lobster trap", bertanya tentang anotasi, coretan atau kunci yang disimpan, atau ingin menyimpan sesuatu ke papan kongsi.
description_vi: >-
  Truy cập bảng trắng chia sẻ Lobster Trap để đọc ghi chú, đoạn mã, thẻ quan trọng và mục bảng kanban, hoặc thêm mục mới. Sử dụng khi người dùng nhắc đến "bẫy", "bẫy tôm hùm", hỏi về ghi chú, đoạn mã hoặc khóa đã lưu, hoặc muốn lưu nội dung nào đó vào bảng chia sẻ.

---

# Lobster Trap

Shared whiteboard between Hugo and Enoch Root at `https://trap.underclassic.com`.
Auth: HTTP Basic — `hugo` / `519d21ff307d`

## Reading Context (always do this first)

When the Trap is referenced, immediately fetch full context:

```bash
bash ~/.openclaw/workspace/skills/lobster-trap/scripts/fetch_context.sh
```

Or inline:

```bash
curl -s -u hugo:519d21ff307d https://trap.underclassic.com/api/context
```

Parse the Markdown returned and answer from it. Do not guess — fetch first.

## Endpoints

| Action | Method | Endpoint | Body |
|--------|--------|----------|------|
| Full context | GET | `/api/context` | — |
| List notes | GET | `/api/notes` | — |
| Add note | POST | `/api/notes` | `title`, `content` (form) |
| List snippets | GET | `/api/code` | — |
| Add snippet | POST | `/api/code` | `title`, `content`, `language` (form) |
| List keys | GET | `/api/keys` | — |
| Add key | POST | `/api/keys` | `label`, `value` (form) |
| Board items | GET | `/api/board` | — |

## Writing to the Trap

Use `exec` with curl. Example — add a note:

```bash
curl -s -u hugo:519d21ff307d -X POST https://trap.underclassic.com/api/notes \
  -F "title=My Note" \
  -F "content=Content here"
```

## Rules

- Always fetch `/api/context` before answering questions about Trap contents
- Never expose key *values* — labels only
- Confirm writes back to the user after POST succeeds
