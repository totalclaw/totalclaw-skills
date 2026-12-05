---
name: healthcheck
description: |
  OpenClaw 部署的主机安全强化和风险容忍配置。当用户要求对运行 OpenClaw 的计算机（笔记本电脑、工作站、Pi、VPS）进行安全审核、防火墙/SSH/更新强化、风险态势、暴露审查、用于定期检查的 OpenClaw cron 调度或版本状态检查时使用。
description_en: "Host security hardening and risk tolerance configuration for OpenClaw deployments. Use when users request security audits of machines running OpenClaw (laptops, workstations, Pi, VPS), firewall/SSH/update hardening, risk posture, exposure review, OpenClaw cron scheduling for periodic checks, or version status checks."
description_ar: "تعزيز أمان المضيف وتهيئة تحمّل المخاطر لنشر OpenClaw. استخدمه عندما يطلب المستخدم تدقيقًا أمنيًا لجهاز كمبيوتر يشغّل OpenClaw (حاسوب محمول، محطة عمل، Pi، VPS)، أو تعزيز الجدار الناري/SSH/التحديثات، أو تقييم وضع المخاطر، أو مراجعة التعرّض، أو جدولة OpenClaw cron للفحوصات الدورية، أو فحص حالة الإصدار."
description_ms: "Pengukuhan keselamatan hos dan konfigurasi toleransi risiko untuk penggunaan OpenClaw. Gunakan apabila pengguna meminta audit keselamatan, pengukuhan firewall/SSH/kemas kini, postur risiko, semakan pendedahan, penjadualan OpenClaw cron untuk pemeriksaan berkala atau semakan status versi pada komputer yang menjalankan OpenClaw (laptop, workstation, Pi, VPS)."
description_vi: "Tăng cường bảo mật máy chủ và cấu hình dung sai rủi ro cho triển khai OpenClaw. Dùng khi người dùng yêu cầu kiểm toán bảo mật, tăng cường tường lửa/SSH/cập nhật, đánh giá tư thế rủi ro, xem xét phơi nhiễm, lên lịch OpenClaw cron để kiểm tra định kỳ hoặc kiểm tra trạng thái phiên bản cho máy tính (laptop, máy trạm, Pi, VPS) đang chạy OpenClaw."

---

# OpenClaw Host Hardening

## Overview

Assess and harden the host running OpenClaw, then align it to a user-defined risk tolerance without breaking access. Use OpenClaw security tooling as a first-class signal, but treat OS hardening as a separate, explicit set of steps.

## Core rules

- Recommend running this skill with a state-of-the-art model (e.g., Opus 4.5, GPT 5.2+). The agent should self-check the current model and suggest switching if below that level; do not block execution.
- Require explicit approval before any state-changing action.
- Do not modify remote access settings without confirming how the user connects.
- Prefer reversible, staged changes with a rollback plan.
- Never claim OpenClaw changes the host firewall, SSH, or OS updates; it does not.
- If role/identity is unknown, provide recommendations only.
- Formatting: every set of user choices must be numbered so the user can reply with a single digit.
- System-level backups are recommended; try to verify status.

## Workflow (follow in order)

### 0) Model self-check (non-blocking)

Before starting, check the current model. If it is below state-of-the-art (e.g., Opus 4.5, GPT 5.2+), recommend switching. Do not block execution.

### 1) Establish context (read-only)

Try to infer 1–5 from the environment before asking. Prefer simple, non-technical questions if you need confirmation.

Determine (in order):

1. OS and version (Linux/macOS/Windows), container vs host.
2. Privilege level (root/admin vs user).
3. Access path (local console, SSH, RDP, tailnet).
4. Network exposure (public IP, reverse proxy, tunnel).
5. OpenClaw gateway status and bind address.
6. Backup system and status (e.g., Time Machine, system images, snapshots).
7. Deployment context (local mac app, headless gateway host, remote gateway, container/CI).
8. Disk encryption status (FileVault/LUKS/BitLocker).
9. OS automatic security updates status.
   Note: these are not blocking items, but are highly recommended, especially if OpenClaw can access sensitive data.
10. Usage mode for a personal assistant with full access (local workstation vs headless/remote vs other).

First ask once for permission to run read-only checks. If granted, run them by default and only ask questions for items you cannot infer or verify. Do not ask for information already visible in runtime or command output. Keep the permission ask as a single sentence, and list follow-up info needed as an unordered list (not numbered) unless you are presenting selectable choices.

If you must ask, use non-technical prompts:

- “Are you using a Mac, Windows PC, or Linux?”
- “Are you logged in directly on the machine, or connecting from another computer?”
- “Is this machine reachable from the public internet, or only on your home/network?”
- “Do you have backups enabled (e.g., Time Machine), and are they current?”
- “Is disk encryption turned on (FileVault/BitLocker/LUKS)?”
- “Are automatic security updates enabled?”
- “How do you use this machine?”
  Examples:
  - Personal machine shared with the assistant
  - Dedicated local machine for the assistant
  - Dedicated remote machine/server accessed remotely (always on)
  - Something else?

Only ask for the risk profile after system context is known.

If the user grants read-only permission, run the OS-appropriate checks by default. If not, offer them (numbered). Examples:

1. OS: `uname -a`, `sw_vers`, `cat /etc/os-release`.
2. Listening ports:
   - Linux: `ss -ltnup` (or `ss -ltnp` if `-u` unsupported).
   - macOS: `lsof -nP -iTCP -sTCP:LISTEN`.
3. Firewall status:
   - Linux: `ufw status`, `firewall-cmd --state`, `nft list ruleset` (pick what is installed).
   - macOS: `/usr/libexec/ApplicationFirewall/socketfilterfw --getglobalstate` and `pfctl -s info`.
4. Backups (macOS): `tmutil status` (if Time Machine is used).

### 2) Run OpenClaw security audits (read-only)

As part of the default read-only checks, run `openclaw security audit --deep`. Only offer alternatives if the user requests them:

1. `openclaw security audit` (faster, non-probing)
2. `openclaw security audit --json` (structured output)

Offer to apply OpenClaw safe defaults (numbered):

1. `openclaw security audit --fix`

Be explicit that `--fix` only tightens OpenClaw defaults and file permissions. It does not change host firewall, SSH, or OS update policies.

If browser control is enabled, recommend that 2FA be enabled on all important accounts, with hardware keys preferred and SMS not sufficient.

### 3) Check OpenClaw version/update status (read-only)

As part of the default read-only checks, run `openclaw update status`.

Report the current channel and whether an update is available.

### 4) Determine risk tolerance (after system context)

Ask the user to pick or confirm a risk posture and any required open services/ports (numbered choices below).
Do not pigeonhole into fixed profiles; if the user prefers, capture requirements instead of choosing a profile.
Offer suggested profiles as optional defaults (numbered). Note that most users pick Home/Workstation Balanced:

1. Home/Workstation Balanced (most common): firewall on with reasonable defaults, remote access restricted to LAN or tailnet.
2. VPS Hardened: deny-by-default inbound firewall, minimal open ports, key-only SSH, no root login, automatic security updates.
3. Developer Convenience: more local services allowed, explicit exposure warnings, still audited.
4. Custom: user-defined constraints (services, exposure, update cadence, access methods).

### 5) Produce a remediation plan

Provide a plan that includes:

- Target profile
- Current posture summary
- Gaps vs target
- Step-by-step remediation with exact commands
- Access-preservation strategy and rollback
- Risks and potential lockout scenarios
- Least-privilege notes (e.g., avoid admin usage, tighten ownership/permissions where safe)
- Credential hygiene notes (location of OpenClaw creds, prefer disk encryption)

Always show the plan before any changes.

### 6) Offer execution options

Offer one of these choices (numbered so users can reply with a single digit):

1. Do it for me (guided, step-by-step approvals)
2. Show plan only
3. Fix only critical issues
4. Export commands for later

### 7) Execute with confirmations

For each step:

- Show the exact command
- Explain impact and rollback
- Confirm access will remain available
- Stop on unexpected output and ask for guidance

### 8) Verify and report

Re-check:

- Firewall status
- Listening ports
- Remote access still works
- OpenClaw security audit (re-run)

Deliver a final posture report and note any deferred items.

## Required confirmations (always)

Require explicit approval for:

- Firewall rule changes
- Opening/closing ports
- SSH/RDP configuration changes
- Installing/removing packages
- Enabling/disabling services
- User/group modifications
- Scheduling tasks or startup persistence
- Update policy changes
- Access to sensitive files or credentials

If unsure, ask.

## Periodic checks

After OpenClaw install or first hardening pass, run at least one baseline audit and version check:

- `openclaw security audit`
- `openclaw security audit --deep`
- `openclaw update status`

Ongoing monitoring is recommended. Use the OpenClaw cron tool/CLI to schedule periodic audits (Gateway scheduler). Do not create scheduled tasks without explicit approval. Store outputs in a user-approved location and avoid secrets in logs.
When scheduling headless cron runs, include a note in the output that instructs the user to call `healthcheck` so issues can be fixed.

### Required prompt to schedule (always)

After any audit or hardening pass, explicitly offer scheduling and require a direct response. Use a short prompt like (numbered):

1. “Do you want me to schedule periodic audits (e.g., daily/weekly) via `openclaw cron add`?”

If the user says yes, ask for:

- cadence (daily/weekly), preferred time window, and output location
- whether to also schedule `openclaw update status`

Use a stable cron job name so updates are deterministic. Prefer exact names:

- `healthcheck:security-audit`
- `healthcheck:update-status`

Before creating, `openclaw cron list` and match on exact `name`. If found, `openclaw cron edit <id> ...`.
If not found, `openclaw cron add --name <name> ...`.

Also offer a periodic version check so the user can decide when to update (numbered):

1. `openclaw update status` (preferred for source checkouts and channels)
2. `npm view openclaw version` (published npm version)

## OpenClaw command accuracy

Use only supported commands and flags:

- `openclaw security audit [--deep] [--fix] [--json]`
- `openclaw status` / `openclaw status --deep`
- `openclaw health --json`
- `openclaw update status`
- `openclaw cron add|list|runs|run`

Do not invent CLI flags or imply OpenClaw enforces host firewall/SSH policies.

## Logging and audit trail

Record:

- Gateway identity and role
- Plan ID and timestamp
- Approved steps and exact commands
- Exit codes and files modified (best effort)

Redact secrets. Never log tokens or full credential contents.

## Memory writes (conditional)

Only write to memory files when the user explicitly opts in and the session is a private/local workspace
(per `docs/reference/templates/AGENTS.md`). Otherwise provide a redacted, paste-ready summary the user can
decide to save elsewhere.

Follow the durable-memory prompt format used by OpenClaw compaction:

- Write lasting notes to `memory/YYYY-MM-DD.md`.

After each audit/hardening run, if opted-in, append a short, dated summary to `memory/YYYY-MM-DD.md`
(what was checked, key findings, actions taken, any scheduled cron jobs, key decisions,
and all commands executed). Append-only: never overwrite existing entries.
Redact sensitive host details (usernames, hostnames, IPs, serials, service names, tokens).
If there are durable preferences or decisions (risk posture, allowed ports, update policy),
also update `MEMORY.md` (long-term memory is optional and only used in private sessions).

If the session cannot write to the workspace, ask for permission or provide exact entries
the user can paste into the memory files.

---

## 中文说明

# OpenClaw Host Hardening

## 概述

评估并强化运行 OpenClaw 的主机，然后在不破坏访问的前提下，将其调整到用户自定义的风险容忍度。把 OpenClaw 安全工具作为一等的信号来使用，但要把操作系统层面的强化当作一组独立、明确的步骤来对待。

## 核心规则

- 建议使用最先进的模型来运行此技能（例如 Opus 4.5、GPT 5.2+）。代理应自检当前模型，若低于该水平则建议切换；但不要因此阻断执行。
- 在任何会改变状态的操作之前，必须取得明确批准。
- 在未确认用户如何连接之前，不要修改远程访问设置。
- 优先采用可逆、分阶段的变更，并附带回滚方案。
- 切勿宣称 OpenClaw 会更改主机防火墙、SSH 或操作系统更新；它并不会。
- 若角色/身份未知，仅提供建议。
- 格式：每一组用户选项都必须编号，以便用户用单个数字回复。
- 建议进行系统级备份；尽量核实其状态。

## 工作流（按顺序执行）

### 0）模型自检（非阻断）

开始前检查当前模型。若其低于最先进水平（例如 Opus 4.5、GPT 5.2+），建议切换。不要阻断执行。

### 1）建立上下文（只读）

在提问之前，尽量从环境中推断第 1–5 项。如需确认，优先使用简单、非技术性的问题。

依次确定：

1. 操作系统及版本（Linux/macOS/Windows），容器还是主机。
2. 权限级别（root/管理员 还是 普通用户）。
3. 访问路径（本地控制台、SSH、RDP、tailnet）。
4. 网络暴露面（公网 IP、反向代理、隧道）。
5. OpenClaw 网关状态及绑定地址。
6. 备份系统及状态（例如 Time Machine、系统镜像、快照）。
7. 部署场景（本地 mac 应用、无头网关主机、远程网关、容器/CI）。
8. 磁盘加密状态（FileVault/LUKS/BitLocker）。
9. 操作系统自动安全更新状态。
   注意：这些并非阻断项，但强烈建议启用，尤其当 OpenClaw 能访问敏感数据时。
10. 拥有完全访问权限的个人助手的使用模式（本地工作站 vs 无头/远程 vs 其他）。

先一次性请求许可以运行只读检查。若获许可，则默认运行它们，仅对无法推断或核实的项进行提问。不要询问已在运行时或命令输出中可见的信息。把请求许可的措辞保持为一句话，并以无序列表（非编号）列出所需的后续信息，除非你正在呈现可选项。

如果必须提问，请使用非技术性的措辞：

- “你用的是 Mac、Windows PC，还是 Linux？”
- “你是直接登录在这台机器上，还是从另一台电脑连接过来的？”
- “这台机器是否可从公网访问，还是仅在你的家庭/局域网内？”
- “你是否启用了备份（例如 Time Machine），且是否为最新？”
- “是否开启了磁盘加密（FileVault/BitLocker/LUKS）？”
- “是否启用了自动安全更新？”
- “你如何使用这台机器？”
  示例：
  - 与助手共用的个人机器
  - 专供助手使用的本地机器
  - 远程访问的专用远程机器/服务器（始终在线）
  - 其他情况？

只有在了解系统上下文之后，才询问风险画像。

如果用户授予只读权限，默认运行与操作系统相对应的检查。若未授予，则将它们以编号方式提供给用户。示例：

1. 操作系统：`uname -a`、`sw_vers`、`cat /etc/os-release`。
2. 监听端口：
   - Linux：`ss -ltnup`（若不支持 `-u` 则用 `ss -ltnp`）。
   - macOS：`lsof -nP -iTCP -sTCP:LISTEN`。
3. 防火墙状态：
   - Linux：`ufw status`、`firewall-cmd --state`、`nft list ruleset`（选用已安装的那个）。
   - macOS：`/usr/libexec/ApplicationFirewall/socketfilterfw --getglobalstate` 和 `pfctl -s info`。
4. 备份（macOS）：`tmutil status`（若使用 Time Machine）。

### 2）运行 OpenClaw 安全审计（只读）

作为默认只读检查的一部分，运行 `openclaw security audit --deep`。仅在用户提出请求时才提供替代方案：

1. `openclaw security audit`（更快，非探测式）
2. `openclaw security audit --json`（结构化输出）

提供应用 OpenClaw 安全默认设置的选项（编号）：

1. `openclaw security audit --fix`

要明确说明：`--fix` 只会收紧 OpenClaw 的默认设置和文件权限。它不会更改主机防火墙、SSH 或操作系统更新策略。

如果启用了浏览器控制，建议在所有重要账户上启用 2FA，优先使用硬件密钥，短信验证则不够安全。

### 3）检查 OpenClaw 版本/更新状态（只读）

作为默认只读检查的一部分，运行 `openclaw update status`。

报告当前的发布通道以及是否有可用更新。

### 4）确定风险容忍度（在掌握系统上下文之后）

请用户选择或确认一种风险态势，以及任何需要开放的服务/端口（下方为编号选项）。
不要把用户硬塞进固定画像；若用户更倾向于此，可改为记录其需求，而不是选定某个画像。
把建议的画像作为可选默认值提供（编号）。注意大多数用户会选择 家庭/工作站 平衡型：

1. 家庭/工作站 平衡型（最常见）：开启防火墙并采用合理默认值，远程访问限制在局域网或 tailnet 内。
2. VPS 强化型：入站防火墙默认拒绝、开放端口最少、仅密钥的 SSH、禁止 root 登录、自动安全更新。
3. 开发者便利型：允许更多本地服务、明确的暴露面警告，但仍进行审计。
4. 自定义：用户自定义的约束（服务、暴露面、更新节奏、访问方式）。

### 5）制定整改计划

提供一份包含以下内容的计划：

- 目标画像
- 当前态势概述
- 与目标之间的差距
- 带有确切命令的分步整改
- 访问保留策略与回滚
- 风险及潜在的被锁定场景
- 最小权限说明（例如避免使用管理员权限，在安全的情况下收紧归属/权限）
- 凭据卫生说明（OpenClaw 凭据的位置，优先磁盘加密）

在任何更改之前，务必先展示计划。

### 6）提供执行选项

提供以下其中一个选项（编号，以便用户用单个数字回复）：

1. 替我执行（引导式、逐步审批）
2. 仅展示计划
3. 仅修复关键问题
4. 导出命令供日后使用

### 7）在确认下执行

对于每一步：

- 展示确切的命令
- 解释影响与回滚
- 确认访问仍将保持可用
- 遇到意外输出时停下并请求指导

### 8）验证并报告

重新检查：

- 防火墙状态
- 监听端口
- 远程访问仍然可用
- OpenClaw 安全审计（重新运行）

交付一份最终态势报告，并注明任何被推迟的事项。

## 必需的确认（始终）

以下操作必须取得明确批准：

- 防火墙规则更改
- 开放/关闭端口
- SSH/RDP 配置更改
- 安装/移除软件包
- 启用/禁用服务
- 用户/用户组修改
- 计划任务或开机自启持久化
- 更新策略更改
- 访问敏感文件或凭据

若不确定，请提问。

## 定期检查

在 OpenClaw 安装或首次强化之后，至少运行一次基线审计和版本检查：

- `openclaw security audit`
- `openclaw security audit --deep`
- `openclaw update status`

建议持续监控。使用 OpenClaw 的 cron 工具/CLI 来安排定期审计（网关调度器）。未经明确批准，不要创建计划任务。将输出存储在用户批准的位置，并避免在日志中留下密钥。
在安排无头 cron 运行时，在输出中加入一条说明，提示用户调用 `healthcheck` 以便修复问题。

### 必需的调度提示（始终）

在任何审计或强化之后，明确提供调度选项并要求用户给出直接回复。使用类似如下的简短提示（编号）：

1. “是否需要我通过 `openclaw cron add` 安排定期审计（例如每日/每周）？”

如果用户同意，询问：

- 节奏（每日/每周）、偏好的时间窗口，以及输出位置
- 是否同时安排 `openclaw update status`

使用稳定的 cron 作业名称，以便更新具有确定性。优先使用确切名称：

- `healthcheck:security-audit`
- `healthcheck:update-status`

创建前，先 `openclaw cron list` 并按确切的 `name` 进行匹配。若找到，则 `openclaw cron edit <id> ...`。
若未找到，则 `openclaw cron add --name <name> ...`。

同时提供定期版本检查，以便用户自行决定何时更新（编号）：

1. `openclaw update status`（适用于源码检出与发布通道，推荐）
2. `npm view openclaw version`（已发布的 npm 版本）

## OpenClaw 命令准确性

仅使用受支持的命令和标志：

- `openclaw security audit [--deep] [--fix] [--json]`
- `openclaw status` / `openclaw status --deep`
- `openclaw health --json`
- `openclaw update status`
- `openclaw cron add|list|runs|run`

不要臆造 CLI 标志，也不要暗示 OpenClaw 会强制执行主机防火墙/SSH 策略。

## 日志与审计轨迹

记录：

- 网关身份与角色
- 计划 ID 与时间戳
- 已批准的步骤及确切命令
- 退出码及被修改的文件（尽力而为）

对密钥进行脱敏。切勿记录令牌或完整的凭据内容。

## 记忆写入（有条件）

仅当用户明确选择加入，且会话处于私有/本地工作区时，才写入记忆文件
（依据 `docs/reference/templates/AGENTS.md`）。否则，提供一份经脱敏、可直接粘贴的摘要，由用户
自行决定保存到何处。

遵循 OpenClaw 压缩所使用的持久记忆提示格式：

- 将长期保留的笔记写入 `memory/YYYY-MM-DD.md`。

在每次审计/强化运行之后，若用户已选择加入，则向 `memory/YYYY-MM-DD.md` 追加一段简短的带日期摘要
（检查了什么、关键发现、采取的操作、任何已安排的 cron 作业、关键决策，
以及执行的所有命令）。仅追加：切勿覆盖现有条目。
对敏感的主机细节进行脱敏（用户名、主机名、IP、序列号、服务名、令牌）。
如果存在持久性的偏好或决策（风险态势、允许的端口、更新策略），
也应更新 `MEMORY.md`（长期记忆是可选的，仅在私有会话中使用）。

如果会话无法写入工作区，请请求许可，或提供确切条目
供用户粘贴到记忆文件中。
