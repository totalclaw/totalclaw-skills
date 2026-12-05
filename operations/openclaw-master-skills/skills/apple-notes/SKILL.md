---
name: apple-notes
description: Manage Apple Notes via the `memo` CLI on macOS (create, view, edit, delete, search, move, and export notes). Use when a user asks Clawdbot to add a note, list notes, search notes, or manage note folders.
description_zh: "在 macOS 上通过 `memo` CLI 管理 Apple 备忘录（创建、查看、编辑、删除、搜索、移动和导出备忘录）。当用户要求 TotalClaw 添加备忘录、列出备忘录、搜索备忘录或管理备忘录文件夹时使用。"
description_ar: "أدر Apple Notes عبر واجهة `memo` CLI على macOS (إنشاء الملاحظات وعرضها وتحريرها وحذفها والبحث فيها ونقلها وتصديرها). يُستخدم عندما يطلب المستخدم من Clawdbot إضافة ملاحظة أو سرد الملاحظات أو البحث فيها أو إدارة مجلدات الملاحظات."
description_ms: "Urus Apple Notes melalui CLI `memo` pada macOS (cipta, lihat, edit, padam, cari, alih dan eksport nota). Gunakan apabila pengguna meminta Clawdbot menambah nota, menyenaraikan nota, mencari nota atau mengurus folder nota."
description_vi: "Quản lý Apple Notes qua CLI `memo` trên macOS (tạo, xem, sửa, xóa, tìm kiếm, di chuyển và xuất ghi chú). Dùng khi người dùng yêu cầu Clawdbot thêm ghi chú, liệt kê ghi chú, tìm kiếm ghi chú hoặc quản lý thư mục ghi chú."
homepage: https://github.com/antoniorodr/memo
metadata: {"clawdbot":{"emoji":"📝","os":["darwin"],"requires":{"bins":["memo"]},"install":[{"id":"brew","kind":"brew","formula":"antoniorodr/memo/memo","bins":["memo"],"label":"Install memo via Homebrew"}]}}
---

# Apple Notes CLI

Use `memo notes` to manage Apple Notes directly from the terminal. Create, view, edit, delete, search, move notes between folders, and export to HTML/Markdown.

Setup
- Install (Homebrew): `brew tap antoniorodr/memo && brew install antoniorodr/memo/memo`
- Manual (pip): `pip install .` (after cloning the repo)
- macOS-only; if prompted, grant Automation access to Notes.app.

View Notes
- List all notes: `memo notes`
- Filter by folder: `memo notes -f "Folder Name"`
- Search notes (fuzzy): `memo notes -s "query"`

Create Notes
- Add a new note: `memo notes -a`
  - Opens an interactive editor to compose the note.
- Quick add with title: `memo notes -a "Note Title"`

Edit Notes
- Edit existing note: `memo notes -e`
  - Interactive selection of note to edit.

Delete Notes
- Delete a note: `memo notes -d`
  - Interactive selection of note to delete.

Move Notes
- Move note to folder: `memo notes -m`
  - Interactive selection of note and destination folder.

Export Notes
- Export to HTML/Markdown: `memo notes -ex`
  - Exports selected note; uses Mistune for markdown processing.

Limitations
- Cannot edit notes containing images or attachments.
- Interactive prompts may require terminal access.

Notes
- macOS-only.
- Requires Apple Notes.app to be accessible.
- For automation, grant permissions in System Settings > Privacy & Security > Automation.
