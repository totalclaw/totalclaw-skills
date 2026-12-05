---
name: presale-one-pass-orchestrator
description: 使用预检门、逐步计划执行和严格的 QA 缺陷循环来运行或监督一次性 Codex 实施。在一次受控运行中端到端执行已批准的预售计划时使用。
description_en: "Run or oversee one-off Codex implementations using preflight gates, step-by-step plan execution, and rigorous QA defect loops. Used when executing an approved presale plan end-to-end in one controlled run."
description_ar: "قم بتشغيل أو الإشراف على عمليات تنفيذ Codex لمرة واحدة باستخدام بوابات الاختبار المبدئي، وتنفيذ الخطة خطوة بخطوة، وحلقات عيوب ضمان الجودة الصارمة. يُستخدم عند تنفيذ خطة ما قبل البيع المعتمدة من البداية إلى النهاية في عملية تشغيل واحدة يتم التحكم فيها."
description_ms: "Jalankan atau selia pelaksanaan Codex sekali sahaja menggunakan gerbang pra-semak, pelaksanaan pelan langkah demi langkah dan gelung kecacatan QA yang ketat. Gunakan semasa melaksanakan pelan pra-jualan yang diluluskan dari hujung ke hujung dalam satu larian terkawal."
description_vi: "Chạy hoặc giám sát triển khai Codex một lần bằng cổng kiểm tra trước, thực thi kế hoạch từng bước và vòng lặp lỗi QA nghiêm ngặt. Dùng khi thực thi kế hoạch bán trước đã được phê duyệt từ đầu đến cuối trong một lần chạy có kiểm soát."

---

Run one-pass only after readiness is explicitly approved.

## Preflight
1. Validate all mandatory docs/configs from `project-context`.
2. Validate readiness checklist decision = YES.
3. Validate no open review comments.
4. Stop immediately on any failed gate.

## Execution protocol
1. Follow plan steps in order.
2. After each step, update plan `verification matrix` and `mid-summary`.
3. Keep scope locked; reject out-of-scope additions.

## QA defect loop (mandatory)
Apply process from `references/qa-defect-loop.md`.

## Completion
1. Ensure final summaries exist in all plan files.
2. Produce changed files + reproducible check commands.
3. List risks/debts and open questions.