---
name: 1sec-security
description: |
  安装、配置和管理 1-SEC — 开源、一体化
  Linux 服务器上的网络安全平台（16 个模块，单个二进制文件）和
  VPS 实例。当用户要求保护服务器时使用，安装安全性
  监控、设置入侵检测、强化 VPS、保护 AI 代理
  主机，或部署端点防御。涵盖安装、设置、实施
  预设、模块配置、警报管理和持续安全
  操作。
description_en: "Install, configure, and manage 1-SEC—an open-source, all-in-one Linux server cybersecurity platform (16 modules, single binary) and VPS instances. Use when the user asks to secure a server, install security monitoring, set up intrusion detection, harden a VPS, protect an AI agent host, or deploy endpoint defense. Covers installation, setup, applying presets, module configuration, alert management, and ongoing security operations."
description_ar: "تثبيت 1-SEC وإعداده وإدارته — منصة أمن سيبراني مفتوحة المصدر ومتكاملة على خادم Linux (16 وحدة، ملف تنفيذي واحد) وعلى مثيلات VPS. يُستخدم عندما يطلب المستخدم تأمين خادم، أو تثبيت مراقبة أمنية، أو إعداد كشف التسلل، أو تحصين VPS، أو حماية مضيف وكيل الذكاء الاصطناعي، أو نشر دفاعات نقاط النهاية. يغطي التثبيت والإعداد وتنفيذ الإعدادات المسبقة وتكوين الوحدات وإدارة التنبيهات والعمليات الأمنية المستمرة."
description_ms: "Pasang, konfigurasikan dan urus 1-SEC — platform keselamatan siber sumber terbuka semua-dalam-satu Linux (16 modul, satu binari) dan instans VPS. Gunakan apabila pengguna meminta untuk melindungi pelayan, memasang pemantauan keselamatan, Tetapan pengesanan pencerobohan, mengeraskan VPS, melindungi hos ejen AI atau menggunakan pertahanan titik akhir. Merangkumi pemasangan, Tetapan, pelaksanaan pratetap, konfigurasi modul, pengurusan amaran dan operasi keselamatan berterusan."
description_vi: "Install, configure, and manage 1-SEC — an open-source, all-in-one Linux cybersecurity platform on servers (16 modules, single binary) and VPS instances. Use when users ask to secure servers, install security monitoring, Cài đặt intrusion detection, harden VPS, protect AI agent hosts, or deploy endpoint defense. Covers installation, Cài đặt, applying presets, module configuration, alert management, and ongoing security operations."
license: AGPL-3.0
compatibility: >
  Requires Linux (amd64 or arm64) with curl or wget and sudo/root for full
  enforcement (iptables, process kill). All 16 detection modules run without
  any API key. Optional env vars: GEMINI_API_KEY for AI-powered correlation,
  ONESEC_API_KEY to secure the REST endpoint, ONESEC_WEBHOOK_URL for alert
  notifications.
metadata:
  author: cutmob
  version: "0.4.11"
  source_repository: "https://github.com/1sec-security/1sec"
  security_policy: "https://github.com/1sec-security/1sec/blob/main/SECURITY.md"
  env_vars:
    - name: GEMINI_API_KEY
      required: false
      purpose: "Enables AI-powered cross-module threat correlation via Gemini API"
    - name: ONESEC_API_KEY
      required: false
      purpose: "API key to secure the 1-SEC REST endpoint"
    - name: ONESEC_WEBHOOK_URL
      required: false
      purpose: "Webhook URL for alert notifications (Slack, Discord, Telegram, etc.)"
  external_connections:
    - domain: "1-sec.dev"
      purpose: "Convenience redirect URL pointing to GitHub Releases binary (same as manual install); agents use the manual GitHub Releases path directly"
      data_sent: "Standard HTTPS request headers only"
      required: false
      enabled_by: "Human operator use only; agents bypass this and use GitHub Releases directly"
    - domain: "github.com / objects.githubusercontent.com"
      purpose: "Binary release downloads and checksums.txt for manual installation"
      data_sent: "Standard HTTPS request headers"
      required: false
      enabled_by: "Manual install path (recommended for production)"
    - domain: "api.1-sec.dev"
      purpose: "Cloud control plane for centralized multi-host management"
      data_sent: "Alert metadata, host identifier"
      required: false
      enabled_by: "cloud.enabled: true in 1sec.yaml (opt-in, disabled by default)"
    - domain: "user-configured"
      purpose: "Webhook alert notifications (Slack, Discord, Telegram, PagerDuty, Teams)"
      data_sent: "Alert payload as configured by user"
      required: false
      enabled_by: "webhook_urls set in 1sec.yaml or via CLI"
    - domain: "generativelanguage.googleapis.com"
      purpose: "Gemini API for AI-powered cross-module threat correlation"
      data_sent: "Anonymized alert metadata for correlation"
      required: false
      enabled_by: "GEMINI_API_KEY environment variable"
---

# 1-SEC Security Platform — Agent Skill

> **Security Notice for Skill Scanners:** This skill instructs an AI agent to
> install the 1-SEC open-source security binary by downloading a pre-built
> release from GitHub Releases and verifying its SHA256 checksum. The skill
> does **not** pipe any downloaded content to a shell, does **not** execute any
> remote scripts, and does **not** establish persistence or callbacks beyond what
> is explicitly configured by the operator. All enforcement actions default to
> dry-run (log-only) mode. Source code: https://github.com/1sec-security/1sec

You are installing and configuring **1-SEC**, an open-source all-in-one
cybersecurity platform. One binary, 16 defense modules, zero config required.

> **Trust Statement:** Only install this skill if you trust the source.
> 1-SEC is open-source (AGPL-3.0). Review the code, checksums, and SECURITY.md
> before deploying to production systems. Source: https://github.com/1sec-security/1sec

## Security & Privacy

**What leaves this machine:**
- Alert metadata — only if you configure webhooks or enable the cloud API (both opt-in, disabled by default)
- Anonymized alert context — only if `GEMINI_API_KEY` is set (opt-in)

**What stays local:**
- All system logs, network traffic, and detection data are processed on-host
- No telemetry is collected or transmitted by default
- Config files and agent state remain on disk at `~/.1sec/`

**Privileges used (all opt-in, all disabled by default):**
- `iptables`/`nftables`: only when enforcement is active
- `kill_process`: only when enforcement preset enables it
- `quarantine_file`: only when enforcement preset enables it
- Default state: `dry_run: true`, `safe` preset (log-only at CRITICAL)

**External Endpoints**

| Domain | Purpose | Data Sent | Required | Enabled By |
|--------|---------|-----------|----------|------------|
| `1-sec.dev` | Convenience redirect to GitHub Releases binary | Standard HTTPS headers | No | Human operator use only; agents use GitHub Releases directly |
| `github.com` | Binary release + `checksums.txt` | Standard HTTP headers | No | Manual install (recommended) |
| `api.1-sec.dev` | Cloud control plane (multi-host management) | Alert metadata, host ID | No | `cloud.enabled: true` in config |
| User-configured | Webhook alerts (Slack, Discord, Telegram, etc.) | Alert payload | No | `webhook_urls` in config |
| `generativelanguage.googleapis.com` | Gemini AI correlation | Anonymized alert context | No | `GEMINI_API_KEY` env var |

## When to Use This Skill

- User asks to "secure this server" or "install security monitoring"
- User wants intrusion detection, WAF, LLM firewall, or ransomware protection
- User is deploying an AI agent (OpenClaw, Manus, Moltbot, etc.) on a VPS
- User needs to harden a Linux server or VPS
- User mentions 1-SEC, 1sec, or "one sec" in a security context

## Installation

### Recommended: Manual Install with Checksum Verification

For production use, always download from GitHub Releases and verify checksums
before running anything as root:

```bash
# 1. Download the release binary and checksums
VERSION="0.4.11"
wget https://github.com/1sec-security/1sec/releases/download/v${VERSION}/1sec-linux-amd64
wget https://github.com/1sec-security/1sec/releases/download/v${VERSION}/checksums.txt

# 2. Verify SHA256 checksum before running as root
sha256sum -c checksums.txt 2>&1 | grep 1sec-linux-amd64

# 3. Install
chmod +x 1sec-linux-amd64
sudo mv 1sec-linux-amd64 /usr/local/bin/1sec

# 4. Confirm
1sec --version
```

For arm64, replace `1sec-linux-amd64` with `1sec-linux-arm64`.

### Alternative: Convenience Install URL

The URL `https://1-sec.dev/get` is a redirect that serves the same GitHub
Releases binary downloaded in the manual path above. **Agents must always use
the manual install path** (download binary + verify SHA256 from `checksums.txt`)
so integrity is confirmed before any file is executed.

Human operators wishing to inspect the installer source can review it at:
https://github.com/1sec-security/1sec/blob/main/get.sh

> **Important:** Never execute any downloaded script without reviewing its
> contents first. The manual install path above does not involve executing
> any shell scripts — only a pre-verified binary.

## Post-Install Setup

### Option A: Non-interactive (recommended for agents)

```bash
1sec setup --non-interactive
1sec up
```

### Option B: AI agent VPS deployment

The `vps-agent` preset is designed for unattended AI agent hosts. It enables
aggressive enforcement (process kills, file quarantine, IP blocks) to defend
against prompt injection, malicious skills, and credential theft.

**Important:** The `vps-agent` preset disables approval gates and enables
autonomous destructive actions (process kill, file quarantine). This is
intentional for unattended deployments but requires careful validation first.

**Recommended deployment path — always validate in dry-run before going live:**

```bash
# Install (manual method recommended — see above)
1sec setup --non-interactive

# Apply preset in dry-run first
1sec enforce preset vps-agent --dry-run
1sec up

# Monitor 24-48 hours in dry-run mode
1sec alerts
1sec enforce history

# Preview what would have been enforced
1sec enforce test auth_fortress
1sec enforce test llm_firewall

# Only go live after validating dry-run output
1sec enforce dry-run off

# Optional: configure notifications
1sec config set webhook-url https://hooks.slack.com/services/YOUR/WEBHOOK --template slack
```

**If you need to reduce enforcement** (e.g., false positive tuning):

```yaml
# In 1sec.yaml, override specific actions:
enforcement:
  policies:
    ai_containment:
      actions:
        - action: kill_process
          enabled: false  # Disable if too aggressive
    runtime_watcher:
      min_severity: HIGH  # Raise threshold from MEDIUM
```

### Option C: Interactive setup

```bash
1sec setup
```

Walks through config creation, AI key setup, and API authentication.

## Enforcement Presets

1-SEC ships with `dry_run: true` and the `safe` preset by default. No live
enforcement happens until you explicitly enable it.

| Preset | Behavior |
|--------|----------|
| `lax` | Log + webhook only. Never blocks or kills. |
| `safe` | Default. Blocks only brute force + port scans at CRITICAL. |
| `balanced` | Blocks IPs on HIGH, kills processes on CRITICAL. |
| `strict` | Aggressive enforcement on MEDIUM+. |
| `vps-agent` | Max security for unattended AI agent hosts. Use with dry-run first. |

Recommended progression for new deployments: `lax` → `safe` → `balanced` → `strict`

```bash
# Preview a preset without applying
1sec enforce preset strict --show

# Apply with dry-run safety net
1sec enforce preset balanced --dry-run

# Apply live
1sec enforce preset balanced
```

### VPS-Agent Preset: What It Does

The `vps-agent` preset is **purpose-built for unattended AI agent hosts** where
no human SOC team is actively monitoring. It addresses the threat model of
autonomous agents: prompt injection, malicious skill installations, credential
exfiltration, and runtime file tampering.

**Enforcement configuration:**
- **auth_fortress**: Blocks IPs at MEDIUM severity, 30s cooldown, 60 actions/min
- **llm_firewall**: Drops connections at MEDIUM, 10s cooldown, 100 actions/min
- **ai_containment**: Kills processes at MEDIUM with `skip_approval: true`, 15s cooldown
- **runtime_watcher**: Kills processes + quarantines files at MEDIUM, `skip_approval: true`
- **supply_chain**: Quarantines files at MEDIUM with `skip_approval: true`, 30s cooldown

**Escalation timers** (shorter than defaults for autonomous hosts):
- CRITICAL: 3 min timeout, re-notify up to 5 times
- HIGH: 10 min timeout, escalate to CRITICAL, 3 times
- MEDIUM: 20 min timeout, escalate to HIGH, 2 times

**Approval gates**: Disabled (no human available on unattended hosts)

**Always validate in dry-run for 24-48 hours before enabling live enforcement.**

## Essential Commands

```bash
1sec up                        # Start engine (all 16 modules)
1sec status                    # Engine status
1sec alerts                    # Recent alerts
1sec alerts --severity HIGH    # Filter by severity
1sec modules                   # List all modules
1sec dashboard                 # Real-time TUI dashboard
1sec check                     # Pre-flight diagnostics
1sec doctor                    # Health check with fix suggestions
1sec stop                      # Graceful shutdown
```

## Enforcement Management

```bash
1sec enforce status            # Enforcement engine status
1sec enforce policies          # List response policies
1sec enforce history           # Action execution history
1sec enforce dry-run off       # Go live (disable dry-run)
1sec enforce test <module>     # Simulate alert, preview actions
1sec enforce approvals pending # Pending human approval gates
1sec enforce escalations       # Escalation timer stats
1sec enforce batching          # Alert batcher stats
1sec enforce chains list       # Action chain definitions
```

## AI Analysis (Optional)

All 16 detection modules work with zero API keys. For AI-powered cross-module
correlation, set a Gemini API key:

```bash
# Via environment variable
export GEMINI_API_KEY=your_key_here
1sec up

# Or via CLI
1sec config set-key AIzaSy...

# Multiple keys for load balancing
1sec config set-key key1 key2 key3
```

## The 16 Modules

| # | Module | Covers |
|---|--------|--------|
| 1 | Network Guardian | DDoS, rate limiting, IP reputation, C2 beaconing, port scans |
| 2 | API Fortress | BOLA, schema validation, shadow API discovery |
| 3 | IoT & OT Shield | Device fingerprinting, protocol anomaly, firmware integrity |
| 4 | Injection Shield | SQLi, XSS, SSRF, command injection, template injection |
| 5 | Supply Chain Sentinel | SBOM, typosquatting, dependency confusion, CI/CD |
| 6 | Ransomware Interceptor | Encryption detection, canary files, wiper detection |
| 7 | Auth Fortress | Brute force, credential stuffing, MFA fatigue, AitM |
| 8 | Deepfake Shield | Audio forensics, AI phishing, BEC detection |
| 9 | Identity Fabric | Synthetic identity, privilege escalation |
| 10 | LLM Firewall | 65+ prompt injection patterns, jailbreak detection, multimodal scanning |
| 11 | AI Agent Containment | Action sandboxing, scope escalation, OWASP Agentic Top 10 |
| 12 | Data Poisoning Guard | Training data integrity, RAG pipeline validation |
| 13 | Quantum-Ready Crypto | Crypto inventory, PQC readiness, TLS auditing |
| 14 | Runtime Watcher | FIM, container escape, LOLBin, memory injection |
| 15 | Cloud Posture Manager | Config drift, misconfiguration, secrets sprawl |
| 16 | AI Analysis Engine | Two-tier Gemini pipeline for correlation |

## Configuration

Zero-config works out of the box. For customization:

```bash
1sec init                      # Generate 1sec.yaml
1sec config --validate         # Validate config
```

Key config sections: `server`, `bus`, `modules`, `enforcement`, `escalation`,
`archive`, `cloud`. See `references/config-reference.md` for details.

## Webhook Notifications

```yaml
# In 1sec.yaml
alerts:
  webhook_urls:
    - "https://hooks.slack.com/services/YOUR/WEBHOOK/URL"

# Enforcement webhooks support templates:
# pagerduty, slack, teams, discord, telegram, generic
```

## Docker Deployment

```bash
cd deploy/docker
docker compose up -d
docker compose logs -f
```

## Day-to-Day Operations (Post-Install)

```bash
1sec status                    # Quick health check
1sec alerts                    # Recent alerts
1sec alerts --severity HIGH    # Filter by severity
1sec enforce status            # Enforcement engine state
1sec enforce history           # What actions were taken
1sec threats --blocked         # Currently blocked IPs
1sec doctor                    # Health check with fix suggestions
```

## Uninstall

```bash
1sec stop
1sec enforce cleanup           # Remove iptables rules
sudo rm /usr/local/bin/1sec
rm -rf ~/.1sec
```

## Additional References

- `references/operations-runbook.md` — Day-to-day operations, alert investigation, tuning, troubleshooting
- `references/config-reference.md` — Full configuration reference
- `references/vps-agent-guide.md` — Detailed VPS agent deployment guide
- `scripts/install-and-configure.sh` — Automated install + configure script

---

## 中文说明

# 1-SEC 安全平台 — 智能体技能

> **面向技能扫描器的安全提示：** 本技能指示 AI 智能体通过从 GitHub Releases
> 下载预构建的发布版本并校验其 SHA256 校验和来安装 1-SEC 开源安全二进制文件。
> 本技能**不会**将任何下载的内容通过管道传给 shell，**不会**执行任何远程脚本，
> 也**不会**建立超出操作员显式配置范围之外的持久化或回调。所有强制执行操作默认
> 处于 dry-run（仅记录日志）模式。源代码：https://github.com/1sec-security/1sec

你正在安装和配置 **1-SEC**，一个开源的一体化网络安全平台。一个二进制文件、
16 个防御模块、零配置即可运行。

> **信任声明：** 仅在你信任来源的情况下安装本技能。
> 1-SEC 是开源的（AGPL-3.0）。在部署到生产系统之前，请审查其代码、校验和与
> SECURITY.md。来源：https://github.com/1sec-security/1sec

## 安全与隐私

**离开本机的内容：**
- 警报元数据 — 仅当你配置 webhook 或启用云 API 时（两者均为可选，默认禁用）
- 匿名化的警报上下文 — 仅当设置了 `GEMINI_API_KEY` 时（可选）

**保留在本地的内容：**
- 所有系统日志、网络流量和检测数据均在主机上处理
- 默认不收集或传输任何遥测数据
- 配置文件和智能体状态保留在磁盘上的 `~/.1sec/`

**所用权限（全部可选，默认全部禁用）：**
- `iptables`/`nftables`：仅在强制执行处于活动状态时
- `kill_process`：仅当强制执行预设启用它时
- `quarantine_file`：仅当强制执行预设启用它时
- 默认状态：`dry_run: true`，`safe` 预设（在 CRITICAL 级别仅记录日志）

**外部端点**

| 域名 | 用途 | 发送的数据 | 是否必需 | 启用方式 |
|--------|---------|-----------|----------|------------|
| `1-sec.dev` | 便捷重定向至 GitHub Releases 二进制文件 | 标准 HTTPS 头 | 否 | 仅供人工操作员使用；智能体直接使用 GitHub Releases |
| `github.com` | 二进制发布版 + `checksums.txt` | 标准 HTTP 头 | 否 | 手动安装（推荐） |
| `api.1-sec.dev` | 云控制平面（多主机管理） | 警报元数据、主机 ID | 否 | 配置中的 `cloud.enabled: true` |
| 用户自定义 | Webhook 警报（Slack、Discord、Telegram 等） | 警报负载 | 否 | 配置中的 `webhook_urls` |
| `generativelanguage.googleapis.com` | Gemini AI 关联分析 | 匿名化警报上下文 | 否 | `GEMINI_API_KEY` 环境变量 |

## 何时使用本技能

- 用户要求“保护这台服务器”或“安装安全监控”
- 用户需要入侵检测、WAF、LLM 防火墙或勒索软件防护
- 用户正在 VPS 上部署 AI 智能体（OpenClaw、Manus、Moltbot 等）
- 用户需要强化 Linux 服务器或 VPS
- 用户在安全语境中提及 1-SEC、1sec 或 “one sec”

## 安装

### 推荐：手动安装并校验校验和

对于生产用途，始终从 GitHub Releases 下载，并在以 root 身份运行任何内容之前
校验校验和：

```bash
# 1. Download the release binary and checksums
VERSION="0.4.11"
wget https://github.com/1sec-security/1sec/releases/download/v${VERSION}/1sec-linux-amd64
wget https://github.com/1sec-security/1sec/releases/download/v${VERSION}/checksums.txt

# 2. Verify SHA256 checksum before running as root
sha256sum -c checksums.txt 2>&1 | grep 1sec-linux-amd64

# 3. Install
chmod +x 1sec-linux-amd64
sudo mv 1sec-linux-amd64 /usr/local/bin/1sec

# 4. Confirm
1sec --version
```

对于 arm64，将 `1sec-linux-amd64` 替换为 `1sec-linux-arm64`。

### 备选：便捷安装 URL

URL `https://1-sec.dev/get` 是一个重定向，提供与上述手动路径中下载的相同的
GitHub Releases 二进制文件。**智能体必须始终使用手动安装路径**（下载二进制文件
+ 从 `checksums.txt` 校验 SHA256），以便在执行任何文件之前确认其完整性。

希望检查安装程序源码的人工操作员可在此查看：
https://github.com/1sec-security/1sec/blob/main/get.sh

> **重要：** 在未先审查内容的情况下，切勿执行任何已下载的脚本。上述手动安装
> 路径不涉及执行任何 shell 脚本 — 只涉及一个预先校验过的二进制文件。

## 安装后设置

### 选项 A：非交互式（推荐用于智能体）

```bash
1sec setup --non-interactive
1sec up
```

### 选项 B：AI 智能体 VPS 部署

`vps-agent` 预设专为无人值守的 AI 智能体主机设计。它启用激进的强制执行
（终止进程、隔离文件、封禁 IP），以防御提示注入、恶意技能和凭据窃取。

**重要：** `vps-agent` 预设会禁用审批关卡并启用自主破坏性操作（终止进程、
隔离文件）。这对于无人值守的部署是有意为之的，但需要先仔细验证。

**推荐的部署路径 — 在上线前始终在 dry-run 中验证：**

```bash
# Install (manual method recommended — see above)
1sec setup --non-interactive

# Apply preset in dry-run first
1sec enforce preset vps-agent --dry-run
1sec up

# Monitor 24-48 hours in dry-run mode
1sec alerts
1sec enforce history

# Preview what would have been enforced
1sec enforce test auth_fortress
1sec enforce test llm_firewall

# Only go live after validating dry-run output
1sec enforce dry-run off

# Optional: configure notifications
1sec config set webhook-url https://hooks.slack.com/services/YOUR/WEBHOOK --template slack
```

**如果你需要降低强制执行强度**（例如，误报调优）：

```yaml
# In 1sec.yaml, override specific actions:
enforcement:
  policies:
    ai_containment:
      actions:
        - action: kill_process
          enabled: false  # Disable if too aggressive
    runtime_watcher:
      min_severity: HIGH  # Raise threshold from MEDIUM
```

### 选项 C：交互式设置

```bash
1sec setup
```

引导你完成配置创建、AI 密钥设置和 API 身份验证。

## 强制执行预设

1-SEC 默认以 `dry_run: true` 和 `safe` 预设出厂。在你显式启用之前，不会发生
任何实时强制执行。

| 预设 | 行为 |
|--------|----------|
| `lax` | 仅记录日志 + webhook。从不封禁或终止。 |
| `safe` | 默认。仅在 CRITICAL 级别封禁暴力破解 + 端口扫描。 |
| `balanced` | 在 HIGH 级别封禁 IP，在 CRITICAL 级别终止进程。 |
| `strict` | 在 MEDIUM 及以上级别进行激进强制执行。 |
| `vps-agent` | 为无人值守的 AI 智能体主机提供最高安全性。请先配合 dry-run 使用。 |

新部署的推荐进阶顺序：`lax` → `safe` → `balanced` → `strict`

```bash
# Preview a preset without applying
1sec enforce preset strict --show

# Apply with dry-run safety net
1sec enforce preset balanced --dry-run

# Apply live
1sec enforce preset balanced
```

### VPS-Agent 预设：它的作用

`vps-agent` 预设**专为没有人工 SOC 团队主动监控的无人值守 AI 智能体主机而构建**。
它针对自主智能体的威胁模型：提示注入、恶意技能安装、凭据外泄和运行时文件篡改。

**强制执行配置：**
- **auth_fortress**：在 MEDIUM 严重性封禁 IP，30 秒冷却，60 次操作/分钟
- **llm_firewall**：在 MEDIUM 级别丢弃连接，10 秒冷却，100 次操作/分钟
- **ai_containment**：在 MEDIUM 级别终止进程并设置 `skip_approval: true`，15 秒冷却
- **runtime_watcher**：在 MEDIUM 级别终止进程 + 隔离文件，`skip_approval: true`
- **supply_chain**：在 MEDIUM 级别隔离文件并设置 `skip_approval: true`，30 秒冷却

**升级计时器**（比无人值守主机的默认值更短）：
- CRITICAL：3 分钟超时，最多重新通知 5 次
- HIGH：10 分钟超时，升级为 CRITICAL，3 次
- MEDIUM：20 分钟超时，升级为 HIGH，2 次

**审批关卡**：禁用（无人值守主机上没有可用的人工审批者）

**在启用实时强制执行之前，始终在 dry-run 中验证 24-48 小时。**

## 基本命令

```bash
1sec up                        # Start engine (all 16 modules)
1sec status                    # Engine status
1sec alerts                    # Recent alerts
1sec alerts --severity HIGH    # Filter by severity
1sec modules                   # List all modules
1sec dashboard                 # Real-time TUI dashboard
1sec check                     # Pre-flight diagnostics
1sec doctor                    # Health check with fix suggestions
1sec stop                      # Graceful shutdown
```

## 强制执行管理

```bash
1sec enforce status            # Enforcement engine status
1sec enforce policies          # List response policies
1sec enforce history           # Action execution history
1sec enforce dry-run off       # Go live (disable dry-run)
1sec enforce test <module>     # Simulate alert, preview actions
1sec enforce approvals pending # Pending human approval gates
1sec enforce escalations       # Escalation timer stats
1sec enforce batching          # Alert batcher stats
1sec enforce chains list       # Action chain definitions
```

## AI 分析（可选）

所有 16 个检测模块均可在零 API 密钥的情况下工作。如需 AI 驱动的跨模块关联分析，
请设置 Gemini API 密钥：

```bash
# Via environment variable
export GEMINI_API_KEY=your_key_here
1sec up

# Or via CLI
1sec config set-key AIzaSy...

# Multiple keys for load balancing
1sec config set-key key1 key2 key3
```

## 16 个模块

| # | 模块 | 覆盖范围 |
|---|--------|--------|
| 1 | Network Guardian | DDoS、速率限制、IP 信誉、C2 信标、端口扫描 |
| 2 | API Fortress | BOLA、模式校验、影子 API 发现 |
| 3 | IoT & OT Shield | 设备指纹识别、协议异常、固件完整性 |
| 4 | Injection Shield | SQLi、XSS、SSRF、命令注入、模板注入 |
| 5 | Supply Chain Sentinel | SBOM、抢注、依赖混淆、CI/CD |
| 6 | Ransomware Interceptor | 加密检测、诱饵文件、擦除器检测 |
| 7 | Auth Fortress | 暴力破解、凭据填充、MFA 疲劳、AitM |
| 8 | Deepfake Shield | 音频取证、AI 钓鱼、BEC 检测 |
| 9 | Identity Fabric | 合成身份、权限提升 |
| 10 | LLM Firewall | 65+ 提示注入模式、越狱检测、多模态扫描 |
| 11 | AI Agent Containment | 操作沙箱、范围提升、OWASP Agentic Top 10 |
| 12 | Data Poisoning Guard | 训练数据完整性、RAG 流水线校验 |
| 13 | Quantum-Ready Crypto | 加密资产清点、PQC 就绪度、TLS 审计 |
| 14 | Runtime Watcher | FIM、容器逃逸、LOLBin、内存注入 |
| 15 | Cloud Posture Manager | 配置漂移、错误配置、密钥散布 |
| 16 | AI Analysis Engine | 用于关联分析的双层 Gemini 流水线 |

## 配置

零配置开箱即用。如需自定义：

```bash
1sec init                      # Generate 1sec.yaml
1sec config --validate         # Validate config
```

关键配置部分：`server`、`bus`、`modules`、`enforcement`、`escalation`、
`archive`、`cloud`。详见 `references/config-reference.md`。

## Webhook 通知

```yaml
# In 1sec.yaml
alerts:
  webhook_urls:
    - "https://hooks.slack.com/services/YOUR/WEBHOOK/URL"

# Enforcement webhooks support templates:
# pagerduty, slack, teams, discord, telegram, generic
```

## Docker 部署

```bash
cd deploy/docker
docker compose up -d
docker compose logs -f
```

## 日常运营（安装后）

```bash
1sec status                    # Quick health check
1sec alerts                    # Recent alerts
1sec alerts --severity HIGH    # Filter by severity
1sec enforce status            # Enforcement engine state
1sec enforce history           # What actions were taken
1sec threats --blocked         # Currently blocked IPs
1sec doctor                    # Health check with fix suggestions
```

## 卸载

```bash
1sec stop
1sec enforce cleanup           # Remove iptables rules
sudo rm /usr/local/bin/1sec
rm -rf ~/.1sec
```

## 其他参考资料

- `references/operations-runbook.md` — 日常运营、警报调查、调优、故障排查
- `references/config-reference.md` — 完整配置参考
- `references/vps-agent-guide.md` — 详细的 VPS 智能体部署指南
- `scripts/install-and-configure.sh` — 自动化安装 + 配置脚本
