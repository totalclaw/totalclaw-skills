---
name: figma
description: 与 Figma REST API 交互以读取文件、将图层/组件导出为图像以及检索注释。当用户需要 Figma 设计的信息或想要导出资源进行开发时使用。触发器包括“读取figma文件”、“导出figma层”或“检查figma注释”。
description_en: >-
  Interact with Figma REST API to read files, export layers/components as images, and retrieve annotations. Used when users need information about a Figma design or want to export assets for development. Triggers include "Read figma file", "Export figma layer" or "Check figma annotation".
description_ar: >-
  تفاعل مع Figma REST API لقراءة الملفات وتصدير الطبقات/المكونات كصور واسترداد التعليقات التوضيحية. يُستخدم عندما يحتاج المستخدمون إلى معلومات حول تصميم Figma أو يريدون تصدير الأصول للتطوير. تتضمن المشغلات "قراءة ملف الشكل" أو "تصدير طبقة الشكل" أو "التحقق من التعليق التوضيحي للشكل".
description_ms: >-
  Berinteraksi dengan REST API Figma untuk membaca fail, mengeksport lapisan/komponen sebagai imej dan mendapatkan semula komen. Digunakan apabila pengguna memerlukan maklumat reka bentuk Figma atau ingin mengeksport aset untuk pembangunan. Pencetus termasuk "baca fail figma", "eksport lapisan figma" atau "semak komen figma".
description_vi: >-
  Tương tác với Figma REST API để đọc tệp, xuất layer/component thành hình ảnh và truy xuất chú thích. Dùng khi người dùng cần thông tin về thiết kế Figma hoặc muốn xuất tài nguyên để phát triển. Kích hoạt bao gồm "đọc tệp figma", "xuất layer figma" hoặc "kiểm tra chú thích figma".
metadata:
  openclaw:
    emoji: 📐
    requires:
      env:
        - FIGMA_TOKEN
---

# Figma Skill

This skill allows the agent to interact with Figma files via the REST API.

## Setup

Requires a Figma Personal Access Token (PAT).
Environment Variable: `FIGMA_TOKEN`

## Procedures

### 1. Read File Structure
To understand the contents of a Figma file (pages, frames, layers):
`python scripts/figma_tool.py get-file <file_key>`

### 2. Export Images
To export specific layers/components as images:
`python scripts/figma_tool.py export <file_key> --ids <id1>,<id2> --format <png|jpg|svg|pdf> --scale <1|2|3|4>`

### 3. Check Comments
To list recent comments on a file:
`python scripts/figma_tool.py get-comments <file_key>`

## References
- [Figma API Documentation](https://www.figma.com/developers/api)
