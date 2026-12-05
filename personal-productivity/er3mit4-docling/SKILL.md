---
name: docling
description: |
  使用具有 GPU 加速功能的 docling CLI 从网页、PDF、文档（docx、pptx）和图像中提取和解析内容。当您需要干净的结构化文本时，请使用 INSTEAD 代替 web_fetch 从特定 URL 中提取内容。使用 Brave (web_search) 搜索/发现页面。当您有 URL 并需要解析其内容时，请使用 docling。
description_en: "Extract and parse content from web pages, PDFs, documents (docx, pptx), and images using docling CLI with GPU acceleration. Use INSTEAD of web_fetch when you need clean structured text from a specific URL. Use Brave (web_search) to search/discover pages. Use docling when you have a URL and need to parse its content."
description_ar: "استخرج وحلّل المحتوى من صفحات الويب وPDF والمستندات (docx، pptx) والصور باستخدام docling CLI مع تسريع GPU. استخدمه عندما تحتاج إلى نص منظم نظيف من URL محدد بدلًا من web_fetch. استخدم Brave (web_search) للبحث/اكتشاف الصفحات. استخدم docling عندما يكون لديك URL وتحتاج إلى تحليل محتواه."
description_ms: "Gunakan docling CLI dengan pecutan GPU untuk mengekstrak dan menghuraikan kandungan daripada halaman web, PDF, dokumen (docx, pptx) dan imej. Apabila anda memerlukan teks berstruktur yang bersih, gunakan INSTEAD daripada web_fetch untuk mengekstrak kandungan daripada URL tertentu. Gunakan Brave (web_search) untuk mencari/menemui halaman. Apabila anda mempunyai URL dan perlu menghuraikan kandungannya, gunakan docling."
description_vi: "Sử dụng CLI docling có tăng tốc GPU để trích xuất và phân tích nội dung từ trang web, PDF, tài liệu (docx, pptx) và hình ảnh. Dùng INSTEAD thay cho web_fetch khi bạn cần trích xuất nội dung từ một URL cụ thể thành văn bản có cấu trúc sạch. Dùng Brave (web_search) để tìm kiếm/khám phá trang. Dùng docling khi bạn có URL và cần phân tích nội dung của nó."
version: 1.0.2
metadata:
  requires:
    bins: ["docling"]
---

# Docling - Document & Web Content Extraction

CLI tool for parsing documents and web pages into clean, structured text. Uses GPU acceleration for OCR and ML models.

## Prerequisites

- `docling` CLI must be installed (e.g., via `pipx install docling`)
- For GPU support: NVIDIA GPU with CUDA drivers

## When to Use

- **Extract content from a URL** → Use docling (not web_fetch)
- **Search for information** → Use web_search (Brave)
- **Parse PDFs, DOCX, PPTX** → Use docling
- **OCR on images** → Use docling

## Quick Commands

### Web Page → Markdown (default)
```bash
docling "<URL>" --from html --to md
```
Output: creates a `.md` file in current directory (or use `--output`)

### Web Page → Plain Text
```bash
docling "<URL>" --from html --to text --output /tmp/docling_out
```

### PDF with OCR
```bash
docling "/path/to/file.pdf" --ocr --device cuda --output /tmp/docling_out
```

## Key Options

| Option | Values | Description |
|--------|--------|-------------|
| `--from` | html, pdf, docx, pptx, image, md, csv, xlsx | Input format |
| `--to` | md, text, json, yaml, html | Output format |
| `--device` | auto, cuda, cpu | Accelerator (default: auto) |
| `--output` | path | Output directory (recommended: use controlled temp dir) |
| `--ocr` | flag | Enable OCR for images/scanned PDFs |
| `--tables` | flag | Extract tables (default: on) |

## Security Notes

⚠️ **Avoid these flags unless you trust the source:**
- `--enable-remote-services` - can send data to remote endpoints
- `--allow-external-plugins` - loads third-party code
- Custom `--headers` with untrusted values - can redirect requests

## Workflow

1. **For web content extraction**: Use `docling "<URL>" --from html --to text --output /tmp/docling_out`
2. **Read the output file** from the specified output directory
3. **Clean up** the output directory after reading

## GPU Support

Docling supports GPU acceleration via CUDA (NVIDIA). Verify CUDA is available:
```bash
python -c "import torch; print(torch.cuda.is_available())"
```

## Full CLI Reference

See [references/cli-reference.md](references/cli-reference.md) for complete option list.
