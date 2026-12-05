---
name: four-meme-ai
description: 用于在 Four.Meme (BSC) 上创建和交易 meme 代币的 CLI 工具，具有用于配置、代币详细信息、定价报价、链上事件和 TaxToken 费用配置的结构化 JSON 输出。
description_en: "CLI tool for creating and trading meme tokens on Four.Meme (BSC), with structured JSON output for configuration, token details, pricing quotes, on-chain events, and TaxToken fee configuration."
description_ar: "أداة CLI لإنشاء رموز meme المميزة وتداولها على Four.Meme (BSC)، مع إخراج JSON منظم للتكوين وتفاصيل الرمز المميز وعروض الأسعار والأحداث على السلسلة وتكوين رسوم TaxToken."
description_ms: "Alat CLI untuk mencipta dan berdagang token meme di Four.Meme (BSC), dengan output JSON berstruktur untuk konfigurasi, butiran token, sebut harga harga, peristiwa on-chain dan konfigurasi yuran TaxToken."
description_vi: "Công cụ CLI để tạo và giao dịch token meme trên Four.Meme (BSC), với đầu ra JSON có cấu trúc cho cấu hình, chi tiết token, báo giá giá, sự kiện on-chain và cấu hình phí TaxToken."

allowed-tools:
  - Bash(fourmeme *)
  - Bash(npx fourmeme *)
license: MIT
metadata:
  {"author":"Four.meme AI Skill","version":"1.0.5","openclaw":{"requires":{"env":["PRIVATE_KEY"]},"primaryEnv":"PRIVATE_KEY","optionalEnv":["BSC_RPC_URL","CREATION_FEE_WEI","8004_NFT_ADDRESS","EIP8004_NFT_ADDRESS","TAX_TOKEN","WEB_URL","TWITTER_URL","TELEGRAM_URL","PRE_SALE","FEE_PLAN","TAX_FEE_RATE","TAX_BURN_RATE","TAX_DIVIDE_RATE","TAX_LIQUIDITY_RATE","TAX_RECIPIENT_RATE","TAX_RECIPIENT_ADDRESS","TAX_MIN_SHARING"],"install":{"node":true}}}
---

## [Agent must follow] User agreement and security notice on first use

When responding to any user request about fourmeme or this skill, **you must first** present the content below in this order: **User Agreement, then Security Notice**, and state clearly that by choosing to continue, the user agrees to the User Agreement.  
Until the user has explicitly agreed or confirmed to continue, **do not** run `create-api`, `create-chain`, `buy`, `sell`, `send`, or `8004-register` (any operation that uses the private key or writes to the chain). Read-only commands (e.g. `config`, `token-info`, `quote-buy`, `8004-balance`) may be run while or after presenting the notice.

**Language selection**: Present the User Agreement and Security Notice **in the user’s language**. If the user is writing in **Traditional Chinese (繁體中文)**, use the **繁體中文** block below; otherwise use the **English** block.

---

### User Agreement & Security Notice (繁體中文)

**用戶協議**

**前情提示**：使用本插件及本 skill 所涉功能（包括但不限於代幣創建、買賣、轉帳、8004 註冊等）前，請您閱讀以下協議。**若您選擇繼續使用本插件及本 skill 功能，即表示您已閱讀、理解並同意本協議。**

**本插件性質與責任限制**：本插件僅提供純本地的命令列互動能力（私鑰透過環境變數或本地設定使用），**不會收集、上傳或儲存您的私鑰**。因任何原因（包括但不限於插件被竄改、環境遭入侵、誤操作、第三方插件等）導致的私鑰洩露或資產損失，**本插件及提供方不承擔責任**。

**安全警示**

使用本插件進行代幣創建、買賣、轉帳等操作時，請務必注意：

- **保護私鑰**：切勿在聊天對話中輸入、貼上或洩露私鑰；不要將私鑰分享給任何人或任何第三方。
- **交易錢包僅存小額資金**：用於執行操作的錢包（即提供 PRIVATE_KEY 的錢包）建議只存放少量資金，以降低因洩露或誤操作導致的損失。
- **及時轉出資金**：完成交易後，請及時將交易錢包中的資產轉移到您自己控制的、更安全的錢包或冷錢包中。
- **謹慎安裝 Agent／插件**：下載或安裝任何 Agent、瀏覽器插件或第三方工具時，請確認來源可信，避免惡意插件竊取私鑰或助記詞。

---

### User Agreement & Security Notice (English)

**User Agreement**

**Notice**: Before using this plugin and this skill (including but not limited to token creation, buy/sell, transfers, 8004 registration), please read the following. **By choosing to continue using this plugin and this skill, you have read, understood, and agreed to this agreement.**

**Plugin nature and limitation of liability**: This plugin provides local-only CLI interaction (private key is used via environment or local config). It **does not collect, upload, or store your private key**. The plugin and its providers **are not liable** for private key disclosure or asset loss due to any cause (including but not limited to tampered plugin, compromised environment, user error, or third-party plugins).

**Security Notice**

When using this plugin for token creation, trading, or transfers, please:

- **Protect your private key**: Do not type, paste, or expose your private key in chat; do not share it with anyone or any third party.
- **Keep only small amounts in the trading wallet**: The wallet used for operations (the one whose PRIVATE_KEY you provide) should hold only a small amount of funds to limit loss from disclosure or mistakes.
- **Move funds out promptly**: After trading, move assets from the trading wallet to a wallet or cold storage you control.
- **Install agents/plugins carefully**: When installing any agent, browser extension, or third-party tool, verify the source to avoid malware that could steal your private key or seed phrase.

---

## fourmeme capability overview

After you agree to the above and confirm to continue, this skill can help you with the following (all via the `fourmeme` CLI on BSC):

| Category | Capability | Description |
|----------|-------------|-------------|
| **Create** | Create token | Upload image + name/symbol/description/label; optional tax-token params; API returns signature then on-chain create. |
| **Query** | Public config | Get raisedToken and other public config (no auth). |
| **Query** | Token info (on-chain) | By address: version, tokenManager, price, offers (Helper3). |
| **Query** | Token list / detail / rankings | REST: filtered paginated list, single-token detail and trading info, hot/24h volume/newest/graduated rankings. |
| **Trading** | Buy/sell quotes | Estimate cost or proceeds for buy or sell (no transaction sent). |
| **Trading** | Execute buy | Buy a given token by amount or by quote spent (requires PRIVATE_KEY). |
| **Trading** | Execute sell | Sell a given token amount; optional minimum quote received (requires PRIVATE_KEY). |
| **Other** | Event listening | Fetch TokenCreate, TokenPurchase, TokenSale, LiquidityAdded on-chain. |
| **Other** | Tax token fees | Query on-chain fee and burn/dividend/liquidity config for a token. |
| **Other** | Send | Send BNB or ERC20 to a given address (requires PRIVATE_KEY). |
| **Other** | EIP-8004 | Register 8004 identity NFT; query balance by address. |

See the **CLI (fourmeme)** table and sections below for commands and arguments.

---

# fourmeme CLI

BSC only; all commands output JSON.

## CLI (fourmeme)

**Installation (required):** `npm install -g @four-meme/four-meme-ai@latest`. After install, run `fourmeme <command> [args]`; with local install only, use `npx fourmeme <command> [args]` from the project root. Run `fourmeme --help` for usage.

This skill provides: token creation (API + chain), buy/sell quotes and execution, token info/list/rankings, event listening, Tax token fee queries, send, and EIP-8004 identity NFT register and balance. Contract addresses: [references/contract-addresses.md](references/contract-addresses.md). **TokenManager V1 is not supported.**

### PRIVATE_KEY and BSC_RPC_URL

**When using OpenClaw**  
This skill declares `requires.env: ["PRIVATE_KEY"]` and `primaryEnv: "PRIVATE_KEY"` in metadata; OpenClaw injects them only when an agent runs with **this skill enabled** (other skills cannot access them).

**Required steps:**
1. **Configure private key**: In the Skill management page, set the four-meme-ai skill’s **apiKey** (corresponds to `primaryEnv: "PRIVATE_KEY"`), or set `PRIVATE_KEY` under `skills.entries["four-meme-ai"].env` in `~/.openclaw/openclaw.json`. Optionally set **BSC_RPC_URL** in global env if needed.
2. **Enable this skill**: In the agent or session, ensure the **four-meme-ai** skill is **enabled**. Only when the skill is enabled will OpenClaw inject **PRIVATE_KEY** into the process; otherwise create/buy/sell/send/8004-register will fail with missing key. **BSC_RPC_URL** is optional (metadata: `optionalEnv`); if not set, scripts use a default BSC RPC.

**When not using OpenClaw (standalone)**  
Set **PRIVATE_KEY** and optionally **BSC_RPC_URL** via the process environment so they are available when running `npx fourmeme` or `node bin/fourmeme.cjs`:

- **.env file**: Put a `.env` file in **the directory where you run the `fourmeme` command** (i.e. your project / working directory). Example: if you run `fourmeme quote-buy ...` from `/path/to/my-project`, place `.env` at `/path/to/my-project/.env`. The CLI automatically loads `.env` from that current working directory. Use lines like `PRIVATE_KEY=...` and `BSC_RPC_URL=...`. Do not commit `.env`; add it to `.gitignore`.
- **Shell export**: `export PRIVATE_KEY=your_hex_key` and `export BSC_RPC_URL=https://bsc-dataseed.binance.org` (or another BSC RPC), then run `npx fourmeme <command> ...`.

### Declared and optional environment variables

- **Declared in registry metadata** (injected by OpenClaw when skill is enabled): **PRIVATE_KEY** (required for write operations). Optional in metadata: **BSC_RPC_URL**, **CREATION_FEE_WEI**, **8004_NFT_ADDRESS** / **EIP8004_NFT_ADDRESS**, **TAX_TOKEN**, **WEB_URL**, **TWITTER_URL**, **TELEGRAM_URL**, **PRE_SALE**, **FEE_PLAN**, **TAX_FEE_RATE**, **TAX_BURN_RATE**, **TAX_DIVIDE_RATE**, **TAX_LIQUIDITY_RATE**, **TAX_RECIPIENT_RATE**, **TAX_RECIPIENT_ADDRESS**, **TAX_MIN_SHARING**. Only **PRIVATE_KEY** is required for signing; others have defaults or are used only for specific commands (see Create token flow, EIP-8004, etc.). Tax token params use CLI only (`--tax-options=` or `--tax-token --tax-fee-rate=...`).
- **Child process security**: The CLI and create-token-instant spawn child processes with a **minimal env** (whitelist in `lib/env-whitelist.cjs`). Only the above vars plus `PATH`, `HOME`, `USER`, `LANG`, `NODE_ENV` are passed to children; other host env vars are not inherited to reduce credential leakage.

### Execution and install

- **Invocation**: The agent must run commands only via the **fourmeme** CLI: `fourmeme <command> [args]` or `npx fourmeme <command> [args]` (allowed-tools). Do not invoke scripts or `npx tsx` directly; the CLI entry (`bin/fourmeme.cjs`) dispatches to the correct script and loads `.env` from the current working directory.

| Need | Command | When |
|------|---------|------|
| Public config | `fourmeme config` | Get raisedToken / config (no auth) |
| Token info (on-chain) | `fourmeme token-info <tokenAddress>` | Version, tokenManager, price, offers (BSC Helper3) |
| Token list (REST) | `fourmeme token-list [--type=] [--listType=] [--keyword=] [--symbol=] [--tag=] [--status=] [--sort=] [--pageIndex=] [--pageSize=]` | Token search. Legacy: --orderBy=, --tokenName=, --labels=, --listedPancake=. See token-query-api.md. |
| Token detail (REST) | `fourmeme token-get <tokenAddress>` | Token detail and trading info (get/v2) |
| Token rankings (REST) | `fourmeme token-rankings <type> [options]` | type: NEW\|PROGRESS\|VOL_DAY_1\|HOT\|CAP\|DEX etc.; options: --symbol= --minCap= --maxCap= --minVol= --maxVol= --minHold= --maxHold= --pageSize=20 |
| Buy quote | `fourmeme quote-buy <token> <amountWei> [fundsWei]` | Estimate only; no transaction |
| Sell quote | `fourmeme quote-sell <token> <amountWei>` | Estimate only; no transaction |
| **Execute buy** | `fourmeme buy <token> amount <amountWei> <maxFundsWei>` | Buy fixed amount (needs PRIVATE_KEY) |
| **Execute buy** | `fourmeme buy <token> funds <fundsWei> <minAmountWei>` | Spend fixed quote (e.g. BNB) (needs PRIVATE_KEY) |
| **Execute sell** | `fourmeme sell <token> <amountWei> [minFundsWei]` | Sell (needs PRIVATE_KEY) |
| **Send** | `fourmeme send <toAddress> <amountWei> [tokenAddress]` | Send BNB or ERC20 to address (needs PRIVATE_KEY) |
| **EIP-8004 register** | `fourmeme 8004-register <name> [imageUrl] [description]` | Register 8004 identity NFT (needs PRIVATE_KEY) |
| **EIP-8004 query** | `fourmeme 8004-balance <ownerAddress>` | Query 8004 NFT balance (read-only) |
| Events | `fourmeme events <fromBlock> [toBlock]` | TokenCreate / Purchase / Sale / LiquidityAdded |
| Tax token info | `fourmeme tax-info <tokenAddress>` | Fee/tax config for TaxToken |
| Read-only check | `fourmeme verify` | Run config + events (last 50 blocks) |

Chain: **BSC only** (Arbitrum/Base not supported).

### Create token (full flow)

**1. Ask user for required information (must be done first)**

Before calling `create-instant`, the Agent **must** ask the user for and confirm:

| Info | Required | Description |
|------|----------|-------------|
| **Image path** (imagePath) | Yes | Local logo path; jpeg/png/gif/bmp/webp |
| **Token name** (name) | Yes | Full token name |
| **Token symbol** (shortName) | Yes | e.g. MTK, DOGE |
| **Description** (desc) | Yes | Token description text |
| **Label** (label) | Yes | One of: Meme \| AI \| Defi \| Games \| Infra \| De-Sci \| Social \| Depin \| Charity \| Others |
| **Tax token?** | No | If yes, ask for tokenTaxInfo (feeRate, four rates, recipientAddress, minSharing); see "tokenTaxInfo parameters" below |

Optional: `--web-url=`, `--twitter-url=`, `--telegram-url=`, `--pre-sale=` (BNB), `--fee-plan=`; may be provided or left at defaults.

**2. Technical flow (done by create-instant)**

After collecting the above, execute in this order (handled by scripts or CLI):

1. **Get nonce** — `POST /private/user/nonce/generate` with body accountAddress, verifyType, networkCode (BSC).
2. **Login** — Sign `You are sign in Meme {nonce}` with wallet; `POST /private/user/login/dex` to get access_token.
3. **Upload image** — `POST /private/token/upload` with access_token in header and image as body; get imgUrl.
4. **Create** — `fourmeme create-instant --image= --name= --short-name= --desc= --label= [options]` runs API create and submits `TokenManager2.createToken` on BSC in one command.

> **Split flow (optional):** Step 4 — GET `/public/config` for raisedToken; `POST /private/token/create` with name, shortName, desc, imgUrl, label, raisedToken, etc.; get createArg, signature. Step 5 — Call `TokenManager2.createToken(createArg, sign)` on BSC. Use `fourmeme create-api` then `fourmeme create-chain` for this split flow.

**Commands:** `fourmeme create-instant --image= --name= --short-name= --desc= --label= [options]` (recommended). Or split: `fourmeme create-api ...` then `fourmeme create-chain <createArgHex> <signatureHex>`. Full params: `fourmeme --help`. References: [api-create-token.md](references/api-create-token.md), [create-token-scripts.md](references/create-token-scripts.md), [token-tax-info.md](references/token-tax-info.md).

**Tax token**  
- **Option 1**: `--tax-options=<path>` — path to JSON file with `{ "tokenTaxInfo": { ... } }`; fields see “tokenTaxInfo parameters” below.  
- **Option 2**: CLI: `--tax-token --tax-fee-rate=5 --tax-burn-rate=0 --tax-divide-rate=0 --tax-liquidity-rate=100 --tax-recipient-rate=0 --tax-recipient-address= --tax-min-sharing=100000` (burn+divide+liquidity+recipient = 100). See [references/token-tax-info.md](references/token-tax-info.md).

**tokenTaxInfo parameters** (required for tax token, via JSON or CLI):

| Field | Type | Description | Constraint |
|-------|------|-------------|------------|
| `feeRate` | number | Trading fee rate (%) | **Only** `1`, `3`, `5`, `10` |
| `burnRate` | number | Burn share (%) | Sum with next three = 100 |
| `divideRate` | number | Dividend share (%) | Same |
| `liquidityRate` | number | Liquidity share (%) | Same |
| `recipientRate` | number | Recipient share (%) | 0 if unused |
| `recipientAddress` | string | Recipient address | `""` if unused |
| `minSharing` | number | Min balance for dividend (ether units) | d×10ⁿ, n≥5, 1≤d≤9; e.g. 100000, 1000000 |

Example (5% fee, 20% burn, 30% dividend, 40% liquidity, 10% recipient):

```json
{
  "tokenTaxInfo": {
    "feeRate": 5,
    "burnRate": 20,
    "divideRate": 30,
    "liquidityRate": 40,
    "recipientRate": 10,
    "recipientAddress": "0x1234567890123456789012345678901234567890",
    "minSharing": 100000
  }
}
```

### token-info

```bash
fourmeme token-info <tokenAddress>
```
On-chain query (Helper3); returns version, tokenManager, price, offers, etc.

### token-list / token-get / token-rankings (REST)

Four.meme REST API; use `Accept: application/json`; no login or cookie. Full parameter tables: [references/token-query-api.md](references/token-query-api.md).

**Token list (search)**  
```bash
fourmeme token-list [--type=] [--listType=] [--keyword=] [--symbol=] [--tag=] [--status=] [--sort=] [--version=] [--pageIndex=1] [--pageSize=20]
```
Params: type, listType, keyword, symbol, tag, status, sort, version, pageIndex, pageSize. API: POST `/public/token/search`. Legacy: --orderBy=, --tokenName=, --labels=, --listedPancake=.

**Token detail and trading info**  
```bash
fourmeme token-get <tokenAddress>
```
API: GET `/private/token/get/v2?address=...`

**Rankings**  
```bash
fourmeme token-rankings <type> [--rankingKind=] [--version=] [--symbol=] [--minCap=] [--maxCap=] [--minVol=] [--maxVol=] [--minHold=] [--maxHold=] [--pageSize=20]
```
type: `NEW` | `PROGRESS` | `VOL_MIN_5` | `VOL_MIN_30` | `VOL_HOUR_1` | `VOL_HOUR_4` | `VOL_DAY_1` | `VOL` | `LAST` | `HOT` | `CAP` | `DEX`. Optional: rankingKind, version, symbol, minCap, maxCap, minVol, maxVol, minHold, maxHold, pageSize. Legacy: Time, ProgressDesc, TradingDesc, Hot, Graduated. API: POST `/public/token/ranking`. Output JSON.

### quote-buy / quote-sell (estimate only; no transaction)

```bash
fourmeme quote-buy <tokenAddress> <amountWei> [fundsWei]
fourmeme quote-sell <tokenAddress> <amountWei>
```
- amountWei: token amount (use 0 when buying by quote amount); fundsWei: quote to spend (omit or 0 when buying by token amount).

### buy / sell (execute; requires PRIVATE_KEY)

**Buy** (one of):  
- By amount: `fourmeme buy <token> amount <amountWei> <maxFundsWei>` (spend at most maxFundsWei to buy amountWei tokens).  
- By funds: `fourmeme buy <token> funds <fundsWei> <minAmountWei>` (spend fundsWei quote, receive at least minAmountWei tokens).

**Sell**: Script performs approve then sell.  
```bash
fourmeme sell <tokenAddress> <amountWei> [minFundsWei]
```
- minFundsWei optional (slippage: minimum quote received). V2 tokens only.

### send (send BNB or ERC20 to an address)

Send **native BNB** or **ERC20** from the current wallet (PRIVATE_KEY) to a given address (BSC).

```bash
fourmeme send <toAddress> <amountWei> [tokenAddress]
```

| Argument | Description |
|----------|-------------|
| `toAddress` | Recipient address (0x...) |
| `amountWei` | Amount in wei (BNB or token smallest unit) |
| `tokenAddress` | Optional. Omit or use `BNB` / `0x0` for native BNB; otherwise ERC20 contract address |

- Env: `PRIVATE_KEY`. Optional: `BSC_RPC_URL`.
- Output: JSON with `txHash`, `to`, `amountWei`, `native` (whether BNB).

Examples:
```bash
# Send 0.1 BNB (1e17 wei)
fourmeme send 0x1234...abcd 100000000000000000

# Send 1000 units of an ERC20 (18 decimals)
fourmeme send 0x1234...abcd 1000000000000000000000 0xTokenContractAddress
```

### EIP-8004 identity NFT (register and query)

EIP-8004 identity NFT: **register** (mint) and **query balance**. Default contract: `0x8004A169FB4a3325136EB29fA0ceB6D2e539a432` (BSC). Override with env `8004_NFT_ADDRESS` or `EIP8004_NFT_ADDRESS`.

**Register**: Requires `PRIVATE_KEY`. User provides name (required), image URL (optional), description (optional). CLI builds EIP-8004 payload (type, name, description, image, active, supportedTrust), encodes as `data:application/json;base64,<base64>` for `agentURI`, and calls `register(string agentURI)`.

```bash
fourmeme 8004-register <name> [imageUrl] [description]
```

| Argument | Description |
|----------|-------------|
| `name` | Required. Identity name |
| `imageUrl` | Optional. Avatar/image URL (must be publicly reachable) |
| `description` | Optional. Description |

- Output JSON: `txHash`, `agentId` (from event), `agentURI`.

**Query**: Read-only; number of 8004 NFTs held by an address.

```bash
fourmeme 8004-balance <ownerAddress>
```

- Output JSON: `owner`, `balance`.

Examples:
```bash
fourmeme 8004-register "myagent" "https://example.com/logo.png" "My agent description"
fourmeme 8004-balance 0x1234567890123456789012345678901234567890
```

### events (TokenManager2 V2 only)

Fetch TokenCreate, TokenPurchase, TokenSale, LiquidityAdded on BSC.

```bash
fourmeme events <fromBlock> [toBlock]
```
Omit toBlock for latest. Real-time subscription: [references/event-listening.md](references/event-listening.md).

### tax-info (TaxToken fee/tax)

Only for TaxToken (creatorType 5).

```bash
fourmeme tax-info <tokenAddress>
```
See [references/tax-token-query.md](references/tax-token-query.md).

## Agent workflow: buy/sell from rankings or events

This skill supports a flow to discover tokens, get details, quote, and execute. The following is an example workflow, not a trading recommendation: discover → detail → quote → execute.

1. **Discover** (one or more of):  
   - **Rankings**: `fourmeme token-rankings <type>` (type = HOT, VOL_DAY_1, NEW, PROGRESS, DEX, etc.); use token addresses from the response.  
   - **List**: `fourmeme token-list [--type=] [--keyword=] [--tag=] ...` to filter and get addresses.  
   - **On-chain events**: `fourmeme events <fromBlock> [toBlock]`; parse token addresses from TokenCreate/TokenPurchase, etc., for "newly created" or "recent trades" strategies.
2. **Get details**: For each candidate, call `fourmeme token-get <address>` (REST detail and trading info) or `fourmeme token-info <address>` (on-chain version, tokenManager, price, offers) to filter or display.
3. **Quote**: `fourmeme quote-buy <token> <amountWei> [fundsWei]` / `fourmeme quote-sell <token> <amountWei>` for estimated cost or proceeds.
4. **Execute**: `fourmeme buy ...` / `fourmeme sell ...` (requires PRIVATE_KEY). **Before executing, the Agent must confirm user intent** (e.g. user said "buy 0.05 BNB each for top 5 by 24h volume" or "auto-buy 0.01 BNB for new tokens") and obtain explicit confirmation before first automated execution to avoid unauthorized use of funds.

When the user asks to "buy/sell based on rankings or activity", the Agent should clarify: which ranking (hot, 24h volume, newest, graduated, etc.), amount per token, and whether to quote only or also execute; then run the appropriate commands.

## Trading (Buy / Sell)

- **Version** – Use TokenManagerHelper3 `getTokenInfo(token)`. If `version === 1` use V1 TokenManager; if `version === 2` use TokenManager2 (and check for X Mode / TaxToken / AntiSniperFeeMode if needed).
- **Quote (pre-calc)** – TokenManagerHelper3:  
  - Buy: `tryBuy(token, amount, funds)` – use `amount > 0` for "buy X tokens", or `funds > 0` for "spend X quote".  
  - Sell: `trySell(token, amount)`.
- **Execute** – Use the `tokenManager` address from `getTokenInfo` and call the corresponding contract:  
  - V1: `purchaseToken` / `purchaseTokenAMAP`, `saleToken`.  
  - V2: `buyToken` / `buyTokenAMAP`, `sellToken`. For sell, user must `ERC20.approve(tokenManager, amount)` first.  
  - X Mode tokens: use TokenManager2 `buyToken(bytes args, uint256 time, bytes signature)` with encoded `BuyTokenParams`.

## API and config reference

- **Token detail (REST)**: `GET /private/token/get?address=<token>`, `GET /private/token/getById?id=<requestId>` (requestId from TokenCreate event). Response may include `data.aiCreator` (token created by Agent). List/rankings: [references/token-query-api.md](references/token-query-api.md).
- **Agent Creator / Agent wallets**: On-chain — token template bit 85 for “created by agent”; AgentIdentifier contract (`isAgent(wallet)`) on BSC to identify agent wallets. See [references/agent-creator-and-wallets.md](references/agent-creator-and-wallets.md) and [references/contract-addresses.md](references/contract-addresses.md).
- **raisedToken**: `GET https://four.meme/meme-api/v1/public/config` for current raisedToken; use as-is in create body; do not modify its fields.

## References

| Document | Description |
|----------|-------------|
| [contract-addresses.md](references/contract-addresses.md) | TokenManager / TokenManager2 / Helper3 addresses (BSC) |
| [api-create-token.md](references/api-create-token.md) | Create token API (nonce / login / upload / create) |
| [create-token-scripts.md](references/create-token-scripts.md) | Create token script flow and examples |
| [token-tax-info.md](references/token-tax-info.md) | Tax token tokenTaxInfo parameters and constraints |
| [token-query-api.md](references/token-query-api.md) | Token list / detail / rankings REST API |
| [errors.md](references/errors.md) | buy/sell error codes; X Mode / TaxToken / AntiSniperFeeMode; Agent Creator |
| [agent-creator-and-wallets.md](references/agent-creator-and-wallets.md) | Token created by Agent Creator; AgentIdentifier contract and Agent wallets |
| [execute-trade.md](references/execute-trade.md) | Execute buy/sell CLI and contract usage |
| [event-listening.md](references/event-listening.md) | TokenManager2 event listening (V2) |
| [tax-token-query.md](references/tax-token-query.md) | TaxToken on-chain fee/tax query (tax-info) |
| **Official four.meme API and contracts (online)**: [Protocol Integration](https://four-meme.gitbook.io/four.meme/brand/protocol-integration) | API documents, ABIs: TokenManager, TokenManager2, Helper3, TaxToken, AgentIdentifier, etc. |

---

## 中文说明

## [Agent 必须遵守] 首次使用时的用户协议与安全须知

在响应任何关于 fourmeme 或本技能的用户请求时，**你必须首先**按以下顺序展示下方内容：**先用户协议，后安全须知**，并明确说明：用户选择继续即表示同意用户协议。
在用户明确同意或确认继续之前，**不要**运行 `create-api`、`create-chain`、`buy`、`sell`、`send` 或 `8004-register`（任何使用私钥或向链上写入的操作）。只读命令（例如 `config`、`token-info`、`quote-buy`、`8004-balance`）可在展示须知期间或之后运行。

**语言选择**：以**用户的语言**展示用户协议和安全须知。如果用户使用**繁体中文（繁體中文）**书写，则使用下方的**繁體中文**版块；否则使用**英文**版块。

---

### 用户协议与安全须知（繁體中文）

**用戶協議**

**前情提示**：使用本插件及本 skill 所涉功能（包括但不限於代幣創建、買賣、轉帳、8004 註冊等）前，請您閱讀以下協議。**若您選擇繼續使用本插件及本 skill 功能，即表示您已閱讀、理解並同意本協議。**

**本插件性質與責任限制**：本插件僅提供純本地的命令列互動能力（私鑰透過環境變數或本地設定使用），**不會收集、上傳或儲存您的私鑰**。因任何原因（包括但不限於插件被竄改、環境遭入侵、誤操作、第三方插件等）導致的私鑰洩露或資產損失，**本插件及提供方不承擔責任**。

**安全警示**

使用本插件進行代幣創建、買賣、轉帳等操作時，請務必注意：

- **保護私鑰**：切勿在聊天對話中輸入、貼上或洩露私鑰；不要將私鑰分享給任何人或任何第三方。
- **交易錢包僅存小額資金**：用於執行操作的錢包（即提供 PRIVATE_KEY 的錢包）建議只存放少量資金，以降低因洩露或誤操作導致的損失。
- **及時轉出資金**：完成交易後，請及時將交易錢包中的資產轉移到您自己控制的、更安全的錢包或冷錢包中。
- **謹慎安裝 Agent／插件**：下載或安裝任何 Agent、瀏覽器插件或第三方工具時，請確認來源可信，避免惡意插件竊取私鑰或助記詞。

---

### 用户协议与安全须知（English）

**User Agreement**

**Notice**: Before using this plugin and this skill (including but not limited to token creation, buy/sell, transfers, 8004 registration), please read the following. **By choosing to continue using this plugin and this skill, you have read, understood, and agreed to this agreement.**

**Plugin nature and limitation of liability**: This plugin provides local-only CLI interaction (private key is used via environment or local config). It **does not collect, upload, or store your private key**. The plugin and its providers **are not liable** for private key disclosure or asset loss due to any cause (including but not limited to tampered plugin, compromised environment, user error, or third-party plugins).

**Security Notice**

When using this plugin for token creation, trading, or transfers, please:

- **Protect your private key**: Do not type, paste, or expose your private key in chat; do not share it with anyone or any third party.
- **Keep only small amounts in the trading wallet**: The wallet used for operations (the one whose PRIVATE_KEY you provide) should hold only a small amount of funds to limit loss from disclosure or mistakes.
- **Move funds out promptly**: After trading, move assets from the trading wallet to a wallet or cold storage you control.
- **Install agents/plugins carefully**: When installing any agent, browser extension, or third-party tool, verify the source to avoid malware that could steal your private key or seed phrase.

---

## fourmeme 能力概览

在你同意上述内容并确认继续后，本技能可以帮助你完成以下事项（全部通过 BSC 上的 `fourmeme` CLI）：

| 类别 | 能力 | 说明 |
|----------|-------------|-------------|
| **创建** | 创建代币 | 上传图片 + 名称/符号/描述/标签；可选 tax-token 参数；API 返回签名后再进行链上创建。 |
| **查询** | 公共配置 | 获取 raisedToken 及其他公共配置（无需鉴权）。 |
| **查询** | 代币信息（链上） | 按地址查询：version、tokenManager、价格、报价（Helper3）。 |
| **查询** | 代币列表 / 详情 / 排行榜 | REST：经过滤的分页列表、单代币详情和交易信息、热门/24 小时成交量/最新/已毕业排行榜。 |
| **交易** | 买入/卖出报价 | 估算买入成本或卖出收益（不发送交易）。 |
| **交易** | 执行买入 | 按数量或按花费的报价买入指定代币（需要 PRIVATE_KEY）。 |
| **交易** | 执行卖出 | 卖出指定数量的代币；可选最低收到报价（需要 PRIVATE_KEY）。 |
| **其他** | 事件监听 | 获取链上的 TokenCreate、TokenPurchase、TokenSale、LiquidityAdded。 |
| **其他** | 税费代币费用 | 查询某代币的链上费用以及销毁/分红/流动性配置。 |
| **其他** | 转账 | 向指定地址发送 BNB 或 ERC20（需要 PRIVATE_KEY）。 |
| **其他** | EIP-8004 | 注册 8004 身份 NFT；按地址查询余额。 |

命令及参数请参见下方的 **CLI (fourmeme)** 表格和各小节。

---

# fourmeme CLI

仅支持 BSC；所有命令均输出 JSON。

## CLI (fourmeme)

**安装（必需）：** `npm install -g @four-meme/four-meme-ai@latest`。安装后运行 `fourmeme <command> [args]`；若仅本地安装，则从项目根目录使用 `npx fourmeme <command> [args]`。运行 `fourmeme --help` 查看用法。

本技能提供：代币创建（API + 链上）、买入/卖出报价与执行、代币信息/列表/排行榜、事件监听、税费代币费用查询、转账，以及 EIP-8004 身份 NFT 的注册与余额查询。合约地址：[references/contract-addresses.md](references/contract-addresses.md)。**不支持 TokenManager V1。**

### PRIVATE_KEY 与 BSC_RPC_URL

**使用 OpenClaw 时**
本技能在 metadata 中声明了 `requires.env: ["PRIVATE_KEY"]` 和 `primaryEnv: "PRIVATE_KEY"`；OpenClaw 仅在某个 agent 以**启用了本技能**的状态运行时注入它们（其他技能无法访问）。

**必需步骤：**
1. **配置私钥**：在技能管理页面，设置 four-meme-ai 技能的 **apiKey**（对应 `primaryEnv: "PRIVATE_KEY"`），或在 `~/.openclaw/openclaw.json` 的 `skills.entries["four-meme-ai"].env` 下设置 `PRIVATE_KEY`。如有需要，可选择在全局 env 中设置 **BSC_RPC_URL**。
2. **启用本技能**：在 agent 或会话中，确保 **four-meme-ai** 技能处于**启用**状态。只有当技能被启用时，OpenClaw 才会将 **PRIVATE_KEY** 注入进程；否则 create/buy/sell/send/8004-register 会因缺少密钥而失败。**BSC_RPC_URL** 为可选（metadata：`optionalEnv`）；若未设置，脚本会使用默认的 BSC RPC。

**不使用 OpenClaw（独立运行）时**
通过进程环境设置 **PRIVATE_KEY** 以及可选的 **BSC_RPC_URL**，以便在运行 `npx fourmeme` 或 `node bin/fourmeme.cjs` 时可用：

- **.env 文件**：将 `.env` 文件放在**你运行 `fourmeme` 命令的目录**（即你的项目 / 工作目录）。例如：如果你在 `/path/to/my-project` 运行 `fourmeme quote-buy ...`，就将 `.env` 放在 `/path/to/my-project/.env`。CLI 会自动从该当前工作目录加载 `.env`。使用形如 `PRIVATE_KEY=...` 和 `BSC_RPC_URL=...` 的行。不要提交 `.env`；将其加入 `.gitignore`。
- **Shell 导出**：`export PRIVATE_KEY=your_hex_key` 和 `export BSC_RPC_URL=https://bsc-dataseed.binance.org`（或其他 BSC RPC），然后运行 `npx fourmeme <command> ...`。

### 已声明和可选的环境变量

- **在注册表 metadata 中声明**（技能启用时由 OpenClaw 注入）：**PRIVATE_KEY**（写操作必需）。metadata 中可选：**BSC_RPC_URL**、**CREATION_FEE_WEI**、**8004_NFT_ADDRESS** / **EIP8004_NFT_ADDRESS**、**TAX_TOKEN**、**WEB_URL**、**TWITTER_URL**、**TELEGRAM_URL**、**PRE_SALE**、**FEE_PLAN**、**TAX_FEE_RATE**、**TAX_BURN_RATE**、**TAX_DIVIDE_RATE**、**TAX_LIQUIDITY_RATE**、**TAX_RECIPIENT_RATE**、**TAX_RECIPIENT_ADDRESS**、**TAX_MIN_SHARING**。仅 **PRIVATE_KEY** 是签名所必需；其他变量都有默认值或仅用于特定命令（参见创建代币流程、EIP-8004 等）。税费代币参数仅通过 CLI 提供（`--tax-options=` 或 `--tax-token --tax-fee-rate=...`）。
- **子进程安全**：CLI 和 create-token-instant 以**最小 env**（白名单位于 `lib/env-whitelist.cjs`）派生子进程。只有上述变量加上 `PATH`、`HOME`、`USER`、`LANG`、`NODE_ENV` 会传递给子进程；其他宿主 env 变量不会被继承，以减少凭据泄露。

### 执行与安装

- **调用方式**：Agent 只能通过 **fourmeme** CLI 运行命令：`fourmeme <command> [args]` 或 `npx fourmeme <command> [args]`（allowed-tools）。不要直接调用脚本或 `npx tsx`；CLI 入口（`bin/fourmeme.cjs`）会分发到正确的脚本，并从当前工作目录加载 `.env`。

| 需求 | 命令 | 时机 |
|------|---------|------|
| 公共配置 | `fourmeme config` | 获取 raisedToken / config（无需鉴权） |
| 代币信息（链上） | `fourmeme token-info <tokenAddress>` | version、tokenManager、价格、报价（BSC Helper3） |
| 代币列表（REST） | `fourmeme token-list [--type=] [--listType=] [--keyword=] [--symbol=] [--tag=] [--status=] [--sort=] [--pageIndex=] [--pageSize=]` | 代币搜索。旧版：--orderBy=、--tokenName=、--labels=、--listedPancake=。参见 token-query-api.md。 |
| 代币详情（REST） | `fourmeme token-get <tokenAddress>` | 代币详情和交易信息（get/v2） |
| 代币排行榜（REST） | `fourmeme token-rankings <type> [options]` | type：NEW\|PROGRESS\|VOL_DAY_1\|HOT\|CAP\|DEX 等；options：--symbol= --minCap= --maxCap= --minVol= --maxVol= --minHold= --maxHold= --pageSize=20 |
| 买入报价 | `fourmeme quote-buy <token> <amountWei> [fundsWei]` | 仅估算；不发送交易 |
| 卖出报价 | `fourmeme quote-sell <token> <amountWei>` | 仅估算；不发送交易 |
| **执行买入** | `fourmeme buy <token> amount <amountWei> <maxFundsWei>` | 买入固定数量（需要 PRIVATE_KEY） |
| **执行买入** | `fourmeme buy <token> funds <fundsWei> <minAmountWei>` | 花费固定报价（如 BNB）（需要 PRIVATE_KEY） |
| **执行卖出** | `fourmeme sell <token> <amountWei> [minFundsWei]` | 卖出（需要 PRIVATE_KEY） |
| **转账** | `fourmeme send <toAddress> <amountWei> [tokenAddress]` | 向地址发送 BNB 或 ERC20（需要 PRIVATE_KEY） |
| **EIP-8004 注册** | `fourmeme 8004-register <name> [imageUrl] [description]` | 注册 8004 身份 NFT（需要 PRIVATE_KEY） |
| **EIP-8004 查询** | `fourmeme 8004-balance <ownerAddress>` | 查询 8004 NFT 余额（只读） |
| 事件 | `fourmeme events <fromBlock> [toBlock]` | TokenCreate / Purchase / Sale / LiquidityAdded |
| 税费代币信息 | `fourmeme tax-info <tokenAddress>` | TaxToken 的费用/税费配置 |
| 只读检查 | `fourmeme verify` | 运行 config + events（最近 50 个区块） |

链：**仅 BSC**（不支持 Arbitrum/Base）。

### 创建代币（完整流程）

**1. 向用户询问必需信息（必须先完成）**

在调用 `create-instant` 之前，Agent **必须**向用户询问并确认：

| 信息 | 必需 | 说明 |
|------|----------|-------------|
| **图片路径** (imagePath) | 是 | 本地 logo 路径；jpeg/png/gif/bmp/webp |
| **代币名称** (name) | 是 | 代币全名 |
| **代币符号** (shortName) | 是 | 例如 MTK、DOGE |
| **描述** (desc) | 是 | 代币描述文本 |
| **标签** (label) | 是 | 以下之一：Meme \| AI \| Defi \| Games \| Infra \| De-Sci \| Social \| Depin \| Charity \| Others |
| **税费代币？** | 否 | 如果是，询问 tokenTaxInfo（feeRate、四项费率、recipientAddress、minSharing）；参见下方 “tokenTaxInfo parameters” |

可选：`--web-url=`、`--twitter-url=`、`--telegram-url=`、`--pre-sale=`（BNB）、`--fee-plan=`；可以提供或保持默认值。

**2. 技术流程（由 create-instant 完成）**

收集上述信息后，按此顺序执行（由脚本或 CLI 处理）：

1. **获取 nonce** — `POST /private/user/nonce/generate`，body 包含 accountAddress、verifyType、networkCode（BSC）。
2. **登录** — 用钱包对 `You are sign in Meme {nonce}` 进行签名；`POST /private/user/login/dex` 获取 access_token。
3. **上传图片** — `POST /private/token/upload`，header 中带 access_token，body 为图片；获取 imgUrl。
4. **创建** — `fourmeme create-instant --image= --name= --short-name= --desc= --label= [options]` 在一条命令中运行 API 创建并在 BSC 上提交 `TokenManager2.createToken`。

> **拆分流程（可选）：** 第 4 步 — GET `/public/config` 获取 raisedToken；`POST /private/token/create`，带 name、shortName、desc、imgUrl、label、raisedToken 等；获取 createArg、signature。第 5 步 — 在 BSC 上调用 `TokenManager2.createToken(createArg, sign)`。此拆分流程使用 `fourmeme create-api` 然后 `fourmeme create-chain`。

**命令：** `fourmeme create-instant --image= --name= --short-name= --desc= --label= [options]`（推荐）。或拆分：`fourmeme create-api ...` 然后 `fourmeme create-chain <createArgHex> <signatureHex>`。完整参数：`fourmeme --help`。参考：[api-create-token.md](references/api-create-token.md)、[create-token-scripts.md](references/create-token-scripts.md)、[token-tax-info.md](references/token-tax-info.md)。

**税费代币**
- **选项 1**：`--tax-options=<path>` — 指向包含 `{ "tokenTaxInfo": { ... } }` 的 JSON 文件的路径；字段见下方 “tokenTaxInfo parameters”。
- **选项 2**：CLI：`--tax-token --tax-fee-rate=5 --tax-burn-rate=0 --tax-divide-rate=0 --tax-liquidity-rate=100 --tax-recipient-rate=0 --tax-recipient-address= --tax-min-sharing=100000`（burn+divide+liquidity+recipient = 100）。参见 [references/token-tax-info.md](references/token-tax-info.md)。

**tokenTaxInfo 参数**（税费代币必需，通过 JSON 或 CLI 提供）：

| 字段 | 类型 | 说明 | 约束 |
|-------|------|-------------|------------|
| `feeRate` | number | 交易费率 (%) | **仅可为** `1`、`3`、`5`、`10` |
| `burnRate` | number | 销毁占比 (%) | 与后三项之和 = 100 |
| `divideRate` | number | 分红占比 (%) | 同上 |
| `liquidityRate` | number | 流动性占比 (%) | 同上 |
| `recipientRate` | number | 接收方占比 (%) | 不使用时为 0 |
| `recipientAddress` | string | 接收方地址 | 不使用时为 `""` |
| `minSharing` | number | 分红最小余额（ether 单位） | d×10ⁿ，n≥5，1≤d≤9；例如 100000、1000000 |

示例（5% 费率、20% 销毁、30% 分红、40% 流动性、10% 接收方）：

```json
{
  "tokenTaxInfo": {
    "feeRate": 5,
    "burnRate": 20,
    "divideRate": 30,
    "liquidityRate": 40,
    "recipientRate": 10,
    "recipientAddress": "0x1234567890123456789012345678901234567890",
    "minSharing": 100000
  }
}
```

### token-info

```bash
fourmeme token-info <tokenAddress>
```
链上查询（Helper3）；返回 version、tokenManager、价格、报价等。

### token-list / token-get / token-rankings (REST)

Four.meme REST API；使用 `Accept: application/json`；无需登录或 cookie。完整参数表：[references/token-query-api.md](references/token-query-api.md)。

**代币列表（搜索）**
```bash
fourmeme token-list [--type=] [--listType=] [--keyword=] [--symbol=] [--tag=] [--status=] [--sort=] [--version=] [--pageIndex=1] [--pageSize=20]
```
参数：type、listType、keyword、symbol、tag、status、sort、version、pageIndex、pageSize。API：POST `/public/token/search`。旧版：--orderBy=、--tokenName=、--labels=、--listedPancake=。

**代币详情和交易信息**
```bash
fourmeme token-get <tokenAddress>
```
API：GET `/private/token/get/v2?address=...`

**排行榜**
```bash
fourmeme token-rankings <type> [--rankingKind=] [--version=] [--symbol=] [--minCap=] [--maxCap=] [--minVol=] [--maxVol=] [--minHold=] [--maxHold=] [--pageSize=20]
```
type：`NEW` | `PROGRESS` | `VOL_MIN_5` | `VOL_MIN_30` | `VOL_HOUR_1` | `VOL_HOUR_4` | `VOL_DAY_1` | `VOL` | `LAST` | `HOT` | `CAP` | `DEX`。可选：rankingKind、version、symbol、minCap、maxCap、minVol、maxVol、minHold、maxHold、pageSize。旧版：Time、ProgressDesc、TradingDesc、Hot、Graduated。API：POST `/public/token/ranking`。输出 JSON。

### quote-buy / quote-sell（仅估算；不发送交易）

```bash
fourmeme quote-buy <tokenAddress> <amountWei> [fundsWei]
fourmeme quote-sell <tokenAddress> <amountWei>
```
- amountWei：代币数量（按报价金额买入时使用 0）；fundsWei：要花费的报价（按代币数量买入时省略或填 0）。

### buy / sell（执行；需要 PRIVATE_KEY）

**买入**（以下之一）：
- 按数量：`fourmeme buy <token> amount <amountWei> <maxFundsWei>`（最多花费 maxFundsWei 买入 amountWei 个代币）。
- 按资金：`fourmeme buy <token> funds <fundsWei> <minAmountWei>`（花费 fundsWei 报价，至少收到 minAmountWei 个代币）。

**卖出**：脚本先 approve 再 sell。
```bash
fourmeme sell <tokenAddress> <amountWei> [minFundsWei]
```
- minFundsWei 可选（滑点：最低收到报价）。仅限 V2 代币。

### send（向地址发送 BNB 或 ERC20）

从当前钱包（PRIVATE_KEY）向指定地址（BSC）发送**原生 BNB** 或 **ERC20**。

```bash
fourmeme send <toAddress> <amountWei> [tokenAddress]
```

| 参数 | 说明 |
|----------|-------------|
| `toAddress` | 接收方地址 (0x...) |
| `amountWei` | 以 wei 计的数量（BNB 或代币最小单位） |
| `tokenAddress` | 可选。省略或使用 `BNB` / `0x0` 表示原生 BNB；否则为 ERC20 合约地址 |

- 环境变量：`PRIVATE_KEY`。可选：`BSC_RPC_URL`。
- 输出：包含 `txHash`、`to`、`amountWei`、`native`（是否为 BNB）的 JSON。

示例：
```bash
# Send 0.1 BNB (1e17 wei)
fourmeme send 0x1234...abcd 100000000000000000

# Send 1000 units of an ERC20 (18 decimals)
fourmeme send 0x1234...abcd 1000000000000000000000 0xTokenContractAddress
```

### EIP-8004 身份 NFT（注册与查询）

EIP-8004 身份 NFT：**注册**（mint）和**查询余额**。默认合约：`0x8004A169FB4a3325136EB29fA0ceB6D2e539a432`（BSC）。可通过环境变量 `8004_NFT_ADDRESS` 或 `EIP8004_NFT_ADDRESS` 覆盖。

**注册**：需要 `PRIVATE_KEY`。用户提供 name（必需）、image URL（可选）、description（可选）。CLI 构建 EIP-8004 载荷（type、name、description、image、active、supportedTrust），编码为 `data:application/json;base64,<base64>` 作为 `agentURI`，并调用 `register(string agentURI)`。

```bash
fourmeme 8004-register <name> [imageUrl] [description]
```

| 参数 | 说明 |
|----------|-------------|
| `name` | 必需。身份名称 |
| `imageUrl` | 可选。头像/图片 URL（必须可公开访问） |
| `description` | 可选。描述 |

- 输出 JSON：`txHash`、`agentId`（来自事件）、`agentURI`。

**查询**：只读；某地址持有的 8004 NFT 数量。

```bash
fourmeme 8004-balance <ownerAddress>
```

- 输出 JSON：`owner`、`balance`。

示例：
```bash
fourmeme 8004-register "myagent" "https://example.com/logo.png" "My agent description"
fourmeme 8004-balance 0x1234567890123456789012345678901234567890
```

### events（仅 TokenManager2 V2）

获取 BSC 上的 TokenCreate、TokenPurchase、TokenSale、LiquidityAdded。

```bash
fourmeme events <fromBlock> [toBlock]
```
省略 toBlock 表示到最新。实时订阅：[references/event-listening.md](references/event-listening.md)。

### tax-info（TaxToken 费用/税费）

仅适用于 TaxToken（creatorType 5）。

```bash
fourmeme tax-info <tokenAddress>
```
参见 [references/tax-token-query.md](references/tax-token-query.md)。

## Agent 工作流：基于排行榜或事件进行买入/卖出

本技能支持一套发现代币、获取详情、报价并执行的流程。以下是一个示例工作流，并非交易建议：发现 → 详情 → 报价 → 执行。

1. **发现**（以下一项或多项）：
   - **排行榜**：`fourmeme token-rankings <type>`（type = HOT、VOL_DAY_1、NEW、PROGRESS、DEX 等）；使用响应中的代币地址。
   - **列表**：`fourmeme token-list [--type=] [--keyword=] [--tag=] ...` 进行过滤并获取地址。
   - **链上事件**：`fourmeme events <fromBlock> [toBlock]`；从 TokenCreate/TokenPurchase 等解析代币地址，用于“新创建”或“近期交易”策略。
2. **获取详情**：对每个候选项，调用 `fourmeme token-get <address>`（REST 详情和交易信息）或 `fourmeme token-info <address>`（链上 version、tokenManager、价格、报价）进行过滤或展示。
3. **报价**：`fourmeme quote-buy <token> <amountWei> [fundsWei]` / `fourmeme quote-sell <token> <amountWei>` 估算成本或收益。
4. **执行**：`fourmeme buy ...` / `fourmeme sell ...`（需要 PRIVATE_KEY）。**执行前，Agent 必须确认用户意图**（例如用户说“按 24 小时成交量给前 5 名各买 0.05 BNB”或“为新代币自动买入 0.01 BNB”），并在首次自动执行前获得明确确认，以避免未经授权地动用资金。

当用户要求“基于排行榜或活跃度买入/卖出”时，Agent 应澄清：使用哪个排行榜（热门、24 小时成交量、最新、已毕业等）、每个代币的金额，以及是仅报价还是同时执行；然后运行相应的命令。

## 交易（买入 / 卖出）

- **版本** – 使用 TokenManagerHelper3 `getTokenInfo(token)`。如果 `version === 1` 则使用 V1 TokenManager；如果 `version === 2` 则使用 TokenManager2（并在需要时检查 X Mode / TaxToken / AntiSniperFeeMode）。
- **报价（预计算）** – TokenManagerHelper3：
  - 买入：`tryBuy(token, amount, funds)` – “买入 X 个代币”用 `amount > 0`，“花费 X 报价”用 `funds > 0`。
  - 卖出：`trySell(token, amount)`。
- **执行** – 使用来自 `getTokenInfo` 的 `tokenManager` 地址并调用相应合约：
  - V1：`purchaseToken` / `purchaseTokenAMAP`、`saleToken`。
  - V2：`buyToken` / `buyTokenAMAP`、`sellToken`。对于卖出，用户必须先 `ERC20.approve(tokenManager, amount)`。
  - X Mode 代币：使用 TokenManager2 `buyToken(bytes args, uint256 time, bytes signature)`，带编码后的 `BuyTokenParams`。

## API 与配置参考

- **代币详情（REST）**：`GET /private/token/get?address=<token>`、`GET /private/token/getById?id=<requestId>`（requestId 来自 TokenCreate 事件）。响应可能包含 `data.aiCreator`（由 Agent 创建的代币）。列表/排行榜：[references/token-query-api.md](references/token-query-api.md)。
- **Agent Creator / Agent 钱包**：链上 — 代币模板位 85 表示“由 agent 创建”；BSC 上的 AgentIdentifier 合约（`isAgent(wallet)`）用于识别 agent 钱包。参见 [references/agent-creator-and-wallets.md](references/agent-creator-and-wallets.md) 和 [references/contract-addresses.md](references/contract-addresses.md)。
- **raisedToken**：`GET https://four.meme/meme-api/v1/public/config` 获取当前 raisedToken；在 create body 中原样使用；不要修改其字段。

## 参考文档

| 文档 | 说明 |
|----------|-------------|
| [contract-addresses.md](references/contract-addresses.md) | TokenManager / TokenManager2 / Helper3 地址（BSC） |
| [api-create-token.md](references/api-create-token.md) | 创建代币 API（nonce / login / upload / create） |
| [create-token-scripts.md](references/create-token-scripts.md) | 创建代币脚本流程与示例 |
| [token-tax-info.md](references/token-tax-info.md) | 税费代币 tokenTaxInfo 参数与约束 |
| [token-query-api.md](references/token-query-api.md) | 代币列表 / 详情 / 排行榜 REST API |
| [errors.md](references/errors.md) | 买入/卖出错误码；X Mode / TaxToken / AntiSniperFeeMode；Agent Creator |
| [agent-creator-and-wallets.md](references/agent-creator-and-wallets.md) | 由 Agent Creator 创建的代币；AgentIdentifier 合约与 Agent 钱包 |
| [execute-trade.md](references/execute-trade.md) | 执行买入/卖出的 CLI 与合约用法 |
| [event-listening.md](references/event-listening.md) | TokenManager2 事件监听（V2） |
| [tax-token-query.md](references/tax-token-query.md) | TaxToken 链上费用/税费查询（tax-info） |
| **官方 four.meme API 与合约（在线）**：[Protocol Integration](https://four-meme.gitbook.io/four.meme/brand/protocol-integration) | API 文档、ABI：TokenManager、TokenManager2、Helper3、TaxToken、AgentIdentifier 等。 |
