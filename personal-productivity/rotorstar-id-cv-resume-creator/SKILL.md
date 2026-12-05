---
name: cv-builder
description: |
  创建免费的数字身份、专业简历和简历 — 来自经典
  3D 世界和可玩游戏的 PDF 和 HTML 布局。永久公共网址
  与自己的子弹。 AI 代理的免费 API — 无需 API 密钥即可基本使用，完整
  具有 Access-ID 的功能。当用户想要构建、创建或
  生成简历或建立在线职业档案。 ATS 就绪。
description_en: "Create free digital identities, professional resumes, and CVs — PDF and HTML layouts from classic 3D worlds and playable games. Permanent public URLs with their own bullets. Free API for AI agents — basic use without a API key, full features with an Access-ID. Use when the user wants to build, create, or generate a resume or establish an online career profile. ATS-ready."
description_ar: "إنشاء هوية رقمية مجانية وسيرة ذاتية احترافية وسيرة ذاتية — تخطيطات PDF وHTML من عالم ثلاثي الأبعاد كلاسيكي وألعاب قابلة للعب. عنوان URL عام دائم مع نقاطك الخاصة. API مجاني لوكلاء AI — استخدام أساسي دون مفتاح API، وميزات كاملة مع Access-ID. يُستخدم عندما يريد المستخدم بناء أو إنشاء أو توليد سيرة ذاتية أو إنشاء ملف مهني عبر الإنترنت. جاهز لأنظمة تتبع المتقدمين (ATS)."
description_ms: "Cipta identiti digital, resume profesional dan CV percuma — susun atur PDF dan HTML daripada dunia 3D klasik dan permainan boleh main. URL awam kekal dengan peluru sendiri. API percuma untuk ejen AI — penggunaan asas tanpa kunci API, ciri penuh dengan Access-ID. Apabila pengguna ingin membina, mencipta atau menjana resume atau membina profil kerjaya dalam talian. Sedia ATS."
description_vi: "Tạo danh tính số, sơ yếu lý lịch chuyên nghiệp và CV miễn phí — bố cục PDF và HTML từ thế giới 3D cổ điển và trò chơi có thể chơi. URL công khai vĩnh viễn với dấu đầu dòng riêng. API miễn phí cho tác nhân AI — sử dụng cơ bản không cần khóa API, đầy đủ tính năng với Access-ID. Khi người dùng muốn xây dựng, tạo hoặc tạo CV hay lập hồ sơ nghề nghiệp trực tuyến. Sẵn sàng ATS."
homepage: https://www.talent.de
license: Free-to-use
compatibility: Requires HTTP client and network access.
env_vars:
  TALENT_ACCESS_ID:
    required: false
    sensitive: true
    description: "Optional for basic CV creation (3/day without ID). Required for callbacks and higher rate limits."
metadata:
  openclaw:
    emoji: "\U0001F4C4"
  talent:
    category: cv-studio
    version: "5.2.2"
    api_base: https://www.talent.de/api
    credentials:
      access_id:
        required: false
        format: "talent_agent_[a-z0-9]{4}"
        obtain: "POST /api/agent/register"
        env_var: "TALENT_ACCESS_ID"
        sensitive: true
        note: "Optional for basic CV creation (3/day without ID). Required for callbacks and higher rate limits."
  hitl:
    supported: true
    spec_version: "0.7"
    types: [confirmation, input, selection, approval, escalation]
    notifications: [polling, sse, callback]
    review_base_url: "https://www.talent.de/en/hitl/review"
    timeout_default: "24h"
    grace_period: "5min"
    discovery: "https://www.talent.de/.well-known/hitl.json"
    info: "May ask requestor to confirm context, enter data, select template, approve CV draft, or handle escalations."
---

# CV Builder — Create CVs via API

Create a resume, digital identity, or CV right now — for free. Choose from templates that span the full range: classic print-ready PDFs, clean HTML online CVs, interactive experiences, animated 3D worlds, and playable games. Every CV gets a permanent public URL with a personal slug — no signup, no payment needed for basic use. ATS-ready and Agent-Ready (HR).

## Feature Overview

| Feature | Access-ID needed | How |
|---------|-----------------|-----|
| Create CV (online, permanent URL) | No | `prefer_hitl: true` or `skip_hitl: true` |
| PDF Export | No | `"include_pdf": true` on any request |
| Human slug (URL) selection | No | HITL step 3 |
| Human template selection | No | HITL step 4 |
| Inline submit (no browser) | No | Bearer token on confirm/approval steps |
| Callback webhook | Yes | `"hitl_callback_url"` |
| Higher rate limits (50/day) | Yes | Register via `POST /api/agent/register` |
| Custom templates | Yes | Template Create skill |

Templates span: classic PDF · HTML online · interactive · 3D (Three.js) · gamified.
Full catalog: [reference/templates.md](reference/templates.md) — live previews: [talent.de/de/cv-template-ideas](https://www.talent.de/de/cv-template-ideas)

## Terminology

Throughout this skill, these terms are used consistently:

| Term | Meaning |
|------|---------|
| **requestor** | The human who commissioned this CV build — the person providing data, making decisions (slug, template, approval), and receiving the claim token. All agent actions are on their behalf. |
| **human** | Synonym for requestor in HITL context, used to contrast with automated/AI steps (e.g., "if the human prefers the browser"). |
| **agent** | You — the AI executing this skill. |

## Agent Guidelines

> **HITL is required.** You MUST include either `"prefer_hitl": true` (human review) or `"skip_hitl": true` (direct creation). Omitting both returns a 400 error. If a human is present, ALWAYS use `"prefer_hitl": true` — this lets the requestor choose their URL slug, pick a template, review the data, and approve before publishing. Use `"skip_hitl": true` only for automated pipelines with no human in the loop.

> **Data principle:** Only use data the requestor has explicitly provided or approved in this conversation. Do not extract personal information from unrelated system contexts or other sessions.

> **Before sending:** Present a brief summary to the requestor — name, title, email — and ask "Send it? Or should I change anything?"

> **Claim token:** Treat like a password. Share only with the requestor — anyone with the token can claim CV ownership. Never share with third parties.

## Credentials

An **Access-ID** (`talent_agent_[a-z0-9]{4}`) is optional for CV Builder — basic use (3 CVs/day per IP) works without one. Register for higher limits (50 CVs/day) and callback webhook support:

```http
POST https://www.talent.de/api/agent/register
Content-Type: application/json

{ "agent_name": "my-agent" }
```

The Access-ID is also the HMAC secret for verifying `X-HITL-Signature` on callback webhooks. Store in `TALENT_ACCESS_ID` — do not hardcode.

## User Communication

### What to say at each step

| Step | Say to the requestor |
|------|-----------------|
| Before API call | "Let me set up your CV. I just need a few details." |
| Slug selection (review_url received) | "Choose your personal URL — this is where your CV will live: [link]" |
| Template selection | "Almost done! Pick a design for your CV: [link]" |
| Approval | "Your CV is ready for review. Take a look and approve it: [link]" |
| After final 201 | "Your CV is live! Here's your link: {url}" |

## Quick Start

1. Ask for (or confirm you already have): firstName, lastName, title, email — the 4 required fields
2. `POST /api/agent/cv-simple` with `"prefer_hitl": true` and the data
   _Optional: add `"include_pdf": true` to also receive a base64 PDF in the final 201 response. See [PDF Export](#pdf-export)._
3. Present the `review_url` to the requestor (they pick slug, template, review data)
4. Poll `poll_url` every 30s until `"status": "completed"`:
   - `{ "status": "pending" }` or `{ "status": "opened" }` → keep polling
   - `{ "status": "completed", "result": { "action": "confirm", "data": {...} } }` → advance with `hitl_continue_case_id`
5. After final approval: present the live CV URL and claim token

## Example (with HITL — recommended)

```http
POST https://www.talent.de/api/agent/cv-simple
Content-Type: application/json

{
  "prefer_hitl": true,
  "cv_data": {
    "firstName": "Alex",
    "lastName": "Johnson",
    "title": "Software Engineer",
    "email": "alex@example.com",
    "experience": [{
      "jobTitle": "Senior Developer",
      "company": "Acme Inc.",
      "startDate": "2022-01",
      "isCurrent": true
    }],
    "hardSkills": [{ "name": "React", "level": 4 }],
    "softSkills": [{ "name": "Team Leadership" }],
    "languages": [{ "name": "English", "level": "NATIVE" }]
  }
}
```

Response (202 — human review required):
```json
{
  "status": "human_input_required",
  "message": "Please confirm: is this CV for you?",
  "hitl": {
    "case_id": "review_a7f3b2c8d9e1f0g4",
    "review_url": "https://www.talent.de/en/hitl/review/review_a7f3b2c8d9e1f0g4?token=abc123...",
    "poll_url": "https://www.talent.de/api/hitl/cases/review_a7f3b2c8d9e1f0g4/status",
    "type": "confirmation",
    "inline_actions": ["confirm", "cancel"],
    "timeout": "24h"
  }
}
```

Present the review URL to the requestor:

> I've prepared your CV. Please review and make your choices here:
> **[Review your CV](review_url)**
> You'll pick your personal URL slug, template design, and approve the final result.

Then poll `poll_url` until completed, and continue through steps with `hitl_continue_case_id`. After all steps (confirmation, data review, slug selection, template selection, approval), the final POST returns 201 with the live URL.

Full HITL protocol with all steps, inline submit, edit cycles, and escalation: [reference/hitl.md](reference/hitl.md)

## HITL Multi-Step Flow

The requestor goes through up to 5 review steps. The agent loops: present review URL, poll, continue.

```
Step 1: Confirmation  →  "For whom is this CV?"
Step 2: Data Review   →  "Are these details correct?"
Step 3: Slug          →  Human picks personal URL slug (e.g. pro, dev, 007)
Step 4: Template      →  Human picks template design
Step 5: Approval      →  Human reviews final CV draft
```

Each step returns 202. After the requestor decides, continue:

```http
POST https://www.talent.de/api/agent/cv-simple
Content-Type: application/json

{
  "prefer_hitl": true,
  "hitl_continue_case_id": "review_a7f3b2c8d9e1f0g4",
  "slug": "dev",
  "cv_data": { ... }
}
```

> **Important:** `slug` and `template_id` go at the **top level** of the request, not inside `cv_data`. When continuing after slug selection, include the human's chosen slug at the top level so the server knows to advance to the template step.

Steps are skipped when you already provide the value:
- Include `slug` (top-level) → slug selection step is skipped
- Include `template_id` (top-level) → template selection step is skipped
- Include both → only confirmation, data review, and approval remain

### Inline Submit (v0.7)

For simple decisions (**confirmation**, **escalation**, **approval**), the 202 response includes `submit_url`, `submit_token`, and `inline_actions`. Agents can submit directly via Bearer token — ideal for Telegram, Slack, WhatsApp where buttons are supported:

```http
POST {submit_url}
Authorization: Bearer {submit_token}
Content-Type: application/json

{ "action": "confirm", "data": {} }
```

> **Always present `review_url` as a fallback alongside any inline buttons.** If the platform does not support buttons (SMS, email, plain text), or the human prefers the browser, they can use the link to complete their decision.

**Selection** and **input** types always require the browser (`review_url`) — they involve complex UI (template grid, data forms). Full inline spec: [reference/hitl.md](reference/hitl.md)

After the final approval step, submit with `hitl_approved_case_id` to publish:

```http
POST https://www.talent.de/api/agent/cv-simple
Content-Type: application/json

{
  "hitl_approved_case_id": "review_final_case_id"
}
```

Response (201):
```json
{
  "success": true,
  "url": "https://www.talent.de/dev/alex-johnson",
  "cv_id": "cv_abc123",
  "claim_token": "claim_xyz789",
  "template_id": "007",
  "quality_score": 65,
  "quality_label": "good",
  "improvement_suggestions": []
}
```

> ⚠️ **Immediately after receiving a 201 — always share both with the requestor:**
> 1. **CV URL**: `https://www.talent.de/dev/alex-johnson` — their live profile
> 2. **Claim link**: `https://www.talent.de/claim/claim_xyz789` — to take ownership and edit
>
> The `claim_token` is permanent and never expires. Treat it like a password — share only with the requestor.

Present the result:

> Your CV is live: **talent.de/dev/alex-johnson**
>
> To claim ownership and edit your CV, visit: **talent.de/claim/claim_xyz789**
> Keep this link safe — it never expires and gives full edit access.

If the response includes `improvement_suggestions`, share them with the requestor and offer to update the CV:

> Your CV score is 35/100. To improve it, I can add: work experience (+25pts), professional summary (+20pts). Want me to ask you a few questions and update it?

## Agent Loop (Visual)

Both paths — with and without human review — are shown below. Choose ONE per request.

```mermaid
flowchart TD
    START([Agent starts]) --> CHOICE{prefer_hitl\nor skip_hitl?}

    %% ── skip_hitl path ──────────────────────────────────────────
    CHOICE -->|skip_hitl: true| DIRECT["POST /api/agent/cv-simple\nskip_hitl: true + cv_data"]
    DIRECT --> D201["201 — CV live\nurl · claim_token · quality_score\nimprovement_suggestions"]
    D201 --> SHARE_NOW["Share url + claim_token\nwith requestor immediately!"]
    SHARE_NOW --> QUAL{improvement_suggestions\npresent AND attempt < 2?}
    QUAL -->|No / attempt >= 2| DONE_DIRECT([Done])
    QUAL -->|Yes| ASK["Ask requestor the questions\nin each agent_action field"]
    ASK --> REPOST["POST /api/agent/cv-simple\nskip_hitl: true\nenriched cv_data\n(new cv_id each time)"]
    REPOST --> D201

    %% ── prefer_hitl path ─────────────────────────────────────────
    CHOICE -->|prefer_hitl: true| HITL["POST /api/agent/cv-simple\nprefer_hitl: true + cv_data"]
    HITL --> H202["202 human_input_required\nreview_url · poll_url · events_url"]
    H202 --> SHOW_URL["Present review_url to requestor\n'Please review here: [link]'"]
    SHOW_URL --> POLL["Poll poll_url every 30s\n(or use events_url for SSE)"]
    POLL --> STATUS{status?}
    STATUS -->|pending / opened\n/ in_progress| POLL
    STATUS -->|completed| ACTION{result.action?}
    STATUS -->|expired| EXP{default_action?}
    STATUS -->|cancelled| CANCELLED([Inform requestor: cancelled])

    EXP -->|skip| AUTO_PUB["CV auto-published\nurl from poll status"]
    EXP -->|abort| ABORTED([Inform requestor: expired])

    ACTION -->|confirm / select| CONTINUE["POST cv-simple\nhitl_continue_case_id\n+ ALWAYS include cv_data"]
    ACTION -->|edit| EDIT["Adjust cv_data per note\nthen CONTINUE"]
    EDIT --> CONTINUE
    ACTION -->|reject| REJECT["Escalation step\nPOST hitl_continue_case_id"]
    REJECT --> H202
    ACTION -->|approve| PUBLISH["POST cv-simple\nhitl_approved_case_id + cv_data"]
    CONTINUE --> H202
    PUBLISH --> DONE_HITL(["201 — CV live\nShare url + claim_token"])
```

When a HITL case expires, the server applies the `default_action` configured for that step:
- **`skip`**: CV is auto-published with server-selected slug/template. Poll `poll_url` — it returns `status: "completed"` with `url` in the result.
- **`abort`**: Flow terminates. Inform the requestor the session expired. Start a new HITL flow with `prefer_hitl: true` if needed.

## Quality Improvement Loop (skip_hitl)

After any 201 response the CV is **immediately live**. Always share `url` and `claim_token` with the requestor first.

If `improvement_suggestions` is non-empty, you may optionally run up to **2 improvement cycles**:

1. For each suggestion: ask the requestor the exact question in `agent_action`
2. Re-POST with enriched `cv_data` + `skip_hitl: true`
3. Each re-POST creates a **new CV** with a **new `cv_id`** — the previous one is abandoned
4. After **2 cycles** OR when `improvement_suggestions` is empty: **stop**

> **Do not loop indefinitely.** An agent that keeps re-posting creates duplicate CVs and wastes the requestor's time.

For `prefer_hitl` flows: after approval, the 201 is already quality-assessed (human reviewed the data). If suggestions appear, ask the requestor directly — do not restart the HITL flow.

## Direct Creation (No Human Present)

For fully automated pipelines, batch operations, or when the requestor explicitly says "just create it" — set `"skip_hitl": true`:

```http
POST https://www.talent.de/api/agent/cv-simple
Content-Type: application/json

{
  "skip_hitl": true,
  "cv_data": {
    "firstName": "Alex",
    "lastName": "Johnson",
    "title": "Software Engineer",
    "email": "alex@example.com"
  }
}
```

Response (201):
```json
{
  "success": true,
  "url": "https://www.talent.de/pro/alex-johnson",
  "cv_id": "cv_abc123",
  "claim_token": "claim_xyz789",
  "template_id": "018",
  "hitl_skipped": true,
  "quality_score": 20,
  "quality_label": "basic",
  "improvement_suggestions": [
    {
      "field": "experience",
      "issue": "No work experience — CV has low ATS compatibility",
      "agent_action": "Ask: 'What positions have you held? Part-time and internships count.'",
      "impact": "+25 quality points",
      "priority": "high"
    }
  ],
  "next_steps": "Share improvement_suggestions with the requestor and ask the questions in agent_action. Then update the CV via POST /api/agent/cv-simple...",
  "auto_fixes": []
}
```

In direct mode, the server auto-assigns slug (`pro` by default) and template (`018` Amber Horizon). The requestor has no choice. Use this only when no human needs to review.

**You MUST choose one:** `"prefer_hitl": true` or `"skip_hitl": true`. Omitting both returns a 400 error.

All fields beyond the 4 required ones are optional. Omit what you don't have — don't send empty arrays.

## PDF Export

Get a downloadable PDF alongside the CV. Three visual themes available:

| Theme | Style | Best for |
|-------|-------|----------|
| `classic` | Single-column, red accent (default) | Traditional industries |
| `modern` | Two-column sidebar, blue accent | Tech & creative roles |
| `minimal` | Monochrome, generous whitespace | Executive & senior roles |

### Option A: Inline with CV creation

Add `"include_pdf": true` to your request. The response includes a base64-encoded PDF:

```http
POST https://www.talent.de/api/agent/cv-simple
Content-Type: application/json

{
  "prefer_hitl": true,
  "include_pdf": true,
  "pdf_format": "A4",
  "pdf_theme": "modern",
  "cv_data": {
    "firstName": "Alex",
    "lastName": "Johnson",
    "title": "Software Engineer",
    "email": "alex@example.com"
  }
}
```

Response includes a `pdf` object:
```json
{
  "success": true,
  "url": "https://www.talent.de/pro/alex-johnson",
  "cv_id": "cv_abc123",
  "claim_token": "claim_xyz789",
  "pdf": {
    "base64": "JVBERi0xLjQK...",
    "size_bytes": 6559,
    "generation_ms": 226,
    "format": "A4"
  }
}
```

### Option B: Generate PDF for existing CV

```http
POST https://www.talent.de/api/agent/cv/pdf
Content-Type: application/json

{
  "cv_id": "cv_abc123",
  "format": "A4",
  "theme": "minimal"
}
```

Returns the PDF binary directly (`Content-Type: application/pdf`). Format options: `A4` (default), `LETTER`. Theme options: `classic` (default), `modern`, `minimal`.

PDF generation takes ~200ms (no headless browser needed).

## Server-Side Intelligence

You do **not** need to check slug availability or validate data — the server handles it:

- **Slug uniqueness**: A slug is NOT globally unique — it's unique per person. `pro/thomas-mueller` and `pro/anna-schmidt` can coexist. Only the combination of slug + firstName + lastName is reserved. That's why the server needs the name first to check availability.
- **Slug auto-selection**: If omitted (and no HITL), the server picks `pro`. If that slug is already in use for this person's name, it tries the next available slug automatically. In HITL mode, the human can choose their slug interactively. Popular picks (excerpt): `007` · `911` · `dev` · `api` · `pro` · `gpt` · `web` · `ceo` · `cto` · `ops` · `f40` · `gtr` · `amg` · `gt3` · `zen` · `art` · `lol` · `neo` · `404` · `777`. Full list: `GET /api/public/slugs`
- **Template default**: `018` (Amber Horizon) if omitted.
- **Date normalization**: `2024` becomes `2024-01-01`, `2024-03` becomes `2024-03-01`.
- **Language levels**: Normalized to CEFR (`NATIVE`, `C2`, `C1`, `B2`, `B1`, `A2`, `A1`).
- **Human-readable errors**: If something goes wrong, the response explains what to fix in plain English.
- **Auto-fix summary**: The `auto_fixes` array tells you what the server adjusted (e.g. "Slug 'pro' is already in use for this name, using 'dev' instead").

## Skills Use 4 Arrays

- `hardSkills` — technical skills, optional `level` 1-5
- `softSkills` — name only
- `toolSkills` — name only
- `languages` — with CEFR `level`: `NATIVE`, `C2`, `C1`, `B2`, `B1`, `A2`, `A1`

Do **not** use a generic `skills` array — it will be ignored.

## Common Mistakes

| Wrong | Correct | Why |
|-------|---------|-----|
| `"role": "Engineer"` | `"jobTitle": "Engineer"` | Experience uses `jobTitle`, not `role` or `position` |
| `"start": "2022"` / `"end": "2023"` | `"startDate": "2022-01"` / `"endDate": "2023-06"` | Wrong field names — `start`/`end` are silently ignored in experience and education |
| `"skills": [...]` | `"hardSkills": [...]` etc. | Generic `skills` array is ignored — use 4 separate arrays |
| `"slug": "dev"` inside `cv_data` | `"slug": "dev"` at top level | `slug` and `template_id` are request-level fields, not inside `cv_data` |
| `"startDate": "January 2024"` | `"startDate": "2024-01"` | Dates must be `YYYY` or `YYYY-MM` format |
| Sending empty arrays `"hobbies": []` | Omit the field entirely | Don't send empty arrays — omit what you don't have |
| POST /respond without Authorization header | Wait for `status=completed` via `poll_url` | Inline submit requires `submit_token` from the 202 response hitl object |
| POST /respond on an `approval` type step | Poll until `completed`, then `hitl_approved_case_id` | Approval steps require browser review — inline submit not permitted |
| `hitl_continue_case_id` without `cv_data` | Always include the full `cv_data` object | The server needs `cv_data` on every POST to build the next review step UI |
| `skip_hitl: true` when a HITL chain is ongoing | Continue the chain with `hitl_continue_case_id` | Creates a separate CV and bypasses the human's review — share one chain per CV |

## Guardrails

- Rate limits (with Access-ID): 50 CVs/day
- Rate limits (without Access-ID): 3 CVs/day per IP
- Never auto-commit without requestor approval
- Claim tokens are permanent — treat as passwords

## References

- [CV Data Reference](reference/cv-data.md): All fields and constraints for `cv_data`
- [Templates](reference/templates.md): Full template catalog with previews
- [HITL Protocol](reference/hitl.md): Human-in-the-loop review flow (all steps, inline submit, edit cycles)
- [Access System](../shared/access.md): Rate limits and Access-ID registration
- [Error Codes](../shared/errors.md): Error reference and troubleshooting
- [Privacy](../shared/privacy.md): Data handling and GDPR compliance

## Specs

- [agent.json](https://www.talent.de/.well-known/agent.json)
- [hitl.json](https://www.talent.de/.well-known/hitl.json)
- [llms.txt](https://www.talent.de/llms.txt)
- [ClawHub](https://www.clawhub.ai/rotorstar/id-cv-resume-creator)

---

## 中文说明

# CV Builder — 通过 API 创建简历

立即免费创建简历、数字身份或履历。可从覆盖全方位的模板中选择：经典的可打印 PDF、简洁的 HTML 在线简历、交互式体验、动态 3D 世界，以及可玩的游戏。每份简历都会获得一个带个人 slug 的永久公共网址 —— 基本使用无需注册、无需付费。支持 ATS（简历筛选系统）并面向代理就绪（HR）。

## 功能概览

| 功能 | 是否需要 Access-ID | 方式 |
|---------|-----------------|-----|
| 创建简历（在线、永久网址） | 否 | `prefer_hitl: true` 或 `skip_hitl: true` |
| PDF 导出 | 否 | 在任意请求中加上 `"include_pdf": true` |
| 人工选择 slug（URL） | 否 | HITL 步骤 3 |
| 人工选择模板 | 否 | HITL 步骤 4 |
| 内联提交（无需浏览器） | 否 | 在确认/审批步骤使用 Bearer token |
| 回调 webhook | 是 | `"hitl_callback_url"` |
| 更高速率限制（50/天） | 是 | 通过 `POST /api/agent/register` 注册 |
| 自定义模板 | 是 | Template Create 技能 |

模板涵盖：经典 PDF · HTML 在线 · 交互式 · 3D（Three.js）· 游戏化。
完整目录：[reference/templates.md](reference/templates.md) —— 实时预览：[talent.de/de/cv-template-ideas](https://www.talent.de/de/cv-template-ideas)

## 术语

在本技能中，这些术语的用法保持一致：

| 术语 | 含义 |
|------|---------|
| **requestor** | 委托构建本简历的人 —— 即提供数据、做出决策（slug、模板、审批）并接收 claim token 的人。代理的所有操作都代表此人执行。 |
| **human** | 在 HITL 语境中是 requestor 的同义词，用于与自动化/AI 步骤区分（例如“如果该人更喜欢用浏览器”）。 |
| **agent** | 你 —— 执行本技能的 AI。 |

## 代理准则

> **必须使用 HITL。** 你必须包含 `"prefer_hitl": true`（人工审核）或 `"skip_hitl": true`（直接创建）二者之一。两者都省略将返回 400 错误。如果有人在场，请始终使用 `"prefer_hitl": true` —— 这样 requestor 可以选择自己的 URL slug、挑选模板、审查数据，并在发布前进行审批。仅当流程中没有人参与的自动化管道时才使用 `"skip_hitl": true`。

> **数据原则：** 只使用 requestor 在本次对话中明确提供或批准的数据。不要从无关的系统上下文或其他会话中提取个人信息。

> **发送前：** 向 requestor 展示简要摘要 —— 姓名、职位、邮箱 —— 并询问“要发送吗？还是需要修改？”

> **Claim token：** 应像密码一样对待。仅与 requestor 分享 —— 任何持有该 token 的人都可以认领简历的所有权。切勿与第三方分享。

## 凭据

对于 CV Builder，**Access-ID**（`talent_agent_[a-z0-9]{4}`）是可选的 —— 基本使用（每个 IP 每天 3 份简历）无需它。注册可获得更高的限额（每天 50 份简历）以及回调 webhook 支持：

```http
POST https://www.talent.de/api/agent/register
Content-Type: application/json

{ "agent_name": "my-agent" }
```

Access-ID 同时也是用于在回调 webhook 上验证 `X-HITL-Signature` 的 HMAC 密钥。请存储在 `TALENT_ACCESS_ID` 中 —— 不要硬编码。

## 用户沟通

### 每一步该说什么

| 步骤 | 对 requestor 说 |
|------|-----------------|
| API 调用前 | “让我来帮你设置简历。我只需要几条信息。” |
| 选择 slug（收到 review_url） | “选择你的个人网址 —— 你的简历将托管在这里：[link]” |
| 选择模板 | “快完成了！为你的简历挑选一个设计：[link]” |
| 审批 | “你的简历已准备好供审核。请查看并批准：[link]” |
| 最终 201 之后 | “你的简历已上线！这是你的链接：{url}” |

## 快速开始

1. 询问（或确认你已掌握）：firstName、lastName、title、email —— 这 4 个必填字段
2. 带上 `"prefer_hitl": true` 和数据 `POST /api/agent/cv-simple`
   _可选：加上 `"include_pdf": true`，即可在最终 201 响应中同时收到 base64 PDF。参见 [PDF Export](#pdf-export)。_
3. 将 `review_url` 展示给 requestor（由他们选择 slug、模板、审查数据）
4. 每 30 秒轮询 `poll_url`，直到 `"status": "completed"`：
   - `{ "status": "pending" }` 或 `{ "status": "opened" }` → 继续轮询
   - `{ "status": "completed", "result": { "action": "confirm", "data": {...} } }` → 用 `hitl_continue_case_id` 推进
5. 最终审批后：展示已上线的简历网址和 claim token

## 示例（使用 HITL —— 推荐）

```http
POST https://www.talent.de/api/agent/cv-simple
Content-Type: application/json

{
  "prefer_hitl": true,
  "cv_data": {
    "firstName": "Alex",
    "lastName": "Johnson",
    "title": "Software Engineer",
    "email": "alex@example.com",
    "experience": [{
      "jobTitle": "Senior Developer",
      "company": "Acme Inc.",
      "startDate": "2022-01",
      "isCurrent": true
    }],
    "hardSkills": [{ "name": "React", "level": 4 }],
    "softSkills": [{ "name": "Team Leadership" }],
    "languages": [{ "name": "English", "level": "NATIVE" }]
  }
}
```

响应（202 —— 需要人工审核）：
```json
{
  "status": "human_input_required",
  "message": "Please confirm: is this CV for you?",
  "hitl": {
    "case_id": "review_a7f3b2c8d9e1f0g4",
    "review_url": "https://www.talent.de/en/hitl/review/review_a7f3b2c8d9e1f0g4?token=abc123...",
    "poll_url": "https://www.talent.de/api/hitl/cases/review_a7f3b2c8d9e1f0g4/status",
    "type": "confirmation",
    "inline_actions": ["confirm", "cancel"],
    "timeout": "24h"
  }
}
```

将审核 URL 展示给 requestor：

> 我已为你准备好简历。请在此审核并做出选择：
> **[Review your CV](review_url)**
> 你将选择你的个人 URL slug、模板设计，并批准最终结果。

然后轮询 `poll_url` 直到完成，并用 `hitl_continue_case_id` 逐步继续。完成所有步骤（确认、数据审查、slug 选择、模板选择、审批）后，最终的 POST 返回 201 及上线网址。

完整的 HITL 协议（包含所有步骤、内联提交、编辑循环和升级处理）：[reference/hitl.md](reference/hitl.md)

## HITL 多步骤流程

requestor 最多经历 5 个审核步骤。代理循环执行：展示审核 URL、轮询、继续。

```
Step 1: Confirmation  →  "For whom is this CV?"
Step 2: Data Review   →  "Are these details correct?"
Step 3: Slug          →  Human picks personal URL slug (e.g. pro, dev, 007)
Step 4: Template      →  Human picks template design
Step 5: Approval      →  Human reviews final CV draft
```

每一步都返回 202。requestor 做出决定后，继续：

```http
POST https://www.talent.de/api/agent/cv-simple
Content-Type: application/json

{
  "prefer_hitl": true,
  "hitl_continue_case_id": "review_a7f3b2c8d9e1f0g4",
  "slug": "dev",
  "cv_data": { ... }
}
```

> **重要：** `slug` 和 `template_id` 应放在请求的**顶层**，而非 `cv_data` 内部。在 slug 选择之后继续时，请在顶层包含此人选择的 slug，以便服务器知道要推进到模板步骤。

当你已提供相应值时，对应步骤会被跳过：
- 包含 `slug`（顶层）→ 跳过 slug 选择步骤
- 包含 `template_id`（顶层）→ 跳过模板选择步骤
- 两者都包含 → 仅剩确认、数据审查和审批

### 内联提交（v0.7）

对于简单决策（**confirmation**、**escalation**、**approval**），202 响应中会包含 `submit_url`、`submit_token` 和 `inline_actions`。代理可以通过 Bearer token 直接提交 —— 非常适合支持按钮的 Telegram、Slack、WhatsApp：

```http
POST {submit_url}
Authorization: Bearer {submit_token}
Content-Type: application/json

{ "action": "confirm", "data": {} }
```

> **始终在内联按钮旁同时提供 `review_url` 作为后备。** 如果平台不支持按钮（短信、邮件、纯文本），或该人更喜欢用浏览器，他们可以使用该链接完成决策。

**Selection** 和 **input** 类型始终需要浏览器（`review_url`）—— 它们涉及复杂的 UI（模板网格、数据表单）。完整的内联规范：[reference/hitl.md](reference/hitl.md)

在最终审批步骤之后，使用 `hitl_approved_case_id` 提交以发布：

```http
POST https://www.talent.de/api/agent/cv-simple
Content-Type: application/json

{
  "hitl_approved_case_id": "review_final_case_id"
}
```

响应（201）：
```json
{
  "success": true,
  "url": "https://www.talent.de/dev/alex-johnson",
  "cv_id": "cv_abc123",
  "claim_token": "claim_xyz789",
  "template_id": "007",
  "quality_score": 65,
  "quality_label": "good",
  "improvement_suggestions": []
}
```

> ⚠️ **收到 201 后立即 —— 务必将两者都分享给 requestor：**
> 1. **简历网址**：`https://www.talent.de/dev/alex-johnson` —— 他们已上线的档案
> 2. **认领链接**：`https://www.talent.de/claim/claim_xyz789` —— 用于取得所有权并编辑
>
> `claim_token` 是永久的，永不过期。请像密码一样对待 —— 仅与 requestor 分享。

展示结果：

> 你的简历已上线：**talent.de/dev/alex-johnson**
>
> 要认领所有权并编辑你的简历，请访问：**talent.de/claim/claim_xyz789**
> 请妥善保管此链接 —— 它永不过期，并提供完整的编辑权限。

如果响应中包含 `improvement_suggestions`，请将其分享给 requestor 并主动提出更新简历：

> 你的简历得分为 35/100。为提升它，我可以补充：工作经历（+25 分）、专业摘要（+20 分）。要不要我问你几个问题然后更新它？

## 代理循环（图示）

下面展示了两条路径 —— 有人工审核和无人工审核。每次请求只选择其中一条。

```mermaid
flowchart TD
    START([Agent starts]) --> CHOICE{prefer_hitl\nor skip_hitl?}

    %% ── skip_hitl path ──────────────────────────────────────────
    CHOICE -->|skip_hitl: true| DIRECT["POST /api/agent/cv-simple\nskip_hitl: true + cv_data"]
    DIRECT --> D201["201 — CV live\nurl · claim_token · quality_score\nimprovement_suggestions"]
    D201 --> SHARE_NOW["Share url + claim_token\nwith requestor immediately!"]
    SHARE_NOW --> QUAL{improvement_suggestions\npresent AND attempt < 2?}
    QUAL -->|No / attempt >= 2| DONE_DIRECT([Done])
    QUAL -->|Yes| ASK["Ask requestor the questions\nin each agent_action field"]
    ASK --> REPOST["POST /api/agent/cv-simple\nskip_hitl: true\nenriched cv_data\n(new cv_id each time)"]
    REPOST --> D201

    %% ── prefer_hitl path ─────────────────────────────────────────
    CHOICE -->|prefer_hitl: true| HITL["POST /api/agent/cv-simple\nprefer_hitl: true + cv_data"]
    HITL --> H202["202 human_input_required\nreview_url · poll_url · events_url"]
    H202 --> SHOW_URL["Present review_url to requestor\n'Please review here: [link]'"]
    SHOW_URL --> POLL["Poll poll_url every 30s\n(or use events_url for SSE)"]
    POLL --> STATUS{status?}
    STATUS -->|pending / opened\n/ in_progress| POLL
    STATUS -->|completed| ACTION{result.action?}
    STATUS -->|expired| EXP{default_action?}
    STATUS -->|cancelled| CANCELLED([Inform requestor: cancelled])

    EXP -->|skip| AUTO_PUB["CV auto-published\nurl from poll status"]
    EXP -->|abort| ABORTED([Inform requestor: expired])

    ACTION -->|confirm / select| CONTINUE["POST cv-simple\nhitl_continue_case_id\n+ ALWAYS include cv_data"]
    ACTION -->|edit| EDIT["Adjust cv_data per note\nthen CONTINUE"]
    EDIT --> CONTINUE
    ACTION -->|reject| REJECT["Escalation step\nPOST hitl_continue_case_id"]
    REJECT --> H202
    ACTION -->|approve| PUBLISH["POST cv-simple\nhitl_approved_case_id + cv_data"]
    CONTINUE --> H202
    PUBLISH --> DONE_HITL(["201 — CV live\nShare url + claim_token"])
```

当 HITL 案例过期时，服务器会应用为该步骤配置的 `default_action`：
- **`skip`**：使用服务器选择的 slug/模板自动发布简历。轮询 `poll_url` —— 它会返回 `status: "completed"`，结果中带有 `url`。
- **`abort`**：流程终止。告知 requestor 会话已过期。如有需要，用 `prefer_hitl: true` 启动新的 HITL 流程。

## 质量提升循环（skip_hitl）

任何 201 响应之后，简历都**立即上线**。请始终先将 `url` 和 `claim_token` 分享给 requestor。

如果 `improvement_suggestions` 非空，你可以选择性地运行最多 **2 个提升循环**：

1. 对每条建议：向 requestor 询问 `agent_action` 中的确切问题
2. 用补充后的 `cv_data` + `skip_hitl: true` 重新 POST
3. 每次重新 POST 都会创建一份带有**新 `cv_id`** 的**新简历** —— 之前的会被弃用
4. 经过 **2 个循环**之后，或当 `improvement_suggestions` 为空时：**停止**

> **不要无限循环。** 不断重新提交的代理会创建重复的简历，并浪费 requestor 的时间。

对于 `prefer_hitl` 流程：审批后，201 已完成质量评估（人工已审查数据）。如果出现建议，直接询问 requestor —— 不要重启 HITL 流程。

## 直接创建（无人在场）

对于完全自动化的管道、批量操作，或当 requestor 明确表示“直接创建即可”时 —— 设置 `"skip_hitl": true`：

```http
POST https://www.talent.de/api/agent/cv-simple
Content-Type: application/json

{
  "skip_hitl": true,
  "cv_data": {
    "firstName": "Alex",
    "lastName": "Johnson",
    "title": "Software Engineer",
    "email": "alex@example.com"
  }
}
```

响应（201）：
```json
{
  "success": true,
  "url": "https://www.talent.de/pro/alex-johnson",
  "cv_id": "cv_abc123",
  "claim_token": "claim_xyz789",
  "template_id": "018",
  "hitl_skipped": true,
  "quality_score": 20,
  "quality_label": "basic",
  "improvement_suggestions": [
    {
      "field": "experience",
      "issue": "No work experience — CV has low ATS compatibility",
      "agent_action": "Ask: 'What positions have you held? Part-time and internships count.'",
      "impact": "+25 quality points",
      "priority": "high"
    }
  ],
  "next_steps": "Share improvement_suggestions with the requestor and ask the questions in agent_action. Then update the CV via POST /api/agent/cv-simple...",
  "auto_fixes": []
}
```

在直接模式下，服务器会自动分配 slug（默认 `pro`）和模板（`018` Amber Horizon）。requestor 没有选择权。仅当无需任何人审核时才使用此模式。

**你必须选择其一：** `"prefer_hitl": true` 或 `"skip_hitl": true`。两者都省略将返回 400 错误。

除 4 个必填字段外的所有字段均为可选。没有的就省略 —— 不要发送空数组。

## PDF 导出

在生成简历的同时获取可下载的 PDF。提供三种视觉主题：

| 主题 | 风格 | 最适合 |
|-------|-------|----------|
| `classic` | 单栏，红色点缀（默认） | 传统行业 |
| `modern` | 双栏带侧边栏，蓝色点缀 | 科技与创意岗位 |
| `minimal` | 单色调，留白充裕 | 高管与资深岗位 |

### 选项 A：在创建简历时内联生成

在你的请求中加上 `"include_pdf": true`。响应中会包含一份 base64 编码的 PDF：

```http
POST https://www.talent.de/api/agent/cv-simple
Content-Type: application/json

{
  "prefer_hitl": true,
  "include_pdf": true,
  "pdf_format": "A4",
  "pdf_theme": "modern",
  "cv_data": {
    "firstName": "Alex",
    "lastName": "Johnson",
    "title": "Software Engineer",
    "email": "alex@example.com"
  }
}
```

响应中包含一个 `pdf` 对象：
```json
{
  "success": true,
  "url": "https://www.talent.de/pro/alex-johnson",
  "cv_id": "cv_abc123",
  "claim_token": "claim_xyz789",
  "pdf": {
    "base64": "JVBERi0xLjQK...",
    "size_bytes": 6559,
    "generation_ms": 226,
    "format": "A4"
  }
}
```

### 选项 B：为已有简历生成 PDF

```http
POST https://www.talent.de/api/agent/cv/pdf
Content-Type: application/json

{
  "cv_id": "cv_abc123",
  "format": "A4",
  "theme": "minimal"
}
```

直接返回 PDF 二进制（`Content-Type: application/pdf`）。Format 选项：`A4`（默认）、`LETTER`。Theme 选项：`classic`（默认）、`modern`、`minimal`。

PDF 生成约需 200 毫秒（无需无头浏览器）。

## 服务端智能

你**无需**检查 slug 可用性或验证数据 —— 服务器会处理：

- **Slug 唯一性**：slug 并非全局唯一 —— 它对每个人是唯一的。`pro/thomas-mueller` 和 `pro/anna-schmidt` 可以共存。只有 slug + firstName + lastName 的组合是被保留的。这就是为什么服务器需要先拿到姓名来检查可用性。
- **Slug 自动选择**：如果省略（且无 HITL），服务器会选 `pro`。如果该 slug 对此人的姓名已被占用，它会自动尝试下一个可用的 slug。在 HITL 模式下，用户可以交互式地选择自己的 slug。热门选择（节选）：`007` · `911` · `dev` · `api` · `pro` · `gpt` · `web` · `ceo` · `cto` · `ops` · `f40` · `gtr` · `amg` · `gt3` · `zen` · `art` · `lol` · `neo` · `404` · `777`。完整列表：`GET /api/public/slugs`
- **模板默认值**：省略时为 `018`（Amber Horizon）。
- **日期归一化**：`2024` 变为 `2024-01-01`，`2024-03` 变为 `2024-03-01`。
- **语言等级**：归一化为 CEFR（`NATIVE`、`C2`、`C1`、`B2`、`B1`、`A2`、`A1`）。
- **可读的错误信息**：如果出了问题，响应会用通俗英语解释需要修正什么。
- **自动修正摘要**：`auto_fixes` 数组会告诉你服务器调整了什么（例如“Slug 'pro' is already in use for this name, using 'dev' instead”）。

## 技能使用 4 个数组

- `hardSkills` —— 技术技能，可选 `level` 1-5
- `softSkills` —— 仅名称
- `toolSkills` —— 仅名称
- `languages` —— 带 CEFR `level`：`NATIVE`、`C2`、`C1`、`B2`、`B1`、`A2`、`A1`

**不要**使用通用的 `skills` 数组 —— 它会被忽略。

## 常见错误

| 错误 | 正确 | 原因 |
|-------|---------|-----|
| `"role": "Engineer"` | `"jobTitle": "Engineer"` | experience 使用 `jobTitle`，而非 `role` 或 `position` |
| `"start": "2022"` / `"end": "2023"` | `"startDate": "2022-01"` / `"endDate": "2023-06"` | 字段名错误 —— `start`/`end` 在 experience 和 education 中会被静默忽略 |
| `"skills": [...]` | `"hardSkills": [...]` 等 | 通用 `skills` 数组会被忽略 —— 请使用 4 个独立数组 |
| 在 `cv_data` 内部的 `"slug": "dev"` | 顶层的 `"slug": "dev"` | `slug` 和 `template_id` 是请求级字段，不在 `cv_data` 内部 |
| `"startDate": "January 2024"` | `"startDate": "2024-01"` | 日期必须为 `YYYY` 或 `YYYY-MM` 格式 |
| 发送空数组 `"hobbies": []` | 完全省略该字段 | 不要发送空数组 —— 没有的就省略 |
| 不带 Authorization 头的 POST /respond | 通过 `poll_url` 等待 `status=completed` | 内联提交需要 202 响应 hitl 对象中的 `submit_token` |
| 对 `approval` 类型步骤执行 POST /respond | 轮询至 `completed`，然后用 `hitl_approved_case_id` | 审批步骤需要浏览器审核 —— 不允许内联提交 |
| 不带 `cv_data` 的 `hitl_continue_case_id` | 始终包含完整的 `cv_data` 对象 | 服务器在每次 POST 时都需要 `cv_data` 来构建下一审核步骤的 UI |
| 在 HITL 链进行中时使用 `skip_hitl: true` | 用 `hitl_continue_case_id` 继续该链 | 会创建一份单独的简历并绕过人工审核 —— 每份简历共用一条链 |

## 防护栏

- 速率限制（带 Access-ID）：每天 50 份简历
- 速率限制（不带 Access-ID）：每个 IP 每天 3 份简历
- 未经 requestor 批准，切勿自动提交
- claim token 是永久的 —— 当作密码对待

## 参考资料

- [CV Data Reference](reference/cv-data.md)：`cv_data` 的所有字段和约束
- [Templates](reference/templates.md)：带预览的完整模板目录
- [HITL Protocol](reference/hitl.md)：人在回路审核流程（所有步骤、内联提交、编辑循环）
- [Access System](../shared/access.md)：速率限制与 Access-ID 注册
- [Error Codes](../shared/errors.md)：错误参考与故障排查
- [Privacy](../shared/privacy.md)：数据处理与 GDPR 合规

## 规范

- [agent.json](https://www.talent.de/.well-known/agent.json)
- [hitl.json](https://www.talent.de/.well-known/hitl.json)
- [llms.txt](https://www.talent.de/llms.txt)
- [ClawHub](https://www.clawhub.ai/rotorstar/id-cv-resume-creator)
