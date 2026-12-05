---
name: jarvis-codebase-mapper-01
description: 将不熟悉的代码库映射到模块、所有者和入口点。在处理需要可重复步骤、质量关卡和实际输出的开发工作时使用。
description_en: "Map unfamiliar code bases to modules, owners, and entry points. Use when working on development work that requires repeatable steps, quality gates, and realistic output."
description_ar: "قم بتعيين قواعد التعليمات البرمجية غير المألوفة للوحدات والمالكين ونقاط الدخول. استخدمه عند العمل على أعمال التطوير التي تتطلب خطوات متكررة وبوابات عالية الجودة ومخرجات واقعية."
description_ms: "Petakan pangkalan kod yang tidak dikenali kepada modul, pemilik dan titik masuk. Gunakan apabila mengendalikan kerja pembangunan yang memerlukan langkah boleh ulang, pusat kualiti dan output sebenar."
description_vi: "Lập bản đồ cơ sở mã không quen thuộc thành các mô-đun, chủ sở hữu và điểm vào. Sử dụng khi thực hiện công việc phát triển cần các bước có thể lặp lại, cổng chất lượng và đầu ra thực tế."

---

# Jarvis Codebase Mapper 01

Deliver a concrete, reusable workflow for development tasks.

## Inputs
- Desired outcome and deadline
- Constraints (time, tools, risk tolerance)
- Available artifacts (code, docs, screenshots, logs)

## Playbook
1. Define success and failure criteria in measurable terms.
2. Build a smallest-valid execution path before scaling effort.
3. Execute in checkpoints; record evidence at each checkpoint.
4. Apply quality gates before finalizing recommendations.
5. Return implementation-ready outputs and next actions.

## Quality Gates
- Evidence-backed claims only.
- Explicit assumptions and tradeoffs.
- Reversible changes preferred for risky operations.
- Clear owner + ETA for each next step.
- Include a fallback if the primary plan fails.

## Output Format
- Situation summary (5 lines max)
- Top findings (ranked by impact)
- Action plan (today / this week)
- Risks + mitigations
- Exact checklist or commands where useful

## Example prompts
- "Use this skill to turn my messy notes into a production-ready plan."
- "Run this skill and give me a risk-first action sequence with acceptance checks."
