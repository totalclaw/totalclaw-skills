---
name: close-loop
description: 会议结束工作流程，用于交付变更、巩固记忆、应用自我改进以及通过安全门准备可发布的输出。
description_en: "The meeting concludes the Workflow process for delivering changes, solidifying Memory, applying self-improvements, and preparing releasable output through the safety gate."
description_ar: "يختتم الاجتماع عملية سير العمل لتقديم التغييرات، وترسيخ الذاكرة، وتطبيق التحسينات الذاتية، وإعداد المخرجات القابلة للنشر من خلال بوابة الأمان."
description_ms: "Aliran kerja tamat mesyuarat, digunakan untuk penghantaran perubahan, pengukuhan memori, aplikasi penambahbaikan kendiri serta penyediaan output boleh terbit melalui gerbang keselamatan."
description_vi: "Quy trình kết thúc cuộc họp Quy trình, dùng để bàn giao thay đổi, củng cố Bộ nhớ, áp dụng tự cải thiện và chuẩn bị đầu ra có thể phát hành qua cổng an toàn."
license: MIT
metadata:
  version: 2.1.1
  category: session-memory
---

# Close Loop

Use this skill when the user says "wrap up", "close session", "end session", "close out this task", or invokes `/wrap-up`.

Run four phases in order and return one consolidated inline report.

## Modular structure

This skill is split into components for maintainability:

1. `components/01-design-principles.md`
2. `components/02-phase-1-ship-state.md`
3. `components/03-phase-2-memory.md`
4. `components/04-phase-3-4-and-output.md`

Follow these components in order.

## Quick run order

1. Apply execution policy and action gates (`01-design-principles.md`)
2. Execute Ship State (`02-phase-1-ship-state.md`)
3. Consolidate Memory (`03-phase-2-memory.md`)
4. Run improvements + publish queue + output contract (`04-phase-3-4-and-output.md`)

## Required output

Return:
- Artifact A: human-readable report sections exactly as defined in component 04
- Artifact B: machine-readable JSON block exactly as defined in component 04

## Resources

- `references/memory-frameworks.md`
- `assets/templates/wrap-report-template.md`

---

## 中文说明

# Close Loop

当用户说 "wrap up"、"close session"、"end session"、"close out this task" 或调用 `/wrap-up` 时使用本技能。

按顺序运行四个阶段，并返回一份合并的行内报告。

## 模块化结构

为便于维护，本技能被拆分为多个组件：

1. `components/01-design-principles.md`
2. `components/02-phase-1-ship-state.md`
3. `components/03-phase-2-memory.md`
4. `components/04-phase-3-4-and-output.md`

请按顺序遵循这些组件。

## 快速运行顺序

1. 应用执行策略和操作门（`01-design-principles.md`）
2. 执行 Ship State（`02-phase-1-ship-state.md`）
3. 巩固记忆（`03-phase-2-memory.md`）
4. 运行改进 + 发布队列 + 输出契约（`04-phase-3-4-and-output.md`）

## 必需输出

返回：
- Artifact A：完全按组件 04 中定义的人类可读报告章节
- Artifact B：完全按组件 04 中定义的机器可读 JSON 块

## 资源

- `references/memory-frameworks.md`
- `assets/templates/wrap-report-template.md`
