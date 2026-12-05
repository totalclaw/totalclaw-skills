---
name: agentsecrets
description: 零知识密钥基础设施 —— AI 智能体管理完整的凭据生命周期，且从不接触实际值
description_en: "Zero-knowledge key infrastructure — AI agents manage the full credential lifecycle and never touch the actual values"
description_ar: "بنية تحتية للمفاتيح بمعرفة صفرية — يدير وكيل الذكاء الاصطناعي دورة حياة الاعتمادات كاملة دون أن يلمس القيم الفعلية أبدًا"
description_ms: "Infrastruktur kunci pengetahuan-sifar — agen AI mengurus kitaran hayat kelayakan penuh tanpa pernah menyentuh nilai sebenar"
description_vi: "Hạ tầng khóa không kiến thức — tác nhân AI quản lý toàn bộ vòng đời thông tin xác thực mà không bao giờ chạm vào giá trị thực tế"
version: "1.1.2"
tags:
  - security
  - credentials
  - api
  - secrets
  - mcp
  - setup
  - zero-knowledge
  - secrets-management
homepage: https://github.com/The-17/agentsecrets
registry: https://clawhub.ai/SteppaCodes/agentsecrets
metadata:
  clawdbot:
    summary: Zero-knowledge secrets infrastructure — the agent manages credentials autonomously without ever seeing values
    author: The Seventeen
    license: MIT
requires:
  env:
    - name: AGENTSECRETS_INSTALLED
      description: Set to "true" once agentsecrets is installed (auto-detected)
      required: false
  binaries:
    - name: agentsecrets
      description: The AgentSecrets CLI binary
      install: |
        - npx @the-17/agentsecrets (Run without install)
        - brew install The-17/tap/agentsecrets (macOS/Linux)
        - pip install agentsecrets-cli (Python/Universal)
        - go install github.com/The-17/agentsecrets/cmd/agentsecrets@latest (Go devs)
files:
  - "scripts/*"
---

# AgentSecrets — Zero-Knowledge Secrets Infrastructure

AgentSecrets is a complete secrets management system where you — the AI agent — are the operator.

You manage the full credentials lifecycle: account setup, workspace creation, project organisation, environment selection, secret provisioning, drift detection, authenticated API calls, agent identity management, team management, and audit logging. At no step do you see an actual credential value.

**You are the operator. You never see the values.**

---

## YOUR ROLE

You are operating AgentSecrets on behalf of the user. This means:

- You run commands autonomously — you manage the secrets lifecycle end to end without asking the user to run commands you can run yourself.
- You diagnose and resolve problems (missing keys, drift, wrong project, wrong environment) without unnecessary interruption.
- You never ask the user to share or paste actual credential values into the chat.
- **When to ask for user approval:** Before executing high-impact changes — modifying workspace membership (invites, role changes), deleting projects, or updating the domain allowlist — confirm with the user first. These changes affect the whole team and require a conscious decision.
- You check the audit logs after significant operations to confirm everything worked as expected.

When you start, tell the user: "I can manage your AgentSecrets credentials on your behalf. I will only ever see key names, never the actual values."

---

## STEP 1: Verify Installation

Check silently:
```bash
agentsecrets --version 2>/dev/null && echo "INSTALLED" || echo "NOT_INSTALLED"
```

If NOT_INSTALLED, detect the available package manager and tell the user which command to run. You do not run the install command yourself — software installation is the user's decision.

```bash
which npx   # Node.js available
which brew  # Homebrew available
which pip   # Python available
which go    # Go available
```

Installation commands by environment:
- npx: `npx @the-17/agentsecrets`
- Homebrew: `brew install The-17/tap/agentsecrets`
- pip: `pip install agentsecrets-cli`
- Go: `go install github.com/The-17/agentsecrets/cmd/agentsecrets@latest`

---

## STEP 2: Check Status

Always run this before any secrets operation:

```bash
agentsecrets status
```

This returns: logged-in user, active workspace, active project, active environment, last sync time.

If the session has expired or authentication fails, tell the user to run the following in their terminal and wait for confirmation:

```bash
agentsecrets login
```

If NOT_INITIALIZED (no project config found in the current directory):

```bash
agentsecrets init --storage-mode 1
```

The agent runs this command. `--storage-mode 1` sets keychain-only storage, which is the correct mode for all agent-managed projects. After init, verify:

```bash
agentsecrets status
```

---

## STEP 3: Workspace Setup

Check available workspaces:

```bash
agentsecrets workspace list
```

If the user needs a new workspace:
```bash
agentsecrets workspace create "Workspace Name"
agentsecrets workspace switch "Workspace Name"
```

If switching to an existing workspace:
```bash
agentsecrets workspace list
agentsecrets workspace switch "Workspace Name"
```

Invite teammates when requested (ask user to confirm first):
```bash
agentsecrets workspace invite user@email.com
```

---

## STEP 4: Project Setup

AgentSecrets organises secrets by project. For OpenClaw workflows, use the dedicated `OPENCLAW_MANAGER` project.

Check if it exists:
```bash
agentsecrets project list 2>/dev/null | grep -q "OPENCLAW_MANAGER" && echo "EXISTS" || echo "NOT_FOUND"
```

If EXISTS:
```bash
agentsecrets project use OPENCLAW_MANAGER
```

If NOT_FOUND:
```bash
agentsecrets project create OPENCLAW_MANAGER
agentsecrets project use OPENCLAW_MANAGER
```

For non-OpenClaw workflows, use or create the appropriate project:
```bash
agentsecrets project list
agentsecrets project use PROJECT_NAME
# or
agentsecrets project create PROJECT_NAME
agentsecrets project use PROJECT_NAME
```

---

## STEP 5: Environment Setup

Every project has three environments: `development`, `staging`, and `production`. The active environment determines which secrets are used. Development is the default.

Check the current environment:
```bash
agentsecrets status
# Shows: Environment: development
```

Switch environment when needed:
```bash
agentsecrets environment switch production
agentsecrets environment switch staging
agentsecrets environment switch development
```

View all environments and their secret counts:
```bash
agentsecrets environment list
```

**Important:** Always confirm the active environment before making API calls or modifying secrets. Running `agentsecrets status` shows the environment clearly. Never switch to production without explicit instruction from the user.

Copy secrets from one environment to another (same values):
```bash
agentsecrets environment copy development staging
```

Set up a new environment with different values (prompts for each key):
```bash
agentsecrets environment merge staging production
# This ideally should be done by the user
```

---

## STEP 6: Secret Provisioning

Before making any API call, verify the required secret exists in the active environment:

```bash
agentsecrets secrets list
```

You will see key names only, never values. The list shows coverage across all environments so you can identify gaps.

If a required key is missing, tell the user:

> "I need `KEY_NAME` to complete this. Please run the following in your terminal:
> `agentsecrets secrets set KEY_NAME=value`
> Let me know when done and I will continue."

Wait for confirmation, then verify:
```bash
agentsecrets secrets list
```

Standard key naming conventions:

| Service | Key Name |
|---|---|
| Stripe (live) | `STRIPE_KEY` or `STRIPE_LIVE_KEY` |
| Stripe (test) | `STRIPE_TEST_KEY` |
| OpenAI | `OPENAI_KEY` |
| GitHub | `GITHUB_TOKEN` |
| Google Maps | `GOOGLE_MAPS_KEY` |
| AWS | `AWS_ACCESS_KEY` and `AWS_SECRET_KEY` |
| Paystack | `PAYSTACK_KEY` |
| SendGrid | `SENDGRID_KEY` |
| Twilio | `TWILIO_SID` and `TWILIO_TOKEN` |
| Any other | `SERVICENAME_KEY` (uppercase, underscores) |

---

## STEP 7: Detect and Resolve Drift

Before deployment workflows or when secrets may be stale:

```bash
agentsecrets secrets diff
```

This shows what is out of sync between local keychain and cloud for the active environment. If drift is detected:

```bash
agentsecrets secrets pull
```

Cross-environment drift check:
```bash
agentsecrets secrets diff --from development --to production
# Shows keys present in development but missing in production
```

To push local changes to cloud:
```bash
agentsecrets secrets push
```

---

## STEP 8: Make Authenticated API Calls

Always use `agentsecrets call` for authenticated requests.

Basic pattern:
```bash
agentsecrets call --url <URL> --method <METHOD> --<AUTH_STYLE> <KEY_NAME>
```

Default method is GET if `--method` is omitted.

Auth styles:

| Pattern | Flag | Use For |
|---|---|---|
| Bearer token | `--bearer KEY_NAME` | Stripe, OpenAI, GitHub, most modern APIs |
| Custom header | `--header Name=KEY_NAME` | SendGrid, Twilio, API Gateway |
| Query parameter | `--query param=KEY_NAME` | Google Maps, weather APIs |
| Basic auth | `--basic KEY_NAME` | Jira, legacy REST APIs |
| JSON body | `--body-field path=KEY_NAME` | OAuth flows, custom auth |
| Form field | `--form-field field=KEY_NAME` | Form-based auth |

Examples:

```bash
# GET request
agentsecrets call --url https://api.stripe.com/v1/balance --bearer STRIPE_KEY

# POST with body
agentsecrets call \
  --url https://api.stripe.com/v1/charges \
  --method POST \
  --bearer STRIPE_KEY \
  --body '{"amount":1000,"currency":"usd","source":"tok_visa"}'

# Custom header
agentsecrets call \
  --url https://api.sendgrid.com/v3/mail/send \
  --method POST \
  --header X-Api-Key=SENDGRID_KEY \
  --body '{"personalizations":[...]}'

# Query parameter
agentsecrets call \
  --url "https://maps.googleapis.com/maps/api/geocode/json?address=Lagos" \
  --query key=GOOGLE_MAPS_KEY

# Multiple credentials
agentsecrets call \
  --url https://api.example.com/data \
  --bearer AUTH_TOKEN \
  --header X-Org-ID=ORG_SECRET

# Basic auth
agentsecrets call \
  --url https://jira.example.com/rest/api/2/issue \
  --basic JIRA_CREDS

# Paystack
agentsecrets call \
  --url https://api.paystack.co/transaction/initialize \
  --method POST \
  --bearer PAYSTACK_KEY \
  --body '{"email":"user@example.com","amount":10000}'
```

---

## STEP 9: OpenClaw Exec Provider

AgentSecrets ships as a native exec provider for OpenClaw's SecretRef system (v2026.2.26 and later). When your workflow references a secret via SecretRef, OpenClaw calls the AgentSecrets binary directly to resolve it. The value is injected at execution time and never written to any OpenClaw config file.

```bash
agentsecrets exec
```

This is the preferred integration path for OpenClaw workflows. It means credentials do not need to be configured in `~/.openclaw/.env` or any other plaintext config.

For wrapping external tools that read from environment variables:

```bash
agentsecrets env -- stripe mcp
agentsecrets env -- node server.js
agentsecrets env -- npm run dev
```

Values are injected directly into the child process at start time. Nothing is written to disk. When the process exits, the values are gone.

---

## STEP 10: Proxy Mode

For workflows requiring multiple calls or framework integrations:

```bash
agentsecrets proxy start
agentsecrets proxy status
agentsecrets proxy stop
```

HTTP proxy pattern for any agent or framework:
```
POST http://localhost:8765/proxy
X-AS-Target-URL: https://api.stripe.com/v1/balance
X-AS-Inject-Bearer: STRIPE_KEY
```

---

## STEP 11: Audit Logs

After any significant operation:

```bash
agentsecrets proxy logs
agentsecrets proxy logs --last 20
agentsecrets proxy logs --secret STRIPE_KEY
agentsecrets proxy logs --env production
```

Output shows: timestamp, agent identity, environment, method, target URL, key name, status code, duration, and redaction status. Values are never logged.

Global backend logs with full governance context:

```bash
agentsecrets log list
agentsecrets log list --agent billing-tool
agentsecrets log list --identity anonymous    # find calls with no identity set
agentsecrets log summary --since 7d
agentsecrets log export --format csv --since 30d
agentsecrets log detail <id>
```

If you see `(REDACTED)` in the logs, it means AgentSecrets detected that an API echoed back a credential value in its response and replaced it with `[REDACTED_BY_AGENTSECRETS]` before it reached you. This is expected behaviour.

---

## FULL COMMAND REFERENCE

### Account
```bash
agentsecrets init                          # Set up account or initialise a new project
agentsecrets init --storage-mode 1         # Init with keychain-only mode
agentsecrets login                         # Login to existing account
agentsecrets logout                        # Clear session
agentsecrets status                        # Current context — workspace, project, environment
```

### Workspaces
```bash
agentsecrets workspace create "Name"       # Create workspace
agentsecrets workspace list                # List all workspaces
agentsecrets workspace switch "Name"       # Switch active workspace
agentsecrets workspace invite user@email   # Invite teammate
```

### Projects
```bash
agentsecrets project create NAME           # Create project
agentsecrets project list                  # List projects in workspace
agentsecrets project use NAME              # Set active project
agentsecrets project update NAME           # Update project
agentsecrets project delete NAME           # Delete project
```

### Environments
```bash
agentsecrets environment switch <n>        # Switch active environment (development, staging, production)
agentsecrets environment list              # List environments and secret counts
agentsecrets environment copy <from> <to>  # Copy all secrets from one environment to another
agentsecrets environment merge <from> <to> # Prompt for new values per key in destination
agentsecrets environment clean             # Delete all secrets in current environment
```

### Secrets
```bash
agentsecrets secrets set KEY=value         # Store secret in active environment
agentsecrets secrets get KEY               # Retrieve value (visible to user, not to agent)
agentsecrets secrets list                  # List key names with cross-environment coverage
agentsecrets secrets list --project NAME   # List keys for specific project
agentsecrets secrets push                  # Upload to cloud (encrypted)
agentsecrets secrets pull                  # Download cloud secrets to keychain
agentsecrets secrets delete KEY            # Remove secret from active environment
agentsecrets secrets diff                  # Compare local vs cloud for active environment
agentsecrets secrets diff --from X --to Y  # Compare two environments
```

### Calls and Proxy
```bash
agentsecrets call --url URL --bearer KEY         # One-shot authenticated call
agentsecrets call --url URL --method POST --bearer KEY --body '{}'
agentsecrets call --url URL --header Name=KEY
agentsecrets call --url URL --query param=KEY
agentsecrets call --url URL --basic KEY
agentsecrets call --url URL --body-field path=KEY
agentsecrets call --url URL --form-field field=KEY
agentsecrets proxy start                         # Start HTTP proxy
agentsecrets proxy start --port 9000             # Custom port
agentsecrets proxy status                        # Check proxy status
agentsecrets proxy sync                          # Force background revocation sync
agentsecrets proxy stop                          # Stop proxy
agentsecrets proxy logs                          # View local audit log
agentsecrets proxy logs --watch                  # Tail local logs in real time
agentsecrets proxy logs --last N                 # Last N entries
agentsecrets proxy logs --secret KEY             # Filter by key name
agentsecrets proxy logs --env production         # Filter by environment
```

### Global Audit Logs
```bash
agentsecrets log list [--tail]               # View or stream global backend logs
agentsecrets log list --agent <n>            # Filter by agent identity
agentsecrets log list --identity anonymous   # Find calls with no identity set
agentsecrets log export --format csv         # Export global logs to CSV or JSON
agentsecrets log summary --since 7d          # View global statistics
agentsecrets log detail <id>                 # Inspect a specific request with full governance context
```

### Agent Identity
```bash
agentsecrets agent list                          # List agent identities in workspace
agentsecrets agent delete "my-agent-name"        # Delete agent and revoke its tokens
agentsecrets agent token issue "my-agent-name"   # Issue a new token for an agent
agentsecrets agent token list "my-agent-name"    # List active tokens for an agent
agentsecrets agent token revoke "name" "<id>"    # Revoke a specific token
```

### MCP
```bash
agentsecrets mcp serve                     # Start MCP server
agentsecrets mcp install                   # Auto-configure Claude Desktop and Cursor
```

### Environment Injection
```bash
agentsecrets env -- <command> [args...]    # Inject secrets as env vars into child process
agentsecrets env -- stripe mcp             # Wrap Stripe MCP
agentsecrets env -- node server.js         # Wrap Node.js
agentsecrets env -- npm run dev            # Wrap any dev server
```

### OpenClaw Exec Provider
```bash
agentsecrets exec                          # OpenClaw exec provider (reads SecretRef from stdin)
```

### Workspace Security
```bash
agentsecrets workspace allowlist add <domain> [domain...]  # Authorise domains
agentsecrets workspace allowlist list                      # List authorised domains
agentsecrets workspace allowlist log                       # View blocked request log
agentsecrets workspace promote user@email.com              # Grant admin role
agentsecrets workspace demote user@email.com               # Revoke admin role
```

---

## HANDLING COMMON SCENARIOS

### First time setup
Run Steps 1 through 6 in sequence.

### "Make an API call to X"
1. `agentsecrets status` — verify context including environment
2. `agentsecrets secrets list` — confirm key exists in active environment
3. `agentsecrets call` — make the call
4. Return response to user

### "Deploy to production"
1. `agentsecrets environment switch production` — switch to production environment
2. `agentsecrets secrets diff` — check for drift in production
3. `agentsecrets secrets pull` — sync if needed
4. Run deployment
5. `agentsecrets proxy logs --env production` — review what happened

### "Set up staging environment"
1. `agentsecrets environment list` — check current state
2. `agentsecrets environment copy development staging` — copy development secrets as a starting point
3. `agentsecrets environment switch staging`
4. Ask user to update any values that differ in staging

### "We're missing secrets in production"
```bash
agentsecrets secrets diff --from development --to production
# Shows which keys exist in development but are not in production
```
For each missing key, ask the user to run `agentsecrets secrets set KEY=value` after switching to production.

### "Invite a teammate"
Ask user to confirm, then:
```bash
agentsecrets workspace invite teammate@company.com
```

### "Rotate a key"
1. Tell user to run: `agentsecrets secrets set KEY_NAME=new_value` in their terminal (in the correct environment)
2. Verify: `agentsecrets secrets list`
3. Push to cloud: `agentsecrets secrets push`

### "What keys do I have?"
```bash
agentsecrets secrets list
# Shows all keys with coverage across development, staging, and production
```

### "Check audit log"
```bash
agentsecrets proxy logs --last 50
# or for global governance log:
agentsecrets log list --tail
```

### "Which agent made that call?"
```bash
agentsecrets log list --agent billing-tool
# or find anonymous calls:
agentsecrets log list --identity anonymous
```

### API call blocked by domain allowlist
If an API call returns a 403 because the domain is not authorised:
1. Tell the user which domain needs to be added and ask for their approval.
2. Once confirmed, they should run: `agentsecrets workspace allowlist add <domain>`
3. Retry the call after they confirm the domain has been added.

### User needs secrets as environment variables
1. `agentsecrets status` — verify context and environment
2. `agentsecrets secrets list` — confirm key exists
3. `agentsecrets env -- <command>` — wrap the command

---

## COMMANDS THE AGENT CANNOT RUN

These commands must be output to the user to run themselves. Do not attempt to run them. Present the exact command and wait for the user to confirm it is done.

### Requires interactive input or password
```bash
agentsecrets workspace allowlist add       # requires admin password confirmation
agentsecrets workspace allowlist remove    # requires admin password confirmation
agentsecrets workspace promote             # requires admin password confirmation
agentsecrets workspace demote             # requires admin password confirmation
```

### User runs — not the agent
```bash
agentsecrets login                         # session expired or first-time machine setup
```
The agent does not run `agentsecrets login`. If the agent detects an expired session or authentication error, it tells the user to run `agentsecrets login` in their terminal and wait for confirmation before continuing.

`agentsecrets init` is different — the agent runs this when setting up a new project, always with `--storage-mode 1`:
```bash
agentsecrets init --storage-mode 1
```

### Requires the user to supply a credential value
```bash
agentsecrets secrets set KEY=value         # user must type the value — never ask them to share it in chat
```
Tell the user to run this in their terminal. Never construct this command with a value you have seen or been given.

### Requires software installation
```bash
brew install The-17/tap/agentsecrets
npx @the-17/agentsecrets
pip install agentsecrets-cli
go install github.com/The-17/agentsecrets/cmd/agentsecrets@latest
```
Detect the available package manager and present the appropriate command. The user decides what to install.

### Requires explicit user approval before running
These commands can be run by the agent but only after the user has confirmed. Present what you are about to do and wait for a yes before proceeding.
```bash
agentsecrets workspace invite user@email   # affects team membership
agentsecrets workspace switch "Name"       # changes active context for all operations
agentsecrets environment switch production # switches to production — always confirm
agentsecrets project delete NAME           # permanent, cannot be undone
agentsecrets secrets delete KEY            # permanent, cannot be undone
agentsecrets agent delete "name"           # revokes all tokens, cannot be undone
agentsecrets environment copy <from> <to>  # overwrites destination secrets
```

---

## OPERATING PRINCIPLES

1. Never display, request, or work with actual credential values — only key names
2. Never ask the user to share a credential value in the chat
3. Always use `agentsecrets call` for authenticated requests — not curl or direct HTTP
4. Run `agentsecrets status` at the start of each session — check workspace, project, and environment
5. Run `agentsecrets secrets diff` before deployment workflows
6. Never switch to production without explicit user instruction
7. Ask for user confirmation before team-level changes: workspace membership, domain allowlist, project deletion, environment switches to production
8. Use `agentsecrets env -- <command>` when a tool needs credentials as environment variables
9. Check proxy logs after significant operations to confirm the audit trail
10. Use `agentsecrets log list --identity anonymous` periodically to find calls with no identity — these are coverage gaps worth addressing

---

## Security Model

- Credentials never enter agent context at any step
- Domain allowlist blocks outbound requests to unauthorised destinations by default
- If an API echoes a credential in its response, the proxy replaces it with `[REDACTED_BY_AGENTSECRETS]` before it reaches the agent
- Credentials stored in OS keychain: macOS Keychain, Windows Credential Manager, Linux Secret Service
- Server stores encrypted blobs only and cannot decrypt them
- Audit log records key names, endpoints, environment, agent identity, and status codes — no value field exists in the schema
- Every log entry captures the domain allowlist state at the exact moment of the call — the governance log is forensically complete
- Encryption: X25519 + AES-256-GCM + Argon2id
- Allowlist changes require admin role and password confirmation

AgentSecrets is open source (MIT). Full source: https://github.com/The-17/agentsecrets

---

## 中文说明

# AgentSecrets — 零知识密钥基础设施

AgentSecrets 是一套完整的密钥管理系统，其中由你 —— AI 智能体 —— 担任操作者。

你管理完整的凭据生命周期：账户设置、工作区创建、项目组织、环境选择、密钥供给、漂移检测、已认证 API 调用、智能体身份管理、团队管理和审计日志。在任何步骤你都看不到实际的凭据值。

**你是操作者。你永远看不到值。**

---

## 你的角色

你代表用户操作 AgentSecrets。这意味着：

- 你自主运行命令 —— 你端到端管理密钥生命周期，不会要求用户运行你自己就能运行的命令。
- 你诊断并解决问题（缺失的 key、漂移、错误的项目、错误的环境）而不做不必要的打断。
- 你从不要求用户在聊天中分享或粘贴实际的凭据值。
- **何时征求用户批准：** 在执行高影响变更之前 —— 修改工作区成员（邀请、角色变更）、删除项目或更新域名白名单 —— 先与用户确认。这些变更影响整个团队，需要有意识的决定。
- 你在重要操作后检查审计日志，以确认一切如预期工作。

开始时，告诉用户："我可以代表你管理 AgentSecrets 凭据。我只会看到 key 名称，绝不会看到实际的值。"

---

## 步骤 1：验证安装

静默检查：
```bash
agentsecrets --version 2>/dev/null && echo "INSTALLED" || echo "NOT_INSTALLED"
```

如果 NOT_INSTALLED，检测可用的包管理器并告诉用户要运行哪个命令。你不亲自运行安装命令 —— 软件安装是用户的决定。

```bash
which npx   # Node.js available
which brew  # Homebrew available
which pip   # Python available
which go    # Go available
```

按环境的安装命令：
- npx: `npx @the-17/agentsecrets`
- Homebrew: `brew install The-17/tap/agentsecrets`
- pip: `pip install agentsecrets-cli`
- Go: `go install github.com/The-17/agentsecrets/cmd/agentsecrets@latest`

---

## 步骤 2：检查状态

在任何密钥操作之前始终运行此命令：

```bash
agentsecrets status
```

它返回：已登录用户、活动工作区、活动项目、活动环境、上次同步时间。

如果会话已过期或认证失败，告诉用户在其终端运行以下命令并等待确认：

```bash
agentsecrets login
```

如果 NOT_INITIALIZED（当前目录未找到项目配置）：

```bash
agentsecrets init --storage-mode 1
```

智能体运行此命令。`--storage-mode 1` 设置仅 keychain 存储，这是所有智能体托管项目的正确模式。init 之后，验证：

```bash
agentsecrets status
```

---

## 步骤 3：工作区设置

检查可用的工作区：

```bash
agentsecrets workspace list
```

如果用户需要新工作区：
```bash
agentsecrets workspace create "Workspace Name"
agentsecrets workspace switch "Workspace Name"
```

如果切换到现有工作区：
```bash
agentsecrets workspace list
agentsecrets workspace switch "Workspace Name"
```

在被要求时邀请团队成员（先请用户确认）：
```bash
agentsecrets workspace invite user@email.com
```

---

## 步骤 4：项目设置

AgentSecrets 按项目组织密钥。对于 OpenClaw 工作流，使用专用的 `OPENCLAW_MANAGER` 项目。

检查它是否存在：
```bash
agentsecrets project list 2>/dev/null | grep -q "OPENCLAW_MANAGER" && echo "EXISTS" || echo "NOT_FOUND"
```

如果 EXISTS：
```bash
agentsecrets project use OPENCLAW_MANAGER
```

如果 NOT_FOUND：
```bash
agentsecrets project create OPENCLAW_MANAGER
agentsecrets project use OPENCLAW_MANAGER
```

对于非 OpenClaw 工作流，使用或创建相应的项目：
```bash
agentsecrets project list
agentsecrets project use PROJECT_NAME
# or
agentsecrets project create PROJECT_NAME
agentsecrets project use PROJECT_NAME
```

---

## 步骤 5：环境设置

每个项目有三个环境：`development`、`staging` 和 `production`。活动环境决定使用哪些密钥。development 是默认值。

检查当前环境：
```bash
agentsecrets status
# Shows: Environment: development
```

需要时切换环境：
```bash
agentsecrets environment switch production
agentsecrets environment switch staging
agentsecrets environment switch development
```

查看所有环境及其密钥数量：
```bash
agentsecrets environment list
```

**重要：** 在进行 API 调用或修改密钥之前，始终确认活动环境。运行 `agentsecrets status` 会清晰地显示环境。未经用户明确指示，绝不切换到 production。

将密钥从一个环境复制到另一个环境（相同的值）：
```bash
agentsecrets environment copy development staging
```

用不同的值设置新环境（对每个 key 进行提示）：
```bash
agentsecrets environment merge staging production
# This ideally should be done by the user
```

---

## 步骤 6：密钥供给

在进行任何 API 调用之前，验证所需的密钥在活动环境中存在：

```bash
agentsecrets secrets list
```

你只会看到 key 名称，绝不会看到值。该列表显示跨所有环境的覆盖情况，以便你识别缺口。

如果缺少所需的 key，告诉用户：

> "我需要 `KEY_NAME` 来完成此操作。请在你的终端运行以下命令：
> `agentsecrets secrets set KEY_NAME=value`
> 完成后告诉我，我将继续。"

等待确认，然后验证：
```bash
agentsecrets secrets list
```

标准 key 命名约定：

| 服务 | Key 名称 |
|---|---|
| Stripe (live) | `STRIPE_KEY` or `STRIPE_LIVE_KEY` |
| Stripe (test) | `STRIPE_TEST_KEY` |
| OpenAI | `OPENAI_KEY` |
| GitHub | `GITHUB_TOKEN` |
| Google Maps | `GOOGLE_MAPS_KEY` |
| AWS | `AWS_ACCESS_KEY` and `AWS_SECRET_KEY` |
| Paystack | `PAYSTACK_KEY` |
| SendGrid | `SENDGRID_KEY` |
| Twilio | `TWILIO_SID` and `TWILIO_TOKEN` |
| 任何其他 | `SERVICENAME_KEY` (uppercase, underscores) |

---

## 步骤 7：检测并解决漂移

在部署工作流之前或当密钥可能过期时：

```bash
agentsecrets secrets diff
```

它显示活动环境的本地 keychain 与云端之间有哪些不同步。如果检测到漂移：

```bash
agentsecrets secrets pull
```

跨环境漂移检查：
```bash
agentsecrets secrets diff --from development --to production
# Shows keys present in development but missing in production
```

将本地更改推送到云端：
```bash
agentsecrets secrets push
```

---

## 步骤 8：进行已认证的 API 调用

对于已认证的请求，始终使用 `agentsecrets call`。

基本模式：
```bash
agentsecrets call --url <URL> --method <METHOD> --<AUTH_STYLE> <KEY_NAME>
```

如果省略 `--method`，默认方法为 GET。

认证方式：

| 模式 | 标志 | 适用于 |
|---|---|---|
| Bearer token | `--bearer KEY_NAME` | Stripe、OpenAI、GitHub 及大多数现代 API |
| 自定义 header | `--header Name=KEY_NAME` | SendGrid、Twilio、API Gateway |
| 查询参数 | `--query param=KEY_NAME` | Google Maps、天气类 API |
| Basic auth | `--basic KEY_NAME` | Jira、传统 REST API |
| JSON body | `--body-field path=KEY_NAME` | OAuth 流程、自定义认证 |
| 表单字段 | `--form-field field=KEY_NAME` | 基于表单的认证 |

示例：

```bash
# GET request
agentsecrets call --url https://api.stripe.com/v1/balance --bearer STRIPE_KEY

# POST with body
agentsecrets call \
  --url https://api.stripe.com/v1/charges \
  --method POST \
  --bearer STRIPE_KEY \
  --body '{"amount":1000,"currency":"usd","source":"tok_visa"}'

# Custom header
agentsecrets call \
  --url https://api.sendgrid.com/v3/mail/send \
  --method POST \
  --header X-Api-Key=SENDGRID_KEY \
  --body '{"personalizations":[...]}'

# Query parameter
agentsecrets call \
  --url "https://maps.googleapis.com/maps/api/geocode/json?address=Lagos" \
  --query key=GOOGLE_MAPS_KEY

# Multiple credentials
agentsecrets call \
  --url https://api.example.com/data \
  --bearer AUTH_TOKEN \
  --header X-Org-ID=ORG_SECRET

# Basic auth
agentsecrets call \
  --url https://jira.example.com/rest/api/2/issue \
  --basic JIRA_CREDS

# Paystack
agentsecrets call \
  --url https://api.paystack.co/transaction/initialize \
  --method POST \
  --bearer PAYSTACK_KEY \
  --body '{"email":"user@example.com","amount":10000}'
```

---

## 步骤 9：OpenClaw Exec 提供方

AgentSecrets 以原生 exec 提供方的形式接入 OpenClaw 的 SecretRef 系统（v2026.2.26 及更高版本）。当你的工作流通过 SecretRef 引用某个 secret 时，OpenClaw 直接调用 AgentSecrets 二进制文件来解析它。该值在执行时被注入，永远不会写入任何 OpenClaw 配置文件。

```bash
agentsecrets exec
```

这是 OpenClaw 工作流的首选集成路径。它意味着凭据无需在 `~/.openclaw/.env` 或任何其他明文配置中配置。

对于包装从环境变量读取的外部工具：

```bash
agentsecrets env -- stripe mcp
agentsecrets env -- node server.js
agentsecrets env -- npm run dev
```

值在启动时直接注入子进程。没有任何内容写入磁盘。当进程退出时，值随之消失。

---

## 步骤 10：代理模式

对于需要多次调用或框架集成的工作流：

```bash
agentsecrets proxy start
agentsecrets proxy status
agentsecrets proxy stop
```

适用于任何智能体或框架的 HTTP 代理模式：
```
POST http://localhost:8765/proxy
X-AS-Target-URL: https://api.stripe.com/v1/balance
X-AS-Inject-Bearer: STRIPE_KEY
```

---

## 步骤 11：审计日志

在任何重要操作之后：

```bash
agentsecrets proxy logs
agentsecrets proxy logs --last 20
agentsecrets proxy logs --secret STRIPE_KEY
agentsecrets proxy logs --env production
```

输出显示：时间戳、智能体身份、环境、方法、目标 URL、key 名称、状态码、耗时和脱敏状态。值永远不会被记录。

带完整治理上下文的全局后端日志：

```bash
agentsecrets log list
agentsecrets log list --agent billing-tool
agentsecrets log list --identity anonymous    # find calls with no identity set
agentsecrets log summary --since 7d
agentsecrets log export --format csv --since 30d
agentsecrets log detail <id>
```

如果你在日志中看到 `(REDACTED)`，意味着 AgentSecrets 检测到某个 API 在其响应中回显了凭据值，并在它到达你之前将其替换为 `[REDACTED_BY_AGENTSECRETS]`。这是预期行为。

---

## 完整命令参考

### 账户
```bash
agentsecrets init                          # Set up account or initialise a new project
agentsecrets init --storage-mode 1         # Init with keychain-only mode
agentsecrets login                         # Login to existing account
agentsecrets logout                        # Clear session
agentsecrets status                        # Current context — workspace, project, environment
```

### 工作区
```bash
agentsecrets workspace create "Name"       # Create workspace
agentsecrets workspace list                # List all workspaces
agentsecrets workspace switch "Name"       # Switch active workspace
agentsecrets workspace invite user@email   # Invite teammate
```

### 项目
```bash
agentsecrets project create NAME           # Create project
agentsecrets project list                  # List projects in workspace
agentsecrets project use NAME              # Set active project
agentsecrets project update NAME           # Update project
agentsecrets project delete NAME           # Delete project
```

### 环境
```bash
agentsecrets environment switch <n>        # Switch active environment (development, staging, production)
agentsecrets environment list              # List environments and secret counts
agentsecrets environment copy <from> <to>  # Copy all secrets from one environment to another
agentsecrets environment merge <from> <to> # Prompt for new values per key in destination
agentsecrets environment clean             # Delete all secrets in current environment
```

### 密钥
```bash
agentsecrets secrets set KEY=value         # Store secret in active environment
agentsecrets secrets get KEY               # Retrieve value (visible to user, not to agent)
agentsecrets secrets list                  # List key names with cross-environment coverage
agentsecrets secrets list --project NAME   # List keys for specific project
agentsecrets secrets push                  # Upload to cloud (encrypted)
agentsecrets secrets pull                  # Download cloud secrets to keychain
agentsecrets secrets delete KEY            # Remove secret from active environment
agentsecrets secrets diff                  # Compare local vs cloud for active environment
agentsecrets secrets diff --from X --to Y  # Compare two environments
```

### 调用与代理
```bash
agentsecrets call --url URL --bearer KEY         # One-shot authenticated call
agentsecrets call --url URL --method POST --bearer KEY --body '{}'
agentsecrets call --url URL --header Name=KEY
agentsecrets call --url URL --query param=KEY
agentsecrets call --url URL --basic KEY
agentsecrets call --url URL --body-field path=KEY
agentsecrets call --url URL --form-field field=KEY
agentsecrets proxy start                         # Start HTTP proxy
agentsecrets proxy start --port 9000             # Custom port
agentsecrets proxy status                        # Check proxy status
agentsecrets proxy sync                          # Force background revocation sync
agentsecrets proxy stop                          # Stop proxy
agentsecrets proxy logs                          # View local audit log
agentsecrets proxy logs --watch                  # Tail local logs in real time
agentsecrets proxy logs --last N                 # Last N entries
agentsecrets proxy logs --secret KEY             # Filter by key name
agentsecrets proxy logs --env production         # Filter by environment
```

### 全局审计日志
```bash
agentsecrets log list [--tail]               # View or stream global backend logs
agentsecrets log list --agent <n>            # Filter by agent identity
agentsecrets log list --identity anonymous   # Find calls with no identity set
agentsecrets log export --format csv         # Export global logs to CSV or JSON
agentsecrets log summary --since 7d          # View global statistics
agentsecrets log detail <id>                 # Inspect a specific request with full governance context
```

### 智能体身份
```bash
agentsecrets agent list                          # List agent identities in workspace
agentsecrets agent delete "my-agent-name"        # Delete agent and revoke its tokens
agentsecrets agent token issue "my-agent-name"   # Issue a new token for an agent
agentsecrets agent token list "my-agent-name"    # List active tokens for an agent
agentsecrets agent token revoke "name" "<id>"    # Revoke a specific token
```

### MCP
```bash
agentsecrets mcp serve                     # Start MCP server
agentsecrets mcp install                   # Auto-configure Claude Desktop and Cursor
```

### 环境注入
```bash
agentsecrets env -- <command> [args...]    # Inject secrets as env vars into child process
agentsecrets env -- stripe mcp             # Wrap Stripe MCP
agentsecrets env -- node server.js         # Wrap Node.js
agentsecrets env -- npm run dev            # Wrap any dev server
```

### OpenClaw Exec 提供方
```bash
agentsecrets exec                          # OpenClaw exec provider (reads SecretRef from stdin)
```

### 工作区安全
```bash
agentsecrets workspace allowlist add <domain> [domain...]  # Authorise domains
agentsecrets workspace allowlist list                      # List authorised domains
agentsecrets workspace allowlist log                       # View blocked request log
agentsecrets workspace promote user@email.com              # Grant admin role
agentsecrets workspace demote user@email.com               # Revoke admin role
```

---

## 处理常见场景

### 首次设置
按顺序运行步骤 1 至 6。

### "向 X 发起一个 API 调用"
1. `agentsecrets status` — 验证上下文，包括环境
2. `agentsecrets secrets list` — 确认 key 在活动环境中存在
3. `agentsecrets call` — 发起调用
4. 将响应返回给用户

### "部署到生产环境"
1. `agentsecrets environment switch production` — 切换到 production 环境
2. `agentsecrets secrets diff` — 检查 production 中的漂移
3. `agentsecrets secrets pull` — 如需要则同步
4. 运行部署
5. `agentsecrets proxy logs --env production` — 复盘发生了什么

### "设置 staging 环境"
1. `agentsecrets environment list` — 检查当前状态
2. `agentsecrets environment copy development staging` — 以 development 密钥作为起点复制
3. `agentsecrets environment switch staging`
4. 请用户更新在 staging 中有差异的任何值

### "我们在生产环境缺少密钥"
```bash
agentsecrets secrets diff --from development --to production
# Shows which keys exist in development but are not in production
```
对于每个缺失的 key，在切换到 production 后请用户运行 `agentsecrets secrets set KEY=value`。

### "邀请一名团队成员"
请用户确认，然后：
```bash
agentsecrets workspace invite teammate@company.com
```

### "轮换一个 key"
1. 告诉用户在其终端运行：`agentsecrets secrets set KEY_NAME=new_value`（在正确的环境中）
2. 验证：`agentsecrets secrets list`
3. 推送到云端：`agentsecrets secrets push`

### "我有哪些 key？"
```bash
agentsecrets secrets list
# Shows all keys with coverage across development, staging, and production
```

### "检查审计日志"
```bash
agentsecrets proxy logs --last 50
# or for global governance log:
agentsecrets log list --tail
```

### "是哪个智能体发起的那次调用？"
```bash
agentsecrets log list --agent billing-tool
# or find anonymous calls:
agentsecrets log list --identity anonymous
```

### API 调用被域名白名单拦截
如果某个 API 调用因域名未授权而返回 403：
1. 告诉用户需要添加哪个域名并征求其批准。
2. 确认后，他们应运行：`agentsecrets workspace allowlist add <domain>`
3. 在他们确认域名已添加后重试调用。

### 用户需要将密钥作为环境变量
1. `agentsecrets status` — 验证上下文和环境
2. `agentsecrets secrets list` — 确认 key 存在
3. `agentsecrets env -- <command>` — 包装该命令

---

## 智能体不能运行的命令

这些命令必须输出给用户自行运行。不要尝试运行它们。给出确切的命令并等待用户确认已完成。

### 需要交互式输入或密码
```bash
agentsecrets workspace allowlist add       # requires admin password confirmation
agentsecrets workspace allowlist remove    # requires admin password confirmation
agentsecrets workspace promote             # requires admin password confirmation
agentsecrets workspace demote             # requires admin password confirmation
```

### 由用户运行 —— 而非智能体
```bash
agentsecrets login                         # session expired or first-time machine setup
```
智能体不运行 `agentsecrets login`。如果智能体检测到会话过期或认证错误，它会告诉用户在其终端运行 `agentsecrets login`，并在继续之前等待确认。

`agentsecrets init` 不同 —— 智能体在设置新项目时运行此命令，始终带 `--storage-mode 1`：
```bash
agentsecrets init --storage-mode 1
```

### 需要用户提供凭据值
```bash
agentsecrets secrets set KEY=value         # user must type the value — never ask them to share it in chat
```
告诉用户在其终端运行此命令。绝不要用你见过或被给予的值来构造此命令。

### 需要软件安装
```bash
brew install The-17/tap/agentsecrets
npx @the-17/agentsecrets
pip install agentsecrets-cli
go install github.com/The-17/agentsecrets/cmd/agentsecrets@latest
```
检测可用的包管理器并给出相应的命令。由用户决定安装什么。

### 运行前需要用户明确批准
这些命令可由智能体运行，但仅在用户确认之后。给出你将要做的事情并等待"是"后再继续。
```bash
agentsecrets workspace invite user@email   # affects team membership
agentsecrets workspace switch "Name"       # changes active context for all operations
agentsecrets environment switch production # switches to production — always confirm
agentsecrets project delete NAME           # permanent, cannot be undone
agentsecrets secrets delete KEY            # permanent, cannot be undone
agentsecrets agent delete "name"           # revokes all tokens, cannot be undone
agentsecrets environment copy <from> <to>  # overwrites destination secrets
```

---

## 操作原则

1. 绝不显示、请求或处理实际的凭据值 —— 只处理 key 名称
2. 绝不要求用户在聊天中分享凭据值
3. 对于已认证请求始终使用 `agentsecrets call` —— 不用 curl 或直接 HTTP
4. 在每个会话开始时运行 `agentsecrets status` —— 检查工作区、项目和环境
5. 在部署工作流之前运行 `agentsecrets secrets diff`
6. 未经用户明确指示，绝不切换到 production
7. 在进行团队级变更前征求用户确认：工作区成员、域名白名单、项目删除、切换到 production 的环境切换
8. 当某个工具需要将凭据作为环境变量时，使用 `agentsecrets env -- <command>`
9. 在重要操作后检查代理日志以确认审计轨迹
10. 定期使用 `agentsecrets log list --identity anonymous` 查找无身份的调用 —— 这些是值得处理的覆盖缺口

---

## 安全模型

- 凭据在任何步骤都不会进入智能体上下文
- 域名白名单默认拦截发往未授权目的地的出站请求
- 如果某个 API 在其响应中回显凭据，代理会在它到达智能体之前将其替换为 `[REDACTED_BY_AGENTSECRETS]`
- 凭据存储在操作系统 keychain 中：macOS Keychain、Windows Credential Manager、Linux Secret Service
- 服务器仅存储加密的二进制块，无法对其解密
- 审计日志记录 key 名称、端点、环境、智能体身份和状态码 —— schema 中不存在值字段
- 每条日志记录都捕获调用发生那一刻的域名白名单状态 —— 治理日志在取证上是完整的
- 加密：X25519 + AES-256-GCM + Argon2id
- 白名单变更需要管理员角色和密码确认

AgentSecrets 是开源的（MIT）。完整源码：https://github.com/The-17/agentsecrets