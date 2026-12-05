---
name: samma-suit
description: 向您的 OpenClaw 代理添加 8 个安全治理层 - 预算控制、权限、审核日志记录、终止开关、身份签名、技能审查、进程隔离和网关保护。
description_en: "Add 8 layers of security governance to your OpenClaw agent - budget controls, permissions, audit logging, kill switch, identity signing, Skill auditing, process isolation and gateway protection."
description_ar: "أضف 8 طبقات من إدارة الأمان إلى وكيل OpenClaw - ضوابط الميزانية، والأذونات، وتسجيل التدقيق، ومفتاح الإيقاف، وتوقيع الهوية، وتدقيق مهارة، وعزل العمليات، وحماية البوابة."
description_ms: "Tambah 8 lapisan tadbir urus keselamatan kepada ejen OpenClaw anda - kawalan belanjawan, kebenaran, log audit, suis mati, tandatangan identiti, semakan Kemahiran, pengasingan proses dan perlindungan gerbang."
description_vi: "Thêm 8 lớp quản trị bảo mật vào tác nhân OpenClaw của bạn - kiểm soát ngân sách, quyền hạn, ghi nhật ký kiểm toán, công tắc dừng, chữ ký danh tính, đánh giá Kỹ năng, cách ly quy trình và bảo vệ cổng."
metadata:
  openclaw:
    emoji: "🛡️"
    requires:
      env: ["SAMMA_API_KEY"]
      bins: []
    primaryEnv: "SAMMA_API_KEY"
user-invocable: true
command-dispatch: prompt
---

# Sammā Suit — Security Governance for OpenClaw

You are helping the user install and configure Sammā Suit, an open-source security framework that adds 8 enforced governance layers to OpenClaw as lifecycle hooks.

## What It Does

Sammā Suit intercepts OpenClaw's plugin hooks to enforce:
- **NIRVANA** — Kill switch. Blocks all activity if agent is terminated.
- **DHARMA** — Permissions. Checks tools against allowed permission set.
- **SANGHA** — Skill vetting. Blocks unapproved skills via allowlist + AST scanning.
- **KARMA** — Budget controls. Per-agent monthly spending caps with hard ceiling.
- **BODHI** — Isolation. Injects timeout, token, and resource limits per agent.
- **METTA** — Identity. Ed25519 cryptographic signing on outbound messages.
- **SILA** — Audit trail. Logs every tool call, message, and session event.

## Installation

Run:
