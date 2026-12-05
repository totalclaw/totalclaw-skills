---
name: deslop
description: 通过检查差异、删除不一致的防御噪音以及保留行为和本地风格，从分支中删除 AI 风格的代码溢出。
description_en: "Remove AI-style code spills from branches by checking for differences, removing inconsistent defense noise, and preserving behavior and local style."
description_ar: "قم بإزالة تسرب التعليمات البرمجية بنمط الذكاء الاصطناعي من الفروع عن طريق التحقق من الاختلافات وإزالة ضوضاء الدفاع غير المتسقة والحفاظ على السلوك والنمط المحلي."
description_ms: "Buang limpahan kod gaya AI daripada cawangan dengan menyemak perbezaan, membuang bunyi pertahanan yang tidak konsisten dan mengekalkan tingkah laku serta gaya tempatan."
description_vi: "Loại bỏ mã thừa kiểu AI khỏi nhánh bằng cách kiểm tra khác biệt, xóa nhiễu phòng thủ không nhất quán và giữ nguyên hành vi cùng phong cách cục bộ."
allowed-tools: [Bash]
---

## When to use this skill

Use when asked to:
- "remove AI slop"
- "clean up generated code style"
- "review branch diff for weird comments/defensive checks/casts"

## Workflow

1. Set comparison base (default `main`) and inspect `git diff <base>...HEAD`.
2. Build a candidate list using `rg` over added lines (comments, catches, casts, lint ignores, placeholders, debug leftovers).
3. Review each candidate in full file context and compare with nearby local patterns.
4. Remove only inconsistent slop; keep behavior and domain-valid guards.
5. Re-run project checks (`bun check`, `bun typecheck`) and fix regressions.
6. Report exact files changed and what slop was removed vs intentionally kept.

## Slop checklist

Read and apply: [`references/slop-heuristics.md`](references/slop-heuristics.md)

## Guardrails

- Do not remove protections at trust boundaries (user input, auth, network, db, file I/O).
- Do not replace real typing with weaker typing.
- Prefer minimal edits over broad rewrites.
- Keep project conventions (hooks/query style, component patterns, naming).
