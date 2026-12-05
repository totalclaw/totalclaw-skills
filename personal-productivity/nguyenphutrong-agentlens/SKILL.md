---
name: agentlens
description: 使用 agentlens 分层文档导航和理解代码库。在探索新项目、查找模块、在大文件中定位符号、查找 TODO/警告或理解代码结构时使用。
description_en: "Use agentlens hierarchical documentation to navigate and understand the code base. Use when exploring new projects, finding modules, locating symbols in large files, finding TODOs/warnings, or understanding code structure."
description_ar: "استخدم الوثائق الهرمية لـ agentlens للتنقل وفهم قاعدة التعليمات البرمجية. يُستخدم عند استكشاف مشاريع جديدة، أو العثور على وحدات نمطية، أو تحديد موقع الرموز في ملفات كبيرة، أو العثور على المهام/التحذيرات، أو فهم بنية التعليمات البرمجية."
description_ms: "Navigasi dokumentasi berlapis dan fahami pangkalan kod menggunakan agentlens. Gunakan apabila meneroka projek baharu, mencari modul, mencari simbol dalam fail besar, mencari TODO/amaran atau memahami struktur kod."
description_vi: "Dùng agentlens để điều hướng tài liệu phân tầng và hiểu cơ sở mã. Dùng khi khám phá dự án mới, tìm mô-đun, định vị ký hiệu trong tệp lớn, tìm TODO/cảnh báo hoặc hiểu cấu trúc mã."
metadata:
  short-description: Codebase navigation with agentlens
  author: agentlens
  version: "1.0"
---

# AgentLens - Codebase Navigation

## Before Working on Any Codebase
Always start by reading `.agentlens/INDEX.md` for the project map.

## Navigation Hierarchy

| Level | File | Purpose |
|-------|------|---------|
| L0 | `INDEX.md` | Project overview, all modules listed |
| L1 | `modules/{slug}/MODULE.md` | Module details, file list |
| L1 | `modules/{slug}/outline.md` | Symbols in large files |
| L1 | `modules/{slug}/memory.md` | TODOs, warnings, business rules |
| L1 | `modules/{slug}/imports.md` | File dependencies |
| L2 | `files/{slug}.md` | Deep docs for complex files |

## Navigation Flow

```
INDEX.md → Find module → MODULE.md → outline.md/memory.md → Source file
```

## When To Read What

| You Need | Read This |
|----------|-----------|
| Project overview | `.agentlens/INDEX.md` |
| Find a module | INDEX.md, search module name |
| Understand a module | `modules/{slug}/MODULE.md` |
| Find function/class in large file | `modules/{slug}/outline.md` |
| Find TODOs, warnings, rules | `modules/{slug}/memory.md` |
| Understand file dependencies | `modules/{slug}/imports.md` |

## Best Practices

1. **Don't read source files directly** for large codebases - use outline.md first
2. **Check memory.md before modifying** code to see warnings and TODOs
3. **Use outline.md to locate symbols**, then read only the needed source sections
4. **Regenerate docs** with `agentlens` command if they seem stale

For detailed navigation patterns, see [references/navigation.md](references/navigation.md)
For structure explanation, see [references/structure.md](references/structure.md)
