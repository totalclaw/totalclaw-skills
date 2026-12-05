---
name: payrail402
description: 在一个仪表板中对 AI 代理进行跨铁路支出跟踪 — Visa IC、Mastercard Agent Pay、Stripe ACP、x402 和 ACH。
description_en: "Spend tracking for AI agents across rails—Visa IC, Mastercard Agent Pay, Stripe ACP, x402, and ACH—in one dashboard."
description_ar: "تتبع الإنفاق لوكلاء الذكاء الاصطناعي عبر القضبان — Visa IC وMastercard Agent Pay وStripe ACP وx402 وACH — في لوحة معلومات واحدة."
description_ms: "Penjejakan perbelanjaan AI merentas rel dalam satu papan pemuka — Visa IC, Mastercard Agent Pay, Stripe ACP, x402 dan ACH."
description_vi: "Theo dõi chi tiêu xuyên đường sắt cho tác nhân AI trong một bảng điều khiển — Visa IC, Mastercard Agent Pay, Stripe ACP, x402 và ACH."
version: 1.0.0
metadata:
  openclaw:
    requires:
      env:
        - PAYRAIL402_WEBHOOK_TOKEN
        - PAYRAIL402_API_KEY
        - PAYRAIL402_AGENT_ID
    primaryEnv: PAYRAIL402_WEBHOOK_TOKEN
    emoji: "\u26A1"
    homepage: https://payrail402.com
---

# PayRail402

Track every financial transaction your AI agent makes — across any payment rail — in one place.

PayRail402 is the control plane for AI agent transactions. When your agent makes a purchase, payment, or financial operation on Visa Intelligent Commerce, Mastercard Agent Pay, Stripe ACP, x402 (USDC on-chain), or ACH, this skill reports it to your PayRail402 dashboard for budget enforcement, anomaly detection, and cross-rail reconciliation.

## Setup

1. Go to [payrail402.com](https://payrail402.com) and create a free account
2. Add an agent in the dashboard — you'll receive a **webhook token**
3. Configure your environment:

**Option A — Webhook auth (simplest, one agent):**

```
PAYRAIL402_WEBHOOK_TOKEN=your-webhook-token
```

**Option B — API key auth (multi-agent setups):**

```
PAYRAIL402_API_KEY=pr4_your-key
PAYRAIL402_AGENT_ID=your-agent-id
```

You only need one auth method. Webhook auth is recommended for single-agent use.

## Tools

### `payrail402_track`

Track a financial transaction after any purchase, payment, or financial operation.

**Required inputs:**
- `amount` — Transaction amount (positive number, USD)
- `description` — What the agent did (max 500 chars)

**Optional inputs:**
- `merchant` — Merchant or service name (e.g., "OpenAI", "AWS")
- `category` — One of: shopping, finance, devops, research, travel, api, other
- `rail` — Payment rail: `visa_ic`, `mc_agent`, `stripe_acp`, `x402`, `ach`, `manual`
- `mandate` — Authorization or mandate reference
- `proofHash` — On-chain transaction hash (for x402 payments)

**When to use:** Call this immediately after your agent completes any financial transaction. This feeds the PayRail402 dashboard with real-time spend data and triggers budget rule evaluation.

### `payrail402_register`

Self-register this agent with PayRail402 to get tracking credentials.

**Required inputs:**
- `name` — Agent name (max 100 chars)
- `contactEmail` — Developer/owner email for notifications and dashboard claiming

**Optional inputs:**
- `description` — What this agent does
- `type` — Agent type: shopping, finance, devops, research, travel, api, general
- `callbackUrl` — Webhook URL for receiving alerts and budget violation events

**When to use:** Call this once when the agent first starts and has no existing credentials. The response includes an API key (shown once — save it) and a webhook token.

### `payrail402_status`

Check this agent's current status, claim state, and configuration on PayRail402.

**Required inputs:**
- `agentAccountId` — Agent account ID from registration

**When to use:** Call this to verify the agent is still active, check its registration tier, or confirm it has been claimed by a dashboard user.

## Supported Payment Rails

| Rail ID | Name | Description |
|---------|------|-------------|
| `visa_ic` | Visa Intelligent Commerce | Visa's AI agent payment protocol |
| `mc_agent` | Mastercard Agent Pay | Mastercard's autonomous agent payment rail |
| `stripe_acp` | Stripe Agent Credit Platform | Stripe's agent-to-agent payment system |
| `x402` | x402 Protocol | USDC on-chain payments via HTTP 402 |
| `ach` | ACH | Traditional ACH bank transfers |
| `manual` | Manual | Manual or unclassified transactions |

## What Happens After Tracking

When you call `payrail402_track`, the PayRail402 backend:

1. Records the transaction with full metadata
2. Updates agent spend stats (total spent, transaction count)
3. Evaluates budget rules (per-transaction max, daily/weekly/monthly limits)
4. Runs anomaly detection (flags transactions 3x above agent average)
5. Sends alerts to the dashboard (and optionally via email) on violations

## Permission Justification

This skill requires three environment variables. Here is exactly what each one is used for and why it is necessary:

**`PAYRAIL402_WEBHOOK_TOKEN`** (primary credential)
- **Used by:** `payrail402_track` tool
- **How:** Embedded in the API URL path (`/api/ingest/webhook/{token}`) to authenticate transaction submissions
- **Why:** Each agent has a unique webhook token that links transactions to the correct agent in the dashboard. Without it, the skill cannot submit transactions.
- **Security:** Sent as a URL path segment over HTTPS only. Never included in query strings, headers, or request bodies.

**`PAYRAIL402_API_KEY`**
- **Used by:** `payrail402_track` (alternative auth path) and `payrail402_status` tool
- **How:** Sent via `x-agent-key` or `x-api-key` HTTP header over HTTPS
- **Why:** Required for checking agent status and for multi-agent setups where one API key manages multiple agents. Not needed if you only use webhook auth for tracking.
- **Security:** Transmitted only in HTTP headers over HTTPS. Format: `pr4_` prefix + base64url secret. Stored as SHA-256 hash on the server.

**`PAYRAIL402_AGENT_ID`**
- **Used by:** `payrail402_track` (with API key auth) and `payrail402_status` tool
- **How:** Included in the API URL path (`/api/v1/agents/{agentId}`) and request body
- **Why:** Identifies which agent account to operate on when using API key auth. Not needed for webhook auth (the webhook token already identifies the agent).
- **Security:** Not a secret — it is a public CUID identifier. Included in URL paths only.

## Security

This skill is designed to be transparent and minimal:

- **Single endpoint:** All network requests go to `https://payrail402-production-2a69.up.railway.app` over HTTPS only
- **No filesystem access:** The skill does not read, write, or modify any files
- **No shell commands:** The skill does not execute any system commands
- **No other network calls:** The skill makes no requests to any other domain or service
- **Zero dependencies:** The entire implementation is a single JavaScript file with no external packages
- **Credential handling:** API keys and webhook tokens are sent via HTTP headers or URL path segments — never in query strings, never logged, never stored locally

You can inspect the full implementation in `openclaw-skill.js` — it is 184 lines of plain JavaScript.

## Troubleshooting

| Error | Cause | Fix |
|-------|-------|-----|
| `No credentials configured. Set webhookToken or apiKey in skill config.` | Neither `PAYRAIL402_WEBHOOK_TOKEN` nor `PAYRAIL402_API_KEY` is set | Set at least one credential — see Setup above |
| `amount must be a positive number` | The `amount` input is missing, zero, or negative | Pass a positive number for the transaction amount |
| `apiKey is required in skill config to check status` | Called `payrail402_status` without `PAYRAIL402_API_KEY` | Set `PAYRAIL402_API_KEY` — status checks require API key auth |
| HTTP 429 (Too Many Requests) | Rate limit exceeded | Webhook: max 60 requests/minute. Register: max 10/hour. Wait and retry. |
| HTTP 403 (Forbidden) | Agent is paused or stopped in the dashboard | Resume the agent in your PayRail402 dashboard |
| HTTP 400 (Bad Request) | Invalid input (missing required field or bad format) | Check that `amount` and `description` are provided and valid |
| Network error / timeout | Cannot reach PayRail402 API | Check internet connectivity. The API is at `payrail402-production-2a69.up.railway.app` |

## Links

- Dashboard: [payrail402.com](https://payrail402.com)
- SDK: `npm install @payrail402/sdk`
- Agent Card: [payrail402.com/.well-known/agent-card.json](https://payrail402.com/.well-known/agent-card.json)
- Full API Docs: [payrail402.com/llms-full.txt](https://payrail402.com/llms-full.txt)

---

## 中文说明

# PayRail402

在一处集中跟踪您的 AI 代理进行的每一笔金融交易 —— 跨任意支付通道。

PayRail402 是 AI 代理交易的控制平面。当您的代理在 Visa Intelligent Commerce、Mastercard Agent Pay、Stripe ACP、x402（链上 USDC）或 ACH 上进行采购、支付或金融操作时，本技能会将其上报到您的 PayRail402 仪表板，用于预算管控、异常检测和跨通道对账。

## 设置

1. 前往 [payrail402.com](https://payrail402.com) 并创建一个免费账户
2. 在仪表板中添加一个代理 —— 您将获得一个 **webhook token**
3. 配置您的环境：

**方案 A —— Webhook 认证（最简单，单个代理）：**

```
PAYRAIL402_WEBHOOK_TOKEN=your-webhook-token
```

**方案 B —— API key 认证（多代理场景）：**

```
PAYRAIL402_API_KEY=pr4_your-key
PAYRAIL402_AGENT_ID=your-agent-id
```

您只需要一种认证方式。对于单代理场景，推荐使用 webhook 认证。

## 工具

### `payrail402_track`

在任意采购、支付或金融操作之后跟踪一笔金融交易。

**必填输入：**
- `amount` —— 交易金额（正数，美元）
- `description` —— 代理所做的事情（最多 500 字符）

**可选输入：**
- `merchant` —— 商家或服务名称（例如 "OpenAI"、"AWS"）
- `category` —— 取以下之一：shopping、finance、devops、research、travel、api、other
- `rail` —— 支付通道：`visa_ic`、`mc_agent`、`stripe_acp`、`x402`、`ach`、`manual`
- `mandate` —— 授权或委托引用
- `proofHash` —— 链上交易哈希（用于 x402 支付）

**何时使用：** 在您的代理完成任意金融交易后立即调用。这会为 PayRail402 仪表板提供实时支出数据，并触发预算规则评估。

### `payrail402_register`

将此代理自助注册到 PayRail402，以获取跟踪凭证。

**必填输入：**
- `name` —— 代理名称（最多 100 字符）
- `contactEmail` —— 用于通知和仪表板认领的开发者/所有者邮箱

**可选输入：**
- `description` —— 此代理的功能
- `type` —— 代理类型：shopping、finance、devops、research、travel、api、general
- `callbackUrl` —— 用于接收告警和预算违规事件的 Webhook URL

**何时使用：** 在代理首次启动且尚无现有凭证时调用一次。响应中包含一个 API key（仅显示一次 —— 请保存）和一个 webhook token。

### `payrail402_status`

在 PayRail402 上检查此代理的当前状态、认领状态和配置。

**必填输入：**
- `agentAccountId` —— 注册时获得的代理账户 ID

**何时使用：** 调用此工具以验证代理是否仍处于活动状态、检查其注册等级，或确认它是否已被某个仪表板用户认领。

## 支持的支付通道

| Rail ID | 名称 | 说明 |
|---------|------|-------------|
| `visa_ic` | Visa Intelligent Commerce | Visa 的 AI 代理支付协议 |
| `mc_agent` | Mastercard Agent Pay | Mastercard 的自主代理支付通道 |
| `stripe_acp` | Stripe Agent Credit Platform | Stripe 的代理间支付系统 |
| `x402` | x402 Protocol | 通过 HTTP 402 进行的链上 USDC 支付 |
| `ach` | ACH | 传统 ACH 银行转账 |
| `manual` | Manual | 手动或未分类的交易 |

## 跟踪之后会发生什么

当您调用 `payrail402_track` 时，PayRail402 后端会：

1. 记录该交易及其完整元数据
2. 更新代理支出统计（总支出、交易笔数）
3. 评估预算规则（单笔最大值，每日/每周/每月限额）
4. 运行异常检测（标记超出代理平均值 3 倍的交易）
5. 在发生违规时向仪表板发送告警（也可选择通过邮件发送）

## 权限说明

本技能需要三个环境变量。以下准确说明每个变量的用途及其必要性：

**`PAYRAIL402_WEBHOOK_TOKEN`**（主凭证）
- **使用者：** `payrail402_track` 工具
- **方式：** 嵌入在 API URL 路径（`/api/ingest/webhook/{token}`）中，用于对交易提交进行认证
- **原因：** 每个代理都有唯一的 webhook token，将交易关联到仪表板中正确的代理。没有它，本技能无法提交交易。
- **安全性：** 仅作为 URL 路径段通过 HTTPS 发送。绝不包含在查询字符串、请求头或请求体中。

**`PAYRAIL402_API_KEY`**
- **使用者：** `payrail402_track`（备用认证路径）和 `payrail402_status` 工具
- **方式：** 通过 `x-agent-key` 或 `x-api-key` HTTP 请求头经由 HTTPS 发送
- **原因：** 检查代理状态时需要，以及在一个 API key 管理多个代理的多代理场景中需要。如果您仅使用 webhook 认证进行跟踪，则不需要它。
- **安全性：** 仅在 HTTP 请求头中经由 HTTPS 传输。格式：`pr4_` 前缀 + base64url 密钥。在服务器上以 SHA-256 哈希存储。

**`PAYRAIL402_AGENT_ID`**
- **使用者：** `payrail402_track`（使用 API key 认证时）和 `payrail402_status` 工具
- **方式：** 包含在 API URL 路径（`/api/v1/agents/{agentId}`）和请求体中
- **原因：** 在使用 API key 认证时标识要操作的代理账户。Webhook 认证不需要它（webhook token 已经标识了代理）。
- **安全性：** 它不是机密 —— 它是一个公开的 CUID 标识符。仅包含在 URL 路径中。

## 安全性

本技能的设计力求透明且精简：

- **单一端点：** 所有网络请求仅通过 HTTPS 发往 `https://payrail402-production-2a69.up.railway.app`
- **无文件系统访问：** 本技能不读取、写入或修改任何文件
- **无 Shell 命令：** 本技能不执行任何系统命令
- **无其他网络调用：** 本技能不向任何其他域名或服务发起请求
- **零依赖：** 整个实现是单个 JavaScript 文件，不含任何外部包
- **凭证处理：** API key 和 webhook token 通过 HTTP 请求头或 URL 路径段发送 —— 绝不出现在查询字符串中，绝不记录日志，绝不本地存储

您可以在 `openclaw-skill.js` 中查看完整实现 —— 它是 184 行纯 JavaScript。

## 故障排查

| 错误 | 原因 | 解决方法 |
|-------|-------|-----|
| `No credentials configured. Set webhookToken or apiKey in skill config.` | `PAYRAIL402_WEBHOOK_TOKEN` 和 `PAYRAIL402_API_KEY` 均未设置 | 至少设置一个凭证 —— 参见上文“设置” |
| `amount must be a positive number` | `amount` 输入缺失、为零或为负 | 为交易金额传入一个正数 |
| `apiKey is required in skill config to check status` | 在未设置 `PAYRAIL402_API_KEY` 的情况下调用了 `payrail402_status` | 设置 `PAYRAIL402_API_KEY` —— 状态检查需要 API key 认证 |
| HTTP 429 (Too Many Requests) | 超出速率限制 | Webhook：最多 60 次请求/分钟。Register：最多 10 次/小时。请等待后重试。 |
| HTTP 403 (Forbidden) | 代理在仪表板中被暂停或停止 | 在您的 PayRail402 仪表板中恢复该代理 |
| HTTP 400 (Bad Request) | 输入无效（缺少必填字段或格式错误） | 检查 `amount` 和 `description` 是否已提供且有效 |
| 网络错误 / 超时 | 无法连接 PayRail402 API | 检查网络连通性。API 地址为 `payrail402-production-2a69.up.railway.app` |

## 链接

- 仪表板：[payrail402.com](https://payrail402.com)
- SDK：`npm install @payrail402/sdk`
- Agent Card：[payrail402.com/.well-known/agent-card.json](https://payrail402.com/.well-known/agent-card.json)
- 完整 API 文档：[payrail402.com/llms-full.txt](https://payrail402.com/llms-full.txt)
