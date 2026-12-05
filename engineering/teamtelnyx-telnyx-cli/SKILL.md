---
name: telnyx-cli
description: |
  Clawdbot 的 Telnyx API 集成。发送短信/电子邮件/WhatsApp 消息、管理电话号码、查询通话记录、调试 Webhooks 以及访问您的 Telnyx 帐户。当您需要通过 CLI 与 Telnyx API 交互、管理电话号码和消息、调试 Webhook 或访问帐户数据时使用。
description_en: "Telnyx API integration for Clawdbot. Send SMS/email/WhatsApp messages, manage phone numbers, query call records, debug webhooks, and access your Telnyx account. Use when you need to interact with Telnyx API via CLI, manage phone numbers and messages, debug webhooks, or access account data."
description_ar: "تكامل Telnyx API مع Clawdbot. إرسال رسائل SMS/البريد الإلكتروني/WhatsApp، وإدارة أرقام الهاتف، والاستعلام عن سجلات المكالمات، وتصحيح أخطاء Webhooks، والوصول إلى حساب Telnyx الخاص بك. استخدمه عندما تحتاج إلى التفاعل مع Telnyx API عبر CLI، أو إدارة أرقام الهاتف والرسائل، أو تصحيح أخطاء Webhook، أو الوصول إلى بيانات الحساب."
description_ms: "Integrasi Telnyx API untuk Clawdbot. Hantar SMS/e-mel/mesej WhatsApp, urus nombor telefon, semak log panggilan, nyahpepijat Webhook dan akses akaun Telnyx anda. Gunakan apabila anda perlu berinteraksi dengan Telnyx API melalui CLI, urus nombor telefon dan mesej, nyahpepijat Webhook atau akses data akaun."
description_vi: "Tích hợp Telnyx API của Clawdbot. Gửi SMS/email/tin nhắn WhatsApp, quản lý số điện thoại, tra cứu lịch sử cuộc gọi, gỡ lỗi Webhook và truy cập tài khoản Telnyx của bạn. Dùng khi bạn cần tương tác với Telnyx API qua CLI, quản lý số điện thoại và tin nhắn, gỡ lỗi Webhook hoặc truy cập dữ liệu tài khoản."
metadata:
  clawdbot:
    emoji: "📞"
    requires:
      bins: ["telnyx"]
      env: []
    notes: "API key stored in ~/.config/telnyx/config.json after 'telnyx auth setup'"
---

# Telnyx CLI

Telnyx API integration for Clawdbot: messaging, phone numbers, webhooks, and account management.

## Setup

### 1. Install CLI

```bash
npm install -g @telnyx/api-cli
```

### 2. Configure API Key

```bash
telnyx auth setup
```

Paste your API key from: https://portal.telnyx.com/#/app/api-keys

Saves to `~/.config/telnyx/config.json` (persistent).

### 3. Verify

```bash
telnyx number list
```

## Commands

| Category | Command | Description |
|----------|---------|-------------|
| **Messaging** | `telnyx message send` | Send SMS/email/WhatsApp |
| | `telnyx message list` | List messages |
| | `telnyx message get` | Get message status |
| **Phone Numbers** | `telnyx number list` | Your phone numbers |
| | `telnyx number search` | Search available numbers |
| | `telnyx number buy` | Purchase a number |
| | `telnyx number release` | Release a number |
| **Calls** | `telnyx call list` | View calls |
| | `telnyx call get` | Get call details |
| **Webhooks** | `telnyx webhook list` | List webhooks |
| | `telnyx debugger list` | View webhook events |
| | `telnyx debugger retry` | Retry failed webhooks |
| **Account** | `telnyx account get` | Account info & balance |

## Usage

### Messaging

```bash
# Send SMS
telnyx message send --from +15551234567 --to +15559876543 --text "Hello!"

# List messages
telnyx message list

# Get status
telnyx message get MESSAGE_ID
```

### Phone Numbers

```bash
# List
telnyx number list

# Search
telnyx number search --country US --npa 415

# Buy
telnyx number buy --number "+15551234567"

# Release
telnyx number release "+15551234567"
```

### Webhooks & Debugging

```bash
# List webhooks
telnyx webhook list

# View failed deliveries
telnyx debugger list --status failed

# Retry failed
telnyx debugger retry EVENT_ID
```

### Account

```bash
# Account info
telnyx account get

# Check balance
telnyx account get --output json | jq '.balance'
```

## Output Formats

```bash
# Table (default)
telnyx number list

# JSON
telnyx number list --output json

# CSV
telnyx number list --output csv
```

## Examples

### Bulk Messaging

```bash
#!/bin/bash
while read phone; do
  telnyx message send --from +15551234567 --to "$phone" --text "Hello!"
  sleep 1  # Rate limiting
done < recipients.txt
```

### Monitor Webhooks

```bash
#!/bin/bash
while true; do
  FAILED=$(telnyx debugger list --status failed --output json | jq '.data | length')
  [ "$FAILED" -gt 0 ] && echo "⚠️  $FAILED failed webhooks"
  sleep 300
done
```

### Export Data

```bash
# CSV export
telnyx call list --limit 1000 --output csv > calls.csv

# JSON export
telnyx number list --output json > numbers.json
```

## Tips

- Rate limit: 100 req/s — add `sleep 1` for bulk operations
- Use `--output json` or `--output csv` to change format
- Get help: `telnyx COMMAND --help` (e.g., `telnyx message --help`)
- API Key location: `~/.config/telnyx/config.json`

## Integration with Clawdbot

```bash
# In cron jobs
0 9 * * * telnyx call list --limit 10 > /tmp/daily-calls.txt

# In heartbeat
telnyx debugger list --status failed

# In scripts
BALANCE=$(telnyx account get --output json | jq '.balance')
echo "Balance: $BALANCE"
```

## Companion Skills

This skill is the primary Telnyx interface. Two companion skills handle account lifecycle steps that this skill cannot:

| Skill | Purpose | Install |
|-------|---------|---------|
| **telnyx-bot-signup** | Create a new account OR sign into an existing one (generates API key) | `clawhub install telnyx-bot-signup` |
| **telnyx-freemium-upgrade** | Upgrade freemium account to professional tier | `clawhub install telnyx-freemium-upgrade` |

> **Note:** `telnyx-bot-signup` handles both signup and signin. The `bot_signup` endpoint accepts both new and existing emails — it sends a magic sign-in link either way. The flow is identical: PoW challenge → email → magic link → session token → API key.

### Pre-flight: Before Any Telnyx Operation

Before executing a Telnyx CLI command, run through this checklist:

```
1. Is `telnyx` CLI installed?
   NO  → npm install -g @telnyx/api-cli

2. Does ~/.config/telnyx/config.json exist with an api_key?
   NO  → Hand off to **telnyx-bot-signup** (see below)
         Works for both new AND existing accounts.

3. Does `telnyx account get` succeed?
   NO (401 auth error)  → API key is invalid/expired.
                           Hand off to **telnyx-bot-signup** to generate a fresh key.
   NO (network error)   → Check connectivity.
   YES                  → Proceed with the requested operation.
```

### When to Hand Off to telnyx-bot-signup

Hand off to the **telnyx-bot-signup** skill when ANY of these are true:

- No API key exists (`~/.config/telnyx/config.json` missing or empty, no `TELNYX_API_KEY` env var)
- API key exists but `telnyx account get` returns 401 (key invalid/expired/revoked)
- User says they lost their API key or can't access the portal
- User wants to create a new Telnyx account

**Do NOT ask whether the user has an account or not.** The `bot_signup` endpoint handles both cases transparently — just ask for their email and proceed.

**What telnyx-bot-signup does:** PoW challenge → submit email → magic sign-in link sent to email → session token → `POST /v2/api_keys` → fresh API key. Works identically for new and existing accounts.

**After signup/signin completes:**

1. Store the returned API key:
   ```bash
   mkdir -p ~/.config/telnyx
   echo '{"api_key":"<KEY_FROM_SIGNUP>"}' > ~/.config/telnyx/config.json
   ```
2. Also export it for the current session:
   ```bash
   export TELNYX_API_KEY="<KEY_FROM_SIGNUP>"
   ```
3. If the account is new, it starts on **freemium** tier. Return here and proceed with the original operation. If it hits a freemium wall, the upgrade flow below will trigger automatically.

### When to Hand Off to telnyx-freemium-upgrade

Hand off to the **telnyx-freemium-upgrade** skill when a CLI command fails with a freemium restriction. Detect these scenarios:

| Trigger | How you see it | Example |
|---------|---------------|---------|
| **Error 10039** | SMS send fails: "destination not verified" | `telnyx message send --to +39... --text "test"` |
| **Error D60** | Voice call fails: "destination not verified" | Outbound call to unverified number |
| **Error 10038** | Feature blocked: "not available on current plan" | Porting, short codes, SIM, managed accounts |
| **Number limit hit** | Second `telnyx number buy` fails | Already have 1 number (freemium max) |
| **Cannot add funds** | Balance top-up or payment method rejected | Freemium accounts cannot add balance |
| **Account inactive/deactivated** | Account shows deactivated due to $0 balance | `telnyx account get` shows inactive status |

**Also trigger proactively** when the user's intent clearly requires professional tier before even making the API call:

| User says | Why it needs upgrade |
|-----------|---------------------|
| "Send SMS to +39..." (international) | Unverified destination (10039) |
| "Port my number from AT&T" | Porting blocked on freemium (10038) |
| "Buy 5 phone numbers" | 1 number limit on freemium |
| "Set up a SIP trunk" | SIP blocked on freemium (10038) |
| "Create a managed account" | Managed accounts blocked (10038) |
| "Add $50 to my balance" | Freemium can't add funds |

Before handing off, check if the upgrade was already attempted:

```
1. Read ~/.telnyx/upgrade.json (cache from the upgrade skill)

2. If decision == "APPROVED"
   → Account is already upgraded. Do NOT hand off.
     Retry the operation directly. If it still fails, the API key
     may need to be refreshed: telnyx auth setup

3. If decision == "REJECTED" and used_methods includes "github_oauth"
   → GitHub method exhausted. Do NOT hand off.
     Tell the user: "Your upgrade was not approved. Contact
     support at https://support.telnyx.com or try LinkedIn
     verification when available."

4. If decision == "PASS_TO_HUMAN"
   → Under manual review. Do NOT hand off.
     Tell the user: "Your upgrade is under review. I'll check
     back periodically." (The upgrade skill's cron job handles this.)

5. If no cache or status is "failed" / "polling_timeout"
   → Hand off to **telnyx-freemium-upgrade**.
```

**After upgrade completes (APPROVED):**

1. Retry the original operation that triggered the upgrade.

2. If the retry still fails with the same error, the API key needs to be refreshed to pick up professional-tier permissions. Use **telnyx-bot-signup** to generate a fresh key (same email, sign-in flow) — this is easier than asking the user to visit the portal.

### Full Lifecycle Flow

```
User: "Send SMS to +393406879636"
│
├── telnyx CLI installed? ──NO──→ npm install -g @telnyx/api-cli
│
├── API key configured? ──NO──→ **telnyx-bot-signup** (ask for email)
│                                 → PoW → magic link → API key
│                                 → Store key → continue
│
├── API key valid? (`telnyx account get`)
│   └── NO (401) → **telnyx-bot-signup** (ask for email)
│                   → PoW → magic link → fresh API key
│                   → Store key → continue
│
├── telnyx message send --from ... --to +39... --text "..."
│   │
│   ├── Success → Done
│   │
│   └── Error 10039 (destination not verified)
│       │
│       ├── Check upgrade cache (~/.telnyx/upgrade.json)
│       │   ├── APPROVED → Retry (key may need refresh)
│       │   ├── REJECTED → Inform user, suggest support
│       │   ├── PASS_TO_HUMAN → Inform user, wait for review
│       │   └── No cache / failed → Continue to upgrade
│       │
│       └── **telnyx-freemium-upgrade** → GitHub verification → poll
│           │
│           ├── APPROVED → retry SMS (key may need refresh via bot-signup)
│           ├── REJECTED → Inform user
│           └── PASS_TO_HUMAN → Cron job polls, notify on resolution
```

### Companion Skill Not Installed

If you need to hand off but the companion skill is not installed:

**telnyx-bot-signup missing:**
> I need to set up your Telnyx API key. Install the signup/signin skill:
> ```
> clawhub install telnyx-bot-signup
> ```
> Or get your API key manually from https://portal.telnyx.com/#/app/api-keys and run `telnyx auth setup`

**telnyx-freemium-upgrade missing:**
> Your account is on the freemium tier, which doesn't support this operation. Install the upgrade skill:
> ```
> clawhub install telnyx-freemium-upgrade
> ```
> Or upgrade manually via https://portal.telnyx.com/#/account/account-levels/upgrade

---

## Troubleshooting

### CLI not found
```bash
npm install -g @telnyx/api-cli
```

### API key not configured
```bash
# Reconfigure
telnyx auth setup

# Or check existing config
cat ~/.config/telnyx/config.json
```

### Connection issues
```bash
# Test connection
telnyx account get
```

## Resources

- Telnyx Docs: https://developers.telnyx.com
- API Portal: https://portal.telnyx.com
- Telnyx CLI: https://github.com/team-telnyx/telnyx-api-cli

---

## 中文说明

# Telnyx CLI

面向 Clawdbot 的 Telnyx API 集成：消息收发、电话号码、Webhook 以及帐户管理。

## 设置

### 1. 安装 CLI

```bash
npm install -g @telnyx/api-cli
```

### 2. 配置 API 密钥

```bash
telnyx auth setup
```

从以下地址粘贴你的 API 密钥：https://portal.telnyx.com/#/app/api-keys

保存到 `~/.config/telnyx/config.json`（持久化）。

### 3. 验证

```bash
telnyx number list
```

## 命令

| 类别 | 命令 | 说明 |
|----------|---------|-------------|
| **消息收发** | `telnyx message send` | 发送 SMS/电子邮件/WhatsApp |
| | `telnyx message list` | 列出消息 |
| | `telnyx message get` | 获取消息状态 |
| **电话号码** | `telnyx number list` | 你的电话号码 |
| | `telnyx number search` | 搜索可用号码 |
| | `telnyx number buy` | 购买号码 |
| | `telnyx number release` | 释放号码 |
| **通话** | `telnyx call list` | 查看通话 |
| | `telnyx call get` | 获取通话详情 |
| **Webhooks** | `telnyx webhook list` | 列出 webhook |
| | `telnyx debugger list` | 查看 webhook 事件 |
| | `telnyx debugger retry` | 重试失败的 webhook |
| **帐户** | `telnyx account get` | 帐户信息与余额 |

## 用法

### 消息收发

```bash
# Send SMS
telnyx message send --from +15551234567 --to +15559876543 --text "Hello!"

# List messages
telnyx message list

# Get status
telnyx message get MESSAGE_ID
```

### 电话号码

```bash
# List
telnyx number list

# Search
telnyx number search --country US --npa 415

# Buy
telnyx number buy --number "+15551234567"

# Release
telnyx number release "+15551234567"
```

### Webhook 与调试

```bash
# List webhooks
telnyx webhook list

# View failed deliveries
telnyx debugger list --status failed

# Retry failed
telnyx debugger retry EVENT_ID
```

### 帐户

```bash
# Account info
telnyx account get

# Check balance
telnyx account get --output json | jq '.balance'
```

## 输出格式

```bash
# Table (default)
telnyx number list

# JSON
telnyx number list --output json

# CSV
telnyx number list --output csv
```

## 示例

### 批量消息

```bash
#!/bin/bash
while read phone; do
  telnyx message send --from +15551234567 --to "$phone" --text "Hello!"
  sleep 1  # Rate limiting
done < recipients.txt
```

### 监控 Webhook

```bash
#!/bin/bash
while true; do
  FAILED=$(telnyx debugger list --status failed --output json | jq '.data | length')
  [ "$FAILED" -gt 0 ] && echo "⚠️  $FAILED failed webhooks"
  sleep 300
done
```

### 导出数据

```bash
# CSV export
telnyx call list --limit 1000 --output csv > calls.csv

# JSON export
telnyx number list --output json > numbers.json
```

## 小贴士

- 速率限制：100 req/s——批量操作时添加 `sleep 1`
- 使用 `--output json` 或 `--output csv` 来更改格式
- 获取帮助：`telnyx COMMAND --help`（例如 `telnyx message --help`）
- API 密钥位置：`~/.config/telnyx/config.json`

## 与 Clawdbot 集成

```bash
# In cron jobs
0 9 * * * telnyx call list --limit 10 > /tmp/daily-calls.txt

# In heartbeat
telnyx debugger list --status failed

# In scripts
BALANCE=$(telnyx account get --output json | jq '.balance')
echo "Balance: $BALANCE"
```

## 配套技能

本技能是主要的 Telnyx 接口。两个配套技能处理本技能无法完成的帐户生命周期步骤：

| 技能 | 用途 | 安装 |
|-------|---------|---------|
| **telnyx-bot-signup** | 创建新帐户或登录已有帐户（生成 API 密钥） | `clawhub install telnyx-bot-signup` |
| **telnyx-freemium-upgrade** | 将免费版帐户升级到专业版 | `clawhub install telnyx-freemium-upgrade` |

> **注意：** `telnyx-bot-signup` 同时处理注册和登录。`bot_signup` 端点同时接受新邮箱和已有邮箱——无论哪种情况都会发送一个魔法登录链接。流程完全相同：PoW 挑战 → 邮件 → 魔法链接 → 会话令牌 → API 密钥。

### 预检：任何 Telnyx 操作之前

在执行 Telnyx CLI 命令之前，请走一遍这个清单：

```
1. Is `telnyx` CLI installed?
   NO  → npm install -g @telnyx/api-cli

2. Does ~/.config/telnyx/config.json exist with an api_key?
   NO  → Hand off to **telnyx-bot-signup** (see below)
         Works for both new AND existing accounts.

3. Does `telnyx account get` succeed?
   NO (401 auth error)  → API key is invalid/expired.
                           Hand off to **telnyx-bot-signup** to generate a fresh key.
   NO (network error)   → Check connectivity.
   YES                  → Proceed with the requested operation.
```

### 何时移交给 telnyx-bot-signup

当以下任一条件为真时，移交给 **telnyx-bot-signup** 技能：

- 不存在 API 密钥（`~/.config/telnyx/config.json` 缺失或为空，且没有 `TELNYX_API_KEY` 环境变量）
- API 密钥存在，但 `telnyx account get` 返回 401（密钥无效/过期/已吊销）
- 用户表示丢失了 API 密钥或无法访问门户
- 用户想要创建一个新的 Telnyx 帐户

**不要询问用户是否已有帐户。** `bot_signup` 端点会透明地处理这两种情况——只需向用户索取邮箱并继续即可。

**telnyx-bot-signup 做的事情：** PoW 挑战 → 提交邮箱 → 魔法登录链接发送至邮箱 → 会话令牌 → `POST /v2/api_keys` → 全新的 API 密钥。对新帐户和已有帐户的处理方式完全相同。

**注册/登录完成之后：**

1. 存储返回的 API 密钥：
   ```bash
   mkdir -p ~/.config/telnyx
   echo '{"api_key":"<KEY_FROM_SIGNUP>"}' > ~/.config/telnyx/config.json
   ```
2. 同时为当前会话导出它：
   ```bash
   export TELNYX_API_KEY="<KEY_FROM_SIGNUP>"
   ```
3. 如果是新帐户，它会从**免费版**开始。回到这里并继续原始操作。如果遇到免费版的限制墙，下面的升级流程会自动触发。

### 何时移交给 telnyx-freemium-upgrade

当某个 CLI 命令因免费版限制而失败时，移交给 **telnyx-freemium-upgrade** 技能。检测以下场景：

| 触发条件 | 你如何看到 | 示例 |
|---------|---------------|---------|
| **错误 10039** | SMS 发送失败："destination not verified" | `telnyx message send --to +39... --text "test"` |
| **错误 D60** | 语音通话失败："destination not verified" | 拨打未验证号码的呼出通话 |
| **错误 10038** | 功能被阻止："not available on current plan" | 携号转网、短码、SIM、托管帐户 |
| **号码上限触达** | 第二次 `telnyx number buy` 失败 | 已拥有 1 个号码（免费版上限） |
| **无法充值** | 余额充值或支付方式被拒绝 | 免费版帐户无法增加余额 |
| **帐户未激活/已停用** | 帐户因 $0 余额显示为已停用 | `telnyx account get` 显示未激活状态 |

**当用户意图在调用 API 之前就明显需要专业版时，也要主动触发**：

| 用户说 | 为何需要升级 |
|-----------|---------------------|
| "Send SMS to +39..."（国际） | 未验证目的地（10039） |
| "Port my number from AT&T" | 免费版阻止携号转网（10038） |
| "Buy 5 phone numbers" | 免费版限制 1 个号码 |
| "Set up a SIP trunk" | 免费版阻止 SIP（10038） |
| "Create a managed account" | 阻止托管帐户（10038） |
| "Add $50 to my balance" | 免费版无法增加资金 |

在移交之前，检查是否已经尝试过升级：

```
1. Read ~/.telnyx/upgrade.json (cache from the upgrade skill)

2. If decision == "APPROVED"
   → Account is already upgraded. Do NOT hand off.
     Retry the operation directly. If it still fails, the API key
     may need to be refreshed: telnyx auth setup

3. If decision == "REJECTED" and used_methods includes "github_oauth"
   → GitHub method exhausted. Do NOT hand off.
     Tell the user: "Your upgrade was not approved. Contact
     support at https://support.telnyx.com or try LinkedIn
     verification when available."

4. If decision == "PASS_TO_HUMAN"
   → Under manual review. Do NOT hand off.
     Tell the user: "Your upgrade is under review. I'll check
     back periodically." (The upgrade skill's cron job handles this.)

5. If no cache or status is "failed" / "polling_timeout"
   → Hand off to **telnyx-freemium-upgrade**.
```

**升级完成之后（APPROVED）：**

1. 重试触发升级的原始操作。

2. 如果重试仍以相同错误失败，则需要刷新 API 密钥以获取专业版权限。使用 **telnyx-bot-signup** 生成一个全新的密钥（相同邮箱，登录流程）——这比让用户去访问门户要简单。

### 完整生命周期流程

```
User: "Send SMS to +393406879636"
│
├── telnyx CLI installed? ──NO──→ npm install -g @telnyx/api-cli
│
├── API key configured? ──NO──→ **telnyx-bot-signup** (ask for email)
│                                 → PoW → magic link → API key
│                                 → Store key → continue
│
├── API key valid? (`telnyx account get`)
│   └── NO (401) → **telnyx-bot-signup** (ask for email)
│                   → PoW → magic link → fresh API key
│                   → Store key → continue
│
├── telnyx message send --from ... --to +39... --text "..."
│   │
│   ├── Success → Done
│   │
│   └── Error 10039 (destination not verified)
│       │
│       ├── Check upgrade cache (~/.telnyx/upgrade.json)
│       │   ├── APPROVED → Retry (key may need refresh)
│       │   ├── REJECTED → Inform user, suggest support
│       │   ├── PASS_TO_HUMAN → Inform user, wait for review
│       │   └── No cache / failed → Continue to upgrade
│       │
│       └── **telnyx-freemium-upgrade** → GitHub verification → poll
│           │
│           ├── APPROVED → retry SMS (key may need refresh via bot-signup)
│           ├── REJECTED → Inform user
│           └── PASS_TO_HUMAN → Cron job polls, notify on resolution
```

### 配套技能未安装

如果你需要移交，但配套技能尚未安装：

**telnyx-bot-signup 缺失：**
> 我需要设置你的 Telnyx API 密钥。请安装注册/登录技能：
> ```
> clawhub install telnyx-bot-signup
> ```
> 或者从 https://portal.telnyx.com/#/app/api-keys 手动获取你的 API 密钥并运行 `telnyx auth setup`

**telnyx-freemium-upgrade 缺失：**
> 你的帐户处于免费版，不支持此操作。请安装升级技能：
> ```
> clawhub install telnyx-freemium-upgrade
> ```
> 或者通过 https://portal.telnyx.com/#/account/account-levels/upgrade 手动升级

---

## 故障排除

### 找不到 CLI
```bash
npm install -g @telnyx/api-cli
```

### API 密钥未配置
```bash
# Reconfigure
telnyx auth setup

# Or check existing config
cat ~/.config/telnyx/config.json
```

### 连接问题
```bash
# Test connection
telnyx account get
```

## 资源

- Telnyx 文档：https://developers.telnyx.com
- API 门户：https://portal.telnyx.com
- Telnyx CLI：https://github.com/team-telnyx/telnyx-api-cli
