---
name: markdown-validator
description: 验证 Markdown 文件是否存在损坏的本地链接。
description_en: "Verify the Markdown file for broken local links."
description_ar: "تحقق من الملف Markdown بحثًا عن الروابط المحلية المعطلة."
description_ms: "Sahkan sama ada fail Markdown mengandungi pautan tempatan yang rosak."
description_vi: "Xác minh tệp Markdown có liên kết cục bộ bị hỏng hay không."

---

# Markdown Validator

Validates Markdown files for broken local links. Use this skill to check internal documentation consistency.

## Usage

```bash
# Validate current directory
openclaw exec node skills/markdown-validator/index.js .

# Validate specific file
openclaw exec node skills/markdown-validator/index.js README.md
```

## Features

- Scans recursively
- Checks relative links
- Ignores external URLs (http/https)
- Ignores anchors within the same file (#anchor)
- Outputs JSON report of broken links with line numbers

## Example Output

```json
[
  {
    "file": "/path/to/README.md",
    "valid": false,
    "brokenLinks": [
      {
        "text": "Link Text",
        "url": "./broken-link.md",
        "line": 10
      }
    ]
  }
]
```
