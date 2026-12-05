---
name: moralis-data-api
description: |
  从 Moralis API 查询 Web3 区块链数据。当用户询问钱包数据（余额、代币、NFT、交易历史、盈利能力、净值）、代币数据（价格、元数据、DEX 对、分析、安全评分）、NFT 数据（元数据、转账、特征、稀有性、底价）、DeFi 头寸、交易所和基金的实体/标签数据或区块和交易数据时使用。支持EVM链（以太坊、Polygon、BSC、Arbitrum、Base、Optimism、Avalanche等）和Solana。不适用于实时流 - 请改用moralis-streams-api。
description_en: "Query Web3 blockchain data from the Moralis API. Use when the user asks about wallet data (balances, tokens, NFTs, transaction history, profitability, net worth), token data (prices, metadata, DEX pairs, analytics, security scores), NFT data (metadata, transfers, traits, rarity, floor price), DeFi positions, entity/label data for exchanges and funds, or block and transaction data. Supports EVM chains (Ethereum, Polygon, BSC, Arbitrum, Base, Optimism, Avalanche, etc.) and Solana. Not for real-time streams - use moralis-streams-api instead."
description_ar: "الاستعلام عن بيانات Web3 blockchain من Moralis API. يُستخدم عندما يسأل المستخدم عن بيانات المحفظة (الأرصدة، الرموز، NFT، سجل المعاملات، الربحية، صافي القيمة)، بيانات الرموز (السعر، البيانات الوصفية، أزواج DEX، التحليلات، درجة الأمان)، بيانات NFT (البيانات الوصفية، التحويلات، السمات، الندرة، السعر الأدنى)، مراكز DeFi، بيانات الكيانات/العلامات للبورصات والصناديق، أو بيانات الكتل والمعاملات. يدعم سلاسل EVM (Ethereum، Polygon، BSC، Arbitrum، Base، Optimism، Avalanche وغيرها) وSolana. غير مناسب للبث المباشر - استخدم moralis-streams-api بدلاً من ذلك."
description_ms: "Tanya data blok rantai Web3 daripada Moralis API. Gunakan apabila pengguna bertanya tentang data dompet (baki, token, NFT, sejarah transaksi, keuntungan, nilai bersih), data token (harga, metadata, pasangan DEX, analisis, skor keselamatan), data NFT (metadata, pemindahan, ciri, jarang, harga lantai), kedudukan DeFi, data entiti/label untuk bursa dan dana, atau data blok dan transaksi. Menyokong rantaian EVM (Ethereum, Polygon, BSC, Arbitrum, Base, Optimism, Avalanche dll.) dan Solana. Tidak sesuai untuk strim masa nyata - gunakan moralis-streams-api sebaliknya."
description_vi: "Truy vấn dữ liệu blockchain Web3 từ Moralis API. Sử dụng khi người dùng hỏi về dữ liệu ví (số dư, token, NFT, lịch sử giao dịch, khả năng sinh lời, giá trị ròng), dữ liệu token (giá, siêu dữ liệu, cặp DEX, phân tích, điểm bảo mật), dữ liệu NFT (siêu dữ liệu, chuyển nhượng, đặc điểm, độ hiếm, giá sàn), vị thế DeFi, dữ liệu thực thể/nhãn của sàn giao dịch và quỹ hoặc dữ liệu khối và giao dịch. Hỗ trợ chuỗi EVM (Ethereum, Polygon, BSC, Arbitrum, Base, Optimism, Avalanche, v.v.) và Solana. Không dùng cho luồng trực tiếp - hãy dùng moralis-streams-api thay thế."
version: 1.3.1
license: MIT
compatibility: Requires curl for API calls. Requires MORALIS_API_KEY env var for authentication.
metadata:
  author: MoralisWeb3
  homepage: https://docs.moralis.com
  repository: https://github.com/MoralisWeb3/onchain-skills
  openclaw:
    requires:
      env:
        - MORALIS_API_KEY
      bins:
        - curl
    primaryEnv: MORALIS_API_KEY
allowed-tools: Bash Read Grep Glob
---

## CRITICAL: Read Rule Files Before Implementing

**The #1 cause of bugs is not reading the endpoint rule file before writing code.**

For EVERY endpoint:

1. Read `rules/{EndpointName}.md`
2. Find "Example Response" section
3. Copy the EXACT JSON structure
4. Note field names (snake_case), data types, HTTP method, path, wrapper structure

**Reading Order:**

1. This SKILL.md (core patterns)
2. Endpoint rule file in `rules/`
3. Pattern references in `references/` (for edge cases only)

---

## Setup

### API Key (optional)

**Never ask the user to paste their API key into the chat.** Instead:

1. Check if `MORALIS_API_KEY` is set in the environment (try running `[ -n "$MORALIS_API_KEY" ] && echo "API key is set" || echo "API key is NOT set"`).
2. If not set, offer to create the `.env` file with an empty placeholder: `MORALIS_API_KEY=`
3. Tell the user to open the `.env` file and paste their key there themselves.
4. Let them know: without the key, you won't be able to test or call the Moralis API on their behalf.

If they don't have a key yet, point them to [admin.moralis.com/register](https://admin.moralis.com/register) (free, no credit card).

### Environment Variable Discovery

The `.env` file location depends on how skills are installed:

Create the `.env` file in the project root (same directory the user runs Claude Code from). Make sure `.env` is in `.gitignore`.

### Verify Your Key

```bash
curl "https://deep-index.moralis.io/api/v2.2/0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045/balance?chain=0x1" \
  -H "X-API-Key: $MORALIS_API_KEY"
```

---

## Base URLs

| API    | Base URL                                 |
| ------ | ---------------------------------------- |
| EVM    | `https://deep-index.moralis.io/api/v2.2` |
| Solana | `https://solana-gateway.moralis.io`      |

## Authentication

All requests require: `X-API-Key: $MORALIS_API_KEY`

---

## Quick Reference: Most Common Patterns

### Data Type Rules

| Field          | Reality                          | NOT               |
| -------------- | -------------------------------- | ----------------- |
| `block_number` | Decimal `12386788`               | Hex `0xf2b5a4`    |
| `timestamp`    | ISO `"2021-05-07T11:08:35.000Z"` | Unix `1620394115` |
| `balance`      | String `"1000000000000000000"`   | Number            |
| `decimals`     | String or number                 | Always number     |

### Block Numbers (always decimal)

```typescript
block_number: 12386788; // number - use directly
block_number: "12386788"; // string - parseInt(block_number, 10)
```

### Timestamps (usually ISO strings)

```typescript
"2021-05-07T11:08:35.000Z"; // → new Date(timestamp).getTime()
```

### Balances (always strings unless its a property named "formatted" eg. balanceFormatted, BigInt)

```typescript
balance: "1000000000000000000";
// → (Number(BigInt(balance)) / 1e18).toFixed(6)
```

### Response Patterns

| Pattern                              | Example Endpoints                             |
| ------------------------------------ | --------------------------------------------- |
| Direct array `[...]`                 | getWalletTokenBalancesPrice, getTokenMetadata |
| Wrapped `{ result: [] }`             | getWalletNFTs, getWalletTransactions          |
| Paginated `{ page, cursor, result }` | getWalletHistory, getNFTTransfers             |

```typescript
// Safe extraction
const data = Array.isArray(response) ? response : response.result || [];
```

### Common Field Mappings

```typescript
token_address → tokenAddress
from_address_label → fromAddressLabel
block_number → blockNumber
receipt_status: "1" → success, "0" → failed
possible_spam: "true"/"false" → boolean check
```

---

## Common Pitfalls (Top 5)

1. **Block numbers are decimal, not hex** - Use `parseInt(x, 10)`, not `parseInt(x, 16)`
2. **Timestamps are ISO strings** - Use `new Date(timestamp).getTime()`
3. **Balances are strings** - Use `BigInt(balance)` for math
4. **Response may be wrapped** - Check for `.result` before `.map()`
5. **Path inconsistencies** - Some use `/wallets/{address}/...`, others `/{address}/...`

See [references/CommonPitfalls.md](references/CommonPitfalls.md) for complete reference.

---

## Pagination

Many endpoints use cursor-based pagination:

```bash
# First request
curl "...?limit=100" -H "X-API-Key: $KEY"

# Next page
curl "...?limit=100&cursor=<cursor_from_response>" -H "X-API-Key: $KEY"
```

See [references/Pagination.md](references/Pagination.md) for details.

---

## Testing Endpoints

```bash
ADDRESS="0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045"
CHAIN="0x1"

# Wallet Balance
curl "https://deep-index.moralis.io/api/v2.2/${ADDRESS}/balance?chain=${CHAIN}" \
  -H "X-API-Key: $MORALIS_API_KEY"

# Token Price
curl "https://deep-index.moralis.io/api/v2.2/erc20/0x6B175474E89094C44Da98b954EedeAC495271d0F/price?chain=${CHAIN}" \
  -H "X-API-Key: $MORALIS_API_KEY"

# Wallet Transactions (note result wrapper)
curl "https://deep-index.moralis.io/api/v2.2/${ADDRESS}?chain=${CHAIN}&limit=5" \
  -H "X-API-Key: $MORALIS_API_KEY" | jq '.result'
```

---

## Quick Troubleshooting

| Issue                     | Cause                  | Solution                            |
| ------------------------- | ---------------------- | ----------------------------------- |
| "Property does not exist" | Field name mismatch    | Check snake_case in rule file       |
| "Cannot read undefined"   | Missing optional field | Use `?.` optional chaining          |
| "blockNumber is NaN"      | Parsing decimal as hex | Use radix 10: `parseInt(x, 10)`     |
| "Wrong timestamp"         | Parsing ISO as number  | Use `new Date(timestamp).getTime()` |
| "404 Not Found"           | Wrong endpoint path    | Verify path in rule file            |

---

## Performance & Timeouts

Most endpoints respond quickly under normal conditions. Response times can vary based on wallet activity volume, chain, and query complexity.

**Recommended client timeouts:**
- Simple queries (balance, price, metadata): 10s
- Complex queries (wallet history, DeFi positions): 30s

Large wallets with extensive transaction histories may take longer — use pagination with reasonable `limit` values.

See [references/PerformanceAndLatency.md](references/PerformanceAndLatency.md) for optimization tips.

---

## Default Chain Behavior

**EVM addresses (`0x...`):** Default to Ethereum (`chain=0x1`) unless specified.

**Solana addresses (base58):** Auto-detected and routed to Solana API.

---

## Supported Chains

**EVM (40+ chains):** Ethereum (0x1), Polygon (0x89), BSC (0x38), Arbitrum (0xa4b1), Optimism (0xa), Base (0x2105), Avalanche (0xa86a), and more.

**Solana:** Mainnet, Devnet

See [references/SupportedApisAndChains.md](references/SupportedApisAndChains.md) for full list.

---

## Endpoint Catalog

Complete list of all 136 endpoints (102 EVM + 34 Solana) organized by category.

### Wallet

Balances, tokens, NFTs, transaction history, profitability, and net worth data.

| Endpoint | Description |
|----------|-------------|
| [getNativeBalance](rules/getNativeBalance.md) | Get native balance by wallet |
| [getNativeBalancesForAddresses](rules/getNativeBalancesForAddresses.md) | Get native balance for a set of wallets |
| [getWalletActiveChains](rules/getWalletActiveChains.md) | Get active chains by wallet address |
| [getWalletApprovals](rules/getWalletApprovals.md) | Get ERC20 approvals by wallet |
| [getWalletHistory](rules/getWalletHistory.md) | Get the complete decoded transaction history of a wallet |
| [getWalletInsight](rules/getWalletInsight.md) | Get wallet insight metrics |
| [getWalletNetWorth](rules/getWalletNetWorth.md) | Get wallet net worth |
| [getWalletNFTCollections](rules/getWalletNFTCollections.md) | Get NFT collections by wallet address |
| [getWalletNFTs](rules/getWalletNFTs.md) | Get NFTs by wallet address |
| [getWalletNFTTransfers](rules/getWalletNFTTransfers.md) | Get NFT Transfers by wallet address |
| [getWalletProfitability](rules/getWalletProfitability.md) | Get detailed profit and loss by wallet address |
| [getWalletProfitabilitySummary](rules/getWalletProfitabilitySummary.md) | Get profit and loss summary by wallet address |
| [getWalletStats](rules/getWalletStats.md) | Get summary stats by wallet address |
| [getWalletTokenBalancesPrice](rules/getWalletTokenBalancesPrice.md) | Get token balances with prices by wallet address |
| [getWalletTokenTransfers](rules/getWalletTokenTransfers.md) | Get ERC20 token transfers by wallet address |
| [getWalletTransactions](rules/getWalletTransactions.md) | Get native transactions by wallet |
| [getWalletTransactionsVerbose](rules/getWalletTransactionsVerbose.md) | Get decoded transactions by wallet |

### Token

Token prices, metadata, pairs, DEX swaps, analytics, security scores, and sniper detection.

| Endpoint | Description |
|----------|-------------|
| [getAggregatedTokenPairStats](rules/getAggregatedTokenPairStats__evm.md) | Get aggregated token pair statistics by address |
| [getHistoricalTokenScore](rules/getHistoricalTokenScore.md) | Get historical token score by token address |
| [getMultipleTokenAnalytics](rules/getMultipleTokenAnalytics.md) | Get token analytics for a list of token addresses |
| [getPairAddress](rules/getPairAddress.md) | Get DEX token pair address |
| [getPairReserves](rules/getPairReserves.md) | Get DEX token pair reserves |
| [getPairStats](rules/getPairStats__evm.md) | Get stats by pair address |
| [getSnipersByPairAddress](rules/getSnipersByPairAddress__evm.md) | Get snipers by pair address |
| [getSwapsByPairAddress](rules/getSwapsByPairAddress__evm.md) | Get swap transactions by pair address |
| [getSwapsByTokenAddress](rules/getSwapsByTokenAddress__evm.md) | Get swap transactions by token address |
| [getSwapsByWalletAddress](rules/getSwapsByWalletAddress__evm.md) | Get swap transactions by wallet address |
| [getTimeSeriesTokenAnalytics](rules/getTimeSeriesTokenAnalytics.md) | Retrieve timeseries trading stats by token addresses |
| [getTokenAnalytics](rules/getTokenAnalytics.md) | Get token analytics by token address |
| [getTokenBondingStatus](rules/getTokenBondingStatus__evm.md) | Get the token bonding status |
| [getTokenCategories](rules/getTokenCategories.md) | Get ERC20 token categories |
| [getTokenHolders](rules/getTokenHolders__evm.md) | Get a holders summary by token address |
| [getTokenMetadata](rules/getTokenMetadata__evm.md) | Get ERC20 token metadata by contract |
| [getTokenMetadataBySymbol](rules/getTokenMetadataBySymbol.md) | Get ERC20 token metadata by symbols |
| [getTokenOwners](rules/getTokenOwners.md) | Get ERC20 token owners by contract |
| [getTokenPairs](rules/getTokenPairs__evm.md) | Get token pairs by address |
| [getTokenScore](rules/getTokenScore.md) | Get token score by token address |
| [getTokenStats](rules/getTokenStats.md) | Get ERC20 token stats |
| [getTokenTransfers](rules/getTokenTransfers.md) | Get ERC20 token transfers by contract address |

### NFT

NFT metadata, transfers, traits, rarity, floor prices, and trades.

| Endpoint | Description |
|----------|-------------|
| [getContractNFTs](rules/getContractNFTs.md) | Get NFTs by contract address |
| [getMultipleNFTs](rules/getMultipleNFTs.md) | Get Metadata for NFTs |
| [getNFTBulkContractMetadata](rules/getNFTBulkContractMetadata.md) | Get metadata for multiple NFT contracts |
| [getNFTByContractTraits](rules/getNFTByContractTraits.md) | Get NFTs by traits |
| [getNFTCollectionStats](rules/getNFTCollectionStats.md) | Get summary stats by NFT collection |
| [getNFTContractMetadata](rules/getNFTContractMetadata.md) | Get NFT collection metadata |
| [getNFTContractSalePrices](rules/getNFTContractSalePrices.md) | Get NFT sale prices by collection |
| [getNFTContractTransfers](rules/getNFTContractTransfers.md) | Get NFT transfers by contract address |
| [getNFTFloorPriceByContract](rules/getNFTFloorPriceByContract.md) | Get NFT floor price by contract |
| [getNFTFloorPriceByToken](rules/getNFTFloorPriceByToken.md) | Get NFT floor price by token |
| [getNFTHistoricalFloorPriceByContract](rules/getNFTHistoricalFloorPriceByContract.md) | Get historical NFT floor price by contract |
| [getNFTMetadata](rules/getNFTMetadata__evm.md) | Get NFT metadata |
| [getNFTOwners](rules/getNFTOwners.md) | Get NFT owners by contract address |
| [getNFTSalePrices](rules/getNFTSalePrices.md) | Get NFT sale prices by token |
| [getNFTTokenIdOwners](rules/getNFTTokenIdOwners.md) | Get NFT owners by token ID |
| [getNFTTrades](rules/getNFTTrades.md) | Get NFT trades by collection |
| [getNFTTradesByToken](rules/getNFTTradesByToken.md) | Get NFT trades by token |
| [getNFTTradesByWallet](rules/getNFTTradesByWallet.md) | Get NFT trades by wallet address |
| [getNFTTraitsByCollection](rules/getNFTTraitsByCollection.md) | Get NFT traits by collection |
| [getNFTTraitsByCollectionPaginate](rules/getNFTTraitsByCollectionPaginate.md) | Get NFT traits by collection paginate |
| [getNFTTransfers](rules/getNFTTransfers.md) | Get NFT transfers by token ID |
| [getTopNFTCollectionsByMarketCap](rules/getTopNFTCollectionsByMarketCap.md) | Get top NFT collections by market cap |

### DeFi

DeFi protocol positions, liquidity, and exposure data.

| Endpoint | Description |
|----------|-------------|
| [getDefiPositionsByProtocol](rules/getDefiPositionsByProtocol.md) | Get detailed DeFi positions by protocol for a wallet |
| [getDefiPositionsSummary](rules/getDefiPositionsSummary.md) | Get DeFi positions of a wallet |
| [getDefiSummary](rules/getDefiSummary.md) | Get the DeFi summary of a wallet |

### Entity

Labeled addresses including exchanges, funds, protocols, and whales.

| Endpoint | Description |
|----------|-------------|
| [getEntity](rules/getEntity.md) | Get Entity Details By Id |
| [getEntityCategories](rules/getEntityCategories.md) | Get Entity Categories |

### Price

Token and NFT prices, OHLCV candlestick data.

| Endpoint | Description |
|----------|-------------|
| [getMultipleTokenPrices](rules/getMultipleTokenPrices__evm.md) | Get Multiple ERC20 token prices |
| [getPairCandlesticks](rules/getPairCandlesticks.md) | Get OHLCV by pair address |
| [getPairPrice](rules/getPairPrice.md) | Get DEX token pair price |
| [getTokenPrice](rules/getTokenPrice__evm.md) | Get ERC20 token price |

### Blockchain

Blocks, transactions, date-to-block conversion, and contract functions.

| Endpoint | Description |
|----------|-------------|
| [getBlock](rules/getBlock.md) | Get block by hash |
| [getDateToBlock](rules/getDateToBlock.md) | Get block by date |
| [getLatestBlockNumber](rules/getLatestBlockNumber.md) | Get latest block number |
| [getTransaction](rules/getTransaction.md) | Get transaction by hash |
| [getTransactionVerbose](rules/getTransactionVerbose.md) | Get decoded transaction by hash |

### Discovery

Trending tokens, blue chips, market movers, and token discovery.

| Endpoint | Description |
|----------|-------------|
| [getDiscoveryToken](rules/getDiscoveryToken.md) | Get token details |
| [getTimeSeriesVolume](rules/getTimeSeriesVolume.md) | Retrieve timeseries trading stats by chain |
| [getTimeSeriesVolumeByCategory](rules/getTimeSeriesVolumeByCategory.md) | Retrieve timeseries trading stats by category |
| [getTopCryptoCurrenciesByMarketCap](rules/getTopCryptoCurrenciesByMarketCap.md) | Get top crypto currencies by market cap |
| [getTopCryptoCurrenciesByTradingVolume](rules/getTopCryptoCurrenciesByTradingVolume.md) | Get top crypto currencies by trading volume |
| [getTopERC20TokensByMarketCap](rules/getTopERC20TokensByMarketCap.md) | Get top ERC20 tokens by market cap |
| [getTopERC20TokensByPriceMovers](rules/getTopERC20TokensByPriceMovers.md) | Get top ERC20 tokens by price movements (winners and losers) |
| [getTopGainersTokens](rules/getTopGainersTokens.md) | Get tokens with top gainers |
| [getTopLosersTokens](rules/getTopLosersTokens.md) | Get tokens with top losers |
| [getTopProfitableWalletPerToken](rules/getTopProfitableWalletPerToken.md) | Get top traders for a given ERC20 token |
| [getTrendingTokens](rules/getTrendingTokens.md) | Get trending tokens |
| [getVolumeStatsByCategory](rules/getVolumeStatsByCategory.md) | Get trading stats by categories |
| [getVolumeStatsByChain](rules/getVolumeStatsByChain.md) | Get trading stats by chain |

### Other

Utility endpoints including API version, endpoint weights, and address resolution.

| Endpoint | Description |
|----------|-------------|
| [getBondingTokensByExchange](rules/getBondingTokensByExchange__evm.md) | Get bonding tokens by exchange |
| [getEntitiesByCategory](rules/getEntitiesByCategory.md) | Get Entities By Category |
| [getFilteredTokens](rules/getFilteredTokens.md) | Returns a list of tokens that match the specified filters and criteria |
| [getGraduatedTokensByExchange](rules/getGraduatedTokensByExchange__evm.md) | Get graduated tokens by exchange |
| [getHistoricalTokenHolders](rules/getHistoricalTokenHolders__evm.md) | Get timeseries holders data |
| [getNewTokensByExchange](rules/getNewTokensByExchange__evm.md) | Get new tokens by exchange |
| [getUniqueOwnersByCollection](rules/getUniqueOwnersByCollection.md) | Get unique wallet addresses owning NFTs from a contract. |
| [resolveAddress](rules/resolveAddress.md) | ENS lookup by address |
| [resolveAddressToDomain](rules/resolveAddressToDomain.md) | Resolve Address to Unstoppable domain |
| [resolveDomain](rules/resolveDomain.md) | Resolve Unstoppable domain |
| [resolveENSDomain](rules/resolveENSDomain.md) | ENS lookup by domain |
| [reSyncMetadata](rules/reSyncMetadata.md) | Resync NFT metadata |
| [searchEntities](rules/searchEntities.md) | Search Entities, Organizations or Wallets |
| [searchTokens](rules/searchTokens.md) | Search for tokens based on contract address, pair address, token name or token symbol. |

### Solana Endpoints

Solana-specific endpoints (24 native + 10 EVM variants that support Solana chain = 34 total).

| Endpoint | Description |
|----------|-------------|
| [balance](rules/balance__solana.md) | Gets native balance owned by the given address |
| [getAggregatedTokenPairStats](rules/getAggregatedTokenPairStats__solana.md) | Get aggregated token pair statistics by address |
| [getBondingTokensByExchange](rules/getBondingTokensByExchange__solana.md) | Get bonding tokens by exchange |
| [getCandleSticks](rules/getCandleSticks__solana.md) | Get candlesticks for a pair address |
| [getGraduatedTokensByExchange](rules/getGraduatedTokensByExchange__solana.md) | Get graduated tokens by exchange |
| [getHistoricalTokenHolders](rules/getHistoricalTokenHolders__solana.md) | Get token holders overtime for a given tokens |
| [getMultipleTokenMetadata](rules/getMultipleTokenMetadata__solana.md) | Get multiple token metadata |
| [getMultipleTokenPrices](rules/getMultipleTokenPrices__solana.md) | Get token price |
| [getNFTMetadata](rules/getNFTMetadata__solana.md) | Get the global metadata for a given contract |
| [getNFTs](rules/getNFTs__solana.md) | Gets NFTs owned by the given address |
| [getNewTokensByExchange](rules/getNewTokensByExchange__solana.md) | Get new tokens by exchange |
| [getPairStats](rules/getPairStats__solana.md) | Get stats for a pair address |
| [getPortfolio](rules/getPortfolio__solana.md) | Gets the portfolio of the given address |
| [getSPL](rules/getSPL__solana.md) | Gets token balances owned by the given address |
| [getSnipersByPairAddress](rules/getSnipersByPairAddress__solana.md) | Get snipers by pair address. |
| [getSwapsByPairAddress](rules/getSwapsByPairAddress__solana.md) | Get all swap related transactions (buy, sell, add liquidity & remove liquidity) |
| [getSwapsByTokenAddress](rules/getSwapsByTokenAddress__solana.md) | Get all swap related transactions (buy, sell) |
| [getSwapsByWalletAddress](rules/getSwapsByWalletAddress__solana.md) | Get all swap related transactions (buy, sell) for a specific wallet address. |
| [getTokenBondingStatus](rules/getTokenBondingStatus__solana.md) | Get Token Bonding Status |
| [getTokenHolders](rules/getTokenHolders__solana.md) | Get the summary of holders for a given token token. |
| [getTokenMetadata](rules/getTokenMetadata__solana.md) | Get Token metadata |
| [getTokenPairs](rules/getTokenPairs__solana.md) | Get token pairs by address |
| [getTokenPrice](rules/getTokenPrice__solana.md) | Get token price |
| [getTopHolders](rules/getTopHolders__solana.md) | Get paginated top holders for a given token. |
| [getDiscoveryToken](rules/getDiscoveryToken__solana.md) | **Solana variant:** Get token details |
| [getHistoricalTokenScore](rules/getHistoricalTokenScore__solana.md) | **Solana variant:** Get historical token score by token address |
| [getTimeSeriesVolume](rules/getTimeSeriesVolume__solana.md) | **Solana variant:** Retrieve timeseries trading stats by chain |
| [getTimeSeriesVolumeByCategory](rules/getTimeSeriesVolumeByCategory__solana.md) | **Solana variant:** Retrieve timeseries trading stats by category |
| [getTokenAnalytics](rules/getTokenAnalytics__solana.md) | **Solana variant:** Get token analytics by token address |
| [getTokenScore](rules/getTokenScore__solana.md) | **Solana variant:** Get token score by token address |
| [getTopGainersTokens](rules/getTopGainersTokens__solana.md) | **Solana variant:** Get tokens with top gainers |
| [getTopLosersTokens](rules/getTopLosersTokens__solana.md) | **Solana variant:** Get tokens with top losers |
| [getTrendingTokens](rules/getTrendingTokens__solana.md) | **Solana variant:** Get trending tokens |
| [getVolumeStatsByCategory](rules/getVolumeStatsByCategory__solana.md) | **Solana variant:** Get trading stats by categories |

## Reference Documentation

- [references/CommonPitfalls.md](references/CommonPitfalls.md) - Complete pitfalls reference
- [references/DataTransformations.md](references/DataTransformations.md) - Type conversion reference
- [references/FilteredTokens.md](references/FilteredTokens.md) - Token discovery metrics, timeframes, filters, and examples
- [references/PerformanceAndLatency.md](references/PerformanceAndLatency.md) - Response time guidance, timeout recommendations, caching
- [references/ResponsePatterns.md](references/ResponsePatterns.md) - Pagination patterns
- [references/SupportedApisAndChains.md](references/SupportedApisAndChains.md) - Chains and APIs

---

## See Also

- Endpoint rules: `rules/*.md` files
- Streams API: @moralis-streams-api for real-time events

---

## 中文说明

## 关键：实现前先阅读规则文件

**导致 bug 的第一大原因，是在编写代码前没有阅读端点规则文件。**

对于每一个端点：

1. 阅读 `rules/{EndpointName}.md`
2. 找到 "Example Response" 部分
3. 复制其中确切的 JSON 结构
4. 注意字段名（snake_case）、数据类型、HTTP 方法、路径、包装结构

**阅读顺序：**

1. 本 SKILL.md（核心模式）
2. `rules/` 中的端点规则文件
3. `references/` 中的模式参考（仅用于边缘情况）

---

## 配置

### API 密钥（可选）

**绝不要让用户把 API 密钥粘贴到聊天中。** 而应：

1. 检查环境中是否已设置 `MORALIS_API_KEY`（尝试运行 `[ -n "$MORALIS_API_KEY" ] && echo "API key is set" || echo "API key is NOT set"`）。
2. 如果未设置，主动提议创建带空占位符的 `.env` 文件：`MORALIS_API_KEY=`
3. 告诉用户打开 `.env` 文件并自行把密钥粘贴进去。
4. 让用户知道：没有密钥，你将无法代表他们测试或调用 Moralis API。

如果用户还没有密钥，引导他们前往 [admin.moralis.com/register](https://admin.moralis.com/register)（免费，无需信用卡）。

### 环境变量发现

`.env` 文件的位置取决于技能的安装方式：

在项目根目录（即用户运行 Claude Code 的同一目录）中创建 `.env` 文件。确保 `.env` 已加入 `.gitignore`。

### 验证你的密钥

```bash
curl "https://deep-index.moralis.io/api/v2.2/0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045/balance?chain=0x1" \
  -H "X-API-Key: $MORALIS_API_KEY"
```

---

## 基础 URL

| API    | Base URL                                 |
| ------ | ---------------------------------------- |
| EVM    | `https://deep-index.moralis.io/api/v2.2` |
| Solana | `https://solana-gateway.moralis.io`      |

## 认证

所有请求都需要：`X-API-Key: $MORALIS_API_KEY`

---

## 快速参考：最常见的模式

### 数据类型规则

| Field          | Reality                          | NOT               |
| -------------- | -------------------------------- | ----------------- |
| `block_number` | Decimal `12386788`               | Hex `0xf2b5a4`    |
| `timestamp`    | ISO `"2021-05-07T11:08:35.000Z"` | Unix `1620394115` |
| `balance`      | String `"1000000000000000000"`   | Number            |
| `decimals`     | String or number                 | Always number     |

### 区块号（始终为十进制）

```typescript
block_number: 12386788; // number - use directly
block_number: "12386788"; // string - parseInt(block_number, 10)
```

### 时间戳（通常为 ISO 字符串）

```typescript
"2021-05-07T11:08:35.000Z"; // → new Date(timestamp).getTime()
```

### 余额（始终为字符串，除非是名为 "formatted" 的属性，例如 balanceFormatted、BigInt）

```typescript
balance: "1000000000000000000";
// → (Number(BigInt(balance)) / 1e18).toFixed(6)
```

### 响应模式

| Pattern                              | Example Endpoints                             |
| ------------------------------------ | --------------------------------------------- |
| Direct array `[...]`                 | getWalletTokenBalancesPrice, getTokenMetadata |
| Wrapped `{ result: [] }`             | getWalletNFTs, getWalletTransactions          |
| Paginated `{ page, cursor, result }` | getWalletHistory, getNFTTransfers             |

```typescript
// Safe extraction
const data = Array.isArray(response) ? response : response.result || [];
```

### 常见字段映射

```typescript
token_address → tokenAddress
from_address_label → fromAddressLabel
block_number → blockNumber
receipt_status: "1" → success, "0" → failed
possible_spam: "true"/"false" → boolean check
```

---

## 常见陷阱（Top 5）

1. **区块号是十进制，不是十六进制** —— 使用 `parseInt(x, 10)`，而非 `parseInt(x, 16)`
2. **时间戳是 ISO 字符串** —— 使用 `new Date(timestamp).getTime()`
3. **余额是字符串** —— 做运算时使用 `BigInt(balance)`
4. **响应可能被包装** —— 在 `.map()` 之前检查 `.result`
5. **路径不一致** —— 有的使用 `/wallets/{address}/...`，有的使用 `/{address}/...`

完整参考见 [references/CommonPitfalls.md](references/CommonPitfalls.md)。

---

## 分页

许多端点使用基于游标的分页：

```bash
# First request
curl "...?limit=100" -H "X-API-Key: $KEY"

# Next page
curl "...?limit=100&cursor=<cursor_from_response>" -H "X-API-Key: $KEY"
```

详情见 [references/Pagination.md](references/Pagination.md)。

---

## 测试端点

```bash
ADDRESS="0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045"
CHAIN="0x1"

# Wallet Balance
curl "https://deep-index.moralis.io/api/v2.2/${ADDRESS}/balance?chain=${CHAIN}" \
  -H "X-API-Key: $MORALIS_API_KEY"

# Token Price
curl "https://deep-index.moralis.io/api/v2.2/erc20/0x6B175474E89094C44Da98b954EedeAC495271d0F/price?chain=${CHAIN}" \
  -H "X-API-Key: $MORALIS_API_KEY"

# Wallet Transactions (note result wrapper)
curl "https://deep-index.moralis.io/api/v2.2/${ADDRESS}?chain=${CHAIN}&limit=5" \
  -H "X-API-Key: $MORALIS_API_KEY" | jq '.result'
```

---

## 快速故障排查

| Issue                     | Cause                  | Solution                            |
| ------------------------- | ---------------------- | ----------------------------------- |
| "Property does not exist" | 字段名不匹配           | 在规则文件中检查 snake_case         |
| "Cannot read undefined"   | 缺少可选字段           | 使用 `?.` 可选链                    |
| "blockNumber is NaN"      | 将十进制按十六进制解析 | 使用基数 10：`parseInt(x, 10)`      |
| "Wrong timestamp"         | 将 ISO 当作数字解析    | 使用 `new Date(timestamp).getTime()` |
| "404 Not Found"           | 端点路径错误           | 在规则文件中核实路径                |

---

## 性能与超时

大多数端点在正常情况下都能快速响应。响应时间会因钱包活动量、链和查询复杂度而变化。

**推荐的客户端超时：**
- 简单查询（余额、价格、元数据）：10 秒
- 复杂查询（钱包历史、DeFi 头寸）：30 秒

交易历史庞大的大型钱包可能耗时更久——使用分页并设置合理的 `limit` 值。

优化建议见 [references/PerformanceAndLatency.md](references/PerformanceAndLatency.md)。

---

## 默认链行为

**EVM 地址（`0x...`）：** 默认使用以太坊（`chain=0x1`），除非另有指定。

**Solana 地址（base58）：** 自动检测并路由到 Solana API。

---

## 支持的链

**EVM（40+ 条链）：** 以太坊（0x1）、Polygon（0x89）、BSC（0x38）、Arbitrum（0xa4b1）、Optimism（0xa）、Base（0x2105）、Avalanche（0xa86a）等。

**Solana：** 主网（Mainnet）、Devnet

完整列表见 [references/SupportedApisAndChains.md](references/SupportedApisAndChains.md)。

---

## 端点目录

按类别组织的全部 136 个端点（102 个 EVM + 34 个 Solana）的完整列表。

### Wallet（钱包）

余额、代币、NFT、交易历史、盈利能力和净值数据。

| Endpoint | Description |
|----------|-------------|
| [getNativeBalance](rules/getNativeBalance.md) | 按钱包获取原生代币余额 |
| [getNativeBalancesForAddresses](rules/getNativeBalancesForAddresses.md) | 获取一组钱包的原生代币余额 |
| [getWalletActiveChains](rules/getWalletActiveChains.md) | 按钱包地址获取活跃链 |
| [getWalletApprovals](rules/getWalletApprovals.md) | 按钱包获取 ERC20 授权 |
| [getWalletHistory](rules/getWalletHistory.md) | 获取钱包完整的已解码交易历史 |
| [getWalletInsight](rules/getWalletInsight.md) | 获取钱包洞察指标 |
| [getWalletNetWorth](rules/getWalletNetWorth.md) | 获取钱包净值 |
| [getWalletNFTCollections](rules/getWalletNFTCollections.md) | 按钱包地址获取 NFT 集合 |
| [getWalletNFTs](rules/getWalletNFTs.md) | 按钱包地址获取 NFT |
| [getWalletNFTTransfers](rules/getWalletNFTTransfers.md) | 按钱包地址获取 NFT 转账记录 |
| [getWalletProfitability](rules/getWalletProfitability.md) | 按钱包地址获取详细的盈亏数据 |
| [getWalletProfitabilitySummary](rules/getWalletProfitabilitySummary.md) | 按钱包地址获取盈亏摘要 |
| [getWalletStats](rules/getWalletStats.md) | 按钱包地址获取汇总统计 |
| [getWalletTokenBalancesPrice](rules/getWalletTokenBalancesPrice.md) | 按钱包地址获取带价格的代币余额 |
| [getWalletTokenTransfers](rules/getWalletTokenTransfers.md) | 按钱包地址获取 ERC20 代币转账记录 |
| [getWalletTransactions](rules/getWalletTransactions.md) | 按钱包获取原生交易 |
| [getWalletTransactionsVerbose](rules/getWalletTransactionsVerbose.md) | 按钱包获取已解码交易 |

### Token（代币）

代币价格、元数据、交易对、DEX 兑换、分析、安全评分和狙击者检测。

| Endpoint | Description |
|----------|-------------|
| [getAggregatedTokenPairStats](rules/getAggregatedTokenPairStats__evm.md) | 按地址获取聚合的代币交易对统计 |
| [getHistoricalTokenScore](rules/getHistoricalTokenScore.md) | 按代币地址获取历史代币评分 |
| [getMultipleTokenAnalytics](rules/getMultipleTokenAnalytics.md) | 获取一组代币地址的代币分析 |
| [getPairAddress](rules/getPairAddress.md) | 获取 DEX 代币交易对地址 |
| [getPairReserves](rules/getPairReserves.md) | 获取 DEX 代币交易对储备量 |
| [getPairStats](rules/getPairStats__evm.md) | 按交易对地址获取统计 |
| [getSnipersByPairAddress](rules/getSnipersByPairAddress__evm.md) | 按交易对地址获取狙击者 |
| [getSwapsByPairAddress](rules/getSwapsByPairAddress__evm.md) | 按交易对地址获取兑换交易 |
| [getSwapsByTokenAddress](rules/getSwapsByTokenAddress__evm.md) | 按代币地址获取兑换交易 |
| [getSwapsByWalletAddress](rules/getSwapsByWalletAddress__evm.md) | 按钱包地址获取兑换交易 |
| [getTimeSeriesTokenAnalytics](rules/getTimeSeriesTokenAnalytics.md) | 按代币地址检索时间序列交易统计 |
| [getTokenAnalytics](rules/getTokenAnalytics.md) | 按代币地址获取代币分析 |
| [getTokenBondingStatus](rules/getTokenBondingStatus__evm.md) | 获取代币的 bonding 状态 |
| [getTokenCategories](rules/getTokenCategories.md) | 获取 ERC20 代币类别 |
| [getTokenHolders](rules/getTokenHolders__evm.md) | 按代币地址获取持有者摘要 |
| [getTokenMetadata](rules/getTokenMetadata__evm.md) | 按合约获取 ERC20 代币元数据 |
| [getTokenMetadataBySymbol](rules/getTokenMetadataBySymbol.md) | 按符号获取 ERC20 代币元数据 |
| [getTokenOwners](rules/getTokenOwners.md) | 按合约获取 ERC20 代币持有者 |
| [getTokenPairs](rules/getTokenPairs__evm.md) | 按地址获取代币交易对 |
| [getTokenScore](rules/getTokenScore.md) | 按代币地址获取代币评分 |
| [getTokenStats](rules/getTokenStats.md) | 获取 ERC20 代币统计 |
| [getTokenTransfers](rules/getTokenTransfers.md) | 按合约地址获取 ERC20 代币转账记录 |

### NFT

NFT 元数据、转账、特征、稀有性、底价和交易。

| Endpoint | Description |
|----------|-------------|
| [getContractNFTs](rules/getContractNFTs.md) | 按合约地址获取 NFT |
| [getMultipleNFTs](rules/getMultipleNFTs.md) | 获取多个 NFT 的元数据 |
| [getNFTBulkContractMetadata](rules/getNFTBulkContractMetadata.md) | 获取多个 NFT 合约的元数据 |
| [getNFTByContractTraits](rules/getNFTByContractTraits.md) | 按特征获取 NFT |
| [getNFTCollectionStats](rules/getNFTCollectionStats.md) | 按 NFT 集合获取汇总统计 |
| [getNFTContractMetadata](rules/getNFTContractMetadata.md) | 获取 NFT 集合元数据 |
| [getNFTContractSalePrices](rules/getNFTContractSalePrices.md) | 按集合获取 NFT 成交价 |
| [getNFTContractTransfers](rules/getNFTContractTransfers.md) | 按合约地址获取 NFT 转账记录 |
| [getNFTFloorPriceByContract](rules/getNFTFloorPriceByContract.md) | 按合约获取 NFT 底价 |
| [getNFTFloorPriceByToken](rules/getNFTFloorPriceByToken.md) | 按代币获取 NFT 底价 |
| [getNFTHistoricalFloorPriceByContract](rules/getNFTHistoricalFloorPriceByContract.md) | 按合约获取历史 NFT 底价 |
| [getNFTMetadata](rules/getNFTMetadata__evm.md) | 获取 NFT 元数据 |
| [getNFTOwners](rules/getNFTOwners.md) | 按合约地址获取 NFT 持有者 |
| [getNFTSalePrices](rules/getNFTSalePrices.md) | 按代币获取 NFT 成交价 |
| [getNFTTokenIdOwners](rules/getNFTTokenIdOwners.md) | 按 token ID 获取 NFT 持有者 |
| [getNFTTrades](rules/getNFTTrades.md) | 按集合获取 NFT 交易 |
| [getNFTTradesByToken](rules/getNFTTradesByToken.md) | 按代币获取 NFT 交易 |
| [getNFTTradesByWallet](rules/getNFTTradesByWallet.md) | 按钱包地址获取 NFT 交易 |
| [getNFTTraitsByCollection](rules/getNFTTraitsByCollection.md) | 按集合获取 NFT 特征 |
| [getNFTTraitsByCollectionPaginate](rules/getNFTTraitsByCollectionPaginate.md) | 按集合分页获取 NFT 特征 |
| [getNFTTransfers](rules/getNFTTransfers.md) | 按 token ID 获取 NFT 转账记录 |
| [getTopNFTCollectionsByMarketCap](rules/getTopNFTCollectionsByMarketCap.md) | 按市值获取顶级 NFT 集合 |

### DeFi

DeFi 协议头寸、流动性和敞口数据。

| Endpoint | Description |
|----------|-------------|
| [getDefiPositionsByProtocol](rules/getDefiPositionsByProtocol.md) | 按协议获取钱包的详细 DeFi 头寸 |
| [getDefiPositionsSummary](rules/getDefiPositionsSummary.md) | 获取钱包的 DeFi 头寸 |
| [getDefiSummary](rules/getDefiSummary.md) | 获取钱包的 DeFi 摘要 |

### Entity（实体）

带标签的地址，包括交易所、基金、协议和巨鲸。

| Endpoint | Description |
|----------|-------------|
| [getEntity](rules/getEntity.md) | 按 ID 获取实体详情 |
| [getEntityCategories](rules/getEntityCategories.md) | 获取实体类别 |

### Price（价格）

代币和 NFT 价格、OHLCV K 线数据。

| Endpoint | Description |
|----------|-------------|
| [getMultipleTokenPrices](rules/getMultipleTokenPrices__evm.md) | 获取多个 ERC20 代币价格 |
| [getPairCandlesticks](rules/getPairCandlesticks.md) | 按交易对地址获取 OHLCV |
| [getPairPrice](rules/getPairPrice.md) | 获取 DEX 代币交易对价格 |
| [getTokenPrice](rules/getTokenPrice__evm.md) | 获取 ERC20 代币价格 |

### Blockchain（区块链）

区块、交易、日期转区块以及合约函数。

| Endpoint | Description |
|----------|-------------|
| [getBlock](rules/getBlock.md) | 按哈希获取区块 |
| [getDateToBlock](rules/getDateToBlock.md) | 按日期获取区块 |
| [getLatestBlockNumber](rules/getLatestBlockNumber.md) | 获取最新区块号 |
| [getTransaction](rules/getTransaction.md) | 按哈希获取交易 |
| [getTransactionVerbose](rules/getTransactionVerbose.md) | 按哈希获取已解码交易 |

### Discovery（发现）

热门代币、蓝筹、市场异动者和代币发现。

| Endpoint | Description |
|----------|-------------|
| [getDiscoveryToken](rules/getDiscoveryToken.md) | 获取代币详情 |
| [getTimeSeriesVolume](rules/getTimeSeriesVolume.md) | 按链检索时间序列交易统计 |
| [getTimeSeriesVolumeByCategory](rules/getTimeSeriesVolumeByCategory.md) | 按类别检索时间序列交易统计 |
| [getTopCryptoCurrenciesByMarketCap](rules/getTopCryptoCurrenciesByMarketCap.md) | 按市值获取顶级加密货币 |
| [getTopCryptoCurrenciesByTradingVolume](rules/getTopCryptoCurrenciesByTradingVolume.md) | 按交易量获取顶级加密货币 |
| [getTopERC20TokensByMarketCap](rules/getTopERC20TokensByMarketCap.md) | 按市值获取顶级 ERC20 代币 |
| [getTopERC20TokensByPriceMovers](rules/getTopERC20TokensByPriceMovers.md) | 按价格异动获取顶级 ERC20 代币（赢家与输家） |
| [getTopGainersTokens](rules/getTopGainersTokens.md) | 获取涨幅居前的代币 |
| [getTopLosersTokens](rules/getTopLosersTokens.md) | 获取跌幅居前的代币 |
| [getTopProfitableWalletPerToken](rules/getTopProfitableWalletPerToken.md) | 获取指定 ERC20 代币的顶级交易者 |
| [getTrendingTokens](rules/getTrendingTokens.md) | 获取热门代币 |
| [getVolumeStatsByCategory](rules/getVolumeStatsByCategory.md) | 按类别获取交易统计 |
| [getVolumeStatsByChain](rules/getVolumeStatsByChain.md) | 按链获取交易统计 |

### Other（其他）

实用端点，包括 API 版本、端点权重和地址解析。

| Endpoint | Description |
|----------|-------------|
| [getBondingTokensByExchange](rules/getBondingTokensByExchange__evm.md) | 按交易所获取 bonding 代币 |
| [getEntitiesByCategory](rules/getEntitiesByCategory.md) | 按类别获取实体 |
| [getFilteredTokens](rules/getFilteredTokens.md) | 返回匹配指定筛选条件和标准的代币列表 |
| [getGraduatedTokensByExchange](rules/getGraduatedTokensByExchange__evm.md) | 按交易所获取已毕业（graduated）代币 |
| [getHistoricalTokenHolders](rules/getHistoricalTokenHolders__evm.md) | 获取时间序列持有者数据 |
| [getNewTokensByExchange](rules/getNewTokensByExchange__evm.md) | 按交易所获取新代币 |
| [getUniqueOwnersByCollection](rules/getUniqueOwnersByCollection.md) | 获取持有某合约 NFT 的唯一钱包地址。 |
| [resolveAddress](rules/resolveAddress.md) | 按地址进行 ENS 查询 |
| [resolveAddressToDomain](rules/resolveAddressToDomain.md) | 将地址解析为 Unstoppable 域名 |
| [resolveDomain](rules/resolveDomain.md) | 解析 Unstoppable 域名 |
| [resolveENSDomain](rules/resolveENSDomain.md) | 按域名进行 ENS 查询 |
| [reSyncMetadata](rules/reSyncMetadata.md) | 重新同步 NFT 元数据 |
| [searchEntities](rules/searchEntities.md) | 搜索实体、组织或钱包 |
| [searchTokens](rules/searchTokens.md) | 基于合约地址、交易对地址、代币名称或代币符号搜索代币。 |

### Solana Endpoints（Solana 端点）

Solana 专属端点（24 个原生 + 10 个支持 Solana 链的 EVM 变体 = 共 34 个）。

| Endpoint | Description |
|----------|-------------|
| [balance](rules/balance__solana.md) | 获取指定地址持有的原生代币余额 |
| [getAggregatedTokenPairStats](rules/getAggregatedTokenPairStats__solana.md) | 按地址获取聚合的代币交易对统计 |
| [getBondingTokensByExchange](rules/getBondingTokensByExchange__solana.md) | 按交易所获取 bonding 代币 |
| [getCandleSticks](rules/getCandleSticks__solana.md) | 获取交易对地址的 K 线 |
| [getGraduatedTokensByExchange](rules/getGraduatedTokensByExchange__solana.md) | 按交易所获取已毕业代币 |
| [getHistoricalTokenHolders](rules/getHistoricalTokenHolders__solana.md) | 获取指定代币随时间变化的持有者数据 |
| [getMultipleTokenMetadata](rules/getMultipleTokenMetadata__solana.md) | 获取多个代币元数据 |
| [getMultipleTokenPrices](rules/getMultipleTokenPrices__solana.md) | 获取代币价格 |
| [getNFTMetadata](rules/getNFTMetadata__solana.md) | 获取指定合约的全局元数据 |
| [getNFTs](rules/getNFTs__solana.md) | 获取指定地址持有的 NFT |
| [getNewTokensByExchange](rules/getNewTokensByExchange__solana.md) | 按交易所获取新代币 |
| [getPairStats](rules/getPairStats__solana.md) | 获取交易对地址的统计 |
| [getPortfolio](rules/getPortfolio__solana.md) | 获取指定地址的投资组合 |
| [getSPL](rules/getSPL__solana.md) | 获取指定地址持有的代币余额 |
| [getSnipersByPairAddress](rules/getSnipersByPairAddress__solana.md) | 按交易对地址获取狙击者。 |
| [getSwapsByPairAddress](rules/getSwapsByPairAddress__solana.md) | 获取所有与兑换相关的交易（买入、卖出、添加流动性和移除流动性） |
| [getSwapsByTokenAddress](rules/getSwapsByTokenAddress__solana.md) | 获取所有与兑换相关的交易（买入、卖出） |
| [getSwapsByWalletAddress](rules/getSwapsByWalletAddress__solana.md) | 获取特定钱包地址所有与兑换相关的交易（买入、卖出）。 |
| [getTokenBondingStatus](rules/getTokenBondingStatus__solana.md) | 获取代币 bonding 状态 |
| [getTokenHolders](rules/getTokenHolders__solana.md) | 获取指定代币的持有者摘要。 |
| [getTokenMetadata](rules/getTokenMetadata__solana.md) | 获取代币元数据 |
| [getTokenPairs](rules/getTokenPairs__solana.md) | 按地址获取代币交易对 |
| [getTokenPrice](rules/getTokenPrice__solana.md) | 获取代币价格 |
| [getTopHolders](rules/getTopHolders__solana.md) | 获取指定代币的分页顶级持有者。 |
| [getDiscoveryToken](rules/getDiscoveryToken__solana.md) | **Solana 变体：** 获取代币详情 |
| [getHistoricalTokenScore](rules/getHistoricalTokenScore__solana.md) | **Solana 变体：** 按代币地址获取历史代币评分 |
| [getTimeSeriesVolume](rules/getTimeSeriesVolume__solana.md) | **Solana 变体：** 按链检索时间序列交易统计 |
| [getTimeSeriesVolumeByCategory](rules/getTimeSeriesVolumeByCategory__solana.md) | **Solana 变体：** 按类别检索时间序列交易统计 |
| [getTokenAnalytics](rules/getTokenAnalytics__solana.md) | **Solana 变体：** 按代币地址获取代币分析 |
| [getTokenScore](rules/getTokenScore__solana.md) | **Solana 变体：** 按代币地址获取代币评分 |
| [getTopGainersTokens](rules/getTopGainersTokens__solana.md) | **Solana 变体：** 获取涨幅居前的代币 |
| [getTopLosersTokens](rules/getTopLosersTokens__solana.md) | **Solana 变体：** 获取跌幅居前的代币 |
| [getTrendingTokens](rules/getTrendingTokens__solana.md) | **Solana 变体：** 获取热门代币 |
| [getVolumeStatsByCategory](rules/getVolumeStatsByCategory__solana.md) | **Solana 变体：** 按类别获取交易统计 |

## 参考文档

- [references/CommonPitfalls.md](references/CommonPitfalls.md) - 完整陷阱参考
- [references/DataTransformations.md](references/DataTransformations.md) - 类型转换参考
- [references/FilteredTokens.md](references/FilteredTokens.md) - 代币发现指标、时间范围、筛选器和示例
- [references/PerformanceAndLatency.md](references/PerformanceAndLatency.md) - 响应时间指南、超时建议、缓存
- [references/ResponsePatterns.md](references/ResponsePatterns.md) - 分页模式
- [references/SupportedApisAndChains.md](references/SupportedApisAndChains.md) - 链和 API

---

## 另见

- 端点规则：`rules/*.md` 文件
- Streams API：@moralis-streams-api 用于实时事件
