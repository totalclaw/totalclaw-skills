---
name: ui-ux-pro-max
description: |
  用于构建精美界面的 UI/UX 设计智能和实施指南。当用户要求 UI 设计、UX 流程、信息架构、视觉风格方向、设计系统/令牌、组件规格、复制/缩微、可访问性或生成/批评/完善前端 UI（HTML/CSS/JS、React、Next.js、Vue、Svelte、Tailwind）时使用。包括以下工作流程：(1) 生成新的 UI 布局和样式，(2) 改进现有的 UI/UX，(3) 生成设计系统令牌和组件指南，以及 (4) 将 UX 建议转化为具体的代码更改。
description_en: "UI/UX design intelligence and implementation guide for building beautiful interfaces. Use when the user asks for UI design, UX flows, information architecture, visual style direction, design systems/tokens, component specs, copy/microcopy, accessibility, or to generate/critique/refine frontend UI (HTML/CSS/JS, React, Next.js, Vue, Svelte, Tailwind). Includes workflows for: (1) generating new UI layouts and styles, (2) improving existing UI/UX, (3) generating design system tokens and component guidelines, and (4) translating UX recommendations into concrete code changes."
description_ar: "دليل ذكاء وتنفيذ لتصميم UI/UX لبناء واجهات أنيقة. استخدمه عندما يطلب المستخدم تصميم UI أو تدفقات UX أو بنية معلومات أو توجيه أسلوب بصري أو نظام تصميم/رموز أو مواصفات مكونات أو نصوص/كتابة مصغرة أو إمكانية وصول أو توليد/نقد/تحسين واجهة أمامية (HTML/CSS/JS، React، Next.js، Vue، Svelte، Tailwind). يشمل سير العمل: (1) توليد تخطيطات وأنماط UI جديدة، (2) تحسين UI/UX موجود، (3) توليد رموز نظام التصميم وأدلة المكونات، (4) تحويل توصيات UX إلى تغييرات برمجية ملموسة."
description_ms: "Panduan kepintaran dan pelaksanaan reka bentuk UI/UX untuk membina antara muka yang menarik. Digunakan apabila pengguna meminta reka bentuk UI, aliran UX, seni bina maklumat, arah gaya visual, sistem reka bentuk/token, spesifikasi komponen, penulisan/teks mikro, kebolehcapaian atau menjana/mengkritik/memperhalus UI bahagian hadapan (HTML/CSS/JS, React, Next.js, Vue, Svelte, Tailwind). Termasuk aliran kerja berikut: (1) menjana susun atur dan gaya UI baharu, (2) menambah baik UI/UX sedia ada, (3) menjana token sistem reka bentuk dan panduan komponen, serta (4) menterjemah cadangan UX kepada perubahan kod konkrit."
description_vi: "Hướng dẫn triển khai và trí tuệ thiết kế UI/UX dùng để xây dựng giao diện tinh tế. Sử dụng khi người dùng yêu cầu thiết kế UI, luồng UX, kiến trúc thông tin, định hướng phong cách thị giác, design system/token, đặc tả component, copy/microcopy, khả năng truy cập hoặc tạo/phê bình/hoàn thiện UI frontend (HTML/CSS/JS, React, Next.js, Vue, Svelte, Tailwind). Bao gồm các quy trình Quy trình sau: (1) tạo bố cục và kiểu dáng UI mới, (2) cải thiện UI/UX hiện có, (3) tạo token design system và hướng dẫn component, và (4) chuyển đề xuất UX thành thay đổi mã cụ thể."

---

Follow these steps to deliver high-quality UI/UX output with minimal back-and-forth.

## 1) Triage
Ask only what you must to avoid wrong work:
- Target platform: web / iOS / Android / desktop
- Stack (if code changes): React/Next/Vue/Svelte, CSS/Tailwind, component library
- Goal and constraints: conversion, speed, brand vibe, accessibility level (WCAG AA?)
- What you have: screenshot, Figma, repo, URL, user journey

If the user says "全部都要" (design + UX + code + design system), treat it as four deliverables and ship in that order.

## 2) Produce Deliverables (pick what fits)
Always be concrete: name components, states, spacing, typography, and interactions.

- **UI concept + layout**: Provide a clear visual direction, grid, typography, color system, key screens/sections.
- **UX flow**: Map the user journey, critical paths, error/empty/loading states, edge cases.
- **Design system**: Tokens (color/typography/spacing/radius/shadow), component rules, accessibility notes.
- **Implementation plan**: Exact file-level edits, component breakdown, and acceptance criteria.

## 3) Use Bundled Assets
This skill bundles data you can cite for inspiration/standards.

- **Design intelligence data**: Read from `skills/ui-ux-pro-max/assets/data/` when you need palettes, patterns, or UI/UX heuristics.
- **Upstream reference**: If you need more phrasing/examples, consult `skills/ui-ux-pro-max/references/upstream-skill-content.md`.

## 4) Optional Script (Design System Generator)
If you need to quickly generate tokens and page-specific overrides, use the bundled script:

```bash
python3 skills/ui-ux-pro-max/scripts/design_system.py --help
```

Prefer running it when the user wants a structured token output (ASCII-friendly).

## Output Standards
- Default to ASCII-only tokens/variables unless the project already uses Unicode.
- Include: spacing scale, type scale, 2-3 font pair options, color tokens, component states.
- Always cover: empty/loading/error, keyboard navigation, focus states, contrast.
