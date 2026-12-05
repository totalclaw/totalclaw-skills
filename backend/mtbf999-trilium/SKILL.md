---
name: trilium
description: |
  使用 Trilium Notes（笔记本应用程序）并通过 Trilium Notes ETAPI 实现自动化。此技能允许您在 Trilium 数据库中阅读、搜索和创建注释。用于管理笔记本内容或在 Trilium 中搜索信息。开始使用： (1) 在 Trilium 中，转至选项 -> ETAPI 并创建一个新的 ETAPI 令牌。 (2) 在您的环境或 .env 文件中设置 TRILIUM_ETAPI_TOKEN 和 TRILIUM_SERVER_URL。
description_en: "Automate Trilium Notes (a note-taking app) via the Trilium Notes ETAPI. This skill lets you read, search, and create notes in your Trilium database. Use to manage notebook content or search for information in Trilium. Getting started: (1) In Trilium, go to Options -> ETAPI and create a new ETAPI token. (2) Set TRILIUM_ETAPI_TOKEN and TRILIUM_SERVER_URL in your environment or .env file."
description_ar: "استخدم Trilium Notes (تطبيق دفتر ملاحظات) وأتمته عبر Trilium Notes ETAPI. تتيح لك هذه المهارة قراءة الملاحظات والبحث فيها وإنشائها في قاعدة بيانات Trilium. استخدمها لإدارة محتوى دفتر الملاحظات أو البحث عن معلومات في Trilium. للبدء: (1) في Trilium، انتقل إلى Options -> ETAPI وأنشئ رمز ETAPI جديدًا. (2) عيّن TRILIUM_ETAPI_TOKEN وTRILIUM_SERVER_URL في بيئتك أو ملف .env."
description_ms: "Gunakan Trilium Notes (aplikasi buku nota) dan automasikan melalui Trilium Notes ETAPI. Kemahiran ini membolehkan anda membaca, mencari dan mencipta nota dalam pangkalan data Trilium. Gunakan untuk mengurus kandungan buku nota atau mencari maklumat dalam Trilium. Mula: (1) Dalam Trilium, pergi ke Pilihan -> ETAPI dan cipta token ETAPI baharu. (2) Tetapkan TRILIUM_ETAPI_TOKEN dan TRILIUM_SERVER_URL dalam persekitaran atau fail .env anda."
description_vi: "Sử dụng Trilium Notes (ứng dụng ghi chú) và tự động hóa qua Trilium Notes ETAPI. Kỹ năng này cho phép bạn đọc, tìm kiếm và tạo ghi chú trong cơ sở dữ liệu Trilium. Dùng để quản lý nội dung sổ ghi chú hoặc tìm kiếm thông tin trong Trilium. Bắt đầu: (1) Trong Trilium, vào Tùy chọn -> ETAPI và tạo token ETAPI mới. (2) Trong môi trường hoặc tệp .env của bạn, Cài đặt TRILIUM_ETAPI_TOKEN và TRILIUM_SERVER_URL."

---

# Trilium Notes

Work with Trilium Notes via the [ETAPI](https://github.com/zadam/trilium/wiki/Etapi).

## Configuration

This skill requires a Trilium ETAPI token and the server URL. These should be stored in the environment or passed by the user.

- `TRILIUM_ETAPI_TOKEN`: Your ETAPI token (generated in Trilium -> Options -> ETAPI).
- `TRILIUM_SERVER_URL`: The URL of your Trilium server (e.g., `http://localhost:8080`).

## Core Concepts

- **Note ID**: A unique identifier for a note (e.g., `root`, `_day_2026-02-11`).
- **Attributes**: Metadata attached to notes (labels, relations).
- **ETAPI**: The External Trilium API, a REST API for interacting with the database.

## Example Prompts

### Search for information
- "Search my Trilium notes for 'Home Lab'"
- "Find any notes in Trilium about 'Docker configuration'"
- "What did I write in Trilium about 'Project X'?"

### Create new content
- "Create a new note in Trilium called 'Meeting Notes' under the root folder"
- "Add a note to Trilium with title 'Ideas' and content 'Buy more coffee'"
- "Create a text note in Trilium under my 'Projects' folder"

### Read and retrieve
- "Show me the content of my Trilium note called 'Todo List'"
- "Get the details for the Trilium note with ID 'U5cC2X3KKPdC'"

## Reference Documentation
For detailed API information, see [references/api.md](references/api.md).
