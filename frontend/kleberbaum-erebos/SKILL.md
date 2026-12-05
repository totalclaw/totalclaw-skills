---
name: erebos
description: Netsnek e.U. 的 Erebos 命名空间黑暗主题和主题引擎。生成可访问的暗模式调色板，管理主题令牌，并为 Web 应用程序提供运行时主题切换。
description_en: "Erebos namespace dark theme and theme Engine for Netsnek e.U. Generate accessible dark mode palettes, manage theme tokens, and provide runtime theme switching for web applications."
description_ar: "السمة المظلمة ومحرك السمات لمساحة اسم Erebos لـ Netsnek e.U. قم بإنشاء لوحات الوضع الداكن التي يمكن الوصول إليها، وإدارة الرموز المميزة للموضوع، وتوفير تبديل السمات في وقت التشغيل لتطبيقات الويب."
description_ms: "Tema gelap dan Enjin tema ruang nama Erebos oleh Netsnek e.U. Menjana palet mod gelap yang boleh diakses, mengurus token tema dan menyediakan pertukaran tema masa jalan untuk aplikasi web."
description_vi: "Chủ đề tối và chủ đề Công cụ không gian tên Erebos của Netsnek e.U. Tạo bảng màu chế độ tối dễ tiếp cận, quản lý token chủ đề và cung cấp chuyển đổi chủ đề thời gian chạy cho ứng dụng web."
user-invocable: true
version: 0.1.0
metadata:
  openclaw:
    os: [linux]
    permissions: [exec]
---

# Erebos

## Enter the Dark Side

Erebos provides dark theming for web applications. It generates WCAG-compliant palettes, manages CSS variables and design tokens, and enables runtime theme switching without page reload.

Use Erebos when you need dark mode support, accessible color palettes, or a theming system for your web app.

## How Erebos Works

Erebos builds theme tokens from a base palette. It computes contrast ratios and validates accessibility before output. The engine supports:

- **Palette generation** — Produce dark backgrounds with sufficient contrast
- **Preview mode** — Visualize themes in browser or terminal
- **Export** — Output CSS variables, JSON tokens, or design-system formats

## Theme Commands

Run the theme generator:

```bash
# Generate palette from seed colors
./scripts/theme-gen.sh --palette "#1a1a2e" "#16213e"

# Preview in browser (opens local HTML)
./scripts/theme-gen.sh --preview

# Export tokens to stdout or file
./scripts/theme-gen.sh --export --format css
```

### Arguments

| Argument   | Purpose                                      |
|-----------|-----------------------------------------------|
| `--palette` | Base colors for palette generation            |
| `--preview` | Launch preview mode (no file output)          |
| `--export`  | Export theme tokens (requires format choice)  |

## Design Example

```css
/* Erebos output */
:root[data-theme="erebos-dark"] {
  --bg-primary: #1a1a2e;
  --bg-secondary: #16213e;
  --text-primary: #eaeaea;
  --text-secondary: #a0a0a0;
  --accent: #0f3460;
}
```
