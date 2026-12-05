---
name: prusalink-cli
description: OpenClaw 技能：本地 PrusaLink CLI（curl 包装器）使用摘要身份验证（用户/密码）或可选的 X-Api-Key 进行状态/上传/打印。
description_en: "OpenClaw Skill: Native PrusaLink CLI (curl wrapper) Use Digest Authentication (user/password) or optional X-Api-Key for status/upload/printing."
description_ar: "OpenClaw مهارة: PrusaLink الأصلي CLI (مجمّع الضفيرة) استخدم مصادقة الملخص (المستخدم/كلمة المرور) أو مفتاح X-Api الاختياري للحالة/التحميل/الطباعة."
description_ms: "OpenClaw Kemahiran: PrusaLink CLI tempatan (pembalut curl) menggunakan pengesahan digest (pengguna/kata laluan) atau X-Api-Key pilihan untuk status/muat naik/cetak."
description_vi: "OpenClaw Kỹ năng: PrusaLink CLI cục bộ (trình bao curl) sử dụng xác thực digest (người dùng/mật khẩu) hoặc X-Api-Key tùy chọn để lấy trạng thái/tải lên/in."
user-invocable: true
metadata: {
  "author": "DonSqualo",
  "env": {
    "PRUSALINK_HOST": { "description": "Printer host/IP (default: printer.local).", "default": "printer.local" },
    "PRUSALINK_SCHEME": { "description": "http or https (default: http).", "default": "http" },
    "PRUSALINK_USER": { "description": "PrusaLink Digest username." },
    "PRUSALINK_PASSWORD": { "description": "PrusaLink Digest password." },
    "PRUSALINK_API_KEY": { "description": "Optional: send as X-Api-Key if your PrusaLink supports it." },
    "PRUSALINK_TIMEOUT": { "description": "curl max-time seconds (default: 10).", "default": "10" }
  },
  "openclaw": { "requires": { "bins": ["curl"] } }
}
---

# PrusaLink CLI

This skill provides a small, local `curl`-based PrusaLink CLI via `run.sh`.

For safety, this published skill intentionally **does not** include an "arbitrary API request" command (to reduce prompt-injection misuse). It exposes only the fixed, common endpoints (status/job/upload/start/cancel).

## Install Into OpenClaw

Copy this folder to:

- `~/.openclaw/skills/prusalink-cli/`

Then OpenClaw can discover it as a skill.

## Run

Run through the skill wrapper:

```bash
~/.openclaw/skills/prusalink-cli/run.sh --help
```

## Auth

Set either:

- Digest auth: `PRUSALINK_USER` + `PRUSALINK_PASSWORD` (recommended)
- or `PRUSALINK_API_KEY` (sent as `X-Api-Key`, if your PrusaLink supports it)

Avoid shell history leaks:

```bash
~/.openclaw/skills/prusalink-cli/run.sh --password-file /path/to/secret status
```

## Security Notes

- This skill does not download or execute code from the network at runtime.
- It only makes HTTP requests to your configured `PRUSALINK_HOST`.
