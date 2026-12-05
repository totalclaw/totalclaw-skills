---
name: jarvis-test-gap-finder-01
description: 按故障模式和业务影响查找缺失的测试。在处理需要可重复步骤、质量关卡和实际输出的开发工作时使用。
description_en: "Find missing tests by failure mode and business impact. Use when working on development work that requires repeatable steps, quality gates, and realistic output."
description_ar: "ابحث عن الاختبارات المفقودة حسب وضع الفشل وتأثير الأعمال. استخدمه عند العمل على أعمال التطوير التي تتطلب خطوات متكررة وبوابات عالية الجودة ومخرجات واقعية."
description_ms: "Cari ujian yang hilang ikut mod kegagalan dan kesan perniagaan. Guna semasa kerja pembangunan yang perlukan langkah boleh ulang, pusat kualiti dan output sebenar."
description_vi: "Tìm các bài kiểm thử còn thiếu theo chế độ lỗi và ảnh hưởng nghiệp vụ. Dùng khi thực hiện công việc phát triển cần các bước có thể lặp lại, cổng chất lượng và đầu ra thực tế."

---

# Jarvis Test Gap Finder 01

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
