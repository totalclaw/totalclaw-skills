---
name: jarvis-migration-risk-radar-01
description: 评估迁移风险并设计分阶段部署。在处理需要可重复步骤、质量关卡和实际输出的开发工作时使用。
description_en: "Assess migration risks and design a phased deployment. Use when working on development work that requires repeatable steps, quality gates, and realistic output."
description_ar: "تقييم مخاطر الترحيل وتصميم النشر المرحلي. استخدمه عند العمل على أعمال التطوير التي تتطلب خطوات متكررة وبوابات عالية الجودة ومخرجات واقعية."
description_ms: "Nilai risiko migrasi dan reka penggunaan berperingkat. Gunakan semasa kerja pembangunan yang memerlukan langkah boleh ulang, pusat kawalan kualiti dan output sebenar."
description_vi: "Đánh giá rủi ro di chuyển và thiết kế triển khai theo giai đoạn. Dùng khi xử lý công việc phát triển cần các bước lặp lại được, cổng chất lượng và đầu ra thực tế."

---

# Jarvis Migration Risk Radar 01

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
