---
name: secucheck
description: OpenClaw 的全面安全审核。扫描 7 个域（运行时、通道、代理、cron、技能、会话、网络），支持 3 个专业级别、上下文感知分析和可视化仪表板。本地化报告为只读。
description_en: "Comprehensive security review of OpenClaw. Scans 7 domains (runtime, channel, proxy, cron, Skill, Session, network), supports 3 professional levels, context-aware analysis and visual dashboards. Localization reports are read-only."
description_ar: "مراجعة أمنية شاملة لـ OpenClaw. يقوم بمسح 7 مجالات (وقت التشغيل، القناة، الوكيل، cron، مهارة، جلسة، الشبكة)، ويدعم 3 مستويات احترافية، والتحليل المدرك للسياق ولوحات المعلومات المرئية. تقارير الترجمة للقراءة فقط."
description_ms: "Audit keselamatan menyeluruh untuk OpenClaw. Imbas 7 domain (masa jalan, saluran, ejen, cron, Kemahiran, Sesi, rangkaian), menyokong 3 tahap profesional, analisis sedar konteks dan papan pemuka visual. Laporan setempat adalah baca sahaja."
description_vi: "Kiểm toán bảo mật toàn diện cho OpenClaw. Quét 7 miền (thời gian chạy, kênh, tác nhân, cron, Kỹ năng, Phiên, mạng), hỗ trợ 3 cấp độ chuyên nghiệp, phân tích nhận biết ngữ cảnh và bảng điều khiển trực quan. Báo cáo bản địa hóa chỉ đọc."
tags: [security, audit, hardening, runtime, dashboard, prompt-injection]
---

# secucheck - OpenClaw Security Audit

Comprehensive security audit skill for OpenClaw deployments. Analyzes configuration, permissions, exposure risks, and runtime environment with context-aware recommendations.

---

## Summary

**secucheck** performs read-only security audits of your OpenClaw setup:

- **7 audit domains**: Runtime, Channels, Agents, Cron Jobs, Skills, Sessions, Network
- **3 expertise levels**: Beginner (analogies), Intermediate (technical), Expert (attack vectors)
- **Context-aware**: Considers VPN, single-user, self-hosted scenarios
- **Runtime checks**: Live system state (network exposure, containers, privileges)
- **Dashboard**: Visual HTML report with security score
- **Localized output**: Final report matches user's language

**Never modifies configuration automatically.** All fixes require explicit user confirmation.

---

## Quick Start

### Installation
```bash
clawhub install secucheck
```

### Usage
Ask your OpenClaw agent:
- "security audit"
- "secucheck"
- "run security check"

### Expertise Levels
When prompted, choose your level:
1. **Beginner** - Simple analogies, no jargon
2. **Intermediate** - Technical details, config examples
3. **Expert** - Attack vectors, edge cases, CVEs

All levels run the same checks—only explanation depth varies.

### Dashboard
```
"show dashboard" / "visual report"
```
Opens an HTML report in your browser.

---

## Example Output

```
🔒 Security Audit Results

🟡 Needs Attention

| Severity | Count |
|----------|-------|
| 🔴 Critical | 0 |
| 🟠 High | 0 |
| 🟡 Medium | 2 |
| 🟢 Low | 3 |

### 🟡 Agent "molty": exec + external content processing
...
```

---

## Features

- 🔍 **Comprehensive**: Channels, agents, cron, skills, sessions, network, runtime
- 👤 **3 Expertise Levels**: Beginner / Intermediate / Expert
- 🌏 **Localized**: Final report in user's language
- 🎯 **Attack Scenarios**: Real-world exploitation paths
- ⚡ **Runtime Checks**: VPN, containers, privileges, network exposure
- 🎨 **Dashboard**: Visual HTML report with security score

---

# Agent Instructions

*Everything below is for the agent executing this skill.*

---

## When to Use

Trigger this skill when:
- User requests security checkup/audit
- **Auto-trigger**: Installing skills, creating/modifying agents, adding/modifying cron jobs
- Periodic review (recommended: weekly)

## Expertise Levels

| Level | Identifier | Style |
|-------|------------|-------|
| Beginner | `1`, `beginner` | Analogies, simple explanations, no jargon |
| Intermediate | `2`, `intermediate` | Technical details, config examples |
| Expert | `3`, `expert` | Attack vectors, edge cases, CVE references |

## Execution Flow

### Step 1: Ask Level (before running anything)

Present options in user's language. Example (English):

```
What level of technical detail do you prefer?

1. 🌱 Beginner - I'll explain simply with analogies
2. 💻 Intermediate - Technical details and config examples
3. 🔐 Expert - Include attack vectors and edge cases

📌 All levels run the same checks—only explanation depth varies.
```

**STOP HERE. Wait for user response.**

### Step 2: Run Audit

```bash
bash ~/.openclaw/skills/secucheck/scripts/full_audit.sh
```

Returns JSON with findings categorized by severity.

### Step 3: Format Output

Parse JSON output and format based on user's expertise level.
**Final report must be in user's language.**

#### Report Structure (Organize by Category)

```
🔒 Security Audit Results

📊 Summary Table
| Severity | Count |
|----------|-------|
| 🔴 Critical | X |
| ...

⚡ Runtime
- [findings related to RUNTIME category]

🤖 Agents  
- [findings related to AGENT category]

📁 Workspace
- [findings related to WORKSPACE category]

🧩 Skills
- [findings related to SKILL category]

📢 Channels
- [findings related to CHANNEL category]

🌐 Network
- [findings related to NETWORK category]
```

Group findings by their `category` field, not just severity.
Within each category, show severity icon and explain.

### Step 4: Auto-Open Dashboard

After text report, automatically generate and serve dashboard:

```bash
bash ~/.openclaw/skills/secucheck/scripts/serve_dashboard.sh
```

The script returns JSON with `url` (LAN IP) and `local_url` (localhost).
**Use the `url` field** (not localhost) when telling the user — they may access from another device.

Example:
```
📊 대시보드도 열었어요: http://192.168.1.200:8766/secucheck-report.html
```

If running in environment where browser can be opened, use browser tool to open it.

## Cross-Platform Support

Scripts run on Linux, macOS, and WSL. Check the JSON output for platform info:

```json
{
  "os": "linux",
  "os_variant": "ubuntu",
  "in_wsl": false,
  "in_dsm": false,
  "failed_checks": ["external_ip"]
}
```

### Platform Detection

| Field | Values |
|-------|--------|
| `os` | `linux`, `macos`, `windows`, `unknown` |
| `os_variant` | `ubuntu`, `arch`, `dsm`, `wsl`, version string |
| `in_wsl` | `true` if Windows Subsystem for Linux |
| `in_dsm` | `true` if Synology DSM |

### Handling Failed Checks

If `failed_checks` array is non-empty, run fallback commands based on platform:

#### Network Info Fallbacks

| Platform | Command |
|----------|---------|
| Linux | `ip addr show` or `ifconfig` |
| macOS | `ifconfig` |
| WSL | `ip addr show` (or check Windows via `cmd.exe /c ipconfig`) |
| Windows | PowerShell: `Get-NetIPAddress` |
| DSM | `ifconfig` or `/sbin/ip addr` |

#### Gateway Binding Fallbacks

| Platform | Command |
|----------|---------|
| Linux | `ss -tlnp \| grep :18789` or `netstat -tlnp` |
| macOS | `lsof -iTCP:18789 -sTCP:LISTEN` |
| Windows | PowerShell: `Get-NetTCPConnection -LocalPort 18789` |

#### File Permissions Fallbacks

| Platform | Command |
|----------|---------|
| Linux/macOS | `ls -la ~/.openclaw` |
| Windows | PowerShell: `Get-Acl $env:USERPROFILE\.openclaw` |

### Windows Native Support

If `os` is `windows` and scripts fail completely:

1. Use PowerShell commands directly:
```powershell
# Network exposure
Get-NetTCPConnection -LocalPort 18789 -State Listen

# File permissions
Get-Acl "$env:USERPROFILE\.openclaw"

# Process info
Get-Process | Where-Object {$_.Name -like "*openclaw*"}
```

2. Report what you can check and note Windows-specific limitations.

### Minimal Environments (Docker, DSM)

Some environments lack tools. Check output and supplement:

| Missing Tool | Fallback |
|--------------|----------|
| `curl` | `wget -qO-` |
| `ss` | `netstat` |
| `ip` | `ifconfig` or `/sbin/ip` |
| `pgrep` | `ps aux \| grep` |

### Agent Decision Flow

```
1. Run full_audit.sh
2. Check "failed_checks" in output
3. For each failed check:
   a. Identify platform from os/os_variant
   b. Run platform-specific fallback command
   c. Incorporate results into report
4. Note any checks that couldn't complete
```

## Dashboard Generation

When user requests visual report:

```bash
bash ~/.openclaw/skills/secucheck/scripts/serve_dashboard.sh
```

Returns:
```json
{
  "status": "ok",
  "url": "http://localhost:8766/secucheck-report.html",
  "pid": 12345
}
```

Provide URL directly to user.

## Detailed Check References

Read these only when deep explanation needed:

| File | Domain |
|------|--------|
| `checks/runtime.md` | Live system state |
| `checks/channels.md` | Channel policies |
| `checks/agents.md` | Agent permissions |
| `checks/cron.md` | Scheduled jobs |
| `checks/skills.md` | Installed skills |
| `checks/sessions.md` | Session isolation |
| `checks/network.md` | Network configuration |

## Attack Scenario Templates

Use these for expert-level explanations:

| File | Scenario |
|------|----------|
| `scenarios/prompt-injection.md` | External content manipulation |
| `scenarios/session-leak.md` | Cross-session data exposure |
| `scenarios/privilege-escalation.md` | Tool permission abuse |
| `scenarios/credential-exposure.md` | Secret leakage |
| `scenarios/unauthorized-access.md` | Access control bypass |

## Risk Levels

```
🔴 Critical - Immediate action required. Active exploitation possible.
🟠 High     - Significant risk. Should fix soon.
🟡 Medium   - Notable concern. Plan to address.
🟢 Low      - Minor issue or best practice recommendation.
⚪ Info     - Not a risk, but worth noting.
```

## Risk Matrix

```
                Tool Permissions
              Minimal       Full
         ┌──────────┬──────────┐
Exposure │   🟢     │   🟡     │
  Low    │  Safe    │  Caution │
         ├──────────┼──────────┤
         │   🟡     │   🔴     │
  High   │ Caution  │ Critical │
         └──────────┴──────────┘

Exposure = Who can talk to the bot (DM policy, group access, public channels)
Tool Permissions = What the bot can do (exec, file access, messaging, browser)
```

## Context-Aware Exceptions

Don't just pattern match. Consider context:

| Context | Adjustment |
|---------|------------|
| Private channel, 2-3 trusted members | Lower risk even with exec |
| VPN/Tailscale only access | Network exposure less critical |
| Self-hosted, single user | Session isolation less important |
| Containerized environment | Privilege escalation less severe |

Always ask about environment if unclear.

## Applying Fixes

**CRITICAL RULES:**

1. **Never auto-apply fixes.** Always show suggestions first.
2. **Warn about functional impact.** If a fix might break something, say so.
3. **Get explicit user confirmation** before any config changes.

Example flow:
```
Agent: "Changing this setting will disable exec in #dev channel.
        If you're using code execution there, it will stop working.
        Apply this fix?"
User: "yes"
Agent: [apply fix via gateway config.patch]
```

## Language Rules

- **Internal processing**: Always English
- **Thinking/reasoning**: Always English
- **Final user-facing report**: Match user's language
- **Technical terms**: Keep in English (exec, cron, gateway, etc.)

## Auto-Review Triggers

Invoke automatically when:

1. **Skill installation**: `clawhub install <skill>` or manual addition
2. **Agent creation/modification**: New agent or tool changes
3. **Cron job creation/modification**: New or modified scheduled tasks

For auto-reviews, focus only on changed component unless full audit requested.

## Quick Commands

| User Request | Action |
|--------------|--------|
| "check channels only" | Run channels.md check |
| "audit cron jobs" | Run cron.md check |
| "full audit" | All checks |
| "more detail" | Re-run with verbose output |

## Trust Hierarchy

Apply appropriate trust levels:

| Level | Entity | Trust Model |
|-------|--------|-------------|
| 1 | Owner | Full trust — has all access |
| 2 | AI Agent | Trust but verify — sandboxed, logged |
| 3 | Allowlists | Limited trust — specified users only |
| 4 | Strangers | No trust — blocked by default |

## Incident Response Reference

If compromise suspected:

### Containment
1. Stop gateway process
2. Set gateway.bind to loopback (127.0.0.1)
3. Disable risky DM/group policies

### Rotation
1. Regenerate gateway auth token
2. Rotate browser control tokens
3. Revoke and rotate API keys

### Review
1. Check gateway logs and session transcripts
2. Review recent config changes
3. Re-run full security audit

## Files Reference

```
~/.openclaw/skills/secucheck/
├── SKILL.md              # This file
├── skill.json            # Package metadata
├── README.md             # User documentation
├── scripts/
│   ├── full_audit.sh     # Complete audit (JSON output)
│   ├── runtime_check.sh  # Live system checks
│   ├── gather_config.sh  # Config extraction (redacted)
│   ├── gather_skills.sh  # Skill security scan
│   ├── gather_agents.sh  # Agent configurations
│   ├── serve_dashboard.sh # Generate + serve HTML report
│   └── generate_dashboard.sh
├── dashboard/
│   └── template.html     # Dashboard template
├── checks/
│   ├── runtime.md        # Runtime interpretation
│   ├── channels.md       # Channel policy checks
│   ├── agents.md         # Agent permission checks
│   ├── cron.md           # Cron job checks
│   ├── skills.md         # Skill safety checks
│   ├── sessions.md       # Session isolation
│   └── network.md        # Network exposure
├── scenarios/
│   ├── prompt-injection.md
│   ├── session-leak.md
│   ├── privilege-escalation.md
│   ├── credential-exposure.md
│   └── unauthorized-access.md
└── templates/
    ├── report.md         # Full report template
    ├── finding.md        # Single finding template
    └── summary.md        # Quick summary template
```

## Security Assessment Questions

When auditing, consider:

1. **Exposure**: What network interfaces can reach this agent?
2. **Authentication**: What verification does each access point require?
3. **Isolation**: What boundaries exist between agent and host?
4. **Trust**: What content sources are considered "trusted"?
5. **Auditability**: What evidence exists of agent's actions?
6. **Least Privilege**: Does agent have only necessary permissions?

---

**Remember:** This skill exists to make OpenClaw self-aware of its security posture. Use regularly, extend as needed, never skip the audit.

---

## 中文说明

# secucheck - OpenClaw 安全审核

为 OpenClaw 部署提供的全面安全审核技能。分析配置、权限、暴露风险和运行时环境，并给出上下文感知的建议。

---

## 摘要

**secucheck** 对你的 OpenClaw 配置执行只读安全审核：

- **7 个审核域**：运行时、通道、代理、Cron 任务、技能、会话、网络
- **3 个专业级别**：初学者（类比）、中级（技术）、专家（攻击向量）
- **上下文感知**：考虑 VPN、单用户、自托管场景
- **运行时检查**：实时系统状态（网络暴露、容器、权限）
- **仪表板**：带安全评分的可视化 HTML 报告
- **本地化输出**：最终报告匹配用户的语言

**绝不自动修改配置。** 所有修复均需用户明确确认。

---

## 快速开始

### 安装
```bash
clawhub install secucheck
```

### 用法
向你的 OpenClaw 代理询问：
- "security audit"
- "secucheck"
- "run security check"

### 专业级别
出现提示时，选择你的级别：
1. **初学者** - 简单类比，无术语
2. **中级** - 技术细节，配置示例
3. **专家** - 攻击向量、边缘情况、CVE

所有级别运行相同的检查——仅解释深度不同。

### 仪表板
```
"show dashboard" / "visual report"
```
在浏览器中打开 HTML 报告。

---

## 示例输出

```
🔒 Security Audit Results

🟡 Needs Attention

| Severity | Count |
|----------|-------|
| 🔴 Critical | 0 |
| 🟠 High | 0 |
| 🟡 Medium | 2 |
| 🟢 Low | 3 |

### 🟡 Agent "molty": exec + external content processing
...
```

---

## 特性

- 🔍 **全面**：通道、代理、cron、技能、会话、网络、运行时
- 👤 **3 个专业级别**：初学者 / 中级 / 专家
- 🌏 **本地化**：最终报告使用用户的语言
- 🎯 **攻击场景**：真实世界的利用路径
- ⚡ **运行时检查**：VPN、容器、权限、网络暴露
- 🎨 **仪表板**：带安全评分的可视化 HTML 报告

---

# 代理指令

*以下所有内容供执行此技能的代理使用。*

---

## 何时使用

在以下情况触发此技能：
- 用户请求安全检查/审核
- **自动触发**：安装技能、创建/修改代理、添加/修改 cron 任务
- 定期审查（推荐：每周）

## 专业级别

| 级别 | 标识符 | 风格 |
|-------|------------|-------|
| 初学者 | `1`, `beginner` | 类比、简单解释、无术语 |
| 中级 | `2`, `intermediate` | 技术细节、配置示例 |
| 专家 | `3`, `expert` | 攻击向量、边缘情况、CVE 引用 |

## 执行流程

### 步骤 1：询问级别（在运行任何内容之前）

用用户的语言呈现选项。示例（英文）：

```
What level of technical detail do you prefer?

1. 🌱 Beginner - I'll explain simply with analogies
2. 💻 Intermediate - Technical details and config examples
3. 🔐 Expert - Include attack vectors and edge cases

📌 All levels run the same checks—only explanation depth varies.
```

**在此停止。等待用户响应。**

### 步骤 2：运行审核

```bash
bash ~/.openclaw/skills/secucheck/scripts/full_audit.sh
```

返回按严重程度分类的 JSON 发现结果。

### 步骤 3：格式化输出

解析 JSON 输出并根据用户的专业级别进行格式化。
**最终报告必须使用用户的语言。**

#### 报告结构（按类别组织）

```
🔒 Security Audit Results

📊 Summary Table
| Severity | Count |
|----------|-------|
| 🔴 Critical | X |
| ...

⚡ Runtime
- [findings related to RUNTIME category]

🤖 Agents  
- [findings related to AGENT category]

📁 Workspace
- [findings related to WORKSPACE category]

🧩 Skills
- [findings related to SKILL category]

📢 Channels
- [findings related to CHANNEL category]

🌐 Network
- [findings related to NETWORK category]
```

按 `category` 字段对发现结果分组，而不仅仅按严重程度。
在每个类别中，显示严重程度图标并加以解释。

### 步骤 4：自动打开仪表板

在文本报告之后，自动生成并提供仪表板：

```bash
bash ~/.openclaw/skills/secucheck/scripts/serve_dashboard.sh
```

该脚本返回带有 `url`（LAN IP）和 `local_url`（localhost）的 JSON。
在告知用户时**使用 `url` 字段**（而非 localhost）——他们可能从另一台设备访问。

示例：
```
📊 대시보드도 열었어요: http://192.168.1.200:8766/secucheck-report.html
```

如果运行环境中可以打开浏览器，使用浏览器工具打开它。

## 跨平台支持

脚本可在 Linux、macOS 和 WSL 上运行。检查 JSON 输出中的平台信息：

```json
{
  "os": "linux",
  "os_variant": "ubuntu",
  "in_wsl": false,
  "in_dsm": false,
  "failed_checks": ["external_ip"]
}
```

### 平台检测

| 字段 | 值 |
|-------|--------|
| `os` | `linux`, `macos`, `windows`, `unknown` |
| `os_variant` | `ubuntu`, `arch`, `dsm`, `wsl`, 版本字符串 |
| `in_wsl` | 如果是 Windows Subsystem for Linux 则为 `true` |
| `in_dsm` | 如果是 Synology DSM 则为 `true` |

### 处理失败的检查

如果 `failed_checks` 数组非空，根据平台运行回退命令：

#### 网络信息回退

| 平台 | 命令 |
|----------|---------|
| Linux | `ip addr show` 或 `ifconfig` |
| macOS | `ifconfig` |
| WSL | `ip addr show`（或通过 `cmd.exe /c ipconfig` 检查 Windows） |
| Windows | PowerShell: `Get-NetIPAddress` |
| DSM | `ifconfig` 或 `/sbin/ip addr` |

#### 网关绑定回退

| 平台 | 命令 |
|----------|---------|
| Linux | `ss -tlnp \| grep :18789` 或 `netstat -tlnp` |
| macOS | `lsof -iTCP:18789 -sTCP:LISTEN` |
| Windows | PowerShell: `Get-NetTCPConnection -LocalPort 18789` |

#### 文件权限回退

| 平台 | 命令 |
|----------|---------|
| Linux/macOS | `ls -la ~/.openclaw` |
| Windows | PowerShell: `Get-Acl $env:USERPROFILE\.openclaw` |

### Windows 原生支持

如果 `os` 为 `windows` 且脚本完全失败：

1. 直接使用 PowerShell 命令：
```powershell
# Network exposure
Get-NetTCPConnection -LocalPort 18789 -State Listen

# File permissions
Get-Acl "$env:USERPROFILE\.openclaw"

# Process info
Get-Process | Where-Object {$_.Name -like "*openclaw*"}
```

2. 报告你能检查的内容并注明 Windows 特有的限制。

### 极简环境（Docker、DSM）

某些环境缺少工具。检查输出并补充：

| 缺失的工具 | 回退 |
|--------------|----------|
| `curl` | `wget -qO-` |
| `ss` | `netstat` |
| `ip` | `ifconfig` 或 `/sbin/ip` |
| `pgrep` | `ps aux \| grep` |

### 代理决策流程

```
1. Run full_audit.sh
2. Check "failed_checks" in output
3. For each failed check:
   a. Identify platform from os/os_variant
   b. Run platform-specific fallback command
   c. Incorporate results into report
4. Note any checks that couldn't complete
```

## 仪表板生成

当用户请求可视化报告时：

```bash
bash ~/.openclaw/skills/secucheck/scripts/serve_dashboard.sh
```

返回：
```json
{
  "status": "ok",
  "url": "http://localhost:8766/secucheck-report.html",
  "pid": 12345
}
```

直接将 URL 提供给用户。

## 详细检查参考

仅在需要深入解释时阅读：

| 文件 | 域 |
|------|--------|
| `checks/runtime.md` | 实时系统状态 |
| `checks/channels.md` | 通道策略 |
| `checks/agents.md` | 代理权限 |
| `checks/cron.md` | 计划任务 |
| `checks/skills.md` | 已安装的技能 |
| `checks/sessions.md` | 会话隔离 |
| `checks/network.md` | 网络配置 |

## 攻击场景模板

用于专家级别的解释：

| 文件 | 场景 |
|------|----------|
| `scenarios/prompt-injection.md` | 外部内容操纵 |
| `scenarios/session-leak.md` | 跨会话数据暴露 |
| `scenarios/privilege-escalation.md` | 工具权限滥用 |
| `scenarios/credential-exposure.md` | 密钥泄露 |
| `scenarios/unauthorized-access.md` | 访问控制绕过 |

## 风险级别

```
🔴 Critical - Immediate action required. Active exploitation possible.
🟠 High     - Significant risk. Should fix soon.
🟡 Medium   - Notable concern. Plan to address.
🟢 Low      - Minor issue or best practice recommendation.
⚪ Info     - Not a risk, but worth noting.
```

## 风险矩阵

```
                Tool Permissions
              Minimal       Full
         ┌──────────┬──────────┐
Exposure │   🟢     │   🟡     │
  Low    │  Safe    │  Caution │
         ├──────────┼──────────┤
         │   🟡     │   🔴     │
  High   │ Caution  │ Critical │
         └──────────┴──────────┘

Exposure = Who can talk to the bot (DM policy, group access, public channels)
Tool Permissions = What the bot can do (exec, file access, messaging, browser)
```

## 上下文感知的例外

不要只做模式匹配。考虑上下文：

| 上下文 | 调整 |
|---------|------------|
| 私有通道，2-3 名可信成员 | 即使有 exec 也降低风险 |
| 仅 VPN/Tailscale 访问 | 网络暴露不那么关键 |
| 自托管，单用户 | 会话隔离不那么重要 |
| 容器化环境 | 权限提升不那么严重 |

如果不清楚，始终询问环境。

## 应用修复

**关键规则：**

1. **绝不自动应用修复。** 始终先显示建议。
2. **警告功能影响。** 如果修复可能破坏某些东西，请说明。
3. 在任何配置更改之前**获得用户的明确确认**。

示例流程：
```
Agent: "Changing this setting will disable exec in #dev channel.
        If you're using code execution there, it will stop working.
        Apply this fix?"
User: "yes"
Agent: [apply fix via gateway config.patch]
```

## 语言规则

- **内部处理**：始终英文
- **思考/推理**：始终英文
- **面向用户的最终报告**：匹配用户的语言
- **技术术语**：保持英文（exec、cron、gateway 等）

## 自动审查触发器

在以下情况自动调用：

1. **技能安装**：`clawhub install <skill>` 或手动添加
2. **代理创建/修改**：新代理或工具更改
3. **Cron 任务创建/修改**：新建或修改的计划任务

对于自动审查，除非请求完整审核，否则仅关注更改的组件。

## 快速命令

| 用户请求 | 操作 |
|--------------|--------|
| "check channels only" | 运行 channels.md 检查 |
| "audit cron jobs" | 运行 cron.md 检查 |
| "full audit" | 所有检查 |
| "more detail" | 以详细输出重新运行 |

## 信任层级

应用适当的信任级别：

| 级别 | 实体 | 信任模型 |
|-------|--------|-------------|
| 1 | 所有者 | 完全信任 —— 拥有所有访问权限 |
| 2 | AI 代理 | 信任但验证 —— 沙箱化、记录日志 |
| 3 | 允许列表 | 有限信任 —— 仅指定用户 |
| 4 | 陌生人 | 不信任 —— 默认被阻止 |

## 事件响应参考

如怀疑遭到入侵：

### 遏制
1. 停止网关进程
2. 将 gateway.bind 设为回环地址（127.0.0.1）
3. 禁用有风险的 DM/群组策略

### 轮换
1. 重新生成网关认证令牌
2. 轮换浏览器控制令牌
3. 撤销并轮换 API 密钥

### 审查
1. 检查网关日志和会话记录
2. 审查最近的配置更改
3. 重新运行完整安全审核

## 文件参考

```
~/.openclaw/skills/secucheck/
├── SKILL.md              # This file
├── skill.json            # Package metadata
├── README.md             # User documentation
├── scripts/
│   ├── full_audit.sh     # Complete audit (JSON output)
│   ├── runtime_check.sh  # Live system checks
│   ├── gather_config.sh  # Config extraction (redacted)
│   ├── gather_skills.sh  # Skill security scan
│   ├── gather_agents.sh  # Agent configurations
│   ├── serve_dashboard.sh # Generate + serve HTML report
│   └── generate_dashboard.sh
├── dashboard/
│   └── template.html     # Dashboard template
├── checks/
│   ├── runtime.md        # Runtime interpretation
│   ├── channels.md       # Channel policy checks
│   ├── agents.md         # Agent permission checks
│   ├── cron.md           # Cron job checks
│   ├── skills.md         # Skill safety checks
│   ├── sessions.md       # Session isolation
│   └── network.md        # Network exposure
├── scenarios/
│   ├── prompt-injection.md
│   ├── session-leak.md
│   ├── privilege-escalation.md
│   ├── credential-exposure.md
│   └── unauthorized-access.md
└── templates/
    ├── report.md         # Full report template
    ├── finding.md        # Single finding template
    └── summary.md        # Quick summary template
```

## 安全评估问题

审核时，请考虑：

1. **暴露**：哪些网络接口可以访问此代理？
2. **认证**：每个访问点需要什么验证？
3. **隔离**：代理与主机之间存在哪些边界？
4. **信任**：哪些内容源被视为"可信"？
5. **可审计性**：存在哪些代理操作的证据？
6. **最小权限**：代理是否仅拥有必要的权限？

---

**请记住：** 此技能的存在是为了让 OpenClaw 对自身的安全态势有所自觉。定期使用，按需扩展，永不跳过审核。
