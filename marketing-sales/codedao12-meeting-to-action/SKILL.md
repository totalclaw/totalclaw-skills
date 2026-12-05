---
name: meeting-to-action
description: 将会议记录或记录转换为清晰的摘要、决策和行动项目，并注明所有者和截止日期。当用户要求将会议录音、文字记录或笔记转变为后续计划时使用。
description_en: "Convert meeting notes or transcripts into clear summaries, decisions and action items with owners and deadlines. Used when users request that meeting recordings, transcripts, or notes be turned into follow-up plans."
description_ar: "قم بتحويل ملاحظات الاجتماع أو النصوص إلى ملخصات وقرارات وعناصر عمل واضحة مع المالكين والمواعيد النهائية. يتم استخدامه عندما يطلب المستخدمون تحويل تسجيلات الاجتماع أو النصوص أو الملاحظات إلى خطط متابعة."
description_ms: "Tukar minit mesyuarat atau rakaman kepada ringkasan, keputusan dan item tindakan yang jelas dengan pemilik dan tarikh akhir. Gunakan apabila pengguna meminta rakaman mesyuarat, transkrip atau nota ditukar kepada pelan susulan."
description_vi: "Chuyển bản ghi hoặc biên bản cuộc họp thành tóm tắt rõ ràng, quyết định và mục hành động, kèm chủ sở hữu và thời hạn. Dùng khi người dùng yêu cầu chuyển bản ghi âm, bản ghi văn bản hoặc ghi chú cuộc họp thành kế hoạch tiếp theo."

---

# Meeting to Action

## Goal
Transform meeting content into an actionable follow-up package with clear ownership and deadlines.

## Best fit
- Use when the user provides a transcript or detailed notes.
- Use when the user needs action items, decisions, and next steps.
- Use when a concise recap email or message is required.

## Not fit
- Avoid when the user wants tasks or calendar invites created automatically.
- Avoid when the transcript is missing and cannot be summarized reliably.
- Avoid when sensitive content should not be shared.

## Quick orientation
- `references/overview.md` for workflow and quality bar.
- `references/auth.md` for access and token handling.
- `references/endpoints.md` for optional integrations and templates.
- `references/webhooks.md` for async event handling.
- `references/ux.md` for intake questions and output formats.
- `references/troubleshooting.md` for common issues.
- `references/safety.md` for safety and privacy guardrails.

## Required inputs
- Transcript or notes.
- Participant list and roles (if available).
- Preferred due date format and timezone.
- Audience for the recap (internal or external).

## Expected output
- Short summary and key decisions.
- Action items with owners, due dates, and status.
- Open questions or risks.
- Draft follow-up message or email.

## Operational notes
- Mark any inferred owners or due dates as tentative.
- Use clear, consistent action verbs.
- Deliver drafts only; do not send or update systems.

## Security notes
- Treat meeting content as confidential.
- Avoid sharing outputs outside the user context.

## Safe mode
- Summarize and draft action items only.
- Do not create tasks, invites, or messages automatically.

## Sensitive ops
- Creating tasks, calendar events, or sending messages is out of scope.
