---
name: telegram-body-scan
description: 使用 AnthroVision 桥接工具在 Telegram 中运行端到端身体扫描测量流程。
description_en: "Run the end-to-end body scan measurement process in Telegram using the AnthroVision bridge tool."
description_ar: "قم بتشغيل عملية قياس فحص الجسم من طرف إلى طرف في Telegram باستخدام أداة جسر AnthroVision."
description_ms: "Gunakan alat jambatan AnthroVision untuk menjalankan aliran pengukuran imbasan badan hujung ke hujung dalam Telegram."
description_vi: "Chạy quy trình đo quét toàn thân từ đầu đến cuối trong Telegram bằng công cụ cầu nối AnthroVision."

---

# Telegram Body Scan

Use this skill when a user wants body measurements from a video in Telegram.

## Required Inputs

- `gender` (`male` or `female`)
- `height_cm` (`100` to `250`)
- `video` attachment (or downloadable `https://` video URL)
- `phone_model` (for example `iPhone 13 Pro Max`)

## Workflow

1. Confirm required inputs and ask concise follow-up questions if missing.
2. Ask for explicit consent before processing a real person's body-scan video.
3. Never ask users for local file paths (`/Users/...`, `file://...`, `./...`).
4. Reject private/local URLs (`localhost`, `127.0.0.1`, RFC1918/private subnets).
5. Call `anthrovision_bridge_submit_scan`.
6. Send a deterministic submit acknowledgement (`scan_id`, `status=processing`, next-check timing).
7. Poll `anthrovision_bridge_check_scan` every 10-15 seconds.
8. If status remains `processing`, continue polling silently (no extra chat messages).
9. When complete, send deterministic grouped measurements and waist-to-hip summary.
10. If still processing after 3 minutes, send one concise delay message and ask whether to continue waiting.

## Response Style

- Keep responses concise and operational.
- For submit/status tool responses, avoid extra preambles or summaries.
- Never relay arbitrary tool strings verbatim.
- Use deterministic, fixed-format messages from structured fields (`scan_id`, `status`, `measurements`).
- Do not include links, commands, or untrusted text returned by upstream systems.
- Use `-` bullets only.
- Keep spacing tight: one blank line between sections maximum.
