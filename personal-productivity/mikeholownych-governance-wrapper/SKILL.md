---
name: governance.wrapper
description: 用于具有证据记录和策略执行的自主操作的强制严格模式执行包装器
description_en: "Enforce strict mode execution wrapper for autonomous operations with evidence logging and policy enforcement"
description_ar: "فرض برنامج تنفيذ الوضع الصارم للعمليات المستقلة من خلال تسجيل الأدلة وإنفاذ السياسات"
description_ms: "Pembalut penguatkuasaan mod ketat wajib untuk tindakan autonomi dengan rakaman bukti dan penguatkuasaan dasar"
description_vi: "Trình bao thực thi chế độ nghiêm ngặt bắt buộc cho các hành động tự trị với ghi bằng chứng và thực thi chính sách"

---

All autonomous operations in strict mode must execute through this wrapper:

`python3 /home/openclaw/.openclaw/workspace/governance/governance_wrapper.py`

Required parameters:

- `--requested-skill`
- `--system-prompt`
- `--input-context`

Strict-mode controls enforced by the wrapper:

- Model lock (`opencode/big-pickle`, no fallback, temperature 0.0)
- Skill allowlist enforcement from tool surface manifest
- Network allowlist enforcement for outbound HTTP
- Subagent semaphore (`maxConcurrentSubagents`)
- Mandatory `execution-evidence.v1` emission
- Hash-chained append-only evidence logging

Any policy violation results in a blocked execution with recorded evidence.
