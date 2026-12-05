---
name: craft
description: 通过 CLI 管理 Craft 笔记、文档和任务。当用户要求添加笔记、创建文档、管理任务、搜索 Craft 文档或处理日常笔记时使用。 Craft 是一款适用于 macOS/iOS 的笔记应用程序。
description_en: "Manage Craft notes, documents, and tasks with CLI. Used when users are asked to add notes, create documents, manage tasks, search Craft documents, or work on daily notes. Craft is a note-taking app for macOS/iOS."
description_ar: "قم بإدارة الملاحظات والمستندات والمهام الحرفية باستخدام CLI. يتم استخدامه عندما يُطلب من المستخدمين إضافة ملاحظات أو إنشاء مستندات أو إدارة المهام أو البحث في المستندات الحرفية أو العمل على الملاحظات اليومية. Craft هو تطبيق لتدوين الملاحظات لنظام macOS/iOS."
description_ms: "Urus nota, dokumen dan tugas Craft melalui CLI. Gunakan apabila pengguna meminta untuk menambah nota, mencipta dokumen, mengurus tugas, mencari dokumen Craft atau mengendalikan nota harian. Craft ialah aplikasi nota untuk macOS/iOS."
description_vi: "Quản lý ghi chú, tài liệu và tác vụ Craft thông qua CLI. Sử dụng khi người dùng yêu cầu thêm ghi chú, tạo tài liệu, quản lý tác vụ, tìm kiếm tài liệu Craft hoặc xử lý ghi chú hàng ngày. Craft là ứng dụng ghi chú cho macOS/iOS."
metadata: {"clawdbot":{"install":[{"id":"craft-cli","kind":"script","path":"scripts/craft","dest":"~/bin/craft","label":"Install Craft CLI"}]}}
---

# Craft CLI

Interact with Craft.do documents, blocks, and tasks.

## Setup

1. Install: Copy `scripts/craft` to `~/bin/craft` and make executable
2. Get API URL from Craft: Settings > Integrations > Craft Connect > Create Link
3. Set env var: `export CRAFT_API_URL='https://connect.craft.do/links/YOUR_LINK/api/v1'`

Add to shell profile for persistence.

## Commands

### Documents

```bash
craft folders                    # List all folders
craft docs [location]            # List documents (unsorted, trash, templates, daily_notes)
craft doc <id>                   # Get document content by ID
craft daily [date]               # Get daily note (today, yesterday, YYYY-MM-DD)
craft search <term>              # Search across documents
craft create-doc "Title" [folderId]  # Create new document
```

### Blocks

```bash
craft add-block <docId> "markdown"      # Add block to document
craft add-to-daily "markdown" [date]    # Add to daily note (default: today)
craft update-block <blockId> "markdown" # Update existing block
craft delete-block <blockId>...         # Delete block(s)
```

### Tasks

```bash
craft tasks [scope]              # List tasks (inbox, active, upcoming, logbook)
craft add-task "text" [scheduleDate]  # Add task to inbox
craft complete-task <id>         # Mark task as done
craft delete-task <id>           # Delete task
```

### Collections

```bash
craft collections                # List all collections
craft collection-items <id>      # Get items from collection
```

## Notes

- Markdown content passed as arguments; escape quotes if needed
- Dates: `today`, `yesterday`, or `YYYY-MM-DD`
- Task scopes: `inbox` (default), `active`, `upcoming`, `logbook`
- Document locations: `unsorted`, `trash`, `templates`, `daily_notes`
