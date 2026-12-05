---
name: md-table-image
description: 将 Markdown 表渲染为 PNG 图像。当您需要在聊天中发送表格时使用 - 将其呈现为图像而不是原始 Markdown 文本。
description_en: "Render the Markdown table to a PNG image. Used when you need to send a form in chat - render it as an image instead of raw Markdown text."
description_ar: "قم بتحويل الجدول Markdown إلى صورة PNG. يُستخدم عندما تحتاج إلى إرسال نموذج في الدردشة - قم بعرضه كصورة بدلاً من النص الخام Markdown."
description_ms: "Render jadual Markdown sebagai imej PNG. Gunakan apabila anda perlu menghantar jadual dalam sembang - renderkannya sebagai imej dan bukan teks Markdown mentah."
description_vi: "Kết xuất bảng Markdown thành hình ảnh PNG. Sử dụng khi bạn cần gửi bảng trong cuộc trò chuyện - hiển thị dưới dạng hình ảnh thay vì văn bản Markdown thô."
metadata: {"clawdbot":{"emoji":"📊","requires":{"bins":["node"]}}}
---

# MD Table Image

Renders markdown (especially tables) into a styled PNG image.

## Usage

```bash
node {baseDir}/scripts/render.mjs "markdown content" -o /path/to/output.png
```

Or pipe markdown in:

```bash
echo "| A | B |\n|---|---|\n| 1 | 2 |" | node {baseDir}/scripts/render.mjs -o /path/to/output.png
```

## Options

- `-o <path>`: Output PNG path (default: `/tmp/table.png`)
- `--title <text>`: Optional title above the table
- `--width <px>`: Viewport width (default: 800)
- `--dark`: Dark theme

## When to Use

**Always** use this skill when sending tables to chat. Render the table as an image and send the image instead of raw markdown.
