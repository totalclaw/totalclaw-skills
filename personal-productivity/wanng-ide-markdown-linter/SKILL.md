---
name: markdown-linter
description: 验证工作区中的 Markdown 文件是否存在损坏的本地链接、丢失的文件引用和基本语法问题。用于维护文档完整性并防止 MEMORY.md 或 SKILL.md 文件中的引用损坏。
description_en: "Verify the Markdown file in Workspace for broken local links, missing file references, and basic syntax issues. Used to maintain document integrity and prevent reference corruption in MEMORY.md or SKILL.md files."
description_ar: "تحقق من الملف Markdown في مساحة العمل بحثًا عن الارتباطات المحلية المعطلة ومراجع الملفات المفقودة ومشكلات بناء الجملة الأساسية. يُستخدم للحفاظ على سلامة المستند ومنع تلف المرجع في ملفات MEMORY.md أو SKILL.md."
description_ms: "Sahkan sama ada fail Markdown dalam Ruang Kerja mengandungi pautan tempatan yang rosak, rujukan fail yang hilang dan masalah sintaks asas. Digunakan untuk mengekalkan integriti dokumen dan mencegah rujukan rosak dalam fail MEMORY.md atau SKILL.md."
description_vi: "Xác minh tệp Markdown trong Không gian làm việc có liên kết cục bộ bị hỏng, tham chiếu tệp bị mất và vấn đề cú pháp cơ bản hay không. Dùng để duy trì tính toàn vẹn tài liệu và ngăn tham chiếu bị hỏng trong tệp MEMORY.md hoặc SKILL.md."

---

# Markdown Linter

A lightweight tool to validate Markdown files in the workspace. It focuses on ensuring internal consistency, particularly broken file links and missing references.

## Capabilities

- **Link Validation**: Checks `[link](path)` references to ensure the target file exists locally.
- **Header Check**: Verifies that headers follow a logical hierarchy (e.g., H1 -> H2).
- **Code Block Check**: Ensures code blocks have language identifiers where appropriate.

## Usage

```javascript
const linter = require('./index');
const results = await linter.scan('.'); // Scans current directory recursively
console.log(JSON.stringify(results, null, 2));
```

## Output Format

```json
{
  "totalFiles": 15,
  "brokenLinks": [
    {
      "file": "docs/README.md",
      "line": 10,
      "link": "./missing-image.png",
      "error": "File not found"
    }
  ],
  "syntaxErrors": []
}
```
