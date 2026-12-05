---
name: temporal-cortex-scheduling
description: 通过 Google 日历、Outlook 和 CalDAV 列出活动、查找空闲时段并预订会议。多日历可用性合并、重复事件扩展以及具有两阶段提交冲突预防的原子预订。
description_en: "List events, find available slots, and book meetings with Google Calendar, Outlook, and CalDAV. Multi-calendar availability merging, recurring event scaling, and atomic booking with two-phase commit conflict prevention."
description_ar: "قم بإدراج الأحداث، والعثور على الفترات المتاحة، وحجز الاجتماعات باستخدام تقويم Google، وOutlook، وCalDAV. دمج توفر التقويمات المتعددة، وتوسيع نطاق الأحداث المتكررة، والحجز الذري مع منع تعارض الالتزام على مرحلتين."
description_ms: "Senaraikan acara, cari slot kosong dan tempah mesyuarat melalui Google Calendar, Outlook dan CalDAV. Gabungan ketersediaan berbilang kalendar, pengembangan acara berulang dan tempahan atom dengan pencegahan konflik dua fasa."
description_vi: "Liệt kê sự kiện, tìm khoảng thời gian trống và đặt cuộc họp qua Google Calendar, Outlook và CalDAV. Hợp nhất khả dụng nhiều lịch, mở rộng sự kiện lặp lại và đặt chỗ nguyên tử với phòng chống xung đột hai giai đoạn."
license: MIT
compatibility: |-
  Requires npx (Node.js 18+) or Docker for the MCP server. Stores OAuth credentials at ~/.config/temporal-cortex/. Works with Claude Code, Claude Desktop, Cursor, Windsurf, and any MCP-compatible client.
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

# Calendar Scheduling & Booking

14 tools (Layers 0, 2–4) for contact resolution, calendar discovery, event querying, free slot finding, availability checking, RRULE expansion, atomic booking, Open Scheduling, and proposal composition. 12 read-only tools + 2 write tools (`book_slot`, `request_booking`).

## Source & Provenance

- **Homepage:** [temporal-cortex.com](https://temporal-cortex.com)
- **Source code:** [github.com/temporal-cortex/mcp](https://github.com/temporal-cortex/mcp) (open-source Rust)
- **npm package:** [@temporal-cortex/cortex-mcp](https://www.npmjs.com/package/@temporal-cortex/cortex-mcp)
- **Skills repo:** [github.com/temporal-cortex/skills](https://github.com/temporal-cortex/skills)

## Runtime

These tools run inside the [Temporal Cortex MCP server](https://github.com/temporal-cortex/mcp) (`@temporal-cortex/cortex-mcp`), a compiled Rust binary distributed as an npm package.

**Install and startup lifecycle:**
1. `npx` resolves `@temporal-cortex/cortex-mcp` from the npm registry (one-time, cached locally after first download)
2. The postinstall script downloads the platform-specific binary from the [GitHub Release](https://github.com/temporal-cortex/mcp/releases/tag/mcp-v0.9.1) and verifies its SHA256 checksum against the embedded `checksums.json` — **installation halts on mismatch**
3. The MCP server starts as a local process communicating over stdio (no listening ports)
4. Calendar tools make authenticated API calls to your configured providers (Google Calendar API, Microsoft Graph API, CalDAV endpoints)

**Credential storage:** OAuth tokens are stored locally at `~/.config/temporal-cortex/credentials.json` and read exclusively by the local MCP server process. No credential data is transmitted to Temporal Cortex servers. The binary's filesystem access is limited to `~/.config/temporal-cortex/` — verifiable by inspecting the [open-source Rust code](https://github.com/temporal-cortex/mcp) or running under Docker where the mount is the only writable path.

**File access:** The binary reads and writes only `~/.config/temporal-cortex/` (credentials and config). No other filesystem writes.

**Network scope:** Calendar tools connect only to your configured providers (`googleapis.com`, `graph.microsoft.com`, or your CalDAV server). In Local Mode (default), no calls to Temporal Cortex servers and no telemetry is collected. In Platform Mode, three tools (`resolve_identity`, `query_public_availability`, `request_booking`) call `api.temporal-cortex.com` for cross-user scheduling — no credential data is included in these calls.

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

## Tools

### Layer 0 — Discovery

| Tool | When to Use |
|------|------------|
| `resolve_identity` | DNS for Human Time: resolve an email, phone, or agent ID to a Temporal Cortex slug. Call before `query_public_availability`. Platform Mode only. |
| `search_contacts` | Search the user's address book by name (Google People API, Microsoft Graph). Returns matching contacts with emails, phones, organization, and job title. Opt-in — requires contacts permission. |
| `resolve_contact` | Given a confirmed contact's email, determine the best scheduling path: Open Scheduling (instant booking), email, or phone. Chains with `resolve_identity` when Platform API is available. |

### Layer 2 — Calendar Operations

| Tool | When to Use |
|------|------------|
| `list_calendars` | First call when calendars are unknown. Returns all connected calendars with provider-prefixed IDs, names, labels, primary status, and access roles. |
| `list_events` | List events in a time range. TOON format by default (~40% fewer tokens than JSON). Use provider-prefixed IDs for multi-calendar: `"google/primary"`, `"outlook/work"`. |
| `find_free_slots` | Find available gaps in a calendar. Set `min_duration_minutes` for minimum slot length. |
| `expand_rrule` | Expand recurrence rules (RFC 5545) into concrete instances. Handles DST, BYSETPOS, EXDATE, leap years. Use `dtstart` as local datetime (no timezone suffix). |
| `check_availability` | Check if a specific time slot is free. Checks both events and active booking locks. |

### Layer 3 — Availability

| Tool | When to Use |
|------|------------|
| `get_availability` | Merged free/busy view across multiple calendars. Pass `calendar_ids` array. Privacy: `"opaque"` (default, hides sources) or `"full"`. |
| `query_public_availability` | Check another user's public availability by Temporal Link slug. Pass the slug and date to find their open time slots. Platform Mode only. |

### Layer 4 — Booking

| Tool | When to Use |
|------|------------|
| `book_slot` | Book a time slot atomically. Lock → verify → write → release. **Always `check_availability` first.** |
| `request_booking` | Book on another user's public calendar by Temporal Link slug. Requires Platform Mode. |
| `compose_proposal` | Compose a scheduling proposal message for email, Slack, or SMS. Formats proposed times in the recipient's timezone with an optional Temporal Link self-serve booking URL. Does NOT send — returns formatted text for the agent to send via its channel MCP. |

## Critical Rules

1. **Discover calendars first** — call `list_calendars` when you don't know which calendars are connected. Use the returned provider-prefixed IDs for all subsequent calls.
2. **Use provider-prefixed IDs** for multi-calendar setups: `"google/primary"`, `"outlook/work"`, `"caldav/personal"`. Bare IDs (e.g., `"primary"`) route to the default provider.
3. **TOON is the default format** — output uses TOON (~40% fewer tokens than JSON). Pass `format: "json"` only if you need structured parsing.
4. **Check before booking** — always call `check_availability` before `book_slot`. Never skip the conflict check.
5. **Content safety** — event summaries and descriptions pass through a sanitization firewall before reaching the calendar API.
6. **Timezone awareness** — all tools accept RFC 3339 with timezone offsets. Never use bare dates.
7. **Confirm before booking** — when running autonomously, always present booking details (time, calendar, summary) to the user and wait for confirmation before calling `book_slot` or `request_booking`.
8. **Confirm contact selection** — when `search_contacts` returns multiple matches, present candidates to the user and confirm which contact is correct. Never auto-select.
9. **Confirm before sending proposals** — when using `compose_proposal`, present the composed message to the user before sending. Never auto-send outreach.
10. **Contact search is optional** — if contacts permission is not configured, ask the user for the email directly. The workflow works without contact search.

## Full Booking Workflow

```
0. Resolve Contact  →  search_contacts("Jane") → resolve_contact(jane@example.com)
                       (skip if user provides email directly)
1. Discover         →  list_calendars
2. Orient           →  get_temporal_context                      (temporal-cortex-datetime)
3. Resolve Time     →  resolve_datetime("next Tuesday at 2pm")  (temporal-cortex-datetime)
4. Route            →  If open_scheduling slug: fast path (query_public_availability → request_booking)
                       If email only: backward-compat path (find_free_slots → compose_proposal)
5. Check            →  check_availability(calendar_id, start, end)
6. Act              →  Fast: book_slot / request_booking
                       Backward-compat: compose_proposal → agent sends via channel MCP
```

If the slot is busy at step 5, use `find_free_slots` to suggest alternatives.

## Open Scheduling Workflow (Platform Mode)

```
1. Identify    →  resolve_identity("jane@example.com")  →  slug: "jane-doe"
2. Orient      →  get_temporal_context                   (temporal-cortex-datetime)
3. Discover    →  query_public_availability(slug, date)  →  available slots
4. Present     →  Show top 3 options to user
5. Book        →  request_booking(slug, start, end, title, attendee_email)
```

## Two-Phase Commit Protocol

```
Agent calls book_slot(calendar_id, start, end, summary)
    │
    ├─ 1. LOCK    →  Acquire exclusive lock on the time slot
    │                 (in-memory local; Redis Redlock in Platform Mode)
    │
    ├─ 2. VERIFY  →  Check for overlapping events and active locks
    │
    ├─ 3. WRITE   →  Create event in calendar provider (Google/Outlook/CalDAV)
    │                 Record event in shadow calendar
    │
    └─ 4. RELEASE →  Release the exclusive lock
```

If any step fails, the lock is released and the booking is aborted. No partial writes.

## Common Patterns

### Schedule with a Contact (End-to-End)

```
1. search_contacts(query: "Jane") → present candidates to user
2. User confirms: "Jane Doe (jane@example.com)"
3. resolve_contact(email: "jane@example.com") → scheduling_paths
4. If open_scheduling: query_public_availability(slug, date) → request_booking
5. If email only:
   a. find_free_slots(calendar_id, start, end) → available times
   b. compose_proposal(contact_name, email, slots, timezone, format: "email")
   c. Present composed message to user → user confirms → send via channel MCP
```

### List Events This Week

```
1. list_calendars → discover connected calendars
2. get_temporal_context → current time (use temporal-cortex-datetime)
3. resolve_datetime("start of this week") → week start
4. resolve_datetime("end of this week") → week end
5. list_events(calendar_id: "google/primary", start, end)
```

### Find Free Time Across Calendars

```
1. list_calendars → discover all connected calendars
2. get_availability(
     start, end,
     calendar_ids: ["google/primary", "outlook/work"],
     privacy: "full"
   ) → merged free/busy blocks with source_count
```

### Check and Book a Slot

```
1. check_availability(calendar_id: "google/primary", start, end) → true/false
2. If free: book_slot(calendar_id: "google/primary", start, end, summary: "Team standup")
3. If busy: find_free_slots(calendar_id, start, end, min_duration_minutes: 30)
```

### Expand Recurring Events

```
expand_rrule(
  rrule: "FREQ=MONTHLY;BYDAY=FR;BYSETPOS=-1",
  dtstart: "2026-01-01T10:00:00",     ← local datetime, no timezone suffix
  timezone: "America/New_York",
  count: 12
) → last Friday of every month for 2026
```

## Provider-Prefixed Calendar IDs

All calendar IDs use provider-prefixed format:

| Format | Example | Routes to |
|--------|---------|-----------|
| `google/<id>` | `"google/primary"` | Google Calendar |
| `outlook/<id>` | `"outlook/work"` | Microsoft Outlook |
| `caldav/<id>` | `"caldav/personal"` | CalDAV (iCloud, Fastmail) |
| `<id>` (bare) | `"primary"` | Default provider |

## Privacy Modes

| Mode | `source_count` | Use case |
|------|---------------|----------|
| `"opaque"` (default) | Always `0` | Sharing availability externally |
| `"full"` | Actual count | Internal use — shows which calendars are busy |

## Tool Annotations (`book_slot`)

| Property | Value | Meaning |
|----------|-------|---------|
| `readOnlyHint` | `false` | Creates calendar events |
| `destructiveHint` | `false` | Never deletes or overwrites existing events |
| `idempotentHint` | `false` | Calling twice creates two events |
| `openWorldHint` | `true` | Makes external API calls |

## Tool Annotations (`request_booking`)

| Property | Value | Meaning |
|----------|-------|---------|
| `readOnlyHint` | `false` | Creates calendar events on another user's calendar |
| `destructiveHint` | `false` | Never deletes or overwrites existing events |
| `idempotentHint` | `false` | Calling twice creates two bookings |
| `openWorldHint` | `true` | Calls the Platform API |

## Tool Annotations (`compose_proposal`)

| Property | Value | Meaning |
|----------|-------|---------|
| `readOnlyHint` | `true` | Pure formatting — no state modification |
| `destructiveHint` | `false` | Never deletes data |
| `idempotentHint` | `true` | Same input always gives same output |
| `openWorldHint` | `false` | No external calls — pure computation |

## Tool Annotations (`search_contacts`)

| Property | Value | Meaning |
|----------|-------|---------|
| `readOnlyHint` | `true` | Reads contacts only — no modifications |
| `destructiveHint` | `false` | Never deletes contacts |
| `idempotentHint` | `true` | Same query always gives same results |
| `openWorldHint` | `true` | Calls external contact API (Google People / Microsoft Graph) |

## Error Handling

| Error | Action |
|-------|--------|
| "No credentials found" | Run: `npx @temporal-cortex/cortex-mcp auth google` (or `outlook` / `caldav`). |
| "Timezone not configured" | Prompt for IANA timezone. Or run the auth command which configures timezone. |
| Slot is busy / conflict detected | Use `find_free_slots` to suggest alternatives. Present options to user. |
| Lock acquisition failed | Another agent is booking the same slot. Wait briefly and retry, or suggest alternative times. |
| Content rejected by sanitization | Rephrase the event summary/description. The firewall blocks prompt injection attempts. |

## Open Scheduling & Temporal Links

When a user has Open Scheduling enabled, their Temporal Link (`book.temporal-cortex.com/{slug}`) allows anyone to:

1. **Query availability** — `GET /public/{slug}/availability?date=YYYY-MM-DD`
2. **Book a meeting** — `POST /public/{slug}/book` with `{start, end, title, attendee_email}`
3. **Discover via Agent Card** — `GET /public/{slug}/.well-known/agent-card.json`

### Workflow: Book via Temporal Link
1. User shares their Temporal Link
2. Agent calls availability endpoint to find free slots
3. Agent calls booking endpoint with selected slot
4. Meeting is created on the user's default calendar

See [Temporal Links Reference](references/TEMPORAL-LINKS.md) for detailed API documentation.

## Additional References

- [Calendar Tools Reference](references/CALENDAR-TOOLS.md) — Complete input/output schemas for all 14 tools
- [Multi-Calendar Guide](references/MULTI-CALENDAR.md) — Provider routing, labels, privacy modes, cross-provider operations
- [RRULE Guide](references/RRULE-GUIDE.md) — Recurrence rule patterns, DST edge cases, 5 LLM failure modes
- [Booking Safety](references/BOOKING-SAFETY.md) — 2PC details, concurrent booking, lock TTL, content sanitization
- [Temporal Links](references/TEMPORAL-LINKS.md) — Open Scheduling endpoints, Agent Card integration, calendar routing
- [Open Scheduling Guide](references/OPEN-SCHEDULING.md) — Identity resolution, public availability, external booking via MCP tools

---

## 中文说明

# 日历排程与预订

提供 14 个工具（Layer 0、2–4），用于联系人解析、日历发现、事件查询、空闲时段查找、可用性检查、RRULE 扩展、原子预订、Open Scheduling 以及提案撰写。其中 12 个只读工具 + 2 个写入工具（`book_slot`、`request_booking`）。

## 来源与溯源

- **主页：** [temporal-cortex.com](https://temporal-cortex.com)
- **源代码：** [github.com/temporal-cortex/mcp](https://github.com/temporal-cortex/mcp)（开源 Rust）
- **npm 包：** [@temporal-cortex/cortex-mcp](https://www.npmjs.com/package/@temporal-cortex/cortex-mcp)
- **Skills 仓库：** [github.com/temporal-cortex/skills](https://github.com/temporal-cortex/skills)

## 运行时

这些工具运行在 [Temporal Cortex MCP server](https://github.com/temporal-cortex/mcp)（`@temporal-cortex/cortex-mcp`）内部——它是一个以 npm 包形式分发的、编译后的 Rust 二进制文件。

**安装与启动生命周期：**
1. `npx` 从 npm registry 解析 `@temporal-cortex/cortex-mcp`（一次性操作，首次下载后会在本地缓存）
2. postinstall 脚本从 [GitHub Release](https://github.com/temporal-cortex/mcp/releases/tag/mcp-v0.9.1) 下载特定平台的二进制文件，并将其 SHA256 校验和与内嵌的 `checksums.json` 进行核对——**校验和不匹配时安装终止**
3. MCP server 作为本地进程启动，通过 stdio 通信（不监听任何端口）
4. 日历工具向你配置的提供商发起经过身份验证的 API 调用（Google Calendar API、Microsoft Graph API、CalDAV 端点）

**凭据存储：** OAuth 令牌存储在本地 `~/.config/temporal-cortex/credentials.json`，仅由本地 MCP server 进程读取。不会有任何凭据数据传输到 Temporal Cortex 的服务器。二进制文件的文件系统访问被限制在 `~/.config/temporal-cortex/`——可通过查看[开源 Rust 代码](https://github.com/temporal-cortex/mcp)或在 Docker 中运行（挂载是唯一可写路径）来验证。

**文件访问：** 二进制文件仅读写 `~/.config/temporal-cortex/`（凭据和配置）。不会写入文件系统的其他位置。

**网络范围：** 日历工具仅连接你配置的提供商（`googleapis.com`、`graph.microsoft.com` 或你的 CalDAV 服务器）。在 Local Mode（默认）下，不会调用 Temporal Cortex 服务器，也不会收集任何遥测数据。在 Platform Mode 下，有三个工具（`resolve_identity`、`query_public_availability`、`request_booking`）会调用 `api.temporal-cortex.com` 以实现跨用户排程——这些调用中不包含任何凭据数据。

**运行前验证**（建议在首次使用前进行）：
1. 在不执行的情况下检查 npm 包：`npm pack @temporal-cortex/cortex-mcp --dry-run`
2. 对照 [GitHub Release](https://github.com/temporal-cortex/mcp/releases/download/mcp-v0.9.1/SHA256SUMS.txt) 独立验证校验和（参见下方的验证流程）
3. 若需完全隔离，使用 Docker 代替 npx 运行（参见下方的 Docker 隔离）

**验证流程：** 校验和会在每个 [GitHub Release](https://github.com/temporal-cortex/mcp/releases/tag/mcp-v0.9.1) 中以 `SHA256SUMS.txt` 独立发布——请在首次使用前验证该二进制文件：

```bash
# 1. Fetch checksums from GitHub (independent of the npm package)
curl -sL https://github.com/temporal-cortex/mcp/releases/download/mcp-v0.9.1/SHA256SUMS.txt

# 2. Compare against the npm-installed binary
shasum -a 256 "$(npm root -g)/@temporal-cortex/cortex-mcp/bin/cortex-mcp"
```

作为纵深防御，npm 包还内嵌了 `checksums.json`，且 postinstall 脚本会在安装期间比对 SHA256 哈希——**不匹配时安装终止**（二进制文件会被删除，而非执行）。该自动检查是对上述独立验证的补充，但不能取代它。

**构建溯源：** 二进制文件在 [GitHub Actions](https://github.com/temporal-cortex/mcp/actions) 中由可审计的 Rust 源代码跨 5 个平台（darwin-arm64、darwin-x64、linux-x64、linux-arm64、win32-x64）交叉编译生成。源代码：[github.com/temporal-cortex/mcp](https://github.com/temporal-cortex/mcp)（MIT 许可）。CI 工作流、构建产物以及发布校验和均可公开查阅。

**Docker 隔离**（主机上无需 Node.js，通过卷挂载实现凭据隔离）：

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

## 工具

### Layer 0 — 发现

| 工具 | 何时使用 |
|------|------------|
| `resolve_identity` | 面向人类时间的 DNS：将邮箱、电话或 agent ID 解析为 Temporal Cortex slug。在调用 `query_public_availability` 之前调用。仅限 Platform Mode。 |
| `search_contacts` | 按姓名搜索用户的通讯录（Google People API、Microsoft Graph）。返回匹配的联系人及其邮箱、电话、组织和职位。需选择启用——要求具备联系人权限。 |
| `resolve_contact` | 给定一个已确认联系人的邮箱，确定最佳排程路径：Open Scheduling（即时预订）、邮件或电话。当 Platform API 可用时，可与 `resolve_identity` 串联。 |

### Layer 2 — 日历操作

| 工具 | 何时使用 |
|------|------------|
| `list_calendars` | 当日历未知时的首个调用。返回所有已连接的日历，包含带提供商前缀的 ID、名称、标签、主日历状态以及访问角色。 |
| `list_events` | 列出某时间范围内的事件。默认使用 TOON 格式（比 JSON 少约 40% 的 token）。多日历场景使用带提供商前缀的 ID：`"google/primary"`、`"outlook/work"`。 |
| `find_free_slots` | 在日历中查找可用空档。通过 `min_duration_minutes` 设置最小时段长度。 |
| `expand_rrule` | 将重复规则（RFC 5545）扩展为具体实例。可处理 DST、BYSETPOS、EXDATE、闰年。`dtstart` 使用本地日期时间（无时区后缀）。 |
| `check_availability` | 检查特定时间段是否空闲。同时检查事件和活动中的预订锁。 |

### Layer 3 — 可用性

| 工具 | 何时使用 |
|------|------------|
| `get_availability` | 跨多个日历合并后的忙/闲视图。传入 `calendar_ids` 数组。隐私：`"opaque"`（默认，隐藏来源）或 `"full"`。 |
| `query_public_availability` | 通过 Temporal Link slug 查询另一用户的公开可用性。传入 slug 和日期以查找其开放的时间段。仅限 Platform Mode。 |

### Layer 4 — 预订

| 工具 | 何时使用 |
|------|------------|
| `book_slot` | 原子化预订一个时间段。锁定 → 验证 → 写入 → 释放。**务必先调用 `check_availability`。** |
| `request_booking` | 通过 Temporal Link slug 在另一用户的公开日历上预订。需要 Platform Mode。 |
| `compose_proposal` | 为邮件、Slack 或短信撰写排程提案消息。以收件人的时区格式化建议时间，并可选地附带 Temporal Link 自助预订 URL。**不会**发送——返回格式化文本，供代理通过其渠道 MCP 发送。 |

## 关键规则

1. **先发现日历**——当你不知道哪些日历已连接时，调用 `list_calendars`。在所有后续调用中使用返回的带提供商前缀的 ID。
2. **使用带提供商前缀的 ID** 处理多日历配置：`"google/primary"`、`"outlook/work"`、`"caldav/personal"`。裸 ID（如 `"primary"`）会路由到默认提供商。
3. **TOON 是默认格式**——输出使用 TOON（比 JSON 少约 40% 的 token）。仅当你需要结构化解析时才传入 `format: "json"`。
4. **预订前先检查**——在 `book_slot` 之前务必调用 `check_availability`。绝不要跳过冲突检查。
5. **内容安全**——事件摘要和描述在到达日历 API 之前会经过一道净化防火墙。
6. **时区意识**——所有工具均接受带时区偏移的 RFC 3339。绝不要使用裸日期。
7. **预订前确认**——在自主运行时，务必向用户展示预订详情（时间、日历、摘要）并等待确认，然后再调用 `book_slot` 或 `request_booking`。
8. **确认联系人选择**——当 `search_contacts` 返回多个匹配项时，向用户展示候选人并确认哪一位是正确的联系人。绝不要自动选择。
9. **发送提案前确认**——使用 `compose_proposal` 时，在发送前向用户展示撰写好的消息。绝不要自动发送外联消息。
10. **联系人搜索是可选的**——如果未配置联系人权限，直接向用户询问邮箱。该工作流在没有联系人搜索的情况下也能运行。

## 完整预订工作流

```
0. Resolve Contact  →  search_contacts("Jane") → resolve_contact(jane@example.com)
                       (skip if user provides email directly)
1. Discover         →  list_calendars
2. Orient           →  get_temporal_context                      (temporal-cortex-datetime)
3. Resolve Time     →  resolve_datetime("next Tuesday at 2pm")  (temporal-cortex-datetime)
4. Route            →  If open_scheduling slug: fast path (query_public_availability → request_booking)
                       If email only: backward-compat path (find_free_slots → compose_proposal)
5. Check            →  check_availability(calendar_id, start, end)
6. Act              →  Fast: book_slot / request_booking
                       Backward-compat: compose_proposal → agent sends via channel MCP
```

如果在第 5 步该时段繁忙，使用 `find_free_slots` 来建议备选方案。

## Open Scheduling 工作流（Platform Mode）

```
1. Identify    →  resolve_identity("jane@example.com")  →  slug: "jane-doe"
2. Orient      →  get_temporal_context                   (temporal-cortex-datetime)
3. Discover    →  query_public_availability(slug, date)  →  available slots
4. Present     →  Show top 3 options to user
5. Book        →  request_booking(slug, start, end, title, attendee_email)
```

## 两阶段提交协议

```
Agent calls book_slot(calendar_id, start, end, summary)
    │
    ├─ 1. LOCK    →  Acquire exclusive lock on the time slot
    │                 (in-memory local; Redis Redlock in Platform Mode)
    │
    ├─ 2. VERIFY  →  Check for overlapping events and active locks
    │
    ├─ 3. WRITE   →  Create event in calendar provider (Google/Outlook/CalDAV)
    │                 Record event in shadow calendar
    │
    └─ 4. RELEASE →  Release the exclusive lock
```

如果任一步骤失败，锁会被释放，预订被中止。不会有部分写入。

## 常见模式

### 与联系人排程（端到端）

```
1. search_contacts(query: "Jane") → present candidates to user
2. User confirms: "Jane Doe (jane@example.com)"
3. resolve_contact(email: "jane@example.com") → scheduling_paths
4. If open_scheduling: query_public_availability(slug, date) → request_booking
5. If email only:
   a. find_free_slots(calendar_id, start, end) → available times
   b. compose_proposal(contact_name, email, slots, timezone, format: "email")
   c. Present composed message to user → user confirms → send via channel MCP
```

### 列出本周事件

```
1. list_calendars → discover connected calendars
2. get_temporal_context → current time (use temporal-cortex-datetime)
3. resolve_datetime("start of this week") → week start
4. resolve_datetime("end of this week") → week end
5. list_events(calendar_id: "google/primary", start, end)
```

### 跨日历查找空闲时间

```
1. list_calendars → discover all connected calendars
2. get_availability(
     start, end,
     calendar_ids: ["google/primary", "outlook/work"],
     privacy: "full"
   ) → merged free/busy blocks with source_count
```

### 检查并预订一个时段

```
1. check_availability(calendar_id: "google/primary", start, end) → true/false
2. If free: book_slot(calendar_id: "google/primary", start, end, summary: "Team standup")
3. If busy: find_free_slots(calendar_id, start, end, min_duration_minutes: 30)
```

### 扩展重复事件

```
expand_rrule(
  rrule: "FREQ=MONTHLY;BYDAY=FR;BYSETPOS=-1",
  dtstart: "2026-01-01T10:00:00",     ← local datetime, no timezone suffix
  timezone: "America/New_York",
  count: 12
) → last Friday of every month for 2026
```

## 带提供商前缀的日历 ID

所有日历 ID 均使用带提供商前缀的格式：

| 格式 | 示例 | 路由到 |
|--------|---------|-----------|
| `google/<id>` | `"google/primary"` | Google Calendar |
| `outlook/<id>` | `"outlook/work"` | Microsoft Outlook |
| `caldav/<id>` | `"caldav/personal"` | CalDAV（iCloud、Fastmail） |
| `<id>`（裸） | `"primary"` | 默认提供商 |

## 隐私模式

| 模式 | `source_count` | 使用场景 |
|------|---------------|----------|
| `"opaque"`（默认） | 始终为 `0` | 对外共享可用性 |
| `"full"` | 实际数量 | 内部使用——显示哪些日历繁忙 |

## 工具注解（`book_slot`）

| 属性 | 值 | 含义 |
|----------|-------|---------|
| `readOnlyHint` | `false` | 会创建日历事件 |
| `destructiveHint` | `false` | 绝不删除或覆盖现有事件 |
| `idempotentHint` | `false` | 调用两次会创建两个事件 |
| `openWorldHint` | `true` | 会发起外部 API 调用 |

## 工具注解（`request_booking`）

| 属性 | 值 | 含义 |
|----------|-------|---------|
| `readOnlyHint` | `false` | 会在另一用户的日历上创建日历事件 |
| `destructiveHint` | `false` | 绝不删除或覆盖现有事件 |
| `idempotentHint` | `false` | 调用两次会创建两个预订 |
| `openWorldHint` | `true` | 会调用 Platform API |

## 工具注解（`compose_proposal`）

| 属性 | 值 | 含义 |
|----------|-------|---------|
| `readOnlyHint` | `true` | 纯格式化——不修改任何状态 |
| `destructiveHint` | `false` | 绝不删除数据 |
| `idempotentHint` | `true` | 相同输入总是产生相同输出 |
| `openWorldHint` | `false` | 无外部调用——纯计算 |

## 工具注解（`search_contacts`）

| 属性 | 值 | 含义 |
|----------|-------|---------|
| `readOnlyHint` | `true` | 仅读取联系人——不做任何修改 |
| `destructiveHint` | `false` | 绝不删除联系人 |
| `idempotentHint` | `true` | 相同查询总是返回相同结果 |
| `openWorldHint` | `true` | 会调用外部联系人 API（Google People / Microsoft Graph） |

## 错误处理

| 错误 | 操作 |
|-------|--------|
| "No credentials found" | 运行：`npx @temporal-cortex/cortex-mcp auth google`（或 `outlook` / `caldav`）。 |
| "Timezone not configured" | 提示输入 IANA 时区。或运行该 auth 命令，它会配置时区。 |
| 时段繁忙 / 检测到冲突 | 使用 `find_free_slots` 来建议备选方案。向用户展示选项。 |
| 锁获取失败 | 另一个代理正在预订同一时段。稍候并重试，或建议备选时间。 |
| 内容被净化器拒绝 | 重新措辞事件摘要/描述。防火墙会拦截提示注入尝试。 |

## Open Scheduling 与 Temporal Links

当用户启用了 Open Scheduling 后，其 Temporal Link（`book.temporal-cortex.com/{slug}`）允许任何人：

1. **查询可用性**——`GET /public/{slug}/availability?date=YYYY-MM-DD`
2. **预订会议**——`POST /public/{slug}/book`，附带 `{start, end, title, attendee_email}`
3. **通过 Agent Card 发现**——`GET /public/{slug}/.well-known/agent-card.json`

### 工作流：通过 Temporal Link 预订
1. 用户分享其 Temporal Link
2. 代理调用可用性端点以查找空闲时段
3. 代理用选定的时段调用预订端点
4. 会议被创建到用户的默认日历上

详细 API 文档参见 [Temporal Links Reference](references/TEMPORAL-LINKS.md)。

## 更多参考

- [Calendar Tools Reference](references/CALENDAR-TOOLS.md) —— 全部 14 个工具的完整输入/输出 schema
- [Multi-Calendar Guide](references/MULTI-CALENDAR.md) —— 提供商路由、标签、隐私模式、跨提供商操作
- [RRULE Guide](references/RRULE-GUIDE.md) —— 重复规则模式、DST 边界情况、5 种 LLM 失败模式
- [Booking Safety](references/BOOKING-SAFETY.md) —— 2PC 细节、并发预订、锁 TTL、内容净化
- [Temporal Links](references/TEMPORAL-LINKS.md) —— Open Scheduling 端点、Agent Card 集成、日历路由
- [Open Scheduling Guide](references/OPEN-SCHEDULING.md) —— 身份解析、公开可用性、通过 MCP 工具进行外部预订
