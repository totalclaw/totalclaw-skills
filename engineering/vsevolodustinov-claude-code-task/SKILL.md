---
name: claude-code-task
description: 在后台异步启动 Claude Code，并自动传送到 Telegram/WhatsApp。用于编码、重构、代码库研究、文件生成和复杂的多步骤自动化。不适用于快速的一次性问题或实时交互式任务。包括严格的线程安全路由+E2E操作员验证工作流程。
description_en: "Claude Code is started asynchronously in the background and automatically transferred to Telegram/WhatsApp. Used for coding, refactoring, codebase research, documentation generation, and complex multi-step automation. Not suitable for quick one-off questions or real-time interactive tasks. Includes strict thread-safe routing + E2E operator verification Workflow process."
description_ar: "Claude يتم تشغيل الكود بشكل غير متزامن في الخلفية ويتم نقله تلقائيًا إلى Telegram/WhatsApp. يُستخدم في البرمجة، وإعادة البناء، وأبحاث قاعدة التعليمات البرمجية، وإنشاء الوثائق، والأتمتة المعقدة متعددة الخطوات. غير مناسب للأسئلة السريعة لمرة واحدة أو المهام التفاعلية في الوقت الفعلي. يتضمن توجيهًا صارمًا لسلسلة العمليات الآمنة + عملية التحقق من مشغل E2E سير العمل."
description_ms: "Lancarkan Claude Code secara tak segerak di latar belakang dan hantar secara automatik ke Telegram/WhatsApp. Untuk pengekodan, pemfaktoran semula, penyelidikan pangkalan kod, penjanaan fail dan automasi berbilang langkah yang kompleks. Tidak sesuai untuk masalah sekali sahaja yang pantas atau tugas interaktif masa nyata. Termasuk penghalaan selamat benang yang ketat + pengesahan pengendali E2E Aliran Kerja."
description_vi: "Khởi chạy không đồng bộ Claude Code trong nền và tự động chuyển đến Telegram/WhatsApp. Dùng cho viết mã, tái cấu trúc, nghiên cứu cơ sở mã, tạo tệp và tự động hóa nhiều bước phức tạp. Không phù hợp cho câu hỏi nhanh một lần hoặc tác vụ tương tác thời gian thực. Bao gồm định tuyến an toàn luồng nghiêm ngặt + quy trình xác minh toán tử E2E Quy trình."

---

# Claude Code Task (Async)

Run Claude Code in background — zero OpenClaw tokens while it works. Results delivered to WhatsApp or Telegram automatically.

## Important: Claude Code = General AI Agent

Claude Code is NOT just a coding tool. It's a full-powered AI agent with web search, file access, and deep reasoning. Use it for ANY complex task:

- **Research** — web search, synthesis, competitive analysis, user experience reports
- **Coding** — create tools, scripts, APIs, refactor codebases
- **Analysis** — read and analyze files, data, logs, source code
- **Content** — write docs, presentations, reports, summaries
- **Automations** — complex multi-step workflows with file system access

Give it prompts the same way you'd talk to a smart human — natural language, focused on WHAT you need, not HOW to do it.

**NOT for:**
- Quick questions (just answer directly)
- Tasks needing real-time interaction

## Quick Start

## What "run tests" means for this skill (critical)

When user asks things like:
- "прогони все тесты"
- "run tests"
- "проверь что всё работает"

it means **run the full E2E operator validation flow** for `run-task.py` routing + notifications.

It does **NOT** mean `pytest`/`unittest` discovery by default.

Required behavior:
1. Run routing validation first (`--validate-only`).
2. Launch smoke/E2E scenario via `nohup` and file-based prompt.
3. Wait for completion through normal async flow (wake/event), not same-turn blocking.
4. Report PASS/FAIL against E2E criteria (routing, heartbeat, mid-task update, completion delivery).

Use the canonical protocol: **[references/testing-protocol.md](references/testing-protocol.md)** and the section below **Full E2E Test (reference)**.

## Async Boundary Rule (mandatory)

`run-task.py` is asynchronous orchestration.

After a successful `nohup` launch, the correct behavior is:
1. Send a short launch acknowledgment (PID/log/session), then
2. **Stop this turn immediately**.
3. Continue only when wake/completion event arrives in the same session.

Do **not** keep waiting in the same turn for Claude Code completion.
Do **not** poll and then summarize in the same turn unless user explicitly asked for active live monitoring.

Anti-pattern:
- ❌ Launch `run-task.py` and keep responding as if completion should appear in this turn.

Correct pattern:
- ✅ Launch `run-task.py` → acknowledge launch → stop → wait for wake.

## Launch Confirmation Gate (mandatory)

Never claim "launched" until you have **positive launch proof**.

Required proof checklist (all):
1. `nohup` command returned a PID,
2. process is alive (`ps -p <PID>`),
3. run log contains `🔧 Starting Claude Code...` (or equivalent startup marker),
4. routing was validated (`--validate-only`) for Telegram thread runs.

If launch fails with `❌ Invalid routing`:
- resolve via `sessions_list`,
- rerun with explicit `--notify-channel telegram --notify-thread-id <id> --notify-session-id <uuid>`,
- re-check proof checklist,
- only then send launch acknowledgment.

Do not send "Claude Code ушёл в работу" before this gate is satisfied.

## Pre-launch planning note (mandatory)

Before launching Claude Code, post a short plan in chat:
- how you plan to solve the task,
- what result you expect from this run,
- any clarifying questions/assumptions,
- whether you expect one iteration or a staged multi-iteration approach.

If staged: explicitly say this run is "phase 1" and what signal will decide phase 2.

## Telegram Thread Safety (must-follow)

For Telegram thread runs, `run-task.py` is designed to either route correctly or fail immediately.

### Mandatory step before launch
Resolve the **current runtime session key** first (source of truth), then launch with it.

- Get current key via `sessions_list` (or existing runtime context)
- If key is `agent:main:main:thread:<THREAD_ID>` → use it directly in `--session`
- Never derive `--session` from `chat_id`/sender id heuristics

### Rules
- Use only `--session "agent:main:main:thread:<THREAD_ID>"` for thread tasks
- Never use `agent:main:telegram:user:<id>` for thread tasks
- If routing metadata is inconsistent (thread/session UUID/target mismatch), script exits with `❌ Invalid routing`
- Default mode is `--telegram-routing-mode auto`:
  - allows non-thread Telegram for setups without thread sessions
  - blocks ambiguous user-scope session key (`agent:main:telegram:user:<id>`) unless explicitly forced
  - blocks non-thread launch if a recent thread session exists for same target (likely misroute)
- Force strict thread-only behavior with `--telegram-routing-mode thread-only`
- Force non-thread behavior with `--telegram-routing-mode allow-non-thread` or `--allow-main-telegram`

This is intentional: **abort fast > silent misroute**.

⚠️ **ALWAYS launch via nohup** — exec timeout (2 min) will kill the process!

⚠️ **NEVER put the task text directly in the shell command** — quotes, special characters, and newlines WILL break argument parsing. Always save the prompt to a file first, then use `$(cat file)`.

### WhatsApp

```bash
# Step 1: Save prompt to a temp file
write /tmp/cc-prompt.txt with your task text

# Step 2: Launch with $(cat ...)
nohup python3 {baseDir}/run-task.py \
  --task "$(cat /tmp/cc-prompt.txt)" \
  --project ~/projects/my-project \
  --session "agent:main:whatsapp:group:<JID>" \
  --timeout 900 \
  > /tmp/cc-run.log 2>&1 &
```

The `--session` key (e.g. `agent:main:whatsapp:group:120363425246977860@g.us`) is used to auto-detect the WhatsApp target.

### Telegram (thread-safe default)

```bash
# ALWAYS use the current thread session key from context:
# agent:main:main:thread:<THREAD_ID>
nohup python3 {baseDir}/run-task.py \
  --task "$(cat /tmp/cc-prompt.txt)" \
  --project ~/projects/my-project \
  --session "agent:main:main:thread:<THREAD_ID>" \
  --timeout 900 \
  > /tmp/cc-run.log 2>&1 &
```

> Do **NOT** use `agent:main:telegram:user:<id>` for thread tests/runs.
> That routes to main chat scope and can drift from the source thread.

### Telegram Threaded Mode (1:1 DM with threads)

When Marvin is used in Telegram Threaded Mode, each thread has its own session key like `agent:main:main:thread:369520`.

**Fail-safe routing (NEW):** `run-task.py` now enforces strict thread routing.
- If `--session` contains `:thread:<id>`, the script **refuses to start** unless Telegram target + thread session UUID are resolved.
- It auto-resolves missing values from `sessions_list` when possible.
- If the session is inactive and not returned by API, it falls back to local session files: `~/.openclaw/agents/main/sessions/*-topic-<thread_id>.jsonl`.
- If provided `--notify-session-id` mismatches the session key, it exits with error.
- Result: misrouted launches/heartbeats to main chat are blocked before Claude starts.

Use `--notify-session-id` to wake the exact thread session:

```bash
nohup python3 {baseDir}/run-task.py \
  --task "$(cat /tmp/cc-prompt.txt)" \
  --project ~/projects/my-project \
  --session "agent:main:main:thread:369520" \
  --timeout 900 \
  > /tmp/cc-run.log 2>&1 &
```

All 5 notification types route to the DM thread when `--session` key contains `:thread:<id>` ✅

- `--notify-session-id` — optional override. Usually auto-resolved from session metadata/files.
- `--notify-thread-id` — optional override. Usually auto-extracted from `--session`.
- `--reply-to-message-id` — optional debug field; avoid for DM thread routing.
- `--validate-only` — resolve routing and exit (no Claude run). Use this to verify thread launch args safely.

- `--notify-channel` — optional channel hint (`telegram`/`whatsapp`); target is always auto-resolved from session metadata
- `--timeout` — max runtime in seconds (default: 7200 = 2 hours)
- `--completion-mode` — optional legacy hint (`single` default, `iterate` if explicitly needed)
- `--max-iterations` — optional budget hint when using iterate mode
- `--trace-live` — emit live technical trace markers into the same chat/thread (debug mode)
- Always redirect stdout/stderr to a log file

### Why file-based prompts?
Research/complex prompts contain single quotes, double quotes, markdown, backticks — any of these break shell argument parsing. Saving to a file and reading with `$(cat ...)` avoids all quoting issues.

## Channel Detection

The `detect_channel()` function determines where to send notifications:

1. **Deterministic auto-resolve** — target is resolved from session metadata/session key (no manual target flag)
2. **WhatsApp auto-detect** — if the session key contains `@g.us` (WhatsApp group JID), WhatsApp is used
3. **Fail fast on unresolved Telegram target** — script exits with `❌ Invalid routing` instead of silent misroute

```python
def detect_channel(session_key):
    if NOTIFY_CHANNEL_OVERRIDE and NOTIFY_TARGET_OVERRIDE:
        return NOTIFY_CHANNEL_OVERRIDE, NOTIFY_TARGET_OVERRIDE
    jid = extract_group_jid(session_key)
    if jid:
        return "whatsapp", jid
    return None, None
```

## How It Works

```
┌─────────────┐     nohup      ┌──────────────┐
│    Agent     │ ──────────────▶│  run-task.py  │
│  (OpenClaw)  │                │  (detached)   │
└─────────────┘                └──────┬───────┘
                                      │
                                      ▼
                               ┌──────────────┐
                               │  Claude Code  │  ← runs on Max subscription ($0 API)
                               │  (-p mode)    │
                               └──────┬───────┘
                                      │
                          ┌───────────┼───────────┐
                          ▼           ▼           ▼
                    Every 60s    On complete   On error/timeout
                    ┌────────┐  ┌──────────┐  ┌──────────────┐
                    │ ⏳ ping │  │ ✅ result │  │ ❌/⏰/💥 error│
                    │ silent │  │ channel  │  │   channel    │
                    └────────┘  └──────────┘  └──────────────┘
```

### WhatsApp notification flow:
1. **Heartbeat pings** (every 60s) → WhatsApp direct (informational, no agent wake)
2. **Final result** → WhatsApp direct (human sees immediately) + `sessions_send` (agent wakes up)
3. **Agent receives** completion payload via sessions_send → processes it → sends summary via `message(send)` to WhatsApp group
4. Human sees both: raw result + agent's analysis/next steps

### Iterative continuation mode (wake behavior)
`--completion-mode` is optional (default `single`) and acts as a hint:
- `single` = one run → continuation summary → stop
- `iterate` = continuation summary + exactly one next iteration when gaps remain

Wake payload now frames continuation as the **same ongoing assistant conversation** (same agent identity, same session, same history) after Claude Code replies to the previous launch.

In `iterate` mode the continuation flow is:
- react briefly to Claude result
- evaluate goal completion (gap analysis)
- if gaps remain: explain next fix and launch exactly one follow-up iteration
- if complete: report final outcome and stop

### Deterministic wake guard (anti-duplicate)
- Each run now carries `run_id` and `wake_id` in wake payload.
- `run-task.py` keeps per-project state in `/tmp/cc-orchestrator-state-<hash>.json`.
- Duplicate/stale wake dispatches (same output or same wake_id) are skipped before wake delivery.
- In debug mode (`--trace-live`), skipped wakes are announced as `[TRACE][TECH][TELEGRAM][WAKE][SKIP]`.

### No silent launch policy (always-on)
- Silent launch is forbidden (not only in debug mode).
- On wake, agent must first post a visible decision turn:
  - `[TRACE][AGENT][WAKE_RECEIVED] ...`
  - `[TRACE][AGENT][DECISION] continue|stop ...`
- Only after that visible decision may the next Claude iteration be launched.
### Telegram notification flow (DM Threaded Mode — full pipeline):
1. 🚀 **Launch notification** → thread ✅ (silent; HTML; `<blockquote expandable>` for prompt; via `send_telegram_direct`; includes `Resume: <session-id|new>`)
2. ⏳ **Heartbeat** (every 60s) → thread ✅ (silent; plain text; via `send_telegram_direct`)
3. 📡 **Claude Code mid-task updates** → thread ✅ (on-disk Python script `/tmp/cc-notify-{pid}.py`; CC calls file; prefix `"📡 🟢 CC: "` auto-added)
4. ✅/❌/⏰/💥 **Result notification** → thread ✅ (HTML; `<blockquote expandable>` for result; via `send_telegram_direct`)
5. 🤖 **Agent continuation reply** → delivered to chat via `openclaw agent --deliver` ✅ (same session continuation is visible to user)

**`send_telegram_direct()`** is the core mechanism for all thread-targeted notifications from external scripts. It calls `api.telegram.org` directly with `message_thread_id` — bypasses the OpenClaw message tool entirely (which cannot route to DM threads from outside a session context).

**Fallback** — if agent wake fails (session locked/busy): `already_sent=True` is set after the direct send, so no duplicate is sent.

### Key detail: Telegram vs WhatsApp delivery

**WhatsApp:** Raw result sent directly (human sees it immediately) + `sessions_send` wakes agent for analysis.

**Telegram:** Result sent via `send_telegram_direct` → then agent is woken via `openclaw agent --session-id --deliver` so the continuation turn is visible in chat by default. This is the intended “same agent, same conversation” behavior after Claude completion.

**Why not `sessions_send` for Telegram?** `sessions_send` is blocked in the HTTP `/tools/invoke` deny list by architectural design. The `openclaw agent` CLI bypasses this limitation.

## Reliability Features

### Timeout (default 2 hours)
- `--timeout 7200` → after 7200s: SIGTERM → wait 10s → SIGKILL
- Timeout notification sent to channel with tool call count and last activity
- Partial output saved to file

### Crash safety
- `try/except` wraps entire main → crash notification always sent
- Both channel notification and agent wake attempted on any failure

### PID tracking
- PID file written to `skills/claude-code-task/pids/`
- Stale PIDs cleaned on startup
- Can check running tasks: `ls skills/claude-code-task/pids/`

### Silent mode (Telegram only)
Telegram supports silent notifications (no sound).

Current policy: **all Claude Code notifications are silent** in Telegram:
- Heartbeat pings → `silent=True`
- Launch notifications → `silent=True`
- Mid-task updates (`📡 🟢 CC`) → `silent=True`
- Final results → `silent=True`
- Wake-summary instruction requests `silent=True`

WhatsApp does NOT support silent mode — the flag is ignored for WhatsApp.

### Telegram DM Threads vs Forum Groups

Telegram has two distinct thread models. The key difference for run-task.py is how to route messages to the thread.

**The core problem with external scripts:**
- The OpenClaw `message` tool's `threadId` parameter is **Discord-specific** — ignored for Telegram
- Target format `"chatId:topic:threadId"` is rejected by the message tool's target resolver
- Session auto-routing (`currentThreadTs`) works ONLY inside active sessions — external scripts have no session context
- **Solution:** `send_telegram_direct()` bypasses the message tool entirely; calls `api.telegram.org` directly with `message_thread_id`

**DM Threaded Mode** (bot-user private chat with threads):
- All notifications use `send_telegram_direct(chat_id, text, thread_id=..., parse_mode=...)` ✅
- `thread_id` auto-extracted from session key `*:thread:<id>` by `extract_thread_id()`
- Launch + finish: `parse_mode="HTML"` with `<blockquote expandable>` for prompt/result
- Heartbeats + mid-task: `parse_mode=None` (plain text, avoid Markdown parse errors)
- **`parse_mode="Markdown"` trap**: finish messages contain `**text**` (CommonMark bold); Telegram MarkdownV1 rejects this with HTTP 400 — messages silently don't arrive
- **`replyTo` trap**: combining `replyTo` + `message_thread_id` → Telegram rejects request → fallback strips thread_id → message lands in main chat
- Agent continuation reply: `openclaw agent --session-id <uuid> --deliver` publishes the wake turn to chat so the user sees the same ongoing assistant conversation.

**Forum Groups** (supergroup with Forum topics enabled):
- Same `send_telegram_direct()` approach works; `message_thread_id` is standard Bot API for Forum topics
- Auto-detected from session key pattern `*:thread:<id>`

**Claude Code mid-task updates:**
- DO NOT embed bot tokens or curl commands in the task prompt — Claude Code flags this as prompt injection
- run-task.py writes `/tmp/cc-notify-{pid}.py` to disk before launching Claude Code
- Task prompt prepended with `[Automation context: ... python3 /tmp/cc-notify-{pid}.py 'msg' ...]`
- Claude Code calls the file (legitimate local script pattern, no safety warning)
- Script automatically prepends `"📡 🟢 CC: "` to all messages; cleaned up in `finally` block

### Notification types

| Event | Emoji | WhatsApp delivery | Telegram delivery | DM thread? |
|-------|-------|-------------------|-------------------|------------|
| Launch | 🚀 | send_channel (Markdown) | send_telegram_direct (HTML, silent) | ✅ message_thread_id |
| Heartbeat | ⏳ | send_channel (Markdown) | send_telegram_direct (plain, silent) | ✅ message_thread_id |
| CC mid-task update | 📡 | — | /tmp/cc-notify-{pid}.py (Bot API, silent) | ✅ message_thread_id |
| Success | ✅ | send_channel + sessions_send | send_telegram_direct (HTML) + openclaw agent | ✅ message_thread_id |
| Error | ❌ | send_channel + sessions_send | send_telegram_direct (HTML) + openclaw agent | ✅ message_thread_id |
| Timeout | ⏰ | send_channel + sessions_send | send_telegram_direct (HTML) + openclaw agent | ✅ message_thread_id |
| Crash | 💥 | send_channel + sessions_send | send_telegram_direct (HTML) + openclaw agent | ✅ message_thread_id |
| Agent continuation reply | 🤖 | — | openclaw agent wake (`--deliver`) | ✅ visible in chat |

## Claude Code Flags

- `-p "task"` — print mode (non-interactive, outputs result)
- `--dangerously-skip-permissions` — no confirmation prompts
- `--verbose --output-format stream-json` — real-time activity tracking for heartbeats

### Why NOT exec/pty?
- `exec` has 2 min default timeout → kills long tasks
- Even with `pty:true`, output has escape codes, hard to parse
- `nohup` + `-p` mode: clean, detached, reliable

### Git requirement
Claude Code needs a git repo. `run-task.py` auto-inits if missing.

## Python 3.9 Compatibility

`run-task.py` uses `Optional[X]` from `typing` (not `X | None`) for compatibility with Python 3.9. The union syntax (`X | None`) requires Python 3.10+.

```python
# Correct (3.9+)
from typing import Optional
def foo(x: Optional[str]) -> Optional[str]: ...

# Would break on 3.9
def foo(x: str | None) -> str | None: ...
```

## Full E2E Test (reference)

Use this when you need to validate the **entire pipeline** in one run:
- launch notification in source thread
- heartbeat after >60s
- Claude mid-task progress update (📡 🟢 CC)
- final result in source thread
- agent wake attempt with summary step

### Pass criteria
1. Launch message appears in the same thread (with expandable prompt quote)
2. At least one wrapper heartbeat appears after ~60s
3. At least one mid-task CC update appears (via `/tmp/cc-notify-<pid>.py`)
4. Final result appears in the same thread (expandable result quote)
5. Agent wake continuation is delivered (`openclaw agent --session-id ... --deliver`) and appears visibly in chat

### Interactive test rule (time budget)
For interactive/iterate-mode testing, do **exactly one** continuation step after phase 1.
- Phase 1: intentionally incomplete output (prove gap detected)
- Continuation #1: close the gap and finish
- Stop there; do not run multi-hop continuation loops during routine tests

Reason: keeps regression runs fast (minutes, not 20+ minutes) while still validating the critical iterate path.

### Visibility rule (mandatory)
Between `✅ Claude Code completed` and any next `🚀 Claude Code started`, there must be a user-facing analysis message in the thread.
- The agent must first post: what was done, what gaps remain, and the decision to continue/stop.
- Only after that message may it launch the next iteration.
- No silent jump from completion directly to next start.

### Canonical full test prompt pattern
- keep prompt **compact** (about 10 lines) for routine testing
- ensure prompt length is **>4500 chars** to verify quote truncation/collapse behavior in Telegram
- force runtime >60s (`sleep 70`) to trigger wrapper heartbeat
- explicitly instruct Claude to call the notify script at least twice
- include a short structured report so output is easy to verify
- the >4500-char filler can be useful work (not just junk): use it for any creative/output-generating task the agent genuinely wants to do in that moment, as long as it remains safe and relevant to the test context

## Long-running task guidance

If a Claude Code task is expected to run longer than ~1 minute, explicitly ask Claude to send intermediate progress updates during execution.

Recommended wording to include in prompt:
- "Send a progress update when you start"
- "Send another update after major milestone(s)"
- "If task exceeds 60 seconds, send at least one heartbeat-style update"

For thread-safe Telegram runs, updates should use the injected automation script (`/tmp/cc-notify-<pid>.py`).

### Canonical launch (minimal mode)
```bash
cat > /tmp/cc-full-test-prompt.txt << 'EOF'
# ~10 lines, but total >4500 chars:
# 1) notify script now
# 2) create test file with repeated text (to exceed 4500 chars)
# 3) sleep 70 + notify script again
# 4) run several shell commands
# 5) return short structured report
EOF

python3 {baseDir}/run-task.py \
  --task "$(cat /tmp/cc-full-test-prompt.txt)" \
  --project /tmp/cc-e2e-project \
  --session "agent:main:main:thread:<THREAD_ID>" \
  --validate-only

nohup python3 {baseDir}/run-task.py \
  --task "$(cat /tmp/cc-full-test-prompt.txt)" \
  --project /tmp/cc-e2e-project \
  --session "agent:main:main:thread:<THREAD_ID>" \
  --timeout 900 \
  > /tmp/cc-full-test.log 2>&1 &
```

### Verification artifacts
- wrapper log: `/tmp/cc-full-test.log`
- Claude output: `/tmp/cc-YYYYMMDD-HHMMSS.txt`
- session registry entry in `~/.openclaw/claude_sessions.json`

## Examples

### WhatsApp: Create a tool
```bash
nohup python3 {baseDir}/run-task.py \
  -t "Create a Python CLI tool that converts markdown to HTML with syntax highlighting. Save as convert.py" \
  -p ~/projects/md-converter \
  -s "agent:main:whatsapp:group:120363425246977860@g.us" \
  > /tmp/cc-run.log 2>&1 &
```

### Telegram: Research codebase (thread-safe)
```bash
nohup python3 {baseDir}/run-task.py \
  --task "$(cat /tmp/cc-prompt.txt)" \
  --project ~/projects/my-project \
  --session "agent:main:main:thread:<THREAD_ID>" \
  --timeout 1800 \
  > /tmp/cc-run.log 2>&1 &
```

### Telegram Threaded Mode: Research codebase
```bash
nohup python3 {baseDir}/run-task.py \
  --task "$(cat /tmp/cc-prompt.txt)" \
  --project ~/projects/my-project \
  --session "agent:main:main:thread:369520" \
  --timeout 1800 \
  > /tmp/cc-run.log 2>&1 &
# thread_id auto-extracted from session key
# target + session UUID auto-resolved from API/local session files
```

### Telegram Threaded Mode: Mid-task updates from Claude Code

run-task.py automatically creates an on-disk notification script before launching Claude Code, so CC can send progress updates without seeing the bot token in the prompt (which triggers safety refusals):

```bash
# Just write a normal task prompt — run-task.py handles the rest
cat > /tmp/cc-prompt.txt << 'EOF'
STEP 1: Write analysis to /tmp/report.txt (600+ words)...

After step 1, send a progress notification using the script from the
automation context above: python3 /tmp/cc-notify-<PID>.py "Step 1 done."

STEP 2: Write summary to /tmp/summary.txt...
EOF

nohup python3 {baseDir}/run-task.py \
  --task "$(cat /tmp/cc-prompt.txt)" \
  --project ~/projects/my-project \
  --session "agent:main:main:thread:<THREAD_ID>" \
  --timeout 1800 \
  > /tmp/cc-run.log 2>&1 &
# run-task.py writes /tmp/cc-notify-{pid}.py before launch
# Prepends "[Automation context: use python3 /tmp/cc-notify-{pid}.py 'msg']" to task
# Claude Code calls the file; prefix "📡 🟢 CC: " auto-added; file cleaned up on exit
```

> ⚠️ **Never embed bot tokens or curl commands in the task prompt** — Claude Code correctly identifies hardcoded tokens + external API calls as prompt injection and refuses. Use the on-disk script pattern above instead.

> **Quick reference: launching from a Telegram DM thread (minimal mode)**
> ```bash
> # 1) Validate routing first (no Claude run)
> python3 {baseDir}/run-task.py \
>   --task "probe" \
>   --project ~/projects/x \
>   --session "agent:main:main:thread:<THREAD_ID>" \
>   --validate-only
>
> # 2) Real launch (only 3 required params)
> nohup python3 {baseDir}/run-task.py \
>   --task "$(cat /tmp/prompt.txt)" \
>   --project ~/projects/x \
>   --session "agent:main:main:thread:<THREAD_ID>" \
>   --timeout 900 \
>   > /tmp/cc-run.log 2>&1 &
> ```
> - Required: `--task`, `--project`, `--session`
- Safety: Telegram launches without `:thread:<id>` are blocked by default (`❌ Unsafe routing blocked`)
- For non-thread Telegram deployments, use `--telegram-routing-mode allow-non-thread`.
> - `THREAD_ID` is auto-extracted from session key
> - Target + session UUID are auto-resolved (API, then local session-file fallback)
> - If routing is inconsistent/unresolved, script exits with `❌ Invalid routing` before run
> - All notifications from run-task (launch/heartbeat/result) stay on the source thread ✅

### Long task with extended timeout
```bash
nohup python3 {baseDir}/run-task.py \
  -t "Refactor the entire auth module to use JWT tokens" \
  -p ~/projects/backend \
  -s "agent:main:whatsapp:group:120363425246977860@g.us" \
  --timeout 3600 \
  > /tmp/cc-run.log 2>&1 &
```

## Cost

- Claude Code runs on Max subscription ($200/mo) — NOT API tokens
- Zero OpenClaw API cost while Claude Code works
- Only cost: message delivery + brief agent turn for summary

## Session Resumption

Claude Code sessions can be resumed to continue previous conversations. This is useful for:
- Follow-up tasks building on previous research
- Continuing after timeouts or interruptions
- Multi-step workflows where context matters

### ⚠️ Resume ID — Critical Rule
`--resume` takes the **Claude Code session ID**, not the `run_id` or `wake_id`.

Correct source — look for this line in the run log:
```
📝 Session registered: <session-id-here>
```
That is the value to pass as `--resume <session-id>`.

**Do NOT use:**
- `run_id` from wake payload
- `wake_id` from wake payload
- session IDs from previous unrelated runs

When in doubt: skip `--resume` and start fresh.

### How to Resume

When a task completes, the session ID is automatically captured and saved to the registry (`~/.openclaw/claude_sessions.json`).

To resume a session, use the `--resume` flag:

```bash
nohup python3 {baseDir}/run-task.py \
  --task "$(cat /tmp/cc-prompt.txt)" \
  --project ~/projects/my-project \
  --session "SESSION_KEY" \
  --resume <session-id> \
  > /tmp/cc-run.log 2>&1 &
```

### Session Labels

Use `--session-label` to give sessions human-readable names for easier tracking:

```bash
nohup python3 {baseDir}/run-task.py \
  --task "$(cat /tmp/cc-prompt.txt)" \
  --project ~/projects/my-project \
  --session "SESSION_KEY" \
  --session-label "Research on Jackson Berler" \
  > /tmp/cc-run.log 2>&1 &
```

### Listing Recent Sessions

The agent can read the session registry to find recent sessions:

```python
# Python code (for agent automation)
from session_registry import list_recent_sessions, find_session_by_label

# List sessions from last 72 hours
recent = list_recent_sessions(hours=72)
for session in recent:
    print(f"{session['session_id']}: {session['label']} ({session['status']})")

# Find session by label (fuzzy match)
session = find_session_by_label("Jackson")
if session:
    print(f"Found: {session['session_id']}")
```

Or manually inspect the registry:

```bash
cat ~/.openclaw/claude_sessions.json
```

### When to Resume vs Start Fresh

**Resume when:**
- You need context from previous conversation
- Building on previous research/analysis
- Continuing interrupted work
- Following up with clarifications or next steps

**Start fresh when:**
- Completely unrelated task
- Previous session was exploratory/experimental
- You want a clean slate
- Previous session context might cause confusion

### Resume Failure Handling

If a session ID is invalid or expired:
- Error message sent to channel with suggestion to start fresh
- Process exits cleanly (no partial work)
- Check stderr in `/tmp/cc-run.log` for details

Common resume failures:
- Session expired (Claude Code has retention limits)
- Invalid session ID (typo, wrong format)
- Session from different project/context

### Example Workflow

**Step 1: Initial research**
```bash
# Save prompt
write /tmp/research-prompt.txt with "Research the codebase architecture for project X"

# Launch task (Telegram thread-safe example)
nohup python3 {baseDir}/run-task.py \
  --task "$(cat /tmp/research-prompt.txt)" \
  --project ~/projects/project-x \
  --session "agent:main:main:thread:<THREAD_ID>" \
  --session-label "Project X architecture research" \
  > /tmp/cc-run.log 2>&1 &
```

**Step 2: Check result and find session ID**
```bash
# Session ID printed in stderr: "📝 Session registered: <id>"
tail /tmp/cc-run.log

# Or read from registry
cat ~/.openclaw/claude_sessions.json | grep "Project X"
```

**Step 3: Follow-up implementation**
```bash
# Save follow-up prompt
write /tmp/implement-prompt.txt with "Based on your research, implement the authentication module"

# Resume session
nohup python3 {baseDir}/run-task.py \
  --task "$(cat /tmp/implement-prompt.txt)" \
  --project ~/projects/project-x \
  --session "SESSION_KEY" \
  --resume <session-id-from-step-1> \
  --session-label "Project X auth implementation" \
  > /tmp/cc-run2.log 2>&1 &
```

## Wake Troubleshooting

When the agent wake / continue chain fails (no agent summary, wrong thread, session not resolved,
iterative loop stalls, etc.), see the dedicated guide:

→ **[WAKE-TROUBLESHOOTING.md](WAKE-TROUBLESHOOTING.md)**

Includes a **Quick Triage Checklist (60 seconds)** plus detailed items: agent not waking,
double messages, wrong thread routing, UUID resolution failures, session-locked wake,
`❌ Invalid routing`, Telegram HTTP 400 silent drops, mid-task update failures, stale/duplicate wake skips, and more.

---

## 中文说明

# Claude Code 任务（异步）

在后台运行 Claude Code —— 在其工作期间消耗零 OpenClaw token。结果会自动交付到 WhatsApp 或 Telegram。

## 重要提示：Claude Code = 通用 AI 智能体

Claude Code 不仅仅是一个编码工具。它是一个功能完备的 AI 智能体，具备网络搜索、文件访问和深度推理能力。把它用于任何复杂任务：

- **研究** —— 网络搜索、综合、竞品分析、用户体验报告
- **编码** —— 创建工具、脚本、API，重构代码库
- **分析** —— 阅读并分析文件、数据、日志、源代码
- **内容** —— 撰写文档、演示文稿、报告、摘要
- **自动化** —— 具有文件系统访问能力的复杂多步骤工作流

像与聪明人交谈一样给它提示词 —— 使用自然语言，聚焦于你需要"什么"，而非"如何"做。

**不适用于：**
- 快速问题（直接回答即可）
- 需要实时交互的任务

## 快速开始

## 本 skill 中"run tests"的含义（关键）

当用户提出如下要求时：
- "прогони все тесты"
- "run tests"
- "проверь что всё работает"

它意味着针对 `run-task.py` 路由 + 通知，**运行完整的 E2E 操作员验证流程**。

它**不**意味着默认进行 `pytest`/`unittest` 发现。

要求的行为：
1. 先运行路由验证（`--validate-only`）。
2. 通过 `nohup` 和基于文件的提示词启动冒烟/E2E 场景。
3. 通过正常的异步流程（wake/event）等待完成，而非同一轮内阻塞。
4. 对照 E2E 标准（路由、心跳、任务中更新、完成交付）报告 PASS/FAIL。

使用规范协议：**[references/testing-protocol.md](references/testing-protocol.md)** 以及下面的章节 **Full E2E Test (reference)**。

## 异步边界规则（强制）

`run-task.py` 是异步编排。

成功 `nohup` 启动后，正确的行为是：
1. 发送一条简短的启动确认（PID/log/session），然后
2. **立即停止本轮**。
3. 仅当 wake/完成事件在同一会话中到达时才继续。

**不要**在同一轮中持续等待 Claude Code 完成。
除非用户明确要求主动实时监控，否则**不要**轮询并在同一轮中进行总结。

反模式：
- ❌ 启动 `run-task.py` 后，仿佛完成应该在本轮出现一样持续响应。

正确模式：
- ✅ 启动 `run-task.py` → 确认启动 → 停止 → 等待 wake。

## 启动确认门（强制）

在你拥有**确凿的启动证据**之前，绝不要声称"已启动"。

所需证据清单（全部）：
1. `nohup` 命令返回了 PID，
2. 进程存活（`ps -p <PID>`），
3. 运行日志包含 `🔧 Starting Claude Code...`（或等效的启动标记），
4. 对于 Telegram 线程运行，路由已验证（`--validate-only`）。

如果启动以 `❌ Invalid routing` 失败：
- 通过 `sessions_list` 解决，
- 使用明确的 `--notify-channel telegram --notify-thread-id <id> --notify-session-id <uuid>` 重新运行，
- 重新检查证据清单，
- 只有这样才发送启动确认。

在满足此门之前，不要发送 "Claude Code ушёл в работу"。

## 启动前规划说明（强制）

在启动 Claude Code 之前，在聊天中发布一个简短计划：
- 你打算如何解决该任务，
- 你期望本次运行得到什么结果，
- 任何澄清问题/假设，
- 你预期是一次迭代还是分阶段的多次迭代方法。

如果分阶段：明确说明本次运行是"阶段 1"，以及什么信号将决定阶段 2。

## Telegram 线程安全（必须遵守）

对于 Telegram 线程运行，`run-task.py` 的设计是要么正确路由，要么立即失败。

### 启动前的强制步骤
先解析**当前运行时会话键**（事实来源），然后用它启动。

- 通过 `sessions_list`（或现有运行时上下文）获取当前键
- 如果键是 `agent:main:main:thread:<THREAD_ID>` → 直接在 `--session` 中使用它
- 绝不要从 `chat_id`/发送者 id 的启发式推断 `--session`

### 规则
- 线程任务只使用 `--session "agent:main:main:thread:<THREAD_ID>"`
- 绝不要对线程任务使用 `agent:main:telegram:user:<id>`
- 如果路由元数据不一致（线程/会话 UUID/目标不匹配），脚本会以 `❌ Invalid routing` 退出
- 默认模式是 `--telegram-routing-mode auto`：
  - 对于没有线程会话的设置，允许非线程 Telegram
  - 阻止有歧义的用户作用域会话键（`agent:main:telegram:user:<id>`），除非明确强制
  - 如果同一目标存在近期的线程会话，则阻止非线程启动（可能误路由）
- 使用 `--telegram-routing-mode thread-only` 强制严格的仅线程行为
- 使用 `--telegram-routing-mode allow-non-thread` 或 `--allow-main-telegram` 强制非线程行为

这是有意为之：**快速中止 > 无声误路由**。

⚠️ **始终通过 nohup 启动** —— exec 超时（2 分钟）会杀掉进程！

⚠️ **绝不要将任务文本直接放在 shell 命令中** —— 引号、特殊字符和换行符会破坏参数解析。始终先把提示词保存到文件，然后使用 `$(cat file)`。

### WhatsApp

```bash
# Step 1: Save prompt to a temp file
write /tmp/cc-prompt.txt with your task text

# Step 2: Launch with $(cat ...)
nohup python3 {baseDir}/run-task.py \
  --task "$(cat /tmp/cc-prompt.txt)" \
  --project ~/projects/my-project \
  --session "agent:main:whatsapp:group:<JID>" \
  --timeout 900 \
  > /tmp/cc-run.log 2>&1 &
```

`--session` 键（例如 `agent:main:whatsapp:group:120363425246977860@g.us`）用于自动检测 WhatsApp 目标。

### Telegram（默认线程安全）

```bash
# ALWAYS use the current thread session key from context:
# agent:main:main:thread:<THREAD_ID>
nohup python3 {baseDir}/run-task.py \
  --task "$(cat /tmp/cc-prompt.txt)" \
  --project ~/projects/my-project \
  --session "agent:main:main:thread:<THREAD_ID>" \
  --timeout 900 \
  > /tmp/cc-run.log 2>&1 &
```

> **不要**对线程测试/运行使用 `agent:main:telegram:user:<id>`。
> 那会路由到主聊天作用域，并可能从源线程漂移。

### Telegram 线程模式（带线程的一对一私聊）

当 Marvin 在 Telegram 线程模式下使用时，每个线程都有自己的会话键，如 `agent:main:main:thread:369520`。

**故障安全路由（新）：** `run-task.py` 现在强制执行严格的线程路由。
- 如果 `--session` 包含 `:thread:<id>`，脚本**拒绝启动**，除非 Telegram 目标 + 线程会话 UUID 已解析。
- 它会在可能时自动从 `sessions_list` 解析缺失的值。
- 如果会话非活跃且 API 未返回，它会回退到本地会话文件：`~/.openclaw/agents/main/sessions/*-topic-<thread_id>.jsonl`。
- 如果提供的 `--notify-session-id` 与会话键不匹配，它会以错误退出。
- 结果：在 Claude 启动之前，发往主聊天的误路由启动/心跳就会被阻止。

使用 `--notify-session-id` 唤醒确切的线程会话：

```bash
nohup python3 {baseDir}/run-task.py \
  --task "$(cat /tmp/cc-prompt.txt)" \
  --project ~/projects/my-project \
  --session "agent:main:main:thread:369520" \
  --timeout 900 \
  > /tmp/cc-run.log 2>&1 &
```

当 `--session` 键包含 `:thread:<id>` 时，全部 5 种通知类型都会路由到该 DM 线程 ✅

- `--notify-session-id` —— 可选覆盖。通常从会话元数据/文件自动解析。
- `--notify-thread-id` —— 可选覆盖。通常从 `--session` 自动提取。
- `--reply-to-message-id` —— 可选调试字段；DM 线程路由时避免使用。
- `--validate-only` —— 解析路由并退出（不运行 Claude）。用它来安全地验证线程启动参数。

- `--notify-channel` —— 可选频道提示（`telegram`/`whatsapp`）；目标始终从会话元数据自动解析
- `--timeout` —— 最大运行时间（秒）（默认：7200 = 2 小时）
- `--completion-mode` —— 可选的遗留提示（默认 `single`，如明确需要则用 `iterate`）
- `--max-iterations` —— 使用 iterate 模式时的可选预算提示
- `--trace-live` —— 将实时技术跟踪标记发送到同一聊天/线程（调试模式）
- 始终将 stdout/stderr 重定向到日志文件

### 为什么使用基于文件的提示词？
研究/复杂提示词包含单引号、双引号、markdown、反引号 —— 这些中的任何一个都会破坏 shell 参数解析。保存到文件并用 `$(cat ...)` 读取可避免所有引号问题。

## 频道检测

`detect_channel()` 函数确定通知发送到何处：

1. **确定性自动解析** —— 目标从会话元数据/会话键解析（无需手动目标标志）
2. **WhatsApp 自动检测** —— 如果会话键包含 `@g.us`（WhatsApp 群组 JID），则使用 WhatsApp
3. **对未解析的 Telegram 目标快速失败** —— 脚本以 `❌ Invalid routing` 退出，而非无声误路由

```python
def detect_channel(session_key):
    if NOTIFY_CHANNEL_OVERRIDE and NOTIFY_TARGET_OVERRIDE:
        return NOTIFY_CHANNEL_OVERRIDE, NOTIFY_TARGET_OVERRIDE
    jid = extract_group_jid(session_key)
    if jid:
        return "whatsapp", jid
    return None, None
```

## 工作原理

```
┌─────────────┐     nohup      ┌──────────────┐
│    Agent     │ ──────────────▶│  run-task.py  │
│  (OpenClaw)  │                │  (detached)   │
└─────────────┘                └──────┬───────┘
                                      │
                                      ▼
                               ┌──────────────┐
                               │  Claude Code  │  ← runs on Max subscription ($0 API)
                               │  (-p mode)    │
                               └──────┬───────┘
                                      │
                          ┌───────────┼───────────┐
                          ▼           ▼           ▼
                    Every 60s    On complete   On error/timeout
                    ┌────────┐  ┌──────────┐  ┌──────────────┐
                    │ ⏳ ping │  │ ✅ result │  │ ❌/⏰/💥 error│
                    │ silent │  │ channel  │  │   channel    │
                    └────────┘  └──────────┘  └──────────────┘
```

### WhatsApp 通知流程：
1. **心跳 ping**（每 60 秒）→ WhatsApp 直发（信息性，不唤醒智能体）
2. **最终结果** → WhatsApp 直发（用户立即看到）+ `sessions_send`（唤醒智能体）
3. **智能体接收**完成负载（通过 sessions_send）→ 处理它 → 通过 `message(send)` 向 WhatsApp 群组发送摘要
4. 用户同时看到两者：原始结果 + 智能体的分析/下一步

### 迭代续接模式（wake 行为）
`--completion-mode` 是可选的（默认 `single`），充当提示：
- `single` = 一次运行 → 续接摘要 → 停止
- `iterate` = 续接摘要 + 当仍有缺口时正好一次下一迭代

wake 负载现在将续接框定为在 Claude Code 回复上一次启动之后的**同一持续进行的助手对话**（同一智能体身份、同一会话、同一历史）。

在 `iterate` 模式下，续接流程为：
- 对 Claude 结果做简短反应
- 评估目标完成情况（缺口分析）
- 如果仍有缺口：解释下一步修复并正好启动一次后续迭代
- 如果已完成：报告最终结果并停止

### 确定性 wake 守卫（防重复）
- 每次运行现在在 wake 负载中携带 `run_id` 和 `wake_id`。
- `run-task.py` 在 `/tmp/cc-orchestrator-state-<hash>.json` 中保留每个项目的状态。
- 在 wake 交付前会跳过重复/过期的 wake 派发（相同输出或相同 wake_id）。
- 在调试模式（`--trace-live`）下，被跳过的 wake 会以 `[TRACE][TECH][TELEGRAM][WAKE][SKIP]` 公布。

### 无静默启动策略（始终启用）
- 静默启动被禁止（不仅限于调试模式）。
- 在 wake 时，智能体必须先发布一个可见的决策轮：
  - `[TRACE][AGENT][WAKE_RECEIVED] ...`
  - `[TRACE][AGENT][DECISION] continue|stop ...`
- 只有在该可见决策之后，才可启动下一次 Claude 迭代。
### Telegram 通知流程（DM 线程模式 —— 完整管道）：
1. 🚀 **启动通知** → 线程 ✅（静默；HTML；提示词用 `<blockquote expandable>`；通过 `send_telegram_direct`；包含 `Resume: <session-id|new>`）
2. ⏳ **心跳**（每 60 秒）→ 线程 ✅（静默；纯文本；通过 `send_telegram_direct`）
3. 📡 **Claude Code 任务中更新** → 线程 ✅（磁盘上的 Python 脚本 `/tmp/cc-notify-{pid}.py`；CC 调用该文件；自动添加前缀 `"📡 🟢 CC: "`）
4. ✅/❌/⏰/💥 **结果通知** → 线程 ✅（HTML；结果用 `<blockquote expandable>`；通过 `send_telegram_direct`）
5. 🤖 **智能体续接回复** → 通过 `openclaw agent --deliver` 交付到聊天 ✅（同一会话的续接对用户可见）

**`send_telegram_direct()`** 是来自外部脚本的所有线程定向通知的核心机制。它直接以 `message_thread_id` 调用 `api.telegram.org` —— 完全绕过 OpenClaw 消息工具（该工具无法从会话上下文之外路由到 DM 线程）。

**回退** —— 如果智能体唤醒失败（会话被锁定/繁忙）：在直发之后会设置 `already_sent=True`，因此不会发送重复消息。

### 关键细节：Telegram 与 WhatsApp 的交付

**WhatsApp：** 原始结果直接发送（用户立即看到）+ `sessions_send` 唤醒智能体进行分析。

**Telegram：** 结果通过 `send_telegram_direct` 发送 → 然后通过 `openclaw agent --session-id --deliver` 唤醒智能体，使续接轮默认在聊天中可见。这是 Claude 完成后所期望的"同一智能体、同一对话"行为。

**为什么 Telegram 不用 `sessions_send`？** 出于架构设计，`sessions_send` 在 HTTP `/tools/invoke` 拒绝列表中被屏蔽。`openclaw agent` CLI 绕过了此限制。

## 可靠性特性

### 超时（默认 2 小时）
- `--timeout 7200` → 7200 秒后：SIGTERM → 等待 10 秒 → SIGKILL
- 超时通知连同工具调用计数和最后活动一并发送到频道
- 部分输出保存到文件

### 崩溃安全
- `try/except` 包裹整个 main → 始终发送崩溃通知
- 任何失败时都尝试频道通知和智能体唤醒

### PID 跟踪
- PID 文件写入 `skills/claude-code-task/pids/`
- 启动时清理过期的 PID
- 可检查正在运行的任务：`ls skills/claude-code-task/pids/`

### 静默模式（仅 Telegram）
Telegram 支持静默通知（无声音）。

当前策略：**所有 Claude Code 通知在 Telegram 中都是静默的**：
- 心跳 ping → `silent=True`
- 启动通知 → `silent=True`
- 任务中更新（`📡 🟢 CC`）→ `silent=True`
- 最终结果 → `silent=True`
- Wake 摘要指令请求 `silent=True`

WhatsApp 不支持静默模式 —— 对 WhatsApp 而言该标志被忽略。

### Telegram DM 线程 vs 论坛群组

Telegram 有两种不同的线程模型。对 run-task.py 而言，关键区别在于如何将消息路由到线程。

**外部脚本的核心问题：**
- OpenClaw `message` 工具的 `threadId` 参数是 **Discord 专用的** —— 对 Telegram 被忽略
- 目标格式 `"chatId:topic:threadId"` 被消息工具的目标解析器拒绝
- 会话自动路由（`currentThreadTs`）仅在活跃会话内部有效 —— 外部脚本没有会话上下文
- **解决方案：** `send_telegram_direct()` 完全绕过消息工具；直接以 `message_thread_id` 调用 `api.telegram.org`

**DM 线程模式**（机器人-用户的私聊带线程）：
- 所有通知使用 `send_telegram_direct(chat_id, text, thread_id=..., parse_mode=...)` ✅
- `thread_id` 由 `extract_thread_id()` 从会话键 `*:thread:<id>` 自动提取
- 启动 + 完成：`parse_mode="HTML"`，提示词/结果用 `<blockquote expandable>`
- 心跳 + 任务中：`parse_mode=None`（纯文本，避免 Markdown 解析错误）
- **`parse_mode="Markdown"` 陷阱**：完成消息包含 `**text**`（CommonMark 粗体）；Telegram MarkdownV1 以 HTTP 400 拒绝 —— 消息会无声地不到达
- **`replyTo` 陷阱**：组合 `replyTo` + `message_thread_id` → Telegram 拒绝请求 → 回退会去掉 thread_id → 消息落到主聊天
- 智能体续接回复：`openclaw agent --session-id <uuid> --deliver` 将 wake 轮发布到聊天，使用户看到同一持续进行的助手对话。

**论坛群组**（启用了论坛主题的超级群组）：
- 同样的 `send_telegram_direct()` 方法有效；`message_thread_id` 是论坛主题的标准 Bot API
- 从会话键模式 `*:thread:<id>` 自动检测

**Claude Code 任务中更新：**
- 不要在任务提示词中嵌入机器人 token 或 curl 命令 —— Claude Code 会将其标记为提示注入
- run-task.py 在启动 Claude Code 之前将 `/tmp/cc-notify-{pid}.py` 写入磁盘
- 任务提示词前置 `[Automation context: ... python3 /tmp/cc-notify-{pid}.py 'msg' ...]`
- Claude Code 调用该文件（合法的本地脚本模式，无安全警告）
- 脚本自动为所有消息前置 `"📡 🟢 CC: "`；在 `finally` 块中清理

### 通知类型

| Event | Emoji | WhatsApp delivery | Telegram delivery | DM thread? |
|-------|-------|-------------------|-------------------|------------|
| Launch | 🚀 | send_channel (Markdown) | send_telegram_direct (HTML, silent) | ✅ message_thread_id |
| Heartbeat | ⏳ | send_channel (Markdown) | send_telegram_direct (plain, silent) | ✅ message_thread_id |
| CC mid-task update | 📡 | — | /tmp/cc-notify-{pid}.py (Bot API, silent) | ✅ message_thread_id |
| Success | ✅ | send_channel + sessions_send | send_telegram_direct (HTML) + openclaw agent | ✅ message_thread_id |
| Error | ❌ | send_channel + sessions_send | send_telegram_direct (HTML) + openclaw agent | ✅ message_thread_id |
| Timeout | ⏰ | send_channel + sessions_send | send_telegram_direct (HTML) + openclaw agent | ✅ message_thread_id |
| Crash | 💥 | send_channel + sessions_send | send_telegram_direct (HTML) + openclaw agent | ✅ message_thread_id |
| Agent continuation reply | 🤖 | — | openclaw agent wake (`--deliver`) | ✅ visible in chat |

## Claude Code 标志

- `-p "task"` —— 打印模式（非交互式，输出结果）
- `--dangerously-skip-permissions` —— 无确认提示
- `--verbose --output-format stream-json` —— 用于心跳的实时活动跟踪

### 为什么不用 exec/pty？
- `exec` 有 2 分钟默认超时 → 会杀掉长任务
- 即使使用 `pty:true`，输出也有转义码，难以解析
- `nohup` + `-p` 模式：干净、分离、可靠

### Git 要求
Claude Code 需要一个 git 仓库。`run-task.py` 在缺失时自动初始化。

## Python 3.9 兼容性

`run-task.py` 使用来自 `typing` 的 `Optional[X]`（而非 `X | None`）以兼容 Python 3.9。联合语法（`X | None`）需要 Python 3.10+。

```python
# Correct (3.9+)
from typing import Optional
def foo(x: Optional[str]) -> Optional[str]: ...

# Would break on 3.9
def foo(x: str | None) -> str | None: ...
```

## 完整 E2E 测试（参考）

当你需要在一次运行中验证**整个管道**时使用：
- 源线程中的启动通知
- >60 秒后的心跳
- Claude 任务中进度更新（📡 🟢 CC）
- 源线程中的最终结果
- 带摘要步骤的智能体唤醒尝试

### 通过标准
1. 启动消息出现在同一线程中（带可展开的提示词引用）
2. 在约 60 秒后至少出现一次 wrapper 心跳
3. 至少出现一次任务中 CC 更新（通过 `/tmp/cc-notify-<pid>.py`）
4. 最终结果出现在同一线程中（可展开的结果引用）
5. 智能体唤醒续接被交付（`openclaw agent --session-id ... --deliver`）并在聊天中可见

### 交互式测试规则（时间预算）
对于交互式/iterate 模式测试，在阶段 1 之后正好做**一次**续接步骤。
- 阶段 1：故意输出不完整（证明检测到缺口）
- 续接 #1：弥补缺口并完成
- 到此为止；常规测试中不要运行多跳续接循环

原因：在仍验证关键 iterate 路径的同时，保持回归运行快速（分钟级，而非 20+ 分钟）。

### 可见性规则（强制）
在 `✅ Claude Code completed` 与下一个 `🚀 Claude Code started` 之间，线程中必须有一条面向用户的分析消息。
- 智能体必须先发布：做了什么、还有什么缺口、以及继续/停止的决策。
- 只有在该消息之后才可启动下一次迭代。
- 不允许从完成直接无声跳到下一次启动。

### 规范的完整测试提示词模式
- 常规测试时保持提示词**紧凑**（约 10 行）
- 确保提示词长度 **>4500 字符**，以验证 Telegram 中的引用截断/折叠行为
- 强制运行时长 >60 秒（`sleep 70`）以触发 wrapper 心跳
- 明确指示 Claude 至少两次调用通知脚本
- 包含一份简短的结构化报告，使输出易于验证
- 用于凑 >4500 字符的填充内容可以是有用的工作（不只是垃圾）：用它做智能体当下真正想做的任何创意/产出型任务，只要它在测试上下文中保持安全且相关

## 长时间运行任务指南

如果预期 Claude Code 任务运行超过约 1 分钟，请明确要求 Claude 在执行过程中发送中间进度更新。

建议在提示词中包含的措辞：
- "Send a progress update when you start"
- "Send another update after major milestone(s)"
- "If task exceeds 60 seconds, send at least one heartbeat-style update"

对于线程安全的 Telegram 运行，更新应使用注入的自动化脚本（`/tmp/cc-notify-<pid>.py`）。

### 规范启动（最小模式）
```bash
cat > /tmp/cc-full-test-prompt.txt << 'EOF'
# ~10 lines, but total >4500 chars:
# 1) notify script now
# 2) create test file with repeated text (to exceed 4500 chars)
# 3) sleep 70 + notify script again
# 4) run several shell commands
# 5) return short structured report
EOF

python3 {baseDir}/run-task.py \
  --task "$(cat /tmp/cc-full-test-prompt.txt)" \
  --project /tmp/cc-e2e-project \
  --session "agent:main:main:thread:<THREAD_ID>" \
  --validate-only

nohup python3 {baseDir}/run-task.py \
  --task "$(cat /tmp/cc-full-test-prompt.txt)" \
  --project /tmp/cc-e2e-project \
  --session "agent:main:main:thread:<THREAD_ID>" \
  --timeout 900 \
  > /tmp/cc-full-test.log 2>&1 &
```

### 验证产物
- wrapper 日志：`/tmp/cc-full-test.log`
- Claude 输出：`/tmp/cc-YYYYMMDD-HHMMSS.txt`
- `~/.openclaw/claude_sessions.json` 中的会话注册表条目

## 示例

### WhatsApp：创建一个工具
```bash
nohup python3 {baseDir}/run-task.py \
  -t "Create a Python CLI tool that converts markdown to HTML with syntax highlighting. Save as convert.py" \
  -p ~/projects/md-converter \
  -s "agent:main:whatsapp:group:120363425246977860@g.us" \
  > /tmp/cc-run.log 2>&1 &
```

### Telegram：研究代码库（线程安全）
```bash
nohup python3 {baseDir}/run-task.py \
  --task "$(cat /tmp/cc-prompt.txt)" \
  --project ~/projects/my-project \
  --session "agent:main:main:thread:<THREAD_ID>" \
  --timeout 1800 \
  > /tmp/cc-run.log 2>&1 &
```

### Telegram 线程模式：研究代码库
```bash
nohup python3 {baseDir}/run-task.py \
  --task "$(cat /tmp/cc-prompt.txt)" \
  --project ~/projects/my-project \
  --session "agent:main:main:thread:369520" \
  --timeout 1800 \
  > /tmp/cc-run.log 2>&1 &
# thread_id auto-extracted from session key
# target + session UUID auto-resolved from API/local session files
```

### Telegram 线程模式：来自 Claude Code 的任务中更新

run-task.py 在启动 Claude Code 之前自动创建一个磁盘上的通知脚本，这样 CC 就能发送进度更新而无需在提示词中看到机器人 token（那会触发安全拒绝）：

```bash
# Just write a normal task prompt — run-task.py handles the rest
cat > /tmp/cc-prompt.txt << 'EOF'
STEP 1: Write analysis to /tmp/report.txt (600+ words)...

After step 1, send a progress notification using the script from the
automation context above: python3 /tmp/cc-notify-<PID>.py "Step 1 done."

STEP 2: Write summary to /tmp/summary.txt...
EOF

nohup python3 {baseDir}/run-task.py \
  --task "$(cat /tmp/cc-prompt.txt)" \
  --project ~/projects/my-project \
  --session "agent:main:main:thread:<THREAD_ID>" \
  --timeout 1800 \
  > /tmp/cc-run.log 2>&1 &
# run-task.py writes /tmp/cc-notify-{pid}.py before launch
# Prepends "[Automation context: use python3 /tmp/cc-notify-{pid}.py 'msg']" to task
# Claude Code calls the file; prefix "📡 🟢 CC: " auto-added; file cleaned up on exit
```

> ⚠️ **绝不要在任务提示词中嵌入机器人 token 或 curl 命令** —— Claude Code 会正确地将硬编码 token + 外部 API 调用识别为提示注入并拒绝。请改用上面的磁盘脚本模式。

> **快速参考：从 Telegram DM 线程启动（最小模式）**
> ```bash
> # 1) Validate routing first (no Claude run)
> python3 {baseDir}/run-task.py \
>   --task "probe" \
>   --project ~/projects/x \
>   --session "agent:main:main:thread:<THREAD_ID>" \
>   --validate-only
>
> # 2) Real launch (only 3 required params)
> nohup python3 {baseDir}/run-task.py \
>   --task "$(cat /tmp/prompt.txt)" \
>   --project ~/projects/x \
>   --session "agent:main:main:thread:<THREAD_ID>" \
>   --timeout 900 \
>   > /tmp/cc-run.log 2>&1 &
> ```
> - 必需：`--task`、`--project`、`--session`
- 安全：不带 `:thread:<id>` 的 Telegram 启动默认被阻止（`❌ Unsafe routing blocked`）
- 对于非线程 Telegram 部署，使用 `--telegram-routing-mode allow-non-thread`。
> - `THREAD_ID` 从会话键自动提取
> - 目标 + 会话 UUID 自动解析（API，然后本地会话文件回退）
> - 如果路由不一致/未解析，脚本在运行前以 `❌ Invalid routing` 退出
> - 来自 run-task 的所有通知（启动/心跳/结果）都停留在源线程上 ✅

### 带延长超时的长任务
```bash
nohup python3 {baseDir}/run-task.py \
  -t "Refactor the entire auth module to use JWT tokens" \
  -p ~/projects/backend \
  -s "agent:main:whatsapp:group:120363425246977860@g.us" \
  --timeout 3600 \
  > /tmp/cc-run.log 2>&1 &
```

## 成本

- Claude Code 运行在 Max 订阅（$200/月）上 —— 不是 API token
- Claude Code 工作期间零 OpenClaw API 成本
- 唯一成本：消息交付 + 用于摘要的简短智能体轮次

## 会话恢复

Claude Code 会话可以被恢复以继续之前的对话。这适用于：
- 基于先前研究的后续任务
- 在超时或中断后继续
- 上下文很重要的多步骤工作流

### ⚠️ Resume ID —— 关键规则
`--resume` 接收 **Claude Code 会话 ID**，而非 `run_id` 或 `wake_id`。

正确来源 —— 在运行日志中查找此行：
```
📝 Session registered: <session-id-here>
```
这就是要作为 `--resume <session-id>` 传入的值。

**不要使用：**
- 来自 wake 负载的 `run_id`
- 来自 wake 负载的 `wake_id`
- 来自先前无关运行的会话 ID

如有疑问：跳过 `--resume`，重新开始。

### 如何恢复

任务完成时，会话 ID 会被自动捕获并保存到注册表（`~/.openclaw/claude_sessions.json`）。

要恢复会话，使用 `--resume` 标志：

```bash
nohup python3 {baseDir}/run-task.py \
  --task "$(cat /tmp/cc-prompt.txt)" \
  --project ~/projects/my-project \
  --session "SESSION_KEY" \
  --resume <session-id> \
  > /tmp/cc-run.log 2>&1 &
```

### 会话标签

使用 `--session-label` 为会话赋予人类可读的名称以便跟踪：

```bash
nohup python3 {baseDir}/run-task.py \
  --task "$(cat /tmp/cc-prompt.txt)" \
  --project ~/projects/my-project \
  --session "SESSION_KEY" \
  --session-label "Research on Jackson Berler" \
  > /tmp/cc-run.log 2>&1 &
```

### 列出近期会话

智能体可以读取会话注册表以查找近期会话：

```python
# Python code (for agent automation)
from session_registry import list_recent_sessions, find_session_by_label

# List sessions from last 72 hours
recent = list_recent_sessions(hours=72)
for session in recent:
    print(f"{session['session_id']}: {session['label']} ({session['status']})")

# Find session by label (fuzzy match)
session = find_session_by_label("Jackson")
if session:
    print(f"Found: {session['session_id']}")
```

或手动检查注册表：

```bash
cat ~/.openclaw/claude_sessions.json
```

### 何时恢复 vs 重新开始

**恢复，当：**
- 你需要先前对话的上下文
- 基于先前的研究/分析
- 继续被中断的工作
- 跟进澄清或下一步

**重新开始，当：**
- 完全无关的任务
- 先前的会话是探索性/实验性的
- 你想要一个干净的起点
- 先前会话上下文可能造成混淆

### 恢复失败处理

如果会话 ID 无效或已过期：
- 向频道发送错误消息，建议重新开始
- 进程干净退出（无部分工作）
- 在 `/tmp/cc-run.log` 中检查 stderr 获取详情

常见恢复失败：
- 会话已过期（Claude Code 有保留期限制）
- 无效的会话 ID（拼写错误、格式错误）
- 来自不同项目/上下文的会话

### 示例工作流

**步骤 1：初始研究**
```bash
# Save prompt
write /tmp/research-prompt.txt with "Research the codebase architecture for project X"

# Launch task (Telegram thread-safe example)
nohup python3 {baseDir}/run-task.py \
  --task "$(cat /tmp/research-prompt.txt)" \
  --project ~/projects/project-x \
  --session "agent:main:main:thread:<THREAD_ID>" \
  --session-label "Project X architecture research" \
  > /tmp/cc-run.log 2>&1 &
```

**步骤 2：检查结果并找到会话 ID**
```bash
# Session ID printed in stderr: "📝 Session registered: <id>"
tail /tmp/cc-run.log

# Or read from registry
cat ~/.openclaw/claude_sessions.json | grep "Project X"
```

**步骤 3：后续实现**
```bash
# Save follow-up prompt
write /tmp/implement-prompt.txt with "Based on your research, implement the authentication module"

# Resume session
nohup python3 {baseDir}/run-task.py \
  --task "$(cat /tmp/implement-prompt.txt)" \
  --project ~/projects/project-x \
  --session "SESSION_KEY" \
  --resume <session-id-from-step-1> \
  --session-label "Project X auth implementation" \
  > /tmp/cc-run2.log 2>&1 &
```

## Wake 故障排除

当智能体 wake / 续接链失败（无智能体摘要、错误线程、会话未解析、迭代循环停滞等）时，参见专门指南：

→ **[WAKE-TROUBLESHOOTING.md](WAKE-TROUBLESHOOTING.md)**

包含一份 **Quick Triage Checklist (60 seconds)**，外加详细条目：智能体不唤醒、双消息、错误线程路由、UUID 解析失败、会话锁定的 wake、`❌ Invalid routing`、Telegram HTTP 400 无声丢弃、任务中更新失败、过期/重复 wake 跳过等。

## 当前稳定行为（2026-03-03）

这是在实时 Telegram 线程测试中验证过的版本。

- Wake 连续性：Telegram wake 被交付（`openclaw agent --deliver`），使续接轮在聊天中可见。
- 无静默启动策略：智能体在启动下一次迭代之前必须发布一个可见的决策轮。
- 确定性 wake 守卫：通过每个项目的状态 + `wake_id`/输出去重，跳过重复/过期的 wake 派发。
- 跟踪模式：`--trace-live` 将技术里程碑（`RUN_TASK START/COMPLETE`、`WAKE`、`WAKE SKIP`）发送到同一线程。
- 恢复安全：`--resume` 必须使用运行日志中 `📝 Session registered: ...` 的 Claude 会话 id。
- 紧凑心跳现在包含活跃子智能体数量，记为 `sub:<N>`（示例：`🟢 CC (3min) | sub:1 | 12K tok | 18 calls | 🔧 Bash`）。
- `output_tokens` 从所有助手流消息（主智能体 + 子智能体）聚合。
- `last_activity` / 最后工具信号被统一：无论是哪个角色（主或子智能体）发出了最新的工具事件都会显示。
- 活跃子智能体通过 stream-json 中的 Task/Agent 生命周期跟踪（`tool_use id` 添加，匹配的 `tool_result`/`task_notification` 移除）。

## 文件

```
skills/claude-code-task/
├── SKILL.md                    # This file
├── WAKE-TROUBLESHOOTING.md     # Wake/continue chain diagnostics
├── run-task.py                 # Async runner with notifications
├── session_registry.py         # Session metadata storage
└── pids/                       # PID files for running tasks (auto-managed)
```

## Current Stable Behavior (2026-03-03)

This is the version validated in live Telegram thread tests.

- Wake continuity: Telegram wake is delivered (`openclaw agent --deliver`) so continuation turns are visible in chat.
- No silent launch policy: agent must post a visible decision turn before launching next iteration.
- Deterministic wake guard: duplicate/stale wake dispatch is skipped by per-project state + `wake_id`/output dedupe.
- Trace mode: `--trace-live` emits technical milestones (`RUN_TASK START/COMPLETE`, `WAKE`, `WAKE SKIP`) into the same thread.
- Resume safety: `--resume` must use the Claude session id from `📝 Session registered: ...` in the run log.
- Compact heartbeat now includes active subagents count as `sub:<N>` (example: `🟢 CC (3min) | sub:1 | 12K tok | 18 calls | 🔧 Bash`).
- `output_tokens` is aggregated from all assistant stream messages (main agent + subagents).
- `last_activity` / last tool signal is unified: whichever actor (main or subagent) emitted the latest tool event is shown.
- Active subagents are tracked via Task/Agent lifecycle in stream-json (`tool_use id` add, matching `tool_result`/`task_notification` remove).

## Files

```
skills/claude-code-task/
├── SKILL.md                    # This file
├── WAKE-TROUBLESHOOTING.md     # Wake/continue chain diagnostics
├── run-task.py                 # Async runner with notifications
├── session_registry.py         # Session metadata storage
└── pids/                       # PID files for running tasks (auto-managed)
```
