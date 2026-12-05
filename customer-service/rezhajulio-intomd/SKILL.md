---
name: intomd
version: 1.0.0
description: 使用 into.md 服务获取任何文档 URL 并将其转换为 Markdown。
description_en: "Use the into.md service to get any document URL and convert it to Markdown."
description_ar: "استخدم خدمة into.md للحصول على أي مستند URL وتحويله إلى Markdown."
description_ms: "Gunakan perkhidmatan into.md untuk mendapatkan mana-mana dokumen URL dan menukarnya kepada Markdown."
description_vi: "Sử dụng dịch vụ into.md để lấy bất kỳ tài liệu URL nào và chuyển đổi nó thành Markdown."
metadata: {"clawdbot":{"emoji":"📄","requires":{"bins":["curl"]}}}
---

# intomd

Use `intomd` to fetch clean markdown from a documentation site via into.md.

## Usage

```bash
# Fetch markdown
curl -sL "https://into.md/$1"
```

## Example

```bash
intomd https://zod.dev
```
