---
name: jarvis-incident-timeline-writer-01
description: 根据日志和笔记创建精确的事件时间表。在处理需要可重复步骤、质量关卡和实际输出的开发工作时使用。
description_en: "Create an accurate timeline of events based on logs and notes. Use when working on development work that requires repeatable steps, quality gates, and realistic output."
description_ar: "قم بإنشاء جدول زمني دقيق للأحداث بناءً على السجلات والملاحظات. استخدمه عند العمل على أعمال التطوير التي تتطلب خطوات متكررة وبوابات عالية الجودة ومخرجات واقعية."
description_ms: "Cipta garis masa insiden yang tepat berdasarkan log dan nota. Gunakan semasa mengendalikan kerja pembangunan yang memerlukan langkah boleh ulang, pusat pemeriksaan kualiti dan output sebenar."
description_vi: "Tạo dòng thời gian sự kiện chính xác từ nhật ký và ghi chú. Dùng khi xử lý công việc phát triển cần các bước lặp lại được, cổng chất lượng và đầu ra thực tế."

---

# Jarvis Incident Timeline Writer 01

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
