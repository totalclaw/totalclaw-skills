---
name: image-ocr
description: 使用 Tesseract OCR 从图像中提取文本
description_en: "Extract text from images using Tesseract OCR"
description_ar: "استخراج النص من الصور باستخدام Tesseract OCR"
description_ms: "Ekstrak teks daripada imej menggunakan Tesseract OCR"
description_vi: "Trích xuất văn bản từ hình ảnh bằng Tesseract OCR"
metadata:
  {
    "openclaw":
      {
        "emoji": "👁️",
        "requires": { "bins": ["tesseract"] },
        "install":
          [
            {
              "id": "dnf",
              "kind": "dnf",
              "package": "tesseract",
              "bins": ["tesseract"],
              "label": "Install via dnf",
            },
          ],
      },
  }
---

# Image OCR

Extract text from images using Tesseract OCR. Supports multiple languages and image formats including PNG, JPEG, TIFF, and BMP.

## Commands

```bash
# Extract text from an image (default: English)
image-ocr "screenshot.png"

# Extract text with a specific language
image-ocr "document.jpg" --lang eng
```

## Install

```bash
sudo dnf install tesseract
```

---

## 中文说明

# Image OCR

使用 Tesseract OCR 从图像中提取文本。支持多种语言以及包括 PNG、JPEG、TIFF 和 BMP 在内的多种图像格式。

## 命令

```bash
# Extract text from an image (default: English)
image-ocr "screenshot.png"

# Extract text with a specific language
image-ocr "document.jpg" --lang eng
```

## 安装

```bash
sudo dnf install tesseract
```
