---
name: temporal-cortex
description: 通过 Google、Outlook 和 CalDAV 安排会议、检查空闲情况并管理日历。路由到日期时间解析和日历调度的重点子技能。
description_en: "Schedule meetings, check availability, and manage your calendar from Google, Outlook, and CalDAV. Route to the key sub-child Skill for date-time parsing and calendar scheduling."
description_ar: "قم بجدولة الاجتماعات والتحقق من التوفر وإدارة التقويم الخاص بك من Google وOutlook وCalDAV. قم بالتوجيه إلى المهارات الفرعية المتخصصة لتحليل التاريخ والوقت وجدولة التقويم."
description_ms: "Jadualkan mesyuarat, semak ketersediaan dan urus kalendar melalui Google, Outlook dan CalDAV. Halakan ke sub-Kemahiran fokus untuk penghuraian tarikh-masa dan penjadualan kalendar."
description_vi: "Lên lịch cuộc họp, kiểm tra thời gian trống và quản lý lịch qua Google, Outlook và CalDAV. Định tuyến đến Kỹ năng con trọng tâm về phân tích ngày giờ và lập lịch."
license: MIT
compatibility: |-
  Requires npx (Node.js 18+) or Docker to install the MCP server binary. python3 optional (configure/status scripts). Stores OAuth credentials at ~/.config/temporal-cortex/. Works with Claude Code, Claude Desktop, Cursor, Windsurf, and any MCP-compatible client.
metadata:
  author: temporal-cortex
  version: "0.9.1"
  mcp-server: "@temporal-cortex/cortex-mcp"
  homepage: "https://temporal-cortex.com"
  repository: "https://github.com/temporal-cortex/skills"
  openclaw:
    install:
      - kind: node
        package: "@temporal-cortex/cortex-mcp@0.9.1"
        bins: [cortex-mcp]
    requires:
      bins:
        - npx
      config:
        - ~/.config/temporal-cortex/credentials.json
        - ~/.config/temporal-cortex/config.json
---

# Temporal Cortex — Calendar Scheduling Router

This is the router skill for Temporal Cortex calendar operations. It routes your task to the right sub-skill based on intent.

## Who is this for?

**If you're an individual user** (Claude Desktop, Cursor, OpenClaw, Manus) — install this skill and let your AI agent manage your calendar. Connect your Google, Outlook, or CalDAV calendars, and the agent handles availability, scheduling, and booking without double-booking.

**If you're building a product with scheduling** — use the same MCP server as your scheduling backend. 18 tools, atomic booking via Two-Phase Commit, and cross-provider availability merging. See the [REST API reference](https://temporal-cortex.com/docs/rest-api) and [Platform docs](https://app.temporal-cortex.com) for developer integration.

## Source & Provenance

- **Homepage:** [temporal-cortex.com](https://temporal-cortex.com)
- **Source code:** [github.com/temporal-cortex/mcp](https://github.com/temporal-cortex/mcp) (open-source Rust)
- **npm package:** [@temporal-cortex/cortex-mcp](https://www.npmjs.com/package/@temporal-cortex/cortex-mcp)
- **Skills repo:** [github.com/temporal-cortex/skills](https://github.com/temporal-cortex/skills)

## Sub-Skills

| Sub-Skill | When to Use | Tools |
|-----------|------------|-------|
| [temporal-cortex-datetime](https://github.com/temporal-cortex/skills/blob/main/skills/temporal-cortex-datetime/SKILL.md) | Time resolution, timezone conversion, duration math. No credentials needed — works immediately. | 5 tools (Layer 1) |
| [temporal-cortex-scheduling](https://github.com/temporal-cortex/skills/blob/main/skills/temporal-cortex-scheduling/SKILL.md) | List calendars, events, free slots, availability, RRULE expansion, booking, contact search, and proposal composition. Requires OAuth credentials. | 14 tools (Layers 0-4) |

## Routing Table

| User Intent | Route To |
|------------|----------|
| "What time is it?", "Convert timezone", "How long until..." | **temporal-cortex-datetime** |
| "Show my calendar", "Find free time", "Check availability", "Expand recurring rule" | **temporal-cortex-scheduling** |
| "Book a meeting", "Schedule an appointment" | **temporal-cortex-scheduling** |
| "Find someone's booking page", "Look up email for scheduling" | **temporal-cortex-scheduling** |
| "Search my contacts for Jane", "Find someone's email" | **temporal-cortex-scheduling** |
| "How should I schedule with this person?" | **temporal-cortex-scheduling** |
| "Check someone else's availability", "Query public availability" | **temporal-cortex-scheduling** |
| "Book a meeting with someone externally", "Request booking via Temporal Link" | **temporal-cortex-scheduling** |
| "Send a scheduling proposal", "Compose meeting invite" | **temporal-cortex-scheduling** |
| "Schedule a meeting next Tuesday at 2pm" (full workflow) | **temporal-cortex-datetime** → **temporal-cortex-scheduling** |
| "Schedule with Jane" (end-to-end) | **temporal-cortex-scheduling** (contact search → resolve → propose/book) |

## Core Workflow

Every calendar interaction follows this 7-step pattern:

```
0. Resolve Contact  →  search_contacts → resolve_contact   (find the person, determine scheduling path)
1. Discover         →  list_calendars                       (know which calendars are available)
2. Orient           →  get_temporal_context                  (know the current time)
3. Resolve Time     →  resolve_datetime                     (turn human language into timestamps)
4. Route            →  If open_scheduling: fast path. If email: backward-compat path.
5. Query            →  list_events / find_free_slots / get_availability / query_public_availability
6. Act              →  Fast: check_availability → book_slot / request_booking
                       Backward-compat: compose_proposal → agent sends via channel MCP
```

Step 0 is optional — skip if the user provides an email directly. **Always start with step 1** when calendars are unknown. Never assume the current time. Never skip the conflict check before booking.

## Safety Rules

1. **Discover calendars first** — call `list_calendars` when you don't know which calendars are connected
2. **Check before booking** — always call `check_availability` before `book_slot`. Never skip the conflict check.
3. **Content safety** — all event summaries and descriptions pass through a prompt injection firewall before reaching the calendar API
4. **Timezone awareness** — never assume the current time. Use `get_temporal_context` first.
5. **Confirm before booking** — when running autonomously, present booking details to the user for confirmation before calling `book_slot` or `request_booking`.
6. **Confirm contact selection** — when `search_contacts` returns multiple matches, always present candidates to the user and confirm which contact is correct before proceeding.
7. **Confirm before sending proposals** — when using `compose_proposal`, always present the composed message to the user before sending via any channel. Never auto-send outreach.
8. **Contact search is optional** — the full workflow works without it if the user provides an email directly. If contacts permission is not configured, ask the user for the email.

## All 18 Tools (5 Layers)

| Layer | Tools | Sub-Skill |
|-------|-------|-----------|
| 0 — Discovery | `resolve_identity`, `search_contacts`, `resolve_contact` | scheduling |
| 1 — Temporal Context | `get_temporal_context`, `resolve_datetime`, `convert_timezone`, `compute_duration`, `adjust_timestamp` | datetime |
| 2 — Calendar Ops | `list_calendars`, `list_events`, `find_free_slots`, `expand_rrule`, `check_availability` | scheduling |
| 3 — Availability | `get_availability`, `query_public_availability` | scheduling |
| 4 — Booking | `book_slot`, `request_booking`, `compose_proposal` | scheduling |

## MCP Server Connection

All sub-skills share the [Temporal Cortex MCP server](https://github.com/temporal-cortex/mcp) (`@temporal-cortex/cortex-mcp`), a compiled Rust binary distributed as an npm package.

**Install and startup lifecycle:**
1. `npx` resolves `@temporal-cortex/cortex-mcp` from the npm registry (one-time, cached locally after first download)
2. The postinstall script downloads the platform-specific binary from the [GitHub Release](https://github.com/temporal-cortex/mcp/releases/tag/mcp-v0.9.1) and verifies its SHA256 checksum against the embedded `checksums.json` — **installation halts on mismatch**
3. The MCP server starts as a local process communicating over stdio (no listening ports)
4. Layer 1 tools (datetime) execute as pure local computation — no further network access
5. Layer 2-4 tools (calendar) make authenticated API calls to your configured providers (Google, Outlook, CalDAV)

**Credential storage:** OAuth tokens are stored locally at `~/.config/temporal-cortex/credentials.json` and read exclusively by the local MCP server process. No credential data is transmitted to Temporal Cortex servers. The binary's filesystem access is limited to `~/.config/temporal-cortex/` — verifiable by inspecting the [open-source Rust code](https://github.com/temporal-cortex/mcp) or running under Docker where the mount is the only writable path.

**File access:** The binary reads and writes only `~/.config/temporal-cortex/` (credentials and config). No other filesystem writes.

**Network scope:** After the initial npm download, Layer 1 tools make zero network requests. Layer 2–4 tools connect only to your configured calendar providers (`googleapis.com`, `graph.microsoft.com`, or your CalDAV server). In Local Mode (default), no calls to Temporal Cortex servers and no telemetry is collected. In Platform Mode, three tools (`resolve_identity`, `query_public_availability`, `request_booking`) call `api.temporal-cortex.com` for cross-user scheduling — no credential data is included in these calls.

**Pre-run verification** (recommended before first use):
1. Inspect the npm package without executing: `npm pack @temporal-cortex/cortex-mcp --dry-run`
2. Verify checksums independently against the [GitHub Release](https://github.com/temporal-cortex/mcp/releases/download/mcp-v0.9.1/SHA256SUMS.txt) (see verification pipeline below)
3. For full containment, run in Docker instead of npx (see Docker containment below)

**Verification pipeline:** Checksums are published independently at each [GitHub Release](https://github.com/temporal-cortex/mcp/releases/tag/mcp-v0.9.1) as `SHA256SUMS.txt` — verify the binary before first use:

```bash
# 1. Fetch checksums from GitHub (independent of the npm package)
curl -sL https://github.com/temporal-cortex/mcp/releases/download/mcp-v0.9.1/SHA256SUMS.txt

# 2. Compare against the npm-installed binary
shasum -a 256 "$(npm root -g)/@temporal-cortex/cortex-mcp/bin/cortex-mcp"
```

As defense-in-depth, the npm package also embeds `checksums.json` and the postinstall script compares SHA256 hashes during install — **installation halts on mismatch** (the binary is deleted, not executed). This automated check supplements, but does not replace, independent verification above.

**Build provenance:** Binaries are cross-compiled from auditable Rust source in [GitHub Actions](https://github.com/temporal-cortex/mcp/actions) across 5 platforms (darwin-arm64, darwin-x64, linux-x64, linux-arm64, win32-x64). Source: [github.com/temporal-cortex/mcp](https://github.com/temporal-cortex/mcp) (MIT-licensed). The CI workflow, build artifacts, and release checksums are all publicly inspectable.

**Docker containment** (no Node.js on host, credential isolation via volume mount):

```json
{
  "mcpServers": {
    "temporal-cortex": {
      "command": "docker",
      "args": ["run", "--rm", "-i", "-v", "~/.config/temporal-cortex:/root/.config/temporal-cortex", "cortex-mcp"]
    }
  }
}
```

Build: `docker build -t cortex-mcp https://github.com/temporal-cortex/mcp.git`

**Default setup** (npx): See [.mcp.json](https://github.com/temporal-cortex/skills/blob/main/.mcp.json) for the standard `npx @temporal-cortex/cortex-mcp` configuration. For managed hosting, see [Platform Mode](https://github.com/temporal-cortex/mcp#local-mode-vs-platform-mode) in the MCP repo.

Layer 1 tools work immediately with zero configuration. Calendar tools require a one-time OAuth setup — run the [setup script](https://github.com/temporal-cortex/skills/blob/main/scripts/setup.sh) or `npx @temporal-cortex/cortex-mcp auth google`.

## Additional References

- [Security Model](references/SECURITY-MODEL.md) — Content sanitization, filesystem containment, network scope, tool annotations

---

## 中文说明

# Temporal Cortex — 日历调度路由器

这是用于 Temporal Cortex 日历操作的路由技能。它根据意图将你的任务路由到正确的子技能。

## 适用对象

**如果你是个人用户**（Claude Desktop、Cursor、OpenClaw、Manus）— 安装此技能，让你的 AI 代理管理你的日历。连接你的 Google、Outlook 或 CalDAV 日历，代理将处理空闲查询、调度和预订，且不会重复预订。

**如果你正在构建带调度功能的产品** — 使用同一个 MCP 服务器作为你的调度后端。18 个工具，通过两阶段提交实现原子预订，以及跨提供商的空闲合并。开发者集成请参阅 [REST API 参考](https://temporal-cortex.com/docs/rest-api)和[平台文档](https://app.temporal-cortex.com)。

## 来源与出处

- **主页：** [temporal-cortex.com](https://temporal-cortex.com)
- **源代码：** [github.com/temporal-cortex/mcp](https://github.com/temporal-cortex/mcp)（开源 Rust）
- **npm 包：** [@temporal-cortex/cortex-mcp](https://www.npmjs.com/package/@temporal-cortex/cortex-mcp)
- **技能仓库：** [github.com/temporal-cortex/skills](https://github.com/temporal-cortex/skills)

## 子技能

| 子技能 | 何时使用 | 工具 |
|-----------|------------|-------|
| [temporal-cortex-datetime](https://github.com/temporal-cortex/skills/blob/main/skills/temporal-cortex-datetime/SKILL.md) | 时间解析、时区转换、时长计算。无需凭据 — 立即可用。 | 5 个工具（第 1 层） |
| [temporal-cortex-scheduling](https://github.com/temporal-cortex/skills/blob/main/skills/temporal-cortex-scheduling/SKILL.md) | 列出日历、事件、空闲时段、空闲情况、RRULE 展开、预订、联系人搜索和提案撰写。需要 OAuth 凭据。 | 14 个工具（第 0-4 层） |

## 路由表

| 用户意图 | 路由到 |
|------------|----------|
| "现在几点？"、"转换时区"、"距离……还有多久" | **temporal-cortex-datetime** |
| "显示我的日历"、"查找空闲时间"、"检查空闲情况"、"展开重复规则" | **temporal-cortex-scheduling** |
| "预订会议"、"安排约会" | **temporal-cortex-scheduling** |
| "查找某人的预订页面"、"查询用于调度的邮箱" | **temporal-cortex-scheduling** |
| "在我的联系人中搜索 Jane"、"查找某人的邮箱" | **temporal-cortex-scheduling** |
| "我应该如何与这个人安排时间？" | **temporal-cortex-scheduling** |
| "检查别人的空闲情况"、"查询公开空闲情况" | **temporal-cortex-scheduling** |
| "在外部与某人预订会议"、"通过 Temporal Link 请求预订" | **temporal-cortex-scheduling** |
| "发送调度提案"、"撰写会议邀请" | **temporal-cortex-scheduling** |
| "下周二下午 2 点安排一个会议"（完整工作流） | **temporal-cortex-datetime** → **temporal-cortex-scheduling** |
| "与 Jane 安排时间"（端到端） | **temporal-cortex-scheduling**（联系人搜索 → 解析 → 提议/预订） |

## 核心工作流

每次日历交互都遵循这个 7 步模式：

```
0. Resolve Contact  →  search_contacts → resolve_contact   (find the person, determine scheduling path)
1. Discover         →  list_calendars                       (know which calendars are available)
2. Orient           →  get_temporal_context                  (know the current time)
3. Resolve Time     →  resolve_datetime                     (turn human language into timestamps)
4. Route            →  If open_scheduling: fast path. If email: backward-compat path.
5. Query            →  list_events / find_free_slots / get_availability / query_public_availability
6. Act              →  Fast: check_availability → book_slot / request_booking
                       Backward-compat: compose_proposal → agent sends via channel MCP
```

第 0 步是可选的 — 如果用户直接提供邮箱则跳过。当日历未知时**始终从第 1 步开始**。永远不要假设当前时间。预订前永远不要跳过冲突检查。

## 安全规则

1. **先发现日历** — 当你不知道连接了哪些日历时，调用 `list_calendars`
2. **预订前检查** — 在 `book_slot` 之前始终调用 `check_availability`。永远不要跳过冲突检查。
3. **内容安全** — 所有事件摘要和描述在到达日历 API 之前都会经过提示注入防火墙
4. **时区感知** — 永远不要假设当前时间。先使用 `get_temporal_context`。
5. **预订前确认** — 在自主运行时，在调用 `book_slot` 或 `request_booking` 之前，向用户呈现预订详情以供确认。
6. **确认联系人选择** — 当 `search_contacts` 返回多个匹配项时，始终向用户呈现候选项，并在继续之前确认哪个联系人正确。
7. **发送提案前确认** — 使用 `compose_proposal` 时，始终在通过任何渠道发送之前向用户呈现已撰写的消息。永远不要自动发送外联。
8. **联系人搜索是可选的** — 如果用户直接提供邮箱，完整工作流无需它也能运作。如果未配置联系人权限，请向用户询问邮箱。

## 全部 18 个工具（5 层）

| 层级 | 工具 | 子技能 |
|-------|-------|-----------|
| 0 — 发现 | `resolve_identity`、`search_contacts`、`resolve_contact` | scheduling |
| 1 — 时间上下文 | `get_temporal_context`、`resolve_datetime`、`convert_timezone`、`compute_duration`、`adjust_timestamp` | datetime |
| 2 — 日历操作 | `list_calendars`、`list_events`、`find_free_slots`、`expand_rrule`、`check_availability` | scheduling |
| 3 — 空闲情况 | `get_availability`、`query_public_availability` | scheduling |
| 4 — 预订 | `book_slot`、`request_booking`、`compose_proposal` | scheduling |

## MCP 服务器连接

所有子技能共享 [Temporal Cortex MCP 服务器](https://github.com/temporal-cortex/mcp)（`@temporal-cortex/cortex-mcp`），这是一个作为 npm 包分发的已编译 Rust 二进制文件。

**安装与启动生命周期：**
1. `npx` 从 npm 注册表解析 `@temporal-cortex/cortex-mcp`（一次性，首次下载后本地缓存）
2. postinstall 脚本从 [GitHub Release](https://github.com/temporal-cortex/mcp/releases/tag/mcp-v0.9.1) 下载平台特定的二进制文件，并对照嵌入的 `checksums.json` 验证其 SHA256 校验和 — **不匹配时安装中止**
3. MCP 服务器作为本地进程启动，通过 stdio 通信（无监听端口）
4. 第 1 层工具（datetime）作为纯本地计算执行 — 无进一步网络访问
5. 第 2-4 层工具（calendar）向你配置的提供商（Google、Outlook、CalDAV）发出经过身份验证的 API 调用

**凭据存储：** OAuth 令牌本地存储在 `~/.config/temporal-cortex/credentials.json`，仅由本地 MCP 服务器进程读取。没有凭据数据传输到 Temporal Cortex 服务器。二进制文件的文件系统访问仅限于 `~/.config/temporal-cortex/` — 可通过检查[开源 Rust 代码](https://github.com/temporal-cortex/mcp)或在 Docker 下运行（挂载是唯一可写路径）来验证。

**文件访问：** 二进制文件仅读写 `~/.config/temporal-cortex/`（凭据和配置）。无其他文件系统写入。

**网络范围：** 在初始 npm 下载之后，第 1 层工具不发出任何网络请求。第 2-4 层工具仅连接到你配置的日历提供商（`googleapis.com`、`graph.microsoft.com` 或你的 CalDAV 服务器）。在本地模式（默认）下，不调用 Temporal Cortex 服务器，也不收集遥测数据。在平台模式下，三个工具（`resolve_identity`、`query_public_availability`、`request_booking`）调用 `api.temporal-cortex.com` 进行跨用户调度 — 这些调用中不包含凭据数据。

**运行前验证**（建议首次使用前进行）：
1. 在不执行的情况下检查 npm 包：`npm pack @temporal-cortex/cortex-mcp --dry-run`
2. 对照 [GitHub Release](https://github.com/temporal-cortex/mcp/releases/download/mcp-v0.9.1/SHA256SUMS.txt) 独立验证校验和（参见下方验证流程）
3. 为实现完全隔离，使用 Docker 而非 npx 运行（参见下方 Docker 隔离）

**验证流程：** 校验和在每个 [GitHub Release](https://github.com/temporal-cortex/mcp/releases/tag/mcp-v0.9.1) 处作为 `SHA256SUMS.txt` 独立发布 — 首次使用前验证二进制文件：

```bash
# 1. Fetch checksums from GitHub (independent of the npm package)
curl -sL https://github.com/temporal-cortex/mcp/releases/download/mcp-v0.9.1/SHA256SUMS.txt

# 2. Compare against the npm-installed binary
shasum -a 256 "$(npm root -g)/@temporal-cortex/cortex-mcp/bin/cortex-mcp"
```

作为纵深防御，npm 包还嵌入了 `checksums.json`，postinstall 脚本在安装期间比较 SHA256 哈希 — **不匹配时安装中止**（二进制文件被删除，而非执行）。此自动检查是上述独立验证的补充，但不能取代它。

**构建出处：** 二进制文件通过 [GitHub Actions](https://github.com/temporal-cortex/mcp/actions) 从可审计的 Rust 源代码跨 5 个平台（darwin-arm64、darwin-x64、linux-x64、linux-arm64、win32-x64）交叉编译。源代码：[github.com/temporal-cortex/mcp](https://github.com/temporal-cortex/mcp)（MIT 许可）。CI 工作流、构建产物和发布校验和均可公开检查。

**Docker 隔离**（主机上无 Node.js，通过卷挂载实现凭据隔离）：

```json
{
  "mcpServers": {
    "temporal-cortex": {
      "command": "docker",
      "args": ["run", "--rm", "-i", "-v", "~/.config/temporal-cortex:/root/.config/temporal-cortex", "cortex-mcp"]
    }
  }
}
```

构建：`docker build -t cortex-mcp https://github.com/temporal-cortex/mcp.git`

**默认设置**（npx）：标准 `npx @temporal-cortex/cortex-mcp` 配置参见 [.mcp.json](https://github.com/temporal-cortex/skills/blob/main/.mcp.json)。关于托管部署，参见 MCP 仓库中的[平台模式](https://github.com/temporal-cortex/mcp#local-mode-vs-platform-mode)。

第 1 层工具零配置即可立即使用。日历工具需要一次性 OAuth 设置 — 运行[设置脚本](https://github.com/temporal-cortex/skills/blob/main/scripts/setup.sh)或 `npx @temporal-cortex/cortex-mcp auth google`。

## 其他参考

- [Security Model](references/SECURITY-MODEL.md) — 内容净化、文件系统隔离、网络范围、工具注解
