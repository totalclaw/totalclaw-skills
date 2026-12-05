---
name: qrcode-generator
description: 从文本、URL 或图像生成 QR 码。当用户要求“生成 QR 码”、“创建 QR”或“为其创建 QR 码”时使用。支持文本内容、URL 和本地图像（自动压缩）。
description_en: >-
  Generate QR codes from text, URL or images. Used when the user asks to "generate a QR code", "create a QR" or "create a QR code for". Supports text content, URL and local images (automatic compression).
description_ar: >-
  قم بإنشاء رموز QR من النص، URL أو الصور. يُستخدم عندما يطلب المستخدم "إنشاء رمز QR" أو "إنشاء رمز QR" أو "إنشاء رمز QR لـ". يدعم محتوى النص، URL والصور المحلية (الضغط التلقائي).
description_ms: >-
  Jana kod QR daripada teks, URL atau imej. Digunakan apabila pengguna meminta "jana kod QR", "cipta QR" atau "cipta kod QR untuknya". Menyokong kandungan teks, URL dan imej setempat (mampatan automatik).
description_vi: >-
  Tạo mã QR từ văn bản, URL hoặc hình ảnh. Dùng khi người dùng yêu cầu "tạo mã QR", "tạo QR" hoặc "tạo mã QR cho nó". Hỗ trợ nội dung văn bản, URL và hình ảnh cục bộ (tự động nén).
version: 2.0.0
author: bowen nan
license: MIT
permissions: file read (specified image paths), file write (temp directory)
---

# QR Code Generator

Generate QR codes from text, URLs, or local images. Perfect for sharing links, contact information, or small images via scannable codes.

## Features
- ✅ Generate QR codes from text
- ✅ Generate QR codes from URLs  
- ✅ Generate QR codes from local images (auto-compressed)
- ✅ Customizable QR code size and colors
- ✅ Returns image path for easy sharing

## Installation
```bash
pip install qrcode[pil] pillow
```

## Usage Examples

### Basic Usage
```python
from agent import handle_call

# Generate QR for URL
result = handle_call({"content": "https://openclaw.ai"})

# Generate QR for text
result = handle_call({"content": "Hello OpenClaw"})

# Generate QR from image
result = handle_call({"image": "/path/to/image.jpg"})
```

### Command Line
```bash
# Install dependencies first
pip install qrcode[pil] pillow

# Run the example
python example.py
```

## Parameters
- `content` (string): Text or URL to encode
- `image` (string): Full path to local image file

## Returns
- `image_path`: Path to generated QR code image
- `error`: Error message if failed
- `message`: Informational message

## Notes
- Images larger than 10MB will be rejected
- Large images are automatically compressed for QR encoding
- For best results with images, use URLs instead of local files