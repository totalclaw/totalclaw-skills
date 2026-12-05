---
name: jarvis-ci-flake-hunter-01
description: 通过确定性隔离跟踪和减少片状测试。在处理需要可重复步骤、质量关卡和实际输出的开发工作时使用。
description_en: "Track and reduce flaky testing with deterministic isolation. Use when working on development work that requires repeatable steps, quality gates, and realistic output."
description_ar: "تتبع وتقليل الاختبارات غير المستقرة من خلال العزلة الحتمية. استخدمه عند العمل على أعمال التطوير التي تتطلب خطوات متكررة وبوابات عالية الجودة ومخرجات واقعية."
description_ms: "Jejak pengasingan deterministik dan kurangkan ujian tidak stabil. Gunakan semasa kerja pembangunan yang memerlukan langkah boleh ulang, pusat kualiti dan output sebenar."
description_vi: "Theo dõi và giảm kiểm thử không ổn định thông qua cách ly xác định. Sử dụng khi xử lý công việc phát triển cần các bước có thể lặp lại, cổng chất lượng và đầu ra thực tế."

---

# Jarvis Ci Flake Hunter 01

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

---

## 中文说明

# Jarvis Ci Flake Hunter 01

为开发任务提供一套具体、可复用的工作流。

## 输入
- 期望的结果与截止时间
- 约束条件（时间、工具、风险承受度）
- 可用的素材（代码、文档、截图、日志）

## 行动手册
1. 用可衡量的方式定义成功与失败标准。
2. 在扩大投入之前，先构建一条最小可行的执行路径。
3. 分检查点执行；在每个检查点记录证据。
4. 在最终确定建议之前应用质量关卡。
5. 交付可直接落地的产出和后续行动。

## 质量关卡
- 仅采纳有证据支撑的论断。
- 明确说明假设与权衡。
- 对有风险的操作，优先选择可逆的变更。
- 为每个后续步骤明确负责人 + 预计完成时间。
- 如果主方案失败，提供一个备选方案。

## 输出格式
- 情况摘要（最多 5 行）
- 主要发现（按影响排序）
- 行动计划（今天 / 本周）
- 风险 + 缓解措施
- 在有用之处给出确切的清单或命令

## 示例提示
- "Use this skill to turn my messy notes into a production-ready plan."
- "Run this skill and give me a risk-first action sequence with acceptance checks."
