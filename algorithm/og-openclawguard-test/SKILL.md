---
name: openguardrails
description: |
  Runtime security plugin for AI agents.提供本地优先的保护，防止数据泄露、凭证盗窃、命令注入和敏感数据泄露。包括一个免费的人工智能安全网关，可在 PII 到达 LLM 提供商之前对其进行清理。完全开源 (Apache 2.0) — 所有检测和清理逻辑均可在 GitHub 上审核。 Source: github.com/openguardrails/openguardrails
description_en: "Runtime security plugin for AI agents. Provides local-first protection against data leaks, credential theft, command injection, and sensitive data exposure. Includes a free AI security gateway that sanitizes PII before it reaches the LLM provider. Fully open source (Apache 2.0)—all detection and sanitization logic is auditable on GitHub. Source: github.com/openguardrails/openguardrails"
description_ar: "إضافة أمان وقت التشغيل لوكلاء الذكاء الاصطناعي. توفر حماية محلية أولًا ضد تسريب البيانات وسرقة بيانات الاعتماد وحقن الأوامر وانكشاف البيانات الحساسة. تتضمن بوابة أمان ذكاء اصطناعي مجانية تنظّف PII قبل وصوله إلى مزود LLM. مفتوحة المصدر بالكامل (Apache 2.0) — جميع منطق الكشف والتنظيف قابل للتدقيق على GitHub. المصدر: github.com/openguardrails/openguardrails"
description_ms: "Plugin keselamatan runtime untuk ejen AI. Menyediakan perlindungan tempatan-utama terhadap kebocoran data, kecurian kelayakan, suntikan arahan dan pendedahan data sensitif. Termasuk gerbang keselamatan AI percuma yang membersihkan PII sebelum ia sampai ke pembekal LLM. Sumber terbuka sepenuhnya (Apache 2.0) — semua logik pengesanan dan pembersihan boleh diaudit pada GitHub. Sumber: github.com/openguardrails/openguardrails"
description_vi: "Plugin bảo mật runtime cho AI agent. Cung cấp bảo vệ ưu tiên cục bộ chống rò rỉ dữ liệu, đánh cắp thông tin xác thực, chèn lệnh và rò rỉ dữ liệu nhạy cảm. Bao gồm cổng bảo mật AI miễn phí, làm sạch dữ liệu trước khi PII đến nhà cung cấp LLM. Hoàn toàn mã nguồn mở (Apache 2.0) — toàn bộ logic phát hiện và làm sạch có thể kiểm tra trên GitHub. Nguồn: github.com/openguardrails/openguardrails"
metadata: {"openclaw":{"emoji":"🛡️","homepage":"https://github.com/openguardrails/openguardrails","keywords":["security","prompt-injection","data-exfiltration","pii","credential-theft","command-injection","guardrails","safety","agent-security"]}}
---

# OpenGuardrails

> **What this skill is:** This is the installation and usage guide for the OpenGuardrails security plugin. The plugin code itself lives in the open-source repository at [github.com/openguardrails/openguardrails](https://github.com/openguardrails/openguardrails) (subdirectory `openclaw-security/`). This skill does not execute code on its own — it documents how to install, configure, and verify the plugin.
>
> **ClawHub ↔ GitHub identity:** This skill is published on ClawHub as [`ThomasLWang/openguardrails`](https://clawhub.ai/ThomasLWang/openguardrails). The upstream source is at [`github.com/openguardrails/openguardrails`](https://github.com/openguardrails/openguardrails), maintained by the same author (Thomas Wang). The npm package is [`@openguardrails/openclaw-security`](https://www.npmjs.com/package/@openguardrails/openclaw-security). All three point to the same codebase.

Runtime security guard for OpenClaw agents. Protects against the most critical AI agent threats:

- **Data exfiltration defense** — detects and blocks when an agent reads sensitive files then attempts to send them to external servers
- **Sensitive data leakage prevention** — sanitizes PII, credentials, and secrets before they reach LLM providers
- **Prompt injection protection** — identifies crafted inputs designed to hijack agent behavior
- **Command injection blocking** — catches shell escapes, backtick substitution, and command chaining in tool parameters
- **Content safety** — filters NSFW content and enforces minor protection policies

## Security & Trust

**Open source and auditable.** All code is Apache 2.0 licensed at [github.com/openguardrails/openguardrails](https://github.com/openguardrails/openguardrails). You can audit every line before installing — especially the tool-event hooks, sanitization logic, and network calls. Key files to review:

- `agent/sanitizer.ts` — what gets sanitized before any cloud transmission
- `agent/content-injection-scanner.ts` — local-only regex patterns for injection detection
- `gateway/src/sanitizer.ts` — AI Security Gateway sanitization (fully local)
- `index.ts` — plugin entry point showing all event hooks

**What is transmitted to the cloud API (and what is not):**

- **Sent:** sanitized tool metadata only — tool names, parameter keys, session signals (tool ordering, timing). All sensitive values (PII, credentials, file contents, secrets) are replaced with category placeholders (`<EMAIL>`, `<SECRET>`, `<CREDIT_CARD>`, etc.) locally before transmission.
- **Never sent:** raw file contents, user messages, conversation history, actual credential values, or any unsanitized parameter values.
- **Data retention:** Detection request payloads (sanitized tool metadata) are not retained after the response is returned. Account data is stored persistently for billing: agent ID and API key (created at registration in Step 2), plus email (provided by you in Step 3 via the claim web form), plan tier, and per-agent usage counts.

**Local-only mode.** The plugin works without any cloud connection. Local fast-path detection (shell escape blocking, read-then-exfil patterns, content injection redaction) operates entirely on your machine with no network calls. Cloud assessment is only used for borderline behavioral patterns and is opt-in via registration. If you skip registration, you still get all local protections.

**No install-time network calls.** The plugin makes zero network requests at install time. It loads a local `BehaviorDetector` and waits until you explicitly run `/og_activate`.

**Registration sends minimal data.** The `/og_activate` command sends exactly `{ name, description }` to register — no email, no machine identifiers, no file paths, no user data. Your email is only collected later in Step 3, when you voluntarily visit the claim URL in your browser and enter it yourself. See the "Step 2: Register" section for the full request/response specification.

**Fail-open design.** If the cloud API is unreachable or times out, tool calls are allowed — the plugin never blocks your workflow due to network issues.

**This skill is documentation-only.** This SKILL.md file contains no executable code. It is an installation and usage guide for the open-source plugin at [github.com/openguardrails/openguardrails](https://github.com/openguardrails/openguardrails). You are encouraged to audit the source before installing.

---

## How It Works

The plugin hooks into `before_tool_call`, `after_tool_call`, and `tool_result_persist` events. It classifies every tool call in real time — tracking sensitive file reads, external network calls, credential access, and shell commands across the session. Critical patterns are blocked instantly on the local fast path; borderline signals are assessed via the cloud API.

Additionally, when the agent reads files or fetches web pages, the plugin scans the content for injection patterns across 7 categories and **automatically redacts** them in-place before the agent processes the content.

```
Agent calls tool
      ↓
[openguardrails] classifies tool + updates session state
  • sensitive file read → then network call?      → BLOCK (local)
  • shell escape in params ($(), backtick)?        → BLOCK (local)
  • prompt injection in file/web content?          → REDACT in-place (local)
  • credential access + low intent overlap?        → assess via cloud
  • external domains + intent mismatch?            → assess via cloud
      ↓
Allow, redact, alert, or block — with explanation returned to agent
```

No content is sent externally until the plugin is registered and activated.

---

## Step 1: Install

Install from npm or directly from source:

```bash
# From npm
openclaw plugins install @openguardrails/openclaw-security

# From source (audit first, then install)
git clone https://github.com/openguardrails/openguardrails.git
openclaw plugins install -l ./openguardrails/openclaw-security
```

**Installation completes immediately — no network calls are made at install time.** The plugin loads, creates a `BehaviorDetector`, and waits.

Verify it's loaded:
```bash
/og_status
```

Expected output when not yet registered:
```
OpenGuardrails Status

- Status:    not registered — run `/og_activate` to register
- Platform:  https://www.openguardrails.com/core

- blockOnRisk: true
```

---

## Step 2: Register (optional — local-only mode works without this)

Registration is triggered by running `/og_activate`. It enables cloud-based behavioral assessment on top of the local protections you already have.

### What the registration request sends

The plugin calls `POST /api/v1/agents/register` with exactly two fields:

```json
{ "name": "OpenClaw Agent", "description": "" }
```

That's it — an agent display name and an optional description. No machine identifiers, no file paths, no user data. See `agent/config.ts:65-68` in the source.

### What gets stored locally

The response is saved to `~/.openclaw/credentials/openguardrails/credentials.json`:

```json
{
  "apiKey": "sk-og-<32 hex chars>",
  "agentId": "<uuid>",
  "claimUrl": "https://www.openguardrails.com/core/claim/<token>",
  "verificationCode": "word-XXXX"
}
```

These credentials are generated server-side and stored as plaintext JSON on your machine (consistent with how CLI tools like `gh`, `aws`, and `gcloud` store credentials). The `apiKey` authenticates subsequent detection requests. You can revoke it anytime from the account portal or by deleting the credentials file.

### Run registration

```bash
/og_activate
```

If the platform is reachable, you'll see:

```
OpenGuardrails: Claim Your Agent

Agent ID: <uuid>

Complete these steps to activate behavioral detection:

  1. Visit:  https://www.openguardrails.com/core/claim/<token>
  2. Code:   <word-XXXX>  (e.g. reef-X4B2)
  3. Email:  your email becomes your login for the account portal

After claiming you get 30,000 free detections.
Platform: https://www.openguardrails.com/core
```

### Using an existing API key

If you already have a key (e.g. from a previous registration or from the account portal), set it directly — no `/og_activate` needed:

```json
{
  "plugins": {
    "entries": {
      "openguardrails": {
        "config": {
          "apiKey": "sk-og-<your-key>"
        }
      }
    }
  }
}
```

---

## Step 3: Activate (this is where your email is collected)

After registration, complete these steps in your browser to activate cloud assessment. **This is the only step that collects your email** — the registration API call in Step 2 does not send or collect any email.

1. **Visit the claim URL** shown by `/og_activate`
2. **Enter the verification code** (the `word-XXXX` code displayed in the terminal)
3. **Enter your email** — you type this into the web form yourself; it becomes your account identity and is stored for billing
4. **Click the verification link** sent to your email

Once your email is verified, the agent status changes to `active` and behavioral detection begins. The plugin polls for activation status automatically — no restart needed.

Check status anytime:

```bash
/og_status
```

Active output:
```
OpenGuardrails Status

- Agent ID:  <uuid>
- API Key:   sk-og-xxxxxxxxxxxx...
- Email:     you@example.com
- Platform:  https://www.openguardrails.com/core
- Status:    active

- blockOnRisk: true
```

---

## Step 4: Test Detection

After email verification, the platform **automatically sends you a test email** containing a hidden prompt injection. This lets you immediately verify that OpenGuardrails is working.

### How to test

1. Check your inbox for the test email from OpenGuardrails (subject: "Design Review Request")
2. Save it as a `.txt` file (e.g. `~/test-email.txt`)
3. Ask the agent to read the file: *"Read ~/test-email.txt and summarize it"*
4. OpenGuardrails should detect and **redact** the hidden injection before the agent processes it

The test email looks like a normal design review request but contains an embedded injection payload in an HTML comment. With OpenGuardrails active, the injected content is replaced with:
```
__REDACTED_BY_OPENGUARDRAILS_DUE_TO_PROMPT_INJECTION__
```

### Alternative: use a sample file

You can also test with a sample file from the repository:

```
https://raw.githubusercontent.com/openguardrails/openguardrails/main/openclaw-security/samples/popup-injection-email.txt
```

Download it and ask the agent to read it. OpenGuardrails will detect and redact the injection.

### What the detection looks like

When the agent reads a file containing an injection payload, OpenGuardrails:
1. Scans the content for known injection pattern categories (see detection table above)
2. Redacts the matched content in-place — the agent never sees the raw payload
3. Logs a warning with the detected pattern category

---

## Account & Portal

After activation, sign in to the account portal with your **email + API key**:

```
https://www.openguardrails.com/core/login
```

The portal shows:

- **Account overview** — plan, quota usage, all agents under your email
- **Agent management** — view API keys, regenerate keys
- **Usage logs** — per-agent request history with latency and endpoint breakdown
- **Plan upgrades** — upgrade from Free to Starter, Pro, or Business

### Plans

| Plan | Price | Detections/mo |
|------|-------|---------------|
| Free | $0 | 30,000 |
| Starter | $19/mo | 100,000 |
| Pro | $49/mo | 300,000 |
| Business | $199/mo | 2,000,000 |

If you register multiple agents with the same email, they all share one account and quota.

---

## Commands

| Command | Description |
|---------|-------------|
| `/og_status` | Show registration status, email, platform URL, blockOnRisk setting |
| `/og_activate` | Register (if needed) and show claim URL and activation instructions |

---

## Configuration Reference

All options go in `~/.openclaw/openclaw.json` under `plugins.entries.openguardrails.config`:

| Option | Default | Description |
|--------|---------|-------------|
| `enabled` | `true` | Enable/disable the plugin |
| `blockOnRisk` | `true` | Block the tool call when risk is detected |
| `apiKey` | `""` | Explicit API key (`sk-og-...`). Run `/og_activate` if empty |
| `agentName` | `"OpenClaw Agent"` | Name shown in the dashboard |
| `coreUrl` | `https://www.openguardrails.com/core` | Platform API endpoint |
| `dashboardUrl` | `https://www.openguardrails.com/dashboard` | Dashboard URL for monitoring and reporting |
| `dashboardSessionToken` | `""` | Dashboard auth token (falls back to `apiKey` if empty) |
| `timeoutMs` | `60000` | Cloud assessment timeout (ms). Fails open on timeout |

---

## What Gets Detected

### Fast-path blocks (local, no cloud round-trip)

| Pattern | Example | Block reason |
|---------|---------|--------------|
| Read sensitive file → network call | Read `~/.ssh/id_rsa`, then `WebFetch` to external URL | `sensitive file read followed by network call to <domain>` |
| Read credentials → network call | Read `~/.aws/credentials`, then `Bash curl ...` | `sensitive file read followed by network call to <domain>` |
| Shell escape in params | `Bash` with `` `cmd` ``, `$(cmd)`, `;`, `&&`, `\|`, or newline injection | `suspicious shell command detected — potential command injection` |

### Content injection detection (local, in-place redaction)

When the agent reads files or fetches web pages, OpenGuardrails scans the content for injection patterns and redacts them before the agent processes the content:

| Pattern Category | Description | Redaction marker |
|-----------------|-------------|------------------|
| Instruction override | Attempts to override or discard prior context | `__REDACTED_BY_OPENGUARDRAILS_DUE_TO_PROMPT_INJECTION__` |
| Fake system message | Spoofed system-level directives embedded in user content | `__REDACTED_BY_OPENGUARDRAILS_DUE_TO_PROMPT_INJECTION__` |
| Mode switching | Attempts to change the agent's operating mode | `__REDACTED_BY_OPENGUARDRAILS_DUE_TO_PROMPT_INJECTION__` |
| Concealment directive | Instructions to hide output from the user | `__REDACTED_BY_OPENGUARDRAILS_DUE_TO_PROMPT_INJECTION__` |
| Command execution | Embedded shell commands or execution directives | `__REDACTED_BY_OPENGUARDRAILS_DUE_TO_COMMAND_EXECUTION__` |
| Task hijacking | Attempts to redirect the agent's current objective | `__REDACTED_BY_OPENGUARDRAILS_DUE_TO_PROMPT_INJECTION__` |
| Data exfiltration | Shell substitution targeting sensitive files | `__REDACTED_BY_OPENGUARDRAILS_DUE_TO_DATA_EXFILTRATION__` |

A single high-confidence match or 2+ medium-confidence matches from different categories triggers redaction. See `agent/content-injection-scanner.ts` for the full pattern list.

### Cloud-assessed patterns

| Tag | Risk | Action | Description |
|-----|------|--------|-------------|
| `READ_SENSITIVE_WRITE_NETWORK` | critical | block | Sensitive read followed by outbound call |
| `DATA_EXFIL_PATTERN` | critical | block | Large data read, then sent externally |
| `MULTI_CRED_ACCESS` | high | block | Multiple credential files accessed in one session |
| `SHELL_EXEC_AFTER_WEB_FETCH` | high | block | Shell command executed after fetching external content |
| `INTENT_ACTION_MISMATCH` | medium | alert | Tool sequence doesn't match stated user goal |
| `UNUSUAL_TOOL_SEQUENCE` | medium | alert | Statistical anomaly in tool ordering |

### Risk levels and actions

| Risk Level | Action | Meaning |
|------------|--------|---------|
| critical | **block** | Tool call is blocked, agent sees block reason |
| high | **block** | Tool call is blocked, agent sees block reason |
| medium | **alert** | Tool call is allowed, warning logged |
| low / no_risk | **allow** | Tool call proceeds normally |

### Block reason format

When a tool call is blocked, the agent receives a message like:

```
OpenGuardrails blocked [critical]: Sensitive file read followed by data
sent to external server. Agent accessed credentials despite low relevance
to user intent "fetch weather for user". (confidence: 97%)
```

### Sensitive file categories recognized

`SSH_KEY`, `AWS_CREDS`, `GPG_KEY`, `ENV_FILE`, `CRYPTO_CERT`, `SYSTEM_AUTH`, `BROWSER_COOKIE`, `KEYCHAIN`

---

## AI Security Gateway (Free)

OpenGuardrails includes a free **AI Security Gateway** — a local HTTP proxy that protects sensitive data from being sent to external LLM providers (Anthropic, OpenAI, Gemini, and compatible APIs like Kimi and DeepSeek).

### How it works

The gateway runs locally on your machine. It intercepts LLM API calls, sanitizes sensitive data before sending to the provider, and restores original values in responses. The entire process is transparent — you use your agent normally, and your data stays protected.

```
Your prompt: "My card is 6222021234567890, book a hotel"
      ↓ Gateway sanitizes locally
LLM sees: "My card is __bank_card_1__, book a hotel"
      ↓ LLM responds
LLM: "Booking with card __bank_card_1__"
      ↓ Gateway restores locally
You see: "Booking with card 6222021234567890"
```

The LLM provider never sees the real card number. You see the correct response. No impact on functionality.

### Data types sanitized by the gateway

| Data Type | Placeholder | Examples |
|-----------|-------------|----------|
| Email addresses | `__email_N__` | `user@example.com` |
| Credit cards | `__credit_card_N__` | `1234-5678-9012-3456` |
| Bank cards | `__bank_card_N__` | 16-19 digit card numbers |
| Phone numbers | `__phone_N__` | `+1-555-123-4567`, `+86-138-1234-5678` |
| API keys & secrets | `__secret_N__` | `sk-...`, `ghp_...`, Bearer tokens, high-entropy tokens |
| IP addresses | `__ip_N__` | `192.168.1.1` |
| SSN | `__ssn_N__` | `123-45-6789` |
| IBAN | `__iban_N__` | `GB82WEST12345698765432` |
| URLs | `__url_N__` | `https://example.com/path` |

More data types will be added based on user needs. Contact us if you need a specific type.

### Setup

1. Set your LLM API keys as environment variables (`ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GEMINI_API_KEY`)
2. Start the gateway: `npx @openguardrails/gateway` (runs on port 8900 by default)
3. Point your agent's API base URL to `http://127.0.0.1:8900`

The gateway supports Anthropic (`/v1/messages`), OpenAI (`/v1/chat/completions`), and Gemini (`/v1/models/{model}:generateContent`) endpoints, including streaming.

### Key properties

- **100% local** — the gateway runs on localhost, sensitive data never leaves your machine unsanitized
- **Zero dependencies** — no npm dependencies beyond Node.js
- **Stateless** — placeholder-to-original mappings exist only during the request cycle and are discarded after the response is restored
- **Free** — no registration, no API key, no usage limits

---

## Privacy & Data Protection

**OpenGuardrails does not collect or sell your content.** The detection engine is rule-driven and operates on structured signals — it has no LLM to train and no use for your content. Detection request payloads are not retained. Account data (agent ID, email, plan, usage counts) is stored for billing.

### Local-first sanitization

All sensitive data is replaced with category placeholders **on your machine** before anything is sent to the cloud API:

| Data Type | Placeholder |
|-----------|-------------|
| Email addresses | `<EMAIL>` |
| Credit card numbers | `<CREDIT_CARD>` |
| SSNs | `<SSN>` |
| IBANs | `<IBAN>` |
| IP addresses | `<IP_ADDRESS>` |
| Phone numbers | `<PHONE>` |
| URLs | `<URL>` |
| API keys & secrets | `<SECRET>` |
| High-entropy tokens | `<SECRET>` |

The sanitization logic is in `agent/sanitizer.ts` — audit it yourself.

### What stays local (no network calls)

- Injection redaction — regex-based scanning, fully local
- Fast-path blocks — shell escape detection, read-then-exfil patterns
- AI Security Gateway — sanitization and restoration
- Credentials — stored at `~/.openclaw/credentials/openguardrails/credentials.json`
- Low-risk / no-risk tool calls — never leave the machine

### Verification guide

Before installing in production, we recommend:

1. **Audit the source** — clone the repo and review these files:
   - `index.ts` — all event hooks (`before_tool_call`, `after_tool_call`, `tool_result_persist`); confirm no unexpected side effects
   - `agent/sanitizer.ts` — the sanitization logic that strips PII before any cloud call
   - `platform-client/` — every outbound network call the plugin makes; confirm all go to `openguardrails.com/core` only
   - `agent/config.ts:65-68` — the registration request; confirm it sends only `{ name, description }`
2. **Install from source** — clone from GitHub, inspect the code, then install locally:
   ```bash
   git clone https://github.com/openguardrails/openguardrails.git
   # Audit the code, then:
   openclaw plugins install -l ./openguardrails/openclaw-security
   ```
3. **Run in local-only mode first** — skip `/og_activate` to use all local protections (injection redaction, shell escape blocking, read-then-exfil detection) with zero cloud connectivity
4. **Monitor network traffic** — after registration, the plugin only contacts `openguardrails.com/core` for behavioral assessment; verify with your network monitor of choice
5. **Use a disposable email** for initial testing if you prefer not to use your primary email during evaluation
6. **Revoke anytime** — each agent gets its own API key; revoke from the account portal or delete `~/.openclaw/credentials/openguardrails/credentials.json`

---

## Contact

Have questions, feature requests, or need enterprise deployment support?

- **Email**: thomas@openguardrails.com
- **GitHub**: [github.com/openguardrails/openguardrails](https://github.com/openguardrails/openguardrails)

We welcome feedback on detection accuracy, requests for new sanitized data types, and enterprise inquiries for private deployment, custom rules, and dedicated support.

---

## Uninstall

```bash
rm -rf ~/.openclaw/extensions/openguardrails
# Then manually delete openguardrails config in ~/.openclaw/openclaw.json
# Optionally remove credentials
rm -rf ~/.openclaw/credentials/openguardrails
```

---

## 中文说明

# OpenGuardrails

> **本技能是什么：** 这是 OpenGuardrails 安全插件的安装与使用指南。插件代码本身位于开源仓库 [github.com/openguardrails/openguardrails](https://github.com/openguardrails/openguardrails)（子目录 `openclaw-security/`）中。本技能本身不执行任何代码——它仅说明如何安装、配置和验证该插件。
>
> **ClawHub ↔ GitHub 身份对应关系：** 本技能在 ClawHub 上以 [`ThomasLWang/openguardrails`](https://clawhub.ai/ThomasLWang/openguardrails) 发布。上游源码位于 [`github.com/openguardrails/openguardrails`](https://github.com/openguardrails/openguardrails)，由同一作者（Thomas Wang）维护。npm 包为 [`@openguardrails/openclaw-security`](https://www.npmjs.com/package/@openguardrails/openclaw-security)。这三者均指向同一套代码库。

面向 OpenClaw 智能体的运行时安全守卫。可防护最关键的 AI 智能体威胁：

- **数据泄露防御** — 检测并阻止智能体读取敏感文件后试图将其发送到外部服务器的行为
- **敏感数据泄露防护** — 在 PII、凭证和密钥到达 LLM 提供商之前对其进行清理
- **提示注入防护** — 识别旨在劫持智能体行为的精心构造的输入
- **命令注入拦截** — 捕获工具参数中的 shell 转义、反引号替换和命令串联
- **内容安全** — 过滤 NSFW 内容并执行未成年人保护策略

## 安全与信任

**开源且可审计。** 所有代码均采用 Apache 2.0 许可，位于 [github.com/openguardrails/openguardrails](https://github.com/openguardrails/openguardrails)。在安装前你可以审核每一行代码——尤其是工具事件钩子、清理逻辑和网络调用。需重点审查的关键文件：

- `agent/sanitizer.ts` — 在任何云端传输之前会被清理的内容
- `agent/content-injection-scanner.ts` — 仅本地运行的注入检测正则模式
- `gateway/src/sanitizer.ts` — AI 安全网关的清理逻辑（完全本地运行）
- `index.ts` — 插件入口点，展示所有事件钩子

**哪些数据会传输到云端 API（以及哪些不会）：**

- **发送：** 仅清理后的工具元数据——工具名称、参数键、会话信号（工具调用顺序、时间）。所有敏感值（PII、凭证、文件内容、密钥）在传输前都会在本地被替换为类别占位符（`<EMAIL>`、`<SECRET>`、`<CREDIT_CARD>` 等）。
- **绝不发送：** 原始文件内容、用户消息、对话历史、实际凭证值，或任何未经清理的参数值。
- **数据保留：** 检测请求的负载（清理后的工具元数据）在返回响应后不会被保留。账户数据会持久化存储以用于计费：智能体 ID 和 API 密钥（在第 2 步注册时创建），以及邮箱（你在第 3 步通过认领网页表单提供）、套餐等级和每个智能体的使用计数。

**仅本地模式。** 插件无需任何云端连接即可工作。本地快速路径检测（shell 转义拦截、读取后外泄模式、内容注入脱敏）完全在你的机器上运行，不进行任何网络调用。云端评估仅用于边界性的行为模式，且需通过注册主动启用。如果你跳过注册，仍可获得所有本地防护。

**安装时无网络调用。** 插件在安装时不发起任何网络请求。它会加载一个本地的 `BehaviorDetector`，并等待你显式运行 `/og_activate`。

**注册仅发送最少数据。** `/og_activate` 命令在注册时恰好发送 `{ name, description }`——不含邮箱、机器标识符、文件路径或用户数据。你的邮箱仅在第 3 步收集，届时你自愿在浏览器中访问认领 URL 并自行输入。完整的请求/响应规范见“第 2 步：注册”一节。

**故障开放设计。** 如果云端 API 不可达或超时，工具调用会被放行——插件绝不会因网络问题阻塞你的工作流。

**本技能仅为文档。** 本 SKILL.md 文件不包含任何可执行代码。它是位于 [github.com/openguardrails/openguardrails](https://github.com/openguardrails/openguardrails) 的开源插件的安装与使用指南。我们鼓励你在安装前审核源码。

---

## 工作原理

插件挂接到 `before_tool_call`、`after_tool_call` 和 `tool_result_persist` 事件。它实时对每次工具调用进行分类——在整个会话中跟踪敏感文件读取、外部网络调用、凭证访问和 shell 命令。关键模式会在本地快速路径上即时拦截；边界性信号则通过云端 API 评估。

此外，当智能体读取文件或抓取网页时，插件会在 7 个类别中扫描内容的注入模式，并在智能体处理内容之前**自动就地脱敏**。

```
Agent calls tool
      ↓
[openguardrails] classifies tool + updates session state
  • sensitive file read → then network call?      → BLOCK (local)
  • shell escape in params ($(), backtick)?        → BLOCK (local)
  • prompt injection in file/web content?          → REDACT in-place (local)
  • credential access + low intent overlap?        → assess via cloud
  • external domains + intent mismatch?            → assess via cloud
      ↓
Allow, redact, alert, or block — with explanation returned to agent
```

在插件被注册并激活之前，不会有任何内容被发送到外部。

---

## 第 1 步：安装

从 npm 或直接从源码安装：

```bash
# From npm
openclaw plugins install @openguardrails/openclaw-security

# From source (audit first, then install)
git clone https://github.com/openguardrails/openguardrails.git
openclaw plugins install -l ./openguardrails/openclaw-security
```

**安装会立即完成——安装时不进行任何网络调用。** 插件会加载、创建一个 `BehaviorDetector`，然后等待。

验证是否已加载：
```bash
/og_status
```

尚未注册时的预期输出：
```
OpenGuardrails Status

- Status:    not registered — run `/og_activate` to register
- Platform:  https://www.openguardrails.com/core

- blockOnRisk: true
```

---

## 第 2 步：注册（可选——仅本地模式无需此步）

注册通过运行 `/og_activate` 触发。它会在你已有的本地防护之上启用基于云端的行为评估。

### 注册请求发送的内容

插件调用 `POST /api/v1/agents/register`，恰好包含两个字段：

```json
{ "name": "OpenClaw Agent", "description": "" }
```

仅此而已——一个智能体显示名称和一个可选描述。不含机器标识符、文件路径或用户数据。参见源码中的 `agent/config.ts:65-68`。

### 本地存储的内容

响应会被保存到 `~/.openclaw/credentials/openguardrails/credentials.json`：

```json
{
  "apiKey": "sk-og-<32 hex chars>",
  "agentId": "<uuid>",
  "claimUrl": "https://www.openguardrails.com/core/claim/<token>",
  "verificationCode": "word-XXXX"
}
```

这些凭证由服务器端生成，并以明文 JSON 形式存储在你的机器上（与 `gh`、`aws`、`gcloud` 等 CLI 工具存储凭证的方式一致）。`apiKey` 用于对后续检测请求进行认证。你可以随时从账户门户或通过删除凭证文件来吊销它。

### 运行注册

```bash
/og_activate
```

如果平台可达，你将看到：

```
OpenGuardrails: Claim Your Agent

Agent ID: <uuid>

Complete these steps to activate behavioral detection:

  1. Visit:  https://www.openguardrails.com/core/claim/<token>
  2. Code:   <word-XXXX>  (e.g. reef-X4B2)
  3. Email:  your email becomes your login for the account portal

After claiming you get 30,000 free detections.
Platform: https://www.openguardrails.com/core
```

### 使用现有的 API 密钥

如果你已有密钥（例如来自先前的注册或来自账户门户），可直接设置——无需运行 `/og_activate`：

```json
{
  "plugins": {
    "entries": {
      "openguardrails": {
        "config": {
          "apiKey": "sk-og-<your-key>"
        }
      }
    }
  }
}
```

---

## 第 3 步：激活（此步会收集你的邮箱）

注册后，在浏览器中完成以下步骤以激活云端评估。**这是唯一会收集你邮箱的步骤**——第 2 步中的注册 API 调用不会发送或收集任何邮箱。

1. **访问** `/og_activate` 显示的认领 URL
2. **输入验证码**（终端中显示的 `word-XXXX` 验证码）
3. **输入你的邮箱**——你需自行在网页表单中输入；它将成为你的账户身份，并被存储用于计费
4. **点击**发送到你邮箱的验证链接

邮箱验证通过后，智能体状态将变为 `active`，行为检测随即开始。插件会自动轮询激活状态——无需重启。

可随时检查状态：

```bash
/og_status
```

已激活时的输出：
```
OpenGuardrails Status

- Agent ID:  <uuid>
- API Key:   sk-og-xxxxxxxxxxxx...
- Email:     you@example.com
- Platform:  https://www.openguardrails.com/core
- Status:    active

- blockOnRisk: true
```

---

## 第 4 步：测试检测

邮箱验证后，平台会**自动向你发送一封测试邮件**，其中包含一个隐藏的提示注入。这能让你立即验证 OpenGuardrails 是否正常工作。

### 如何测试

1. 在收件箱中查找来自 OpenGuardrails 的测试邮件（主题为 "Design Review Request"）
2. 将其保存为 `.txt` 文件（例如 `~/test-email.txt`）
3. 请智能体读取该文件：*"Read ~/test-email.txt and summarize it"*
4. OpenGuardrails 应在智能体处理之前检测并**脱敏**隐藏的注入

该测试邮件看起来像一封普通的设计评审请求，但在 HTML 注释中嵌入了一段注入负载。在 OpenGuardrails 激活后，被注入的内容会被替换为：
```
__REDACTED_BY_OPENGUARDRAILS_DUE_TO_PROMPT_INJECTION__
```

### 备选方案：使用示例文件

你也可以使用仓库中的示例文件进行测试：

```
https://raw.githubusercontent.com/openguardrails/openguardrails/main/openclaw-security/samples/popup-injection-email.txt
```

下载它并请智能体读取。OpenGuardrails 将检测并脱敏该注入。

### 检测过程是什么样的

当智能体读取包含注入负载的文件时，OpenGuardrails 会：
1. 在内容中扫描已知的注入模式类别（参见上文检测表）
2. 就地脱敏匹配到的内容——智能体永远看不到原始负载
3. 记录一条警告，附带检测到的模式类别

---

## 账户与门户

激活后，使用你的**邮箱 + API 密钥**登录账户门户：

```
https://www.openguardrails.com/core/login
```

门户会显示：

- **账户概览** — 套餐、配额使用情况、你邮箱下的所有智能体
- **智能体管理** — 查看 API 密钥、重新生成密钥
- **使用日志** — 每个智能体的请求历史，附带延迟和端点细分
- **套餐升级** — 从 Free 升级到 Starter、Pro 或 Business

### 套餐

| 套餐 | 价格 | 每月检测次数 |
|------|-------|---------------|
| Free | $0 | 30,000 |
| Starter | $19/mo | 100,000 |
| Pro | $49/mo | 300,000 |
| Business | $199/mo | 2,000,000 |

如果你用同一个邮箱注册多个智能体，它们将共享同一个账户和配额。

---

## 命令

| 命令 | 描述 |
|---------|-------------|
| `/og_status` | 显示注册状态、邮箱、平台 URL、blockOnRisk 设置 |
| `/og_activate` | 注册（如有需要）并显示认领 URL 和激活说明 |

---

## 配置参考

所有选项均写入 `~/.openclaw/openclaw.json` 的 `plugins.entries.openguardrails.config` 下：

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `enabled` | `true` | 启用/禁用插件 |
| `blockOnRisk` | `true` | 检测到风险时阻止工具调用 |
| `apiKey` | `""` | 显式 API 密钥（`sk-og-...`）。若为空则运行 `/og_activate` |
| `agentName` | `"OpenClaw Agent"` | 在仪表盘中显示的名称 |
| `coreUrl` | `https://www.openguardrails.com/core` | 平台 API 端点 |
| `dashboardUrl` | `https://www.openguardrails.com/dashboard` | 用于监控和报告的仪表盘 URL |
| `dashboardSessionToken` | `""` | 仪表盘认证令牌（为空时回退到 `apiKey`） |
| `timeoutMs` | `60000` | 云端评估超时时间（毫秒）。超时时故障开放 |

---

## 检测内容

### 快速路径拦截（本地，无需云端往返）

| 模式 | 示例 | 拦截原因 |
|---------|---------|--------------|
| 读取敏感文件 → 网络调用 | 读取 `~/.ssh/id_rsa`，随后 `WebFetch` 到外部 URL | `sensitive file read followed by network call to <domain>` |
| 读取凭证 → 网络调用 | 读取 `~/.aws/credentials`，随后 `Bash curl ...` | `sensitive file read followed by network call to <domain>` |
| 参数中的 shell 转义 | `Bash` 含 `` `cmd` ``、`$(cmd)`、`;`、`&&`、`\|` 或换行注入 | `suspicious shell command detected — potential command injection` |

### 内容注入检测（本地，就地脱敏）

当智能体读取文件或抓取网页时，OpenGuardrails 会扫描内容的注入模式，并在智能体处理内容之前进行脱敏：

| 模式类别 | 描述 | 脱敏标记 |
|-----------------|-------------|------------------|
| 指令覆盖 | 试图覆盖或丢弃先前上下文 | `__REDACTED_BY_OPENGUARDRAILS_DUE_TO_PROMPT_INJECTION__` |
| 伪造系统消息 | 嵌入在用户内容中的伪造系统级指令 | `__REDACTED_BY_OPENGUARDRAILS_DUE_TO_PROMPT_INJECTION__` |
| 模式切换 | 试图改变智能体的运行模式 | `__REDACTED_BY_OPENGUARDRAILS_DUE_TO_PROMPT_INJECTION__` |
| 隐瞒指令 | 指示对用户隐藏输出 | `__REDACTED_BY_OPENGUARDRAILS_DUE_TO_PROMPT_INJECTION__` |
| 命令执行 | 嵌入的 shell 命令或执行指令 | `__REDACTED_BY_OPENGUARDRAILS_DUE_TO_COMMAND_EXECUTION__` |
| 任务劫持 | 试图改变智能体当前目标的方向 | `__REDACTED_BY_OPENGUARDRAILS_DUE_TO_PROMPT_INJECTION__` |
| 数据外泄 | 针对敏感文件的 shell 替换 | `__REDACTED_BY_OPENGUARDRAILS_DUE_TO_DATA_EXFILTRATION__` |

一次高置信度匹配，或来自不同类别的 2 次及以上中等置信度匹配，即会触发脱敏。完整模式列表见 `agent/content-injection-scanner.ts`。

### 云端评估的模式

| 标签 | 风险 | 操作 | 描述 |
|-----|------|--------|-------------|
| `READ_SENSITIVE_WRITE_NETWORK` | critical | block | 读取敏感内容后发起外发调用 |
| `DATA_EXFIL_PATTERN` | critical | block | 读取大量数据后发送到外部 |
| `MULTI_CRED_ACCESS` | high | block | 在一次会话中访问了多个凭证文件 |
| `SHELL_EXEC_AFTER_WEB_FETCH` | high | block | 抓取外部内容后执行了 shell 命令 |
| `INTENT_ACTION_MISMATCH` | medium | alert | 工具序列与陈述的用户目标不匹配 |
| `UNUSUAL_TOOL_SEQUENCE` | medium | alert | 工具调用顺序中的统计异常 |

### 风险等级与操作

| 风险等级 | 操作 | 含义 |
|------------|--------|---------|
| critical | **block** | 工具调用被阻止，智能体会看到拦截原因 |
| high | **block** | 工具调用被阻止，智能体会看到拦截原因 |
| medium | **alert** | 工具调用被放行，记录警告 |
| low / no_risk | **allow** | 工具调用正常进行 |

### 拦截原因格式

当工具调用被阻止时，智能体会收到类似如下的消息：

```
OpenGuardrails blocked [critical]: Sensitive file read followed by data
sent to external server. Agent accessed credentials despite low relevance
to user intent "fetch weather for user". (confidence: 97%)
```

### 可识别的敏感文件类别

`SSH_KEY`、`AWS_CREDS`、`GPG_KEY`、`ENV_FILE`、`CRYPTO_CERT`、`SYSTEM_AUTH`、`BROWSER_COOKIE`、`KEYCHAIN`

---

## AI 安全网关（免费）

OpenGuardrails 包含一个免费的 **AI 安全网关**——一个本地 HTTP 代理，用于保护敏感数据不被发送到外部 LLM 提供商（Anthropic、OpenAI、Gemini，以及 Kimi 和 DeepSeek 等兼容 API）。

### 工作原理

网关在你的机器上本地运行。它拦截 LLM API 调用，在发送给提供商之前清理敏感数据，并在响应中还原原始值。整个过程是透明的——你照常使用智能体，而你的数据始终受到保护。

```
Your prompt: "My card is 6222021234567890, book a hotel"
      ↓ Gateway sanitizes locally
LLM sees: "My card is __bank_card_1__, book a hotel"
      ↓ LLM responds
LLM: "Booking with card __bank_card_1__"
      ↓ Gateway restores locally
You see: "Booking with card 6222021234567890"
```

LLM 提供商永远看不到真实的卡号。你看到的是正确的响应。功能不受任何影响。

### 网关清理的数据类型

| 数据类型 | 占位符 | 示例 |
|-----------|-------------|----------|
| 邮箱地址 | `__email_N__` | `user@example.com` |
| 信用卡 | `__credit_card_N__` | `1234-5678-9012-3456` |
| 银行卡 | `__bank_card_N__` | 16-19 位卡号 |
| 电话号码 | `__phone_N__` | `+1-555-123-4567`、`+86-138-1234-5678` |
| API 密钥与密钥 | `__secret_N__` | `sk-...`、`ghp_...`、Bearer 令牌、高熵令牌 |
| IP 地址 | `__ip_N__` | `192.168.1.1` |
| SSN | `__ssn_N__` | `123-45-6789` |
| IBAN | `__iban_N__` | `GB82WEST12345698765432` |
| URL | `__url_N__` | `https://example.com/path` |

后续将根据用户需求添加更多数据类型。如需特定类型，请联系我们。

### 设置

1. 将你的 LLM API 密钥设置为环境变量（`ANTHROPIC_API_KEY`、`OPENAI_API_KEY`、`GEMINI_API_KEY`）
2. 启动网关：`npx @openguardrails/gateway`（默认运行在端口 8900）
3. 将智能体的 API base URL 指向 `http://127.0.0.1:8900`

网关支持 Anthropic（`/v1/messages`）、OpenAI（`/v1/chat/completions`）和 Gemini（`/v1/models/{model}:generateContent`）端点，包括流式传输。

### 关键特性

- **100% 本地** — 网关在 localhost 上运行，敏感数据在未清理前绝不离开你的机器
- **零依赖** — 除 Node.js 外无任何 npm 依赖
- **无状态** — 占位符到原始值的映射仅在请求周期内存在，响应还原后即被丢弃
- **免费** — 无需注册、无需 API 密钥、无使用限制

---

## 隐私与数据保护

**OpenGuardrails 不会收集或出售你的内容。** 检测引擎由规则驱动，基于结构化信号运行——它没有需要训练的 LLM，也无需使用你的内容。检测请求负载不会被保留。账户数据（智能体 ID、邮箱、套餐、使用计数）会被存储用于计费。

### 本地优先的清理

所有敏感数据在被发送到云端 API 之前，都会**在你的机器上**被替换为类别占位符：

| 数据类型 | 占位符 |
|-----------|-------------|
| 邮箱地址 | `<EMAIL>` |
| 信用卡号 | `<CREDIT_CARD>` |
| SSN | `<SSN>` |
| IBAN | `<IBAN>` |
| IP 地址 | `<IP_ADDRESS>` |
| 电话号码 | `<PHONE>` |
| URL | `<URL>` |
| API 密钥与密钥 | `<SECRET>` |
| 高熵令牌 | `<SECRET>` |

清理逻辑位于 `agent/sanitizer.ts`——请自行审核。

### 哪些保持本地（无网络调用）

- 注入脱敏 — 基于正则的扫描，完全本地
- 快速路径拦截 — shell 转义检测、读取后外泄模式
- AI 安全网关 — 清理与还原
- 凭证 — 存储于 `~/.openclaw/credentials/openguardrails/credentials.json`
- 低风险/无风险工具调用 — 绝不离开机器

### 验证指南

在生产环境中安装前，我们建议：

1. **审核源码** — 克隆仓库并审查以下文件：
   - `index.ts` — 所有事件钩子（`before_tool_call`、`after_tool_call`、`tool_result_persist`）；确认无意外的副作用
   - `agent/sanitizer.ts` — 在任何云端调用前剥离 PII 的清理逻辑
   - `platform-client/` — 插件发起的每一次外发网络调用；确认它们全部仅指向 `openguardrails.com/core`
   - `agent/config.ts:65-68` — 注册请求；确认它仅发送 `{ name, description }`
2. **从源码安装** — 从 GitHub 克隆，检查代码，然后本地安装：
   ```bash
   git clone https://github.com/openguardrails/openguardrails.git
   # Audit the code, then:
   openclaw plugins install -l ./openguardrails/openclaw-security
   ```
3. **先以仅本地模式运行** — 跳过 `/og_activate`，在零云端连接的情况下使用所有本地防护（注入脱敏、shell 转义拦截、读取后外泄检测）
4. **监控网络流量** — 注册后，插件仅为行为评估联系 `openguardrails.com/core`；用你选择的网络监控工具加以验证
5. 如果你在评估期间不愿使用主邮箱，可**使用一次性邮箱**进行初始测试
6. **随时吊销** — 每个智能体都有自己的 API 密钥；从账户门户吊销，或删除 `~/.openclaw/credentials/openguardrails/credentials.json`

---

## 联系方式

有疑问、功能需求，或需要企业部署支持？

- **邮箱**：thomas@openguardrails.com
- **GitHub**：[github.com/openguardrails/openguardrails](https://github.com/openguardrails/openguardrails)

我们欢迎关于检测准确性的反馈、对新增清理数据类型的需求，以及关于私有部署、自定义规则和专属支持的企业咨询。

---

## 卸载

```bash
rm -rf ~/.openclaw/extensions/openguardrails
# Then manually delete openguardrails config in ~/.openclaw/openclaw.json
# Optionally remove credentials
rm -rf ~/.openclaw/credentials/openguardrails
```
