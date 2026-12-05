---
name: jarvis-refactor-planner-01
description: Plan low-risk refactors with seams, tests, and rollback points. Use when handling development work that needs repeatable steps, quality gates, and practical outputs.
description_zh: "规划低风险重构，包含接缝、测试和回滚点。适用于需要可重复步骤、质量关卡和实用产出的开发工作。"
description_ar: "تخطيط عمليات إعادة هيكلة منخفضة المخاطر مع نقاط فصل واختبارات ونقاط تراجع. استخدمها عند التعامل مع أعمال تطوير تتطلب خطوات قابلة للتكرار وبوابات جودة ومخرجات عملية."
description_ms: "Rancang pemfaktoran semula berisiko rendah dengan titik sambungan, ujian dan titik gulung balik. Gunakan apabila mengendalikan kerja pembangunan yang memerlukan langkah boleh ulang, gerbang kualiti dan output praktikal."
description_vi: "Lập kế hoạch tái cấu trúc rủi ro thấp với điểm tách, kiểm thử và điểm khôi phục. Dùng khi xử lý công việc phát triển cần các bước lặp lại được, cổng chất lượng và đầu ra thực tế."
---

# Jarvis Refactor Planner 01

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
