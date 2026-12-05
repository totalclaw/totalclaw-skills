---
name: apple-notes
description: 通过 macOS 上的“memo” CLI 管理 Apple Notes（创建、查看、编辑、删除、搜索、移动和导出笔记）。当用户要求 OpenClaw 添加注释、列出注释、搜索注释或管理注释文件夹时使用。
description_en: >-
  Manage Apple Notes (create, view, edit, delete, search, move, and export notes) via "memo" on CLI. Used when the user asks OpenClaw to add comments, list comments, search for comments, or manage comment folders.
description_ar: >-
  إدارة ملاحظات Apple (إنشاء الملاحظات وعرضها وتحريرها وحذفها والبحث فيها ونقلها وتصديرها) عبر "مذكرة" على CLI. يُستخدم عندما يطلب المستخدم من OpenClaw إضافة تعليقات، أو إدراج التعليقات، أو البحث عن التعليقات، أو إدارة مجلدات التعليقات.
description_ms: >-
  Urus Apple Notes (cipta, lihat, edit, padam, cari, alih dan eksport nota) melalui "memo" CLI pada macOS. Gunakan apabila pengguna meminta OpenClaw menambah nota, menyenaraikan nota, mencari nota atau mengurus folder nota.
description_vi: "Quản lý Apple Notes (tạo, xem, sửa, xóa, tìm kiếm, di chuyển và xuất ghi chú) qua “memo” CLI trên macOS. Dùng khi người dùng yêu cầu OpenClaw thêm ghi chú, liệt kê ghi chú, tìm kiếm ghi chú hoặc quản lý thư mục ghi chú."
homepage: https://github.com/antoniorodr/memo
metadata:
  {
    "openclaw":
      {
        "emoji": "📝",
        "os": ["darwin"],
        "requires": { "bins": ["memo"] },
        "install":
          [
            {
              "id": "brew",
              "kind": "brew",
              "formula": "antoniorodr/memo/memo",
              "bins": ["memo"],
              "label": "Install memo via Homebrew",
            },
          ],
      },
  }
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
