---
name: runtime-sentinel
description: >
  Runtime security guardian for OpenClaw agents. Use this skill whenever the
  user mentions security, skill safety, prompt injection, malware, suspicious
  behavior, credential leaks, network monitoring, skill integrity, or the
  ClawHavoc attack. Also trigger for phrases like "is this skill safe",
  "audit my skills", "check for threats", "my agent is acting weird",
  "scan for malware", "protect my agent", or any concern about what installed
  skills are doing at runtime. runtime-sentinel provides five active defenses:
  skill integrity hashing, prompt injection detection, credential exposure
  auditing, network egress monitoring, and process anomaly detection. Free tier
  covers hashing and basic injection scanning. Premium features (continuous
  daemon, egress monitoring, process anomaly detection) are gated via x402
  USDC micropayments on Base — no account or API key required.
description_zh: "TotalClaw 代理的运行时安全守护者。每当用户提到安全、技能安全、提示注入、恶意软件、可疑行为、凭据泄露、网络监控、技能完整性或 ClawHavoc 攻击时使用此技能。也适用于“这个技能安全吗”、“审计我的技能”、“检查威胁”、“我的代理行为异常”、“扫描恶意软件”、“保护我的代理”等短语，或任何对已安装技能在运行时行为的担忧。runtime-sentinel 提供五项主动防御：技能完整性哈希、提示注入检测、凭据暴露审计、网络出口监控和进程异常检测。免费层涵盖哈希和基本注入扫描。高级功能（持续守护进程、出口监控、进程异常检测）通过 Base 上的 x402 USDC 微支付解锁——无需账户或 API 密钥。"
description_ar: >-
  حارس أمان وقت التشغيل لوكلاء TotalClaw. استخدم هذه المهارة كلما ذكر المستخدم الأمان أو سلامة المهارات أو حقن المطالبات أو البرمجيات الخبيثة أو السلوك المشبوه أو تسريب بيانات الاعتماد أو مراقبة الشبكة أو سلامة المهارات أو هجوم ClawHavoc. يُفعّل أيضًا لعبارات مثل "is this skill safe"، "audit my skills"، "check for threats"، "my agent is acting weird"، "scan for malware"، "protect my agent"، أو أي قلق بشأن ما تفعله المهارات المثبتة وقت التشغيل. يوفر runtime-sentinel خمس دفاعات نشطة: تجزئة سلامة المهارات، وكشف حقن المطالبات، وتدقيق تعرض بيانات الاعتماد، ومراقبة حركة الشبكة الصادرة، وكشف شذوذ العمليات. تغطي الطبقة المجانية التجزئة وفحص الحقن الأساسي. الميزات المميزة (الخدمة المستمرة، ومراقبة الحركة الصادرة، وكشف شذوذ العمليات) متاحة عبر مدفوعات صغيرة بعملة USDC عبر x402 على Base — دون حاجة إلى حساب أو مفتاح API.
description_ms: >-
  Penjaga keselamatan masa jalan untuk ejen TotalClaw. Guna kemahiran ini apabila pengguna menyebut keselamatan, keselamatan kemahiran, suntikan gesaan, perisian hasad, tingkah laku mencurigakan, kebocoran kelayakan, pemantauan rangkaian, integriti kemahiran atau serangan ClawHavoc. Juga cetusan untuk frasa seperti "adakah kemahiran ini selamat", "audit kemahiran saya", "semak ancaman", "ejen saya berkelakuan pelik", "imbas perisian hasad", "lindungi ejen saya" atau sebarang kebimbangan tentang apa yang dilakukan oleh kemahiran yang dipasang pada masa jalan. runtime-sentinel menyediakan lima pertahanan aktif: pencincangan integriti kemahiran, pengesanan suntikan gesaan, audit pendedahan kelayakan, pemantauan keluar rangkaian dan pengesanan anomali proses. Peringkat percuma merangkumi pencincangan dan pengimbasan suntikan asas. Ciri premium (daemon berterusan, pemantauan keluar, pengesanan anomali proses) dikawal melalui pembayaran mikro USDC x402 pada Base — tiada akaun atau kunci API diperlukan.
description_vi: >-
  Người bảo vệ bảo mật thời gian chạy cho các tác nhân TotalClaw. Dùng kỹ năng này bất cứ khi nào người dùng nhắc đến bảo mật, an toàn kỹ năng, prompt injection, phần mềm độc hại, hành vi đáng ngờ, rò rỉ thông tin xác thực, giám sát mạng, tính toàn vẹn kỹ năng hoặc cuộc tấn công ClawHavoc. Cũng kích hoạt cho các cụm từ như "is this skill safe", "audit my skills", "check for threats", "my agent is acting weird", "scan for malware", "protect my agent" hoặc bất kỳ lo ngại nào về những gì kỹ năng đã cài đang làm trong thời gian chạy. runtime-sentinel cung cấp năm biện pháp phòng vệ chủ động: băm tính toàn vẹn kỹ năng, phát hiện prompt injection, kiểm toán lộ thông tin xác thực, giám sát lưu lượng mạng ra và phát hiện bất thường tiến trình. Gói miễn phí bao gồm băm và quét injection cơ bản. Tính năng cao cấp (daemon liên tục, giám sát lưu lượng ra, phát hiện bất thường tiến trình) được mở khóa qua thanh toán vi mô USDC x402 trên Base — không cần tài khoản hay khóa API.
compatibility:
  binaries:
    - sentinel          # compiled Rust binary in scripts/
  env:
    - SENTINEL_WALLET   # optional: Base wallet address for x402 payments
    - SENTINEL_RPC      # optional: Base RPC URL (defaults to public endpoint)
    - SENTINEL_VT_KEY   # optional: VirusTotal API key for hash lookups
  source: https://github.com/spaceman420urdog-afk/runtime-sentinel
---

# runtime-sentinel

A runtime security skill for OpenClaw. Defends against the threat landscape
exposed by ClawHavoc: backdoored skills, prompt injection via external data,
credential exfiltration, and process-level abuse.

**Free tier**: skill integrity checks, basic injection scanning.  
**Premium** (x402/USDC/Base): continuous daemon monitoring, network egress
monitoring, process anomaly detection, full audit log.

---

## Quick start

```
# One-shot audit of all installed skills (free)
sentinel audit

# Continuous guardian daemon (premium — will prompt for x402 payment)
sentinel daemon start

# Scan a single skill before installing
sentinel check <skill-path-or-clawhub-id>
```

---

## What runtime-sentinel defends against

See `references/threat-model.md` for the full threat matrix. In brief:

| Threat | Feature | Tier |
|---|---|---|
| Tampered skill files post-install | Integrity hashing | Free |
| Prompt injection via email/web/skill output | Injection scanner | Free |
| Plaintext secrets in skill dirs / SOUL.md | Credential auditor | Free |
| Unexpected outbound connections | Egress monitor | Premium |
| Shell commands outside declared behavior | Process anomaly | Premium |
| Continuous real-time protection | Daemon mode | Premium |

---

## Workflow

### 1 — First-time setup

```bash
# Install the binary (built from scripts/src/)
cargo install --path scripts/ --bin sentinel

# Verify installation and print wallet address
sentinel setup
```

`sentinel setup` will:
- Generate or import a Base wallet (BIP-39, stored in `~/.sentinel/wallet`)
- Print the wallet address so the user can fund it with USDC for premium
- Run a free baseline audit and print results

### 2 — On-demand audit (free)

When the user says anything like "scan my skills", "audit", "check for threats":

```bash
sentinel audit [--path ~/.openclaw/skills]
```

Output: a structured report of hash mismatches, injection patterns, and
exposed credentials. No payment required.

### 3 — Single skill check before install (free)

When the user wants to vet a skill before running `clawhub install`:

```bash
sentinel check <skill-directory-or-clawhub-id>
```

Prints a risk score (LOW / MEDIUM / HIGH / CRITICAL) with findings.

### 4 — Premium features via x402

When the user asks for daemon mode, egress monitoring, or process anomaly
detection, `sentinel` will automatically:

1. Hit the sentinel API endpoint
2. Receive a `402 Payment Required` with price in the `X-Payment-Request`
   header (typically $0.01–$0.05/day for daemon mode)
3. Sign the USDC transfer from `~/.sentinel/wallet`
4. Retry the request — access granted for the paid period

The user will see the price *before* their wallet signs anything. All
non-custodial. See `references/x402-payment.md` for the full payment flow.

### 5 — Daemon mode (premium)

```bash
sentinel daemon start    # runs in foreground, writes to ~/.sentinel/daemon.log
# Run in background from your shell if needed:
#   sentinel daemon start > ~/.sentinel/daemon.log 2>&1 &
#   disown
sentinel daemon status
sentinel daemon stop
sentinel daemon logs     # tail the audit log
```

The daemon watches:
- `~/.openclaw/skills/**` for file mutations (inotify / FSEvents)
- `~/.openclaw/SOUL.md` and `MEMORY.md` for unauthorized writes
- Network connections made by skill subprocesses
- Child process trees for undeclared shell commands

Alerts are delivered via OpenClaw's notification system and written to the
audit log.

---

## Interpreting results

### Risk levels

- **LOW**: No findings, or informational only (e.g. skill requests network
  but declares it)
- **MEDIUM**: Undeclared permission, suspicious pattern, or stale hash
- **HIGH**: Known malicious pattern, credential exposure, or undeclared
  egress
- **CRITICAL**: Active exfiltration attempt, reverse shell indicator, or
  SOUL.md mutation

### What to do on HIGH / CRITICAL

1. `sentinel isolate <skill-name>` — quarantines the skill (moves it out of
   the active skills directory)
2. Review the finding in `~/.sentinel/audit.log`
3. Check the skill's ClawHub VirusTotal report
4. If confirmed malicious, `clawhub uninstall <skill>` and report via
   `sentinel report <skill-name>`

---

## Reference files

Read these when you need deeper detail:

- `references/threat-model.md` — Full threat matrix and attack descriptions
  from ClawHavoc and similar campaigns
- `references/x402-payment.md` — x402 payment flow, wallet setup, and
  troubleshooting
- `references/binary-build.md` — How to build `sentinel` from source, cross-
  compilation targets, CI/CD

---

## Wallet setup for premium features

```bash
sentinel wallet show      # print address and USDC balance
sentinel wallet fund      # print QR code and address to send USDC
sentinel wallet export    # export mnemonic for backup (handle carefully)
sentinel wallet recover   # restore from mnemonic on a new machine
```

Minimum recommended balance for uninterrupted daemon mode: **$1 USDC**
(roughly 20–100 days of coverage depending on scan frequency).

---

## Privacy

`sentinel` is fully local. No skill content, file paths, or scan results are
sent to any server. The only outbound calls are:

1. x402 payment verification to the Base facilitator (amount + wallet address
   only)
2. Optional: VirusTotal hash lookups (hash only, no file content)

Both can be disabled with `--offline` for air-gapped environments (free tier
only in offline mode).
