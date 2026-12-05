---
name: action-suggester
description: 从潜在客户摘要或潜在客户列表中生成不具约束力的后续行动建议。当用户询问下一个最佳操作、热门线索的呼叫列表或不自动执行的后续草案计划时使用。推荐链：摘要生成器，然后行动建议，然后主管批准。请勿用于解析、存储或自主操作执行。
description_en: "Generate non-binding follow-up recommendations from a lead summary or lead list. Use when users ask for the next best action, a call list for top leads, or a follow-up draft plan that doesn't happen automatically. Recommendation chain: summary generator, then action recommendation, then supervisor approval. Do not use for parsing, storage or autonomous operation execution."
description_ar: "قم بإنشاء توصيات متابعة غير ملزمة من ملخص العملاء المحتملين أو قائمة العملاء المتوقعين. يُستخدم عندما يطلب المستخدمون الإجراء الأفضل التالي، أو قائمة مكالمات لأهم العملاء المتوقعين، أو مسودة خطة المتابعة التي لا تحدث تلقائيًا. سلسلة التوصيات: مولد الملخص، ثم توصية الإجراء، ثم موافقة المشرف. لا تستخدم للتحليل أو التخزين أو تنفيذ العملية المستقلة."
description_ms: "Jana cadangan tindakan susulan tidak mengikat daripada ringkasan prospek atau senarai prospek. Gunakan apabila pengguna bertanya tindakan terbaik seterusnya, senarai panggilan untuk petunjuk hangat atau pelan draf susulan tanpa pelaksanaan automatik. Rantaian disyorkan: penjana ringkasan, kemudian cadangan tindakan, kemudian kelulusan penyelia. Jangan gunakan untuk penghuraian, penyimpanan atau pelaksanaan tindakan autonomi."
description_vi: "Tạo đề xuất hành động tiếp theo không ràng buộc từ tóm tắt khách hàng tiềm năng hoặc danh sách khách hàng tiềm năng. Dùng khi người dùng hỏi về hành động tốt nhất tiếp theo, danh sách gọi cho khách hàng tiềm năng nóng hoặc kế hoạch theo dõi nháp không tự động thực thi. Chuỗi đề xuất: trình tạo tóm tắt, rồi đề xuất hành động, rồi phê duyệt của giám sát. Không dùng để phân tích, lưu trữ hoặc thực thi hành động tự chủ."

---

# Action Suggester

Produce ranked follow-up suggestions without taking any external action.

## Quick Triggers

- Suggest next actions for today's P1 leads.
- Build a call/email/visit plan from summary.
- Draft follow-up queue for unresolved high-priority leads.

## Recommended Chain

`summary-generator -> action-suggester -> supervisor confirmation`

## Execute Workflow

1. Accept input from Supervisor.
2. Validate input with `references/action-input.schema.json`.
3. Apply deterministic prioritization rules to propose follow-up items.
4. Emit actions with:
   - `action_type` in `call`, `email`, or `visit`
   - `lead_id`
   - `description`
5. Validate output with `references/action-output.schema.json`.
6. Return suggestions for human or Supervisor review only.

## Enforce Boundaries

- Never execute suggested actions.
- Never send messages, emails, or calendar invites.
- Never write to database or stateful systems.
- Never parse raw chat exports.
- Never approve its own output for execution.

## Handle Errors

1. Return an empty action list when evidence is insufficient.
2. Reject inputs that fail schema validation.
3. Surface deterministic rule conflicts in plain text diagnostics.
