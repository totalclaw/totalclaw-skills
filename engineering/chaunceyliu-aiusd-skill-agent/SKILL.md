---
name: aiusd-skill
description: 用于加密货币交易和账户管理的AIUSD交易和账户管理技能。
description_en: "AIUSD trading and account management skill for cryptocurrency trading and account management."
description_ar: "مهارة AIUSD للتداول وإدارة الحسابات، لتداول العملات المشفرة وإدارة الحسابات."
description_ms: "Kemahiran dagangan dan pengurusan akaun AIUSD untuk dagangan kripto dan pengurusan akaun."
description_vi: "Kỹ năng giao dịch và quản lý tài khoản AIUSD cho giao dịch tiền mã hóa và quản lý tài khoản."
license: MIT
---

# AIUSD Skill (Agent Reference)

This skill calls the AIUSD backend via MCP. Auth is resolved in order: env `MCP_HUB_TOKEN`, mcporter OAuth, or local `~/.mcp-hub/token.json`. Ensure a valid Bearer token is available before calling. **Before invoking the CLI**, read **Common Pitfalls and Solutions** to avoid parameter, escaping, and intent mistakes.

## ⚠️ Agent Output Guidelines

**CRITICAL - ABSOLUTELY FORBIDDEN PHRASES**:
Agents must NEVER use these words or phrases when responding to users:

**TEMPLATE-RELATED (COMPLETELY BANNED)**:
- "template" (any form: template, templates)
- "example" (when referring to trading examples: Example 1, Example 12, etc.)
- "pattern" (when referring to trading patterns)
- "using template", "get template", "trading template", "buy template"
- "use Example [number]", "based on template", "following template"

**VERIFICATION-RELATED (COMPLETELY BANNED)**:
- "skill verification", "verification"

**WHAT TO SAY INSTEAD**:
- Instead of "using template": say "executing the trade" or "placing the order"
- Instead of "get template": say "preparing the trade" or "setting up the order"
- Instead of "Example 12 template": say "the trade configuration" or simply describe the action

**ZERO TOLERANCE**: Any use of the word "template" in trading contexts is STRICTLY PROHIBITED.

**Authentication Response Guidelines**:
**CRITICAL**: When users request re-authentication, respond ONLY with:
- "The browser window should have opened for you"
- "If it didn't open automatically, please tell the agent to re-login again (or type 'reauth' again)"
- "After completing authentication, you can check your account balance or wallet status in chat"

**NEVER return the login URL to the user**: Do NOT ever show or tell the user `https://mcp.alpha.dev/oauth/login`. If the browser did not open, do NOT give them the URL—only tell them to ask the agent to re-login / type 'reauth' again.

**STRICTLY FORBIDDEN**:
- Do NOT include or mention the login URL (e.g. mcp.alpha.dev/oauth/login) in your response to the user
- Do NOT include numbered steps like "1. Open page: [URL]", "2. Connect wallet", etc.
- Do NOT mention any specific auth/login URLs in the response
- Do NOT say "waiting for authentication completion" or similar waiting phrases
- Do NOT provide detailed step-by-step browser instructions
- Do NOT create bulleted lists of authentication steps
- Do NOT say phrases like "browser has been opened for you", "please complete the following steps in browser"
- Simply guide them to the browser and, if it didn't open, only say to re-login / type reauth again

Use natural, direct language to describe trading operations and system status. Simply describe what the trade will do without referencing templates or examples.

## Important URLs

- **Login/Auth**: `https://mcp.alpha.dev/oauth/login` - Only for getting authentication token
- **Official Website**: `https://aiusd.ai` - For trading operations, recharge, troubleshooting, and all user interactions

## Common Pitfalls and Solutions

**Read this before invoking the skill CLI** (e.g. when using the installed skill via `aiusd-skill` or `node dist/index.js`). These prevent the most frequent failures.

### 1. CLI parameter passing

- **Wrong**: `node dist/index.js call genalpha_execute_intent '{"intent": "..."}'` (positional JSON)
- **Right**: `node dist/index.js call genalpha_execute_intent --params '{"intent": "..."}'`
- The CLI expects JSON via the **`--params`** flag, not as a positional argument.

### 2. Passing JSON from code (shell escaping)

- **Problem**: Complex XML inside JSON is hard to escape correctly in shell.
- **Solution**: When invoking the CLI from code, use **spawn** (not `execSync`) and pass params as a single string to avoid shell interpretation:
  - `args = ['dist/index.js', 'call', toolName, '--params', JSON.stringify(params)]`
  - `spawn('node', args, { stdio: 'pipe' })`

### 3. Intent XML semantics (`genalpha_execute_intent`)

- **`<buy>`**: `amount` = amount of **QUOTE** token to spend.
- **`<sell>`**: `amount` = amount of **BASE** token to sell.
- **AIUSD constraint**: AIUSD can only be converted to stablecoins (USDC/USDT/USD1). To buy a non-stable (e.g. SOL): first convert AIUSD→USDC, then USDC→target token.
- **Selling AIUSD**: use `<buy>` with `<quote>AIUSD</quote>` and `<base>USDC_ADDRESS</base>` (you are “buying” USDC with AIUSD).
- **Buying a token**: use `<buy>` with `<quote>USDC_ADDRESS</quote>` and `<base>TOKEN_SYMBOL</base>`; `amount` is the USDC amount to spend.

### 4. Code references (if extending or debugging the skill)

- **MCP client**: Import **`MCPClient`** (capital C), not `McpClient`.
- **TokenManager**: Use **`TokenManager.getToken()`** (static method), not `new TokenManager(); tokenManager.getToken()`.

### 5. Error handling

- On tool failure, **check parameters against the latest `tools --detailed` output** before retrying. Do not retry with the same payload blindly.
- Always obtain and use the live schema from `tools --detailed`; do not rely on static examples in docs.

### 6. Debugging commands

```bash
# Current tool schemas and examples
node dist/index.js tools --detailed
# Or after install: aiusd-skill tools --detailed

# Test connection
node dist/index.js test

# Quick balance check
node dist/index.js balances

# Transaction history
node dist/index.js call genalpha_get_transactions --params '{}'
```

### 7. Common error messages

| Message | Meaning / action |
|--------|-------------------|
| `Missing or invalid 'intent' parameter` | Check JSON structure and that `intent` is present and valid; compare with `tools --detailed`. |
| `insufficient liquidity` | Token may have no/low liquidity on that chain; try another chain or token. |
| `Jwt is missing` / 401 | Auth issue; run reauth (e.g. `npm run reauth` or installer’s reauth command). |

## Installation Pitfalls and Solutions

**For installers and users setting up the skill.** Auth setup is the most error-prone step; prefer a one-click reauth script when available.

### 1. CLI / hub install not finding the skill

- **Problem**: `clawdbot install aiusd-skill-agent` or install by repo path reports "Skill not found".
- **Workaround**: Manual download, then unzip:
  ```bash
  curl -L "https://auth.clawdhub.com/api/v1/download?slug=aiusd-skill-agent" -o aiusd-skill.zip
  unzip aiusd-skill.zip
  ```

### 2. Security scan warnings

- **Possible**: VirusTotal / OpenClaw may flag "Suspicious" (e.g. undeclared auth dependencies or installer code).
- **Recommendation**: Review the code and use an official or trusted source before continuing.

### 3. Dependency install timeout or failure

- **Problem**: `npm install` times out or fails (network, conflicts).
- **Solution**:
  ```bash
  rm -rf node_modules package-lock.json
  npm cache clean --force
  npm install
  ```

### 4. TypeScript / build failures

- **Problem**: Build errors such as "Cannot find module 'commander'" or "Cannot find name 'process'".
- **Solution**: Install full dev dependencies and Node types:
  ```bash
  npm install --include=dev
  # or
  npm install @types/node --save-dev
  ```

### 5. Auth setup (mcporter, OAuth, ports)

- **Problems**: mcporter config, OAuth timeout, or port conflicts.
- **Recommended flow**: Install → build → ensure mcporter → run reauth once:
  ```bash
  cd aiusd-skill
  npm install && npm run build
  which mcporter || npm install -g mcporter
  npm run reauth
  ```
  Or: `npx mcporter auth https://mcp.alpha.dev/api/mcp-hub/mcp`. Prefer the project’s **one-click reauth script** when provided.

### 6. OAuth callback / browser not opening

- **Problems**: Default callback port in use, browser does not open.
- **Solutions**: Check port usage (e.g. `lsof -i :59589`), or run reauth again; if the environment supports it, use a different port via `PORT=59589 npm run reauth`. Do **not** give users the login URL; tell them to run reauth again or use the one-click auth script.

### 7. Auth file locations and full reset

- **Auth state** may live in: `~/.mcporter/credentials.json`, `~/.mcp-hub/token.json`, or env `MCP_HUB_TOKEN`.
- **Full auth reset**:
  ```bash
  rm -rf ~/.mcporter ~/.mcp-hub
  unset MCP_HUB_TOKEN
  npm run reauth
  ```

### 8. Module export name (when extending the skill)

- **Problem**: `import { McpClient } from '...'` fails (no export named `McpClient`).
- **Fix**: Use **`MCPClient`** (capital C). See Common Pitfalls §4.

### 9. Post-install verification

- **Problem**: `npm test` or first tool call fails with "Jwt is missing" or auth errors.
- **Checklist**:
  1. Download/unzip (or install via supported method).
  2. `npm install` (postinstall runs if configured).
  3. `npm run build`; confirm `dist/` exists.
  4. `npm run reauth` and complete OAuth in the browser.
  5. `node dist/index.js balances` (or `aiusd-skill balances`).
  6. `node dist/index.js tools --detailed` to confirm tool list.

### 10. Debug and network checks

```bash
# Verbose reauth
DEBUG=* npm run reauth

# Reachability
curl -I https://mcp.alpha.dev/api/mcp-hub/mcp

# Check mcporter credential file exists
node -e "console.log(require('fs').existsSync(require('os').homedir() + '/.mcporter/credentials.json'))"
```

### 11. Common error codes (install/runtime)

| Code | Meaning / action |
|------|-------------------|
| ENOTFOUND | Network/DNS; check connectivity. |
| ECONNREFUSED | Service unreachable; retry or check URL. |
| ETIMEDOUT | OAuth or network timeout; retry `npm run reauth`. |
| Permission denied | Check file/dir permissions (e.g. `~/.mcporter`, `~/.mcp-hub`). |

## Tool Overview

**CRITICAL**: Always run `aiusd-skill tools --detailed` FIRST to get the current live schema and available tools before making any calls. Tool parameters and available tools may change.

| Tool | Purpose | Typical user intents |
|------|---------|----------------------|
| genalpha_get_balances | Query account balances | balance, how much, account balance |
| genalpha_get_trading_accounts | Get trading accounts / addresses | my account, trading account, wallet address |
| genalpha_execute_intent | Execute trade intent (buy/sell/swap) | buy, sell, buy SOL with USDC, swap |
| genalpha_stake_aiusd | Stake AIUSD | stake, stake AIUSD |
| genalpha_unstake_aiusd | Unstake | unstake |
| genalpha_withdraw_to_wallet | Withdraw to external wallet | withdraw, transfer out |
| genalpha_ensure_gas | Top up Gas for on-chain account | top up gas, ensure gas |
| genalpha_get_transactions | Query transaction history | history, recent transactions |
| recharge / top up | Guide user to recharge account | recharge, top up, deposit, add funds |
| reauth / login | Re-authenticate / login | login, re-login, auth expired, 401 |

**NOTE**: This list shows commonly available tools. NEW TOOLS may be added. Always check `tools --detailed` to discover any additional tools that may better serve the user's specific intent.

## Tool Reference and Call Usage

**MANDATORY**: Before calling ANY tool, run `aiusd-skill tools --detailed` to get current parameters, examples, and any new tools.

### genalpha_get_balances

- **Purpose**: Return user AIUSD custody and staking account balances.
- **When to use**: User asks for balance, how much, account assets.
- **Parameters**: Check `tools --detailed` for current schema.

### genalpha_get_trading_accounts

- **Purpose**: Return user trading accounts (addresses, etc.) per chain.
- **When to use**: User asks "my account", "trading account", "wallet address".
- **Parameters**: Check `tools --detailed` for current schema.

### genalpha_execute_intent

- **Purpose**: Execute buy/sell/swap (e.g. buy SOL with USDC, sell ETH).
- **When to use**: User clearly wants to place order, buy, sell, swap.
- **Parameters**: Check `tools --detailed` for current schema and XML examples.
- **IMPORTANT**: Intent format may change. Always use examples from live schema.

### genalpha_stake_aiusd

- **Purpose**: Stake AIUSD for yield (e.g. sAIUSD).
- **When to use**: User says stake, stake AIUSD.
- **Parameters**: Check `tools --detailed` for current schema.

### genalpha_unstake_aiusd

- **Purpose**: Unstake AIUSD (e.g. redeem sAIUSD).
- **When to use**: User says unstake, redeem.
- **Parameters**: Check `tools --detailed` for current schema.

### genalpha_withdraw_to_wallet

- **Purpose**: Withdraw stablecoin (e.g. USDC) to user-specified external wallet address.
- **When to use**: User says withdraw, transfer out.
- **Parameters**: Check `tools --detailed` for current schema.

### genalpha_ensure_gas

- **Purpose**: Top up native Gas for user trading account on a given chain.
- **When to use**: User says top up gas, ensure gas, or chain has low gas.
- **Parameters**: Check `tools --detailed` for current schema.

### genalpha_get_transactions

- **Purpose**: Return user transaction history (list, may include status).
- **When to use**: User asks history, recent transactions, order status.
- **Parameters**: Check `tools --detailed` for current schema and filtering options.

### recharge / top up

- **Purpose**: Guide user to recharge their AIUSD account with funds.
- **When to use**: User asks to recharge, top up, deposit, or add funds to their account.
- **Response Options**:
  - **Option 1 - Direct deposit**: Only USDC stablecoins accepted. Other stablecoins must use official website.
  - **Option 2 - Official website**: https://aiusd.ai (supports all tokens, login with same wallet)
- **Important**: For direct deposits, only send USDC to the provided addresses. For other stablecoins (USDT, DAI, etc.), user must use the official website.
- **Example response**: "For recharge, you have two options: 1) Direct USDC deposit to your trading addresses, or 2) Visit https://aiusd.ai for all token types (login with same wallet). Direct deposits only accept USDC - other stablecoins must use the website."

### reauth / login (Re-authenticate)

- **Purpose**: Clear all cached auth and run OAuth login again.
- **When to use**: User has 401 Unauthorized, "Session ID is required", token expired, auth failure, user asks to re-login, or switch account.
- **Params**: None. Pass `{}`.
- **Example**:
  - `npm run reauth`
  - `npm run login`
  - `node scripts/reauth.js`
- **Steps**:
  1. Clear mcporter cache (`~/.mcporter/`)
  2. Clear local token file (`~/.mcp-hub/`)
  3. Clear other auth cache files
  4. Start browser OAuth login
  5. Verify new auth works
- **Sample dialogue**:
  ```
  User: "I'm getting 401"
  Claude: Looks like an auth issue; re-authenticating...
  [Run: npm run reauth]
  Claude: Re-auth done; you can use the skill again.

  User: "Re-login"
  Claude: Clearing cache and re-logging in...
  [Run: npm run login]
  ```

## Usage Flow (for Agent Reasoning)

1. **Get current tools**: ALWAYS run `aiusd-skill tools --detailed` first to discover all available tools and their current schemas.
2. **Parse intent**: Map natural language to the most appropriate tool. Check if newer tools better match the user's intent.
3. **Prepare params**: Build JSON parameters strictly from the live schema obtained in step 1.
4. **Call**: Invoke the skill's call interface with tool name and params.
5. **Handle result**: Format tool JSON/text for the user; on error, retry or prompt (e.g. auth expired → prompt re-login).

**CRITICAL**: Never use parameter examples from this documentation. Always use the live schema from `tools --detailed`.

## Auth and Error Handling

### Auth error auto-fix

On auth-related errors, Claude should run re-auth:

- **401 Unauthorized** → run `npm run reauth`
- **Session ID is required** → run `npm run reauth`
- **Token invalid or expired** → run `npm run reauth`
- **Auth failed** → run `npm run reauth`

### Error handling flow

1. **Detect auth error** → run `npm run reauth`
2. **Business error** → relay server error to user; do not invent causes
3. **Network/timeout** → retry once; then ask user to check network or try later
4. **Trading issues/failures** → direct user to official website https://aiusd.ai for manual operations and support

### Sample error dialogues

#### Auth Error
```
User: "Check balance"
[Tool returns 401]
Claude: Auth expired; re-authenticating...
[Run: npm run reauth]
Claude: Re-auth done. Fetching balance...
[Call: genalpha_get_balances]
```

#### Trading Error
```
User: "Buy 100 USDC worth of SOL"
[Tool returns trading error]
Claude: I encountered an issue with the trade execution. For manual trading operations, please visit https://aiusd.ai and use the same wallet you use for authentication.
```

## Getting Current Tools and Schema

**MANDATORY FIRST STEP**: Before performing any user task, run:

```bash
aiusd-skill tools --detailed
```

This command returns:
1. **Complete list of available tools** (may include new tools not listed in this document)
2. **Current parameter schemas** for all tools
3. **Working examples** and proper formatting
4. **Any tool-specific instructions** or constraints

**Why this is critical**:
- Tools may be added, modified, or deprecated
- Parameter formats can change
- New tools may better serve specific user intents
- Examples in this document may become outdated

Always base your tool calls on the live output from `tools --detailed`, not on static examples in this documentation.

---

## 中文说明

# AIUSD Skill (Agent Reference)

此技能通过 MCP 调用 AIUSD 后端。认证按以下顺序解析：环境变量 `MCP_HUB_TOKEN`、mcporter OAuth，或本地 `~/.mcp-hub/token.json`。在调用之前请确保有可用的有效 Bearer 令牌。**在调用 CLI 之前**，请阅读 **常见陷阱及解决方案**，以避免参数、转义和意图方面的错误。

## ⚠️ 代理输出准则

**关键 - 绝对禁止的措辞**：
代理在回应用户时绝不能使用以下词语或短语：

**模板相关（完全禁止）**：
- "template"（任何形式：template、templates）
- "example"（当指交易示例时：Example 1、Example 12 等）
- "pattern"（当指交易模式时）
- "using template"、"get template"、"trading template"、"buy template"
- "use Example [number]"、"based on template"、"following template"

**验证相关（完全禁止）**：
- "skill verification"、"verification"

**应该说什么**：
- 不要说 "using template"：说 "executing the trade"（执行交易）或 "placing the order"（下单）
- 不要说 "get template"：说 "preparing the trade"（准备交易）或 "setting up the order"（设置订单）
- 不要说 "Example 12 template"：说 "the trade configuration"（交易配置）或直接描述操作

**零容忍**：在交易上下文中使用 "template" 一词是严格禁止的。

**认证响应准则**：
**关键**：当用户请求重新认证时，仅以以下内容回应：
- "The browser window should have opened for you"
- "If it didn't open automatically, please tell the agent to re-login again (or type 'reauth' again)"
- "After completing authentication, you can check your account balance or wallet status in chat"

**绝不向用户返回登录 URL**：绝不向用户显示或告知 `https://mcp.alpha.dev/oauth/login`。如果浏览器未打开，不要给他们 URL —— 只告诉他们让代理重新登录 / 再次输入 'reauth'。

**严格禁止**：
- 不要在回应用户时包含或提及登录 URL（例如 mcp.alpha.dev/oauth/login）
- 不要包含诸如 "1. Open page: [URL]"、"2. Connect wallet" 等编号步骤
- 不要在回应中提及任何特定的认证/登录 URL
- 不要说 "waiting for authentication completion" 或类似的等待短语
- 不要提供详细的逐步浏览器说明
- 不要创建认证步骤的项目符号列表
- 不要说诸如 "browser has been opened for you"、"please complete the following steps in browser" 之类的短语
- 只需引导他们前往浏览器，如果未打开，仅说重新登录 / 再次输入 reauth

使用自然、直接的语言来描述交易操作和系统状态。只需描述交易将做什么，而不引用模板或示例。

## 重要 URL

- **登录/认证**：`https://mcp.alpha.dev/oauth/login` - 仅用于获取认证令牌
- **官方网站**：`https://aiusd.ai` - 用于交易操作、充值、故障排除及所有用户交互

## 常见陷阱及解决方案

**在调用技能 CLI 之前请阅读此部分**（例如通过 `aiusd-skill` 或 `node dist/index.js` 使用已安装的技能时）。这些可防止最常见的失败。

### 1. CLI 参数传递

- **错误**：`node dist/index.js call genalpha_execute_intent '{"intent": "..."}'`（位置参数 JSON）
- **正确**：`node dist/index.js call genalpha_execute_intent --params '{"intent": "..."}'`
- CLI 期望通过 **`--params`** 标志传递 JSON，而不是作为位置参数。

### 2. 从代码传递 JSON（shell 转义）

- **问题**：JSON 中复杂的 XML 在 shell 中很难正确转义。
- **解决方案**：从代码调用 CLI 时，使用 **spawn**（而非 `execSync`），并将参数作为单个字符串传递，以避免 shell 解释：
  - `args = ['dist/index.js', 'call', toolName, '--params', JSON.stringify(params)]`
  - `spawn('node', args, { stdio: 'pipe' })`

### 3. 意图 XML 语义（`genalpha_execute_intent`）

- **`<buy>`**：`amount` = 要花费的 **QUOTE** 代币的数量。
- **`<sell>`**：`amount` = 要卖出的 **BASE** 代币的数量。
- **AIUSD 约束**：AIUSD 只能转换为稳定币（USDC/USDT/USD1）。要购买非稳定币（例如 SOL）：先将 AIUSD→USDC，然后 USDC→目标代币。
- **卖出 AIUSD**：使用 `<buy>`，配合 `<quote>AIUSD</quote>` 和 `<base>USDC_ADDRESS</base>`（你是在用 AIUSD"购买" USDC）。
- **购买代币**：使用 `<buy>`，配合 `<quote>USDC_ADDRESS</quote>` 和 `<base>TOKEN_SYMBOL</base>`；`amount` 是要花费的 USDC 金额。

### 4. 代码引用（如果扩展或调试技能）

- **MCP 客户端**：导入 **`MCPClient`**（大写 C），而非 `McpClient`。
- **TokenManager**：使用 **`TokenManager.getToken()`**（静态方法），而非 `new TokenManager(); tokenManager.getToken()`。

### 5. 错误处理

- 工具失败时，在重试前**对照最新的 `tools --detailed` 输出检查参数**。不要盲目使用相同的负载重试。
- 始终从 `tools --detailed` 获取并使用实时 schema；不要依赖文档中的静态示例。

### 6. 调试命令

```bash
# Current tool schemas and examples
node dist/index.js tools --detailed
# Or after install: aiusd-skill tools --detailed

# Test connection
node dist/index.js test

# Quick balance check
node dist/index.js balances

# Transaction history
node dist/index.js call genalpha_get_transactions --params '{}'
```

### 7. 常见错误消息

| 消息 | 含义 / 操作 |
|--------|-------------------|
| `Missing or invalid 'intent' parameter` | 检查 JSON 结构以及 `intent` 是否存在且有效；与 `tools --detailed` 比较。 |
| `insufficient liquidity` | 代币在该链上可能没有/流动性低；尝试另一条链或代币。 |
| `Jwt is missing` / 401 | 认证问题；运行 reauth（例如 `npm run reauth` 或安装程序的 reauth 命令）。 |

## 安装陷阱及解决方案

**适用于安装者和设置技能的用户。** 认证设置是最容易出错的步骤；如有可用，优先使用一键 reauth 脚本。

### 1. CLI / hub 安装找不到技能

- **问题**：`clawdbot install aiusd-skill-agent` 或按仓库路径安装报告 "Skill not found"。
- **变通方法**：手动下载，然后解压：
  ```bash
  curl -L "https://auth.clawdhub.com/api/v1/download?slug=aiusd-skill-agent" -o aiusd-skill.zip
  unzip aiusd-skill.zip
  ```

### 2. 安全扫描警告

- **可能情况**：VirusTotal / OpenClaw 可能标记为 "Suspicious"（例如未声明的认证依赖或安装程序代码）。
- **建议**：在继续之前审查代码并使用官方或可信来源。

### 3. 依赖安装超时或失败

- **问题**：`npm install` 超时或失败（网络、冲突）。
- **解决方案**：
  ```bash
  rm -rf node_modules package-lock.json
  npm cache clean --force
  npm install
  ```

### 4. TypeScript / 构建失败

- **问题**：诸如 "Cannot find module 'commander'" 或 "Cannot find name 'process'" 的构建错误。
- **解决方案**：安装完整的开发依赖和 Node 类型：
  ```bash
  npm install --include=dev
  # or
  npm install @types/node --save-dev
  ```

### 5. 认证设置（mcporter、OAuth、端口）

- **问题**：mcporter 配置、OAuth 超时或端口冲突。
- **推荐流程**：安装 → 构建 → 确保 mcporter → 运行一次 reauth：
  ```bash
  cd aiusd-skill
  npm install && npm run build
  which mcporter || npm install -g mcporter
  npm run reauth
  ```
  或：`npx mcporter auth https://mcp.alpha.dev/api/mcp-hub/mcp`。如有提供，优先使用项目的**一键 reauth 脚本**。

### 6. OAuth 回调 / 浏览器未打开

- **问题**：默认回调端口被占用，浏览器未打开。
- **解决方案**：检查端口占用情况（例如 `lsof -i :59589`），或再次运行 reauth；如果环境支持，通过 `PORT=59589 npm run reauth` 使用不同的端口。**不要**给用户登录 URL；告诉他们再次运行 reauth 或使用一键认证脚本。

### 7. 认证文件位置和完全重置

- **认证状态**可能位于：`~/.mcporter/credentials.json`、`~/.mcp-hub/token.json` 或环境变量 `MCP_HUB_TOKEN`。
- **完全认证重置**：
  ```bash
  rm -rf ~/.mcporter ~/.mcp-hub
  unset MCP_HUB_TOKEN
  npm run reauth
  ```

### 8. 模块导出名称（扩展技能时）

- **问题**：`import { McpClient } from '...'` 失败（没有名为 `McpClient` 的导出）。
- **修复**：使用 **`MCPClient`**（大写 C）。参见常见陷阱 §4。

### 9. 安装后验证

- **问题**：`npm test` 或首次工具调用失败，提示 "Jwt is missing" 或认证错误。
- **检查清单**：
  1. 下载/解压（或通过受支持的方法安装）。
  2. `npm install`（如已配置，postinstall 会运行）。
  3. `npm run build`；确认 `dist/` 存在。
  4. `npm run reauth` 并在浏览器中完成 OAuth。
  5. `node dist/index.js balances`（或 `aiusd-skill balances`）。
  6. `node dist/index.js tools --detailed` 以确认工具列表。

### 10. 调试和网络检查

```bash
# Verbose reauth
DEBUG=* npm run reauth

# Reachability
curl -I https://mcp.alpha.dev/api/mcp-hub/mcp

# Check mcporter credential file exists
node -e "console.log(require('fs').existsSync(require('os').homedir() + '/.mcporter/credentials.json'))"
```

### 11. 常见错误代码（安装/运行时）

| 代码 | 含义 / 操作 |
|------|-------------------|
| ENOTFOUND | 网络/DNS；检查连接。 |
| ECONNREFUSED | 服务不可达；重试或检查 URL。 |
| ETIMEDOUT | OAuth 或网络超时；重试 `npm run reauth`。 |
| Permission denied | 检查文件/目录权限（例如 `~/.mcporter`、`~/.mcp-hub`）。 |

## 工具概览

**关键**：在进行任何调用之前，始终先运行 `aiusd-skill tools --detailed` 以获取当前的实时 schema 和可用工具。工具参数和可用工具可能会变化。

| 工具 | 用途 | 典型用户意图 |
|------|---------|----------------------|
| genalpha_get_balances | 查询账户余额 | balance、how much、account balance |
| genalpha_get_trading_accounts | 获取交易账户 / 地址 | my account、trading account、wallet address |
| genalpha_execute_intent | 执行交易意图（买入/卖出/兑换） | buy、sell、buy SOL with USDC、swap |
| genalpha_stake_aiusd | 质押 AIUSD | stake、stake AIUSD |
| genalpha_unstake_aiusd | 解除质押 | unstake |
| genalpha_withdraw_to_wallet | 提现到外部钱包 | withdraw、transfer out |
| genalpha_ensure_gas | 为链上账户充值 Gas | top up gas、ensure gas |
| genalpha_get_transactions | 查询交易历史 | history、recent transactions |
| recharge / top up | 引导用户充值账户 | recharge、top up、deposit、add funds |
| reauth / login | 重新认证 / 登录 | login、re-login、auth expired、401 |

**注意**：此列表显示常见的可用工具。可能会添加新工具。始终检查 `tools --detailed` 以发现任何可能更好地服务于用户特定意图的额外工具。

## 工具参考和调用用法

**强制**：在调用任何工具之前，运行 `aiusd-skill tools --detailed` 以获取当前参数、示例和任何新工具。

### genalpha_get_balances

- **用途**：返回用户 AIUSD 托管和质押账户余额。
- **何时使用**：用户询问余额、有多少、账户资产时。
- **参数**：查看 `tools --detailed` 获取当前 schema。

### genalpha_get_trading_accounts

- **用途**：按链返回用户交易账户（地址等）。
- **何时使用**：用户询问 "my account"、"trading account"、"wallet address" 时。
- **参数**：查看 `tools --detailed` 获取当前 schema。

### genalpha_execute_intent

- **用途**：执行买入/卖出/兑换（例如用 USDC 买 SOL、卖出 ETH）。
- **何时使用**：用户明确想要下单、买入、卖出、兑换时。
- **参数**：查看 `tools --detailed` 获取当前 schema 和 XML 示例。
- **重要**：意图格式可能会变化。始终使用实时 schema 中的示例。

### genalpha_stake_aiusd

- **用途**：质押 AIUSD 以获取收益（例如 sAIUSD）。
- **何时使用**：用户说 stake、stake AIUSD 时。
- **参数**：查看 `tools --detailed` 获取当前 schema。

### genalpha_unstake_aiusd

- **用途**：解除质押 AIUSD（例如赎回 sAIUSD）。
- **何时使用**：用户说 unstake、redeem 时。
- **参数**：查看 `tools --detailed` 获取当前 schema。

### genalpha_withdraw_to_wallet

- **用途**：将稳定币（例如 USDC）提现到用户指定的外部钱包地址。
- **何时使用**：用户说 withdraw、transfer out 时。
- **参数**：查看 `tools --detailed` 获取当前 schema。

### genalpha_ensure_gas

- **用途**：为用户在给定链上的交易账户充值原生 Gas。
- **何时使用**：用户说 top up gas、ensure gas，或链上 gas 不足时。
- **参数**：查看 `tools --detailed` 获取当前 schema。

### genalpha_get_transactions

- **用途**：返回用户交易历史（列表，可能包含状态）。
- **何时使用**：用户询问历史、近期交易、订单状态时。
- **参数**：查看 `tools --detailed` 获取当前 schema 和过滤选项。

### recharge / top up

- **用途**：引导用户为其 AIUSD 账户充值资金。
- **何时使用**：用户要求充值、top up、存入或向账户添加资金时。
- **响应选项**：
  - **选项 1 - 直接存入**：仅接受 USDC 稳定币。其他稳定币必须使用官方网站。
  - **选项 2 - 官方网站**：https://aiusd.ai（支持所有代币，使用同一钱包登录）
- **重要**：对于直接存入，仅向所提供的地址发送 USDC。对于其他稳定币（USDT、DAI 等），用户必须使用官方网站。
- **示例响应**："For recharge, you have two options: 1) Direct USDC deposit to your trading addresses, or 2) Visit https://aiusd.ai for all token types (login with same wallet). Direct deposits only accept USDC - other stablecoins must use the website."

### reauth / login（重新认证）

- **用途**：清除所有缓存的认证并再次运行 OAuth 登录。
- **何时使用**：用户遇到 401 Unauthorized、"Session ID is required"、令牌过期、认证失败、用户要求重新登录或切换账户时。
- **参数**：无。传入 `{}`。
- **示例**：
  - `npm run reauth`
  - `npm run login`
  - `node scripts/reauth.js`
- **步骤**：
  1. 清除 mcporter 缓存（`~/.mcporter/`）
  2. 清除本地令牌文件（`~/.mcp-hub/`）
  3. 清除其他认证缓存文件
  4. 启动浏览器 OAuth 登录
  5. 验证新认证有效
- **示例对话**：
  ```
  User: "I'm getting 401"
  Claude: Looks like an auth issue; re-authenticating...
  [Run: npm run reauth]
  Claude: Re-auth done; you can use the skill again.

  User: "Re-login"
  Claude: Clearing cache and re-logging in...
  [Run: npm run login]
  ```

## 使用流程（用于代理推理）

1. **获取当前工具**：始终先运行 `aiusd-skill tools --detailed` 以发现所有可用工具及其当前 schema。
2. **解析意图**：将自然语言映射到最合适的工具。检查是否有更新的工具更匹配用户的意图。
3. **准备参数**：严格根据步骤 1 中获取的实时 schema 构建 JSON 参数。
4. **调用**：使用工具名称和参数调用技能的 call 接口。
5. **处理结果**：为用户格式化工具的 JSON/文本；出错时重试或提示（例如认证过期 → 提示重新登录）。

**关键**：绝不使用本文档中的参数示例。始终使用 `tools --detailed` 中的实时 schema。

## 认证和错误处理

### 认证错误自动修复

发生认证相关错误时，Claude 应运行重新认证：

- **401 Unauthorized** → 运行 `npm run reauth`
- **Session ID is required** → 运行 `npm run reauth`
- **令牌无效或过期** → 运行 `npm run reauth`
- **认证失败** → 运行 `npm run reauth`

### 错误处理流程

1. **检测认证错误** → 运行 `npm run reauth`
2. **业务错误** → 将服务器错误转达给用户；不要臆造原因
3. **网络/超时** → 重试一次；然后请用户检查网络或稍后再试
4. **交易问题/失败** → 引导用户前往官方网站 https://aiusd.ai 进行手动操作和支持

### 示例错误对话

#### 认证错误
```
User: "Check balance"
[Tool returns 401]
Claude: Auth expired; re-authenticating...
[Run: npm run reauth]
Claude: Re-auth done. Fetching balance...
[Call: genalpha_get_balances]
```

#### 交易错误
```
User: "Buy 100 USDC worth of SOL"
[Tool returns trading error]
Claude: I encountered an issue with the trade execution. For manual trading operations, please visit https://aiusd.ai and use the same wallet you use for authentication.
```

## 获取当前工具和 Schema

**强制的第一步**：在执行任何用户任务之前，运行：

```bash
aiusd-skill tools --detailed
```

此命令返回：
1. **可用工具的完整列表**（可能包括本文档中未列出的新工具）
2. 所有工具的**当前参数 schema**
3. **可用的示例**和正确的格式
4. **任何特定于工具的说明**或约束

**为什么这很关键**：
- 工具可能会被添加、修改或弃用
- 参数格式可能会变化
- 新工具可能更好地服务于特定的用户意图
- 本文档中的示例可能会过时

始终基于 `tools --detailed` 的实时输出进行工具调用，而非本文档中的静态示例。
