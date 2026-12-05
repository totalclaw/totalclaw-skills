---
name: agent-chat-ux
version: 1.4.0
author: Charles Sears
description: "面向 OpenClaw Control UI 的多智能体 UX —— 智能体选择器、按智能体划分的会话、带搜索的会话历史查看器、带友好名称的智能体过滤 Sessions 标签页、创建智能体向导、emoji 选择器，以及后端智能体 CRUD。"
description_en: "Multi-agent UX for the TotalClaw Control UI — agent selector, per-agent sessions, a session history viewer with search, an agent-filtered Sessions tab with friendly names, a create-agent wizard, an emoji picker, and backend agent CRUD."
description_ar: "تجربة استخدام متعددة الوكلاء لواجهة التحكم في TotalClaw — محدّد الوكلاء، وجلسات لكل وكيل، وعارض سجل الجلسات مع البحث، وعلامة تبويب الجلسات المفلترة حسب الوكيل بأسماء ودّية، ومعالج إنشاء وكيل، ومنتقي رموز تعبيرية، وعمليات إنشاء وقراءة وتحديث وحذف للوكلاء في الخلفية."
description_ms: "UX berbilang ejen untuk TotalClaw Control UI — pemilih ejen, sesi mengikut ejen, penyemak sejarah sesi dengan carian, tab Sessions yang ditapis mengikut ejen dengan nama mesra, wizard penciptaan ejen, pemilih emoji, dan CRUD ejen bahagian belakang."
description_vi: "Trải nghiệm người dùng đa tác nhân cho giao diện điều khiển TotalClaw — bộ chọn tác nhân, phiên riêng theo tác nhân, trình xem lịch sử phiên có tìm kiếm, tab Sessions lọc theo tác nhân với tên thân thiện, trình hướng dẫn tạo tác nhân, bộ chọn emoji và CRUD tác nhân ở phía máy chủ."
---

# agent-chat-ux

**name:** agent-chat-ux  
**version:** 1.4.0  
**author:** Charles Sears  
**description:** Multi-agent UX for OpenClaw Control UI — agent selector, per-agent sessions, session history viewer with search, agent-filtered Sessions tab with friendly names, Create Agent wizard, emoji picker, and backend agent CRUD.

---

## ⚠️ Security & Transparency Notes

Before applying this skill's patches, be aware of the following:

### Credential Access (`agents.wizard`)

The AI Wizard backend (`agents.wizard` RPC) calls the configured model provider API directly via HTTP. To do this it needs an API key. It resolves credentials in this exact order:

1. **Default config auth** — uses it if the resolved mode is `api-key` (most common)
2. **Auth profile store** — searches for the first `api_key`-type profile matching the provider. Reads only `provider` and `type` fields to find it; does not log or return values.
3. **Environment variable** — `ANTHROPIC_API_KEY` or `OPENAI_API_KEY` as a last resort

> **If you don't want the wizard reading your auth store**, set `ANTHROPIC_API_KEY` in your environment and ensure your default auth profile is already `api-key` mode — step 2 is skipped entirely in that case.

### External API Calls

`agents.wizard` makes a single HTTP POST to:
- `https://api.anthropic.com/v1/messages` (Anthropic models)
- `https://api.openai.com/v1/chat/completions` (OpenAI-compatible models)

No other outbound calls. The call carries your user-supplied description and nothing else from your system.

### Patch Scope

These patches modify **only** agent-related files:

| Patch | File modified | What it changes |
|---|---|---|
| `schema-agents.txt` | `src/gateway/protocol/schema/agents-models-skills.ts` | Adds `emoji` optional param to `AgentsUpdateParamsSchema` |
| `server-agents.txt` | `src/gateway/server-methods/agents.ts` | Adds `agents.wizard` RPC; fixes `agents.update` to write `- Emoji:` (not `- Avatar:`) so emoji edits persist correctly |
| `app-main.txt` | `ui/src/ui/app.ts` | Adds 19 `@state()` fields: 10 for Create Agent/Wizard + 9 for edit agent, delete agent |
| `app-render.txt` | `ui/src/ui/app-render.ts` | Wires create/wizard props + edit agent save handler (sends `emoji` param, not `avatar`; evicts identity cache after save) |
| `app-render-helpers.txt` | `ui/src/ui/app-render.helpers.ts` | Agent selector dropdown in chat header (uses `resolveAgentEmoji()` for correct emoji), per-agent session filter, `+` New Session button |
| `agents-view.txt` | `ui/src/ui/views/agents.ts` | Create Agent panel (manual + wizard modes, 103-emoji picker); Edit agent inline form (name/emoji/workspace); Delete agent with confirmation; always-editable Overview |
| `agents-utils.txt` | `ui/src/ui/views/agents-utils.ts` | `buildModelOptionsMulti()` for multi-select fallback dropdown |
| `agents-panels-cron.txt` | `ui/src/ui/views/agents-panels-status-files.ts` | Cron Jobs tab Scheduler card now shows agent-specific job count and next-wake (not global gateway stats) |

Each patch is scoped to a single concern. If any patch file modifies more than the files listed above, stop — you have an outdated copy.

### LLM Output Validation

Wizard model output is parsed as JSON and validated before use:
- Must be a JSON object with `name` (string), `emoji` (string), `soul` (string)
- `name` is capped at 100 characters, `emoji` at 10
- `soul` must be ≥ 20 characters
- Empty or non-JSON responses are rejected with a user-visible error — nothing is auto-created

### Source Code Modification

This skill applies `git apply` patches against `~/openclaw` and requires a UI + gateway rebuild. Changes are persistent. **Always backup before patching:**

```bash
cd ~/openclaw && git stash  # or git branch backup/pre-agent-ux
```

---

## What This Skill Adds

### 1. Agent Selector Dropdown in Chat Header
When multiple agents are configured, a dropdown appears **left of the session dropdown** in the chat header. Selecting an agent switches to that agent's most recent session (or falls back to a fresh webchat key for that agent). The session dropdown automatically filters to show **only sessions belonging to the selected agent**.

### 2. Per-Agent Session Filtering (Sorted Newest First)
Sessions are now scoped to the active agent and sorted newest-first. No more mixing other agents' cron jobs and subagent sessions into the current chat's session picker.

### 3. + New Session Button in Chat Header
A `+` icon button sits right of the session dropdown, allowing new sessions to be started without typing `/new`.

### 4. Create Agent Panel (Manual + AI Wizard)
The Agents tab gains a **+ Create Agent** button that expands a panel with two modes:

**Manual mode:**
- Agent name
- Workspace path (auto-generated from name if left blank)
- Emoji picker (see below)

**AI Wizard mode:**
- Describe the agent in plain English
- Click "Generate Agent" — AI generates name, emoji, and full SOUL.md
- Review the preview, then click "✅ Create This Agent"

After creation, the agents list **and** config form are both refreshed automatically — no "not found in config" error, no manual reload needed.

### 5. Emoji Picker Dropdown
The emoji field in Create Agent and Edit Agent forms is a **dropdown with 103 curated emojis** grouped into 5 categories (Tech & AI, People & Roles, Animals, Nature & Elements, Objects & Symbols), each showing the emoji and its name. A large live preview shows the selected emoji next to the dropdown.

### 6. Edit Agent Inline (Agents Overview)
The Agents Overview card now shows editable inputs directly — no toggle needed:
- **Name**, **Emoji** (dropdown, 103 emojis), **Workspace** are always editable
- Changes activate the bottom **Save** button — no separate inline Save/Cancel
- Emoji is saved as `- Emoji:` in IDENTITY.md (last-wins override of creation value); identity cache is evicted after save so changes appear immediately
- Edit uses the `emoji` param of `agents.update` (not `avatar`) so the correct IDENTITY.md key is written

### 7. Delete Agent
- 🗑️ **Delete** button appears in the Overview header for non-default agents
- Inline confirmation dialog before deletion; hidden for the main/default agent

### 8. Agent-Specific Cron Stats
The **Scheduler** card on the Cron Jobs tab previously showed global gateway stats (total job count, global next wake). Now:
- **Jobs** → count of cron jobs targeting *this agent only*
- **Next wake** → earliest `nextRunAtMs` across this agent's jobs (`n/a` if no jobs)
- **Subtitle** → "Agent cron scheduling status." (was "Gateway cron status.")
This means agents with no crons correctly show `Jobs: 0` / `Next wake: n/a`.

### 9. Agents Tab — Model Selector Cleanup
- Removed the redundant read-only "Primary Model" row from the Overview grid (it's already editable in the Model Selection section below)
- **Fallback models** converted from a free-text comma-separated input to a proper **`<select multiple>`** using the same full model catalog as the primary selector
- Added spacing and clear labels between primary and fallback fields
- Small hint "(hold Ctrl/⌘ to select multiple)" on the fallback selector

### 10. Backend — `agents.create` / `agents.update` / `agents.delete` / `agents.wizard`
New RPC handlers wired into the gateway:

| Method | Description |
|--------|-------------|
| `agents.create` | Provisions a new agent entry in config + scaffolds workspace (SOUL.md, AGENTS.md, USER.md) |
| `agents.update` | Patches agent config (name, workspace, model, identity, etc.) |
| `agents.delete` | Removes agent from config |
| `agents.wizard` | Calls the configured LLM to generate name, emoji, and SOUL.md from a plain-text description |

**Auth fix in `agents.wizard`:** Raw HTTP calls to the model API require an `api_key` token, not an OAuth/bearer token. The wizard now falls back to an explicit `api_key` profile (or `ANTHROPIC_API_KEY` env var) when the default resolved auth mode is `oauth` or `token`.

### 11. Session History Viewer (v1.4.0)
A modal overlay accessible from the **Sessions tab** that displays full conversation history for any session:
- **Agent dropdown filter** — scope sessions by agent
- **Session dropdown** — pick a session to view (filtered by agent)
- **Search bar** — debounced full-text search across message content (case-insensitive)
- **Role filter chips** — All / User / Assistant / System / Tool
- **Message timeline** — role icons (👤/🤖/⚙️/🔧), timestamps, and message text
- **Pagination** — "Load More" with count display (100 messages per page)
- Click "History" button on any row in the Sessions tab to open

### 12. Sessions Tab Overhaul (v1.4.0)
The Sessions tab now provides a unified multi-agent experience:
- **Agent filter dropdown** — filter sessions by agent (populated from `agents.list`)
- **Friendly session names** — "Main Session", "Cron: pipedream-token-refresh", "discord:#bot-chat" instead of raw keys like `agent:main:cron:cc63fdb3-...`
- **Agent identity column** — shows agent emoji + identity name (e.g. "🤖 Assistant") using `identity.name` → `name` → `id` fallback chain
- **Raw key shown as subtitle** — full technical key displayed in smaller muted monospace text below the friendly name
- **Label column removed** — redundant since the friendly name already incorporates label/displayName
- **CSS grid layout** — proper column alignment using `grid-template-columns` with proportional widths; headers align precisely with data
- **Empty state** — clear message when an agent has no sessions
- **Session count** — total/filtered count shown in the store info line
- **History button pre-selects** — clicking History on a row opens the modal with agent and session already selected, loading history immediately

### 13. Backend — `sessions.history` RPC (v1.4.0)
New RPC handler that reads full JSONL transcript files:

| Param | Type | Description |
|-------|------|-------------|
| `key` | string | Session key |
| `limit` | number | Max messages (default 200, max 500) |
| `offset` | number | Pagination offset |
| `search` | string | Full-text search filter |
| `rolesFilter` | string[] | Filter by role(s) |

Returns `{key, sessionId, agentId, total, offset, items[{role, text, timestamp}]}`.

---

## Files Changed

| File | Change |
|------|--------|
| `src/gateway/protocol/schema/agents-models-skills.ts` | Adds `emoji` optional param to `AgentsUpdateParamsSchema` |
| `src/gateway/server-methods/agents.ts` | `agents.wizard` RPC; `agents.update` emoji fix (writes `- Emoji:` not `- Avatar:`) |
| `ui/src/ui/app-render.helpers.ts` | Agent dropdown in chat (with `resolveAgentEmoji()`), per-agent session filter, `+` New Session button |
| `ui/src/ui/views/agents.ts` | Create Agent panel, 103-emoji picker, edit/delete agent UI, always-editable Overview |
| `ui/src/ui/views/agents-utils.ts` | `buildModelOptionsMulti()` for multi-select fallback model dropdown |
| `ui/src/ui/views/agents-panels-status-files.ts` | Cron Jobs tab Scheduler card: agent-specific job count + next wake |
| `ui/src/ui/app-render.ts` | Create/wizard props wiring + edit agent save handler (emoji param, cache eviction) + session history modal wiring + agent filter for Sessions tab + agent identity name resolution (`identity.name` fallback chain) + History button agent pre-selection |
| `ui/src/ui/app.ts` | 19 `@state()` fields: create/wizard (10) + edit/delete agent (9) + session history modal (8) + sessions agent filter (1) |
| `ui/src/ui/app-view-state.ts` | Session history modal + sessions agent filter type definitions |
| `ui/src/ui/views/sessions.ts` | Overhauled: friendly names, agent identity column, agent filter dropdown, CSS grid layout, History button, Label column removed |
| `ui/src/ui/views/sessions-history-modal.ts` | **New file:** Session history modal component |
| `src/gateway/protocol/schema/sessions.ts` | `SessionsHistoryParamsSchema` |
| `src/gateway/protocol/schema/types.ts` | `SessionsHistoryParams` type export |
| `src/gateway/protocol/index.ts` | `validateSessionsHistoryParams` + re-exports |
| `src/gateway/server-methods/sessions.ts` | `sessions.history` RPC handler |
| `ui/src/ui/app-chat.ts` | Removed `CHAT_SESSIONS_ACTIVE_MINUTES` time filter (was 120min, now 0 = show all sessions in chat dropdown) |

---

## UI Design & Styling Reference

This section documents the UI design decisions for anyone installing or extending this skill.

### Sessions Tab Layout
Uses **CSS grid** (`display: grid`) instead of the default OpenClaw `.table` flex layout for precise column alignment:

```css
.sessions-grid {
  grid-template-columns: 2fr 1.2fr 0.6fr 0.8fr 1fr 0.8fr 0.8fr auto;
  /* Session | Agent | Kind | Updated | Tokens | Thinking | Reasoning | Actions */
}
```

- **Headers**: 12px uppercase, letter-spacing 0.5px, `var(--text-muted)` color, bottom border
- **Rows**: `display: contents` for grid participation, subtle bottom border, hover highlight at 2% white opacity
- **Session name cell**: Friendly name as bold link (`var(--accent, #6366f1)`), raw key below in 11px muted monospace at 50% opacity
- **Agent column**: 13px text, emoji + identity name (e.g. "🤖 Assistant")
- **Selects**: `max-width: 100px` to prevent overflow

### Session History Modal
Dark overlay modal with the following structure:

```
┌──────────────────────────────────────────────────┐
│  Session History                            [✕]  │
│  [Agent ▼]  [Session ▼]                         │
│  [🔍 Search...]  [All] [User] [Asst] [Sys] [Tool]│
│  ─────────────────────────────────────────────── │
│  👤 User · Feb 23, 10:23 AM                     │
│  Hello, can you help me?                         │
│  ─────────────────────────────────────────────── │
│  🤖 Assistant · Feb 23, 10:23 AM                │
│  Of course! What do you need?                    │
│  ─────────────────────────────────────────────── │
│          [Load More ↓]  Showing 100 of 342       │
└──────────────────────────────────────────────────┘
```

**Key CSS variables used:**
- `var(--bg-card, #1a1a2e)` — modal background
- `var(--border, #333)` — borders
- `var(--accent, #6366f1)` — user role color, active chip
- `var(--text, #e0e0e0)` — message text
- `var(--border-subtle, rgba(255,255,255,0.06))` — message separators

**Role colors:**
| Role | Color |
|------|-------|
| User | `var(--accent, #6366f1)` (indigo) |
| Assistant | `#10b981` (emerald) |
| System | `#f59e0b` (amber) |
| Tool | `#8b5cf6` (violet) |

**Role icons:** 👤 User, 🤖 Assistant, ⚙️ System, 🔧 Tool, 💬 Other

### Session Name Resolution
The friendly name fallback chain:
1. `row.label` (user-set label)
2. `row.displayName` (server-computed, e.g. "discord:#bot-chat")
3. Smart key parsing:
   - `*:main` → "Main Session"
   - `*:cron:*:run:*` → "Cron Run"
   - `*:cron:*` → "Cron Job"
   - `*:subagent:*` → "Subagent"
   - `*:openai:*` → "OpenAI Session"
   - `*:<channel>:direct:<id>` → "Channel · id"
   - `*:<channel>:group:*` → "Channel Group"
4. Raw key as fallback

### Agent Identity Resolution
For the Agent column and dropdowns:
1. `agent.identity.name` (from IDENTITY.md — e.g. "Assistant")
2. `agent.name` (from config — e.g. "main")
3. `agent.id` (raw identifier)

Emoji: `agent.identity.emoji` with "🤖" as fallback.

### Chat Dropdown
The session dropdown in the chat header shows **all sessions** for the selected agent (no time filter). Previously limited to sessions active within 120 minutes, which hid older Discord channels and other sessions.

---

## Installation

This skill requires patching OpenClaw source files and a UI + gateway rebuild.

### Prerequisites
- OpenClaw source at `~/openclaw` (fork or local clone)
- `pnpm` installed (`npm install -g pnpm`)
- Node.js 20+

### Step 1: Apply patches

```bash
cd ~/openclaw

git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/schema-agents.txt
git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/agents-view.txt
git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/agents-utils.txt
git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/agents-panels-cron.txt
git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/app-render-helpers.txt
git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/app-render.txt
git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/app-main.txt
git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/server-agents.txt
```

If any patch fails due to upstream drift, apply manually using the patch file as a line-by-line reference.

### Step 1b: Apply v1.4.0 patches (Session History + Sessions Tab Overhaul)

```bash
cd ~/openclaw

# Backend: sessions.history RPC
git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/v1.4.0/patch-01-sessions-history-rpc.txt

# Sessions tab: friendly names, agent column, agent filter
git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/v1.4.0/patch-02-sessions-tab-overhaul.txt

# App state + render wiring for history modal
git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/v1.4.0/patch-03-app-wiring.txt

# New file: session history modal component
cp ~/.openclaw/workspace/skills/agent-chat-ux/references/v1.4.0/patch-04-sessions-history-modal.ts \
   ui/src/ui/views/sessions-history-modal.ts

# Chat dropdown: show all sessions (remove 120min active filter)
git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/v1.4.0/patch-05-chat-sessions-all.txt
```

### Step 2: Rebuild UI

```bash
cd ~/openclaw
pnpm ui:build
```

### Step 3: Rebuild gateway (for backend agent methods)

```bash
cd ~/openclaw
pnpm build
```

### Step 4: Restart gateway

```bash
openclaw gateway restart
```

### Step 5: Verify

1. Open Control UI at `http://localhost:18789`
2. **Chat tab** — agent dropdown appears left of session dropdown (if >1 agent configured); `+` button appears right of session dropdown
3. **Agents tab** — "+ Create Agent" button with Manual and AI Wizard modes
4. **Agents → Overview → Model Selection** — fallback is now a multi-select dropdown
5. Create an agent with the AI Wizard — should generate cleanly and appear in the list with no "not found" error
6. **Agents → Overview** — Name, Emoji, Workspace are editable directly; Save button at bottom activates on any change
7. Change an agent's emoji — after Save it should persist (not revert to the original creation emoji)
8. **Agents → Cron Jobs** — agents with no cron jobs show `Jobs: 0` / `Next wake: n/a` (not the global gateway count)
9. **Sessions tab** — sessions show friendly names (e.g. "Main Session") with agent emoji+name column; agent filter dropdown works
10. **Sessions tab → History button** — opens modal with conversation history, search, and role filter chips
11. **History modal → Agent filter** — changing agent filters the session dropdown; selecting a session loads its messages
12. **Chat dropdown** — session dropdown shows ALL sessions for the selected agent (including older Discord channels, OpenAI sessions, etc. — not just recent ones)

---

## Usage

### Chat: Switching Agents & Sessions
- **Agent dropdown** (left of session): picks the agent; session list updates to show only that agent's sessions
- **Session dropdown**: switches between existing conversations for the selected agent, newest first
- **`+` button**: starts a new session for the current agent (same as `/new`)

### Agents: Create Agent
1. Click **+ Create Agent**
2. **Manual:** enter name, workspace, pick emoji → "Create Agent"
3. **AI Wizard:** describe the agent → "Generate Agent" → review preview → "✅ Create This Agent"

### Agents: Fallback Models
In Model Selection:
- **Primary model** — single dropdown
- **Fallback models** — multi-select (`Ctrl`/`⌘` + click for multiple); these are retried in order when the primary model fails (rate limit, context overflow, etc.)

### Sessions: Viewing History
1. Go to **Sessions** tab
2. Optionally filter by agent using the **Agent** dropdown
3. Click **History** on any session row
4. The modal opens with the full conversation
5. **Search** — type to search across all messages (300ms debounce)
6. **Role chips** — click All/User/Assistant/System/Tool to filter by role
7. **Load More** — pagination loads 100 messages at a time

### Sessions: Agent-Filtered View
The Sessions tab now shows:
- **Session column** — friendly name with raw key as subtitle
- **Agent column** — emoji + name from agent identity
- **Agent filter** — dropdown at top to scope the view per-agent

---

## Architecture Notes

### Session Key Format
`agent:<agentId>:<rest>` — the agent selector reads `parseAgentSessionKey(state.sessionKey).agentId` to determine the active agent and filters the session list accordingly.

### Config Refresh After Creation
After `agents.create` succeeds, the UI calls both `agents.list` (to update the sidebar) and `loadConfig` (to refresh `configForm`). Without the `loadConfig` call, selecting the new agent would show "not found in config" because the config form was stale.

### Wizard Auth Resolution
`agents.wizard` makes a direct HTTP call to the model provider API. Raw HTTP calls require an `api_key` type credential — not an OAuth bearer token. The resolution order is:
1. Default `resolveApiKeyForProvider` result (used if mode is `api-key`)
2. First `api_key`-type profile in the auth store for the provider
3. `ANTHROPIC_API_KEY` / `OPENAI_API_KEY` env var directly

This mirrors the same pattern used in `enhanced-loop-hook.ts`.

### Model Fallbacks
Stored as `model.fallbacks[]` in the agent config. The runtime tries them via `runWithModelFallback()` when the primary model returns an error.

---

## Changelog

### 1.4.0 (2026-02-23)
- **New:** Session History Viewer — modal overlay with full conversation history, full-text search, role filtering (All/User/Assistant/System/Tool), and pagination (100 messages per page)
- **New:** `sessions.history` RPC — reads full JSONL transcripts with search, role filtering, and offset/limit pagination
- **New:** Sessions tab agent filter dropdown — scope view to a single agent
- **New:** Sessions tab agent identity column — shows emoji + name per row
- **Overhaul:** Sessions tab now shows friendly display names ("Main Session", "Cron: pipedream-token-refresh") instead of raw keys (`agent:main:main`, `agent:main:cron:cc63fdb3-...`)
- **Overhaul:** Raw session key shown as muted subtitle under the friendly name for technical reference
- **New:** Empty state for agent-filtered sessions — clear message when an agent has no sessions
- **New:** Session count shown in store info line
- **Replaced:** Verbose + Label columns removed from Sessions tab, replaced by Agent column (better multi-agent UX; label was redundant with friendly name)
- **Design:** CSS grid layout for Sessions tab — proper column alignment using `grid-template-columns` with proportional widths
- **Design:** Agent identity resolution uses `identity.name` → config `name` → agent `id` fallback chain (shows "Assistant" not "Main Agent")
- **Design:** History button pre-selects agent filter and session in modal, loads history immediately
- **Design:** Raw session key shown as muted monospace subtitle for technical reference
- **Fix:** Chat session dropdown now shows ALL sessions (removed `CHAT_SESSIONS_ACTIVE_MINUTES` 120min time filter that was hiding older Discord channels and API sessions)
- **Patches:** 5 patch files in `references/v1.4.0/`

### 1.3.0 (2026-02-19)
- **New:** Edit agent inline — name, emoji, workspace always editable in Overview; single bottom Save button activates on any change; no inline Save/Cancel toggle
- **New:** Delete agent — 🗑️ button with inline confirmation; hidden for default agent
- **New:** `agents-panels-cron.txt` patch — Scheduler card on Cron Jobs tab now shows agent-specific job count and next-wake (`n/a` when no jobs assigned)
- **Fix:** Emoji reverting after save — `agents.update` now accepts an `emoji` param and writes `- Emoji:` to IDENTITY.md; previously wrote `- Avatar:` which was always overridden by the creation-time `- Emoji:` line
- **Fix:** Schema patch added (`schema-agents.txt`) — `AgentsUpdateParamsSchema` now includes optional `emoji` field
- **Fix:** Identity cache eviction after agent save — identity is reloaded immediately so changes are visible without refresh
- **Fix:** Chat dropdown emoji now uses `resolveAgentEmoji()` to correctly pick up IDENTITY.md emoji (not just `agent.identity.emoji`)
- **Expanded:** AGENT_EMOJIS from 60 → 103 entries across all 5 categories

### 1.2.1 (2026-02-19)
- **Critical fix:** Removed out-of-scope props and handlers from `app-render.txt` that referenced state not defined by this skill's `app-main.txt` patch — applying the previous patch would have caused TypeScript errors and runtime crashes
- **Critical fix:** Removed unused import from `app-render.txt`
- **Fix:** Replaced remaining `as any` casts in agent create handlers with typed assertions (`{ ok?: boolean; error?: string } | null`)

### 1.2.0 (2026-02-19)
- **Security:** Added Security & Transparency section to SKILL.md documenting credential access, external calls, patch scope, and LLM output validation
- **Security:** `.metadata.json` now explicitly declares `ANTHROPIC_API_KEY`/`OPENAI_API_KEY` as optional env vars with auth resolution order documented
- **Fix:** Stripped out-of-scope state fields from `app-main.txt` that belonged to an unrelated feature
- **Hardening:** `agents.wizard` JSON parsing now performs structural validation before accepting model output — rejects non-object, missing fields, empty strings, truncated content
- **Hardening:** `name` capped to 100 chars, `emoji` to 10 chars on output to prevent oversized values
- **Metadata:** Added `capabilities` block documenting auth_profile_read, external_api_calls, and source_code_patch with mitigations

### 1.1.0 (2026-02-18)
- **Fix:** AI Wizard 401 error — OAuth token was being passed as `x-api-key`; now falls back to `api_key` profile or env var
- **Fix:** "Agent not found in config" after creation — `loadConfig` now called after `agents.create` in both Manual and Wizard paths
- **New:** Emoji picker dropdown (60 emojis, 5 categories, live preview) replaces free-text emoji input
- Patches refreshed with all fixes included

### 1.0.0 (2026-02-18)
- Initial release
- Agent selector dropdown in chat header
- Per-agent session filtering (newest-first)
- New session button (`+`) in chat header
- Create Agent panel — Manual + AI Wizard modes
- Fallback model multi-select dropdown
- Removed duplicate "Primary Model" display from Agents overview
- `agents.create` / `agents.update` / `agents.delete` / `agents.wizard` backend methods

---

## 中文说明

# agent-chat-ux

**name:** agent-chat-ux  
**version:** 1.4.0  
**author:** Charles Sears  
**description:** 面向 OpenClaw Control UI 的多智能体 UX —— 智能体选择器、按智能体划分的会话、带搜索的会话历史查看器、带友好名称的智能体过滤 Sessions 标签页、创建智能体向导、emoji 选择器，以及后端智能体 CRUD。

---

## ⚠️ 安全与透明度说明

在应用本技能的补丁之前，请注意以下事项：

### 凭据访问（`agents.wizard`）

AI 向导后端（`agents.wizard` RPC）通过 HTTP 直接调用配置好的模型提供方 API。为此它需要一个 API 密钥。它按以下确切顺序解析凭据：

1. **默认配置认证** —— 当解析出的模式为 `api-key`（最常见）时使用它
2. **认证配置档存储** —— 搜索第一个与提供方匹配的 `api_key` 类型配置档。仅读取 `provider` 和 `type` 字段来定位它；不记录也不返回其值。
3. **环境变量** —— 作为最后手段使用 `ANTHROPIC_API_KEY` 或 `OPENAI_API_KEY`

> **如果你不希望向导读取你的认证存储**，请在环境中设置 `ANTHROPIC_API_KEY`，并确保你的默认认证配置档已为 `api-key` 模式 —— 那种情况下第 2 步会被完全跳过。

### 外部 API 调用

`agents.wizard` 发起单次 HTTP POST 到：
- `https://api.anthropic.com/v1/messages`（Anthropic 模型）
- `https://api.openai.com/v1/chat/completions`（OpenAI 兼容模型）

没有其他出站调用。该调用携带你用户提供的描述，不携带你系统中的任何其他内容。

### 补丁范围

这些补丁**仅**修改与智能体相关的文件：

| 补丁 | 修改的文件 | 改动内容 |
|---|---|---|
| `schema-agents.txt` | `src/gateway/protocol/schema/agents-models-skills.ts` | 为 `AgentsUpdateParamsSchema` 添加可选 `emoji` 参数 |
| `server-agents.txt` | `src/gateway/server-methods/agents.ts` | 添加 `agents.wizard` RPC；修复 `agents.update` 写入 `- Emoji:`（而非 `- Avatar:`）以便 emoji 编辑正确持久化 |
| `app-main.txt` | `ui/src/ui/app.ts` | 添加 19 个 `@state()` 字段：10 个用于创建智能体/向导 + 9 个用于编辑、删除智能体 |
| `app-render.txt` | `ui/src/ui/app-render.ts` | 接通创建/向导 props + 编辑智能体保存处理器（发送 `emoji` 参数，而非 `avatar`；保存后清除身份缓存） |
| `app-render-helpers.txt` | `ui/src/ui/app-render.helpers.ts` | 聊天头部的智能体选择器下拉（使用 `resolveAgentEmoji()` 获取正确 emoji）、按智能体的会话过滤器、`+` 新会话按钮 |
| `agents-view.txt` | `ui/src/ui/views/agents.ts` | 创建智能体面板（手动 + 向导模式，103 个 emoji 选择器）；编辑智能体内联表单（name/emoji/workspace）；带确认的删除智能体；始终可编辑的 Overview |
| `agents-utils.txt` | `ui/src/ui/views/agents-utils.ts` | 用于多选回退下拉的 `buildModelOptionsMulti()` |
| `agents-panels-cron.txt` | `ui/src/ui/views/agents-panels-status-files.ts` | Cron Jobs 标签页的 Scheduler 卡片现在显示该智能体专属的任务数和下次唤醒（而非全局网关统计） |

每个补丁都限定于单一关注点。如果任一补丁文件修改了超出上述所列的文件，请停止——你拿到的是过时的副本。

### LLM 输出校验

向导模型的输出会被解析为 JSON 并在使用前校验：
- 必须是一个含 `name`（字符串）、`emoji`（字符串）、`soul`（字符串）的 JSON 对象
- `name` 上限 100 个字符，`emoji` 上限 10 个
- `soul` 必须 ≥ 20 个字符
- 空响应或非 JSON 响应会以用户可见的错误被拒绝——不会自动创建任何内容

### 源代码修改

本技能针对 `~/openclaw` 应用 `git apply` 补丁，并需要重新构建 UI + 网关。改动是持久的。**打补丁前务必备份：**

```bash
cd ~/openclaw && git stash  # or git branch backup/pre-agent-ux
```

---

## 本技能新增了什么

### 1. 聊天头部的智能体选择器下拉
当配置了多个智能体时，聊天头部的**会话下拉左侧**会出现一个下拉框。选择某个智能体会切换到该智能体最近的会话（或回退到该智能体的全新 webchat key）。会话下拉会自动过滤，**只显示属于所选智能体的会话**。

### 2. 按智能体的会话过滤（按最新优先排序）
会话现在被限定到当前活动的智能体，并按最新优先排序。不再把其他智能体的 cron 任务和子智能体会话混入当前聊天的会话选择器中。

### 3. 聊天头部的 + 新会话按钮
会话下拉右侧有一个 `+` 图标按钮，无需输入 `/new` 即可开启新会话。

### 4. 创建智能体面板（手动 + AI 向导）
Agents 标签页新增一个 **+ Create Agent** 按钮，展开后是一个带两种模式的面板：

**手动模式：**
- 智能体名称
- 工作区路径（留空则根据名称自动生成）
- Emoji 选择器（见下文）

**AI 向导模式：**
- 用平实的英文描述该智能体
- 点击 "Generate Agent" —— AI 生成名称、emoji 和完整的 SOUL.md
- 查看预览，然后点击 "✅ Create This Agent"

创建后，智能体列表**和**配置表单都会自动刷新——不会出现 "not found in config" 错误，也无需手动重新加载。

### 5. Emoji 选择器下拉
创建智能体与编辑智能体表单中的 emoji 字段是一个**含 103 个精选 emoji 的下拉框**，分为 5 个类别（Tech & AI、People & Roles、Animals、Nature & Elements、Objects & Symbols），每个都显示该 emoji 及其名称。下拉框旁有一个大号实时预览，显示所选的 emoji。

### 6. 内联编辑智能体（Agents Overview）
Agents Overview 卡片现在直接显示可编辑的输入框——无需切换：
- **Name**、**Emoji**（下拉，103 个 emoji）、**Workspace** 始终可编辑
- 改动会激活底部的 **Save** 按钮——没有单独的内联 Save/Cancel
- Emoji 在 IDENTITY.md 中保存为 `- Emoji:`（以最后写入为准覆盖创建时的值）；保存后清除身份缓存，使改动立即生效
- 编辑使用 `agents.update` 的 `emoji` 参数（而非 `avatar`），以便写入正确的 IDENTITY.md 键

### 7. 删除智能体
- 对非默认智能体，Overview 头部会出现 🗑️ **Delete** 按钮
- 删除前有内联确认对话框；对 main/默认智能体则隐藏

### 8. 智能体专属的 Cron 统计
Cron Jobs 标签页的 **Scheduler** 卡片此前显示全局网关统计（总任务数、全局下次唤醒）。现在：
- **Jobs** → *仅针对此智能体*的 cron 任务数
- **Next wake** → 此智能体各任务中最早的 `nextRunAtMs`（无任务则为 `n/a`）
- **Subtitle** → "Agent cron scheduling status."（原为 "Gateway cron status."）
这意味着没有 cron 的智能体会正确显示 `Jobs: 0` / `Next wake: n/a`。

### 9. Agents 标签页 —— 模型选择器清理
- 从 Overview 网格中移除了多余的只读 "Primary Model" 行（它在下方的 Model Selection 区已可编辑）
- **Fallback models** 从自由文本逗号分隔输入改为正式的 **`<select multiple>`**，使用与主选择器相同的完整模型目录
- 在主字段与回退字段之间添加了间距和清晰的标签
- 回退选择器上有小提示 "(hold Ctrl/⌘ to select multiple)"

### 10. 后端 —— `agents.create` / `agents.update` / `agents.delete` / `agents.wizard`
接入网关的新 RPC 处理器：

| 方法 | 说明 |
|--------|-------------|
| `agents.create` | 在配置中预置一个新的智能体条目 + 搭建工作区（SOUL.md、AGENTS.md、USER.md） |
| `agents.update` | 修补智能体配置（name、workspace、model、identity 等） |
| `agents.delete` | 从配置中移除智能体 |
| `agents.wizard` | 调用配置好的 LLM，根据纯文本描述生成 name、emoji 和 SOUL.md |

**`agents.wizard` 中的认证修复：** 对模型 API 的原始 HTTP 调用需要 `api_key` 令牌，而非 OAuth/bearer 令牌。当默认解析出的认证模式为 `oauth` 或 `token` 时，向导现在会回退到显式的 `api_key` 配置档（或 `ANTHROPIC_API_KEY` 环境变量）。

### 11. 会话历史查看器（v1.4.0）
一个可从 **Sessions 标签页**访问的模态浮层，显示任意会话的完整对话历史：
- **Agent 下拉过滤器** —— 按智能体限定会话范围
- **Session 下拉** —— 选择要查看的会话（按智能体过滤）
- **搜索栏** —— 对消息内容进行防抖的全文搜索（不区分大小写）
- **角色过滤标签** —— All / User / Assistant / System / Tool
- **消息时间线** —— 角色图标（👤/🤖/⚙️/🔧）、时间戳和消息文本
- **分页** —— "Load More"，带计数显示（每页 100 条消息）
- 在 Sessions 标签页任意行点击 "History" 按钮即可打开

### 12. Sessions 标签页大改造（v1.4.0）
Sessions 标签页现在提供统一的多智能体体验：
- **Agent 过滤下拉** —— 按智能体过滤会话（由 `agents.list` 填充）
- **友好的会话名称** —— "Main Session"、"Cron: pipedream-token-refresh"、"discord:#bot-chat"，而非诸如 `agent:main:cron:cc63fdb3-...` 的原始 key
- **智能体身份列** —— 使用 `identity.name` → `name` → `id` 的回退链显示智能体 emoji + 身份名称（例如 "🤖 Assistant"）
- **原始 key 作为副标题显示** —— 完整的技术性 key 以较小的灰色等宽文本显示在友好名称下方
- **移除 Label 列** —— 因为友好名称已包含 label/displayName，故为冗余
- **CSS grid 布局** —— 使用带比例宽度的 `grid-template-columns` 进行恰当的列对齐；表头与数据精确对齐
- **空状态** —— 当某智能体没有会话时显示清晰的提示信息
- **会话计数** —— 在 store 信息行显示 总数/已过滤 计数
- **History 按钮预选** —— 在某行点击 History 会打开模态框，并已预选好智能体和会话，立即加载历史

### 13. 后端 —— `sessions.history` RPC（v1.4.0）
读取完整 JSONL 转录文件的新 RPC 处理器：

| 参数 | 类型 | 说明 |
|-------|------|-------------|
| `key` | string | 会话 key |
| `limit` | number | 最大消息数（默认 200，最大 500） |
| `offset` | number | 分页偏移量 |
| `search` | string | 全文搜索过滤器 |
| `rolesFilter` | string[] | 按角色过滤 |

返回 `{key, sessionId, agentId, total, offset, items[{role, text, timestamp}]}`。

---

## 改动的文件

| 文件 | 改动 |
|------|--------|
| `src/gateway/protocol/schema/agents-models-skills.ts` | 为 `AgentsUpdateParamsSchema` 添加可选 `emoji` 参数 |
| `src/gateway/server-methods/agents.ts` | `agents.wizard` RPC；`agents.update` emoji 修复（写入 `- Emoji:` 而非 `- Avatar:`） |
| `ui/src/ui/app-render.helpers.ts` | 聊天中的智能体下拉（含 `resolveAgentEmoji()`）、按智能体的会话过滤器、`+` 新会话按钮 |
| `ui/src/ui/views/agents.ts` | 创建智能体面板、103 个 emoji 选择器、编辑/删除智能体 UI、始终可编辑的 Overview |
| `ui/src/ui/views/agents-utils.ts` | 用于多选回退模型下拉的 `buildModelOptionsMulti()` |
| `ui/src/ui/views/agents-panels-status-files.ts` | Cron Jobs 标签页的 Scheduler 卡片：智能体专属的任务数 + 下次唤醒 |
| `ui/src/ui/app-render.ts` | 接通创建/向导 props + 编辑智能体保存处理器（emoji 参数、缓存清除） + 会话历史模态框接线 + Sessions 标签页的智能体过滤器 + 智能体身份名称解析（`identity.name` 回退链） + History 按钮的智能体预选 |
| `ui/src/ui/app.ts` | 19 个 `@state()` 字段：创建/向导（10） + 编辑/删除智能体（9） + 会话历史模态框（8） + sessions 智能体过滤器（1） |
| `ui/src/ui/app-view-state.ts` | 会话历史模态框 + sessions 智能体过滤器类型定义 |
| `ui/src/ui/views/sessions.ts` | 大改造：友好名称、智能体身份列、智能体过滤下拉、CSS grid 布局、History 按钮、移除 Label 列 |
| `ui/src/ui/views/sessions-history-modal.ts` | **新文件：** 会话历史模态框组件 |
| `src/gateway/protocol/schema/sessions.ts` | `SessionsHistoryParamsSchema` |
| `src/gateway/protocol/schema/types.ts` | `SessionsHistoryParams` 类型导出 |
| `src/gateway/protocol/index.ts` | `validateSessionsHistoryParams` + 重新导出 |
| `src/gateway/server-methods/sessions.ts` | `sessions.history` RPC 处理器 |
| `ui/src/ui/app-chat.ts` | 移除了 `CHAT_SESSIONS_ACTIVE_MINUTES` 时间过滤器（原为 120 分钟，现为 0 = 在聊天下拉中显示所有会话） |

---

## UI 设计与样式参考

本节为安装或扩展本技能的人记录 UI 设计决策。

### Sessions 标签页布局
使用 **CSS grid**（`display: grid`）而非默认的 OpenClaw `.table` flex 布局，以实现精确的列对齐：

```css
.sessions-grid {
  grid-template-columns: 2fr 1.2fr 0.6fr 0.8fr 1fr 0.8fr 0.8fr auto;
  /* Session | Agent | Kind | Updated | Tokens | Thinking | Reasoning | Actions */
}
```

- **表头**：12px 大写，字间距 0.5px，`var(--text-muted)` 颜色，底部边框
- **行**：`display: contents` 以参与网格，淡淡的底部边框，悬停时 2% 白色不透明度高亮
- **会话名称单元格**：友好名称为粗体链接（`var(--accent, #6366f1)`），下方为 11px 灰色等宽、50% 不透明度的原始 key
- **Agent 列**：13px 文本，emoji + 身份名称（例如 "🤖 Assistant"）
- **下拉框**：`max-width: 100px` 以防溢出

### 会话历史模态框
深色浮层模态框，结构如下：

```
┌──────────────────────────────────────────────────┐
│  Session History                            [✕]  │
│  [Agent ▼]  [Session ▼]                         │
│  [🔍 Search...]  [All] [User] [Asst] [Sys] [Tool]│
│  ─────────────────────────────────────────────── │
│  👤 User · Feb 23, 10:23 AM                     │
│  Hello, can you help me?                         │
│  ─────────────────────────────────────────────── │
│  🤖 Assistant · Feb 23, 10:23 AM                │
│  Of course! What do you need?                    │
│  ─────────────────────────────────────────────── │
│          [Load More ↓]  Showing 100 of 342       │
└──────────────────────────────────────────────────┘
```

**使用的关键 CSS 变量：**
- `var(--bg-card, #1a1a2e)` —— 模态框背景
- `var(--border, #333)` —— 边框
- `var(--accent, #6366f1)` —— user 角色颜色、激活标签
- `var(--text, #e0e0e0)` —— 消息文本
- `var(--border-subtle, rgba(255,255,255,0.06))` —— 消息分隔线

**角色颜色：**
| 角色 | 颜色 |
|------|-------|
| User | `var(--accent, #6366f1)`（靛蓝） |
| Assistant | `#10b981`（祖母绿） |
| System | `#f59e0b`（琥珀） |
| Tool | `#8b5cf6`（紫罗兰） |

**角色图标：** 👤 User、🤖 Assistant、⚙️ System、🔧 Tool、💬 Other

### 会话名称解析
友好名称的回退链：
1. `row.label`（用户设置的标签）
2. `row.displayName`（服务端计算的，例如 "discord:#bot-chat"）
3. 智能 key 解析：
   - `*:main` → "Main Session"
   - `*:cron:*:run:*` → "Cron Run"
   - `*:cron:*` → "Cron Job"
   - `*:subagent:*` → "Subagent"
   - `*:openai:*` → "OpenAI Session"
   - `*:<channel>:direct:<id>` → "Channel · id"
   - `*:<channel>:group:*` → "Channel Group"
4. 原始 key 作为回退

### 智能体身份解析
对于 Agent 列和下拉框：
1. `agent.identity.name`（来自 IDENTITY.md —— 例如 "Assistant"）
2. `agent.name`（来自配置 —— 例如 "main"）
3. `agent.id`（原始标识符）

Emoji：`agent.identity.emoji`，以 "🤖" 作为回退。

### 聊天下拉
聊天头部的会话下拉显示所选智能体的**所有会话**（无时间过滤）。此前仅限于 120 分钟内活跃的会话，这会隐藏较旧的 Discord 频道和其他会话。

---

## 安装

本技能需要为 OpenClaw 源文件打补丁，并重新构建 UI + 网关。

### 前置条件
- `~/openclaw` 处的 OpenClaw 源码（fork 或本地克隆）
- 已安装 `pnpm`（`npm install -g pnpm`）
- Node.js 20+

### 步骤 1：应用补丁

```bash
cd ~/openclaw

git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/schema-agents.txt
git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/agents-view.txt
git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/agents-utils.txt
git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/agents-panels-cron.txt
git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/app-render-helpers.txt
git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/app-render.txt
git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/app-main.txt
git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/server-agents.txt
```

如果任一补丁因上游漂移而失败，请将补丁文件作为逐行参考手动应用。

### 步骤 1b：应用 v1.4.0 补丁（会话历史 + Sessions 标签页大改造）

```bash
cd ~/openclaw

# Backend: sessions.history RPC
git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/v1.4.0/patch-01-sessions-history-rpc.txt

# Sessions tab: friendly names, agent column, agent filter
git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/v1.4.0/patch-02-sessions-tab-overhaul.txt

# App state + render wiring for history modal
git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/v1.4.0/patch-03-app-wiring.txt

# New file: session history modal component
cp ~/.openclaw/workspace/skills/agent-chat-ux/references/v1.4.0/patch-04-sessions-history-modal.ts \
   ui/src/ui/views/sessions-history-modal.ts

# Chat dropdown: show all sessions (remove 120min active filter)
git apply ~/.openclaw/workspace/skills/agent-chat-ux/references/v1.4.0/patch-05-chat-sessions-all.txt
```

### 步骤 2：重新构建 UI

```bash
cd ~/openclaw
pnpm ui:build
```

### 步骤 3：重新构建网关（用于后端智能体方法）

```bash
cd ~/openclaw
pnpm build
```

### 步骤 4：重启网关

```bash
openclaw gateway restart
```

### 步骤 5：验证

1. 在 `http://localhost:18789` 打开 Control UI
2. **Chat 标签页** —— 智能体下拉出现在会话下拉左侧（如果配置了 >1 个智能体）；`+` 按钮出现在会话下拉右侧
3. **Agents 标签页** —— 带 Manual 和 AI Wizard 模式的 "+ Create Agent" 按钮
4. **Agents → Overview → Model Selection** —— 回退现在是一个多选下拉框
5. 用 AI 向导创建一个智能体 —— 应能干净地生成并出现在列表中，无 "not found" 错误
6. **Agents → Overview** —— Name、Emoji、Workspace 可直接编辑；底部的 Save 按钮在任何改动时激活
7. 更改某智能体的 emoji —— Save 后应能持久化（不会回退到原始创建时的 emoji）
8. **Agents → Cron Jobs** —— 没有 cron 任务的智能体显示 `Jobs: 0` / `Next wake: n/a`（而非全局网关计数）
9. **Sessions 标签页** —— 会话显示友好名称（例如 "Main Session"），带智能体 emoji+名称列；智能体过滤下拉可用
10. **Sessions 标签页 → History 按钮** —— 打开带对话历史、搜索和角色过滤标签的模态框
11. **History 模态框 → Agent 过滤器** —— 更改智能体会过滤会话下拉；选择某会话会加载其消息
12. **Chat 下拉** —— 会话下拉显示所选智能体的所有会话（包括较旧的 Discord 频道、OpenAI 会话等——不仅仅是近期的）

---

## 用法

### Chat：切换智能体与会话
- **Agent 下拉**（会话左侧）：选择智能体；会话列表更新为仅显示该智能体的会话
- **Session 下拉**：在所选智能体的现有对话间切换，最新优先
- **`+` 按钮**：为当前智能体开启新会话（等同于 `/new`）

### Agents：创建智能体
1. 点击 **+ Create Agent**
2. **手动：** 输入名称、工作区，选择 emoji → "Create Agent"
3. **AI 向导：** 描述该智能体 → "Generate Agent" → 查看预览 → "✅ Create This Agent"

### Agents：回退模型
在 Model Selection 中：
- **Primary model** —— 单个下拉
- **Fallback models** —— 多选（按 `Ctrl`/`⌘` + 点击可选多个）；当主模型失败（速率限制、上下文溢出等）时按顺序重试

### Sessions：查看历史
1. 进入 **Sessions** 标签页
2. 可选地使用 **Agent** 下拉按智能体过滤
3. 在任意会话行点击 **History**
4. 模态框打开并显示完整对话
5. **搜索** —— 输入以搜索所有消息（300ms 防抖）
6. **角色标签** —— 点击 All/User/Assistant/System/Tool 按角色过滤
7. **Load More** —— 分页每次加载 100 条消息

### Sessions：智能体过滤视图
Sessions 标签页现在显示：
- **Session 列** —— 友好名称，原始 key 作为副标题
- **Agent 列** —— 来自智能体身份的 emoji + 名称
- **Agent 过滤器** —— 顶部的下拉，用于按智能体限定视图范围

---

## 架构说明

### 会话 Key 格式
`agent:<agentId>:<rest>` —— 智能体选择器读取 `parseAgentSessionKey(state.sessionKey).agentId` 来确定当前活动的智能体，并据此过滤会话列表。

### 创建后的配置刷新
`agents.create` 成功后，UI 会同时调用 `agents.list`（更新侧边栏）和 `loadConfig`（刷新 `configForm`）。如果没有 `loadConfig` 调用，选择新智能体会显示 "not found in config"，因为配置表单已过时。

### 向导认证解析
`agents.wizard` 会直接 HTTP 调用模型提供方 API。原始 HTTP 调用需要 `api_key` 类型的凭据——而非 OAuth bearer 令牌。解析顺序为：
1. 默认的 `resolveApiKeyForProvider` 结果（当模式为 `api-key` 时使用）
2. 认证存储中该提供方的第一个 `api_key` 类型配置档
3. 直接使用 `ANTHROPIC_API_KEY` / `OPENAI_API_KEY` 环境变量

这与 `enhanced-loop-hook.ts` 中使用的模式相同。

### 模型回退
在智能体配置中存储为 `model.fallbacks[]`。当主模型返回错误时，运行时通过 `runWithModelFallback()` 逐一尝试它们。

---

## 更新日志

### 1.4.0 (2026-02-23)
- **新增：** 会话历史查看器 —— 带完整对话历史、全文搜索、角色过滤（All/User/Assistant/System/Tool）和分页（每页 100 条消息）的模态浮层
- **新增：** `sessions.history` RPC —— 读取完整 JSONL 转录文件，支持搜索、角色过滤和 offset/limit 分页
- **新增：** Sessions 标签页智能体过滤下拉 —— 将视图限定到单个智能体
- **新增：** Sessions 标签页智能体身份列 —— 每行显示 emoji + 名称
- **大改造：** Sessions 标签页现在显示友好的展示名称（"Main Session"、"Cron: pipedream-token-refresh"），而非原始 key（`agent:main:main`、`agent:main:cron:cc63fdb3-...`）
- **大改造：** 原始会话 key 作为友好名称下方的灰色副标题显示，以供技术参考
- **新增：** 智能体过滤会话的空状态 —— 当某智能体没有会话时显示清晰提示
- **新增：** 在 store 信息行显示会话计数
- **替换：** 从 Sessions 标签页移除 Verbose + Label 列，替换为 Agent 列（更好的多智能体 UX；label 与友好名称冗余）
- **设计：** Sessions 标签页的 CSS grid 布局 —— 使用带比例宽度的 `grid-template-columns` 实现恰当的列对齐
- **设计：** 智能体身份解析使用 `identity.name` → 配置 `name` → 智能体 `id` 的回退链（显示 "Assistant" 而非 "Main Agent"）
- **设计：** History 按钮在模态框中预选智能体过滤器和会话，立即加载历史
- **设计：** 原始会话 key 作为灰色等宽副标题显示，以供技术参考
- **修复：** 聊天会话下拉现在显示所有会话（移除了隐藏较旧 Discord 频道和 API 会话的 `CHAT_SESSIONS_ACTIVE_MINUTES` 120 分钟时间过滤器）
- **补丁：** `references/v1.4.0/` 中有 5 个补丁文件

### 1.3.0 (2026-02-19)
- **新增：** 内联编辑智能体 —— name、emoji、workspace 在 Overview 中始终可编辑；底部单个 Save 按钮在任何改动时激活；无内联 Save/Cancel 切换
- **新增：** 删除智能体 —— 带内联确认的 🗑️ 按钮；对默认智能体隐藏
- **新增：** `agents-panels-cron.txt` 补丁 —— Cron Jobs 标签页的 Scheduler 卡片现在显示智能体专属的任务数和下次唤醒（无分配任务时为 `n/a`）
- **修复：** 保存后 emoji 回退 —— `agents.update` 现在接受 `emoji` 参数并向 IDENTITY.md 写入 `- Emoji:`；此前写入的是 `- Avatar:`，它总是被创建时的 `- Emoji:` 行覆盖
- **修复：** 添加了 schema 补丁（`schema-agents.txt`）—— `AgentsUpdateParamsSchema` 现在包含可选 `emoji` 字段
- **修复：** 智能体保存后清除身份缓存 —— 立即重新加载身份，使改动无需刷新即可见
- **修复：** 聊天下拉的 emoji 现在使用 `resolveAgentEmoji()` 以正确读取 IDENTITY.md 的 emoji（而非仅 `agent.identity.emoji`）
- **扩展：** AGENT_EMOJIS 从 60 → 103 个条目，覆盖全部 5 个类别

### 1.2.1 (2026-02-19)
- **关键修复：** 从 `app-render.txt` 移除了引用本技能 `app-main.txt` 补丁未定义状态的超范围 props 和处理器 —— 应用之前的补丁会导致 TypeScript 错误和运行时崩溃
- **关键修复：** 从 `app-render.txt` 移除了未使用的导入
- **修复：** 用带类型的断言（`{ ok?: boolean; error?: string } | null`）替换了智能体创建处理器中残留的 `as any` 强制转换

### 1.2.0 (2026-02-19)
- **安全：** 在 SKILL.md 中添加了安全与透明度章节，记录凭据访问、外部调用、补丁范围和 LLM 输出校验
- **安全：** `.metadata.json` 现在显式声明 `ANTHROPIC_API_KEY`/`OPENAI_API_KEY` 为可选环境变量，并记录认证解析顺序
- **修复：** 从 `app-main.txt` 剥离了属于无关功能的超范围状态字段
- **加固：** `agents.wizard` 的 JSON 解析现在在接受模型输出前进行结构校验 —— 拒绝非对象、缺失字段、空字符串、被截断的内容
- **加固：** 输出时 `name` 上限 100 字符，`emoji` 上限 10 字符，以防过大的值
- **元数据：** 添加 `capabilities` 块，记录 auth_profile_read、external_api_calls 和 source_code_patch 及其缓解措施

### 1.1.0 (2026-02-18)
- **修复：** AI 向导 401 错误 —— OAuth 令牌被作为 `x-api-key` 传递；现在回退到 `api_key` 配置档或环境变量
- **修复：** 创建后 "Agent not found in config" —— 在 Manual 和 Wizard 两条路径中，现在都在 `agents.create` 之后调用 `loadConfig`
- **新增：** Emoji 选择器下拉（60 个 emoji，5 个类别，实时预览）取代自由文本 emoji 输入
- 补丁已刷新，包含所有修复

### 1.0.0 (2026-02-18)
- 首次发布
- 聊天头部的智能体选择器下拉
- 按智能体的会话过滤（最新优先）
- 聊天头部的新会话按钮（`+`）
- 创建智能体面板 —— Manual + AI Wizard 模式
- 回退模型多选下拉
- 从 Agents overview 移除重复的 "Primary Model" 显示
- `agents.create` / `agents.update` / `agents.delete` / `agents.wizard` 后端方法
