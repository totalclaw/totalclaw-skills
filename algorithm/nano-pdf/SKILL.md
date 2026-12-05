---
name: nano-pdf
description: 使用 nano-pdf CLI 使用自然语言指令编辑 PDF。
description_en: "Use nano-pdf CLI to edit PDFs using natural language commands."
description_ar: "استخدم nano-pdf CLI لتحرير ملفات PDF باستخدام أوامر اللغة الطبيعية."
description_ms: "Gunakan nano-pdf CLI untuk mengedit PDF menggunakan arahan bahasa semula jadi."
description_vi: "Sử dụng nano-pdf CLI để chỉnh sửa PDF bằng hướng dẫn ngôn ngữ tự nhiên."
homepage: https://pypi.org/project/nano-pdf/
metadata: {"clawdbot":{"emoji":"📄","requires":{"bins":["nano-pdf"]},"install":[{"id":"uv","kind":"uv","package":"nano-pdf","bins":["nano-pdf"],"label":"Install nano-pdf (uv)"}]}}
---

# nano-pdf

Use `nano-pdf` to apply edits to a specific page in a PDF using a natural-language instruction.

## Quick start

```bash
nano-pdf edit deck.pdf 1 "Change the title to 'Q3 Results' and fix the typo in the subtitle"
```

Notes:
- Page numbers are 0-based or 1-based depending on the tool’s version/config; if the result looks off by one, retry with the other.
- Always sanity-check the output PDF before sending it out.

---

## 中文说明

# nano-pdf

使用 `nano-pdf`，通过自然语言指令对 PDF 中的指定页面进行编辑。

## 快速开始

```bash
nano-pdf edit deck.pdf 1 "Change the title to 'Q3 Results' and fix the typo in the subtitle"
```

注意事项：
- 页码是从 0 开始还是从 1 开始，取决于工具的版本/配置；如果结果看起来差了一页，请改用另一种方式重试。
- 在发送之前，请务必对输出的 PDF 做一次合理性检查。
