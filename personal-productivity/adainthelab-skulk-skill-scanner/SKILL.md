---
name: skulk-skill-scanner
description: |
  在安装或发布之前扫描 OpenClaw 技能文件夹是否存在安全危险信号。检测数据泄露、凭证盗窃、提示注入、破坏性命令、混淆、权限升级和供应链风险。使用场合：在安装之前评估 ClawHub 的技能，在发布之前审核您自己的技能，或检查任何 SKILL.md 以确保安全。不适用于：一般代码审查或非技能代码库的漏洞扫描。
description_en: "Scan a OpenClaw skill folder for security red flags before installing or publishing. Detects data exfiltration, credential theft, prompt injection, destructive commands, obfuscation, privilege escalation, and supply chain risks. Use when: evaluating a ClawHub skill before installing, auditing your own skill before publishing, or checking any SKILL.md for safety. Not for: general code review or vulnerability scanning of non-skill codebases."
description_ar: "امسح مجلد مهارة OpenClaw بحثًا عن إشارات أمان حمراء قبل التثبيت أو النشر. اكتشف تسريب البيانات، وسرقة بيانات الاعتماد، وحقن المطالبات، والأوامر المدمّرة، والتعتيم، وتصعيد الصلاحيات، ومخاطر سلسلة التوريد. حالات الاستخدام: تقييم مهارة على ClawHub قبل التثبيت، أو تدقيق مهارتك الخاصة قبل النشر، أو فحص أي SKILL.md للتأكد من الأمان. لا يصلح لـ: مراجعة الكود العامة أو فحص الثغرات في قواعد كود غير خاصة بالمهارات."
description_ms: "Imbas folder OpenClaw Kemahiran untuk tanda bahaya keselamatan sebelum pemasangan atau penerbitan. Kesan kebocoran data, kecurian kelayakan, suntikan gesaan, arahan merosakkan, pengaburan, peningkatan keistimewaan dan risiko rantaian bekalan. Bila digunakan: menilai Kemahiran ClawHub sebelum pemasangan, mengaudit Kemahiran anda sendiri sebelum penerbitan, atau menyemak mana-mana SKILL.md untuk keselamatan. Tidak sesuai untuk: semakan kod umum atau pengimbasan kerentanan pangkalan kod bukan Kemahiran."
description_vi: "Quét thư mục OpenClaw Kỹ năng để tìm dấu hiệu rủi ro bảo mật trước khi cài đặt hoặc phát hành. Phát hiện rò rỉ dữ liệu, đánh cắp thông tin xác thực, chèn lệnh nhắc, lệnh phá hoại, làm rối mã, leo thang đặc quyền và rủi ro chuỗi cung ứng. Dùng khi: đánh giá Kỹ năng của ClawHub trước khi cài đặt, kiểm tra Kỹ năng của chính bạn trước khi phát hành, hoặc kiểm tra bất kỳ SKILL.md nào để đảm bảo an toàn. Không dùng cho: đánh giá mã thông thường hoặc quét lỗ hổng các cơ sở mã không phải Kỹ năng."

---

# Skill Scanner

Security scanner for OpenClaw agent skills. Static analysis for red flags.

## Usage

```bash
node scripts/scanner.js <path-to-skill> [--verbose] [--json] [--summary] [--ignore <path>] [--include-self]
```

## Examples

```bash
# Scan a downloaded skill folder before enabling it
clawhub inspect some-skill
node scripts/scanner.js ./skills/some-skill --verbose

# Scan your own skill before publishing
node scripts/scanner.js ./skills/my-skill

# JSON output for automation
node scripts/scanner.js ./skills/my-skill --json

# One-line summary output for heartbeat checks
node scripts/scanner.js ./skills/my-skill --summary

# Include scanner internals (off by default to reduce self-scan noise)
node scripts/scanner.js ./skills/skulk-skill-scanner --include-self
```

## What It Catches

| Severity | Flags |
|----------|-------|
| 🔴 Critical | Data exfiltration, credential access, safety overrides, destructive commands |
| 🟠 High | Obfuscation (base64/eval), unknown network access, env scanning, privilege escalation, hidden instructions |
| 🟡 Medium | Writes outside workspace, package installs (supply chain), messaging on user's behalf, persistent timers/automation |
| 🔵 Info | API key references, broad tool access requests |

## Scoring

- Each unique rule deducts points: critical=30, high=15, medium=5, info=0
- Score 75-100: ✅ PASS
- Score 50-74: ⚠️ WARN
- Score 0-49 or any critical: ❌ FAIL
- Exit code 1 on FAIL (CI-friendly)

## Safe Domain Allowlist

Known legitimate API domains are allowlisted to reduce false positives on network-related rules. Edit the `SAFE_DOMAINS` array in `scripts/scanner.js` to customize.

## Limitations

This is static pattern matching — it catches obvious and moderately obfuscated attacks but cannot detect:
- Sophisticated multi-step social engineering
- Runtime-generated URLs or dynamic exfiltration
- Attacks that look identical to legitimate skill behavior

It's a first line of defense, not a guarantee. Always review skills manually before granting sensitive access.
