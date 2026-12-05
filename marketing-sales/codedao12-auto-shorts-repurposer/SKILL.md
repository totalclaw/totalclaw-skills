---
name: auto-shorts-repurposer
description: 将长视频或音频重新调整为带有时间戳、挂钩、标题和包装说明的短剪辑计划。当用户要求将长视频、播客或流媒体转换为 Shorts、Reels、TikTok 风格的输出或突出显示剪辑而不发布时使用。
description_en: "Repurpose long videos or audio into short clip schedules with timestamps, hooks, titles, and packaging instructions. Used when users ask to convert long videos, podcasts or streams into Shorts, Reels, TikTok style output or highlight clips without publishing."
description_ar: "أعد استخدام مقاطع الفيديو الطويلة أو الصوت في جداول مقاطع قصيرة باستخدام الطوابع الزمنية والخطافات والعناوين وتعليمات التغليف. يتم استخدامه عندما يطلب المستخدمون تحويل مقاطع الفيديو الطويلة أو ملفات البودكاست أو مجموعات البث إلى مقاطع فيديو قصيرة أو بكرات أو إخراج بأسلوب TikTok أو مقاطع مميزة دون نشر."
description_ms: "Susun semula video atau audio panjang kepada pelan klip pendek dengan cap masa, cangkuk, tajuk dan nota pembalut. Digunakan apabila pengguna meminta untuk menukar video panjang, podcast atau strim langsung kepada output gaya Shorts, Reels, TikTok atau menyerlahkan klip tanpa menerbitkan."
description_vi: "Tái cấu trúc video hoặc âm thanh dài thành kế hoạch clip ngắn với dấu thời gian, điểm thu hút, tiêu đề và ghi chú đóng gói. Dùng khi người dùng yêu cầu chuyển video dài, podcast hoặc buổi phát trực tiếp thành đầu ra kiểu Shorts, Reels, TikTok hoặc làm nổi bật clip mà không xuất bản."

---

# Auto Shorts Repurposer

## Goal
Turn long-form media into a short-form clip plan with clear timestamps, captions, and platform-ready packaging notes.

## Best fit
- Use when the user provides a long video, livestream, or podcast and wants 3 to 20 short clips.
- Use when the user wants hooks, captions, titles, and thumbnail direction drafted for short platforms.
- Use when the user can provide brand tone, audience, and target platforms.

## Not fit
- Avoid when the user requests auto publishing or account access to post content.
- Avoid when the user lacks rights or consent to repurpose the source media.
- Avoid when the source has no usable audio or transcript and the user cannot provide one.

## Quick orientation
- `references/overview.md` for workflow and quality bar.
- `references/auth.md` for access and token handling.
- `references/endpoints.md` for optional integrations and templates.
- `references/webhooks.md` for async event handling.
- `references/ux.md` for intake questions and output formats.
- `references/troubleshooting.md` for common issues.
- `references/safety.md` for safety and privacy guardrails.

## Required inputs
- Source media file path or URL, plus any existing transcript.
- Target platforms and constraints (length range, aspect ratio, language).
- Desired clip count and focus topics.
- Brand tone, keywords, and banned topics.

## Expected output
- Clip shortlist with timestamps, hook lines, and rationale.
- Caption drafts and on-screen text per clip.
- Hashtag and title suggestions.
- Thumbnail brief or cover-frame suggestions.
- Optional cut list instructions for an editor.

## Operational notes
- Work from transcripts when possible and verify timestamps against the source.
- Prefer short, self-contained moments with a clear hook in the first 1 to 2 seconds.
- Deliver outputs as drafts only; do not publish or upload.

## Security notes
- Do not request account credentials or access tokens for posting.
- Avoid sharing source media beyond the user-provided context.

## Safe mode
- Analyze media and produce draft clip plans, captions, and metadata only.
- Use read-only tooling and keep outputs in local files when requested.

## Sensitive ops
- Publishing or uploading content is out of scope and must not be attempted.
