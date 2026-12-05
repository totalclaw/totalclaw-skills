---
name: security-hardener
description: 审核并强化 OpenClaw 配置以确保安全。扫描 openclaw.json 是否存在漏洞、暴露的凭据、不安全的网关设置、过于宽松的执行规则以及缺少的安全最佳实践。当要求审核安全性、强化配置、检查漏洞或保护 OpenClaw 部署时使用。
description_en: "Review and harden OpenClaw configuration to ensure security. Scan openclaw.json for vulnerabilities, exposed credentials, insecure gateways Settings, overly lax enforcement rules, and missing security best practices. Use when required to audit security, harden configurations, check for vulnerabilities, or protect OpenClaw deployments."
description_ar: "قم بمراجعة تكوين OpenClaw وتقويته لضمان الأمان. افحص openclaw.json بحثًا عن الثغرات الأمنية، وبيانات الاعتماد المكشوفة، وإعدادات البوابة غير الآمنة، وقواعد التنفيذ المفرطة في التراخي، وأفضل الممارسات الأمنية المفقودة. استخدمه عند الحاجة لتدقيق الأمان أو تقوية التكوينات أو التحقق من الثغرات الأمنية أو حماية عمليات نشر OpenClaw."
description_ms: "Semak dan perkukuh konfigurasi OpenClaw untuk keselamatan. Imbas openclaw.json untuk kelemahan, kelayakan terdedah, Tetapan gerbang tidak selamat, peraturan pelaksanaan terlalu longgar dan amalan terbaik keselamatan yang hilang. Gunakan apabila diminta menyemak keselamatan, memperkukuh konfigurasi, memeriksa kelemahan atau melindungi penggunaan OpenClaw."
description_vi: "Đánh giá và tăng cường cấu hình OpenClaw để đảm bảo an toàn. Quét openclaw.json tìm lỗ hổng, thông tin xác thực bị lộ, Cài đặt cổng không an toàn, quy tắc thực thi quá rộng và thiếu thực hành bảo mật tốt nhất. Dùng khi được yêu cầu đánh giá bảo mật, tăng cường cấu hình, kiểm tra lỗ hổng hoặc bảo vệ triển khai OpenClaw."

---

# Security Hardener

Audit your OpenClaw configuration and apply security best practices automatically.

## Quick Start

```bash
# Full security audit (read-only, no changes)
python scripts/hardener.py audit

# Audit a specific config file
python scripts/hardener.py audit --config /path/to/openclaw.json

# Audit with JSON output
python scripts/hardener.py audit -f json

# Auto-fix issues (creates backup first)
python scripts/hardener.py fix

# Fix specific issues only
python scripts/hardener.py fix --only gateway,permissions

# Scan for exposed credentials in config
python scripts/hardener.py scan-secrets

# Generate a security report
python scripts/hardener.py report -o security-report.md

# Check file permissions
python scripts/hardener.py check-perms
```

## Commands

| Command | Args | Description |
|---------|------|-------------|
| `audit` | `[--config PATH] [-f FORMAT]` | Full security audit (read-only) |
| `fix` | `[--config PATH] [--only CHECKS]` | Auto-fix issues (with backup) |
| `scan-secrets` | `[--config PATH]` | Scan for exposed API keys/tokens |
| `report` | `[-o FILE]` | Generate detailed security report |
| `check-perms` | `[--config-dir PATH]` | Check file permissions |

## Security Checks

| Check | Severity | Description |
|-------|----------|-------------|
| `gateway-bind` | CRITICAL | Gateway not bound to loopback |
| `exposed-keys` | CRITICAL | API keys in config instead of .env |
| `insecure-auth` | HIGH | `allowInsecureAuth` or `dangerouslyDisableDeviceAuth` enabled |
| `exec-sandbox` | HIGH | exec sandbox mode not set to restricted |
| `file-perms` | HIGH | Config files readable by others (not 600) |
| `agent-allow-all` | MEDIUM | `agentToAgent.allow: ["*"]` is overly permissive |
| `no-heartbeat` | MEDIUM | No heartbeat configured (can't detect outages) |
| `no-session-reset` | MEDIUM | No session reset policy (memory leak risk) |
| `no-pruning` | LOW | No context pruning (cost and performance impact) |
| `no-memory-flush` | LOW | Memory flush disabled (context loss on pruning) |

## Scoring

The audit produces a security score from 0-100:
- **90-100**: Excellent — production-ready
- **70-89**: Good — minor improvements recommended
- **50-69**: Fair — several issues to address
- **0-49**: Poor — critical issues require immediate attention

## Example Output

```
╔══════════════════════════════════════════════════╗
║  OPENCLAW SECURITY AUDIT                         ║
╠══════════════════════════════════════════════════╣
║  Score: 75/100 (Good)                            ║
║                                                  ║
║  ✅ Gateway bound to loopback                    ║
║  ✅ No exposed API keys in config                ║
║  ⚠️  exec sandbox mode: unrestricted             ║
║  ⚠️  agentToAgent allow: * (too permissive)      ║
║  ❌ File permissions too open (644 → should be 600) ║
║  ✅ Heartbeat configured                         ║
║  ✅ Session reset policy active                   ║
║  ⚠️  No context pruning configured               ║
╚══════════════════════════════════════════════════╝
```
