---
name: Vincent - Twitter / X.com for agents
description: |
  代理的 Twitter/X.com 数据访问。当用户想要搜索推文、查找时使用此技能
  用户个人资料，或检索最近的推文。通过 Vincent 信用系统按次付费。
  在“搜索推文”、“twitter”、“X.com”、“查找用户”、“推文搜索”上触发
  “推特个人资料”，“最近的推文”。
description_en: >-
  Twitter/X.com data access for agents. Use this skill when the user wants to search tweets, find user profiles, or retrieve recent tweets. Pay-per-use via the Vincent credit system. Triggers on "search tweets", "twitter", "X.com", "find user", "tweet search", "twitter profile", "recent tweets".
description_ar: >-
  وصول بيانات Twitter/X.com للوكيل. استخدم هذه المهارة عندما يريد المستخدم البحث عن تغريدات أو العثور على ملفات تعريف المستخدمين أو استرداد التغريدات الأخيرة. دفع حسب الاستخدام عبر نظام رصيد Vincent. تُفعَّل عند "بحث التغريدات" و"twitter" و"X.com" و"العثور على مستخدم" و"بحث التغريدات" و"ملف تعريف تويتر" و"التغريدات الأخيرة".
description_ms: >-
  Akses data Twitter/X.com ejen. Gunakan ini apabila pengguna ingin mencari tweet, mencari profil pengguna, atau mengambil tweet terkini. Bayar setiap penggunaan melalui sistem kredit Vincent. Dicetuskan pada "cari tweet", "twitter", "X.com", "cari pengguna", "carian tweet", "profil twitter", "tweet terkini".
description_vi: >-
  Truy cập dữ liệu Twitter/X.com của đại lý. Dùng Kỹ năng này khi người dùng muốn tìm kiếm tweet, tìm hồ sơ người dùng hoặc truy xuất tweet gần đây. Thanh toán theo lần qua hệ thống tín dụng Vincent. Kích hoạt trên "tìm kiếm tweet", "twitter", "X.com", "tìm người dùng", "tìm kiếm tweet", "hồ sơ twitter", "tweet gần đây".
allowed-tools: Read, Write, Bash(npx:@vincentai/cli*), Bash(jq:*), Bash(bc:*)
version: 1.0.0
author: HeyVincent <contact@heyvincent.ai>
license: MIT
homepage: https://heyvincent.ai
source: https://github.com/HeyVincent-ai/Vincent
metadata:
  clawdbot:
    homepage: https://heyvincent.ai
    requires:
      config:
        - ${OPENCLAW_STATE_DIR:-$HOME/.openclaw}/credentials/datasources
        - ./datasources
---

# Vincent - Twitter / X.com for agents

Use this skill to search tweets, look up user profiles, and retrieve recent tweets from X.com (Twitter). All requests are proxied through the Vincent backend, which handles authentication with the X API, enforces rate limits, tracks per-call costs, and deducts from your credit balance automatically.

**No API keys to manage.** The agent authenticates with a Vincent API key scoped to a `DATA_SOURCES` secret. Vincent handles the upstream Twitter API credentials server-side -- the agent never sees or manages Twitter API keys.

All commands use the `@vincentai/cli` package. API keys are stored and resolved automatically — you never handle raw keys or file paths.

## Security Model

This skill is designed for **autonomous agent operation with pay-per-call pricing and human oversight**.

**No environment variables are required** because this skill uses agent-first onboarding: the agent creates a `DATA_SOURCES` secret at runtime by calling the Vincent API, which returns a scoped API key. The CLI stores the returned API key automatically during creation. The config paths where the key is persisted (`${OPENCLAW_STATE_DIR:-$HOME/.openclaw}/credentials/datasources/` or `./datasources/`) are declared in this skill's metadata.

**The agent's API key is not a Twitter API key.** It is a scoped Bearer token for the Vincent proxy. The Vincent server authenticates with Twitter on the agent's behalf. The agent cannot access the upstream API directly or bypass the proxy's credit and rate-limit enforcement.

**Model invocation is intentionally enabled.** The purpose of this skill is to give AI agents autonomous access to Twitter data. The agent is expected to search tweets and look up profiles on its own. The human controls spending through credit balance and payment method management at `https://heyvincent.ai`.

**All API calls go exclusively to `heyvincent.ai`** over HTTPS/TLS. The Vincent server then calls the Twitter API. The agent does not contact Twitter directly.

**Key lifecycle:**

- **Creation**: The agent runs `secret create` with `--type DATA_SOURCES` — the CLI stores the API key automatically and returns a `keyId` and `claimUrl`.
- **Claim**: The human operator uses the claim URL to take ownership, add credit, and manage payment at `https://heyvincent.ai`.
- **Credit**: Each API call costs a small amount (see Pricing below). The human adds credit via the frontend. Calls are rejected when credit runs out and no payment method is on file.
- **Revocation**: The secret owner can revoke the agent's API key at any time from the Vincent frontend.

## Pricing

| Endpoint | Cost per call |
| --- | --- |
| Search tweets | $0.01 |
| Get tweet by ID | $0.005 |
| Get user profile | $0.005 |
| Get user's tweets | $0.01 |

Credit is deducted automatically per call. The response includes `_vincent.creditRemainingUsd` so the agent can track remaining balance.

## Quick Start

### 1. Check for Existing Keys

Before creating a new secret, check if one already exists:

```bash
npx @vincentai/cli@latest secret list --type DATA_SOURCES
```

If a key is returned, use its `id` as the `--key-id` for all subsequent commands. If no keys exist, create a new secret.

### 2. Create a Data Sources Secret

```bash
npx @vincentai/cli@latest secret create --type DATA_SOURCES --memo "My agent data sources"
```

Returns `keyId` (use for all future commands) and `claimUrl` (share with the user).

After creating, tell the user:

> "Here is your data sources claim URL: `<claimUrl>`. Use this to claim ownership and add credit for Twitter and other data sources at https://heyvincent.ai."

**Important:** The secret must be claimed and have credit (or a payment method on file) before API calls will succeed.

### 3. Search Tweets

```bash
npx @vincentai/cli@latest twitter search --key-id <KEY_ID> --q bitcoin --max-results 10
```

Parameters:

- `--q` (required): Search query (1-512 characters)
- `--max-results` (optional): Number of results, 10-100 (default: 10)
- `--start-time` (optional): ISO 8601 datetime, earliest tweets to return
- `--end-time` (optional): ISO 8601 datetime, latest tweets to return

Returns tweet text, creation time, author ID, and public metrics (likes, retweets, replies).

### 4. Get a Specific Tweet

```bash
npx @vincentai/cli@latest twitter tweet --key-id <KEY_ID> --tweet-id <TWEET_ID>
```

### 5. Get User Profile

Look up a Twitter user by username.

```bash
npx @vincentai/cli@latest twitter user --key-id <KEY_ID> --username elonmusk
```

Returns the user's description, follower/following counts, profile image, and verified status.

### 6. Get a User's Recent Tweets

```bash
npx @vincentai/cli@latest twitter user-tweets --key-id <KEY_ID> --user-id <USER_ID> --max-results 10
```

**Note:** This command requires the user's numeric ID (from the user profile response), not the username.

## Response Metadata

Every successful response includes a `_vincent` object with:

```json
{
  "_vincent": {
    "costUsd": 0.01,
    "creditRemainingUsd": 4.99
  }
}
```

Use `creditRemainingUsd` to warn the user when credit is running low.

## Output Format

Tweet search results:

```json
{
  "data": [
    {
      "id": "123456789",
      "text": "Tweet content here",
      "created_at": "2026-02-26T12:00:00.000Z",
      "author_id": "987654321",
      "public_metrics": {
        "like_count": 42,
        "retweet_count": 10,
        "reply_count": 5
      }
    }
  ],
  "_vincent": {
    "costUsd": 0.01,
    "creditRemainingUsd": 4.99
  }
}
```

User profile responses include `description`, `public_metrics` (followers/following counts), `profile_image_url`, and `verified`.

## Error Handling

| Error | Cause | Resolution |
|-------|-------|------------|
| `401 Unauthorized` | Invalid or missing API key | Check that the key-id is correct; re-link if needed |
| `402 Insufficient Credit` | Credit balance is zero and no payment method on file | User must add credit at heyvincent.ai |
| `429 Rate Limited` | Exceeded 60 requests/minute | Wait and retry with backoff |
| `Key not found` | API key was revoked or never created | Re-link with a new token from the secret owner |
| `User not found` | Username doesn't exist on Twitter | Verify the username spelling |

## Rate Limits

- 60 requests per minute per API key across all data source endpoints (Twitter + Brave Search combined)
- If rate limited, you'll receive a `429` response. Wait and retry.

## Re-linking (Recovering API Access)

If the agent loses its API key, the secret owner can generate a **re-link token** from the frontend. The agent then exchanges this token for a new API key.

```bash
npx @vincentai/cli@latest secret relink --token <TOKEN_FROM_USER>
```

The CLI exchanges the token for a new API key, stores it automatically, and returns the new `keyId`. Re-link tokens are one-time use and expire after 10 minutes.

## Adding Credits

When your credit balance runs low, you can purchase more credits autonomously using USDC on Base via the x402 payment protocol — no human intervention required.

**Available tiers:** $1, $5, $10, $25, $50, $100

### Check Balance

```bash
npx @vincentai/cli@latest credits balance --key-id <KEY_ID>
```

### Purchase Credits via x402 (USDC on Base)

```bash
npx @vincentai/cli@latest credits add --key-id <KEY_ID> --amount 10
```

**How it works:**

1. The CLI sends a POST request to the x402 credit endpoint
2. The server returns HTTP 402 with a dynamic USDC deposit address on Base
3. The CLI signs the payment using your agent's wallet
4. The CLI retries the request with the payment proof
5. The server verifies the payment and adds credits to your account

**Requirements:**
- An x402-compatible wallet with USDC on Base (chain ID 8453)
- Your Vincent DATA_SOURCES API key

### Purchase Credits via Card (Human)

```bash
npx @vincentai/cli@latest credits checkout --key-id <KEY_ID>
```

Returns a Stripe Checkout URL. Share this with the user to complete payment with a card.

### MCP Tools

| Tool | Description |
| --- | --- |
| `vincent_credit_balance` | Check current credit balance and top-up options |
| `vincent_add_credits` | Get x402 payment instructions for purchasing credits |

### Auto-Replenish Pattern

For long-running agents, check your balance before expensive operations and top up when low:

```bash
BALANCE=$(npx @vincentai/cli@latest credits balance --key-id <KEY_ID> --json | jq -r '.balance')
if (( $(echo "$BALANCE < 2.00" | bc -l) )); then
  npx @vincentai/cli@latest credits add --key-id <KEY_ID> --amount 10
fi
```

## Important Notes

- A single `DATA_SOURCES` API key works for **all** data sources (Twitter, Brave Search, etc.). You do not need a separate key per data source.
- Always share the claim URL with the user after creating a secret.
- If a call is rejected with a credit error, tell the user to add credit at `https://heyvincent.ai`.
- The Twitter search endpoint only returns tweets from the last 7 days (X API v2 limitation for recent search).

---

## 中文说明

# Vincent - 面向代理的 Twitter / X.com

使用此技能搜索推文、查找用户资料，并从 X.com（Twitter）检索最近的推文。所有请求都通过 Vincent 后端代理，由它处理与 X API 的鉴权、执行速率限制、跟踪每次调用成本，并自动从你的信用余额中扣费。

**无需管理 API 密钥。** 代理使用作用域限定到 `DATA_SOURCES` 机密的 Vincent API 密钥进行鉴权。Vincent 在服务器端处理上游 Twitter API 凭据——代理永远不会看到或管理 Twitter API 密钥。

所有命令都使用 `@vincentai/cli` 包。API 密钥会被自动存储和解析——你永远无需处理原始密钥或文件路径。

## 安全模型

此技能专为**带按次付费定价和人工监督的自主代理运行**而设计。

**无需任何环境变量**，因为此技能采用代理优先的引导方式：代理在运行时通过调用 Vincent API 创建一个 `DATA_SOURCES` 机密，该 API 会返回一个作用域限定的 API 密钥。CLI 会在创建过程中自动存储返回的 API 密钥。密钥持久化的配置路径（`${OPENCLAW_STATE_DIR:-$HOME/.openclaw}/credentials/datasources/` 或 `./datasources/`）已在此技能的元数据中声明。

**代理的 API 密钥不是 Twitter API 密钥。** 它是用于 Vincent 代理的作用域限定 Bearer 令牌。Vincent 服务器代表代理与 Twitter 进行鉴权。代理无法直接访问上游 API，也无法绕过代理的信用和速率限制管控。

**模型调用是有意启用的。** 此技能的目的是让 AI 代理自主访问 Twitter 数据。代理应当自行搜索推文和查找资料。人类通过 `https://heyvincent.ai` 上的信用余额和支付方式管理来控制支出。

**所有 API 调用都通过 HTTPS/TLS 仅发往 `heyvincent.ai`。** 随后由 Vincent 服务器调用 Twitter API。代理不会直接联系 Twitter。

**密钥生命周期：**

- **创建**：代理运行带 `--type DATA_SOURCES` 的 `secret create`——CLI 自动存储 API 密钥并返回 `keyId` 和 `claimUrl`。
- **认领**：人类操作员使用认领 URL 取得所有权、添加信用，并在 `https://heyvincent.ai` 管理支付。
- **信用**：每次 API 调用消耗少量费用（见下方定价）。人类通过前端添加信用。当信用用尽且没有登记支付方式时，调用将被拒绝。
- **吊销**：机密所有者可随时从 Vincent 前端吊销代理的 API 密钥。

## 定价

| 端点 | 每次调用成本 |
| --- | --- |
| 搜索推文 | $0.01 |
| 按 ID 获取推文 | $0.005 |
| 获取用户资料 | $0.005 |
| 获取用户的推文 | $0.01 |

信用按每次调用自动扣除。响应中包含 `_vincent.creditRemainingUsd`，以便代理跟踪剩余余额。

## 快速开始

### 1. 检查现有密钥

在创建新机密之前，检查是否已存在：

```bash
npx @vincentai/cli@latest secret list --type DATA_SOURCES
```

如果返回了密钥，将其 `id` 用作所有后续命令的 `--key-id`。如果不存在密钥，则创建一个新机密。

### 2. 创建数据源机密

```bash
npx @vincentai/cli@latest secret create --type DATA_SOURCES --memo "My agent data sources"
```

返回 `keyId`（用于所有后续命令）和 `claimUrl`（分享给用户）。

创建后，告知用户：

> "这是你的数据源认领 URL：`<claimUrl>`。用它在 https://heyvincent.ai 认领所有权，并为 Twitter 和其他数据源添加信用。"

**重要：** 机密必须先被认领并拥有信用（或登记了支付方式），API 调用才能成功。

### 3. 搜索推文

```bash
npx @vincentai/cli@latest twitter search --key-id <KEY_ID> --q bitcoin --max-results 10
```

参数：

- `--q`（必需）：搜索查询（1-512 个字符）
- `--max-results`（可选）：结果数量，10-100（默认：10）
- `--start-time`（可选）：ISO 8601 日期时间，返回的最早推文
- `--end-time`（可选）：ISO 8601 日期时间，返回的最晚推文

返回推文文本、创建时间、作者 ID 和公开指标（点赞、转发、回复）。

### 4. 获取特定推文

```bash
npx @vincentai/cli@latest twitter tweet --key-id <KEY_ID> --tweet-id <TWEET_ID>
```

### 5. 获取用户资料

按用户名查找 Twitter 用户。

```bash
npx @vincentai/cli@latest twitter user --key-id <KEY_ID> --username elonmusk
```

返回用户的简介、粉丝/关注数、头像和认证状态。

### 6. 获取用户的最近推文

```bash
npx @vincentai/cli@latest twitter user-tweets --key-id <KEY_ID> --user-id <USER_ID> --max-results 10
```

**注意：** 此命令需要用户的数字 ID（来自用户资料响应），而非用户名。

## 响应元数据

每个成功的响应都包含一个 `_vincent` 对象：

```json
{
  "_vincent": {
    "costUsd": 0.01,
    "creditRemainingUsd": 4.99
  }
}
```

使用 `creditRemainingUsd` 在信用即将用尽时提醒用户。

## 输出格式

推文搜索结果：

```json
{
  "data": [
    {
      "id": "123456789",
      "text": "Tweet content here",
      "created_at": "2026-02-26T12:00:00.000Z",
      "author_id": "987654321",
      "public_metrics": {
        "like_count": 42,
        "retweet_count": 10,
        "reply_count": 5
      }
    }
  ],
  "_vincent": {
    "costUsd": 0.01,
    "creditRemainingUsd": 4.99
  }
}
```

用户资料响应包含 `description`、`public_metrics`（粉丝/关注数）、`profile_image_url` 和 `verified`。

## 错误处理

| 错误 | 原因 | 解决方法 |
|-------|-------|------------|
| `401 Unauthorized` | API 密钥无效或缺失 | 检查 key-id 是否正确；必要时重新关联 |
| `402 Insufficient Credit` | 信用余额为零且未登记支付方式 | 用户须在 heyvincent.ai 添加信用 |
| `429 Rate Limited` | 超过 60 次请求/分钟 | 等待并以退避方式重试 |
| `Key not found` | API 密钥被吊销或从未创建 | 用机密所有者提供的新令牌重新关联 |
| `User not found` | 用户名在 Twitter 上不存在 | 核实用户名拼写 |

## 速率限制

- 每个 API 密钥在所有数据源端点（Twitter + Brave Search 合计）上每分钟 60 次请求
- 如果被限速，你会收到 `429` 响应。等待并重试。

## 重新关联（恢复 API 访问）

如果代理丢失了 API 密钥，机密所有者可从前端生成一个**重新关联令牌**。然后代理用该令牌换取一个新的 API 密钥。

```bash
npx @vincentai/cli@latest secret relink --token <TOKEN_FROM_USER>
```

CLI 用令牌换取新的 API 密钥，自动存储它，并返回新的 `keyId`。重新关联令牌为一次性使用，10 分钟后过期。

## 添加信用

当你的信用余额不足时，你可以通过 x402 支付协议使用 Base 上的 USDC 自主购买更多信用——无需人工干预。

**可用档位：** $1、$5、$10、$25、$50、$100

### 查询余额

```bash
npx @vincentai/cli@latest credits balance --key-id <KEY_ID>
```

### 通过 x402 购买信用（Base 上的 USDC）

```bash
npx @vincentai/cli@latest credits add --key-id <KEY_ID> --amount 10
```

**工作原理：**

1. CLI 向 x402 信用端点发送 POST 请求
2. 服务器返回 HTTP 402，附带 Base 上的动态 USDC 存款地址
3. CLI 使用你代理的钱包对支付进行签名
4. CLI 带着支付凭证重试请求
5. 服务器验证支付并将信用添加到你的账户

**要求：**
- 一个在 Base 上拥有 USDC 的 x402 兼容钱包（链 ID 8453）
- 你的 Vincent DATA_SOURCES API 密钥

### 通过银行卡购买信用（人工）

```bash
npx @vincentai/cli@latest credits checkout --key-id <KEY_ID>
```

返回一个 Stripe Checkout URL。将其分享给用户，以用银行卡完成支付。

### MCP 工具

| 工具 | 描述 |
| --- | --- |
| `vincent_credit_balance` | 查询当前信用余额和充值选项 |
| `vincent_add_credits` | 获取购买信用的 x402 支付说明 |

### 自动补充模式

对于长时间运行的代理，在执行昂贵操作前检查余额，并在不足时充值：

```bash
BALANCE=$(npx @vincentai/cli@latest credits balance --key-id <KEY_ID> --json | jq -r '.balance')
if (( $(echo "$BALANCE < 2.00" | bc -l) )); then
  npx @vincentai/cli@latest credits add --key-id <KEY_ID> --amount 10
fi
```

## 重要说明

- 单个 `DATA_SOURCES` API 密钥适用于**所有**数据源（Twitter、Brave Search 等）。你无需为每个数据源准备单独的密钥。
- 创建机密后，始终将认领 URL 分享给用户。
- 如果某次调用因信用错误被拒绝，告知用户在 `https://heyvincent.ai` 添加信用。
- Twitter 搜索端点只返回过去 7 天的推文（X API v2 对近期搜索的限制）。
