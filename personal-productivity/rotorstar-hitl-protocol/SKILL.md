---
name: hitl-protocol
description: |
  HITL 协议 — 自主代理工作流程中人类决策的开放标准。当网站或 API 需要人工输入时，它会返回带有审核 URL 的 HTTP 202。 OpenClaw、Claude、Codex 或 Goose 等自治代理转发 URL，轮询结构化结果，然后继续。使用此技能可以使任何网站代理做好准备，或在代理中处理人机交互响应。涵盖批准、选择、输入表单、确认和升级审核类型。支持轮询、SSE、webhook 传输、通道原生内联按钮（Telegram、Slack、Discord、WhatsApp、Teams）、不透明令牌安全性、多步骤表单向导和多轮编辑周期。
description_en: "HITL Protocol — an open standard for human decisions in autonomous agent workflows. When a website or API needs human input, it returns a HTTP 202 with a review URL. Autonomous agents such as OpenClaw, Claude, Codex, or Goose forward the URL, poll for the structured result, then continue. Use this skill to make any website agent-ready, or to handle human-in-the-loop responses in an agent. Covers approval, selection, input form, confirmation, and escalation review types. Supports polling, SSE, webhook transport, channel-native inline buttons (Telegram, Slack, Discord, WhatsApp, Teams), opaque token security, multi-step form wizards, and multi-round edit cycles."
description_ar: "بروتوكول HITL — معيار مفتوح لقرارات البشر في سير عمل الوكلاء المستقلين. عندما يحتاج موقع ويب أو API إلى إدخال بشري، يعيد HTTP 202 مع URL للمراجعة. يقوم وكلاء مستقلون مثل OpenClaw و Claude وCodex أو Goose بتمرير URL، واستطلاع النتيجة المنظمة، ثم المتابعة. استخدم هذه المهارة لتجهيز أي وكيل موقع ويب أو لمعالجة ردود التفاعل البشري في الوكيل. تغطي أنواع مراجعة الموافقة والاختيار ونماذج الإدخال والتأكيد والتصعيد. تدعم الاستطلاع و SSE ونقل webhook والأزرار المضمنة الأصلية في القنوات (Telegram و Slack و Discord و WhatsApp وTeams) وأمان الرموز المعتمة ومعالجات النماذج متعددة الخطوات ودورات التحرير متعددة الجولات."
description_ms: "Protokol HITL — standard terbuka untuk keputusan manusia dalam proses ejen autonomi. Apabila laman web atau API memerlukan input manusia, ia mengembalikan HTTP 202 dengan URL semakan. Ejen autonomi seperti OpenClaw, Claude, Codex atau Goose memajukan URL, meninjau hasil berstruktur, kemudian meneruskan. Gunakan Kemahiran ini untuk menyediakan mana-mana ejen laman web atau mengendalikan respons interaksi manusia dalam ejen. Meliputi jenis semakan kelulusan, pemilihan, borang input, pengesahan dan eskalasi. Menyokong tinjauan, SSE, pemindahan webhook, butang sebaris asli saluran (Telegram, Slack, Discord, WhatsApp, Teams), keselamatan token legap, wizard borang berbilang langkah dan kitaran penyuntingan berbilang pusingan."
description_vi: "Giao thức HITL — tiêu chuẩn mở cho quyết định của con người trong quá trình tác nhân tự chủ. Khi trang web hoặc API cần đầu vào của con người, nó trả về HTTP 202 kèm URL phê duyệt. Các tác nhân tự chủ như OpenClaw, Claude, Codex hoặc Goose chuyển tiếp URL, thăm dò kết quả có cấu trúc rồi tiếp tục. Dùng Kỹ năng này để chuẩn bị cho bất kỳ tác nhân trang web nào, hoặc xử lý phản hồi tương tác người-máy trong tác nhân. Bao gồm các loại phê duyệt: phê duyệt, lựa chọn, biểu mẫu nhập, xác nhận và leo thang. Hỗ trợ thăm dò, SSE, truyền webhook, nút nội tuyến gốc của kênh (Telegram, Slack, Discord, WhatsApp, Teams), bảo mật token không trong suốt, trình hướng dẫn biểu mẫu nhiều bước và chu kỳ chỉnh sửa nhiều vòng."
license: Apache-2.0
compatibility:
  - claude
  - codex
  - gemini
  - openclaw
  - goose
  - copilot
metadata:
  version: "0.7"
  spec_url: "https://github.com/rotorstar/hitl-protocol/blob/main/spec/v0.7/hitl-protocol.md"
  hitl:
    supported: true
    types: [approval, selection, input, confirmation, escalation]
    info: "Teaches the HITL Protocol itself — for building HITL services and HITL-aware agents."
---

# HITL Protocol

AI agents increasingly visit websites and services on behalf of their users: searching, booking, applying, purchasing. But some decisions are too important to leave to an agent alone — an agent can hallucinate, misinterpret, or make the wrong call at a critical moment — cancel the wrong insurance policy, book a non-refundable trip to the wrong city, wire money to the wrong account. HITL Protocol ("Human in the Loop") is an open standard that ensures humans stay in control of these moments. The user stays in their favorite messenger — Telegram, WhatsApp, Slack — and either taps a decision button right there or follows a link to a web page with a comfortable UI: cards, forms, buttons. No wall of text. No blind agent decisions. When you encounter a HITL response, tell your user that a decision is needed that should not be made by an agent alone — forward the prompt and make it easy to act: show the review link or render action buttons.

HITL Protocol is to human decisions what OAuth is to authentication — an open standard connecting **Services**, **Agents**, and **Humans**. When a service needs human input, it returns HTTP 202 with a review URL. The agent forwards the URL to the human. The human opens it in a browser, gets a rich UI, and makes an informed decision. The agent polls for the structured result and continues.

For simple decisions (confirm/cancel, approve/reject), agents can render **native messaging buttons** directly in Telegram, Slack, Discord, WhatsApp, or Teams — no browser needed. The service opts in via `submit_url`.

**No SDK required. No UI framework mandated. Just HTTP + URL + polling.**

**[Interactive Playground](https://rotorstar.github.io/hitl-protocol/playground/index.html)** — try all review types, transports, and inline actions live in your browser.

## Who Are You?

| Your role | You want to... | Read |
|-----------|----------------|------|
| Service/website builder | Add HITL endpoints to your API so agents can request human input | [Service Integration Guide](skills/references/service-integration.md) |
| Agent developer | Handle HTTP 202 + HITL responses from services | [Agent Integration Guide](skills/references/agent-integration.md) |
| Both / Learning | Understand the full protocol | Continue reading below |

## The Flow

```
Standard flow (all review types):
1. Human → Agent:    "Find me jobs in Berlin"
2. Agent → Service:  POST /api/search {query: "Senior Dev Berlin"}
3. Service → Agent:  HTTP 202 + hitl object (review_url, poll_url, type, prompt)
4. Agent → Human:    "Found 5 jobs. Review here: {review_url}"
5. Human → Browser:  Opens review_url → rich UI (cards, forms, buttons)
6. Human → Service:  Makes selection, clicks Submit
7. Agent → Service:  GET {poll_url} → {status: "completed", result: {action, data}}
8. Agent → Human:    "Applied to 2 selected jobs."

Inline flow (v0.7 — simple decisions only, when submit_url present):
1. Human → Agent:    "Send my application emails"
2. Agent → Service:  POST /api/send {emails: [...]}
3. Service → Agent:  HTTP 202 + hitl object (incl. submit_url, submit_token, inline_actions)
4. Agent → Human:    Native buttons in chat: [Confirm] [Cancel] [Details →]
5. Human → Agent:    Taps [Confirm] in chat
6. Agent → Service:  POST {submit_url} {action: "confirm", submitted_via: "telegram"}
7. Service → Agent:  200 OK {status: "completed"}
8. Agent → Human:    Updates message: "Confirmed — 3 emails sent."
```

The agent never renders UI. The service hosts the review page. Sensitive data stays in the browser — never passes through the agent. The inline flow is an optional shortcut for simple decisions.

## Feature Matrix

| Feature | Details |
|---------|---------|
| **Review types** | `approval`, `selection`, `input`, `confirmation`, `escalation` |
| **Form field types** | `text`, `textarea`, `number`, `date`, `email`, `url`, `boolean`, `select`, `multiselect`, `range`, custom `x-*` |
| **Transport** | Polling (required), SSE (optional), Callback/Webhook (optional) |
| **Inline submit** | `submit_url` + native messaging buttons (Telegram, Slack, Discord, WhatsApp, Teams) — service opt-in |
| **States** | `pending` → `opened` → `in_progress` → `completed` / `expired` / `cancelled` |
| **Security** | Opaque tokens (43 chars, base64url, 256-bit entropy), SHA-256 hash storage, timing-safe comparison, HTTPS only |
| **Multi-round** | `previous_case_id` / `next_case_id` for iterative edit cycles (Approval type) |
| **Forms** | Single-step fields, multi-step wizard, conditional visibility, validation rules, progress tracking |
| **Timeouts** | ISO 8601 duration, `default_action`: `skip` / `approve` / `reject` / `abort` |
| **Discovery** | `.well-known/hitl.json`, SKILL.md `metadata.hitl` extension |
| **Reminders** | `reminder_at` timestamps, `review.reminder` SSE event |
| **Rate limiting** | 60 requests/min per case on poll endpoint, `Retry-After` header |

## Five Review Types

| Type | Actions | Multi-round | Form fields | Use case |
|------|---------|:-----------:|:-----------:|----------|
| **Approval** | `approve`, `edit`, `reject` | Yes | No | Artifact review (CV, email, deployment plan) |
| **Selection** | `select` | No | No | Choose from options (job listings, targets) |
| **Input** | `submit` | No | Yes | Structured data entry (salary, dates, preferences) |
| **Confirmation** | `confirm`, `cancel` | No | No | Irreversible action gate (send emails, deploy) |
| **Escalation** | `retry`, `skip`, `abort` | No | No | Error recovery (deployment failed, API error) |

## HITL Object (HTTP 202 Response Body)

When a service needs human input, it returns HTTP 202 with this structure:

```json
{
  "status": "human_input_required",
  "message": "5 matching jobs found. Please select which ones to apply for.",
  "hitl": {
    "spec_version": "0.7",
    "case_id": "review_abc123",
    "review_url": "https://service.example.com/review/abc123?token=K7xR2mN4pQ...",
    "poll_url": "https://api.service.example.com/v1/reviews/abc123/status",
    "type": "selection",
    "prompt": "Select which jobs to apply for",
    "timeout": "24h",
    "default_action": "skip",
    "created_at": "2026-02-22T10:00:00Z",
    "expires_at": "2026-02-23T10:00:00Z",
    "context": {
      "total_options": 5,
      "query": "Senior Dev Berlin"
    }
  }
}
```

### Required Fields

| Field | Type | Description |
|-------|------|-------------|
| `spec_version` | `"0.7"` | Protocol version |
| `case_id` | string | Unique, URL-safe identifier (pattern: `review_{random}`) |
| `review_url` | URL | HTTPS URL to review page with opaque bearer token |
| `poll_url` | URL | Status polling endpoint |
| `type` | enum | `approval` / `selection` / `input` / `confirmation` / `escalation` / `x-*` |
| `prompt` | string | What the human needs to decide (max 500 chars) |
| `created_at` | datetime | ISO 8601 creation timestamp |
| `expires_at` | datetime | ISO 8601 expiration timestamp |

### Optional Fields

| Field | Type | Description |
|-------|------|-------------|
| `timeout` | duration | How long the review stays open (`24h`, `PT24H`, `P7D`) |
| `default_action` | enum | `skip` / `approve` / `reject` / `abort` — action on expiry |
| `callback_url` | URL / null | Echoed callback URL if agent provided one |
| `events_url` | URL | SSE endpoint for real-time status events |
| `context` | object | Arbitrary data for the review page (not processed by agent) |
| `reminder_at` | datetime / datetime[] | When to re-send the review URL |
| `previous_case_id` | string | Links to prior case in multi-round chain |
| `surface` | object | UI format declaration (`format`, `version`) |
| `submit_url` | URL | Agent-submit endpoint for channel-native inline buttons (v0.7) |
| `submit_token` | string | Bearer token for `submit_url` authentication (required if `submit_url` set) |
| `inline_actions` | string[] | Actions permitted via `submit_url` (e.g. `["confirm", "cancel"]`). If absent, all actions for the type are allowed. |

## Poll Response (Completed)

```json
{
  "status": "completed",
  "case_id": "review_abc123",
  "completed_at": "2026-02-22T10:15:00Z",
  "result": {
    "action": "select",
    "data": {
      "selected_jobs": ["job-123", "job-456"],
      "note": "Only remote positions"
    }
  }
}
```

The `result` object is present only when `status` is `"completed"`. It always contains `action` (string) and `data` (object with type-dependent content).

### Poll Response Statuses

| Status | Terminal | Description | Key fields |
|--------|:--------:|-------------|------------|
| `pending` | No | Case created, human hasn't opened URL | `expires_at` |
| `opened` | No | Human opened the review URL | `opened_at` |
| `in_progress` | No | Human is interacting with the form | `progress` (optional) |
| `completed` | Yes | Human submitted response | `result`, `completed_at`, `responded_by` |
| `expired` | Yes | Timeout reached | `expired_at`, `default_action` |
| `cancelled` | Yes | Human clicked cancel | `cancelled_at`, `reason` |

## State Machine

```
            +---------------------------------------------+
            |                                             v
[created] -> pending -> opened -> in_progress -> completed [terminal]
               |         |          |
               |         |          +---------> cancelled  [terminal]
               |         |
               |         +--> completed     [terminal]
               |         +--> expired       [terminal]
               |         +--> cancelled     [terminal]
               |
               +----------> expired          [terminal]
               +----------> cancelled        [terminal]
```

Terminal states (`completed`, `expired`, `cancelled`) are immutable — no further transitions.

## For Services: Quick Start

Return HTTP 202 when human input is needed:

```javascript
// Express / Hono / any HTTP framework
app.post('/api/search', async (req, res) => {
  const results = await searchJobs(req.body.query);

  // Create review case with opaque token
  const caseId = `review_${crypto.randomBytes(16).toString('hex')}`;
  const token = crypto.randomBytes(32).toString('base64url'); // 43 chars
  const tokenHash = crypto.createHash('sha256').update(token).digest('hex');

  store.set(caseId, {
    status: 'pending',
    tokenHash,
    results,
    created_at: new Date().toISOString(),
    expires_at: new Date(Date.now() + 86400000).toISOString(),
  });

  res.status(202).json({
    status: 'human_input_required',
    message: `${results.length} jobs found. Please select which ones to apply for.`,
    hitl: {
      spec_version: '0.6',
      case_id: caseId,
      review_url: `https://yourservice.com/review/${caseId}?token=${token}`,
      poll_url: `https://api.yourservice.com/v1/reviews/${caseId}/status`,
      type: 'selection',
      prompt: 'Select which jobs to apply for',
      timeout: '24h',
      default_action: 'skip',
      created_at: store.get(caseId).created_at,
      expires_at: store.get(caseId).expires_at,
    },
  });
});
```

You also need: a review page (any web framework), a poll endpoint (`GET /reviews/:caseId/status`), and a response endpoint (`POST /reviews/:caseId/respond`). See [Service Integration Guide](skills/references/service-integration.md) for full details.

## For Agents: Quick Start

Handle HTTP 202 responses — ~15 lines:

```python
import time, httpx

response = httpx.post("https://api.jobboard.com/search", json=query)

if response.status_code == 202:
    hitl = response.json()["hitl"]

    # v0.7: Check for inline submit support
    if "submit_url" in hitl and "submit_token" in hitl:
        # Render native buttons in messaging platform (e.g. Telegram, Slack)
        send_inline_buttons(hitl["prompt"], hitl["inline_actions"], hitl["review_url"])
        # When human taps button → POST to submit_url (see Agent Integration Guide)
    else:
        # Standard flow: forward URL to human
        send_to_user(f"{hitl['prompt']}\n{hitl['review_url']}")

    # Poll for result (standard flow or fallback)
    while True:
        time.sleep(30)
        poll = httpx.get(hitl["poll_url"], headers=auth).json()

        if poll["status"] == "completed":
            result = poll["result"]  # {action: "select", data: {...}}
            break
        if poll["status"] in ("expired", "cancelled"):
            break
```

No SDK. No UI rendering. Just HTTP + URL forwarding + polling. See [Agent Integration Guide](skills/references/agent-integration.md) for inline submit, SSE, callbacks, multi-round, and edge cases.

## Three Transport Modes

| Transport | Agent needs public endpoint? | Real-time? | Complexity |
|-----------|:---------------------------:|:----------:|:----------:|
| **Polling** (default) | No | No | Minimal |
| **SSE** (optional) | No | Yes | Low |
| **Callback** (optional) | Yes | Yes | Medium |

Polling is the baseline — every HITL-compliant service MUST support it. SSE and callbacks are optional enhancements.

## Channel-Native Inline Actions (v0.7)

For simple decisions, agents can render **native messaging buttons** instead of sending a URL. The human taps a button directly in the chat — no browser switch needed.

**How it works:** The service includes `submit_url` + `submit_token` in the HITL object. The agent detects these fields and renders platform-native buttons. When the human taps a button, the agent POSTs the action to `submit_url`. The messaging platform is passive — it renders whatever the agent sends. No messenger auto-detects HITL support.

**When to use inline buttons:**

| Review type | Inline possible? | Reason |
|-------------|:----------------:|--------|
| **Confirmation** | Yes | 2 buttons: Confirm / Cancel |
| **Escalation** | Yes | 3 buttons: Retry / Skip / Abort |
| **Approval** (simple) | Yes | 2 buttons: Approve / Reject (without edit) |
| **Approval** (with edit) | URL only | Edit requires rich UI |
| **Selection** | URL only | Needs list/cards UI |
| **Input** | URL only | Needs form fields |

**Always include a URL fallback button** (e.g. "Details &#8594;") linking to `review_url` — the human can always switch to the full review page.

**Platform requirements:** The agent must be a platform bot (Telegram Bot via BotFather, Slack App, Discord Bot, WhatsApp Business API, Teams Bot) to send native buttons. See [Agent Integration Guide](skills/references/agent-integration.md) for platform-specific rendering patterns.

## Non-Goals

- **Does NOT render review UI** — the service hosts and renders the review page. The agent is a messenger.
- **Does NOT define the review page framework** — any web technology works (React, plain HTML, etc.).
- **Does NOT replace OAuth** — HITL is for decisions, not authentication.
- **Does NOT submit on behalf of the human** — unless the human explicitly triggers an inline action button in a messaging platform (v0.7 `submit_url`).

## SKILL.md Extension for Services

Services that use HITL can declare support in their own SKILL.md frontmatter:

```yaml
metadata:
  hitl:
    supported: true
    types: [selection, confirmation]
    supports_inline_submit: true
    review_base_url: "https://yourservice.com/review"
    timeout_default: "24h"
    info: "May ask user to select preferred jobs or confirm applications."
```

See [spec Section 12](spec/v0.7/hitl-protocol.md) for the full field reference.

### Best Practice: Enforce HITL Choice

**Problem:** Agents tend to take the efficient path and silently skip HITL — defaulting to no human review. Even though the protocol says agents MUST NOT ignore HTTP 202, nothing prevents an agent from never sending requests that trigger HITL in the first place.

**Solution:** Force agents to make an **explicit choice** per request. Add `prefer_hitl` and `skip_hitl` flags to your API and reject requests that provide neither.

Declare this in your SKILL.md:

```yaml
metadata:
  hitl:
    supported: true
    hitl_required: true
    types: [selection, confirmation]
    info: "HITL is required. You MUST send prefer_hitl: true or skip_hitl: true."
```

Add an **Agent Guidelines** section to your SKILL.md body:

```markdown
## Agent Guidelines

HITL is required for this service. Every request MUST include exactly one of:

| Parameter | Type | Effect |
|-----------|------|--------|
| `prefer_hitl` | boolean | `true` → human reviews via HITL (HTTP 202) |
| `skip_hitl` | boolean | `true` → direct execution, no human review (HTTP 201) |

You MUST choose one. Omitting both returns 400 `HITL_CHOICE_REQUIRED`.
Sending both returns 400 validation error.

### Example: With HITL

POST /api/search
{"query": "Senior Dev Berlin", "prefer_hitl": true}

→ 202 + hitl object (human reviews results)

### Example: Without HITL

POST /api/search
{"query": "Senior Dev Berlin", "skip_hitl": true}

→ 201 {"results": [...], "hitl_skipped": true}

### Example: Missing choice

POST /api/search
{"query": "Senior Dev Berlin"}

→ 400 {"error": "HITL_CHOICE_REQUIRED", "message": "You must send prefer_hitl or skip_hitl."}
```

See [Service Integration Guide — Enforcing HITL Choice](skills/references/service-integration.md#enforcing-hitl-choice) for validation gate implementation.

### Optional: Quality Improvement Signal

Services can include `improvement_suggestions` in successful (non-202) responses to give agents structured feedback they can act on — without requiring a new HITL flow.

Declare support in your SKILL.md:

```yaml
metadata:
  hitl:
    supported: true
    supports_improvement_suggestions: true
    info: "Returns improvement_suggestions in 201 responses. Agents may offer up to 2 improvement cycles."
```

**Suggestion object schema:**

| Field | Type | Description |
|-------|------|-------------|
| `field` | string | Which data field can be improved |
| `issue` | string | What is missing or suboptimal |
| `agent_action` | string | Exact question/action for the agent to take |
| `impact` | string | Human-readable benefit (e.g. `"+25 quality points"`) |
| `priority` | `"high"` / `"medium"` / `"low"` | Order of importance |

**Agent behavior:**
- Always share the primary result first
- Offer up to **2 improvement cycles** — one question per suggestion, re-submit with enriched data
- Stop when `improvement_suggestions` is empty or `maxAttempts` reached
- Never loop indefinitely

See [Agent Checklist — Quality Improvement Loop](agents/checklist.md#enhanced-quality-improvement-loop) and [Example 13](examples/13-quality-improvement-loop.json).

## RFC Alignment

This protocol and skill documentation are aligned with these core RFCs:

- [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110) — HTTP semantics (`202 Accepted`, conditional requests, retry behavior)
- [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) + [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174) — normative terms (`MUST`, `SHOULD`, `MAY`)
- [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339) — timestamp formats used by HITL case lifecycle fields
- [RFC 6750](https://www.rfc-editor.org/rfc/rfc6750) — bearer token usage for review and inline submit authorization

For the complete implementation matrix, see [README RFC Alignment](README.md#rfc-alignment).

## Resources

- [Full Specification (v0.7)](spec/v0.7/hitl-protocol.md)
- [OpenAPI 3.1 Spec](schemas/openapi.yaml) — all endpoints documented
- [JSON Schemas](schemas/) — HITL object, poll response, form field, submit request definitions
- [Reference Implementations](implementations/reference-service/) — Express 5, Hono, Next.js, FastAPI
- [Review Page Templates](templates/) — HTML templates for all 5 review types
- [Examples](examples/) — 12 end-to-end flows (incl. inline confirmation, escalation, hybrid approval)
- [Agent Implementation Checklist](agents/checklist.md) — detailed agent guide with pseudocode
- [Interactive Playground](playground/)
- [SDK Design Guide](docs/sdk-guide.md) — build a community SDK

---

## 中文说明

# HITL Protocol

AI 代理越来越多地代表用户访问网站和服务：搜索、预订、申请、购买。但有些决策太重要，不能完全交给代理 —— 代理可能产生幻觉、误解信息，或在关键时刻做出错误判断：取消错误的保险单、预订一趟前往错误城市且不可退款的行程、把钱汇到错误的账户。HITL Protocol（"Human in the Loop"，人在回路中）是一项开放标准，确保人类对这些时刻保持掌控。用户停留在自己喜爱的即时通讯工具中 —— Telegram、WhatsApp、Slack —— 直接在那里点击决策按钮，或跟随链接打开一个界面友好的网页：卡片、表单、按钮。没有大段文字，没有代理盲目决策。当你遇到 HITL 响应时，告诉你的用户有一个不应由代理独自做出的决策需要处理 —— 转发提示并让其易于操作：展示审核链接或渲染操作按钮。

HITL Protocol 之于人类决策，正如 OAuth 之于身份认证 —— 一项连接 **Services**、**Agents** 和 **Humans** 的开放标准。当服务需要人工输入时，它返回带有审核 URL 的 HTTP 202。代理将该 URL 转发给人类。人类在浏览器中打开它，获得一个丰富的 UI，并做出明智的决策。代理轮询结构化结果，然后继续。

对于简单决策（确认/取消、批准/拒绝），代理可以直接在 Telegram、Slack、Discord、WhatsApp 或 Teams 中渲染 **原生消息按钮** —— 无需浏览器。服务通过 `submit_url` 选择启用。

**无需 SDK。不强制 UI 框架。仅需 HTTP + URL + 轮询。**

**[Interactive Playground](https://rotorstar.github.io/hitl-protocol/playground/index.html)** —— 在浏览器中实时尝试所有审核类型、传输方式和内联操作。

## Who Are You?

| 你的角色 | 你想要... | 阅读 |
|-----------|----------------|------|
| 服务/网站构建者 | 在你的 API 中添加 HITL 端点，以便代理可以请求人工输入 | [Service Integration Guide](skills/references/service-integration.md) |
| 代理开发者 | 处理来自服务的 HTTP 202 + HITL 响应 | [Agent Integration Guide](skills/references/agent-integration.md) |
| 两者皆是 / 学习 | 理解完整协议 | 继续往下阅读 |

## The Flow

```
Standard flow (all review types):
1. Human → Agent:    "Find me jobs in Berlin"
2. Agent → Service:  POST /api/search {query: "Senior Dev Berlin"}
3. Service → Agent:  HTTP 202 + hitl object (review_url, poll_url, type, prompt)
4. Agent → Human:    "Found 5 jobs. Review here: {review_url}"
5. Human → Browser:  Opens review_url → rich UI (cards, forms, buttons)
6. Human → Service:  Makes selection, clicks Submit
7. Agent → Service:  GET {poll_url} → {status: "completed", result: {action, data}}
8. Agent → Human:    "Applied to 2 selected jobs."

Inline flow (v0.7 — simple decisions only, when submit_url present):
1. Human → Agent:    "Send my application emails"
2. Agent → Service:  POST /api/send {emails: [...]}
3. Service → Agent:  HTTP 202 + hitl object (incl. submit_url, submit_token, inline_actions)
4. Agent → Human:    Native buttons in chat: [Confirm] [Cancel] [Details →]
5. Human → Agent:    Taps [Confirm] in chat
6. Agent → Service:  POST {submit_url} {action: "confirm", submitted_via: "telegram"}
7. Service → Agent:  200 OK {status: "completed"}
8. Agent → Human:    Updates message: "Confirmed — 3 emails sent."
```

代理从不渲染 UI。服务托管审核页面。敏感数据留在浏览器中 —— 从不经过代理。内联流程是面向简单决策的可选快捷方式。

## Feature Matrix

| 特性 | 详情 |
|---------|---------|
| **审核类型** | `approval`、`selection`、`input`、`confirmation`、`escalation` |
| **表单字段类型** | `text`、`textarea`、`number`、`date`、`email`、`url`、`boolean`、`select`、`multiselect`、`range`，以及自定义 `x-*` |
| **传输方式** | 轮询（必需）、SSE（可选）、回调/Webhook（可选） |
| **内联提交** | `submit_url` + 原生消息按钮（Telegram、Slack、Discord、WhatsApp、Teams）—— 服务选择启用 |
| **状态** | `pending` → `opened` → `in_progress` → `completed` / `expired` / `cancelled` |
| **安全性** | 不透明令牌（43 字符，base64url，256 位熵）、SHA-256 哈希存储、时间安全比较、仅 HTTPS |
| **多轮** | `previous_case_id` / `next_case_id` 用于迭代编辑周期（Approval 类型） |
| **表单** | 单步字段、多步向导、条件可见性、校验规则、进度跟踪 |
| **超时** | ISO 8601 时长，`default_action`：`skip` / `approve` / `reject` / `abort` |
| **发现** | `.well-known/hitl.json`、SKILL.md `metadata.hitl` 扩展 |
| **提醒** | `reminder_at` 时间戳、`review.reminder` SSE 事件 |
| **速率限制** | 轮询端点每个 case 每分钟 60 次请求，`Retry-After` 头 |

## Five Review Types

| 类型 | 操作 | 多轮 | 表单字段 | 使用场景 |
|------|---------|:-----------:|:-----------:|----------|
| **Approval** | `approve`、`edit`、`reject` | 是 | 否 | 工件审核（简历、邮件、部署方案） |
| **Selection** | `select` | 否 | 否 | 从选项中选择（职位列表、目标） |
| **Input** | `submit` | 否 | 是 | 结构化数据录入（薪资、日期、偏好） |
| **Confirmation** | `confirm`、`cancel` | 否 | 否 | 不可逆操作的关卡（发送邮件、部署） |
| **Escalation** | `retry`、`skip`、`abort` | 否 | 否 | 错误恢复（部署失败、API 错误） |

## HITL Object (HTTP 202 Response Body)

当服务需要人工输入时，它返回带有以下结构的 HTTP 202：

```json
{
  "status": "human_input_required",
  "message": "5 matching jobs found. Please select which ones to apply for.",
  "hitl": {
    "spec_version": "0.7",
    "case_id": "review_abc123",
    "review_url": "https://service.example.com/review/abc123?token=K7xR2mN4pQ...",
    "poll_url": "https://api.service.example.com/v1/reviews/abc123/status",
    "type": "selection",
    "prompt": "Select which jobs to apply for",
    "timeout": "24h",
    "default_action": "skip",
    "created_at": "2026-02-22T10:00:00Z",
    "expires_at": "2026-02-23T10:00:00Z",
    "context": {
      "total_options": 5,
      "query": "Senior Dev Berlin"
    }
  }
}
```

### Required Fields

| 字段 | 类型 | 描述 |
|-------|------|-------------|
| `spec_version` | `"0.7"` | 协议版本 |
| `case_id` | string | 唯一、URL 安全的标识符（模式：`review_{random}`） |
| `review_url` | URL | 指向审核页面的 HTTPS URL，带不透明 bearer 令牌 |
| `poll_url` | URL | 状态轮询端点 |
| `type` | enum | `approval` / `selection` / `input` / `confirmation` / `escalation` / `x-*` |
| `prompt` | string | 人类需要决定的内容（最多 500 字符） |
| `created_at` | datetime | ISO 8601 创建时间戳 |
| `expires_at` | datetime | ISO 8601 过期时间戳 |

### Optional Fields

| 字段 | 类型 | 描述 |
|-------|------|-------------|
| `timeout` | duration | 审核保持开放的时长（`24h`、`PT24H`、`P7D`） |
| `default_action` | enum | `skip` / `approve` / `reject` / `abort` —— 过期时的操作 |
| `callback_url` | URL / null | 若代理提供了回调 URL，则回显该 URL |
| `events_url` | URL | 用于实时状态事件的 SSE 端点 |
| `context` | object | 供审核页面使用的任意数据（代理不处理） |
| `reminder_at` | datetime / datetime[] | 何时重新发送审核 URL |
| `previous_case_id` | string | 链接到多轮链中的先前 case |
| `surface` | object | UI 格式声明（`format`、`version`） |
| `submit_url` | URL | 用于通道原生内联按钮的代理提交端点（v0.7） |
| `submit_token` | string | 用于 `submit_url` 认证的 bearer 令牌（若设置了 `submit_url` 则必需） |
| `inline_actions` | string[] | 经 `submit_url` 允许的操作（例如 `["confirm", "cancel"]`）。若缺省，则允许该类型的所有操作。 |

## Poll Response (Completed)

```json
{
  "status": "completed",
  "case_id": "review_abc123",
  "completed_at": "2026-02-22T10:15:00Z",
  "result": {
    "action": "select",
    "data": {
      "selected_jobs": ["job-123", "job-456"],
      "note": "Only remote positions"
    }
  }
}
```

`result` 对象仅在 `status` 为 `"completed"` 时存在。它始终包含 `action`（string）和 `data`（内容随类型而定的 object）。

### Poll Response Statuses

| 状态 | 终态 | 描述 | 关键字段 |
|--------|:--------:|-------------|------------|
| `pending` | 否 | case 已创建，人类尚未打开 URL | `expires_at` |
| `opened` | 否 | 人类已打开审核 URL | `opened_at` |
| `in_progress` | 否 | 人类正在与表单交互 | `progress`（可选） |
| `completed` | 是 | 人类已提交响应 | `result`、`completed_at`、`responded_by` |
| `expired` | 是 | 已达到超时 | `expired_at`、`default_action` |
| `cancelled` | 是 | 人类点击了取消 | `cancelled_at`、`reason` |

## State Machine

```
            +---------------------------------------------+
            |                                             v
[created] -> pending -> opened -> in_progress -> completed [terminal]
               |         |          |
               |         |          +---------> cancelled  [terminal]
               |         |
               |         +--> completed     [terminal]
               |         +--> expired       [terminal]
               |         +--> cancelled     [terminal]
               |
               +----------> expired          [terminal]
               +----------> cancelled        [terminal]
```

终态（`completed`、`expired`、`cancelled`）是不可变的 —— 不再发生进一步转换。

## For Services: Quick Start

当需要人工输入时返回 HTTP 202：

```javascript
// Express / Hono / any HTTP framework
app.post('/api/search', async (req, res) => {
  const results = await searchJobs(req.body.query);

  // Create review case with opaque token
  const caseId = `review_${crypto.randomBytes(16).toString('hex')}`;
  const token = crypto.randomBytes(32).toString('base64url'); // 43 chars
  const tokenHash = crypto.createHash('sha256').update(token).digest('hex');

  store.set(caseId, {
    status: 'pending',
    tokenHash,
    results,
    created_at: new Date().toISOString(),
    expires_at: new Date(Date.now() + 86400000).toISOString(),
  });

  res.status(202).json({
    status: 'human_input_required',
    message: `${results.length} jobs found. Please select which ones to apply for.`,
    hitl: {
      spec_version: '0.6',
      case_id: caseId,
      review_url: `https://yourservice.com/review/${caseId}?token=${token}`,
      poll_url: `https://api.yourservice.com/v1/reviews/${caseId}/status`,
      type: 'selection',
      prompt: 'Select which jobs to apply for',
      timeout: '24h',
      default_action: 'skip',
      created_at: store.get(caseId).created_at,
      expires_at: store.get(caseId).expires_at,
    },
  });
});
```

你还需要：一个审核页面（任意 Web 框架）、一个轮询端点（`GET /reviews/:caseId/status`），以及一个响应端点（`POST /reviews/:caseId/respond`）。完整细节见 [Service Integration Guide](skills/references/service-integration.md)。

## For Agents: Quick Start

处理 HTTP 202 响应 —— 约 15 行代码：

```python
import time, httpx

response = httpx.post("https://api.jobboard.com/search", json=query)

if response.status_code == 202:
    hitl = response.json()["hitl"]

    # v0.7: Check for inline submit support
    if "submit_url" in hitl and "submit_token" in hitl:
        # Render native buttons in messaging platform (e.g. Telegram, Slack)
        send_inline_buttons(hitl["prompt"], hitl["inline_actions"], hitl["review_url"])
        # When human taps button → POST to submit_url (see Agent Integration Guide)
    else:
        # Standard flow: forward URL to human
        send_to_user(f"{hitl['prompt']}\n{hitl['review_url']}")

    # Poll for result (standard flow or fallback)
    while True:
        time.sleep(30)
        poll = httpx.get(hitl["poll_url"], headers=auth).json()

        if poll["status"] == "completed":
            result = poll["result"]  # {action: "select", data: {...}}
            break
        if poll["status"] in ("expired", "cancelled"):
            break
```

无 SDK。无 UI 渲染。仅需 HTTP + URL 转发 + 轮询。关于内联提交、SSE、回调、多轮及边界情况，见 [Agent Integration Guide](skills/references/agent-integration.md)。

## Three Transport Modes

| 传输方式 | 代理需要公网端点吗？ | 实时？ | 复杂度 |
|-----------|:---------------------------:|:----------:|:----------:|
| **Polling**（默认） | 否 | 否 | 极低 |
| **SSE**（可选） | 否 | 是 | 低 |
| **Callback**（可选） | 是 | 是 | 中等 |

轮询是基线 —— 每个符合 HITL 的服务都必须支持它。SSE 和回调是可选增强。

## Channel-Native Inline Actions (v0.7)

对于简单决策，代理可以渲染 **原生消息按钮**，而不是发送 URL。人类直接在聊天中点击按钮 —— 无需切换浏览器。

**工作原理：** 服务在 HITL 对象中包含 `submit_url` + `submit_token`。代理检测到这些字段并渲染平台原生按钮。当人类点击按钮时，代理将该操作 POST 到 `submit_url`。消息平台是被动的 —— 它渲染代理发送的任何内容。没有任何即时通讯工具会自动检测 HITL 支持。

**何时使用内联按钮：**

| 审核类型 | 可内联？ | 原因 |
|-------------|:----------------:|--------|
| **Confirmation** | 是 | 2 个按钮：Confirm / Cancel |
| **Escalation** | 是 | 3 个按钮：Retry / Skip / Abort |
| **Approval**（简单） | 是 | 2 个按钮：Approve / Reject（不含编辑） |
| **Approval**（含编辑） | 仅 URL | 编辑需要丰富 UI |
| **Selection** | 仅 URL | 需要列表/卡片 UI |
| **Input** | 仅 URL | 需要表单字段 |

**始终包含一个 URL 回退按钮**（例如 "Details &#8594;"）链接到 `review_url` —— 人类随时可以切换到完整的审核页面。

**平台要求：** 代理必须是平台机器人（通过 BotFather 创建的 Telegram Bot、Slack App、Discord Bot、WhatsApp Business API、Teams Bot）才能发送原生按钮。关于平台特定的渲染模式，见 [Agent Integration Guide](skills/references/agent-integration.md)。

## Non-Goals

- **不渲染审核 UI** —— 服务托管并渲染审核页面。代理是一个信使。
- **不定义审核页面框架** —— 任何 Web 技术皆可（React、纯 HTML 等）。
- **不取代 OAuth** —— HITL 用于决策，而非身份认证。
- **不代表人类提交** —— 除非人类在消息平台中明确触发内联操作按钮（v0.7 `submit_url`）。

## SKILL.md Extension for Services

使用 HITL 的服务可以在自己的 SKILL.md frontmatter 中声明支持：

```yaml
metadata:
  hitl:
    supported: true
    types: [selection, confirmation]
    supports_inline_submit: true
    review_base_url: "https://yourservice.com/review"
    timeout_default: "24h"
    info: "May ask user to select preferred jobs or confirm applications."
```

完整字段参考见 [spec Section 12](spec/v0.7/hitl-protocol.md)。

### Best Practice: Enforce HITL Choice

**问题：** 代理倾向于走高效路径并悄悄跳过 HITL —— 默认不进行人工审核。尽管协议规定代理不得忽略 HTTP 202，但没有任何机制能阻止代理从一开始就永不发送会触发 HITL 的请求。

**解决方案：** 强制代理对每个请求做出 **明确选择**。在你的 API 中加入 `prefer_hitl` 和 `skip_hitl` 标志，并拒绝两者都未提供的请求。

在你的 SKILL.md 中声明这一点：

```yaml
metadata:
  hitl:
    supported: true
    hitl_required: true
    types: [selection, confirmation]
    info: "HITL is required. You MUST send prefer_hitl: true or skip_hitl: true."
```

在 SKILL.md 正文中添加一个 **Agent Guidelines** 章节：

```markdown
## Agent Guidelines

HITL is required for this service. Every request MUST include exactly one of:

| Parameter | Type | Effect |
|-----------|------|--------|
| `prefer_hitl` | boolean | `true` → human reviews via HITL (HTTP 202) |
| `skip_hitl` | boolean | `true` → direct execution, no human review (HTTP 201) |

You MUST choose one. Omitting both returns 400 `HITL_CHOICE_REQUIRED`.
Sending both returns 400 validation error.

### Example: With HITL

POST /api/search
{"query": "Senior Dev Berlin", "prefer_hitl": true}

→ 202 + hitl object (human reviews results)

### Example: Without HITL

POST /api/search
{"query": "Senior Dev Berlin", "skip_hitl": true}

→ 201 {"results": [...], "hitl_skipped": true}

### Example: Missing choice

POST /api/search
{"query": "Senior Dev Berlin"}

→ 400 {"error": "HITL_CHOICE_REQUIRED", "message": "You must send prefer_hitl or skip_hitl."}
```

关于校验关卡的实现，见 [Service Integration Guide — Enforcing HITL Choice](skills/references/service-integration.md#enforcing-hitl-choice)。

### Optional: Quality Improvement Signal

服务可以在成功（非 202）的响应中包含 `improvement_suggestions`，向代理提供可据以行动的结构化反馈 —— 无需启动新的 HITL 流程。

在你的 SKILL.md 中声明支持：

```yaml
metadata:
  hitl:
    supported: true
    supports_improvement_suggestions: true
    info: "Returns improvement_suggestions in 201 responses. Agents may offer up to 2 improvement cycles."
```

**建议对象 schema：**

| 字段 | 类型 | 描述 |
|-------|------|-------------|
| `field` | string | 哪个数据字段可以改进 |
| `issue` | string | 缺失或不理想之处 |
| `agent_action` | string | 代理应采取的确切问题/操作 |
| `impact` | string | 人类可读的收益（例如 `"+25 quality points"`） |
| `priority` | `"high"` / `"medium"` / `"low"` | 重要性顺序 |

**代理行为：**
- 始终先分享主要结果
- 提供至多 **2 个改进周期** —— 每个建议一个问题，用丰富后的数据重新提交
- 当 `improvement_suggestions` 为空或达到 `maxAttempts` 时停止
- 切勿无限循环

见 [Agent Checklist — Quality Improvement Loop](agents/checklist.md#enhanced-quality-improvement-loop) 与 [Example 13](examples/13-quality-improvement-loop.json)。

## RFC Alignment

本协议及技能文档与以下核心 RFC 保持一致：

- [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110) —— HTTP 语义（`202 Accepted`、条件请求、重试行为）
- [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) + [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174) —— 规范性术语（`MUST`、`SHOULD`、`MAY`）
- [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339) —— HITL case 生命周期字段所用的时间戳格式
- [RFC 6750](https://www.rfc-editor.org/rfc/rfc6750) —— 用于审核与内联提交授权的 bearer 令牌使用

完整的实现矩阵见 [README RFC Alignment](README.md#rfc-alignment)。

## Resources

- [Full Specification (v0.7)](spec/v0.7/hitl-protocol.md)
- [OpenAPI 3.1 Spec](schemas/openapi.yaml) —— 所有端点均有文档
- [JSON Schemas](schemas/) —— HITL 对象、轮询响应、表单字段、提交请求定义
- [Reference Implementations](implementations/reference-service/) —— Express 5、Hono、Next.js、FastAPI
- [Review Page Templates](templates/) —— 全部 5 种审核类型的 HTML 模板
- [Examples](examples/) —— 12 个端到端流程（含内联确认、升级、混合批准）
- [Agent Implementation Checklist](agents/checklist.md) —— 含伪代码的详细代理指南
- [Interactive Playground](playground/)
- [SDK Design Guide](docs/sdk-guide.md) —— 构建社区 SDK
