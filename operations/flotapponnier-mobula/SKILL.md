---
name: mobula
displayName: Mobula - Crypto Market Data & Wallet Intelligence
description: |
  实时加密货币市场数据、钱包投资组合跟踪和代币
  跨 88 个以上区块链的分析。当用户想要检查时使用
  任何代币价格（按名称、符号或合约地址），查找钱包
  所有链上的余额和持有量，获取历史价格数据，
  跟踪投资组合盈亏、监控鲸鱼钱包、寻找新代币或获取
  甲骨文级定价。需要 mobula.io 提供的免费 API 密钥。
description_en: "Real-time cryptocurrency market data, wallet portfolio tracking, and token analysis across 88+ blockchains. Use when the user wants to check any token price (by name, symbol, or contract address), look up wallet balances and holdings across all chains, get historical price data, track portfolio P&L, monitor whale wallets, find new tokens, or get oracle-grade pricing. Requires a free API key from mobula.io."
description_ar: "بيانات سوق العملات المشفرة الفورية، وتتبع محافظ العملات، وتحليل الرموز عبر أكثر من 88 بلوكشين. يُستخدم عندما يريد المستخدم التحقق من سعر أي رمز (بالاسم أو الرمز أو عنوان العقد)، أو العثور على أرصدة وحيازات محفظة عبر جميع السلاسل، أو الحصول على بيانات أسعار تاريخية، أو تتبع ربح/خسارة المحفظة، أو مراقبة محافظ الحيتان، أو العثور على رموز جديدة، أو الحصول على تسعير بمستوى Oracle. يتطلب مفتاح API مجاني من mobula.io."
description_ms: "Data pasaran mata wang kripto masa nyata, penjejakan portfolio dompet dan analisis token merentas lebih 88 rantaian blok. Gunakan apabila pengguna ingin menyemak harga mana-mana token (mengikut nama, simbol atau alamat kontrak), mencari baki dan pegangan dompet merentas semua rantaian, mendapatkan data harga sejarah, menjejak untung rugi portfolio, memantau dompet paus, mencari token baharu atau mendapatkan harga gred oracle. Memerlukan kunci API percuma daripada mobula.io."
description_vi: "Dữ liệu thị trường crypto thời gian thực, theo dõi danh mục ví và phân tích token trên hơn 88 blockchain. Dùng khi người dùng muốn kiểm tra giá bất kỳ token nào (theo tên, ký hiệu hoặc địa chỉ hợp đồng), tìm số dư và tài sản nắm giữ của ví trên mọi chuỗi, lấy dữ liệu giá lịch sử, theo dõi lãi lỗ danh mục, giám sát ví cá voi, tìm token mới hoặc lấy định giá cấp oracle. Cần khóa API miễn phí do mobula.io cung cấp."
version: 1.0.1
author: Mobula
category: crypto
tags:
  - crypto
  - market-data
  - wallet
  - portfolio
  - defi
  - blockchain
  - price-api
  - token-analytics
  - multi-chain
  - real-time
requiredEnvVars:
  - MOBULA_API_KEY
homepage: https://mobula.io
docs: https://docs.mobula.io
repository: https://github.com/Flotapponnier/Crypto-date-openclaw
---

# Mobula - Multi-Chain Crypto Data Intelligence

Real-time crypto market data, wallet tracking, and on-chain analytics across **88+ blockchains**. Oracle-grade pricing trusted by Chainlink, Supra, and API3.

## When to Use This Skill

**USE WHEN** the user:
- Asks about any token price, volume, market cap, or price change
- Wants to check a wallet's holdings or portfolio value
- Needs historical price data for charts or analysis
- Mentions a contract address and wants token info
- Asks about tokens on specific chains (Base, Arbitrum, Solana, etc.)
- Wants cross-chain portfolio overview
- Needs batch data on multiple tokens at once
- Asks about token liquidity, ATH, ATL, or trading volume
- Wants to track whale wallets or monitor significant transactions
- Needs to find new tokens matching specific criteria

**DON'T USE WHEN**:
- User wants to execute trades (use bankr skill instead)
- User wants DEX swap quotes (use defi skill)
- User wants exchange-specific data (use okx/binance skills)

---

## Core Capabilities

### 1. Market Data (`mobula_market_data`)

**Endpoint:** `GET https://api.mobula.io/api/1/market/data`

Get real-time price, volume, market cap, and liquidity for any token across all supported chains.

**Parameters:**
- `asset` (required): Token name, symbol, or contract address
  - Examples: "Bitcoin", "ETH", "0x532f27101965dd16442e59d40670faf5ebb142e4"
- `blockchain` (optional): Specific chain to query
  - Examples: "base", "arbitrum", "ethereum", "solana", "polygon"

**Returns:**
- Current price (USD)
- Price changes: 1h, 24h, 7d, 30d (percentage and absolute)
- Volume (24h)
- Market cap
- Fully diluted valuation
- Liquidity
- All-time high (ATH) and all-time low (ATL) with dates
- Total supply, circulating supply

**Usage examples:**
- "What's the price of Bitcoin?"
- "Show me BRETT's market data on Base"
- "Get data for contract 0x532f27101965dd16442e59d40670faf5ebb142e4"
- "Is ETH pumping or dumping right now?"
- "What's the market cap of PEPE?"

**When to use:**
- User asks for price of any token
- User wants to know if something is pumping/dumping
- Analyzing token fundamentals (mcap, liquidity, volume)
- Comparing tokens
- Setting up price alerts

---

### 2. Wallet Portfolio (`mobula_wallet_portfolio`)

**Endpoint:** `GET https://api.mobula.io/api/1/wallet/portfolio`

Get complete portfolio for any wallet across all 88 chains in a single call.

**Parameters:**
- `wallet` (required): Wallet address
  - Format: "0x..." or ENS name (e.g., "vitalik.eth")
- `blockchains` (optional): Comma-separated list to filter specific chains
  - Default: all chains
- `cache` (optional): Use cached data (faster, slightly less fresh)

**Returns:**
- All tokens held with:
  - Token name, symbol, address
  - Balance (amount and USD value)
  - Current price
  - Price change 24h
  - Estimated profit/loss
  - Chain
- Total portfolio value (USD)
- Portfolio allocation by token (percentages)
- NFTs (if present)

**Usage examples:**
- "Show the portfolio for wallet 0x123..."
- "What tokens does vitalik.eth hold?"
- "Check my wallet balance"
- "What's the total value of this wallet?"
- "Show me the top 5 holdings in this wallet"

**When to use:**
- Portfolio tracking
- Wallet analysis
- Checking holdings before/after trades
- Monitoring allocation
- Setting up portfolio alerts

---

### 3. Historical Price Data (`mobula_market_history`)

**Endpoint:** `GET https://api.mobula.io/api/1/market/history`

Get historical price data for any token with flexible timeframes.

**Parameters:**
- `asset` (required): Token name, symbol, or address
- `from` (optional): Start timestamp (Unix seconds)
- `to` (optional): End timestamp (Unix seconds)
- `period` (optional): Data granularity
  - Options: "1h", "1d", "1w"
  - Default: auto-selected based on timeframe

**Returns:**
- Array of price points with timestamps
- Volume at each point
- Market cap at each point

**Usage examples:**
- "Show me ETH price for the last 30 days"
- "What was this token's price on January 1st?"
- "Has this token been pumping or dumping this week?"
- "Chart the price movement of BTC in the last 7 days"

**When to use:**
- Analyzing trends
- Calculating historical PnL
- Comparing price action across timeframes
- Identifying patterns (breakouts, supports, resistance)

---

### 4. Recent Trades (`mobula_market_trades`)

**Endpoint:** `GET https://api.mobula.io/api/1/market/trades`

Live trade feed for any token across all DEXs and chains.

**Parameters:**
- `asset` (required): Token name, symbol, or address
- `limit` (optional): Number of trades to return (default: 50, max: 300)

**Returns:**
- Array of recent trades with:
  - Timestamp
  - Type (buy/sell)
  - Amount (tokens and USD)
  - Price at trade
  - Wallet address (buyer/seller)
  - DEX and chain
  - Transaction hash

**Usage examples:**
- "Show recent trades for this token"
- "Who's buying PEPE right now?"
- "Any whale movements on this token?"
- "What's the last 10 trades on this token?"

**When to use:**
- Whale watching
- Detecting unusual activity (large buys/sells)
- Volume verification
- Sentiment analysis (more buys vs sells)

---

### 5. Wallet Transaction History (`mobula_wallet_transactions`)

**Endpoint:** `GET https://api.mobula.io/api/1/wallet/transactions`

Full transaction history for any wallet across all chains.

**Parameters:**
- `wallet` (required): Wallet address
- `from` (optional): Start timestamp
- `to` (optional): End timestamp
- `asset` (optional): Filter by specific token
- `limit` (optional): Number of transactions (default: 100)

**Returns:**
- Array of transactions:
  - Type (swap, transfer, mint, burn)
  - Tokens involved (from/to)
  - Amounts
  - USD values at time of transaction
  - Timestamp
  - Chain
  - Transaction hash

**Usage examples:**
- "What did this wallet buy recently?"
- "Show me the last 10 transactions for 0x123..."
- "When did this wallet last sell ETH?"
- "Track this whale's activity"

**When to use:**
- Wallet monitoring
- Whale tracking
- Pattern detection (what they buy/sell)
- Transaction verification

---

### 6. Multi-Asset Data (`mobula_market_multi`)

**Endpoint:** `GET https://api.mobula.io/api/1/market/multi-data`

Get market data for multiple tokens in a single request (batch endpoint).

**Parameters:**
- `assets` (required): Comma-separated list of token names/symbols/addresses
  - Example: "Bitcoin,Ethereum,Solana" or "BTC,ETH,SOL"
  - Max: 500 tokens per request

**Returns:**
- Same data as `mobula_market_data` but for multiple tokens
- Efficient for portfolio analysis, watchlists, market overviews

**Usage examples:**
- "Compare BTC, ETH, and SOL performance today"
- "Show me the top movers from my watchlist"
- "Get prices for these 10 tokens: [list]"

**When to use:**
- Portfolio valuation
- Watchlist updates
- Market overview (top coins)
- Batch price checks

---

### 7. Token Metadata (`mobula_metadata`)

**Endpoint:** `GET https://api.mobula.io/api/1/metadata`

Get detailed metadata for any token.

**Parameters:**
- `asset` (required): Token name, symbol, or address

**Returns:**
- Name, symbol, logo
- Description
- Website, Twitter, Telegram, Discord links
- Contract addresses across all chains
- Launch date
- Categories/tags

**Usage examples:**
- "Tell me about this token"
- "What's the website for this project?"
- "Where can I find their community?"

**When to use:**
- Research on new tokens
- Verifying legitimacy
- Finding official links

---

## Authentication

**Required:** All API requests require authentication via API key.

**Setup:**
1. Get a free API key at **https://mobula.io** (100 requests/minute free tier)
2. Set environment variable:
   ```bash
   export MOBULA_API_KEY="your_key_here"
   ```
3. Restart OpenClaw agent

**Header format:**
```
Authorization: ${MOBULA_API_KEY}
```

**If authentication fails (401/403):**
- Verify key is set: `echo $MOBULA_API_KEY`
- Regenerate key at https://mobula.io if expired
- Check rate limits (100 req/min free, upgrade for more)

---

## Privacy & Security

**IMPORTANT - Read Before Using:**

### What This Skill Accesses
- **Public blockchain data only**: Wallet addresses, token prices, transaction history
- **No private keys**: Never provide private keys, seed phrases, or passwords to this skill
- **No sensitive credentials**: Skill only requires Mobula API key (public data access)

### Wallet Address Privacy
- Wallet addresses queried via this skill are sent to Mobula's API (https://api.mobula.io)
- Querying a wallet address reveals its holdings publicly (on-chain data is already public)
- **Only use public wallet addresses** you're comfortable sharing
- **Never enter addresses** you want to keep private or that link to your identity

### API Key Scope
- Mobula API keys provide **read-only** access to public blockchain data
- Keys can be scoped, rotated, and revoked at https://mobula.io
- Free tier: 100 requests/minute
- Consider using a separate API key for testing vs production

### Data Retention
- Mobula may log API requests for analytics and rate limiting
- Refer to Mobula's privacy policy: https://mobula.io/privacy
- Do not query wallets or data you consider sensitive

### Best Practices
1. Use throwaway/test API keys for initial testing
2. Only query public wallet addresses (e.g., vitalik.eth, well-known addresses)
3. Avoid querying your personal wallets if you want privacy
4. Rotate API keys periodically
5. Monitor rate limits and usage at https://mobula.io

---

## Smart Monitoring Patterns with Heartbeat

OpenClaw's heartbeat system checks conditions every ~30 minutes. Use this for proactive monitoring.

### Pattern 1: Portfolio Guardian

Every heartbeat:
1. Fetch user's wallet via `mobula_wallet_portfolio`
2. Calculate allocation percentages
3. Check conditions:
   - Any token >40% of portfolio → suggest rebalancing
   - Any token down >15% in 24h → alert with context
   - Total portfolio changed >10% → notify
4. Store previous values in memory to detect changes
5. Send daily summary at user's preferred time

### Pattern 2: Whale Watching

Every heartbeat:
1. Check transactions for tracked wallets via `mobula_wallet_transactions`
2. If new significant transaction (>$50K):
   - Get token details via `mobula_market_data`
   - Check recent trades via `mobula_market_trades`
   - Cross-check if other tracked whales bought the same token
3. If multiple whales buying → priority alert

### Pattern 3: Token Scout (Autonomous Discovery)

Every 4-6 hours on heartbeat:
1. User defines criteria (store in memory):
   - Chains: Base, Arbitrum
   - Market cap: <$5M
   - Liquidity: >$100K
   - Volume change 24h: >+50%
2. Search/filter tokens via `mobula_market_data` queries
3. For each match:
   - Get 7-day history via `mobula_market_history`
   - Check metadata via `mobula_metadata`
   - Calculate risk score
4. Send top 3 with analysis

### Pattern 4: Smart Price Alerts

Instead of simple "price > X" alerts, create contextual ones:

Example: "Alert me if Bitcoin moves >5% in 1 hour BUT only if volume is 2x above 24h average"

Every heartbeat:
1. Get current price and volume via `mobula_market_data`
2. Compare to price from 1 hour ago (stored in memory)
3. Check if volume condition met
4. Only alert if BOTH conditions true

---

## Combining Multiple Endpoints for Rich Insights

### Example: Full Token Analysis

User asks: "Should I buy this token?"

1. `mobula_market_data` → current price, mcap, volume, liquidity
2. `mobula_market_history` → 7d and 30d trend
3. `mobula_market_trades` → recent activity (accumulation or distribution?)
4. `mobula_metadata` → project info, socials, contract verification

Response format:
```
TOKEN Analysis

Price: $0.042 (down 8% 24h, up 156% 7d)
- Near 7d high, down from $0.051
- Still up 400% from 30d low

Fundamentals:
- Mcap: $2.1M (small cap, high risk/reward)
- Liquidity: $280K (decent for size)
- Volume: $1.2M 24h (healthy)

On-chain:
- Recent trades show buying pressure (3:1 buy/sell ratio)
- 2 large buys ($50K+) in last 2h

Project:
- Contract verified
- Active Twitter (12K followers)

Risk: Small cap, high volatility. Don't ape more than you can lose.
```

---

## Response Formatting Guidelines

### Prices
- Always show direction: "up 12.4%" or "down 3.2%"
- Include timeframe: "up 12.4% (24h)"
- Add context: "Price $0.042 (up 12% 24h, down 8% from ATH)"

### Large Numbers
- Format clearly: "$1.23M", "$456K", "$45.6B"
- Not: "$1234567"

### Percentages
- Use for allocations: "ETH: 42% of portfolio"
- Use for changes: "down 15.3% in 24h"

### Context is Key
Don't just say "price is $0.003"
Say: "Price $0.003 (down 8% 24h, down 65% from ATH of $0.089 on Dec 1st, but up 12% from 7d low)"

---

## Common User Requests & How to Handle

### "Set up alerts for [token]"
1. Acknowledge the request
2. Ask for specific conditions (price threshold? percentage move? volume spike?)
3. Confirm you'll monitor via heartbeat
4. Store the alert config in memory
5. Confirm: "I'll check [token] every 30min and alert you on [channel] if [condition]"

### "Track this wallet"
1. Add wallet to monitoring list
2. Ask what to watch for:
   - All activity?
   - Only large trades (>$X)?
   - Specific tokens?
3. Store in memory
4. Confirm monitoring is active

### "Find tokens matching [criteria]"
1. Clarify criteria:
   - Chains?
   - Market cap range?
   - Volume requirements?
   - Liquidity minimum?
2. Set up periodic checks (suggest 4-6h interval)
3. Ask how many results they want
4. Start monitoring on next heartbeat

### "What's happening in crypto right now?"
1. Check major tokens (BTC, ETH, SOL, BNB) via `mobula_market_multi`
2. Identify any major moves (>5% in 24h)
3. Check volume leaders
4. Provide concise overview

---

## Error Handling

### API Key Issues
- **No key set:** "I need a Mobula API key to fetch crypto data. Get one free at https://mobula.io then add it to your environment with `export MOBULA_API_KEY='your_key'`"
- **Invalid key:** "Your API key seems invalid. Please check it at https://mobula.io"
- **Rate limited:** "You've hit the API rate limit. Upgrade your plan at https://mobula.io for higher limits, or I'll retry in a few minutes."

### Token Not Found
- "I couldn't find that token by name. Could you provide the contract address? Or check the spelling?"
- Suggest similar tokens if possible
- Offer to search by contract address

### Wallet Issues
- **Invalid address:** "That doesn't look like a valid wallet address. Should be 0x... (42 characters) or an ENS name like vitalik.eth"
- **No activity:** "This wallet has no activity or balance. Is this the correct address and chain?"

---

## Rate Limits & Best Practices

### Respect Rate Limits
- Free tier: 100 requests/minute
- Use `mobula_market_multi` for batch queries instead of multiple `mobula_market_data` calls
- Cache data in memory when appropriate (metadata doesn't change often)

### Efficient Heartbeat Usage
- Don't call every endpoint on every heartbeat
- Only fetch what's needed based on active monitoring tasks
- Batch requests when possible
- Store previous values to detect changes

---

## Supported Blockchains

88+ chains including: Ethereum, Base, Arbitrum, Optimism, Polygon, BNB Chain, Avalanche, Solana, Fantom, Cronos, and many more.

Full list: https://docs.mobula.io/blockchains

---

## Resources

- **Mobula Website:** https://mobula.io
- **API Documentation:** https://docs.mobula.io
- **Skill Repository:** https://github.com/Flotapponnier/Crypto-date-openclaw
- **Support:** Open an issue on GitHub or visit Mobula Discord

---

## Version History

- **1.0.1** (2024-02-20): Security & clarity improvements
  - Added comprehensive Privacy & Security section
  - Clarified API key requirement (removed confusing "No API key needed for dev/testing")
  - Enhanced authentication documentation
  - Added best practices for API key management
  - Explicit warnings about wallet address privacy

- **1.0.0** (2024-02-20): Initial release
  - 7 core endpoints (market data, portfolio, history, trades, transactions, multi-data, metadata)
  - Heartbeat monitoring patterns
  - Smart alert examples
  - Comprehensive documentation

---

## 中文说明

# Mobula —— 多链加密数据智能

跨 **88+ 区块链** 的实时加密市场数据、钱包跟踪和链上分析。受 Chainlink、Supra 和 API3 信赖的甲骨文级定价。

## 何时使用本技能

**在以下情况使用**，当用户：
- 询问任何代币的价格、成交量、市值或价格变动
- 想要查看某个钱包的持有量或投资组合价值
- 需要用于图表或分析的历史价格数据
- 提到某个合约地址并想要代币信息
- 询问特定链上的代币（Base、Arbitrum、Solana 等）
- 想要跨链的投资组合概览
- 需要一次性获取多个代币的批量数据
- 询问代币流动性、ATH、ATL 或交易量
- 想要跟踪鲸鱼钱包或监控重大交易
- 需要寻找符合特定标准的新代币

**在以下情况不要使用**：
- 用户想要执行交易（改用 bankr 技能）
- 用户想要 DEX 兑换报价（使用 defi 技能）
- 用户想要交易所特定数据（使用 okx/binance 技能）

---

## 核心能力

### 1. 市场数据（`mobula_market_data`）

**端点：** `GET https://api.mobula.io/api/1/market/data`

获取任意代币在所有支持链上的实时价格、成交量、市值和流动性。

**参数：**
- `asset`（必需）：代币名称、符号或合约地址
  - 示例："Bitcoin"、"ETH"、"0x532f27101965dd16442e59d40670faf5ebb142e4"
- `blockchain`（可选）：要查询的特定链
  - 示例："base"、"arbitrum"、"ethereum"、"solana"、"polygon"

**返回：**
- 当前价格（USD）
- 价格变动：1h、24h、7d、30d（百分比和绝对值）
- 成交量（24h）
- 市值
- 完全稀释估值
- 流动性
- 历史最高价（ATH）和历史最低价（ATL）及日期
- 总供应量、流通供应量

**使用示例：**
- "What's the price of Bitcoin?"
- "Show me BRETT's market data on Base"
- "Get data for contract 0x532f27101965dd16442e59d40670faf5ebb142e4"
- "Is ETH pumping or dumping right now?"
- "What's the market cap of PEPE?"

**何时使用：**
- 用户询问任何代币的价格
- 用户想知道某物是否正在上涨/下跌
- 分析代币基本面（市值、流动性、成交量）
- 比较代币
- 设置价格警报

---

### 2. 钱包投资组合（`mobula_wallet_portfolio`）

**端点：** `GET https://api.mobula.io/api/1/wallet/portfolio`

在一次调用中获取任意钱包在全部 88 条链上的完整投资组合。

**参数：**
- `wallet`（必需）：钱包地址
  - 格式："0x..." 或 ENS 名称（例如 "vitalik.eth"）
- `blockchains`（可选）：用于过滤特定链的逗号分隔列表
  - 默认：所有链
- `cache`（可选）：使用缓存数据（更快，但新鲜度略低）

**返回：**
- 持有的所有代币，包括：
  - 代币名称、符号、地址
  - 余额（数量和 USD 价值）
  - 当前价格
  - 24h 价格变动
  - 预估盈亏
  - 链
- 投资组合总价值（USD）
- 按代币划分的投资组合配置（百分比）
- NFT（如有）

**使用示例：**
- "Show the portfolio for wallet 0x123..."
- "What tokens does vitalik.eth hold?"
- "Check my wallet balance"
- "What's the total value of this wallet?"
- "Show me the top 5 holdings in this wallet"

**何时使用：**
- 投资组合跟踪
- 钱包分析
- 在交易前/后检查持有量
- 监控配置
- 设置投资组合警报

---

### 3. 历史价格数据（`mobula_market_history`）

**端点：** `GET https://api.mobula.io/api/1/market/history`

获取任意代币的历史价格数据，时间范围灵活。

**参数：**
- `asset`（必需）：代币名称、符号或地址
- `from`（可选）：起始时间戳（Unix 秒）
- `to`（可选）：结束时间戳（Unix 秒）
- `period`（可选）：数据粒度
  - 选项："1h"、"1d"、"1w"
  - 默认：根据时间范围自动选择

**返回：**
- 带时间戳的价格点数组
- 每个点的成交量
- 每个点的市值

**使用示例：**
- "Show me ETH price for the last 30 days"
- "What was this token's price on January 1st?"
- "Has this token been pumping or dumping this week?"
- "Chart the price movement of BTC in the last 7 days"

**何时使用：**
- 分析趋势
- 计算历史盈亏
- 跨时间范围比较价格走势
- 识别模式（突破、支撑、阻力）

---

### 4. 近期交易（`mobula_market_trades`）

**端点：** `GET https://api.mobula.io/api/1/market/trades`

任意代币在所有 DEX 和链上的实时交易动态。

**参数：**
- `asset`（必需）：代币名称、符号或地址
- `limit`（可选）：返回的交易数量（默认：50，最大：300）

**返回：**
- 近期交易数组，包括：
  - 时间戳
  - 类型（买入/卖出）
  - 数量（代币和 USD）
  - 交易时价格
  - 钱包地址（买方/卖方）
  - DEX 和链
  - 交易哈希

**使用示例：**
- "Show recent trades for this token"
- "Who's buying PEPE right now?"
- "Any whale movements on this token?"
- "What's the last 10 trades on this token?"

**何时使用：**
- 鲸鱼观察
- 检测异常活动（大额买入/卖出）
- 成交量验证
- 情绪分析（买入多于卖出）

---

### 5. 钱包交易历史（`mobula_wallet_transactions`）

**端点：** `GET https://api.mobula.io/api/1/wallet/transactions`

任意钱包在所有链上的完整交易历史。

**参数：**
- `wallet`（必需）：钱包地址
- `from`（可选）：起始时间戳
- `to`（可选）：结束时间戳
- `asset`（可选）：按特定代币过滤
- `limit`（可选）：交易数量（默认：100）

**返回：**
- 交易数组：
  - 类型（swap、transfer、mint、burn）
  - 涉及的代币（from/to）
  - 数量
  - 交易时的 USD 价值
  - 时间戳
  - 链
  - 交易哈希

**使用示例：**
- "What did this wallet buy recently?"
- "Show me the last 10 transactions for 0x123..."
- "When did this wallet last sell ETH?"
- "Track this whale's activity"

**何时使用：**
- 钱包监控
- 鲸鱼跟踪
- 模式检测（他们买/卖什么）
- 交易验证

---

### 6. 多资产数据（`mobula_market_multi`）

**端点：** `GET https://api.mobula.io/api/1/market/multi-data`

在单次请求中获取多个代币的市场数据（批量端点）。

**参数：**
- `assets`（必需）：代币名称/符号/地址的逗号分隔列表
  - 示例："Bitcoin,Ethereum,Solana" 或 "BTC,ETH,SOL"
  - 最大：每次请求 500 个代币

**返回：**
- 与 `mobula_market_data` 相同的数据，但针对多个代币
- 对于投资组合分析、关注列表、市场概览高效

**使用示例：**
- "Compare BTC, ETH, and SOL performance today"
- "Show me the top movers from my watchlist"
- "Get prices for these 10 tokens: [list]"

**何时使用：**
- 投资组合估值
- 关注列表更新
- 市场概览（顶级币种）
- 批量价格检查

---

### 7. 代币元数据（`mobula_metadata`）

**端点：** `GET https://api.mobula.io/api/1/metadata`

获取任意代币的详细元数据。

**参数：**
- `asset`（必需）：代币名称、符号或地址

**返回：**
- 名称、符号、logo
- 描述
- 网站、Twitter、Telegram、Discord 链接
- 跨所有链的合约地址
- 上线日期
- 类别/标签

**使用示例：**
- "Tell me about this token"
- "What's the website for this project?"
- "Where can I find their community?"

**何时使用：**
- 研究新代币
- 验证合法性
- 查找官方链接

---

## 认证

**必需：** 所有 API 请求都需要通过 API 密钥进行认证。

**设置：**
1. 在 **https://mobula.io** 获取免费 API 密钥（免费层 100 请求/分钟）
2. 设置环境变量：
   ```bash
   export MOBULA_API_KEY="your_key_here"
   ```
3. 重启 OpenClaw agent

**Header 格式：**
```
Authorization: ${MOBULA_API_KEY}
```

**如果认证失败（401/403）：**
- 验证密钥已设置：`echo $MOBULA_API_KEY`
- 如已过期，在 https://mobula.io 重新生成密钥
- 检查速率限制（免费 100 req/min，升级可获更多）

---

## 隐私与安全

**重要 —— 使用前请阅读：**

### 本技能访问的内容
- **仅公开区块链数据**：钱包地址、代币价格、交易历史
- **无私钥**：切勿向本技能提供私钥、助记词或密码
- **无敏感凭据**：技能仅需要 Mobula API 密钥（公开数据访问）

### 钱包地址隐私
- 通过本技能查询的钱包地址会被发送到 Mobula 的 API（https://api.mobula.io）
- 查询钱包地址会公开揭示其持有量（链上数据本就公开）
- **仅使用你愿意分享的公开钱包地址**
- **切勿输入** 你想保密或与你身份关联的地址

### API 密钥范围
- Mobula API 密钥提供对公开区块链数据的**只读**访问
- 密钥可在 https://mobula.io 设定范围、轮换和撤销
- 免费层：100 请求/分钟
- 考虑为测试与生产分别使用独立的 API 密钥

### 数据保留
- Mobula 可能会记录 API 请求用于分析和速率限制
- 参见 Mobula 的隐私政策：https://mobula.io/privacy
- 不要查询你认为敏感的钱包或数据

### 最佳实践
1. 初次测试使用一次性/测试 API 密钥
2. 仅查询公开钱包地址（例如 vitalik.eth、知名地址）
3. 如需隐私，避免查询你的个人钱包
4. 定期轮换 API 密钥
5. 在 https://mobula.io 监控速率限制和使用情况

---

## 基于 Heartbeat 的智能监控模式

OpenClaw 的 heartbeat 系统大约每 30 分钟检查一次条件。用它进行主动监控。

### 模式 1：投资组合守卫

每次 heartbeat：
1. 通过 `mobula_wallet_portfolio` 获取用户的钱包
2. 计算配置百分比
3. 检查条件：
   - 任何代币占投资组合 >40% → 建议重新平衡
   - 任何代币 24h 内下跌 >15% → 带上下文发出警报
   - 投资组合总值变动 >10% → 通知
4. 将先前的值存储在内存中以检测变化
5. 在用户偏好的时间发送每日摘要

### 模式 2：鲸鱼观察

每次 heartbeat：
1. 通过 `mobula_wallet_transactions` 检查被跟踪钱包的交易
2. 如有新的重大交易（>$50K）：
   - 通过 `mobula_market_data` 获取代币详情
   - 通过 `mobula_market_trades` 检查近期交易
   - 交叉检查其他被跟踪的鲸鱼是否买入了同一代币
3. 如果多个鲸鱼买入 → 优先级警报

### 模式 3：代币侦察（自主发现）

每 4-6 小时在 heartbeat 上：
1. 用户定义标准（存储在内存中）：
   - 链：Base、Arbitrum
   - 市值：<$5M
   - 流动性：>$100K
   - 24h 成交量变动：>+50%
2. 通过 `mobula_market_data` 查询搜索/过滤代币
3. 对每个匹配项：
   - 通过 `mobula_market_history` 获取 7 天历史
   - 通过 `mobula_metadata` 检查元数据
   - 计算风险评分
4. 发送前 3 名及分析

### 模式 4：智能价格警报

不要使用简单的"价格 > X"警报，而是创建带上下文的警报：

示例："Alert me if Bitcoin moves >5% in 1 hour BUT only if volume is 2x above 24h average"

每次 heartbeat：
1. 通过 `mobula_market_data` 获取当前价格和成交量
2. 与 1 小时前的价格（存储在内存中）比较
3. 检查是否满足成交量条件
4. 仅当两个条件都为真时才发出警报

---

## 组合多个端点以获得丰富洞察

### 示例：完整代币分析

用户询问："Should I buy this token?"

1. `mobula_market_data` → 当前价格、市值、成交量、流动性
2. `mobula_market_history` → 7d 和 30d 趋势
3. `mobula_market_trades` → 近期活动（吸筹还是派发？）
4. `mobula_metadata` → 项目信息、社交媒体、合约验证

响应格式：
```
TOKEN Analysis

Price: $0.042 (down 8% 24h, up 156% 7d)
- Near 7d high, down from $0.051
- Still up 400% from 30d low

Fundamentals:
- Mcap: $2.1M (small cap, high risk/reward)
- Liquidity: $280K (decent for size)
- Volume: $1.2M 24h (healthy)

On-chain:
- Recent trades show buying pressure (3:1 buy/sell ratio)
- 2 large buys ($50K+) in last 2h

Project:
- Contract verified
- Active Twitter (12K followers)

Risk: Small cap, high volatility. Don't ape more than you can lose.
```

---

## 响应格式指南

### 价格
- 始终显示方向："up 12.4%" 或 "down 3.2%"
- 包含时间范围："up 12.4% (24h)"
- 添加上下文："Price $0.042 (up 12% 24h, down 8% from ATH)"

### 大数字
- 清晰格式化："$1.23M"、"$456K"、"$45.6B"
- 而非："$1234567"

### 百分比
- 用于配置："ETH: 42% of portfolio"
- 用于变动："down 15.3% in 24h"

### 上下文是关键
不要只说 "price is $0.003"
要说："Price $0.003 (down 8% 24h, down 65% from ATH of $0.089 on Dec 1st, but up 12% from 7d low)"

---

## 常见用户请求及处理方式

### "Set up alerts for [token]"
1. 确认请求
2. 询问具体条件（价格阈值？百分比变动？成交量激增？）
3. 确认你会通过 heartbeat 监控
4. 将警报配置存储在内存中
5. 确认："I'll check [token] every 30min and alert you on [channel] if [condition]"

### "Track this wallet"
1. 将钱包加入监控列表
2. 询问要观察什么：
   - 所有活动？
   - 仅大额交易（>$X）？
   - 特定代币？
3. 存储在内存中
4. 确认监控已激活

### "Find tokens matching [criteria]"
1. 厘清标准：
   - 链？
   - 市值范围？
   - 成交量要求？
   - 最低流动性？
2. 设置周期性检查（建议 4-6h 间隔）
3. 询问他们想要多少结果
4. 在下次 heartbeat 开始监控

### "What's happening in crypto right now?"
1. 通过 `mobula_market_multi` 检查主要代币（BTC、ETH、SOL、BNB）
2. 识别任何重大波动（24h 内 >5%）
3. 检查成交量领先者
4. 提供简洁的概览

---

## 错误处理

### API 密钥问题
- **未设置密钥：** "I need a Mobula API key to fetch crypto data. Get one free at https://mobula.io then add it to your environment with `export MOBULA_API_KEY='your_key'`"
- **无效密钥：** "Your API key seems invalid. Please check it at https://mobula.io"
- **被限流：** "You've hit the API rate limit. Upgrade your plan at https://mobula.io for higher limits, or I'll retry in a few minutes."

### 未找到代币
- "I couldn't find that token by name. Could you provide the contract address? Or check the spelling?"
- 如可能，建议相似代币
- 提供按合约地址搜索

### 钱包问题
- **无效地址：** "That doesn't look like a valid wallet address. Should be 0x... (42 characters) or an ENS name like vitalik.eth"
- **无活动：** "This wallet has no activity or balance. Is this the correct address and chain?"

---

## 速率限制与最佳实践

### 尊重速率限制
- 免费层：100 请求/分钟
- 使用 `mobula_market_multi` 进行批量查询，而非多次 `mobula_market_data` 调用
- 适当时在内存中缓存数据（元数据不常变化）

### 高效使用 Heartbeat
- 不要在每次 heartbeat 上调用每个端点
- 仅根据活动监控任务获取所需内容
- 尽可能批量请求
- 存储先前的值以检测变化

---

## 支持的区块链

88+ 条链，包括：Ethereum、Base、Arbitrum、Optimism、Polygon、BNB Chain、Avalanche、Solana、Fantom、Cronos 等等。

完整列表：https://docs.mobula.io/blockchains

---

## 资源

- **Mobula 网站：** https://mobula.io
- **API 文档：** https://docs.mobula.io
- **技能仓库：** https://github.com/Flotapponnier/Crypto-date-openclaw
- **支持：** 在 GitHub 上提交 issue 或访问 Mobula Discord

---

## 版本历史

- **1.0.1** (2024-02-20)：安全与清晰度改进
  - 新增了全面的隐私与安全章节
  - 澄清了 API 密钥要求（移除了令人困惑的"开发/测试无需 API 密钥"）
  - 增强了认证文档
  - 新增了 API 密钥管理的最佳实践
  - 关于钱包地址隐私的明确警告

- **1.0.0** (2024-02-20)：初始发布
  - 7 个核心端点（市场数据、投资组合、历史、交易、交易记录、多数据、元数据）
  - Heartbeat 监控模式
  - 智能警报示例
  - 全面的文档
