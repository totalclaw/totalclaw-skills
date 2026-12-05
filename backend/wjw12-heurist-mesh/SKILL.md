---
name: heurist-mesh-skill
description: 实时加密代币数据、DeFi 分析、区块链数据、Twitter/X 社交智能、增强的网络搜索、加密项目搜索全合一技能。对于深度话题，“Ask Heurist”代理可以处理市场趋势、交易策略、宏观新闻和深度研究。
description_en: "Real-time crypto token data, DeFi analytics, blockchain data, Twitter/X social intelligence, enhanced web search, crypto project search all-in-one skill. For in-depth topics, the “Ask Heurist” agent can handle market trends, trading strategies, macro news, and in-depth research."
description_ar: >-
  بيانات رمز التشفير في الوقت الفعلي، وتحليلات DeFi، وبيانات blockchain، والذكاء الاجتماعي Twitter/X، وبحث الويب المحسن، والبحث في مشروع التشفير، كل ذلك في مهارة واحدة. بالنسبة للموضوعات المتعمقة، يمكن لوكيل "Ask Heurist" التعامل مع اتجاهات السوق واستراتيجيات التداول والأخبار الكلية والبحث المتعمق.
description_ms: >-
  Data token kripto masa nyata, analisis DeFi, data rantaian blok, kecerdasan sosial Twitter/X, carian web dipertingkat dan carian projek kripto semuanya dalam satu Kemahiran. Untuk topik mendalam, ejen "Ask Heurist" boleh mengendalikan trend pasaran, strategi dagangan, berita makro dan penyelidikan mendalam.
description_vi: >-
  Dữ liệu token mã hóa thời gian thực, phân tích DeFi, dữ liệu blockchain, thông tin xã hội Twitter/X, tìm kiếm web nâng cao, tìm kiếm dự án crypto tất cả trong một Kỹ năng. Với chủ đề chuyên sâu, tác nhân "Ask Heurist" có thể xử lý xu hướng thị trường, chiến lược giao dịch, tin tức vĩ mô và nghiên cứu chuyên sâu.

---

# Heurist Mesh

Heurist Mesh is an open network of modular AI agent tools for cryptocurrency and blockchain data. All features accessible via a unified REST API.

### Recommended Agents and Tools

**TrendingTokenAgent** — Trending tokens and market summary
- `get_trending_tokens` — Get trending tokens most talked about and traded on CEXs and DEXs
- `get_market_summary` — Get recent market-wide news including macro and major updates

**TokenResolverAgent** — Find tokens and get detailed profiles
- `token_search` — Find tokens by address, ticker/symbol, or name (up to 5 candidates)
- `token_profile` — Get detailed token profile with pairs, funding rates, and indicators

**DefiLlamaAgent** — DeFi protocol and chain metrics
- `get_protocol_metrics` — Get protocol TVL, fees, volume, revenue, chains, and growth trend
- `get_chain_metrics` — Get blockchain TVL, fees, top protocols, and growth trends

**TwitterIntelligenceAgent** — Twitter/X data
- `user_timeline` — Fetch a user's recent posts and announcements
- `tweet_detail` — Get a tweet with thread context and replies
- `twitter_search` — Search for posts and influential mentions on any topic

**ExaSearchDigestAgent** — Web search with summarization
- `exa_web_search` — Search the web with LLM summarization, time and domain filters
- `exa_scrape_url` — Scrape a URL and summarize or extract information

**ChainbaseAddressLabelAgent** — EVM address labels
- `get_address_labels` — Get labels for ETH/Base addresses (identity, contract names, wallet behavior, ENS)

**ZerionWalletAnalysisAgent** — EVM wallet holdings
- `fetch_wallet_tokens` — Get token holdings with USD value and 24h price change
- `fetch_wallet_nfts` — Get NFT collections held by a wallet

**ProjectKnowledgeAgent** — Crypto project database
- `get_project` — Look up a project by name, symbol, or X handle (team, investors, events)
- `semantic_search_projects` — Natural language search across 10k+ projects (filter by investor, tag, funding year, exchange)

**CaesarResearchAgent** — Academic research
- `caesar_research` — Submit a research query for in-depth analysis
- `get_research_result` — Retrieve research results by ID

**AskHeuristAgent** — Crypto Q&A and deep analysis (Important: recommended for in-depth crypto topics)
- `ask_heurist` — Submit a crypto question (normal or deep analysis mode)
- `check_job_status` — Check status of a pending analysis job

## Setup (MUST complete before making any API calls)

You need at least one payment method configured. **DO NOT call any Mesh tool APIs until setup is verified.**

### Step 1: Choose a payment method

**Option A: Heurist API Key (Recommended — simplest)**

1. Get an API key via ONE of:
   - Purchase credits at https://heurist.ai/credits
   - OR Claim 100 free credits via tweet (see [references/heurist-api-key.md](references/heurist-api-key.md))
2. Store the key in `.env` in the project root:
   ```
   HEURIST_API_KEY=your-api-key-here
   ```
3. All API calls use `Authorization: Bearer $HEURIST_API_KEY`

**Option B: x402 On-Chain Payment (USDC on Base)**

1. You need a wallet private key with USDC balance on Base.
2. Store the key in `.env` in the project root:
   ```
   WALLET_PRIVATE_KEY=0x...your-private-key
   ```
3. See [references/x402-payment.md](references/x402-payment.md) for the payment flow using `cast` (Foundry).

**Option C: Inflow Payment Platform (USDC via Inflow)**

1. If you already have Inflow credentials, store them in `.env`:
   ```
   INFLOW_USER_ID=your-buyer-user-id
   INFLOW_PRIVATE_KEY=your-buyer-private-key
   ```
2. If not, create a buyer account and attach email — see [references/inflow-payment.md](references/inflow-payment.md) for one-time setup.
3. Inflow uses a two-call payment flow (create request → user approves → execute). See [references/inflow-payment.md](references/inflow-payment.md) for the full flow.

### Step 2: Verify setup

Check that credentials are configured before proceeding:

- **API Key path:** Read `.env` and confirm `HEURIST_API_KEY` is set and non-empty.
- **x402 path:** Read `.env` and confirm `WALLET_PRIVATE_KEY` is set, starts with `0x`, and is 66 characters.
- **Inflow path:** Read `.env` and confirm `INFLOW_USER_ID` and `INFLOW_PRIVATE_KEY` are set and non-empty.

**If neither is configured, STOP and ask the user to set up a payment method. Do not make API calls without valid credentials.**

### Step 3: Make API calls

Once you have either Heurist API key or x402 wallet private key or Inflow key, you can make API calls. You should understand the tool schema and the parameters of tools you want before calling it.

To fetch tool schema, use `mesh_schema` API:

```
GET https://mesh.heurist.xyz/mesh_schema?agent_id=TokenResolverAgent&agent_id=CoinGeckoTokenInfoAgent
```
Default pricing is in credits. 1 credit worth $0.01. Add `&pricing=usd` to get prices in USD instead of credits when using x402 or Inflow. Returns each tool's parameters (name, type, description, required/optional) and per-tool price.

Then use the credentials in requests:

```bash
# With API key
curl -X POST https://mesh.heurist.xyz/mesh_request \
  -H "Authorization: Bearer $HEURIST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"agent_id": "TokenResolverAgent", "input": {"tool": "token_search", "tool_arguments": {"query": "ETH"}, "raw_data_only": true}}'

# With x402 — sign with cast (Foundry), no account or SDK needed
# See references/x402-payment.md for the full cast-based flow and helper script
```

## Discover More Agents

**All agents:** Fetch `https://mesh.heurist.ai/metadata.json` for the full registry. We have 30+ specialized crypto analytics agents covering use cases such as: reading address transaction history, reading transaction details from hash, tracing USDC on Base, detailed Coingecko data, Firecrawl scraping, GoPlus security screening, checking Twitter account influence via Moni, using SQL to query blockchain data, etc.

**x402-enabled agents only:** Fetch `https://mesh.heurist.xyz/x402/agents` for agents supporting on-chain USDC payment on Base.

---

## 中文说明

# Heurist Mesh

Heurist Mesh 是一个面向加密货币和区块链数据的开放式模块化 AI 代理工具网络。所有功能均可通过统一的 REST API 访问。

### 推荐的代理与工具

**TrendingTokenAgent** — 热门代币与市场摘要
- `get_trending_tokens` — 获取在 CEX 和 DEX 上讨论最多、交易最活跃的热门代币
- `get_market_summary` — 获取近期全市场新闻，包括宏观和重大更新

**TokenResolverAgent** — 查找代币并获取详细资料
- `token_search` — 通过地址、代码/符号或名称查找代币（最多 5 个候选）
- `token_profile` — 获取详细代币资料，含交易对、资金费率和指标

**DefiLlamaAgent** — DeFi 协议与链指标
- `get_protocol_metrics` — 获取协议的 TVL、手续费、交易量、收入、所在链和增长趋势
- `get_chain_metrics` — 获取区块链的 TVL、手续费、头部协议和增长趋势

**TwitterIntelligenceAgent** — Twitter/X 数据
- `user_timeline` — 获取用户近期的帖子和公告
- `tweet_detail` — 获取某条推文及其话题串上下文和回复
- `twitter_search` — 搜索任意主题的帖子和有影响力的提及

**ExaSearchDigestAgent** — 带摘要的网络搜索
- `exa_web_search` — 在网络上搜索并进行 LLM 摘要，支持时间和域名过滤
- `exa_scrape_url` — 抓取某个 URL 并摘要或提取信息

**ChainbaseAddressLabelAgent** — EVM 地址标签
- `get_address_labels` — 获取 ETH/Base 地址的标签（身份、合约名称、钱包行为、ENS）

**ZerionWalletAnalysisAgent** — EVM 钱包持仓
- `fetch_wallet_tokens` — 获取代币持仓，含美元价值和 24 小时价格变动
- `fetch_wallet_nfts` — 获取某个钱包持有的 NFT 系列

**ProjectKnowledgeAgent** — 加密项目数据库
- `get_project` — 通过名称、符号或 X 账号查询项目（团队、投资者、事件）
- `semantic_search_projects` — 跨 1 万多个项目的自然语言搜索（可按投资者、标签、融资年份、交易所过滤）

**CaesarResearchAgent** — 学术研究
- `caesar_research` — 提交研究查询以进行深度分析
- `get_research_result` — 通过 ID 获取研究结果

**AskHeuristAgent** — 加密问答与深度分析（重要：推荐用于深入的加密主题）
- `ask_heurist` — 提交加密问题（普通或深度分析模式）
- `check_job_status` — 检查待处理分析任务的状态

## 设置（在进行任何 API 调用之前必须完成）

你至少需要配置一种支付方式。**在验证设置完成之前，请勿调用任何 Mesh 工具 API。**

### 第 1 步：选择支付方式

**方式 A：Heurist API 密钥（推荐 —— 最简单）**

1. 通过以下方式之一获取 API 密钥：
   - 在 https://heurist.ai/credits 购买额度
   - 或通过发推领取 100 个免费额度（见 [references/heurist-api-key.md](references/heurist-api-key.md)）
2. 将密钥存入项目根目录的 `.env`：
   ```
   HEURIST_API_KEY=your-api-key-here
   ```
3. 所有 API 调用都使用 `Authorization: Bearer $HEURIST_API_KEY`

**方式 B：x402 链上支付（Base 上的 USDC）**

1. 你需要一个在 Base 上有 USDC 余额的钱包私钥。
2. 将密钥存入项目根目录的 `.env`：
   ```
   WALLET_PRIVATE_KEY=0x...your-private-key
   ```
3. 关于使用 `cast`（Foundry）的支付流程，见 [references/x402-payment.md](references/x402-payment.md)。

**方式 C：Inflow 支付平台（通过 Inflow 使用 USDC）**

1. 如果你已有 Inflow 凭据，将其存入 `.env`：
   ```
   INFLOW_USER_ID=your-buyer-user-id
   INFLOW_PRIVATE_KEY=your-buyer-private-key
   ```
2. 如果没有，请创建买家账户并绑定邮箱 —— 关于一次性设置，见 [references/inflow-payment.md](references/inflow-payment.md)。
3. Inflow 采用两次调用的支付流程（创建请求 → 用户批准 → 执行）。完整流程见 [references/inflow-payment.md](references/inflow-payment.md)。

### 第 2 步：验证设置

在继续之前，确认凭据已配置：

- **API 密钥路径：** 读取 `.env` 并确认 `HEURIST_API_KEY` 已设置且非空。
- **x402 路径：** 读取 `.env` 并确认 `WALLET_PRIVATE_KEY` 已设置、以 `0x` 开头且长度为 66 个字符。
- **Inflow 路径：** 读取 `.env` 并确认 `INFLOW_USER_ID` 和 `INFLOW_PRIVATE_KEY` 已设置且非空。

**如果两者都未配置，请停止并要求用户设置一种支付方式。没有有效凭据时不要进行 API 调用。**

### 第 3 步：进行 API 调用

一旦你拥有 Heurist API 密钥、x402 钱包私钥或 Inflow 密钥之一，就可以进行 API 调用。在调用某个工具之前，你应理解其工具 schema 和参数。

要获取工具 schema，使用 `mesh_schema` API：

```
GET https://mesh.heurist.xyz/mesh_schema?agent_id=TokenResolverAgent&agent_id=CoinGeckoTokenInfoAgent
```
默认定价以额度计。1 额度价值 0.01 美元。使用 x402 或 Inflow 时，添加 `&pricing=usd` 可改为以美元获取价格而非额度。返回每个工具的参数（名称、类型、描述、必需/可选）和每个工具的价格。

然后在请求中使用凭据：

```bash
# With API key
curl -X POST https://mesh.heurist.xyz/mesh_request \
  -H "Authorization: Bearer $HEURIST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"agent_id": "TokenResolverAgent", "input": {"tool": "token_search", "tool_arguments": {"query": "ETH"}, "raw_data_only": true}}'

# With x402 — sign with cast (Foundry), no account or SDK needed
# See references/x402-payment.md for the full cast-based flow and helper script
```

## 发现更多代理

**所有代理：** 获取 `https://mesh.heurist.ai/metadata.json` 以查看完整注册表。我们有 30 多个专门的加密分析代理，覆盖以下用例：读取地址交易历史、从哈希读取交易详情、追踪 Base 上的 USDC、详细的 Coingecko 数据、Firecrawl 抓取、GoPlus 安全筛查、通过 Moni 检查 Twitter 账户影响力、使用 SQL 查询区块链数据等。

**仅启用 x402 的代理：** 获取 `https://mesh.heurist.xyz/x402/agents` 以查看支持 Base 上链上 USDC 支付的代理。
