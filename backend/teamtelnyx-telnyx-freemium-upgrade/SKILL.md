---
name: telnyx-freemium-upgrade
description: 自动将 Telnyx 帐户从免费增值升级到专业级别
description_en: "Automatically upgrade your Telnyx account from Freemium to Professional level"
description_ar: "قم بترقية حساب Telnyx الخاص بك تلقائيًا من Freemium إلى المستوى الاحترافي"
description_ms: "Naik taraf akaun Telnyx secara automatik daripada freemium ke peringkat pro"
description_vi: "Tự động nâng cấp tài khoản Telnyx từ gói miễn phí lên cấp chuyên nghiệp"
metadata: {"openclaw":{"emoji":"⬆️","requires":{"bins":["gh","python3"],"env":[]},"primaryEnv":"TELNYX_API_KEY","notes":"API key resolved from TELNYX_API_KEY env var or ~/.config/telnyx/config.json"}}
---

# Telnyx Professional Upgrade Skill

## Companion Skills

This skill depends on **telnyx-bot-signup** for API key generation and refresh. If no Telnyx API key is available, or if the key needs to be refreshed after a successful upgrade, use `telnyx-bot-signup` to obtain one. The `bot_signup` endpoint handles both new and existing accounts — just provide the user's email.

| Skill | When needed | Install |
|-------|------------|---------|
| **telnyx-bot-signup** | No API key available, or key refresh needed post-upgrade | `clawhub install telnyx-bot-signup` |

---

## When to Activate

This skill triggers when the bot encounters a **freemium-blocked operation**. Activate when ANY of these conditions occur:

### Automatic Triggers (API Error Codes)

| Error Code | Context | Meaning |
|------------|---------|---------|
| `10039` | SMS send | Destination not verified (freemium restriction) |
| `D60` | Voice call | Destination not verified (freemium restriction) |
| `10038` | Various | Feature not available on current plan (porting, short codes, number lookup, SIM, managed accounts, etc.) |

### Heuristic Triggers (Capacity Limits)

- Phone number order fails after the first purchase (1 number limit)
- Balance/credit check returns low available credit ($10 ceiling)
- **Inability to add funds / top up balance** — freemium accounts cannot add balance or payment methods. If the bot encounters an error when trying to add funds, check account tier, or top up, and the account is freemium, this is a strong signal that an upgrade is needed.
- Account shows as "inactive" or "deactivated" due to $0 balance on freemium tier

### Explicit Triggers

- User requests an upgrade: "upgrade my account", "I need professional tier"
- Bot needs a non-freemium feature: "send SMS to unverified number", "port a number", "create a managed account"
- User or bot tries to add balance/payment and is blocked by freemium restrictions

---

## Verification Methods

Two verification methods are available. Each can only be used once per account.

| Method | Flag | Browser? | Best for |
|--------|------|----------|----------|
| **GitHub** | `--github-token <TOKEN>` | No (automated) | Users with `gh` CLI installed |
| **LinkedIn** | `--linkedin` | Yes (OAuth consent) | Users without GitHub, or after GitHub rejection |

### Method Selection Decision Tree

```
Which method to try?
├── Check ~/.telnyx/upgrade.json cache
│   ├── decision: APPROVED → Already upgraded, skip
│   ├── decision: PASS_TO_HUMAN → Under review, don't retry
│   └── decision: REJECTED or no cache → Continue
│
├── Check used_methods in cache or status endpoint
│   ├── github_oauth NOT used → Try GitHub first (automated, no browser)
│   ├── github_oauth used, linkedin_oauth NOT used → Try LinkedIn
│   └── Both used → Both methods exhausted, contact support
│
└── No preference → Try GitHub first (faster, no browser needed)
```

### LinkedIn Verification Method

**When to use:** User has no GitHub account, GitHub method was REJECTED, or user prefers LinkedIn.

**Flow:**
```
1. python3 {baseDir}/scripts/evaluate-upgrade.py --linkedin
   → Returns { action: "open_url", url: "<linkedin_oauth_url>" }

2. Present the URL to the user:
   "To verify your identity, please open this link and sign in with LinkedIn:
    <url>
    After authorizing, you can close the browser tab."

3. The script polls automatically. When the evaluation completes, it outputs
   the result JSON (same format as GitHub).

4. Handle outcome: APPROVED / REJECTED / PASS_TO_HUMAN (same as GitHub)
```

**Notification templates for LinkedIn URL:**

**Telegram:**
```
🔗 Telnyx Account Upgrade — LinkedIn Verification

I need to verify your identity via LinkedIn to upgrade your Telnyx account. This is a one-time step.

👉 Open: <URL>
⏰ Link expires in 10 minutes

Sign in with your LinkedIn account when prompted. After authorizing, you can close the tab.
```

**Slack:**
```
:link: *Telnyx Account Upgrade — LinkedIn Verification*

I need to verify your identity via LinkedIn to upgrade your Telnyx account. This is a one-time step.

:point_right: <URL|Open LinkedIn Verification>
:timer_clock: Link expires in 10 minutes

Sign in with your LinkedIn account when prompted. After authorizing, you can close the tab.
```

---

## Pre-flight Checks (ALWAYS do these first)

Before submitting a new evaluation:

### 1. Check Local Cache

Read `~/.telnyx/upgrade.json`. If it exists:

- **`decision: "APPROVED"`** → Skip evaluation entirely. The account is already upgraded. Retry the blocked operation directly.
- **`decision: "PASS_TO_HUMAN"`** → Re-poll the status endpoint with the cached `evaluation_id` to check if a decision was made. Do NOT submit a new evaluation.
- **`decision: "REJECTED"`** → Check `used_methods`:
  - Only `github_oauth` used → Try LinkedIn: `python3 {baseDir}/scripts/evaluate-upgrade.py --linkedin`
  - Only `linkedin_oauth` used → Try GitHub: `python3 {baseDir}/scripts/evaluate-upgrade.py --github-token <TOKEN>`
  - Both used → All methods exhausted. Contact support.
- **`status: "polling_timeout"`** → Re-poll the cached `evaluation_id`. The evaluation may have completed server-side.

### 2. Check `used_methods` via Status Endpoint

If no cache or cache is stale, poll `GET /v2/account/upgrade-request-status/{evaluation_id}` (if you have an evaluation_id) or check the latest evaluation. Check which methods have been used and follow the decision tree above.

---

## Token Type Detection and Handling

Run `{baseDir}/scripts/check-gh-auth.sh` to get token info. Handle based on `token_type`:

### `ghs_` (GitHub App Installation Token) → ABORT

These tokens represent a GitHub App, NOT a human user. Cannot verify human identity.

**Tell the user:**
> Your GitHub CLI is authenticated with a GitHub App installation token (commonly used in CI/CD environments). This token type cannot access user profile data needed for identity verification.
>
> To proceed, please authenticate with your personal GitHub account:
> ```
> gh auth login --web
> ```
> This will not affect your CI/CD workflows — gh supports multiple accounts.

**STOP** — wait for user to re-authenticate, then retry.

### `github_pat_` (Fine-grained PAT) → WARN and PROCEED

Fine-grained PATs have limited API access: `/user/orgs` returns empty, no GraphQL support. Evaluation will have degraded data.

**Tell the user:**
> Your GitHub CLI is using a fine-grained personal access token. Some profile data (organizations, GraphQL contributions) may be unavailable, which could affect your evaluation. For best results, run `gh auth login --web` to use a standard OAuth token.

**PROCEED** with the token anyway — the evaluator handles partial data.

### `gho_` or `ghp_` (OAuth / Classic PAT) → CHECK SCOPES and PROCEED

These are compatible token types. Check scopes and refresh if needed.

---

## Scope Check and Refresh

Required scopes: `user`, `read:org`

If `check-gh-auth.sh` returns `missing_scopes` that is non-empty:

1. Run `{baseDir}/scripts/refresh-gh-scopes.sh`
2. Check the output:
   - `success: true` → scopes refreshed without browser interaction. Continue to submission.
   - `requires_browser: true` + `success: false` → the `device_code`, `verification_uri`, and `pid` fields are returned. Deliver the device code to the user via the **Notification Decision Tree** below.
3. After the user authorizes, run `{baseDir}/scripts/wait-for-auth.sh` to confirm the refresh completed:
   - `success: true` → scopes refreshed. Continue to submission.
   - `success: false` → device code expired or authorization was denied. Retry from step 1 (max 3 times).

   You can also pass the PID directly: `bash {baseDir}/scripts/wait-for-auth.sh --pid <PID>`

---

## Notification Decision Tree (Scope Refresh)

When the bot needs a scope refresh or token acquisition:

```
START: Bot needs GitHub scope refresh
│
├── Is `gh` installed?
│   ├── NO → Notify user: "Install gh: https://cli.github.com"
│   │        OR offer manual PAT creation via github.com/settings/tokens
│   │        INTERVENTION: MEDIUM
│   │
│   └── YES → Check token type (prefix)
│       │
│       ├── ghs_ (installation) → ABORT
│       │   Notify user: "Need personal GitHub auth, not CI/CD token"
│       │   INTERVENTION: MEDIUM
│       │
│       ├── github_pat_ (fine-grained) → WARN, proceed with degraded data
│       │   Cannot refresh scopes on PATs → proceed as-is
│       │   INTERVENTION: ZERO (but evaluation has less data)
│       │
│       └── gho_ / ghp_ (OAuth / classic PAT) → Check scopes
│           │
│           ├── Scopes OK → PROCEED directly to upgrade evaluation
│           │   INTERVENTION: ZERO
│           │
│           └── Scopes missing → Need refresh
│               │
│               └── Send device code to user's active channel
│                   │
│                   ├── User reachable on Telegram/Slack/etc?
│                   │   ├── YES → Send code + link (see Cross-Channel Notification)
│                   │   │   INTERVENTION: MINIMAL (user taps link, enters code)
│                   │   │
│                   │   └── NO (offline) → Save state + heartbeat
│                   │       INTERVENTION: DEFERRED
```

### Cross-Channel Notification (Minimal Intervention)

Parse the device code from `refresh-gh-scopes.sh` output (`device_code` and `verification_uri` fields).

Send to the user's active channel:

**Telegram:**
```
🔑 Telnyx Account Upgrade

I need to verify your GitHub identity to upgrade your Telnyx account from freemium to professional tier. This is a one-time step.

👉 Visit: https://github.com/login/device
📝 Enter code: <DEVICE_CODE>
⏰ Expires in 15 minutes

Tap the link above to open in your browser. You must be logged into GitHub.
```

**Slack:**
```
:key: *Telnyx Account Upgrade*

I need to verify your GitHub identity to upgrade your Telnyx account. This is a one-time step.

:point_right: <https://github.com/login/device|Open GitHub Device Authorization>
:pencil: Enter code: `<DEVICE_CODE>`
:timer_clock: Expires in 15 minutes

You must be logged into GitHub in your browser.
```

**SMS (last resort):**
```
Telnyx upgrade: enter code <DEVICE_CODE> at github.com/login/device within 15 min. Must be logged into GitHub.
```

Use the user's **last active channel** (check OpenClaw config at `~/.openclaw/openclaw.json`). Priority: Telegram > Slack > SMS.

### Deferred (User Offline)

If the user is unreachable:

1. Save state to `~/.telnyx/upgrade.json`:
   ```json
   {
     "pending_action": "scope_refresh",
     "reason": "missing_scopes",
     "required_scopes": ["user", "read:org"],
     "queued_at": "<ISO_TIMESTAMP>",
     "original_task": "<description of what triggered the upgrade>"
   }
   ```

2. On user return (next message to bot), respond:
   > Before we continue, I need to upgrade your Telnyx account to use [requested feature]. This requires a one-time GitHub verification. Ready to proceed?

---

## Proactive Upgrade (Optional)

On first Telnyx API interaction or skill load, the bot MAY proactively check the account tier:

1. If freemium and no prior attempt:
   - If `gho_` token with `user` scope already present → start upgrade silently in background. Notify user only on completion.
   - If scopes missing but token compatible → offer: "I notice you're on Telnyx's freemium tier. Some features you might need require an upgrade. I can handle this now (takes ~2 min, needs GitHub verification) or we can do it later when you actually need it. Want me to proceed?"
   - If `gh` not installed or `ghs_` token → queue for later, don't interrupt.
2. If prior APPROVED → no action needed.
3. If prior REJECTED → inform only when user hits a freemium wall.
4. If prior PASS_TO_HUMAN → re-poll silently.

### Intent Analysis (Before API Call)

The bot can analyze the user's intent before making a Telnyx API call to proactively trigger the upgrade:

| User says | Bot infers | Action |
|-----------|-----------|--------|
| "Send SMS to +1-555-123-4567" | Will need non-freemium (unverified destination) | Check tier → pre-upgrade if needed |
| "Port my number from AT&T" | Will need non-freemium (porting blocked) | Check tier → pre-upgrade if needed |
| "Buy 5 phone numbers" | Will need non-freemium (1 number limit) | Check tier → pre-upgrade if needed |
| "Set up a SIP trunk" | Will need non-freemium (SIM/SIP blocked) | Check tier → pre-upgrade if needed |
| "Create a managed account" | Will need non-freemium (10038) | Check tier → pre-upgrade if needed |
| "Check my balance" | Freemium OK | No action |
| "Buy a phone number" | Freemium OK (1st number) | No action |

---

## API Key Resolution

The Telnyx API key is resolved in this order:

1. **`TELNYX_API_KEY` environment variable** — checked first
2. **`~/.config/telnyx/config.json`** — fallback (written by `telnyx auth setup` from the telnyx-cli skill)

To read from the config file:

```bash
API_KEY="${TELNYX_API_KEY:-$(python3 -c "import json; print(json.load(open('$HOME/.config/telnyx/config.json'))['api_key'])" 2>/dev/null || echo '')}"
```

If neither source has a key, hand off to the **telnyx-bot-signup** skill to generate one. The `bot_signup` endpoint works for both new and existing accounts — it sends a magic sign-in link to the user's email and produces a fresh API key. If `telnyx-bot-signup` is not installed:

> No Telnyx API key found. Install the signup skill (`clawhub install telnyx-bot-signup`) or set the `TELNYX_API_KEY` environment variable.

---

## Submission and Polling

### GitHub Method

Once the GitHub token is ready:

1. Resolve the Telnyx API key (see **API Key Resolution** above).
2. Run `{baseDir}/scripts/get-gh-token.sh` to extract the GitHub token.
3. Run `{baseDir}/scripts/evaluate-upgrade.py --github-token <TOKEN> --api-key <API_KEY>`
4. The script handles: submission → polling (every 5s, max 120s) → caching → structured output.

### LinkedIn Method

1. Resolve the Telnyx API key (see **API Key Resolution** above).
2. Run `{baseDir}/scripts/evaluate-upgrade.py --linkedin --api-key <API_KEY>`
3. The script outputs an `open_url` action with the LinkedIn OAuth URL.
4. Present the URL to the user (see notification templates above).
5. The script automatically polls for the evaluation to appear and complete.
6. Output is the same JSON format as the GitHub method.

---

## Response Templates (Per Outcome)

### APPROVED

> Your Telnyx account has been upgraded to the professional tier! Retrying your request...

Then retry the original blocked operation. If the retry still fails with the same error, the API key needs to be refreshed to pick up professional-tier permissions. Use **telnyx-bot-signup** to generate a fresh key (same email, sign-in flow) rather than asking the user to visit the portal.

### REJECTED

Check the `used_methods` and `next_steps` fields in the script output:

- **GitHub only used** → Offer LinkedIn:
  > Your GitHub-based upgrade was not approved. I can try verifying your identity via LinkedIn instead. This requires opening a link in your browser. Want me to proceed?

- **LinkedIn only used** → Offer GitHub:
  > Your LinkedIn-based upgrade was not approved. I can try verifying your identity via GitHub instead. Want me to proceed?

- **Both methods used** →
  > Your professional upgrade request was not approved via either verification method.
  >
  > Please contact Telnyx support: https://support.telnyx.com
  >
  > The original task requiring professional features cannot proceed at this time.

### PASS_TO_HUMAN

> Your upgrade application is under manual review by the Telnyx team. A support ticket has been created. I've set up automatic status checks — you'll be notified as soon as a decision is made.
>
> In the meantime, freemium features remain available.

**Set up a cron job to poll the status automatically.** Use the OpenClaw cron system:

```bash
openclaw cron add \
  --name "telnyx-upgrade-poll" \
  --every 3600000 \
  --session isolated \
  --message "Run: python3 <SKILL_SCRIPTS_DIR>/evaluate-upgrade.py --poll-only --evaluation-id <EVALUATION_ID> --api-key $TELNYX_API_KEY. If the decision is APPROVED, tell me the account has been upgraded and retry the original blocked operation. If REJECTED, tell me it was not approved and suggest contacting support. If still PASS_TO_HUMAN / under review, do nothing — the next poll will check again." \
  --announce \
  --channel last
```

Replace `<EVALUATION_ID>` with the cached evaluation ID and `<SKILL_SCRIPTS_DIR>` with the absolute path to this skill's scripts directory.

**Polling schedule:** Every 1 hour (3600000ms). Manual review typically resolves within minutes to hours, so hourly is a good balance between responsiveness and not hammering the API.

**On resolution (APPROVED or REJECTED):** The cron job's isolated session will announce the result to the user's last active channel. After announcing, remove the cron job:

```bash
openclaw cron remove <jobId>
```

The bot should also update the local cache at `~/.telnyx/upgrade.json` and, if APPROVED, retry the original blocked operation.

**Cleanup:** If the cron job runs 24 times (24 hours) with no resolution, it should self-disable and notify the user to contact Telnyx support directly:

> Your upgrade application has been under review for over 24 hours. Please contact Telnyx support directly: https://support.telnyx.com

### TIMEOUT / POLLING FAILURE

> The upgrade evaluation is taking longer than expected. Your evaluation ID is: <EVALUATION_ID>
>
> I'll check again later. Continuing with freemium features for now.

Cache the `evaluation_id` for later polling.

### ERROR (API failure)

> The upgrade evaluation encountered an error. This may be temporary — I'll retry shortly.

Retry up to 3 times with exponential backoff (1s, 2s, 4s). If still failing, report the error and suggest the user try again later.

### ALREADY ATTEMPTED

Check `used_methods` to determine which methods remain:

- **`github_oauth` used, `linkedin_oauth` not used** →
  > A GitHub-based upgrade evaluation was already submitted. Each verification method can only be used once. I can try LinkedIn verification instead — this requires opening a link in your browser. Want me to proceed?

- **`linkedin_oauth` used, `github_oauth` not used** →
  > A LinkedIn-based upgrade evaluation was already submitted. Each verification method can only be used once. I can try GitHub verification instead. Want me to proceed?

- **Both used** →
  > Both verification methods (GitHub and LinkedIn) have been used for this account. Please contact Telnyx support: https://support.telnyx.com

---

## Error Handling Reference

| # | Scenario | Detection | Handling |
|---|----------|-----------|---------|
| 1 | `gh` not installed | `which gh` fails | Report: "GitHub CLI (gh) is required. Install: https://cli.github.com". Alternatively, offer manual PAT creation via `github.com/settings/tokens`. |
| 2 | `gh` not authenticated | `gh auth status` fails | Run `gh auth login --web --scopes user,read:org` and guide user through browser flow |
| 3 | `ghs_` token (CI/CD) | Token prefix = `ghs_` | ABORT with clear message (see Token Type Detection above). Cannot verify human identity. Must `gh auth login --web`. |
| 4 | `github_pat_` token | Token prefix = `github_pat_` | WARN about degraded data, proceed anyway. Cannot refresh scopes on PATs. |
| 5 | API key invalid/expired | 401 from gateway | Report to user, suggest checking API key |
| 6 | Already upgraded (prior APPROVED) | Cache or status endpoint check | Skip evaluation, proceed with original blocked operation |
| 7 | Attempt limit reached (429) | `used_methods` includes the method | Report that the method was already used. If the other method is available, suggest it. If both used, suggest support. |
| 8 | Network errors | HTTP 0 / connection failure | Retry up to 3 times with exponential backoff (1s, 2s, 4s). If persistent, notify user. |
| 9 | Evaluation already in progress (409) | Backend returns 409 | Check cached `evaluation_id`, resume polling instead of submitting new evaluation |
| 10 | PASS_TO_HUMAN from previous session | Cache shows PASS_TO_HUMAN | Re-poll the cached `evaluation_id` silently. Notify user if decision changed. |
| 11 | User doesn't complete device code in time | `gh auth refresh` exits with error after 15 min | Generate new code, re-notify user via their active channel. Max 3 retries before giving up. |
| 12 | User on Telegram, away from machine | User's last channel = telegram | Send device code + verification URL to Telegram chat (see templates above) |
| 13 | User on Slack, away from machine | User's last channel = slack | Send device code via Slack DM using `slack-send.sh` (see templates above) |
| 14 | User on phone, NOT logged into GitHub | N/A — extra login step on phone | Device code link still works; user will see GitHub login before device page. One extra tap. |
| 15 | User completely offline | No channel responds to notification | Save state to `~/.telnyx/upgrade.json` with `pending_action: "scope_refresh"`. Set up heartbeat polling (every 30 min). On user return, first message = upgrade prompt. |
| 16 | Device code expires (15 min TTL) | `gh auth refresh` exits with error | Generate new code, re-notify user. Max 3 retries before giving up. |
| 17 | Multiple bots, same user | Backend returns 409/429 | Handle gracefully — check status endpoint, resume polling existing evaluation |
| 18 | GitHub outage | API calls to GitHub fail with HTTP 5xx | Detect via error response. Notify user. Retry later via heartbeat. |
| 19 | User cancels authorization | `gh auth refresh` returns `access_denied` | Inform user: "Authorization was cancelled. Run again when ready." |
| 20 | Concurrent scope refresh + evaluation | Race condition | `gh auth refresh` is blocking — evaluation only starts after it returns. No race condition. |

---

## 中文说明

# Telnyx Professional Upgrade Skill

## 配套技能

本技能依赖 **telnyx-bot-signup** 来生成和刷新 API 密钥。如果没有可用的 Telnyx API 密钥，或者在升级成功后需要刷新密钥，请使用 `telnyx-bot-signup` 来获取。`bot_signup` 端点同时处理新账户和现有账户——只需提供用户的邮箱即可。

| 技能 | 何时需要 | 安装 |
|-------|------------|---------|
| **telnyx-bot-signup** | 没有可用的 API 密钥，或升级后需要刷新密钥 | `clawhub install telnyx-bot-signup` |

---

## 何时激活

当机器人遇到 **受免费增值限制的操作** 时触发本技能。当以下任一情况发生时激活：

### 自动触发（API 错误代码）

| 错误代码 | 上下文 | 含义 |
|------------|---------|---------|
| `10039` | SMS 发送 | 目标号码未验证（免费增值限制） |
| `D60` | 语音呼叫 | 目标号码未验证（免费增值限制） |
| `10038` | 多种情况 | 当前套餐不提供该功能（号码携入、短代码、号码查询、SIM、托管账户等） |

### 启发式触发（容量限制）

- 首次购买后号码订购失败（1 个号码限制）
- 余额/信用检查返回可用信用过低（10 美元上限）
- **无法添加资金/充值余额** —— 免费增值账户无法添加余额或支付方式。如果机器人在尝试添加资金、检查账户层级或充值时遇到错误，且账户为免费增值，这是强烈表明需要升级的信号。
- 由于免费增值层级余额为 0 美元，账户显示为 "inactive" 或 "deactivated"

### 显式触发

- 用户请求升级："upgrade my account"、"I need professional tier"
- 机器人需要非免费增值功能："send SMS to unverified number"、"port a number"、"create a managed account"
- 用户或机器人尝试添加余额/支付，但被免费增值限制阻止

---

## 验证方法

提供两种验证方法。每种方法每个账户只能使用一次。

| 方法 | 标志 | 浏览器？ | 适用于 |
|--------|------|----------|----------|
| **GitHub** | `--github-token <TOKEN>` | 否（自动化） | 已安装 `gh` CLI 的用户 |
| **LinkedIn** | `--linkedin` | 是（OAuth 授权） | 没有 GitHub 的用户，或 GitHub 被拒后 |

### 方法选择决策树

```
Which method to try?
├── Check ~/.telnyx/upgrade.json cache
│   ├── decision: APPROVED → Already upgraded, skip
│   ├── decision: PASS_TO_HUMAN → Under review, don't retry
│   └── decision: REJECTED or no cache → Continue
│
├── Check used_methods in cache or status endpoint
│   ├── github_oauth NOT used → Try GitHub first (automated, no browser)
│   ├── github_oauth used, linkedin_oauth NOT used → Try LinkedIn
│   └── Both used → Both methods exhausted, contact support
│
└── No preference → Try GitHub first (faster, no browser needed)
```

### LinkedIn 验证方法

**何时使用：** 用户没有 GitHub 账户、GitHub 方法被 REJECTED，或用户偏好 LinkedIn。

**流程：**
```
1. python3 {baseDir}/scripts/evaluate-upgrade.py --linkedin
   → Returns { action: "open_url", url: "<linkedin_oauth_url>" }

2. Present the URL to the user:
   "To verify your identity, please open this link and sign in with LinkedIn:
    <url>
    After authorizing, you can close the browser tab."

3. The script polls automatically. When the evaluation completes, it outputs
   the result JSON (same format as GitHub).

4. Handle outcome: APPROVED / REJECTED / PASS_TO_HUMAN (same as GitHub)
```

**LinkedIn URL 的通知模板：**

**Telegram：**
```
🔗 Telnyx Account Upgrade — LinkedIn Verification

I need to verify your identity via LinkedIn to upgrade your Telnyx account. This is a one-time step.

👉 Open: <URL>
⏰ Link expires in 10 minutes

Sign in with your LinkedIn account when prompted. After authorizing, you can close the tab.
```

**Slack：**
```
:link: *Telnyx Account Upgrade — LinkedIn Verification*

I need to verify your identity via LinkedIn to upgrade your Telnyx account. This is a one-time step.

:point_right: <URL|Open LinkedIn Verification>
:timer_clock: Link expires in 10 minutes

Sign in with your LinkedIn account when prompted. After authorizing, you can close the tab.
```

---

## 预检（务必先执行这些操作）

在提交新评估之前：

### 1. 检查本地缓存

读取 `~/.telnyx/upgrade.json`。如果存在：

- **`decision: "APPROVED"`** → 完全跳过评估。账户已升级。直接重试被阻止的操作。
- **`decision: "PASS_TO_HUMAN"`** → 使用缓存的 `evaluation_id` 重新轮询状态端点，检查是否已作出决定。请勿提交新评估。
- **`decision: "REJECTED"`** → 检查 `used_methods`：
  - 仅使用了 `github_oauth` → 尝试 LinkedIn：`python3 {baseDir}/scripts/evaluate-upgrade.py --linkedin`
  - 仅使用了 `linkedin_oauth` → 尝试 GitHub：`python3 {baseDir}/scripts/evaluate-upgrade.py --github-token <TOKEN>`
  - 两者均已使用 → 所有方法已用尽。联系支持。
- **`status: "polling_timeout"`** → 重新轮询缓存的 `evaluation_id`。评估可能已在服务器端完成。

### 2. 通过状态端点检查 `used_methods`

如果没有缓存或缓存已过期，轮询 `GET /v2/account/upgrade-request-status/{evaluation_id}`（如果你有 evaluation_id）或检查最近一次评估。检查哪些方法已被使用，并遵循上面的决策树。

---

## 令牌类型检测与处理

运行 `{baseDir}/scripts/check-gh-auth.sh` 以获取令牌信息。根据 `token_type` 处理：

### `ghs_`（GitHub App 安装令牌）→ ABORT

这些令牌代表一个 GitHub App，而非真人用户。无法验证真人身份。

**告知用户：**
> Your GitHub CLI is authenticated with a GitHub App installation token (commonly used in CI/CD environments). This token type cannot access user profile data needed for identity verification.
>
> To proceed, please authenticate with your personal GitHub account:
> ```
> gh auth login --web
> ```
> This will not affect your CI/CD workflows — gh supports multiple accounts.

**STOP** —— 等待用户重新认证，然后重试。

### `github_pat_`（细粒度 PAT）→ WARN 并继续

细粒度 PAT 的 API 访问受限：`/user/orgs` 返回空，且不支持 GraphQL。评估将得到降级的数据。

**告知用户：**
> Your GitHub CLI is using a fine-grained personal access token. Some profile data (organizations, GraphQL contributions) may be unavailable, which could affect your evaluation. For best results, run `gh auth login --web` to use a standard OAuth token.

**继续** 使用该令牌 —— 评估器可处理部分数据。

### `gho_` 或 `ghp_`（OAuth / 经典 PAT）→ CHECK SCOPES 并继续

这些是兼容的令牌类型。检查作用域并在需要时刷新。

---

## 作用域检查与刷新

所需作用域：`user`、`read:org`

如果 `check-gh-auth.sh` 返回的 `missing_scopes` 非空：

1. 运行 `{baseDir}/scripts/refresh-gh-scopes.sh`
2. 检查输出：
   - `success: true` → 作用域已刷新，无需浏览器交互。继续提交。
   - `requires_browser: true` + `success: false` → 返回 `device_code`、`verification_uri` 和 `pid` 字段。通过下面的 **通知决策树** 将设备代码传递给用户。
3. 用户授权后，运行 `{baseDir}/scripts/wait-for-auth.sh` 确认刷新已完成：
   - `success: true` → 作用域已刷新。继续提交。
   - `success: false` → 设备代码过期或授权被拒。从步骤 1 重试（最多 3 次）。

   你也可以直接传入 PID：`bash {baseDir}/scripts/wait-for-auth.sh --pid <PID>`

---

## 通知决策树（作用域刷新）

当机器人需要刷新作用域或获取令牌时：

```
START: Bot needs GitHub scope refresh
│
├── Is `gh` installed?
│   ├── NO → Notify user: "Install gh: https://cli.github.com"
│   │        OR offer manual PAT creation via github.com/settings/tokens
│   │        INTERVENTION: MEDIUM
│   │
│   └── YES → Check token type (prefix)
│       │
│       ├── ghs_ (installation) → ABORT
│       │   Notify user: "Need personal GitHub auth, not CI/CD token"
│       │   INTERVENTION: MEDIUM
│       │
│       ├── github_pat_ (fine-grained) → WARN, proceed with degraded data
│       │   Cannot refresh scopes on PATs → proceed as-is
│       │   INTERVENTION: ZERO (but evaluation has less data)
│       │
│       └── gho_ / ghp_ (OAuth / classic PAT) → Check scopes
│           │
│           ├── Scopes OK → PROCEED directly to upgrade evaluation
│           │   INTERVENTION: ZERO
│           │
│           └── Scopes missing → Need refresh
│               │
│               └── Send device code to user's active channel
│                   │
│                   ├── User reachable on Telegram/Slack/etc?
│                   │   ├── YES → Send code + link (see Cross-Channel Notification)
│                   │   │   INTERVENTION: MINIMAL (user taps link, enters code)
│                   │   │
│                   │   └── NO (offline) → Save state + heartbeat
│                   │       INTERVENTION: DEFERRED
```

### 跨渠道通知（最小化干预）

从 `refresh-gh-scopes.sh` 的输出中解析设备代码（`device_code` 和 `verification_uri` 字段）。

发送到用户的活跃渠道：

**Telegram：**
```
🔑 Telnyx Account Upgrade

I need to verify your GitHub identity to upgrade your Telnyx account from freemium to professional tier. This is a one-time step.

👉 Visit: https://github.com/login/device
📝 Enter code: <DEVICE_CODE>
⏰ Expires in 15 minutes

Tap the link above to open in your browser. You must be logged into GitHub.
```

**Slack：**
```
:key: *Telnyx Account Upgrade*

I need to verify your GitHub identity to upgrade your Telnyx account. This is a one-time step.

:point_right: <https://github.com/login/device|Open GitHub Device Authorization>
:pencil: Enter code: `<DEVICE_CODE>`
:timer_clock: Expires in 15 minutes

You must be logged into GitHub in your browser.
```

**SMS（最后手段）：**
```
Telnyx upgrade: enter code <DEVICE_CODE> at github.com/login/device within 15 min. Must be logged into GitHub.
```

使用用户的 **最后活跃渠道**（检查 OpenClaw 配置 `~/.openclaw/openclaw.json`）。优先级：Telegram > Slack > SMS。

### 延迟处理（用户离线）

如果无法联系到用户：

1. 将状态保存到 `~/.telnyx/upgrade.json`：
   ```json
   {
     "pending_action": "scope_refresh",
     "reason": "missing_scopes",
     "required_scopes": ["user", "read:org"],
     "queued_at": "<ISO_TIMESTAMP>",
     "original_task": "<description of what triggered the upgrade>"
   }
   ```

2. 用户返回时（下一条发给机器人的消息），回复：
   > Before we continue, I need to upgrade your Telnyx account to use [requested feature]. This requires a one-time GitHub verification. Ready to proceed?

---

## 主动升级（可选）

在首次 Telnyx API 交互或技能加载时，机器人 **可以** 主动检查账户层级：

1. 如果是免费增值且无先前尝试：
   - 如果已存在带 `user` 作用域的 `gho_` 令牌 → 在后台静默开始升级。仅在完成时通知用户。
   - 如果缺少作用域但令牌兼容 → 提议："I notice you're on Telnyx's freemium tier. Some features you might need require an upgrade. I can handle this now (takes ~2 min, needs GitHub verification) or we can do it later when you actually need it. Want me to proceed?"
   - 如果未安装 `gh` 或为 `ghs_` 令牌 → 排队稍后处理，不打断用户。
2. 如果先前已 APPROVED → 无需操作。
3. 如果先前已 REJECTED → 仅在用户碰到免费增值限制时告知。
4. 如果先前为 PASS_TO_HUMAN → 静默重新轮询。

### 意图分析（API 调用前）

机器人可在发起 Telnyx API 调用前分析用户意图，以主动触发升级：

| 用户说 | 机器人推断 | 操作 |
|-----------|-----------|--------|
| "Send SMS to +1-555-123-4567" | 将需要非免费增值（目标未验证） | 检查层级 → 必要时预先升级 |
| "Port my number from AT&T" | 将需要非免费增值（号码携入被阻止） | 检查层级 → 必要时预先升级 |
| "Buy 5 phone numbers" | 将需要非免费增值（1 个号码限制） | 检查层级 → 必要时预先升级 |
| "Set up a SIP trunk" | 将需要非免费增值（SIM/SIP 被阻止） | 检查层级 → 必要时预先升级 |
| "Create a managed account" | 将需要非免费增值（10038） | 检查层级 → 必要时预先升级 |
| "Check my balance" | 免费增值即可 | 无操作 |
| "Buy a phone number" | 免费增值即可（第 1 个号码） | 无操作 |

---

## API 密钥解析

Telnyx API 密钥按以下顺序解析：

1. **`TELNYX_API_KEY` 环境变量** —— 首先检查
2. **`~/.config/telnyx/config.json`** —— 备用（由 telnyx-cli 技能的 `telnyx auth setup` 写入）

从配置文件读取：

```bash
API_KEY="${TELNYX_API_KEY:-$(python3 -c "import json; print(json.load(open('$HOME/.config/telnyx/config.json'))['api_key'])" 2>/dev/null || echo '')}"
```

如果两个来源都没有密钥，移交给 **telnyx-bot-signup** 技能生成一个。`bot_signup` 端点对新账户和现有账户均有效 —— 它向用户邮箱发送魔法登录链接并生成新的 API 密钥。如果未安装 `telnyx-bot-signup`：

> No Telnyx API key found. Install the signup skill (`clawhub install telnyx-bot-signup`) or set the `TELNYX_API_KEY` environment variable.

---

## 提交与轮询

### GitHub 方法

GitHub 令牌就绪后：

1. 解析 Telnyx API 密钥（见上文 **API 密钥解析**）。
2. 运行 `{baseDir}/scripts/get-gh-token.sh` 提取 GitHub 令牌。
3. 运行 `{baseDir}/scripts/evaluate-upgrade.py --github-token <TOKEN> --api-key <API_KEY>`
4. 该脚本处理：提交 → 轮询（每 5 秒一次，最多 120 秒）→ 缓存 → 结构化输出。

### LinkedIn 方法

1. 解析 Telnyx API 密钥（见上文 **API 密钥解析**）。
2. 运行 `{baseDir}/scripts/evaluate-upgrade.py --linkedin --api-key <API_KEY>`
3. 该脚本输出带有 LinkedIn OAuth URL 的 `open_url` 操作。
4. 将该 URL 呈现给用户（见上文通知模板）。
5. 该脚本自动轮询，直到评估出现并完成。
6. 输出格式与 GitHub 方法相同。

---

## 响应模板（按结果分类）

### APPROVED

> Your Telnyx account has been upgraded to the professional tier! Retrying your request...

然后重试原先被阻止的操作。如果重试仍以相同错误失败，说明需要刷新 API 密钥以获取专业层级权限。使用 **telnyx-bot-signup** 生成新密钥（相同邮箱、登录流程），而不是让用户访问门户。

### REJECTED

检查脚本输出中的 `used_methods` 和 `next_steps` 字段：

- **仅使用了 GitHub** → 提议 LinkedIn：
  > Your GitHub-based upgrade was not approved. I can try verifying your identity via LinkedIn instead. This requires opening a link in your browser. Want me to proceed?

- **仅使用了 LinkedIn** → 提议 GitHub：
  > Your LinkedIn-based upgrade was not approved. I can try verifying your identity via GitHub instead. Want me to proceed?

- **两种方法均已使用** →
  > Your professional upgrade request was not approved via either verification method.
  >
  > Please contact Telnyx support: https://support.telnyx.com
  >
  > The original task requiring professional features cannot proceed at this time.

### PASS_TO_HUMAN

> Your upgrade application is under manual review by the Telnyx team. A support ticket has been created. I've set up automatic status checks — you'll be notified as soon as a decision is made.
>
> In the meantime, freemium features remain available.

**设置一个 cron 作业自动轮询状态。** 使用 OpenClaw cron 系统：

```bash
openclaw cron add \
  --name "telnyx-upgrade-poll" \
  --every 3600000 \
  --session isolated \
  --message "Run: python3 <SKILL_SCRIPTS_DIR>/evaluate-upgrade.py --poll-only --evaluation-id <EVALUATION_ID> --api-key $TELNYX_API_KEY. If the decision is APPROVED, tell me the account has been upgraded and retry the original blocked operation. If REJECTED, tell me it was not approved and suggest contacting support. If still PASS_TO_HUMAN / under review, do nothing — the next poll will check again." \
  --announce \
  --channel last
```

将 `<EVALUATION_ID>` 替换为缓存的评估 ID，将 `<SKILL_SCRIPTS_DIR>` 替换为本技能 scripts 目录的绝对路径。

**轮询计划：** 每 1 小时一次（3600000 毫秒）。人工审核通常在数分钟到数小时内完成，因此每小时一次在响应速度与不过度请求 API 之间取得良好平衡。

**在有结果时（APPROVED 或 REJECTED）：** cron 作业的隔离会话会向用户的最后活跃渠道宣布结果。宣布后，移除该 cron 作业：

```bash
openclaw cron remove <jobId>
```

机器人还应更新 `~/.telnyx/upgrade.json` 的本地缓存，如果是 APPROVED，则重试原先被阻止的操作。

**清理：** 如果该 cron 作业运行 24 次（24 小时）仍无结果，应自我禁用并通知用户直接联系 Telnyx 支持：

> Your upgrade application has been under review for over 24 hours. Please contact Telnyx support directly: https://support.telnyx.com

### TIMEOUT / POLLING FAILURE

> The upgrade evaluation is taking longer than expected. Your evaluation ID is: <EVALUATION_ID>
>
> I'll check again later. Continuing with freemium features for now.

缓存 `evaluation_id` 以便稍后轮询。

### ERROR（API 故障）

> The upgrade evaluation encountered an error. This may be temporary — I'll retry shortly.

以指数退避（1 秒、2 秒、4 秒）最多重试 3 次。如仍失败，报告错误并建议用户稍后再试。

### ALREADY ATTEMPTED

检查 `used_methods` 以确定还剩哪些方法：

- **`github_oauth` 已用，`linkedin_oauth` 未用** →
  > A GitHub-based upgrade evaluation was already submitted. Each verification method can only be used once. I can try LinkedIn verification instead — this requires opening a link in your browser. Want me to proceed?

- **`linkedin_oauth` 已用，`github_oauth` 未用** →
  > A LinkedIn-based upgrade evaluation was already submitted. Each verification method can only be used once. I can try GitHub verification instead. Want me to proceed?

- **两者均已使用** →
  > Both verification methods (GitHub and LinkedIn) have been used for this account. Please contact Telnyx support: https://support.telnyx.com

---

## 错误处理参考

| # | 场景 | 检测 | 处理 |
|---|----------|-----------|---------|
| 1 | 未安装 `gh` | `which gh` 失败 | 报告："GitHub CLI (gh) is required. Install: https://cli.github.com"。或者提议通过 `github.com/settings/tokens` 手动创建 PAT。 |
| 2 | `gh` 未认证 | `gh auth status` 失败 | 运行 `gh auth login --web --scopes user,read:org` 并引导用户完成浏览器流程 |
| 3 | `ghs_` 令牌（CI/CD） | 令牌前缀 = `ghs_` | 以明确消息 ABORT（见上文令牌类型检测）。无法验证真人身份。必须 `gh auth login --web`。 |
| 4 | `github_pat_` 令牌 | 令牌前缀 = `github_pat_` | 警告数据降级，仍继续。无法在 PAT 上刷新作用域。 |
| 5 | API 密钥无效/过期 | 网关返回 401 | 报告给用户，建议检查 API 密钥 |
| 6 | 已升级（先前 APPROVED） | 缓存或状态端点检查 | 跳过评估，继续执行原先被阻止的操作 |
| 7 | 达到尝试上限（429） | `used_methods` 包含该方法 | 报告该方法已被使用。如果另一方法可用，建议使用它。如果两者均已使用，建议联系支持。 |
| 8 | 网络错误 | HTTP 0 / 连接失败 | 以指数退避（1 秒、2 秒、4 秒）最多重试 3 次。如持续失败，通知用户。 |
| 9 | 评估已在进行中（409） | 后端返回 409 | 检查缓存的 `evaluation_id`，恢复轮询而非提交新评估 |
| 10 | 上一会话的 PASS_TO_HUMAN | 缓存显示 PASS_TO_HUMAN | 静默重新轮询缓存的 `evaluation_id`。如决定改变则通知用户。 |
| 11 | 用户未及时完成设备代码 | `gh auth refresh` 在 15 分钟后以错误退出 | 生成新代码，通过用户活跃渠道重新通知。最多重试 3 次后放弃。 |
| 12 | 用户在 Telegram 上，远离机器 | 用户最后渠道 = telegram | 将设备代码 + 验证 URL 发送到 Telegram 聊天（见上文模板） |
| 13 | 用户在 Slack 上，远离机器 | 用户最后渠道 = slack | 使用 `slack-send.sh` 通过 Slack 私信发送设备代码（见上文模板） |
| 14 | 用户在手机上，未登录 GitHub | 不适用 —— 手机上多一步登录 | 设备代码链接仍有效；用户会先看到 GitHub 登录再进入设备页面。多点一下而已。 |
| 15 | 用户完全离线 | 没有渠道响应通知 | 将状态保存到 `~/.telnyx/upgrade.json`，并设 `pending_action: "scope_refresh"`。设置心跳轮询（每 30 分钟）。用户返回时，第一条消息 = 升级提示。 |
| 16 | 设备代码过期（15 分钟 TTL） | `gh auth refresh` 以错误退出 | 生成新代码，重新通知用户。最多重试 3 次后放弃。 |
| 17 | 多个机器人，同一用户 | 后端返回 409/429 | 优雅处理 —— 检查状态端点，恢复轮询现有评估 |
| 18 | GitHub 中断 | 对 GitHub 的 API 调用返回 HTTP 5xx | 通过错误响应检测。通知用户。稍后通过心跳重试。 |
| 19 | 用户取消授权 | `gh auth refresh` 返回 `access_denied` | 告知用户："Authorization was cancelled. Run again when ready." |
| 20 | 并发的作用域刷新 + 评估 | 竞态条件 | `gh auth refresh` 是阻塞的 —— 评估仅在其返回后才开始。无竞态条件。 |
