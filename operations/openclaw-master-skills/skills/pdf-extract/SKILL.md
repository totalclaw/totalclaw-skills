---
name: pdf-extract
description: "Extract text from PDF files for LLM processing"
description_zh: "从 PDF 文件中提取文本以供 LLM 处理"
description_ar: "استخراج النص من ملفات PDF لمعالجة LLM"
description_ms: "Ekstrak teks daripada fail PDF untuk pemprosesan LLM"
description_vi: "Trích xuất văn bản từ tệp PDF để xử lý bằng LLM"
metadata:
  {
    "openclaw":
      {
        "emoji": "📄",
        "requires": { "bins": ["pdftotext"] },
        "install":
          [
            {
              "id": "dnf",
              "kind": "dnf",
              "package": "poppler-utils",
              "bins": ["pdftotext"],
              "label": "Install via dnf",
            },
          ],
      },
  }
---

# PDF Extract

Extract text from PDF files for LLM processing. Uses `pdftotext` from the poppler-utils package to convert PDF documents into plain text.

## Commands

```bash
# Extract all text from a PDF
pdf-extract "document.pdf"

# Extract text from specific pages
pdf-extract "document.pdf" --pages 1-5
```

## Install

```bash
sudo dnf install poppler-utils
```
