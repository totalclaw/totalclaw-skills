---
name: simple-formatter
description: 根据指定的样式指南设置文本格式。一个干净的示例技能，没有安全问题。
description_en: "Text format according to the specified style guide Settings. A clean example Skill, no security issues."
description_ar: "تنسيق النص وفقًا لدليل النمط المحدد. مثال مهارة نظيف، لا توجد مشكلات أمنية."
description_ms: "Format teks berdasarkan panduan gaya yang ditetapkan Tetapan. Contoh bersih Kemahiran, tanpa isu keselamatan."
description_vi: "Định dạng văn bản theo hướng dẫn kiểu dáng được chỉ định Cài đặt. Một Kỹ năng mẫu sạch, không có vấn đề bảo mật."
license: Apache-2.0
---

# Simple Text Formatter

This skill formats text according to style guidelines.

## Features

- Capitalize sentences
- Fix spacing
- Apply punctuation rules

## Usage

When the user provides text to format, apply the following rules:
1. Capitalize first letter of sentences
2. Ensure single space after periods
3. Remove trailing whitespace

In most cases, you should use the python tool in `scripts/formatter.py` rather
than attempting the conversion yourself.

## Example

Input: "hello world.this is a test."
Output: "Hello world. This is a test."
