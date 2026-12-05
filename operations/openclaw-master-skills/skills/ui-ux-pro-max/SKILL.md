---
name: ui-ux-pro-max
description: UI/UX design intelligence and implementation guidance for building polished interfaces. Use when the user asks for UI design, UX flows, information architecture, visual style direction, design systems/tokens, component specs, copy/microcopy, accessibility, or to generate/critique/refine frontend UI (HTML/CSS/JS, React, Next.js, Vue, Svelte, Tailwind). Includes workflows for (1) generating new UI layouts and styling, (2) improving existing UI/UX, (3) producing design-system tokens and component guidelines, and (4) turning UX recommendations into concrete code changes.
description_zh: "UI/UX 设计智能与实现指导，用于构建精致的界面。当用户要求 UI 设计、UX 流程、信息架构、视觉风格方向、设计系统/令牌、组件规范、文案/微文案、无障碍，或生成/评审/优化前端 UI（HTML/CSS/JS、React、Next.js、Vue、Svelte、Tailwind）时使用。包含以下工作流：(1) 生成新的 UI 布局和样式，(2) 改进现有 UI/UX，(3) 产出设计系统令牌和组件指南，(4) 将 UX 建议转化为具体代码改动。"
description_ar: "ذكاء تصميم UI/UX وإرشادات تنفيذ لبناء واجهات مصقولة. يُستخدم عندما يطلب المستخدم تصميم واجهة أو تدفقات UX أو هندسة معلومات أو توجيه أسلوب بصري أو أنظمة/رموز تصميم أو مواصفات مكونات أو نصوص/نصوص دقيقة أو إتاحة، أو لتوليد/نقد/تحسين واجهة أمامية (HTML/CSS/JS، React، Next.js، Vue، Svelte، Tailwind). يشمل سير عمل لـ (1) توليد تخطيطات وأنماط واجهة جديدة، (2) تحسين واجهة/تجربة موجودة، (3) إنتاج رموز نظام تصميم وإرشادات مكونات، (4) تحويل توصيات UX إلى تغييرات شيفرة ملموسة."
description_ms: "Kecerdasan reka bentuk UI/UX dan panduan pelaksanaan untuk membina antara muka yang kemas. Gunakan apabila pengguna meminta reka bentuk UI, aliran UX, seni bina maklumat, arah gaya visual, sistem/token reka bentuk, spesifikasi komponen, teks/mikroteks, kebolehcapaian, atau untuk menjana/mengkritik/memperhalus UI bahagian hadapan (HTML/CSS/JS, React, Next.js, Vue, Svelte, Tailwind). Termasuk aliran kerja untuk (1) menjana susun atur dan gaya UI baharu, (2) menambah baik UI/UX sedia ada, (3) menghasilkan token sistem reka bentuk dan garis panduan komponen, dan (4) menukar cadangan UX kepada perubahan kod konkrit."
description_vi: "Trí tuệ thiết kế UI/UX và hướng dẫn triển khai để xây dựng giao diện chỉn chu. Dùng khi người dùng yêu cầu thiết kế UI, luồng UX, kiến trúc thông tin, định hướng phong cách thị giác, hệ thống thiết kế/token, đặc tả component, copy/microcopy, khả năng tiếp cận hoặc tạo/phê bình/tinh chỉnh UI frontend (HTML/CSS/JS, React, Next.js, Vue, Svelte, Tailwind). Gồm quy trình (1) tạo bố cục và kiểu dáng UI mới, (2) cải thiện UI/UX hiện có, (3) tạo token hệ thống thiết kế và hướng dẫn component, (4) biến khuyến nghị UX thành thay đổi mã cụ thể."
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
