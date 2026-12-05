---
name: ocr
description: 光学字符识别（OCR）工具，支持从PDF和图像中提取中英文文本。使用案例：(1) 从扫描的 PDF 中提取文本，(2) 从图像中识别文本，(3) 从发票、合同和其他文档中提取文本内容
description_en: "Optical character recognition (OCR) tool that supports extracting Chinese and English text from PDFs and images. Use cases: (1) Extract text from scanned PDFs, (2) Recognize text from images, (3) Extract text content from invoices, contracts, and other documents"
description_ar: "أداة التعرف البصري على الأحرف (OCR) التي تدعم استخراج النصوص الصينية والإنجليزية من ملفات PDF والصور. حالات الاستخدام: (1) استخراج النص من ملفات PDF الممسوحة ضوئيًا، (2) التعرف على النص من الصور، (3) استخراج محتوى النص من الفواتير والعقود والمستندات الأخرى"
description_ms: "Alat pengecaman aksara optik (OCR) yang menyokong pengekstrakan teks Cina dan Inggeris daripada PDF dan imej. Kes penggunaan: (1) mengekstrak teks daripada PDF imbas, (2) mengecam teks daripada imej, (3) mengekstrak kandungan teks daripada invois, kontrak dan dokumen lain"
description_vi: "Công cụ nhận dạng ký tự quang học (OCR), hỗ trợ trích xuất văn bản Trung–Anh từ PDF và hình ảnh. Trường hợp sử dụng: (1) trích xuất văn bản từ PDF quét, (2) nhận dạng văn bản từ hình ảnh, (3) trích xuất nội dung văn bản từ hóa đơn, hợp đồng và tài liệu khác"

---

# OCR Text Recognition

This skill uses PaddleOCR for text recognition, supporting both Chinese and English.

## Quick Start

### Basic Usage

Perform OCR recognition directly on image or PDF files:

```python
from paddleocr import PaddleOCR

ocr = PaddleOCR(lang='ch')
result = ocr.predict("file_path.jpg")
```

## Dependency Installation

Install dependencies before first use:

```bash
pip3 install paddlepaddle paddleocr
```

## Output Format

Recognition results return JSON containing:
- `rec_texts`: List of recognized text
- `rec_scores`: Confidence score for each text

## Typical Use Cases

1. **PDF Scans**: Use PyMuPDF to extract images first, then OCR
2. **Image Text Recognition**: Perform OCR directly on images
3. **Multi-page PDFs**: Process page by page

## Scripts

Common scripts are located in the `scripts/` directory.
