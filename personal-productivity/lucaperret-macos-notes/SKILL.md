---
name: macos-notes
description: |
  通过 AppleScript 创建、阅读、搜索和管理 macOS 笔记。当用户要求做笔记、记下一些内容、保存想法、创建会议笔记、阅读笔记、搜索笔记或任何涉及 macOS 上的 Apple Notes 的内容时使用。触发诸如“记下此内容”、“将其另存为注释”、“创建有关 X 的注释”、“显示我的注释”、“在我的注释中搜索 X”、“我写了有关 X 的内容”等请求。仅限 macOS。
description_en: >-
  Create, read, search and manage macOS notes via AppleScript. Use when users ask to take notes, jot something down, save ideas, create meeting notes, read notes, search notes or anything involving Apple Notes on macOS. Triggers requests like "note this down", "save this as a note", "create a note about X", "show my notes", "search my notes for X", "what did I write about X". macOS only.
description_ar: >-
  إنشاء وقراءة والبحث عن وإدارة ملاحظات macOS عبر AppleScript. استخدمها عندما يطلب المستخدم تدوين ملاحظة، أو كتابة شيء ما، أو حفظ فكرة، أو إنشاء ملاحظات اجتماع، أو قراءة الملاحظات، أو البحث في الملاحظات، أو أي شيء يتعلق بـ Apple Notes على macOS. تُفعَّل عند طلبات مثل "دوّن هذا"، "احفظه كملاحظة"، "أنشئ ملاحظة حول X"، "اعرض ملاحظاتي"، "ابحث في ملاحظاتي عن X"، "كتبت شيئًا حول X". فقط على macOS.
description_ms: >-
  Cipta, baca, cari dan urus nota macOS melalui AppleScript. Gunakan apabila pengguna meminta untuk membuat nota, mencatat sesuatu, menyimpan idea, mencipta nota mesyuarat, membaca nota, mencari nota atau apa-apa yang melibatkan Apple Notes pada macOS. Mencetuskan permintaan seperti "catat ini", "simpan sebagai nota", "cipta nota tentang X", "tunjukkan nota saya", "cari X dalam nota saya", "saya tulis tentang X". Hanya macOS.
description_vi: "Tạo, đọc, tìm kiếm và quản lý ghi chú macOS qua AppleScript. Sử dụng khi người dùng yêu cầu ghi chú, ghi lại nội dung, lưu ý tưởng, tạo ghi chú cuộc họp, đọc ghi chú, tìm kiếm ghi chú hoặc bất kỳ nội dung nào liên quan đến Apple Notes trên macOS. Kích hoạt các yêu cầu như “ghi lại nội dung này”, “lưu cái này thành ghi chú”, “tạo ghi chú về X”, “hiển thị ghi chú của tôi”, “tìm X trong ghi chú của tôi”, “tôi đã viết gì về X”. Chỉ dành cho macOS."
license: MIT
compatibility: Requires macOS with Notes.app. Uses osascript (AppleScript) and python3 for JSON parsing.
metadata:
  author: lucaperret
  version: "1.0.0"
  openclaw:
    os: macos
    emoji: "\U0001F4DD"
    homepage: https://github.com/lucaperret/agent-skills
    requires:
      bins:
        - osascript
        - python3
---

# macOS Notes

Manage Apple Notes via `$SKILL_DIR/scripts/notes.sh`. Notes content is stored as HTML internally; the script accepts plain text or HTML body and returns plaintext when reading.

## Quick start

### List folders

Always list folders first to discover accounts and folder names:

```bash
"$SKILL_DIR/scripts/notes.sh" list-folders
```

Output format: `account → folder` (one per line).

### Create a note

```bash
echo '<json>' | "$SKILL_DIR/scripts/notes.sh" create-note
```

JSON fields:

| Field | Required | Default | Description |
|---|---|---|---|
| `title` | yes | - | Note title (becomes the first line / heading) |
| `body` | no | "" | Note content (plain text — converted to HTML automatically) |
| `html` | no | "" | Raw HTML body (overrides `body` if both provided) |
| `folder` | no | default folder | Folder name (from list-folders) |
| `account` | no | default account | Account name (from list-folders) |

### Read a note

```bash
echo '<json>' | "$SKILL_DIR/scripts/notes.sh" read-note
```

JSON fields:

| Field | Required | Default | Description |
|---|---|---|---|
| `name` | yes | - | Note title (exact match) |
| `folder` | no | all folders | Folder to search in |
| `account` | no | default account | Account to search in |

### List notes

```bash
echo '<json>' | "$SKILL_DIR/scripts/notes.sh" list-notes
```

JSON fields:

| Field | Required | Default | Description |
|---|---|---|---|
| `folder` | no | default folder | Folder name |
| `account` | no | default account | Account name |
| `limit` | no | 20 | Max notes to return |

### Search notes

```bash
echo '<json>' | "$SKILL_DIR/scripts/notes.sh" search-notes
```

JSON fields:

| Field | Required | Default | Description |
|---|---|---|---|
| `query` | yes | - | Text to search for in note titles |
| `account` | no | default account | Account to search in |
| `limit` | no | 10 | Max results to return |

## Interpreting natural language

Map user requests to commands:

| User says | Command | Key fields |
|---|---|---|
| "Note this down: ..." | `create-note` | `title`, `body` |
| "Save meeting notes" | `create-note` | `title: "Meeting notes — <date>"`, `body` |
| "What did I write about X?" | `search-notes` | `query: "X"` |
| "Show my notes" | `list-notes` | (defaults) |
| "Read my note about X" | `read-note` | `name: "X"` |
| "Save this in my work notes" | `create-note` | Match closest `account`/`folder` from list-folders |

## Example prompts

**"Note down the API key format: prefix_xxxx"**
```bash
echo '{"title":"API key format","body":"Format: prefix_xxxx"}' | "$SKILL_DIR/scripts/notes.sh" create-note
```

**"Show my recent notes"**
```bash
echo '{}' | "$SKILL_DIR/scripts/notes.sh" list-notes
```

**"What did I write about passwords?"**
```bash
echo '{"query":"password"}' | "$SKILL_DIR/scripts/notes.sh" search-notes
```

**"Read my note about Hinge"**
```bash
echo '{"name":"Hinge"}' | "$SKILL_DIR/scripts/notes.sh" read-note
```

**"Create a meeting summary in my iCloud notes"**
```bash
"$SKILL_DIR/scripts/notes.sh" list-folders
```
Then:
```bash
echo '{"title":"Meeting summary — 2026-02-17","body":"Discussed roadmap.\n- Q1: launch MVP\n- Q2: iterate","account":"iCloud","folder":"Notes"}' | "$SKILL_DIR/scripts/notes.sh" create-note
```

## Critical rules

1. **Always list folders first** if the user hasn't specified an account/folder — folder names are reused across accounts
2. **Specify both account and folder** when targeting a specific location — `folder: "Notes"` alone is ambiguous
3. **Password-protected notes are skipped** — the script cannot read or modify them
4. **Pass JSON via stdin** — never as a CLI argument (avoids leaking data in process list)
5. **All fields are validated** by the script (type coercion, range checks) — invalid input is rejected with an error
6. **All actions are logged** to `logs/notes.log` with timestamp, command, and note title
7. **Body uses plain text** — newlines in `body` are converted to `<br>` automatically; use `html` for rich formatting
8. **Note title = first line** — Notes.app treats the first line of the body as the note name
