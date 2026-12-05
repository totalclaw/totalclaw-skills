---
name: jarvis-persona-style-calibrator-01
description: 根据声音、界限和受众背景来校准助理的个性。在处理需要可重复步骤、质量关卡和实际输出的个性化工作时使用。
description_en: "Calibrate your assistant’s personality based on voice, boundaries, and audience context. Use when working on personalized work that requires repeatable steps, quality levels, and real output."
description_ar: "قم بمعايرة شخصية مساعدك بناءً على الصوت والحدود وسياق الجمهور. يُستخدم عند العمل على عمل مخصص يتطلب خطوات متكررة ومستويات جودة ومخرجات حقيقية."
description_ms: "Kalibrasi personaliti pembantu berdasarkan suara, batasan dan latar belakang audiens. Digunakan semasa mengendalikan kerja peribadi yang memerlukan langkah boleh ulang, pusat kawalan kualiti dan output sebenar."
description_vi: "Hiệu chỉnh tính cách của trợ lý dựa trên giọng điệu, ranh giới và bối cảnh khán giả. Sử dụng khi xử lý công việc cá nhân hóa cần các bước có thể lặp lại, cổng chất lượng và đầu ra thực tế."

---

# Jarvis Persona Style Calibrator 01

Deliver a concrete, reusable workflow for personality tasks.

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
