---
name: markdown-converter
description: Convert documents and files to Markdown using markitdown. Use when converting PDF, Word (.docx), PowerPoint (.pptx), Excel (.xlsx, .xls), HTML, CSV, JSON, XML, images (with EXIF/OCR), audio (with transcription), ZIP archives, YouTube URLs, or EPubs to Markdown format for LLM processing or text analysis.
description_zh: "使用 markitdown 将文档和文件转换为 Markdown。适用于将 PDF、Word（.docx）、PowerPoint（.pptx）、Excel（.xlsx、.xls）、HTML、CSV、JSON、XML、图片（含 EXIF/OCR）、音频（含转录）、ZIP 压缩包、YouTube URL 或 EPub 转换为 Markdown 格式，以供 LLM 处理或文本分析。"
description_ar: "حوّل المستندات والملفات إلى Markdown باستخدام markitdown. استخدمها عند تحويل PDF أو Word (.docx) أو PowerPoint (.pptx) أو Excel (.xlsx و.xls) أو HTML أو CSV أو JSON أو XML أو الصور (مع EXIF/OCR) أو الصوت (مع النسخ النصي) أو أرشيفات ZIP أو روابط YouTube أو ملفات EPub إلى صيغة Markdown لمعالجة LLM أو تحليل النص."
description_ms: "Tukar dokumen dan fail kepada Markdown menggunakan markitdown. Gunakan semasa menukar PDF, Word (.docx), PowerPoint (.pptx), Excel (.xlsx, .xls), HTML, CSV, JSON, XML, imej (dengan EXIF/OCR), audio (dengan transkripsi), arkib ZIP, URL YouTube atau EPub kepada format Markdown untuk pemprosesan LLM atau analisis teks."
description_vi: "Chuyển đổi tài liệu và tệp sang Markdown bằng markitdown. Dùng khi cần chuyển PDF, Word (.docx), PowerPoint (.pptx), Excel (.xlsx, .xls), HTML, CSV, JSON, XML, hình ảnh (có EXIF/OCR), âm thanh (có phiên âm), tệp ZIP, URL YouTube hoặc EPub sang định dạng Markdown để xử lý bằng LLM hoặc phân tích văn bản."
---

# Markdown Converter

Convert files to Markdown using `uvx markitdown` — no installation required.

## Basic Usage

```bash
# Convert to stdout
uvx markitdown input.pdf

# Save to file
uvx markitdown input.pdf -o output.md
uvx markitdown input.docx > output.md

# From stdin
cat input.pdf | uvx markitdown
```

## Supported Formats

- **Documents**: PDF, Word (.docx), PowerPoint (.pptx), Excel (.xlsx, .xls)
- **Web/Data**: HTML, CSV, JSON, XML
- **Media**: Images (EXIF + OCR), Audio (EXIF + transcription)
- **Other**: ZIP (iterates contents), YouTube URLs, EPub

## Options

```bash
-o OUTPUT      # Output file
-x EXTENSION   # Hint file extension (for stdin)
-m MIME_TYPE   # Hint MIME type
-c CHARSET     # Hint charset (e.g., UTF-8)
-d             # Use Azure Document Intelligence
-e ENDPOINT    # Document Intelligence endpoint
--use-plugins  # Enable 3rd-party plugins
--list-plugins # Show installed plugins
```

## Examples

```bash
# Convert Word document
uvx markitdown report.docx -o report.md

# Convert Excel spreadsheet
uvx markitdown data.xlsx > data.md

# Convert PowerPoint presentation
uvx markitdown slides.pptx -o slides.md

# Convert with file type hint (for stdin)
cat document | uvx markitdown -x .pdf > output.md

# Use Azure Document Intelligence for better PDF extraction
uvx markitdown scan.pdf -d -e "https://your-resource.cognitiveservices.azure.com/"
```

## Notes

- Output preserves document structure: headings, tables, lists, links
- First run caches dependencies; subsequent runs are faster
- For complex PDFs with poor extraction, use `-d` with Azure Document Intelligence
