---
name: presale-regulation-auditor
description: 审核法规的新鲜度并更新策略驱动的控制，无需硬编码。在检查销售/流程法规是否过时、与操作不一致或需要配置级更新时使用。
description_en: "Review regulations for freshness and update policy-driven controls without hardcoding. Use when checking whether sales/process regulations are out of date, inconsistent with operations, or require configuration-level updates."
description_ar: "قم بمراجعة اللوائح الخاصة بالحداثة وتحديث عناصر التحكم المستندة إلى السياسة دون الحاجة إلى ترميز ثابت. يُستخدم عند التحقق مما إذا كانت لوائح المبيعات/العمليات قديمة أو غير متوافقة مع العمليات أو تتطلب تحديثات على مستوى التكوين."
description_ms: "Semak kesegaran peraturan dan kemas kini kawalan dipacu dasar tanpa pengekodan keras. Gunakan apabila memeriksa sama ada peraturan jualan/proses sudah lapuk, tidak selaras dengan operasi atau memerlukan kemas kini peringkat konfigurasi."
description_vi: "Đánh giá độ mới của quy định và cập nhật kiểm soát do chính sách dẫn dắt mà không cần mã hóa cứng. Dùng khi kiểm tra quy định bán hàng/quy trình đã lỗi thời, không nhất quán với vận hành hoặc cần cập nhật ở cấp cấu hình."

---

Audit regulations as a repeatable config-driven workflow.

## Execute
1. Collect current regulation sources and version dates.
2. Compare each rule against active operational behavior and incidents.
3. Detect stale, conflicting, or non-executable rules.
4. Translate approved changes into config proposals (`policy_checks`, `fact_resolution`, routing impacts).
5. Produce a change report with risk class and rollout recommendation.

## Required output
- Staleness matrix (rule -> status -> evidence).
- Proposed config diffs.
- Backward-compatibility notes.

## Reference
Use `references/regulation-check-workflow.md` for step-by-step audit structure.

---

## 中文说明

将法规审核作为一个可重复的、配置驱动的工作流。

## 执行
1. 收集当前的法规来源和版本日期。
2. 将每条规则与当前的运营行为和事件进行对比。
3. 检测过时、冲突或无法执行的规则。
4. 将获批的变更转化为配置提案（`policy_checks`、`fact_resolution`、路由影响）。
5. 生成一份包含风险等级和上线建议的变更报告。

## 必需输出
- 过时矩阵（规则 -> 状态 -> 证据）。
- 提议的配置差异。
- 向后兼容性说明。

## 参考
使用 `references/regulation-check-workflow.md` 获取逐步审核结构。