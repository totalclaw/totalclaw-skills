---
name: jarvis-db-query-doctor-01
description: Diagnose slow SQL and rewrite queries for safer performance. Use when handling development work that needs repeatable steps, quality gates, and practical outputs.
description_zh: "诊断慢 SQL 并重写查询以提升性能安全性。适用于需要可重复步骤、质量关卡和实用产出的开发工作。"
description_ar: "تشخيص استعلامات SQL البطيئة وإعادة كتابتها لتحقيق أداء أكثر أمانًا. استخدمها عند التعامل مع أعمال تطوير تتطلب خطوات قابلة للتكرار وبوابات جودة ومخرجات عملية."
description_ms: "Diagnosis SQL perlahan dan tulis semula pertanyaan untuk prestasi yang lebih selamat. Gunakan apabila mengendalikan kerja pembangunan yang memerlukan langkah boleh ulang, gerbang kualiti dan output praktikal."
description_vi: "Chẩn đoán SQL chậm và viết lại truy vấn để có hiệu năng an toàn hơn. Dùng khi xử lý công việc phát triển cần các bước lặp lại được, cổng chất lượng và đầu ra thực tế."
---

# Jarvis Db Query Doctor 01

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
