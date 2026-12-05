---
name: ua1-validator-agent
description: |
  使用来自 AI 编码代理（OpenClaw、Claude Code、Codex、OpenCode）的 ua1.dev 或 api.ua1.dev 根据 PDF/UA-1 验证 PDF。当代理需要确定性可访问性检查、紧凑的机器可读判决、CI 门控或 PDF 文件的结构化修复循环时使用。
description_en: "Validate PDFs against PDF/UA-1 using ua1.dev or api.ua1.dev from AI coding agents (OpenClaw, Claude Code, Codex, OpenCode). Use when an agent needs deterministic accessibility checks, compact machine-readable verdicts, CI gating, or structured remediation loops for PDF files."
description_ar: "تحقق من ملفات PDF وفق PDF/UA-1 باستخدام ua1.dev أو api.ua1.dev من وكلاء البرمجة بالذكاء الاصطناعي (OpenClaw، Claude Code، Codex، OpenCode). استخدمه عندما يحتاج الوكيل إلى فحوصات إمكانية وصول حتمية أو حكم مقروء آليًا ومضغوط أو بوابات CI أو حلقة إصلاح منظمة لملفات PDF."
description_ms: "Sahkan PDF mengikut PDF/UA-1 menggunakan ua1.dev atau api.ua1.dev daripada ejen pengekodan AI (OpenClaw, Claude Code, Codex, OpenCode). Digunakan apabila ejen memerlukan semakan kebolehcapaian deterministik, keputusan boleh dibaca mesin yang padat, gating CI atau gelung pembaikan berstruktur fail PDF."
description_vi: "Sử dụng ua1.dev hoặc api.ua1.dev từ tác nhân lập trình AI (OpenClaw, Claude Code, Codex, OpenCode) để xác thực PDF theo PDF/UA-1. Dùng khi tác nhân cần kiểm tra khả năng truy cập xác định, phán quyết máy đọc gọn, cổng CI hoặc vòng sửa cấu trúc tệp PDF."

---

# UA1 Validator Agent Skill

Use this skill to run deterministic PDF/UA-1 checks from an agent workflow.

## Endpoints

- Health: `GET https://api.ua1.dev/api/health`
- Validate: `POST https://api.ua1.dev/api/validate`
- Compact mode: `POST https://api.ua1.dev/api/validate?format=compact`
- Metrics: `GET https://api.ua1.dev/api/metrics`

## Required contract

Send multipart form-data with field name `file`.

- Accepted: `.pdf`
- Typical outcomes:
  - `200` validation response
  - `415` unsupported type
  - `413` file too large
  - `429` rate-limited

## Minimal workflow for agents

1. Run health check once before batch validation.
2. Validate each PDF using compact mode for deterministic parsing.
3. If verdict is `fail`, capture findings and group by `rule_id`.
4. Produce remediation plan sorted by rule frequency.
5. Re-run validation after fixes and compare counts.

## Use script

Run:

```bash
bash scripts/validate_pdf.sh /absolute/or/relative/path/to/file.pdf
```

Optional env:

- `UA1_API_BASE` (default: `https://api.ua1.dev`)
- `UA1_FORMAT` (`compact` by default; set `full` for full payload)

## CI gate pattern

Treat non-pass verdict as a failed quality gate.

- Exit `0` only when verdict is `pass`
- Exit `2` when verdict is `fail`
- Exit `1` for transport/API errors

Use the script’s exit codes directly in pipelines.
