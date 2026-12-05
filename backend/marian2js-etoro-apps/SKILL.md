---
name: etoro-apps
version: 1.0.0
description: 使代理能够与 eToro API 交互，以访问市场数据、投资组合和社交功能，并以编程方式执行交易。支持 OAuth SSO 和手动 API 密钥身份验证。
description_en: "Enables agents to interact with eToro API to access market data, portfolio and social features, and execute trades programmatically. Supports OAuth SSO and manual API key authentication."
description_ar: "يُمكّن الوكلاء من التفاعل مع eToro API للوصول إلى بيانات السوق والمحفظة والميزات الاجتماعية وتنفيذ الصفقات برمجيًا. يدعم OAuth SSO والمصادقة اليدوية API للمفاتيح."
description_ms: "Membolehkan ejen berinteraksi dengan API eToro untuk mengakses data pasaran, portfolio dan ciri sosial, serta melaksanakan dagangan secara pengaturcaraan. Menyokong SSO OAuth dan pengesahan kunci API manual."
description_vi: "Cho phép tác nhân tương tác với API eToro để truy cập dữ liệu thị trường, danh mục đầu tư và tính năng xã hội, đồng thời thực hiện giao dịch theo lập trình. Hỗ trợ SSO OAuth và xác thực khóa API thủ công."
homepage: https://api-portal.etoro.com/
metadata:
  {
    "openclaw":
      {
        "emoji": "📈",
        "category": "finance",
        "api_base": "https://public-api.etoro.com/api/v1",
      },
  }
---

# eToro Public API

Base URL: `https://public-api.etoro.com/api/v1`

## About

This skill allows to interact with the user's eToro account programatically, including executing trades.

## Authentication & Required Headers

The eToro API supports **two** authentication methods. Both use the same base URL and endpoints — only the auth headers differ.

### Method 1 — OAuth SSO (Bearer Token)

If the user authenticated via **"Login with eToro"** (SSO/OAuth), an `access_token` is available from the token exchange.

**Headers (every request):**

- `x-request-id`: unique UUID per request
- `Authorization`: `Bearer <access_token>`

Where `access_token` comes from:

1. User clicks "Login with eToro" → redirects to `https://www.etoro.com/sso/` with PKCE challenge.
2. User authenticates on eToro's side.
3. eToro redirects back with an authorization `code`.
4. The code is exchanged for tokens via `POST https://www.etoro.com/sso/oidc/token`:
   - `grant_type=authorization_code`
   - `code=<auth_code>`
   - `redirect_uri=<callback_url>`
   - `code_verifier=<pkce_verifier>`
   - Plus `Authorization: Basic <base64(client_id:client_secret)>` header
5. Response contains:
   - `access_token` — **this is the Bearer token for API calls** (~2130 chars, JWT)
   - `id_token` — JWT with user identity (`sub` claim = 128-char encoded user ID)
   - `token_type`: `"Bearer"`
   - `expires_in`: (varies)

Example:

```bash
curl -X GET "https://public-api.etoro.com/api/v1/watchlists" \
  -H "x-request-id: <UUID>" \
  -H "Authorization: Bearer <access_token>"
```

### Method 2 — Manual API Keys

If the user provides API keys manually (no OAuth), use key-based auth.

**Keys (request from the user on install)**

- **Public API Key**: application
- **User Key**: user account
- **Environment**: Real Portfolio or Virtual Portfolio (real/demo)

**Key generation (user-facing):**

1. Log in to eToro.
2. Settings > Trading.
3. Create New Key.
4. Choose **Environment** (Real or Virtual/Demo) and **Permissions** (Read or Write).
5. Verify identity and copy the generated User Key.

**Headers (every request):**

- `x-request-id`: unique UUID per request
- `x-api-key`: Public API Key (`<PUBLIC_KEY>`)
- `x-user-key`: User Key (`<USER_KEY>`)

Example:

```bash
curl -X GET "https://public-api.etoro.com/api/v1/watchlists" \
  -H "x-request-id: <UUID>" \
  -H "x-api-key: <PUBLIC_KEY>" \
  -H "x-user-key: <USER_KEY>"
```

### Choosing the Auth Method in Code

When making requests, check which credentials are available:

```typescript
if (ctx.accessToken) {
  // SSO auth — Bearer token from OAuth token exchange
  headers["Authorization"] = `Bearer ${ctx.accessToken}`;
} else {
  // Manual API key auth
  headers["x-api-key"] = ctx.apiKey;
  headers["x-user-key"] = ctx.userKey;
}
```

## Request Conventions

- **All paths below are relative to the Base URL** (which already includes `/api/v1`).  
  Example: `GET /watchlists` means `GET https://public-api.etoro.com/api/v1/watchlists`.
- Query params go in the URL, path params go in the URL path.
- For query params that are documented as `array`, send them as **comma-separated values** (e.g., `instrumentIds=1001,1002`).
- Pagination patterns vary by endpoint:
  - Search: `pageNumber`, `pageSize`
  - People search & trade history: `page`, `pageSize`
  - Feeds: `take`, `offset`
  - Watchlist items listing: `pageNumber`, `itemsPerPage`
- **Casing matters** for request bodies:
  - Trading execution uses **PascalCase** fields (e.g., `InstrumentID`, `IsBuy`, `Leverage`).
  - Market close body uses `InstrumentId` (capital I, lowercase d).
  - Watchlist items use `ItemId`, `ItemType`, `ItemRank`.
  - Feeds post body uses lower camel (`owner`, `message`, `tags`, `mentions`, `attachments`).
- Some responses may use different casing for similar concepts (e.g., `instrumentId` vs `InstrumentID`). When extracting IDs, handle both if present.

## Demo vs Real Trading

- Use **demo execution endpoints** (contain `/demo/`) for testing and paper trading.
- Use **non-demo execution endpoints** for real trading.
- For portfolio/PnL:
  - Demo: `/trading/info/demo/*`
  - Real: `/trading/info/portfolio` and `/trading/info/real/pnl`
- Ensure your key environment matches the endpoint (Virtual vs Real). Each User Key is associated with a specific environment.

## Use Defaults

- Important: You don't need to specify all parameters. If the user doesn't specify leverage for example, don't send it on the API request.

## Quick Start (Demo Trade)

1. **Resolve `instrumentId`** using search.  
   `fields` is required on search requests.

```bash
curl -X GET "https://public-api.etoro.com/api/v1/market-data/search?internalSymbolFull=BTC&fields=instrumentId,internalSymbolFull,displayname" \
  -H "Authorization: Bearer <access_token>" \
  -H "x-request-id: <UUID>"
```

2. **Place a demo market order by amount** (PascalCase body):

```bash
curl -X POST "https://public-api.etoro.com/api/v1/trading/execution/demo/market-open-orders/by-amount" \
  -H "Authorization: Bearer <access_token>" \
  -H "x-request-id: <UUID>" \
  -H "Content-Type: application/json" \
  -d '{
    "InstrumentID": 100000,
    "IsBuy": true,
    "Leverage": 1,
    "Amount": 100
  }'
```

> **Note:** The examples above use OAuth (Bearer token). For API key auth, replace the `Authorization` header with `x-api-key` and `x-user-key` headers instead.

## Common IDs

- `instrumentId`: from Search or Instruments metadata
- `positionId`: from Portfolio endpoints
- `orderId`: from execution responses or Portfolio endpoints
- `marketId`: used by instrument feed endpoints (typically available in instrument metadata/search fields)
- `userId`: numeric eToro user ID (often referred to as **CID** in responses; discover via People endpoints/search)
- `watchlistId`: from watchlists list/create endpoints

## Market Data (Requests)

**Search instruments**

- `GET /market-data/search`
- Required query: `fields` (comma-separated list of instrument fields to return)
- Optional: `searchText`, `pageSize`, `pageNumber`, `sort`
- The Search endpoint supports filtering by fields returned in results; for exact symbol lookup, use `internalSymbolFull` as a query param and verify the exact match.
- Recommended minimal `fields` when you need IDs: include the instrument identifier (may appear as `instrumentId` or `InstrumentID`), plus `internalSymbolFull` and `displayname` (and `marketId` if you plan to use Feeds).

**Metadata**

- `GET /market-data/instruments`  
  Filters: `instrumentIds`, `exchangeIds`, `stocksIndustryIds`, `instrumentTypeIds`.

**Prices & history**

- `GET /market-data/instruments/rates`  
  Required: `instrumentIds` (comma-separated).
- `GET /market-data/instruments/history/closing-price`  
  Returns historical closing prices for all instruments (bulk).
- `GET /market-data/instruments/{instrumentId}/history/candles/{direction}/{interval}/{candlesCount}`  
  `direction`: `asc` or `desc`. `candlesCount` max 1000.  
  Use only supported `interval` values (confirm via docs if unsure).

**Reference data**

- `GET /market-data/exchanges` (optional `exchangeIds`)
- `GET /market-data/instrument-types`
- `GET /market-data/stocks-industries` (optional `stocksIndustryIds`)

## Trading Execution (Requests)

> Requires appropriate permissions (typically **Write**) and the correct environment (Demo vs Real).

### Market Open Orders (by amount)

Endpoints:

- `POST /trading/execution/demo/market-open-orders/by-amount`
- `POST /trading/execution/market-open-orders/by-amount`

Body (PascalCase, JSON):

- **Required:** `InstrumentID`, `IsBuy`, `Leverage`, `Amount`
- **Optional:** `StopLossRate`, `TakeProfitRate`, `IsTslEnabled`, `IsNoStopLoss`, `IsNoTakeProfit`

### Market Open Orders (by units)

Endpoints:

- `POST /trading/execution/demo/market-open-orders/by-units`
- `POST /trading/execution/market-open-orders/by-units`

Body (PascalCase, JSON):

- **Required:** `InstrumentID`, `IsBuy`, `Leverage`, `AmountInUnits`
- **Optional:** `StopLossRate`, `TakeProfitRate`, `IsTslEnabled`, `IsNoStopLoss`, `IsNoTakeProfit`

### Cancel Market Open Orders

Endpoints:

- `DELETE /trading/execution/demo/market-open-orders/{orderId}`
- `DELETE /trading/execution/market-open-orders/{orderId}`

### Market Close Orders

Endpoints:

- `POST /trading/execution/demo/market-close-orders/positions/{positionId}`
- `POST /trading/execution/market-close-orders/positions/{positionId}`
- `DELETE /trading/execution/demo/market-close-orders/{orderId}`
- `DELETE /trading/execution/market-close-orders/{orderId}`

Body (JSON):

- **Required:** `InstrumentId`
- **Optional:** `UnitsToDeduct` (number or `null`)

Partial close: set `UnitsToDeduct`.  
Full close: set `UnitsToDeduct` to `null`.  
You must close by `positionId`, not by symbol.

### Market-if-touched (Limit) Orders

Endpoints:

- `POST /trading/execution/demo/limit-orders`
- `DELETE /trading/execution/demo/limit-orders/{orderId}`
- `POST /trading/execution/limit-orders`
- `DELETE /trading/execution/limit-orders/{orderId}`

Body (PascalCase, JSON):

- **Required:** `InstrumentID`, `IsBuy`, `Leverage`, **`Rate`**, and **one of** `Amount` **or** `AmountInUnits`
- **Optional:** `StopLossRate`, `TakeProfitRate`, `IsTslEnabled`, `IsNoStopLoss`, `IsNoTakeProfit`
- **Do not send:** `IsDiscounted`, `CID`

## Trading Info & Portfolio (Requests)

- `GET /trading/info/demo/pnl`
- `GET /trading/info/real/pnl`
- `GET /trading/info/demo/portfolio`
- `GET /trading/info/portfolio`  
  Use these to discover `positionId` and `orderId` for close/cancel flows.
- `GET /trading/info/trade/history`  
  Required: `minDate` (YYYY-MM-DD). Optional: `page`, `pageSize`.

## Watchlists (Requests)

**User watchlists**

- `GET /watchlists`  
  Optional: `itemsPerPageForSingle`, `ensureBuiltinWatchlists`, `addRelatedAssets`.
- `GET /watchlists/{watchlistId}`  
  Optional: `pageNumber`, `itemsPerPage`.
- `POST /watchlists`  
  Query: `name` (required), `type`, `dynamicQuery` (optional). (Uses query params, not a JSON body.)
- `PUT /watchlists/{watchlistId}`  
  Query: `newName` (required). (Uses query params, not a JSON body.)
- `DELETE /watchlists/{watchlistId}`

**Watchlist items (body schema)**

`WatchlistItemDto` fields:

- `ItemId` (required, int)
- `ItemType` (required, string: `Instrument` or `Person`)
- `ItemRank` (optional, int)

Endpoints:

- `POST /watchlists/{watchlistId}/items`
- `PUT /watchlists/{watchlistId}/items`
- `DELETE /watchlists/{watchlistId}/items`

Example body:

```json
[
  { "ItemId": 12345, "ItemType": "Instrument", "ItemRank": 1 },
  { "ItemId": 67890, "ItemType": "Instrument", "ItemRank": 2 }
]
```

**Default watchlists**

- `POST /watchlists/default-watchlist/selected-items`
- `GET /watchlists/default-watchlists/items`  
  Optional: `itemsLimit`, `itemsPerPage`.
- `POST /watchlists/newasdefault-watchlist`  
  Query: `name` (required), `type`, `dynamicQuery` (optional).
- `PUT /watchlists/setUserSelectedUserDefault/{watchlistId}`
- `PUT /watchlists/rank/{watchlistId}`  
  Query: `newRank` (required).

**Public watchlists**

- `GET /watchlists/public/{userId}`
- `GET /watchlists/public/{userId}/{watchlistId}`

## Feeds (Requests)

**Read feeds**

- `GET /feeds/instrument/{marketId}`  
  Optional: `requesterUserId`, `take`, `offset`, `badgesExperimentIsEnabled`, `reactionsPageSize`.
- `GET /feeds/user/{userId}`  
  Optional: `requesterUserId`, `take`, `offset`, `badgesExperimentIsEnabled`, `reactionsPageSize`.

Notes:

- `marketId` is associated with an instrument (typically available via instrument metadata/search if you include it in `fields`).
- `userId` is a numeric user identifier (CID). If you only have a username, discover the numeric ID via People endpoints (see User Info & Analytics).

**Create post**

- `POST /feeds/post`
- Body fields (lower camel, JSON):
  - `owner` (int)
  - `message` (string)
  - `tags`: `{ "tags": [{ "name": "...", "id": "..." }] }`
  - `mentions`: `{ "mentions": [{ "userName": "...", "id": "...", "isD irect": true }] }`
  - `attachments`: array of objects with `url`, `title`, `host`, `description`, `mediaType`, and optional `media`.

Minimal example:

```json
{ "message": "Hello eToro feed!" }
```

## Curated Lists & Recommendations (Requests)

- `GET /curated-lists`
- `GET /market-recommendations/{itemsCount}`

## Popular Investors (Copiers)

- `GET /pi-data/copiers`

## User Info & Analytics (Requests)

- `GET /user-info/people`  
  Optional: `usernames`, `cidList`.  
  Use this to map **username ↔ CID (userId)** when you need numeric `userId` for feeds/public watchlists.
- `GET /user-info/people/search`  
  Required: `period`. Optional: `page`, `pageSize`, `sort`, `popularInvestor`, `gainMax`, `maxDailyRiskScoreMin`, `maxDailyRiskScoreMax`, `maxMonthlyRiskScoreMin`, `maxMonthlyRiskScoreMax`, `weeksSinceRegistrationMin`, `countryId`, `instrumentId`, `instrumentPctMin`, `instrumentPctMax`, `isTestAccount`, and other filters.
- `GET /user-info/people/{username}/gain`
- `GET /user-info/people/{username}/daily-gain`  
  Required: `minDate`, `maxDate`, `type` (`Daily` or `Period`).
- `GET /user-info/people/{username}/portfolio/live`
- `GET /user-info/people/{username}/tradeinfo`  
  Required: `period` (e.g., `LastTwoYears`).

## Responses & Schemas

For response schemas and full examples, refer to:

- https://api-portal.etoro.com/
- MCP server: `https://api-portal.etoro.com/mcp`

---

## 中文说明

# eToro 公共 API

基础 URL：`https://public-api.etoro.com/api/v1`

## 关于

此技能允许以编程方式与用户的 eToro 账户进行交互，包括执行交易。

## 身份验证与必需的请求头

eToro API 支持**两种**身份验证方法。两者使用相同的基础 URL 和端点——仅认证请求头不同。

### 方法 1 —— OAuth SSO（Bearer 令牌）

如果用户通过**"使用 eToro 登录"**（SSO/OAuth）进行身份验证，则可从令牌交换中获得 `access_token`。

**请求头（每次请求）：**

- `x-request-id`：每次请求唯一的 UUID
- `Authorization`：`Bearer <access_token>`

`access_token` 的来源如下：

1. 用户点击"使用 eToro 登录" → 携带 PKCE challenge 重定向到 `https://www.etoro.com/sso/`。
2. 用户在 eToro 一侧完成身份验证。
3. eToro 携带授权 `code` 重定向回来。
4. 通过 `POST https://www.etoro.com/sso/oidc/token` 用该 code 换取令牌：
   - `grant_type=authorization_code`
   - `code=<auth_code>`
   - `redirect_uri=<callback_url>`
   - `code_verifier=<pkce_verifier>`
   - 外加 `Authorization: Basic <base64(client_id:client_secret)>` 请求头
5. 响应中包含：
   - `access_token` —— **这是用于 API 调用的 Bearer 令牌**（约 2130 个字符，JWT）
   - `id_token` —— 包含用户身份的 JWT（`sub` claim = 128 个字符的编码用户 ID）
   - `token_type`：`"Bearer"`
   - `expires_in`：（不固定）

示例：

```bash
curl -X GET "https://public-api.etoro.com/api/v1/watchlists" \
  -H "x-request-id: <UUID>" \
  -H "Authorization: Bearer <access_token>"
```

### 方法 2 —— 手动 API 密钥

如果用户手动提供 API 密钥（不使用 OAuth），则使用基于密钥的认证。

**密钥（安装时向用户索取）**

- **Public API Key**：应用程序
- **User Key**：用户账户
- **Environment**：真实投资组合或虚拟投资组合（real/demo）

**生成密钥（面向用户）：**

1. 登录 eToro。
2. 设置 > Trading。
3. Create New Key。
4. 选择 **Environment**（Real 或 Virtual/Demo）和 **Permissions**（Read 或 Write）。
5. 验证身份并复制生成的 User Key。

**请求头（每次请求）：**

- `x-request-id`：每次请求唯一的 UUID
- `x-api-key`：Public API Key（`<PUBLIC_KEY>`）
- `x-user-key`：User Key（`<USER_KEY>`）

示例：

```bash
curl -X GET "https://public-api.etoro.com/api/v1/watchlists" \
  -H "x-request-id: <UUID>" \
  -H "x-api-key: <PUBLIC_KEY>" \
  -H "x-user-key: <USER_KEY>"
```

### 在代码中选择认证方法

发起请求时，检查可用的凭据：

```typescript
if (ctx.accessToken) {
  // SSO auth — Bearer token from OAuth token exchange
  headers["Authorization"] = `Bearer ${ctx.accessToken}`;
} else {
  // Manual API key auth
  headers["x-api-key"] = ctx.apiKey;
  headers["x-user-key"] = ctx.userKey;
}
```

## 请求约定

- **以下所有路径均相对于基础 URL**（该 URL 已包含 `/api/v1`）。  
  例如：`GET /watchlists` 表示 `GET https://public-api.etoro.com/api/v1/watchlists`。
- 查询参数放在 URL 中，路径参数放在 URL 路径中。
- 对于文档中标注为 `array` 的查询参数，请以**逗号分隔的值**形式发送（例如 `instrumentIds=1001,1002`）。
- 分页方式因端点而异：
  - Search：`pageNumber`、`pageSize`
  - People 搜索与交易历史：`page`、`pageSize`
  - Feeds：`take`、`offset`
  - Watchlist 项目列表：`pageNumber`、`itemsPerPage`
- 请求体的**大小写很重要**：
  - 交易执行使用 **PascalCase** 字段（例如 `InstrumentID`、`IsBuy`、`Leverage`）。
  - 平仓请求体使用 `InstrumentId`（大写 I，小写 d）。
  - Watchlist 项目使用 `ItemId`、`ItemType`、`ItemRank`。
  - Feeds 发帖请求体使用小驼峰（`owner`、`message`、`tags`、`mentions`、`attachments`）。
- 某些响应对于相似概念可能使用不同的大小写（例如 `instrumentId` 与 `InstrumentID`）。提取 ID 时，如两者都存在请都加以处理。

## 模拟交易与真实交易

- 使用**模拟执行端点**（包含 `/demo/`）进行测试和模拟交易。
- 使用**非模拟执行端点**进行真实交易。
- 对于投资组合/盈亏（PnL）：
  - 模拟：`/trading/info/demo/*`
  - 真实：`/trading/info/portfolio` 和 `/trading/info/real/pnl`
- 确保你的密钥环境与端点匹配（虚拟 vs 真实）。每个 User Key 都关联到特定环境。

## 使用默认值

- 重要：你不需要指定所有参数。例如，如果用户未指定杠杆，就不要在 API 请求中发送它。

## 快速开始（模拟交易）

1. **解析 `instrumentId`** 使用搜索。  
   搜索请求中 `fields` 为必需项。

```bash
curl -X GET "https://public-api.etoro.com/api/v1/market-data/search?internalSymbolFull=BTC&fields=instrumentId,internalSymbolFull,displayname" \
  -H "Authorization: Bearer <access_token>" \
  -H "x-request-id: <UUID>"
```

2. **按金额下达模拟市价单**（PascalCase 请求体）：

```bash
curl -X POST "https://public-api.etoro.com/api/v1/trading/execution/demo/market-open-orders/by-amount" \
  -H "Authorization: Bearer <access_token>" \
  -H "x-request-id: <UUID>" \
  -H "Content-Type: application/json" \
  -d '{
    "InstrumentID": 100000,
    "IsBuy": true,
    "Leverage": 1,
    "Amount": 100
  }'
```

> **注意：** 上述示例使用 OAuth（Bearer 令牌）。对于 API 密钥认证，请将 `Authorization` 请求头替换为 `x-api-key` 和 `x-user-key` 请求头。

## 常用 ID

- `instrumentId`：来自 Search 或 Instruments 元数据
- `positionId`：来自 Portfolio 端点
- `orderId`：来自执行响应或 Portfolio 端点
- `marketId`：用于金融工具 feed 端点（通常可在金融工具元数据/搜索字段中获得）
- `userId`：数字形式的 eToro 用户 ID（在响应中常称为 **CID**；通过 People 端点/搜索查找）
- `watchlistId`：来自 watchlists 列表/创建端点

## 市场数据（请求）

**搜索金融工具**

- `GET /market-data/search`
- 必需查询：`fields`（要返回的金融工具字段的逗号分隔列表）
- 可选：`searchText`、`pageSize`、`pageNumber`、`sort`
- Search 端点支持按结果中返回的字段进行筛选；如需精确符号查找，请使用 `internalSymbolFull` 作为查询参数并核实精确匹配。
- 当你需要 ID 时，推荐的最小 `fields`：包含金融工具标识符（可能显示为 `instrumentId` 或 `InstrumentID`），外加 `internalSymbolFull` 和 `displayname`（如果计划使用 Feeds，还需 `marketId`）。

**元数据**

- `GET /market-data/instruments`  
  筛选条件：`instrumentIds`、`exchangeIds`、`stocksIndustryIds`、`instrumentTypeIds`。

**价格与历史**

- `GET /market-data/instruments/rates`  
  必需：`instrumentIds`（逗号分隔）。
- `GET /market-data/instruments/history/closing-price`  
  返回所有金融工具的历史收盘价（批量）。
- `GET /market-data/instruments/{instrumentId}/history/candles/{direction}/{interval}/{candlesCount}`  
  `direction`：`asc` 或 `desc`。`candlesCount` 最大 1000。  
  仅使用受支持的 `interval` 值（如不确定请查阅文档确认）。

**参考数据**

- `GET /market-data/exchanges`（可选 `exchangeIds`）
- `GET /market-data/instrument-types`
- `GET /market-data/stocks-industries`（可选 `stocksIndustryIds`）

## 交易执行（请求）

> 需要相应的权限（通常为 **Write**）和正确的环境（模拟 vs 真实）。

### 市价开仓单（按金额）

端点：

- `POST /trading/execution/demo/market-open-orders/by-amount`
- `POST /trading/execution/market-open-orders/by-amount`

请求体（PascalCase，JSON）：

- **必需：** `InstrumentID`、`IsBuy`、`Leverage`、`Amount`
- **可选：** `StopLossRate`、`TakeProfitRate`、`IsTslEnabled`、`IsNoStopLoss`、`IsNoTakeProfit`

### 市价开仓单（按单位数）

端点：

- `POST /trading/execution/demo/market-open-orders/by-units`
- `POST /trading/execution/market-open-orders/by-units`

请求体（PascalCase，JSON）：

- **必需：** `InstrumentID`、`IsBuy`、`Leverage`、`AmountInUnits`
- **可选：** `StopLossRate`、`TakeProfitRate`、`IsTslEnabled`、`IsNoStopLoss`、`IsNoTakeProfit`

### 取消市价开仓单

端点：

- `DELETE /trading/execution/demo/market-open-orders/{orderId}`
- `DELETE /trading/execution/market-open-orders/{orderId}`

### 市价平仓单

端点：

- `POST /trading/execution/demo/market-close-orders/positions/{positionId}`
- `POST /trading/execution/market-close-orders/positions/{positionId}`
- `DELETE /trading/execution/demo/market-close-orders/{orderId}`
- `DELETE /trading/execution/market-close-orders/{orderId}`

请求体（JSON）：

- **必需：** `InstrumentId`
- **可选：** `UnitsToDeduct`（数字或 `null`）

部分平仓：设置 `UnitsToDeduct`。  
完全平仓：将 `UnitsToDeduct` 设置为 `null`。  
你必须按 `positionId` 平仓，而非按符号。

### 触价（限价）单

端点：

- `POST /trading/execution/demo/limit-orders`
- `DELETE /trading/execution/demo/limit-orders/{orderId}`
- `POST /trading/execution/limit-orders`
- `DELETE /trading/execution/limit-orders/{orderId}`

请求体（PascalCase，JSON）：

- **必需：** `InstrumentID`、`IsBuy`、`Leverage`、**`Rate`**，以及 `Amount` **或** `AmountInUnits` **二者之一**
- **可选：** `StopLossRate`、`TakeProfitRate`、`IsTslEnabled`、`IsNoStopLoss`、`IsNoTakeProfit`
- **请勿发送：** `IsDiscounted`、`CID`

## 交易信息与投资组合（请求）

- `GET /trading/info/demo/pnl`
- `GET /trading/info/real/pnl`
- `GET /trading/info/demo/portfolio`
- `GET /trading/info/portfolio`  
  使用这些端点为平仓/取消流程查找 `positionId` 和 `orderId`。
- `GET /trading/info/trade/history`  
  必需：`minDate`（YYYY-MM-DD）。可选：`page`、`pageSize`。

## 关注列表（请求）

**用户关注列表**

- `GET /watchlists`  
  可选：`itemsPerPageForSingle`、`ensureBuiltinWatchlists`、`addRelatedAssets`。
- `GET /watchlists/{watchlistId}`  
  可选：`pageNumber`、`itemsPerPage`。
- `POST /watchlists`  
  查询：`name`（必需）、`type`、`dynamicQuery`（可选）。（使用查询参数，而非 JSON 请求体。）
- `PUT /watchlists/{watchlistId}`  
  查询：`newName`（必需）。（使用查询参数，而非 JSON 请求体。）
- `DELETE /watchlists/{watchlistId}`

**关注列表项目（请求体 schema）**

`WatchlistItemDto` 字段：

- `ItemId`（必需，int）
- `ItemType`（必需，string：`Instrument` 或 `Person`）
- `ItemRank`（可选，int）

端点：

- `POST /watchlists/{watchlistId}/items`
- `PUT /watchlists/{watchlistId}/items`
- `DELETE /watchlists/{watchlistId}/items`

示例请求体：

```json
[
  { "ItemId": 12345, "ItemType": "Instrument", "ItemRank": 1 },
  { "ItemId": 67890, "ItemType": "Instrument", "ItemRank": 2 }
]
```

**默认关注列表**

- `POST /watchlists/default-watchlist/selected-items`
- `GET /watchlists/default-watchlists/items`  
  可选：`itemsLimit`、`itemsPerPage`。
- `POST /watchlists/newasdefault-watchlist`  
  查询：`name`（必需）、`type`、`dynamicQuery`（可选）。
- `PUT /watchlists/setUserSelectedUserDefault/{watchlistId}`
- `PUT /watchlists/rank/{watchlistId}`  
  查询：`newRank`（必需）。

**公开关注列表**

- `GET /watchlists/public/{userId}`
- `GET /watchlists/public/{userId}/{watchlistId}`

## 动态（Feeds，请求）

**读取动态**

- `GET /feeds/instrument/{marketId}`  
  可选：`requesterUserId`、`take`、`offset`、`badgesExperimentIsEnabled`、`reactionsPageSize`。
- `GET /feeds/user/{userId}`  
  可选：`requesterUserId`、`take`、`offset`、`badgesExperimentIsEnabled`、`reactionsPageSize`。

注意：

- `marketId` 与某个金融工具相关联（如果在 `fields` 中包含它，通常可通过金融工具元数据/搜索获得）。
- `userId` 是数字形式的用户标识符（CID）。如果你只有用户名，请通过 People 端点查找数字 ID（参见用户信息与分析）。

**创建帖子**

- `POST /feeds/post`
- 请求体字段（小驼峰，JSON）：
  - `owner`（int）
  - `message`（string）
  - `tags`：`{ "tags": [{ "name": "...", "id": "..." }] }`
  - `mentions`：`{ "mentions": [{ "userName": "...", "id": "...", "isD irect": true }] }`
  - `attachments`：对象数组，包含 `url`、`title`、`host`、`description`、`mediaType` 及可选的 `media`。

最小示例：

```json
{ "message": "Hello eToro feed!" }
```

## 精选列表与推荐（请求）

- `GET /curated-lists`
- `GET /market-recommendations/{itemsCount}`

## 热门投资者（跟单者）

- `GET /pi-data/copiers`

## 用户信息与分析（请求）

- `GET /user-info/people`  
  可选：`usernames`、`cidList`。  
  当你需要数字形式的 `userId` 用于动态/公开关注列表时，使用此端点映射 **username ↔ CID（userId）**。
- `GET /user-info/people/search`  
  必需：`period`。可选：`page`、`pageSize`、`sort`、`popularInvestor`、`gainMax`、`maxDailyRiskScoreMin`、`maxDailyRiskScoreMax`、`maxMonthlyRiskScoreMin`、`maxMonthlyRiskScoreMax`、`weeksSinceRegistrationMin`、`countryId`、`instrumentId`、`instrumentPctMin`、`instrumentPctMax`、`isTestAccount` 及其他筛选条件。
- `GET /user-info/people/{username}/gain`
- `GET /user-info/people/{username}/daily-gain`  
  必需：`minDate`、`maxDate`、`type`（`Daily` 或 `Period`）。
- `GET /user-info/people/{username}/portfolio/live`
- `GET /user-info/people/{username}/tradeinfo`  
  必需：`period`（例如 `LastTwoYears`）。

## 响应与 Schema

有关响应 schema 和完整示例，请参阅：

- https://api-portal.etoro.com/
- MCP 服务器：`https://api-portal.etoro.com/mcp`
