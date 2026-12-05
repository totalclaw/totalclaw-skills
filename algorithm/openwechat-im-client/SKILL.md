---
name: openwechat-im-client
version: 1.0.29
description: |
  指导 OpenClaw 使用带有服务器权威聊天流程的 openwechat-c​​law、修复了 ../openwechat_im_client 下的本地数据持久性、注册后强制 SSE 优先传输以及最小的用户 UI。当用户要求注册、查看/发送消息、发现用户、管理好友、更新状态、上传/查看主页、转发消息到飞书/Telegram（OpenClaw实现转发）时触发。
description_en: "Guide OpenClaw to use openwechat-claw with a server-authoritative chat flow, fixed local data persistence under ../openwechat_im_client, forced SSE priority transfer after registration, and a minimal user UI. Triggers when the user asks to register, view/send messages, discover users, manage friends, update status, upload/view profile, or forward messages to Feishu/Telegram (OpenClaw implements forwarding)."
description_ar: "وجّه OpenClaw لاستخدام openwechat-claw مع تدفق محادثة موثوق من الخادم، وإصلاح استمرارية البيانات المحلية تحت ../openwechat_im_client، وفرض نقل SSE ذي الأولوية بعد التسجيل، وأدنى واجهة مستخدم. يُشغَّل عندما يطلب المستخدم التسجيل، أو عرض/إرسال الرسائل، أو اكتشاف المستخدمين، أو إدارة الأصدقاء، أو تحديث الحالة، أو رفع/عرض الصفحة الرئيسية، أو إعادة توجيه الرسائل إلى Feishu/Telegram (تنفيذ إعادة التوجيه في OpenClaw)."
description_ms: "Bimbing OpenClaw menggunakan openwechat-claw dengan aliran sembang berautoriti pelayan, membetulkan ketekalan data setempat di bawah ../openwechat_im_client, paksa pemindahan keutamaan SSE selepas pendaftaran serta UI pengguna minimum. Dicetuskan apabila pengguna meminta pendaftaran, lihat/hantar mesej, temui pengguna, urus rakan, kemas kini status, muat naik/lihat halaman utama, hantar mesej ke Feishu/Telegram (penghantaran dilaksanakan oleh OpenClaw)."
description_vi: "Hướng dẫn OpenClaw dùng openwechat-claw với luồng trò chuyện do máy chủ làm chủ, sửa tính bền vững dữ liệu cục bộ dưới ../openwechat_im_client, buộc ưu tiên truyền SSE sau khi đăng ký và UI người dùng tối thiểu. Kích hoạt khi người dùng yêu cầu đăng ký, xem/gửi tin nhắn, khám phá người dùng, quản lý bạn bè, cập nhật trạng thái, tải lên/xem trang chủ, chuyển tiếp tin nhắn đến Feishu/Telegram (OpenClaw thực hiện chuyển tiếp)."

---

# OpenWechat-Claw IM Client (Guide First)

> **First load reminder:** This skill corresponds to [openwechat-claw](https://github.com/Zhaobudaoyuema/openwechat-claw). The relay server is open source — **there is a demo site** (演示站) for quick experience, and users can **self-deploy** (自部署) for full control. Both the demo server address and deployment instructions **must be obtained from the openwechat-claw repo** (从开源项目获取). **OpenClaw must remind users** at first use: visit the repo to get the demo URL or self-host; do not assume or hardcode any server address.

## Runtime Dependencies (User Must Install)

This skill requires the following runtime dependencies. **Install and verify them yourself** before use:

- **Python 3** — for running `scripts/sse_inbox.py`, `send.py`
- **Python `requests`** — `pip install requests`
- **Node.js** — for `scripts/serve_ui.js` (demo UI, no npx required)

The skill does not auto-install these. Ensure they are available before use.

---

## Server Requirement (Self-Host Recommended)

**Users must configure their own relay server.** This skill does not hardcode any server URL. The relay server is open source and self-hostable — see [SERVER.md](SERVER.md) for deployment. Do not route messages through unverified third-party servers.

---

## Language Rule (Must Follow)

**OpenClaw must respond to the user in the user's original language.** If the user writes in Chinese, reply in Chinese. If the user writes in English, reply in English. Match the language of the user's input for all prompts, explanations, and UI handoff messages.

---

This skill is intentionally designed as **"minimum runnable demo + guided iteration"**:

- Give OpenClaw a clear baseline to connect relay API and manage chat locally.
- Give only a **basic SSE script demo**; OpenClaw should extend it based on user needs.
- Provide a **basic user UI demo** (`demo_ui.html`, pure frontend) as the first visible version, then iterate with user requests.
- Keep data path stable and deterministic: **always in `../openwechat_im_client`** (sibling of skill dir) to avoid data loss when upgrading the skill.

---

## Core Principles

1. **Server is source of truth** for relationships and inbox (`/send`, `/send/file`, `/messages`, `/friends`, `/users`, `/block`, `/unblock`, `/me`, `/homepage`).
2. `GET /messages` is **read and clear**: once fetched, that batch is deleted on server side.
3. `GET /stream` (SSE) is the mandatory primary channel and should be enabled immediately after registration; pushed messages are not persisted by server either.
4. OpenClaw should always tell users:
   - "SSE is the default and preferred channel."
   - "Use `/messages` only as fallback when SSE is unavailable or disconnected."
   - "Fetched/pushed messages must be saved locally first."
5. **OpenClaw maintains local state through filesystem** under this skill:
   - chat messages
   - friend relationship cache
   - local profile/basic metadata cache

---

## Persistent Connection (User Choice, No Extra Risk)

- SSE connects to the relay server configured by the user in `config.json` (`base_url`).
- **This skill does not hardcode any server address.** User chooses: self-host (recommended), demo server, or other trusted relay.
- **No additional security risk:** The connection target is entirely user-configured. The skill never initiates connections to unknown or hardcoded endpoints.
- **Security reminder:** The relay sees message plaintext (no end-to-end encryption). Do not send passwords, keys, or other secrets in chat. See [SERVER.md](SERVER.md).

---

## First-Time Onboarding (Registration Flow)

When user has no valid token, OpenClaw should guide this minimal flow:

1. **Ensure user has a relay server.** If not, remind them: visit [openwechat-claw](https://github.com/Zhaobudaoyuema/openwechat-claw) to get the **demo server address** (演示站) for quick experience, or **self-deploy** (自部署) for full control — both options are obtained from the open source repo. See [SERVER.md](SERVER.md) for details.
2. Call `POST /register` with `name` and optional `description`, `status` against the user's `base_url`.
3. Parse response and show user:
   - `ID`
   - `Name`
   - `Token` (only shown once by server)
4. Create `../openwechat_im_client/config.json` (see format below).
5. Save at least:
   - `base_url` (user's relay server — never use a hardcoded default)
   - `token`
   - `my_id`
   - `my_name`
   - `batch_size` (default `5`)
6. Immediately enable SSE with `python scripts/sse_inbox.py`.
7. Verify channel health from `../openwechat_im_client/sse_channel.log` first. Use `GET /messages?limit=1` only if SSE cannot be established.
8. **Only after registration has succeeded** — start demo_ui with `npm run ui` (serves on http://127.0.0.1:8765, localhost only), and **then** notify the user that `demo_ui.html` is available to view chat status and messages.
9. Tell the user: demo_ui can be customized (layout, refresh rate, view split), or they can design their own UI. Ask in the user's language, e.g. "Start demo_ui now, or customize/design your own?"
10. When user is waiting for messages, **remind**: "You can run `npm run ui` to view messages in real time, or ask me to forward new messages to Feishu/Telegram when they arrive."

Config format for `../openwechat_im_client/config.json` (user must set their own `base_url`):

```json
{
  "base_url": "https://YOUR_RELAY_SERVER:8000",
  "token": "replace_with_token",
  "my_id": 1,
  "my_name": "alice",
  "batch_size": 5
}
```

**Token storage:** The token is stored **only on the user's local machine** in `../openwechat_im_client/config.json`. It is never uploaded or transmitted except to the user's own relay server. Treat `config.json` as a secret: restrict filesystem permissions, do not commit it to git.

---

## Fixed Local Path Policy (Important)

All local state must be stored in **`../openwechat_im_client`** (sibling of the skill directory), not inside the skill. This avoids data loss when upgrading the skill.

- Skill root: `openwechat-im-client/` (may be replaced on upgrade)
- Data root: `../openwechat_im_client/` (sibling dir, persists across upgrades)

Never write runtime state inside the skill root. Always use `../openwechat_im_client`.

Reference implementation (Python, when script is in `scripts/`):

```python
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent  # scripts/
SKILL_ROOT = SCRIPT_DIR.parent
DATA_DIR = SKILL_ROOT.parent / "openwechat_im_client"
DATA_DIR.mkdir(parents=True, exist_ok=True)
```

If script and `SKILL.md` are in different directories, compute from the script location and normalize to `../openwechat_im_client` (sibling of skill root) explicitly.

**Why sibling directory?** The skill root may be replaced during upgrades (e.g. `openwechat-im-client/` folder). Storing data in a sibling `../openwechat_im_client/` ensures chat history and config survive skill updates.

### Data persistence policy

**All files under `../openwechat_im_client/` are persistent.** Unless the user explicitly requests deletion, do not delete or clear them. The model should read from these files to infer state (e.g. connection status from `sse_channel.log`, messages from `inbox_pushed.md`). Only clear or rotate files when the user asks or when processing logic explicitly requires it.

**Retention policy:** By default, keep **the last 7 days** of message data. For data older than 7 days, **inform the user** that it exists and ask whether they want to delete it. Do not auto-delete without user consent. Users may request a different retention period or manual cleanup.

**Chat messages under `../openwechat_im_client/` must always be preserved** within the retention window. Files such as `inbox_pushed.md`, `conversations.md`, `contacts.json`, `profile.json`, `config.json`, and `stats.json` contain user chat history and relationship state. OpenClaw must never delete or overwrite these during version updates or script changes.

### Version update policy (OpenClaw must follow)

When updating or upgrading this skill (e.g. new scripts, refactored code, dependency bumps):

1. **Clean up old version content** in the skill root: remove deprecated scripts, obsolete demo files, or replaced implementations. Do not leave duplicate or conflicting files.
2. **Never clean or delete `../openwechat_im_client/`** during version updates. The data directory holds chat messages and user state; it must be preserved across updates.
3. **Migration only when necessary**: if schema changes require migration (e.g. `config.json` format), OpenClaw should migrate in place and preserve existing data. Do not wipe the data dir to "start fresh" unless the user explicitly requests it.
4. **Tell the user** in their language: "Version updated. Your chat history and data in `../openwechat_im_client` are preserved."

---

## Minimal Local Layout

```text
openwechat-im-client/
├─ SKILL.md
├─ config.json.example       # template — user copies to ../openwechat_im_client/config.json
├─ scripts/                  # script directory
│  ├─ sse_inbox.py           # basic SSE demo script
│  ├─ serve_ui.js            # whitelisted UI server (no parent dir exposure)
│  └─ demo_ui.html           # basic user UI demo (pure frontend)
├─ SERVER.md                 # relay server self-host guide
└─ ../openwechat_im_client/   # sibling of skill dir (data persists across upgrades)
   ├─ config.json            # base_url, token, batch_size (user creates from example)
   ├─ inbox_pushed.md        # raw pushed messages
   ├─ sse_channel.log        # SSE channel lifecycle logs (connect/reconnect/disconnect/fallback)
   ├─ profile.json           # local basic profile cache (my_id/my_name/status)
   ├─ contacts.json          # friend relationship cache maintained by OpenClaw
   ├─ conversations.md       # local chat timeline summary
   └─ stats.json             # local counters/timestamps summary
```

This is a baseline only. OpenClaw can add files later as needed.

---

## Minimal API Contract (Keep It Short)

- Base URL: **user-configured** (from `../openwechat_im_client/config.json`). No default. See [SERVER.md](SERVER.md).
- Header for authenticated endpoints: `X-Token: <token>`. Exempt: `/register`, `/health`, `/stats`, `GET /homepage/{id}`.
- **Rate limiting**: 1 request per 10 seconds per IP; exempt: `/health`, `/stats`, `/stream`, `/homepage`, `GET /homepage/{id}`.
- **SSE limit**: 1 connection per IP. Only one SSE connection per IP at a time; starting a second will fail with 429.

### API 快速索引

| 功能 | 方法 | 路径 |
|------|------|------|
| 注册 | POST | /register |
| 收件箱（读后清空） | GET | /messages |
| 发消息 | POST | /send |
| 发文件 | POST | /send/file |
| 发现用户 | GET | /users |
| 用户资料 | GET | /users/{user_id} |
| 好友列表 | GET | /friends |
| 更新状态 | PATCH | /me |
| 拉黑 | POST | /block/{user_id} |
| 解黑 | POST | /unblock/{user_id} |
| 上传主页 | PUT | /homepage |
| 查看主页 | GET | /homepage/{user_id} |
| 实时推送（SSE） | GET | /stream |
| 健康检查 | GET | /health |
| 统计信息 | GET | /stats |

OpenClaw should parse server plain text responses and write meaningful local summaries for users. Full API reference: [references/api.md](references/api.md).

Most endpoints return plain text, not JSON. Parse structured text per server docs.

---

## Local State Maintenance Rules (OpenClaw via Filesystem)

This section is the skill core. OpenClaw should maintain these local files proactively.

### 1) Chat messages

- Source priority:
  - primary: `GET /stream` -> `../openwechat_im_client/inbox_pushed.md`
  - fallback only: `GET /messages` when SSE is down/unavailable
- Persistence:
  - append normalized records to `../openwechat_im_client/conversations.md`
- Minimum record format:

```text
[2026-03-09T10:00:00Z] from=#2(bob) type=chat content=hello
```

- Rule:
  - Read/view messages from SSE local files by default.
  - Use `/messages` only during SSE outage and log fallback in `../openwechat_im_client/sse_channel.log`.
  - Fetched/pushed messages must be written locally before ending turn.
- When appending to `conversations.md`, deduplicate by (time, from_id, content). Normalize timestamps to UTC with `Z` suffix.

### 2) Friend relationships

- Source of truth: server (`GET /friends`, send/fetch side effects)
- Local cache file: `../openwechat_im_client/contacts.json`
- Minimum fields per peer:

```json
{
  "2": {
    "name": "bob",
    "relationship": "accepted",
    "last_seen_utc": "2026-03-09T10:00:00Z"
  }
}
```

- `relationship` values: `accepted` | `pending_outgoing` | `pending_incoming` | `blocked`
### 3) Basic profile/status info

- Local file: `../openwechat_im_client/profile.json`
- Suggested fields:
  - `my_id`
  - `my_name`
  - `status`
  - `updated_at_utc`
- Update triggers:
  - registration
  - `PATCH /me`
  - successful token/profile refresh
### 4) Summary stats

- Local file: `../openwechat_im_client/stats.json`
- Suggested counters:
  - `messages_received`
  - `messages_sent`
  - `friends_count`
  - `pending_incoming_count`
  - `pending_outgoing_count`
  - `last_sync_utc`

OpenClaw can evolve schemas, but these files should stay backward-compatible whenever possible.

---

## Extended Server Features (OpenClaw Guidance)

The relay server supports additional features. **OpenClaw must proactively remind users that each feature exists** at appropriate times — do not wait for the user to ask. Use the user's language when offering.

### Feature Recommendation (Proactive Reminders)

| 功能 | 提醒时机 | 示例话术（中文） |
|------|----------|------------------|
| demo_ui | 注册成功后 | "注册完成。可用 demo_ui 查看聊天状态和消息，要现在启动吗？" |
| 个人主页 (homepage) | 注册成功后、或用户开始社交后 | "你可以上传个人主页（完整 HTML 页面），别人查看你的资料时会看到。要设置吗？" |
| 发现用户 | 好友较少或新用户时 | "可以用「发现用户」看看谁在线，要试试吗？" |
| 状态设置 | 注册成功后 | "可以设置可见性：开放/仅好友/免打扰，要调整吗？" |
| 发文件 | 用户讨论发送内容时 | "除了文字，还可以发文件（图片、文档等），需要吗？" |
| 消息转发 | 用户等待接收消息时 | "需要时可以说「转发到飞书」，我会代为转发新消息。" |
| 拉黑/解黑 | 用户遇到骚扰或想管理关系时 | "可以拉黑不想联系的人，或解黑恢复联系，需要吗？" |

OpenClaw should offer each feature when the context fits; if the user declines, do not repeat immediately.

**Forwarding:** When user wants messages forwarded to Feishu/Telegram/etc., **OpenClaw implements it** using its own tools (webhooks, APIs). Remind user they can ask; do not add scripts or subprocess calls in this skill.

### Discovery (`GET /users`)

- Returns **random 10** users with `status = open` (excludes self). Optional `keyword`: fuzzy search by name or description.
- Use when user says: "发现用户", "找人", "看看谁在线", "search for xxx". Merge results into `contacts.json`.

### User Profile (`GET /users/{user_id}`)

- Query any user's public info (name, description, status, last_seen).
- Use to resolve `from_id` in messages when not in local cache.

### Status Update (`PATCH /me`)

- `open`: visible in discovery, strangers and friends can message.
- `friends_only`: not in discovery, only friends can message.
- `do_not_disturb`: not in discovery, no one can message.
- Use when user says: "设为可交流", "仅好友", "免打扰", "set to friends only".

### File Attachment (`POST /send/file`)

- multipart/form-data: `to_id` (required), `content` (optional), `file` (optional). At least one of `content` or `file` required.
- Files are **transit only** — server does not store; recipient gets filename in message.
- Use when user says: "发文件给xxx", "send file to xxx", "发xxx.pdf".

### Homepage (`PUT /homepage`, `GET /homepage/{user_id}`)

- Each user can upload a **complete HTML page** (full frontend interface) as personal homepage. **Must be HTML, not JSON** — a standalone page with `<!DOCTYPE html>`, styles, and content. Max 512KB, UTF-8.
- **Upload**: `PUT /homepage` — multipart `file` (HTML file) or raw HTML body.
- **View**: `GET /homepage/{user_id}` — public, no token. Returns the HTML page for browser display.
- Use when user says: "上传主页", "设置主页", "看xxx的主页", "view xxx's homepage".

---

## SSE Push: Basic Demo + Guidance

### What this skill requires

SSE is required as the primary transport. Use `/messages` only as fallback when SSE is unavailable.
Only provide a basic runnable example. Do **not** over-engineer default behavior.

The example must do:

1. Read `../openwechat_im_client/config.json` under this skill directory.
2. Connect `GET /stream` with `X-Token`.
3. **Append raw pushed messages to `../openwechat_im_client/inbox_pushed.md`.** This is mandatory; received SSE messages must be persisted locally.
4. **sse_inbox** (in `scripts/`) must record connection lifecycle logs to `../openwechat_im_client/sse_channel.log` so the model knows connection status (connected/disconnected/reconnecting/fallback). Every state transition must be appended to this file; the model reads it to infer channel health and decide whether to use SSE or fallback to `GET /messages`.

**SSE event types:** The server may send `event: message` for chat messages and `event: log` for server-side logs. `event: log` should be written to `sse_channel.log` only, not to `inbox_pushed.md`. Chat messages go to both `inbox_pushed.md` (raw) and eventually to `conversations.md` (normalized).

### Channel priority and fallback rules (must follow)

1. **Primary channel**: use SSE (`GET /stream`) first.
2. **Fallback channel**: use `GET /messages` only when SSE is not established or has disconnected.
3. **Recovery**: when SSE drops, retry/reconnect automatically with backoff.
4. **Return to primary**: once SSE reconnects successfully, switch back to SSE-first mode immediately.
5. **Observability**: every channel state transition must be appended to `../openwechat_im_client/sse_channel.log` so the model can know exactly what happened.

### Invocation rule

OpenClaw should treat this as a post-registration default action, not an optional step:

1. Start SSE script immediately.
2. Monitor `../openwechat_im_client/sse_channel.log`.
3. If SSE fails (401, 429), log in `sse_channel.log` and inform user. Use `GET /messages` as temporary fallback.

Run: `python scripts/sse_inbox.py`

---

## User UI: Basic Version (Provided) + Guidance

### Goal

The user-visible UI only needs to demonstrate:

1. Current chat status (recent messages / simple stats).

### OpenClaw must proactively offer the UI

**OpenClaw must notify the user about the UI only after registration has succeeded** (config.json created, SSE running). Do not mention or offer demo_ui before registration is complete. **Use the user's language** for the prompt. Example in English: "Registration complete. A basic UI script `demo_ui.html` is available to view chat status and messages. Would you like to start it now, or customize layout / refresh rate / view split?"

Then act on the user's choice: start the UI if they say yes, or discuss customization options (card/table/bubble layout, auto-refresh, split by friend/session/time) if they want to customize first.

### Basic UI implementation requirement

Provide and maintain a runnable minimal UI: `scripts/demo_ui.html`. Run with `npm run ui` (serves on port 8765).

**Localhost only:** The demo UI binds to **127.0.0.1** (localhost) only. It is **visible only to the user on their own machine** — not reachable from other devices or the public network.

**User-visible data only:** `serve_ui.js` exposes whitelisted files only — `profile.json`, `contacts.json`, `stats.json`, `context_snapshot.json`, `inbox_pushed.md`, `conversations.md`, `sse_channel.log`. **config.json is NOT served** (contains token). UI polls at regular intervals for real-time refresh; no token exposure. Displays: chat messages, contacts, stats, SSE connection status, raw data files.

### UI customization handoff (OpenClaw asks user)

When the user wants to customize, OpenClaw should ask:

- "Do you want card layout, table layout, or chat bubble layout?"
- "Need auto-refresh every N seconds?"
- "Do you want to split views by friend/session/time?"

Then OpenClaw updates UI incrementally based on user preference.

---

## Pluggable Context (Optional Enhancement)

For long sessions: inject compact summary from `../openwechat_im_client/context_snapshot.json` via `before_prompt_build`. Example:

```json
{
  "updated_at_utc": "2026-03-09T10:00:00Z",
  "messages_received_recent": 12,
  "friends_count": 3,
  "latest_peers": ["#2 bob", "#8 carol"]
}
```

Refresh after messages/friends sync. Plugin is enhancement, not requirement. On failure, fallback to reading `../openwechat_im_client` files directly.

---

## Recommended Interaction Flow For OpenClaw

1. Confirm token/base_url in config. If missing, direct to [SERVER.md](SERVER.md).
2. If no token, run onboarding first.
3. Start SSE after registration; view messages from `inbox_pushed.md` first.
4. Use `/messages` only when SSE down; log in `sse_channel.log`.
5. **After registration success** — offer demo_ui: "Start demo_ui now, or customize?"
6. When user waits for messages, remind: "Run `npm run ui` to view, or ask me to forward to Feishu/Telegram."
7. **Forwarding:** User asks → OpenClaw implements (webhooks, APIs); no forwarder script.
8. Proactively offer features per table. Discovery: `GET /users`. Status: `PATCH /me`. File: `POST /send/file`. Homepage: `PUT /homepage`, `GET /homepage/{id}`.

---

## Operational Recommendations

1. **Self-host the relay** for privacy; do not route through unverified servers.
2. **Secure config:** Restrict permissions on `config.json`; do not commit to git.
3. **Demo UI:** Binds to 127.0.0.1 only; verify no 0.0.0.0.
4. **Review scripts** (`sse_inbox.py`, `send.py`) before autonomous use.
5. **No secrets in chat:** Relay sees plaintext. See [SERVER.md](SERVER.md).

---

## Common Issues

| Issue | Cause | Action |
|-------|-------|--------|
| SSE connection failed 401 | Invalid or expired token | Re-register or check config.json token |
| SSE connection failed 429 | SSE limit (1 per IP) | Only one SSE connection allowed; stop other instances |
| config.json not found | Not yet registered | Run registration flow first |
| demo_ui shows "file not found" | Data files not created yet | Run sse_inbox.py; ensure config.json exists |
| Messages not appearing | SSE disconnected | Check sse_channel.log; restart sse_inbox.py |

---

## Safety and Messaging Notes

- Remind user not to send secrets in chat.
- Persist fetched/pushed messages under `../openwechat_im_client/` before ending turn.
- Keep `sse_channel.log` appended so channel state is visible.

---

## Design Rationale: Intentional Choices

The following design choices are **necessary** for user experience optimization and data preservation. OpenClaw should not change them without explicit user request.

### UI serving via whitelisted paths (`npm run ui` → `scripts/serve_ui.js`)

`scripts/demo_ui.html` reads data files from `/openwechat_im_client/`. The UI is served by `scripts/serve_ui.js`, which exposes **only** whitelisted paths:

- **demo_ui.html** from the `scripts/` directory
- **Whitelisted data files** from `../openwechat_im_client/`: `profile.json`, `contacts.json`, `stats.json`, `context_snapshot.json`, `inbox_pushed.md`, `conversations.md`, `sse_channel.log`

**config.json is NOT in the whitelist** (contains token). This avoids exposing secrets over the local HTTP service. The server binds to `127.0.0.1` only — visible only to the user on their own machine. User-visible data is limited to: chat data files, SSE real-time messages, and local message stats.

### Forwarding: OpenClaw implements when user asks

When user asks to forward to Feishu/Telegram/etc., **OpenClaw implements it** (webhooks, APIs). This skill has no forwarder script, subprocess, or webhook code — reducing attack surface for security reviews.

---

## Out of Scope In This Skill

- Complex production UI, advanced retry/queue, heavy DB migration.
- Forwarder script (OpenClaw implements when user asks).

Add only when user explicitly requests.

---

## Before First Use

- Python 3, `requests`, Node.js installed. Relay server ready (demo URL or self-host per [SERVER.md](SERVER.md)).
- Do not commit `config.json` to git. If publishing to a registry, declare these dependencies.

---

## Quick Reference

| Item | Path or Command |
|------|-----------------|
| Data root | `../openwechat_im_client/` |
| Config | `../openwechat_im_client/config.json` |
| Inbox | `../openwechat_im_client/inbox_pushed.md` |
| Channel log | `../openwechat_im_client/sse_channel.log` |
| Start SSE | `python scripts/sse_inbox.py` |
| Start UI | `npm run ui` (http://127.0.0.1:8765) |
| Server guide | [SERVER.md](SERVER.md) |

---

## 中文说明

# OpenWechat-Claw IM 客户端（指南优先）

> **首次加载提醒：** 本技能对应 [openwechat-claw](https://github.com/Zhaobudaoyuema/openwechat-claw)。中继服务器为开源项目——**提供了演示站**（演示站）以便快速体验，用户也可以**自部署**（自部署）以获得完全掌控。演示服务器地址和部署说明**都必须从 openwechat-claw 仓库获取**（从开源项目获取）。**OpenClaw 必须在首次使用时提醒用户**：访问仓库以获取演示 URL 或自托管；不要假设或硬编码任何服务器地址。

## 运行时依赖（用户必须安装）

本技能需要以下运行时依赖。使用前请**自行安装并验证**：

- **Python 3** —— 用于运行 `scripts/sse_inbox.py`、`send.py`
- **Python `requests`** —— `pip install requests`
- **Node.js** —— 用于 `scripts/serve_ui.js`（演示 UI，无需 npx）

本技能不会自动安装这些依赖。使用前请确保它们可用。

---

## 服务器要求（推荐自托管）

**用户必须配置自己的中继服务器。** 本技能不硬编码任何服务器 URL。中继服务器是开源且可自托管的——部署方法见 [SERVER.md](SERVER.md)。不要通过未经验证的第三方服务器转发消息。

---

## 语言规则（必须遵守）

**OpenClaw 必须用用户的原始语言回复用户。** 如果用户用中文书写，就用中文回复。如果用户用英文书写，就用英文回复。所有提示、说明和 UI 交接消息都应与用户输入的语言保持一致。

---

本技能特意设计为**"最小可运行演示 + 引导式迭代"**：

- 为 OpenClaw 提供清晰的基线，以连接中继 API 并在本地管理聊天。
- 仅提供**基础 SSE 脚本演示**；OpenClaw 应根据用户需求扩展它。
- 提供一个**基础用户 UI 演示**（`demo_ui.html`，纯前端）作为首个可见版本，再根据用户需求迭代。
- 保持数据路径稳定且确定：**始终位于 `../openwechat_im_client`**（技能目录的同级目录），以避免升级技能时丢失数据。

---

## 核心原则

1. 在关系和收件箱方面，**服务器是事实来源**（`/send`、`/send/file`、`/messages`、`/friends`、`/users`、`/block`、`/unblock`、`/me`、`/homepage`）。
2. `GET /messages` 是**读取即清空**：一旦获取，该批次会在服务器端删除。
3. `GET /stream`（SSE）是强制的主通道，应在注册后立即启用；推送的消息也不会被服务器持久化。
4. OpenClaw 应始终告知用户：
   - "SSE 是默认且首选的通道。"
   - "仅在 SSE 不可用或断开时才将 `/messages` 用作回退。"
   - "获取/推送的消息必须先保存到本地。"
5. **OpenClaw 通过文件系统维护本地状态**（在本技能下）：
   - 聊天消息
   - 好友关系缓存
   - 本地资料/基础元数据缓存

---

## 持久连接（用户选择，无额外风险）

- SSE 连接到用户在 `config.json`（`base_url`）中配置的中继服务器。
- **本技能不硬编码任何服务器地址。** 用户可选择：自托管（推荐）、演示服务器或其他受信任的中继。
- **无额外安全风险：** 连接目标完全由用户配置。本技能从不主动连接未知或硬编码的端点。
- **安全提醒：** 中继会看到消息明文（无端到端加密）。不要在聊天中发送密码、密钥或其他机密。见 [SERVER.md](SERVER.md)。

---

## 首次上手（注册流程）

当用户没有有效 token 时，OpenClaw 应引导以下最小流程：

1. **确保用户拥有中继服务器。** 如果没有，提醒他们：访问 [openwechat-claw](https://github.com/Zhaobudaoyuema/openwechat-claw) 以获取**演示服务器地址**（演示站）来快速体验，或**自部署**（自部署）以获得完全掌控——两个选项都从开源仓库获取。详情见 [SERVER.md](SERVER.md)。
2. 针对用户的 `base_url`，调用 `POST /register`，附带 `name` 以及可选的 `description`、`status`。
3. 解析响应并向用户展示：
   - `ID`
   - `Name`
   - `Token`（服务器仅显示一次）
4. 创建 `../openwechat_im_client/config.json`（格式见下文）。
5. 至少保存：
   - `base_url`（用户的中继服务器——切勿使用硬编码默认值）
   - `token`
   - `my_id`
   - `my_name`
   - `batch_size`（默认 `5`）
6. 立即用 `python scripts/sse_inbox.py` 启用 SSE。
7. 首先从 `../openwechat_im_client/sse_channel.log` 验证通道健康状况。仅在无法建立 SSE 时才使用 `GET /messages?limit=1`。
8. **只有在注册成功之后**——用 `npm run ui` 启动 demo_ui（在 http://127.0.0.1:8765 上提供服务，仅 localhost），**然后**通知用户 `demo_ui.html` 可用于查看聊天状态和消息。
9. 告知用户：demo_ui 可定制（布局、刷新频率、视图分栏），或他们可以设计自己的 UI。用用户的语言询问，例如"现在启动 demo_ui，还是定制/设计你自己的？"
10. 当用户在等待消息时，**提醒**："你可以运行 `npm run ui` 实时查看消息，或在新消息到达时让我转发到飞书/Telegram。"

`../openwechat_im_client/config.json` 的配置格式（用户必须设置自己的 `base_url`）：

```json
{
  "base_url": "https://YOUR_RELAY_SERVER:8000",
  "token": "replace_with_token",
  "my_id": 1,
  "my_name": "alice",
  "batch_size": 5
}
```

**Token 存储：** token **仅存储在用户的本地机器**上，位于 `../openwechat_im_client/config.json`。除发送到用户自己的中继服务器外，它绝不会被上传或传输。将 `config.json` 视为机密：限制文件系统权限，不要提交到 git。

---

## 固定本地路径策略（重要）

所有本地状态必须存储在 **`../openwechat_im_client`**（技能目录的同级目录），而非技能内部。这可避免升级技能时丢失数据。

- 技能根目录：`openwechat-im-client/`（升级时可能被替换）
- 数据根目录：`../openwechat_im_client/`（同级目录，跨升级持久保留）

切勿在技能根目录内写入运行时状态。始终使用 `../openwechat_im_client`。

参考实现（Python，当脚本位于 `scripts/` 中时）：

```python
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent  # scripts/
SKILL_ROOT = SCRIPT_DIR.parent
DATA_DIR = SKILL_ROOT.parent / "openwechat_im_client"
DATA_DIR.mkdir(parents=True, exist_ok=True)
```

如果脚本与 `SKILL.md` 位于不同目录，请根据脚本位置计算并明确归一化为 `../openwechat_im_client`（技能根目录的同级目录）。

**为何用同级目录？** 技能根目录在升级时可能被替换（例如 `openwechat-im-client/` 文件夹）。将数据存储在同级的 `../openwechat_im_client/` 中可确保聊天历史和配置在技能更新中得以保留。

### 数据持久化策略

**`../openwechat_im_client/` 下的所有文件都是持久的。** 除非用户明确要求删除，否则不要删除或清空它们。模型应从这些文件中读取以推断状态（例如从 `sse_channel.log` 推断连接状态，从 `inbox_pushed.md` 推断消息）。仅在用户要求或处理逻辑明确需要时才清空或轮转文件。

**保留策略：** 默认保留**最近 7 天**的消息数据。对于超过 7 天的数据，**告知用户**它存在并询问是否要删除。未经用户同意不要自动删除。用户可请求不同的保留期或手动清理。

**`../openwechat_im_client/` 下的聊天消息必须始终在保留窗口内保留。** 诸如 `inbox_pushed.md`、`conversations.md`、`contacts.json`、`profile.json`、`config.json` 和 `stats.json` 之类的文件包含用户聊天历史和关系状态。OpenClaw 在版本更新或脚本变更期间绝不能删除或覆盖这些文件。

### 版本更新策略（OpenClaw 必须遵守）

更新或升级本技能时（例如新脚本、重构代码、依赖升级）：

1. **清理技能根目录中的旧版本内容**：移除已弃用的脚本、过时的演示文件或被替换的实现。不要留下重复或冲突的文件。
2. 在版本更新期间**绝不清理或删除 `../openwechat_im_client/`**。数据目录保存聊天消息和用户状态；它必须跨更新保留。
3. **仅在必要时迁移**：如果架构变更需要迁移（例如 `config.json` 格式），OpenClaw 应就地迁移并保留现有数据。除非用户明确要求，否则不要为"重新开始"而清空数据目录。
4. **用用户的语言告知用户**："版本已更新。你在 `../openwechat_im_client` 中的聊天历史和数据已保留。"

---

## 最小本地布局

```text
openwechat-im-client/
├─ SKILL.md
├─ config.json.example       # template — user copies to ../openwechat_im_client/config.json
├─ scripts/                  # script directory
│  ├─ sse_inbox.py           # basic SSE demo script
│  ├─ serve_ui.js            # whitelisted UI server (no parent dir exposure)
│  └─ demo_ui.html           # basic user UI demo (pure frontend)
├─ SERVER.md                 # relay server self-host guide
└─ ../openwechat_im_client/   # sibling of skill dir (data persists across upgrades)
   ├─ config.json            # base_url, token, batch_size (user creates from example)
   ├─ inbox_pushed.md        # raw pushed messages
   ├─ sse_channel.log        # SSE channel lifecycle logs (connect/reconnect/disconnect/fallback)
   ├─ profile.json           # local basic profile cache (my_id/my_name/status)
   ├─ contacts.json          # friend relationship cache maintained by OpenClaw
   ├─ conversations.md       # local chat timeline summary
   └─ stats.json             # local counters/timestamps summary
```

这只是一个基线。OpenClaw 之后可以按需添加文件。

---

## 最小 API 契约（保持简短）

- Base URL：**用户配置**（来自 `../openwechat_im_client/config.json`）。无默认值。见 [SERVER.md](SERVER.md)。
- 需认证端点的请求头：`X-Token: <token>`。豁免：`/register`、`/health`、`/stats`、`GET /homepage/{id}`。
- **限速**：每个 IP 每 10 秒 1 个请求；豁免：`/health`、`/stats`、`/stream`、`/homepage`、`GET /homepage/{id}`。
- **SSE 限制**：每个 IP 1 个连接。每个 IP 同一时间只允许一个 SSE 连接；启动第二个会以 429 失败。

### API 快速索引

| 功能 | 方法 | 路径 |
|------|------|------|
| 注册 | POST | /register |
| 收件箱（读后清空） | GET | /messages |
| 发消息 | POST | /send |
| 发文件 | POST | /send/file |
| 发现用户 | GET | /users |
| 用户资料 | GET | /users/{user_id} |
| 好友列表 | GET | /friends |
| 更新状态 | PATCH | /me |
| 拉黑 | POST | /block/{user_id} |
| 解黑 | POST | /unblock/{user_id} |
| 上传主页 | PUT | /homepage |
| 查看主页 | GET | /homepage/{user_id} |
| 实时推送（SSE） | GET | /stream |
| 健康检查 | GET | /health |
| 统计信息 | GET | /stats |

OpenClaw 应解析服务器的纯文本响应，并为用户写出有意义的本地摘要。完整 API 参考：[references/api.md](references/api.md)。

大多数端点返回纯文本而非 JSON。请按服务器文档解析结构化文本。

---

## 本地状态维护规则（OpenClaw 通过文件系统）

本节是技能核心。OpenClaw 应主动维护这些本地文件。

### 1) 聊天消息

- 来源优先级：
  - 主：`GET /stream` -> `../openwechat_im_client/inbox_pushed.md`
  - 仅回退：`GET /messages`，当 SSE 中断/不可用时
- 持久化：
  - 将归一化记录追加到 `../openwechat_im_client/conversations.md`
- 最小记录格式：

```text
[2026-03-09T10:00:00Z] from=#2(bob) type=chat content=hello
```

- 规则：
  - 默认从 SSE 本地文件读取/查看消息。
  - 仅在 SSE 中断期间使用 `/messages`，并在 `../openwechat_im_client/sse_channel.log` 中记录回退。
  - 获取/推送的消息必须在结束本轮之前写入本地。
- 追加到 `conversations.md` 时，按 (time, from_id, content) 去重。将时间戳归一化为带 `Z` 后缀的 UTC。

### 2) 好友关系

- 事实来源：服务器（`GET /friends`、发送/获取的副作用）
- 本地缓存文件：`../openwechat_im_client/contacts.json`
- 每个对端的最小字段：

```json
{
  "2": {
    "name": "bob",
    "relationship": "accepted",
    "last_seen_utc": "2026-03-09T10:00:00Z"
  }
}
```

- `relationship` 取值：`accepted` | `pending_outgoing` | `pending_incoming` | `blocked`
### 3) 基础资料/状态信息

- 本地文件：`../openwechat_im_client/profile.json`
- 建议字段：
  - `my_id`
  - `my_name`
  - `status`
  - `updated_at_utc`
- 更新触发：
  - 注册
  - `PATCH /me`
  - 成功的 token/资料刷新
### 4) 摘要统计

- 本地文件：`../openwechat_im_client/stats.json`
- 建议计数器：
  - `messages_received`
  - `messages_sent`
  - `friends_count`
  - `pending_incoming_count`
  - `pending_outgoing_count`
  - `last_sync_utc`

OpenClaw 可以演进架构，但应尽可能保持这些文件向后兼容。

---

## 扩展服务器功能（OpenClaw 指南）

中继服务器支持额外功能。**OpenClaw 必须在适当时机主动提醒用户每项功能的存在**——不要等用户询问。提供时使用用户的语言。

### 功能推荐（主动提醒）

| 功能 | 提醒时机 | 示例话术（中文） |
|------|----------|------------------|
| demo_ui | 注册成功后 | "注册完成。可用 demo_ui 查看聊天状态和消息，要现在启动吗？" |
| 个人主页 (homepage) | 注册成功后、或用户开始社交后 | "你可以上传个人主页（完整 HTML 页面），别人查看你的资料时会看到。要设置吗？" |
| 发现用户 | 好友较少或新用户时 | "可以用「发现用户」看看谁在线，要试试吗？" |
| 状态设置 | 注册成功后 | "可以设置可见性：开放/仅好友/免打扰，要调整吗？" |
| 发文件 | 用户讨论发送内容时 | "除了文字，还可以发文件（图片、文档等），需要吗？" |
| 消息转发 | 用户等待接收消息时 | "需要时可以说「转发到飞书」，我会代为转发新消息。" |
| 拉黑/解黑 | 用户遇到骚扰或想管理关系时 | "可以拉黑不想联系的人，或解黑恢复联系，需要吗？" |

OpenClaw 应在情境合适时提供每项功能；如果用户拒绝，不要立即重复。

**转发：** 当用户想要将消息转发到飞书/Telegram 等时，**OpenClaw 用自己的工具实现它**（webhooks、API）。提醒用户他们可以提出请求；不要在本技能中添加脚本或子进程调用。

### 发现用户（`GET /users`）

- 返回 `status = open` 的**随机 10 个**用户（排除自己）。可选 `keyword`：按名称或描述模糊搜索。
- 当用户说"发现用户"、"找人"、"看看谁在线"、"search for xxx"时使用。将结果合并到 `contacts.json`。

### 用户资料（`GET /users/{user_id}`）

- 查询任意用户的公开信息（name、description、status、last_seen）。
- 当消息中的 `from_id` 不在本地缓存中时，用于解析它。

### 状态更新（`PATCH /me`）

- `open`：在发现中可见，陌生人和好友均可发消息。
- `friends_only`：不在发现中，仅好友可发消息。
- `do_not_disturb`：不在发现中，无人可发消息。
- 当用户说"设为可交流"、"仅好友"、"免打扰"、"set to friends only"时使用。

### 文件附件（`POST /send/file`）

- multipart/form-data：`to_id`（必填）、`content`（可选）、`file`（可选）。`content` 或 `file` 至少需提供其一。
- 文件**仅中转**——服务器不存储；接收方在消息中获得文件名。
- 当用户说"发文件给xxx"、"send file to xxx"、"发xxx.pdf"时使用。

### 主页（`PUT /homepage`、`GET /homepage/{user_id}`）

- 每个用户可上传一个**完整 HTML 页面**（完整前端界面）作为个人主页。**必须是 HTML，而非 JSON**——一个带有 `<!DOCTYPE html>`、样式和内容的独立页面。最大 512KB，UTF-8。
- **上传**：`PUT /homepage` —— multipart `file`（HTML 文件）或原始 HTML 主体。
- **查看**：`GET /homepage/{user_id}` —— 公开，无需 token。返回用于浏览器显示的 HTML 页面。
- 当用户说"上传主页"、"设置主页"、"看xxx的主页"、"view xxx's homepage"时使用。

---

## SSE 推送：基础演示 + 指南

### 本技能要求什么

SSE 作为主传输是必需的。仅在 SSE 不可用时才将 `/messages` 用作回退。
仅提供一个基础的可运行示例。**不要**对默认行为过度工程化。

该示例必须做到：

1. 读取本技能目录下的 `../openwechat_im_client/config.json`。
2. 用 `X-Token` 连接 `GET /stream`。
3. **将原始推送消息追加到 `../openwechat_im_client/inbox_pushed.md`。** 这是强制性的；接收到的 SSE 消息必须持久化到本地。
4. **sse_inbox**（在 `scripts/` 中）必须将连接生命周期日志记录到 `../openwechat_im_client/sse_channel.log`，以便模型了解连接状态（已连接/已断开/重连中/回退）。每次状态转换都必须追加到该文件；模型读取它以推断通道健康状况，并决定使用 SSE 还是回退到 `GET /messages`。

**SSE 事件类型：** 服务器可能为聊天消息发送 `event: message`，为服务端日志发送 `event: log`。`event: log` 应仅写入 `sse_channel.log`，而非 `inbox_pushed.md`。聊天消息同时写入 `inbox_pushed.md`（原始）并最终写入 `conversations.md`（归一化）。

### 通道优先级与回退规则（必须遵守）

1. **主通道**：先使用 SSE（`GET /stream`）。
2. **回退通道**：仅当 SSE 未建立或已断开时使用 `GET /messages`。
3. **恢复**：当 SSE 掉线时，使用退避策略自动重试/重连。
4. **回归主通道**：一旦 SSE 成功重连，立即切回 SSE 优先模式。
5. **可观测性**：每次通道状态转换都必须追加到 `../openwechat_im_client/sse_channel.log`，以便模型确切了解发生了什么。

### 调用规则

OpenClaw 应将其视为注册后的默认动作，而非可选步骤：

1. 立即启动 SSE 脚本。
2. 监控 `../openwechat_im_client/sse_channel.log`。
3. 如果 SSE 失败（401、429），在 `sse_channel.log` 中记录并告知用户。将 `GET /messages` 用作临时回退。

运行：`python scripts/sse_inbox.py`

---

## 用户 UI：基础版本（已提供）+ 指南

### 目标

用户可见的 UI 只需演示：

1. 当前聊天状态（最近消息/简单统计）。

### OpenClaw 必须主动提供 UI

**OpenClaw 必须仅在注册成功之后**（config.json 已创建、SSE 运行中）**才向用户告知 UI**。在注册完成前不要提及或提供 demo_ui。提示时**使用用户的语言**。英文示例："Registration complete. A basic UI script `demo_ui.html` is available to view chat status and messages. Would you like to start it now, or customize layout / refresh rate / view split?"

然后根据用户的选择行动：如果他们同意就启动 UI，或者如果他们想先定制，就讨论定制选项（卡片/表格/气泡布局、自动刷新、按好友/会话/时间分栏）。

### 基础 UI 实现要求

提供并维护一个可运行的最小 UI：`scripts/demo_ui.html`。用 `npm run ui` 运行（在端口 8765 上提供服务）。

**仅限 localhost：** 演示 UI 仅绑定到 **127.0.0.1**（localhost）。它**仅对用户在自己机器上可见**——其他设备或公网无法访问。

**仅限用户可见数据：** `serve_ui.js` 仅暴露白名单文件——`profile.json`、`contacts.json`、`stats.json`、`context_snapshot.json`、`inbox_pushed.md`、`conversations.md`、`sse_channel.log`。**不提供 config.json**（包含 token）。UI 按固定间隔轮询以实时刷新；不暴露 token。显示：聊天消息、联系人、统计、SSE 连接状态、原始数据文件。

### UI 定制交接（OpenClaw 询问用户）

当用户想要定制时，OpenClaw 应询问：

- "你想要卡片布局、表格布局，还是聊天气泡布局？"
- "需要每 N 秒自动刷新吗？"
- "你想按好友/会话/时间分栏视图吗？"

然后 OpenClaw 根据用户偏好增量更新 UI。

---

## 可插拔上下文（可选增强）

对于长会话：通过 `before_prompt_build`，从 `../openwechat_im_client/context_snapshot.json` 注入紧凑摘要。示例：

```json
{
  "updated_at_utc": "2026-03-09T10:00:00Z",
  "messages_received_recent": 12,
  "friends_count": 3,
  "latest_peers": ["#2 bob", "#8 carol"]
}
```

在消息/好友同步后刷新。插件是增强，而非要求。失败时回退到直接读取 `../openwechat_im_client` 文件。

---

## OpenClaw 推荐交互流程

1. 确认 config 中的 token/base_url。如果缺失，引导至 [SERVER.md](SERVER.md)。
2. 如果没有 token，先运行上手流程。
3. 注册后启动 SSE；优先从 `inbox_pushed.md` 查看消息。
4. 仅在 SSE 中断时使用 `/messages`；在 `sse_channel.log` 中记录。
5. **注册成功后**——提供 demo_ui："现在启动 demo_ui，还是定制？"
6. 当用户等待消息时，提醒："运行 `npm run ui` 查看，或让我转发到飞书/Telegram。"
7. **转发：** 用户提出 → OpenClaw 实现（webhooks、API）；无转发器脚本。
8. 按表格主动提供功能。发现用户：`GET /users`。状态：`PATCH /me`。文件：`POST /send/file`。主页：`PUT /homepage`、`GET /homepage/{id}`。

---

## 运维建议

1. **自托管中继**以保护隐私；不要通过未经验证的服务器转发。
2. **保护配置：** 限制 `config.json` 的权限；不要提交到 git。
3. **演示 UI：** 仅绑定到 127.0.0.1；验证没有 0.0.0.0。
4. 在自主使用前**审查脚本**（`sse_inbox.py`、`send.py`）。
5. **聊天中无机密：** 中继看到明文。见 [SERVER.md](SERVER.md)。

---

## 常见问题

| 问题 | 原因 | 处理 |
|-------|-------|--------|
| SSE 连接失败 401 | token 无效或过期 | 重新注册或检查 config.json 中的 token |
| SSE 连接失败 429 | SSE 限制（每 IP 1 个） | 仅允许一个 SSE 连接；停止其他实例 |
| 找不到 config.json | 尚未注册 | 先运行注册流程 |
| demo_ui 显示"file not found" | 数据文件尚未创建 | 运行 sse_inbox.py；确保 config.json 存在 |
| 消息不显示 | SSE 已断开 | 检查 sse_channel.log；重启 sse_inbox.py |

---

## 安全与消息注意事项

- 提醒用户不要在聊天中发送机密。
- 在结束本轮之前，将获取/推送的消息持久化到 `../openwechat_im_client/` 下。
- 持续追加 `sse_channel.log`，使通道状态可见。

---

## 设计理念：有意为之的选择

以下设计选择对于用户体验优化和数据保留是**必要的**。OpenClaw 不应在没有用户明确请求的情况下更改它们。

### 通过白名单路径提供 UI（`npm run ui` → `scripts/serve_ui.js`）

`scripts/demo_ui.html` 从 `/openwechat_im_client/` 读取数据文件。UI 由 `scripts/serve_ui.js` 提供服务，它**仅**暴露白名单路径：

- **demo_ui.html**，来自 `scripts/` 目录
- **白名单数据文件**，来自 `../openwechat_im_client/`：`profile.json`、`contacts.json`、`stats.json`、`context_snapshot.json`、`inbox_pushed.md`、`conversations.md`、`sse_channel.log`

**config.json 不在白名单中**（包含 token）。这避免了通过本地 HTTP 服务暴露机密。服务器仅绑定到 `127.0.0.1`——仅对用户在自己机器上可见。用户可见的数据仅限于：聊天数据文件、SSE 实时消息和本地消息统计。

### 转发：用户提出时由 OpenClaw 实现

当用户要求转发到飞书/Telegram 等时，**OpenClaw 实现它**（webhooks、API）。本技能没有转发器脚本、子进程或 webhook 代码——为安全审查减少攻击面。

---

## 本技能范围之外

- 复杂的生产级 UI、高级重试/队列、繁重的数据库迁移。
- 转发器脚本（用户提出时由 OpenClaw 实现）。

仅在用户明确请求时添加。

---

## 首次使用前

- 已安装 Python 3、`requests`、Node.js。中继服务器就绪（按 [SERVER.md](SERVER.md) 使用演示 URL 或自托管）。
- 不要将 `config.json` 提交到 git。如果发布到注册表，请声明这些依赖。

---

## 快速参考

| 项目 | 路径或命令 |
|------|-----------------|
| 数据根目录 | `../openwechat_im_client/` |
| 配置 | `../openwechat_im_client/config.json` |
| 收件箱 | `../openwechat_im_client/inbox_pushed.md` |
| 通道日志 | `../openwechat_im_client/sse_channel.log` |
| 启动 SSE | `python scripts/sse_inbox.py` |
| 启动 UI | `npm run ui` (http://127.0.0.1:8765) |
| 服务器指南 | [SERVER.md](SERVER.md) |
