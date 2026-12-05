---
name: bookstack
description: |
  BookStack Wiki 和文档 API 集成。以编程方式管理您的知识库：创建、阅读、更新和删除书籍、章节、页面和书架。对所有内容进行全文搜索。当您需要执行以下操作时使用：(1) 创建或编辑 wiki 页面和文档，(2) 组织书籍和章节中的内容，(3) 搜索知识库，(4) 自动化文档工作流程，(5) 在系统之间同步内容。支持 HTML 和 Markdown 内容。
description_en: "BookStack Wiki and documentation API integration. Manage your knowledge base programmatically: create, read, update, and delete books, chapters, pages, and shelves. Full-text search across all content. Use when you need to: (1) create or edit wiki pages and documentation, (2) organize content in books and chapters, (3) search the knowledge base, (4) automate documentation workflows, (5) sync content between systems. Supports HTML and Markdown content."
description_ar: "تكامل مع BookStack Wiki و API للمستندات. أدر قاعدة معرفتك برمجيًا: أنشئ الكتب والفصول والصفحات والأرفف واقرأها وحدّثها واحذفها. ابحث نصيًا كاملًا في كل المحتوى. استخدمه عندما تحتاج إلى: (1) إنشاء صفحات wiki ومستندات أو تعديلها، (2) تنظيم المحتوى في كتب وفصول، (3) البحث في قاعدة المعرفة، (4) أتمتة سير عمل المستندات، (5) مزامنة المحتوى بين الأنظمة. يدعم محتوى HTML و Markdown."
description_ms: "Integrasi Wiki dan Dokumentasi BookStack API. Urus pangkalan pengetahuan anda secara pengaturcaraan: cipta, baca, kemas kini dan padam buku, bab, halaman dan rak buku. Carian teks penuh untuk semua kandungan. Gunakan apabila anda perlu: (1) mencipta atau mengedit halaman wiki dan dokumentasi, (2) menyusun kandungan dalam buku dan bab, (3) mencari pangkalan pengetahuan, (4) mengautomasikan aliran kerja dokumentasi, (5) menyegerakkan kandungan antara sistem. Menyokong kandungan HTML dan Markdown."
description_vi: "Tích hợp API BookStack Wiki và tài liệu. Quản lý cơ sở tri thức của bạn theo lập trình: tạo, đọc, cập nhật và xóa sách, chương, trang và giá sách. Tìm kiếm toàn văn mọi nội dung. Sử dụng khi bạn cần: (1) tạo hoặc chỉnh sửa trang wiki và tài liệu, (2) sắp xếp nội dung trong sách và chương, (3) tìm kiếm cơ sở tri thức, (4) tự động hóa quy trình tài liệu Quy trình, (5) đồng bộ nội dung giữa các hệ thống. Hỗ trợ nội dung HTML và Markdown."
metadata:
  openclaw:
    requires:
      env:
        - BOOKSTACK_URL
        - BOOKSTACK_TOKEN_ID
        - BOOKSTACK_TOKEN_SECRET
---

# BookStack Skill

**BookStack** is an open-source wiki and documentation platform. This skill lets you manage your entire knowledge base via API – perfect for automation and integration.

## Features

- 📚 **Books** – create, edit, delete
- 📑 **Chapters** – organize content within books
- 📄 **Pages** – create/edit with HTML or Markdown
- 🔍 **Full-text search** – search across all content
- 📁 **Shelves** – organize books into collections

## Quick Start

```bash
# List all books
python3 scripts/bookstack.py list_books

# Search the knowledge base
python3 scripts/bookstack.py search "Home Assistant"

# Get a page
python3 scripts/bookstack.py get_page 123

# Create a new page (Markdown)
python3 scripts/bookstack.py create_page --book-id 1 --name "My Page" --markdown "# Title\n\nContent here..."
```

## All Commands

### Books
```bash
python3 scripts/bookstack.py list_books                    # List all books
python3 scripts/bookstack.py get_book <id>                 # Book details
python3 scripts/bookstack.py create_book "Name" ["Desc"]   # New book
python3 scripts/bookstack.py update_book <id> [--name] [--description]
python3 scripts/bookstack.py delete_book <id>
```

### Chapters
```bash
python3 scripts/bookstack.py list_chapters                 # List all chapters
python3 scripts/bookstack.py get_chapter <id>              # Chapter details
python3 scripts/bookstack.py create_chapter --book-id <id> --name "Name"
python3 scripts/bookstack.py update_chapter <id> [--name] [--description]
python3 scripts/bookstack.py delete_chapter <id>
```

### Pages
```bash
python3 scripts/bookstack.py list_pages                    # List all pages
python3 scripts/bookstack.py get_page <id>                 # Page preview
python3 scripts/bookstack.py get_page <id> --content       # With HTML content
python3 scripts/bookstack.py get_page <id> --markdown      # As Markdown

# Create page (in book or chapter)
python3 scripts/bookstack.py create_page --book-id <id> --name "Name" --markdown "# Content"
python3 scripts/bookstack.py create_page --chapter-id <id> --name "Name" --html "<p>HTML</p>"

# Edit page
python3 scripts/bookstack.py update_page <id> [--name] [--content] [--markdown]
python3 scripts/bookstack.py delete_page <id>
```

### Search
```bash
python3 scripts/bookstack.py search "query"                # Search everything
python3 scripts/bookstack.py search "query" --type page    # Pages only
python3 scripts/bookstack.py search "query" --type book    # Books only
```

### Shelves
```bash
python3 scripts/bookstack.py list_shelves                  # List all shelves
python3 scripts/bookstack.py get_shelf <id>                # Shelf details
python3 scripts/bookstack.py create_shelf "Name" ["Desc"]  # New shelf
```

## Configuration

Set the following environment variables:

```bash
export BOOKSTACK_URL="https://your-bookstack.example.com"
export BOOKSTACK_TOKEN_ID="your-token-id"
export BOOKSTACK_TOKEN_SECRET="your-token-secret"
```

Or configure via your gateway config file under `skills.entries.bookstack.env`.

### Create an API Token

1. Log in to your BookStack instance
2. Go to **Edit Profile** → **API Tokens**
3. Click **Create Token**
4. Copy the Token ID and Secret

⚠️ The user needs a role with **"Access System API"** permission!

## API Reference

- **Base URL**: `{BOOKSTACK_URL}/api`
- **Auth Header**: `Authorization: Token {ID}:{SECRET}`
- **Official Docs**: https://demo.bookstackapp.com/api/docs

---

**Author**: xenofex7 | **Version**: 1.0.2
