---
name: "yi-sir-document-creator-sophnet"
description: "An integrated document creation skill that supports creating Word documents (DOCX) and PowerPoint presentations (PPTX), with automatic upload to OSS and URL return."
description_zh: "一项集成式文档创建技能，支持创建 Word 文档（DOCX）和 PowerPoint 演示文稿（PPTX），并自动上传至 OSS 并返回 URL。"
description_ar: "مهارة متكاملة لإنشاء المستندات تدعم إنشاء مستندات Word (DOCX) وعروض PowerPoint التقديمية (PPTX)، مع رفع تلقائي إلى OSS وإرجاع رابط."
description_ms: "Kemahiran penciptaan dokumen bersepadu yang menyokong penciptaan dokumen Word (DOCX) dan pembentangan PowerPoint (PPTX), dengan muat naik automatik ke OSS dan pemulangan URL."
description_vi: "Kỹ năng tạo tài liệu tích hợp hỗ trợ tạo tài liệu Word (DOCX) và bài thuyết trình PowerPoint (PPTX), tự động tải lên OSS và trả về URL."
---

# Document Creator with Auto-Upload SophNet

## Description

An integrated document creation skill that supports creating Word documents (DOCX) and PowerPoint presentations (PPTX), with automatic upload to OSS and URL return.

## Usage

```bash
# Create document using skill
openclaw document-creator /path/to/your/file.txt

# Or call via session
# In OpenClaw session: Create document /path/to/file.png
```

## Configuration Requirements

- Set `SOPH_API_KEY` environment variable
- Or configure sophnet API key in OpenClaw config file

## Supported Parameters

- `file_path`: Local file path to upload (required)

## Return Value

- Success: Returns signed URL string
- Failure: Throws exception with error message

## Dependencies

- Python 3.7+
- requests library
- OpenClaw config access permission