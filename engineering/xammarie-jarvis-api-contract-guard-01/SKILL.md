---
name: jarvis-api-contract-guard-01
description: 设计并验证 API 合约以实现向后兼容性。在处理需要可重复步骤、质量关卡和实际输出的开发工作时使用。
description_en: "Design and verify the API contract for backward compatibility. Use when working on development work that requires repeatable steps, quality gates, and realistic output."
description_ar: "قم بتصميم عقد API والتحقق منه من أجل التوافق مع الإصدارات السابقة. استخدمه عند العمل على أعمال التطوير التي تتطلب خطوات متكررة وبوابات عالية الجودة ومخرجات واقعية."
description_ms: "Reka bentuk dan sahkan kontrak API untuk keserasian ke belakang. Gunakan semasa kerja pembangunan yang memerlukan langkah boleh ulang, gerbang kualiti dan output sebenar."
description_vi: "Thiết kế và xác minh hợp đồng API để đảm bảo tương thích ngược. Sử dụng khi xử lý công việc phát triển cần các bước có thể lặp lại, cổng chất lượng và đầu ra thực tế."

---

# Jarvis Api Contract Guard 01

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

# Jarvis Api Contract Guard 01

为开发任务交付一个具体、可复用的工作流程。

## 输入

- 期望的结果和截止日期
- 约束条件（时间、工具、风险容忍度）
- 可用产物（代码、文档、截图、日志）

## 操作手册

1. 用可衡量的方式定义成功和失败标准。
2. 在扩大投入之前先构建一条最小可行的执行路径。
3. 按检查点执行；在每个检查点记录证据。
4. 在最终确定建议之前应用质量关卡。
5. 返回可直接用于实施的输出和后续行动。

## 质量关卡

- 仅限有证据支撑的论断。
- 明确的假设和权衡。
- 对有风险的操作优先选择可逆的变更。
- 每个后续步骤都有明确的负责人 + 预计完成时间。
- 如果主计划失败，包含一个后备方案。

## 输出格式

- 情况摘要（最多 5 行）
- 主要发现（按影响排序）
- 行动计划（今天 / 本周）
- 风险 + 缓解措施
- 在有用之处提供精确的检查清单或命令

## 示例提示词

- "Use this skill to turn my messy notes into a production-ready plan."
- "Run this skill and give me a risk-first action sequence with acceptance checks."
