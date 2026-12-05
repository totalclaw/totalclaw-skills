---
name: alchemy-official
description: "Alchemy 官方技能。两种认证模式：API key 或 x402 Agentic Gateway（无需 key）。完整覆盖约 100 条链：Token API、NFT API、Transfers、Prices、Portfolio、Simulation、Webhooks、Solana 以及 JSON-RPC。包含 82 篇参考文档 + x402 网关规则。"
description_en: "Official Alchemy skill. Two auth modes: API key or x402 Agentic Gateway (no key needed). Full coverage of ~100 chains: Token API, NFT API, Transfers, Prices, Portfolio, Simulation, Webhooks, Solana, and JSON-RPC. Includes 82 reference docs + x402 gateway rules."
description_ar: "مهارة Alchemy الرسمية. نمطا مصادقة: مفتاح API أو x402 Agentic Gateway (بدون مفتاح). تغطية كاملة لنحو 100 شبكة: Token API وNFT API وTransfers وPrices وPortfolio وSimulation وWebhooks وSolana وJSON-RPC. تتضمن 82 وثيقة مرجعية + قواعد بوابة x402."
description_ms: "Kemahiran rasmi Alchemy. Dua mod pengesahan: kunci API atau x402 Agentic Gateway (tanpa kunci). Liputan penuh kira-kira 100 rantaian: Token API, NFT API, Transfers, Prices, Portfolio, Simulation, Webhooks, Solana dan JSON-RPC. Termasuk 82 dokumen rujukan + peraturan gateway x402."
description_vi: "Kỹ năng chính thức của Alchemy. Hai chế độ xác thực: API key hoặc x402 Agentic Gateway (không cần key). Bao phủ đầy đủ khoảng 100 chuỗi: Token API, NFT API, Transfers, Prices, Portfolio, Simulation, Webhooks, Solana và JSON-RPC. Gồm 82 tài liệu tham khảo + quy tắc gateway x402."
version: 1.0.0
author: alchemyplatform
homepage: https://github.com/alchemyplatform/skills
license: MIT
tags:
  - alchemy
  - blockchain
  - infrastructure
  - multi-chain
  - tokens
  - nfts
  - prices
  - transfers
  - portfolio
  - webhooks
  - solana
  - evm
  - x402
  - agentic-gateway
  - siwe
  - official
triggers:
  - "alchemy"
  - "blockchain data"
  - "token balances"
  - "nft"
  - "transfer history"
  - "token prices"
  - "portfolio"
  - "on-chain"
config:
  ALCHEMY_API_KEY:
    required: false
    description: "Alchemy API key（可在 https://dashboard.alchemy.com 免费获取）。若未设置，则改用 x402 Agentic Gateway（无需 key，按请求使用 USDC 付费）。"
metadata:
  openclaw:
    emoji: "⚗️"
    primaryEnv: ALCHEMY_API_KEY
    homepage: https://www.alchemy.com
    primaryEnv: ALCHEMY_API_KEY
    homepage: https://www.alchemy.com
---
# AI + Alchemy API Integration Guide

## Summary
A self-contained guide for AI agents integrating Alchemy APIs using an API key. This file alone should be enough to ship a basic integration. Use the reference files for depth, edge cases, and advanced workflows.

## Before Making Any Request

1. Check if `$ALCHEMY_API_KEY` is set (e.g., `echo $ALCHEMY_API_KEY`).
2. If **not set**, do NOT proceed with API-key URLs. **Use the `agentic-gateway` skill instead** — it requires no API key.
3. If set, use the Base URLs + Auth table below.

## Do This First
1. Choose the right product using the Endpoint Selector below.
2. Use the Base URLs + Auth table for the correct endpoint and headers.
3. Copy a Quickstart example and test against a testnet first.

## Base URLs + Auth (Cheat Sheet)
| Product | Base URL | Auth | Notes |
| --- | --- | --- | --- |
| Ethereum RPC (HTTPS) | `https://eth-mainnet.g.alchemy.com/v2/$ALCHEMY_API_KEY` | API key in URL | Standard EVM reads and writes. |
| Ethereum RPC (WSS) | `wss://eth-mainnet.g.alchemy.com/v2/$ALCHEMY_API_KEY` | API key in URL | Subscriptions and realtime. |
| Base RPC (HTTPS) | `https://base-mainnet.g.alchemy.com/v2/$ALCHEMY_API_KEY` | API key in URL | EVM L2. |
| Base RPC (WSS) | `wss://base-mainnet.g.alchemy.com/v2/$ALCHEMY_API_KEY` | API key in URL | Subscriptions and realtime. |
| Arbitrum RPC (HTTPS) | `https://arb-mainnet.g.alchemy.com/v2/$ALCHEMY_API_KEY` | API key in URL | EVM L2. |
| Arbitrum RPC (WSS) | `wss://arb-mainnet.g.alchemy.com/v2/$ALCHEMY_API_KEY` | API key in URL | Subscriptions and realtime. |
| BNB RPC (HTTPS) | `https://bnb-mainnet.g.alchemy.com/v2/$ALCHEMY_API_KEY` | API key in URL | EVM L1. |
| BNB RPC (WSS) | `wss://bnb-mainnet.g.alchemy.com/v2/$ALCHEMY_API_KEY` | API key in URL | Subscriptions and realtime. |
| Solana RPC (HTTPS) | `https://solana-mainnet.g.alchemy.com/v2/$ALCHEMY_API_KEY` | API key in URL | Solana JSON-RPC. |
| Solana Yellowstone gRPC | `https://solana-mainnet.g.alchemy.com` | `X-Token: $ALCHEMY_API_KEY` | gRPC streaming (Yellowstone). |
| NFT API | `https://<network>.g.alchemy.com/nft/v3/$ALCHEMY_API_KEY` | API key in URL | NFT ownership and metadata. |
| Prices API | `https://api.g.alchemy.com/prices/v1/$ALCHEMY_API_KEY` | API key in URL | Prices by symbol or address. |
| Portfolio API | `https://api.g.alchemy.com/data/v1/$ALCHEMY_API_KEY` | API key in URL | Multi-chain wallet views. |
| Notify API | `https://dashboard.alchemy.com/api` | `X-Alchemy-Token: <ALCHEMY_NOTIFY_AUTH_TOKEN>` | Generate token in dashboard. |

## Endpoint Selector (Top Tasks)
| You need | Use this | Skill / File |
| --- | --- | --- |
| EVM read/write | JSON-RPC `eth_*` | `references/node-json-rpc.md` |
| Realtime events | `eth_subscribe` | `references/node-websocket-subscriptions.md` |
| Token balances | `alchemy_getTokenBalances` | `references/data-token-api.md` |
| Token metadata | `alchemy_getTokenMetadata` | `references/data-token-api.md` |
| Transfers history | `alchemy_getAssetTransfers` | `references/data-transfers-api.md` |
| NFT ownership | `GET /getNFTsForOwner` | `references/data-nft-api.md` |
| NFT metadata | `GET /getNFTMetadata` | `references/data-nft-api.md` |
| Prices (spot) | `GET /tokens/by-symbol` | `references/data-prices-api.md` |
| Prices (historical) | `POST /tokens/historical` | `references/data-prices-api.md` |
| Portfolio (multi-chain) | `POST /assets/*/by-address` | `references/data-portfolio-apis.md` |
| Simulate tx | `alchemy_simulateAssetChanges` | `references/data-simulation-api.md` |
| Create webhook | `POST /create-webhook` | `references/webhooks-details.md` |
| Solana NFT data | `getAssetsByOwner` (DAS) | `references/solana-das-api.md` |

## One-File Quickstart (Copy/Paste)

> **No API key?** Use the `agentic-gateway` skill instead. Replace API-key URLs with `https://x402.alchemy.com/rpc/eth-mainnet` and add `Authorization: SIWE <token>`. See the `agentic-gateway` skill for setup.

### EVM JSON-RPC (Read)
```bash
curl -s https://eth-mainnet.g.alchemy.com/v2/$ALCHEMY_API_KEY \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"eth_blockNumber","params":[]}'
```

### Token Balances
```bash
curl -s https://eth-mainnet.g.alchemy.com/v2/$ALCHEMY_API_KEY \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"alchemy_getTokenBalances","params":["0x00000000219ab540356cbb839cbe05303d7705fa"]}'
```

### Transfer History
```bash
curl -s https://eth-mainnet.g.alchemy.com/v2/$ALCHEMY_API_KEY \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"alchemy_getAssetTransfers","params":[{"fromBlock":"0x0","toBlock":"latest","toAddress":"0x00000000219ab540356cbb839cbe05303d7705fa","category":["erc20"],"withMetadata":true,"maxCount":"0x3e8"}]}'
```

### NFT Ownership
```bash
curl -s "https://eth-mainnet.g.alchemy.com/nft/v3/$ALCHEMY_API_KEY/getNFTsForOwner?owner=0x00000000219ab540356cbb839cbe05303d7705fa"
```

### Prices (Spot)
```bash
curl -s "https://api.g.alchemy.com/prices/v1/$ALCHEMY_API_KEY/tokens/by-symbol?symbols=ETH&symbols=USDC"
```

### Prices (Historical)
```bash
curl -s -X POST "https://api.g.alchemy.com/prices/v1/$ALCHEMY_API_KEY/tokens/historical" \
  -H "Content-Type: application/json" \
  -d '{"symbol":"ETH","startTime":"2024-01-01T00:00:00Z","endTime":"2024-01-02T00:00:00Z"}'
```

### Create Notify Webhook
```bash
curl -s -X POST "https://dashboard.alchemy.com/api/create-webhook" \
  -H "Content-Type: application/json" \
  -H "X-Alchemy-Token: $ALCHEMY_NOTIFY_AUTH_TOKEN" \
  -d '{"network":"ETH_MAINNET","webhook_type":"ADDRESS_ACTIVITY","webhook_url":"https://example.com/webhook","addresses":["0x00000000219ab540356cbb839cbe05303d7705fa"]}'
```

### Verify Webhook Signature (Node)
```ts
import crypto from "crypto";

export function verify(rawBody: string, signature: string, secret: string) {
  const hmac = crypto.createHmac("sha256", secret).update(rawBody).digest("hex");
  return crypto.timingSafeEqual(Buffer.from(hmac), Buffer.from(signature));
}
```

## Network Naming Rules
- Data APIs and JSON-RPC use lowercase network enums like `eth-mainnet`.
- Notify API uses uppercase enums like `ETH_MAINNET`.

## Pagination + Limits (Cheat Sheet)
| Endpoint | Limit | Notes |
| --- | --- | --- |
| `alchemy_getTokenBalances` | `maxCount` <= 100 | Use `pageKey` for pagination. |
| `alchemy_getAssetTransfers` | `maxCount` default `0x3e8` | Use `pageKey` for pagination. |
| Portfolio token balances | 3 address/network pairs, 20 networks total | `pageKey` supported. |
| Portfolio NFTs | 2 address/network pairs, 15 networks each | `pageKey` supported. |
| Prices by address | 25 addresses, 3 networks | POST body `addresses[]`. |
| Transactions history (beta) | 1 address/network pair, 2 networks | ETH and BASE mainnets only. |

## Common Token Addresses
| Token | Chain | Address |
| --- | --- | --- |
| ETH | ethereum | `0x0000000000000000000000000000000000000000` |
| WETH | ethereum | `0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2` |
| USDC | ethereum | `0xA0b86991c6218b36c1d19d4a2e9eb0ce3606eB48` |
| USDC | base | `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913` |

## Failure Modes + Retries
- HTTP `429` means rate limit. Use exponential backoff with jitter.
- JSON-RPC errors come in `error` fields even with HTTP 200.
- Use `pageKey` to resume pagination after failures.
- De-dupe websocket events on reconnect.

## Skill Map

### Node
| File | Name | Short Description |
| --- | --- | --- |
| `references/node-overview.md` | node-apis | Core JSON-RPC and WebSocket APIs for EVM chains via Alchemy node endpoints, plus Debug/Trace and utility methods. Use when building EVM integrations that need standard RPC calls, real-time subscriptions, enhanced Alchemy methods, or execution-level tracing |
| `references/node-debug-api.md` | Debug API | Debug methods provide execution-level traces for a transaction or call. Use these for simulation, gas profiling, and internal call inspection |
| `references/node-enhanced-apis.md` | Enhanced APIs (Alchemy RPC Extensions) | Alchemy provides enhanced JSON-RPC methods (prefixed with `alchemy_`) that offer indexed, higher-level data without manual log scanning |
| `references/node-json-rpc.md` | JSON-RPC (EVM) | Use Alchemy's EVM JSON-RPC endpoints for standard blockchain reads and writes (e.g., `eth_call`, `eth_getLogs`, `eth_sendRawTransaction`). This is the baseline for any EVM integration |
| `references/node-trace-api.md` | Trace API | Trace APIs expose internal call data and state changes for transactions and blocks. Useful for analytics and auditing |
| `references/node-utility-api.md` | Utility API | Convenience RPC methods that reduce round trips for common tasks like bulk transaction receipt retrieval |
| `references/node-websocket-subscriptions.md` | WebSocket Subscriptions | Use WebSockets for real-time blockchain events without polling. Best for pending transactions, new blocks, and logs |

### Data
| File | Name | Short Description |
| --- | --- | --- |
| `references/data-overview.md` | data-apis | Higher-level Alchemy APIs for asset discovery, wallet analytics, transfer history, NFT data, and token pricing. Use when you need indexed blockchain data without raw RPC log scanning, including token balances, NFT ownership, portfolio views, price feeds, and transaction simulation |
| `references/data-nft-api.md` | NFT API | Query NFT ownership, metadata, collections, and contract-level info via Alchemy's NFT REST APIs |
| `references/data-portfolio-apis.md` | Portfolio APIs | Portfolio APIs provide consolidated wallet views (tokens, NFTs, and transaction history) across multiple networks in single requests |
| `references/data-prices-api.md` | Prices API | Query token prices for current and historical data using Alchemy's Prices API |
| `references/data-simulation-api.md` | Simulation API | Simulate transactions before submitting them on-chain. Use this for safety checks and user previews |
| `references/data-token-api.md` | Token API | Fetch token balances, metadata, and allowances without manual contract calls. Token API methods are exposed as Alchemy JSON-RPC methods |
| `references/data-transfers-api.md` | Transfers API | Query historical transfers across ERC-20/721/1155 and native transfers without manual log scanning |

### Webhooks
| File | Name | Short Description |
| --- | --- | --- |
| `references/webhooks-overview.md` | webhooks | Push-based delivery of blockchain events via Alchemy Notify API. Use when you need real-time notifications for address activity, NFT transfers, or custom on-chain events instead of polling. Covers webhook creation, payload formats, signature verification, and filtering |
| `references/webhooks-address-activity.md` | Address Activity Webhooks | Address activity webhooks notify you when specified addresses send or receive assets |
| `references/webhooks-custom-webhooks.md` | Custom Webhooks (GraphQL) | Custom webhooks allow flexible event filtering using a GraphQL query hosted by Alchemy |
| `references/webhooks-details.md` | Webhooks Overview (Notify) | Notify webhooks push blockchain events to your server so you don't need to poll. They are ideal for near real-time pipelines |
| `references/webhooks-nft-activity.md` | NFT Activity Webhooks | Receive notifications for NFT transfers, mints, and burns for specified contracts or collections |
| `references/webhooks-verify-signatures.md` | Verify Webhook Signatures | Always verify webhook signatures to ensure payloads are authentic and untampered |
| `references/webhooks-webhook-payloads.md` | Webhook Payloads | Webhook payloads include event metadata plus event-specific fields. Treat them as untrusted input and validate carefully |
| `references/webhooks-webhook-types.md` | Webhook Types | Webhook types determine what events you receive and how they're filtered |

### Solana
| File | Name | Short Description |
| --- | --- | --- |
| `references/solana-overview.md` | solana | Solana-specific APIs including standard JSON-RPC, Digital Asset Standard (DAS) for NFTs and compressed assets, and wallet integration. Use when building Solana applications that need RPC access, NFT/asset queries, or Solana wallet tooling. For high-throughput streaming, see the yellowstone-grpc skill |
| `references/solana-das-api.md` | Solana DAS (Digital Asset Standard) API | DAS provides normalized access to Solana NFT and compressed asset data |
| `references/solana-grpc-best-practices.md` | Yellowstone Best Practices | Practical guidance to keep Yellowstone consumers reliable and efficient |
| `references/solana-grpc-details.md` | Yellowstone gRPC Overview | Yellowstone gRPC provides high-throughput Solana data streams for blocks, transactions, accounts, and slots. Use this for real-time indexing at scale |
| `references/solana-grpc-examples.md` | Yellowstone Examples | Minimal examples for connecting and subscribing. The exact client depends on your gRPC stack |
| `references/solana-grpc-overview.md` | yellowstone-grpc | High-throughput Solana event streaming via Yellowstone gRPC. Use when you need near real-time block, transaction, account, or slot streams at scale. Covers subscription configuration, filtering, backpressure handling, and reconnection strategies |
| `references/solana-grpc-subscribe-accounts.md` | Subscribe Accounts | Account streams deliver updates when account state changes |
| `references/solana-grpc-subscribe-blocks.md` | Subscribe Blocks | Block streams provide full block data with transactions and metadata |
| `references/solana-grpc-subscribe-request.md` | Subscribe Request | The subscribe request configures what streams and filters you want from Yellowstone |
| `references/solana-grpc-subscribe-slots.md` | Subscribe Slots | Slot updates provide heartbeat-style updates and can be used to track chain progress |
| `references/solana-grpc-subscribe-transactions.md` | Subscribe Transactions | Transaction streams deliver raw or decoded transaction data in near real-time |
| `references/solana-rpc.md` | Solana JSON-RPC | Standard Solana JSON-RPC endpoints for account, program, and transaction data |
| `references/solana-wallets.md` | Solana Wallet Integration | High-level guidance for integrating Solana wallets and signing transactions |

### Wallets
| File | Name | Short Description |
| --- | --- | --- |
| `references/wallets-overview.md` | wallets | Integration guide for Alchemy Wallets and smart wallet tooling including Account Kit, account abstraction, bundler, gas manager, and paymaster. Use when building wallet onboarding flows, sponsoring gas, or integrating smart wallets into your application |
| `references/wallets-account-kit.md` | Account Kit | Account Kit is Alchemy's wallet SDK for onboarding users and managing wallet UX. Use it for embedded wallet flows or seamless authentication |
| `references/wallets-bundler.md` | Bundler | A bundler aggregates and submits account abstraction user operations. Use this when integrating smart wallets |
| `references/wallets-details.md` | Wallets Overview | Alchemy Wallets tooling helps developers embed or integrate wallets with minimal infrastructure. This section is intentionally basic and focuses on integration touchpoints |
| `references/wallets-gas-manager.md` | Gas Manager | Gas Manager (paymaster) enables gas sponsorship and cost control for smart wallet flows |
| `references/wallets-smart-wallets.md` | Smart Wallets | Smart wallets (account abstraction) enable programmable accounts with features like session keys, batched transactions, and gas sponsorship |
| `references/wallets-solana-notes.md` | Solana Wallet Notes | Solana wallet integration differs from EVM. Use Solana-specific tooling and RPC semantics |
| `references/wallets-supported-chains.md` | Wallet Supported Chains | Wallet tooling may support a subset of chains compared to raw RPC. Always confirm chain support before launch |
| `references/wallets-wallet-apis.md` | Wallet APIs | High-level wallet APIs enable programmatic wallet operations such as signing, transaction preparation, or account management. This guide stays minimal and focuses on integration awareness |

### Rollups
| File | Name | Short Description |
| --- | --- | --- |
| `references/rollups-overview.md` | rollups | High-level overview of Alchemy Rollups for deploying custom L2/L3 chains. Use when exploring rollup deployment options or understanding what Alchemy Rollups offers. This section is intentionally minimal as rollup deployment is not a typical API integration task |
| `references/rollups-details.md` | Rollups Overview | Alchemy Rollups provide infrastructure for teams building their own rollup chains. This section is intentionally high-level because rollup deployment typically requires a sales or solutions process rather than a purely programmatic integration |

### Recipes
| File | Name | Short Description |
| --- | --- | --- |
| `references/recipes-overview.md` | recipes | End-to-end runnable workflows that combine multiple Alchemy APIs to achieve real product goals. Includes token balances, NFT queries, transfer history, portfolio views, price feeds, transaction simulation, pending tx monitoring, and webhook setup. Use when you need a complete integration pattern, not just a single API call |
| `references/recipes-get-nft-metadata.md` | Recipe: Get NFT Metadata | Fetch NFT metadata for a token or collection using Alchemy NFT endpoints |
| `references/recipes-get-nft-ownership.md` | Recipe: Get NFT Ownership | Retrieve wallet-level NFT ownership with pagination and filtering |
| `references/recipes-get-portfolio.md` | Recipe: Get Full Portfolio | Build a consolidated wallet portfolio view across supported networks |
| `references/recipes-get-prices-current-historical.md` | Recipe: Get Current and Historical Prices | Query spot and historical token prices for analytics and UI displays |
| `references/recipes-get-token-balances.md` | Recipe: Get Token Balances | Get ERC-20 token balances for a wallet and handle paginated responses |
| `references/recipes-get-token-metadata.md` | Recipe: Get Token Metadata | Resolve token metadata (symbol, decimals, logo) for contract addresses |
| `references/recipes-get-transfers-history.md` | Recipe: Get Transfer History | Pull historical transfer activity with category and block-range filters |
| `references/recipes-simulate-transaction.md` | Recipe: Simulate a Transaction | Simulate transaction effects before submission for risk checks and UX previews |
| `references/recipes-subscribe-pending-txs.md` | Recipe: Subscribe to Pending Transactions | Stream pending transactions in real time via WebSocket subscriptions |
| `references/recipes-webhook-address-activity.md` | Recipe: Address Activity Webhook | Configure address activity webhooks and verify delivered signatures |

### Operational
| File | Name | Short Description |
| --- | --- | --- |
| `references/operational-overview.md` | operational | Operational guidance for securely and reliably integrating Alchemy APIs. Covers API key management, JWT authentication, rate limits, compute unit budgeting, monitoring, alerting, and production readiness. Use before deploying any Alchemy integration to production |
| `references/operational-alerts.md` | Alerts | Set alerts to catch rate limit issues, spikes in usage, or webhook failures |
| `references/operational-allowlists.md` | Allowlists | Allowlisting restricts API key usage to approved IPs or domains, reducing key abuse risk |
| `references/operational-auth-and-keys.md` | Auth and API Keys | Alchemy uses API keys for most products. Keep keys server-side and scope them to environments |
| `references/operational-best-practices.md` | Production Best Practices | Operational checklist for deploying Alchemy-backed services |
| `references/operational-dashboard-tools.md` | Dashboard Tools | Use the Alchemy dashboard to create apps, manage keys, track usage, and configure webhooks |
| `references/operational-jwt-and-header-auth.md` | JWT and Header-Based Auth | Some Alchemy APIs use header-based auth (e.g., JWTs or API tokens) instead of API keys in URLs. Use this for server-side integrations where you need stronger access control |
| `references/operational-pricing-and-plans.md` | Pricing and Plans | Alchemy plans are primarily based on compute units and product access. Choose a plan that matches your expected traffic and data needs |
| `references/operational-rate-limits-and-compute-units.md` | Rate Limits and Compute Units | Alchemy meters usage using compute units (CU) and enforces per-key rate limits. Plan your request patterns accordingly |
| `references/operational-request-logs.md` | Request Logs | Request logs help debug failed calls and monitor latency |
| `references/operational-roles-and-sso.md` | Roles and SSO | Team access control ensures API keys and billing settings are managed safely |
| `references/operational-sandbox.md` | Sandbox / Test Environment | Use testnets or a separate Alchemy app for safe development and QA |
| `references/operational-supported-networks.md` | Supported Networks | Alchemy supports multiple EVM and Solana networks. Always verify network availability in the dashboard for each product |

### Ecosystem
| File | Name | Short Description |
| --- | --- | --- |
| `references/ecosystem-overview.md` | ecosystem | Popular open-source libraries that pair well with Alchemy for building crypto applications. Covers EVM tools (viem, ethers, web3.js, wagmi, RainbowKit, Hardhat, Foundry) and Solana tools (solana/web3.js, spl-token, Anchor, Metaplex). Use when choosing or configuring a client library for your Alchemy integration |
| `references/ecosystem-anchor.md` | Anchor | Anchor is a Solana framework for building programs with a higher-level Rust and TypeScript SDK |
| `references/ecosystem-ethers.md` | Ethers.js | Ethers.js is a widely used Ethereum library for wallets, providers, and contract interactions |
| `references/ecosystem-foundry.md` | Foundry | Foundry is a fast, Rust-based Ethereum toolchain for testing and deployment |
| `references/ecosystem-hardhat.md` | Hardhat | Hardhat is a popular Ethereum development environment for compiling, testing, and deploying contracts |
| `references/ecosystem-metaplex.md` | Metaplex | Metaplex provides NFT standards and tooling on Solana, including metadata and token standards |
| `references/ecosystem-rainbowkit.md` | RainbowKit | RainbowKit is a wallet connection UI kit commonly used with wagmi |
| `references/ecosystem-solana-web3js.md` | @solana/web3.js | The primary JavaScript library for Solana RPC, transactions, and accounts |
| `references/ecosystem-spl-token.md` | SPL Token | SPL Token is the standard token program on Solana and includes tools for minting and token account management |
| `references/ecosystem-viem.md` | Viem | Viem is a modern TypeScript Ethereum client library with strong types and a functional API |
| `references/ecosystem-wagmi.md` | wagmi | wagmi provides React hooks for Ethereum, commonly used with wallet connectors and UI kits |
| `references/ecosystem-web3js.md` | Web3.js | Web3.js is a long-standing Ethereum JavaScript library for providers and contracts |

## Official Links
- [Developer docs](https://www.alchemy.com/docs)
- [Get Started guide](https://www.alchemy.com/docs/get-started)
- [Create a free API key](https://dashboard.alchemy.com)

---

## 中文说明

# AI + Alchemy API 集成指南

## 概述
这是一份面向 AI 智能体、使用 API key 集成 Alchemy API 的自包含指南。仅凭本文件即可完成一个基础集成。需要深入细节、边界情况和高级工作流时，请参阅各参考文件。

## 发起任何请求之前

1. 检查 `$ALCHEMY_API_KEY` 是否已设置（例如 `echo $ALCHEMY_API_KEY`）。
2. 若**未设置**，不要继续使用带 API key 的 URL。**请改用 `agentic-gateway` 技能** —— 它无需 API key。
3. 若已设置，使用下方的 Base URLs + Auth 表。

## 先做这一步
1. 用下方的 Endpoint Selector 选择合适的产品。
2. 使用 Base URLs + Auth 表获取正确的端点和请求头。
3. 复制一个 Quickstart 示例，先在测试网上测试。

## Base URLs + Auth（速查表）
| 产品 | Base URL | 认证 | 备注 |
| --- | --- | --- | --- |
| Ethereum RPC (HTTPS) | `https://eth-mainnet.g.alchemy.com/v2/$ALCHEMY_API_KEY` | URL 中的 API key | 标准 EVM 读写。 |
| Ethereum RPC (WSS) | `wss://eth-mainnet.g.alchemy.com/v2/$ALCHEMY_API_KEY` | URL 中的 API key | 订阅与实时。 |
| Base RPC (HTTPS) | `https://base-mainnet.g.alchemy.com/v2/$ALCHEMY_API_KEY` | URL 中的 API key | EVM L2。 |
| Base RPC (WSS) | `wss://base-mainnet.g.alchemy.com/v2/$ALCHEMY_API_KEY` | URL 中的 API key | 订阅与实时。 |
| Arbitrum RPC (HTTPS) | `https://arb-mainnet.g.alchemy.com/v2/$ALCHEMY_API_KEY` | URL 中的 API key | EVM L2。 |
| Arbitrum RPC (WSS) | `wss://arb-mainnet.g.alchemy.com/v2/$ALCHEMY_API_KEY` | URL 中的 API key | 订阅与实时。 |
| BNB RPC (HTTPS) | `https://bnb-mainnet.g.alchemy.com/v2/$ALCHEMY_API_KEY` | URL 中的 API key | EVM L1。 |
| BNB RPC (WSS) | `wss://bnb-mainnet.g.alchemy.com/v2/$ALCHEMY_API_KEY` | URL 中的 API key | 订阅与实时。 |
| Solana RPC (HTTPS) | `https://solana-mainnet.g.alchemy.com/v2/$ALCHEMY_API_KEY` | URL 中的 API key | Solana JSON-RPC。 |
| Solana Yellowstone gRPC | `https://solana-mainnet.g.alchemy.com` | `X-Token: $ALCHEMY_API_KEY` | gRPC 流式传输（Yellowstone）。 |
| NFT API | `https://<network>.g.alchemy.com/nft/v3/$ALCHEMY_API_KEY` | URL 中的 API key | NFT 持有情况与元数据。 |
| Prices API | `https://api.g.alchemy.com/prices/v1/$ALCHEMY_API_KEY` | URL 中的 API key | 按符号或地址查询价格。 |
| Portfolio API | `https://api.g.alchemy.com/data/v1/$ALCHEMY_API_KEY` | URL 中的 API key | 多链钱包视图。 |
| Notify API | `https://dashboard.alchemy.com/api` | `X-Alchemy-Token: <ALCHEMY_NOTIFY_AUTH_TOKEN>` | 在控制台生成 token。 |

## Endpoint Selector（高频任务）
| 你需要 | 使用 | 技能 / 文件 |
| --- | --- | --- |
| EVM 读/写 | JSON-RPC `eth_*` | `references/node-json-rpc.md` |
| 实时事件 | `eth_subscribe` | `references/node-websocket-subscriptions.md` |
| Token 余额 | `alchemy_getTokenBalances` | `references/data-token-api.md` |
| Token 元数据 | `alchemy_getTokenMetadata` | `references/data-token-api.md` |
| 转账历史 | `alchemy_getAssetTransfers` | `references/data-transfers-api.md` |
| NFT 持有情况 | `GET /getNFTsForOwner` | `references/data-nft-api.md` |
| NFT 元数据 | `GET /getNFTMetadata` | `references/data-nft-api.md` |
| 价格（现价） | `GET /tokens/by-symbol` | `references/data-prices-api.md` |
| 价格（历史） | `POST /tokens/historical` | `references/data-prices-api.md` |
| Portfolio（多链） | `POST /assets/*/by-address` | `references/data-portfolio-apis.md` |
| 模拟交易 | `alchemy_simulateAssetChanges` | `references/data-simulation-api.md` |
| 创建 webhook | `POST /create-webhook` | `references/webhooks-details.md` |
| Solana NFT 数据 | `getAssetsByOwner` (DAS) | `references/solana-das-api.md` |

## 单文件 Quickstart（复制/粘贴）

> **没有 API key？** 请改用 `agentic-gateway` 技能。把带 API key 的 URL 替换为 `https://x402.alchemy.com/rpc/eth-mainnet`，并加上 `Authorization: SIWE <token>`。配置方式见 `agentic-gateway` 技能。

### EVM JSON-RPC（读取）
```bash
curl -s https://eth-mainnet.g.alchemy.com/v2/$ALCHEMY_API_KEY \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"eth_blockNumber","params":[]}'
```

### Token 余额
```bash
curl -s https://eth-mainnet.g.alchemy.com/v2/$ALCHEMY_API_KEY \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"alchemy_getTokenBalances","params":["0x00000000219ab540356cbb839cbe05303d7705fa"]}'
```

### 转账历史
```bash
curl -s https://eth-mainnet.g.alchemy.com/v2/$ALCHEMY_API_KEY \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"alchemy_getAssetTransfers","params":[{"fromBlock":"0x0","toBlock":"latest","toAddress":"0x00000000219ab540356cbb839cbe05303d7705fa","category":["erc20"],"withMetadata":true,"maxCount":"0x3e8"}]}'
```

### NFT 持有情况
```bash
curl -s "https://eth-mainnet.g.alchemy.com/nft/v3/$ALCHEMY_API_KEY/getNFTsForOwner?owner=0x00000000219ab540356cbb839cbe05303d7705fa"
```

### 价格（现价）
```bash
curl -s "https://api.g.alchemy.com/prices/v1/$ALCHEMY_API_KEY/tokens/by-symbol?symbols=ETH&symbols=USDC"
```

### 价格（历史）
```bash
curl -s -X POST "https://api.g.alchemy.com/prices/v1/$ALCHEMY_API_KEY/tokens/historical" \
  -H "Content-Type: application/json" \
  -d '{"symbol":"ETH","startTime":"2024-01-01T00:00:00Z","endTime":"2024-01-02T00:00:00Z"}'
```

### 创建 Notify Webhook
```bash
curl -s -X POST "https://dashboard.alchemy.com/api/create-webhook" \
  -H "Content-Type: application/json" \
  -H "X-Alchemy-Token: $ALCHEMY_NOTIFY_AUTH_TOKEN" \
  -d '{"network":"ETH_MAINNET","webhook_type":"ADDRESS_ACTIVITY","webhook_url":"https://example.com/webhook","addresses":["0x00000000219ab540356cbb839cbe05303d7705fa"]}'
```

### 校验 Webhook 签名（Node）
```ts
import crypto from "crypto";

export function verify(rawBody: string, signature: string, secret: string) {
  const hmac = crypto.createHmac("sha256", secret).update(rawBody).digest("hex");
  return crypto.timingSafeEqual(Buffer.from(hmac), Buffer.from(signature));
}
```

## 网络命名规则
- Data API 与 JSON-RPC 使用小写网络枚举，如 `eth-mainnet`。
- Notify API 使用大写枚举，如 `ETH_MAINNET`。

## 分页 + 限制（速查表）
| 端点 | 限制 | 备注 |
| --- | --- | --- |
| `alchemy_getTokenBalances` | `maxCount` <= 100 | 使用 `pageKey` 分页。 |
| `alchemy_getAssetTransfers` | `maxCount` 默认 `0x3e8` | 使用 `pageKey` 分页。 |
| Portfolio token 余额 | 3 个 address/network 对，共 20 个网络 | 支持 `pageKey`。 |
| Portfolio NFTs | 2 个 address/network 对，每个 15 个网络 | 支持 `pageKey`。 |
| 按地址查价 | 25 个地址，3 个网络 | POST body 中 `addresses[]`。 |
| 交易历史（beta） | 1 个 address/network 对，2 个网络 | 仅限 ETH 与 BASE 主网。 |

## 常用 Token 地址
| Token | 链 | 地址 |
| --- | --- | --- |
| ETH | ethereum | `0x0000000000000000000000000000000000000000` |
| WETH | ethereum | `0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2` |
| USDC | ethereum | `0xA0b86991c6218b36c1d19d4a2e9eb0ce3606eB48` |
| USDC | base | `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913` |

## 失败模式 + 重试
- HTTP `429` 表示触发速率限制。使用带抖动的指数退避。
- JSON-RPC 错误即使在 HTTP 200 时也会出现在 `error` 字段中。
- 失败后使用 `pageKey` 恢复分页。
- 重连时对 websocket 事件去重。

## 技能地图

### Node
| 文件 | 名称 | 简要说明 |
| --- | --- | --- |
| `references/node-overview.md` | node-apis | 通过 Alchemy 节点端点为 EVM 链提供核心 JSON-RPC 和 WebSocket API，外加 Debug/Trace 及实用方法。当构建需要标准 RPC 调用、实时订阅、增强型 Alchemy 方法或执行级追踪的 EVM 集成时使用 |
| `references/node-debug-api.md` | Debug API | Debug 方法为一笔交易或调用提供执行级追踪。用于模拟、gas 分析和内部调用检查 |
| `references/node-enhanced-apis.md` | Enhanced APIs (Alchemy RPC Extensions) | Alchemy 提供增强型 JSON-RPC 方法（以 `alchemy_` 为前缀），无需手动扫描日志即可获得已索引的高级数据 |
| `references/node-json-rpc.md` | JSON-RPC (EVM) | 使用 Alchemy 的 EVM JSON-RPC 端点进行标准区块链读写（如 `eth_call`、`eth_getLogs`、`eth_sendRawTransaction`）。这是任何 EVM 集成的基础 |
| `references/node-trace-api.md` | Trace API | Trace API 暴露交易和区块的内部调用数据与状态变化。适用于分析与审计 |
| `references/node-utility-api.md` | Utility API | 便捷的 RPC 方法，减少诸如批量获取交易回执等常见任务的往返次数 |
| `references/node-websocket-subscriptions.md` | WebSocket Subscriptions | 使用 WebSocket 无需轮询即可获取实时区块链事件。最适合待处理交易、新区块和日志 |

### Data
| 文件 | 名称 | 简要说明 |
| --- | --- | --- |
| `references/data-overview.md` | data-apis | 用于资产发现、钱包分析、转账历史、NFT 数据和代币定价的高级 Alchemy API。当你需要已索引的区块链数据而非原始 RPC 日志扫描时使用，包括 token 余额、NFT 持有、portfolio 视图、价格源和交易模拟 |
| `references/data-nft-api.md` | NFT API | 通过 Alchemy 的 NFT REST API 查询 NFT 持有情况、元数据、合集及合约级信息 |
| `references/data-portfolio-apis.md` | Portfolio APIs | Portfolio API 在单次请求中跨多个网络提供整合的钱包视图（token、NFT 和交易历史） |
| `references/data-prices-api.md` | Prices API | 使用 Alchemy 的 Prices API 查询当前与历史 token 价格 |
| `references/data-simulation-api.md` | Simulation API | 在链上提交前模拟交易。用于安全检查和用户预览 |
| `references/data-token-api.md` | Token API | 无需手动调用合约即可获取 token 余额、元数据和授权额度。Token API 方法以 Alchemy JSON-RPC 方法形式暴露 |
| `references/data-transfers-api.md` | Transfers API | 无需手动扫描日志即可查询 ERC-20/721/1155 及原生转账的历史记录 |

### Webhooks
| 文件 | 名称 | 简要说明 |
| --- | --- | --- |
| `references/webhooks-overview.md` | webhooks | 通过 Alchemy Notify API 以推送方式投递区块链事件。当你需要地址活动、NFT 转账或自定义链上事件的实时通知而非轮询时使用。涵盖 webhook 创建、负载格式、签名校验和过滤 |
| `references/webhooks-address-activity.md` | Address Activity Webhooks | 地址活动 webhook 会在指定地址发送或接收资产时通知你 |
| `references/webhooks-custom-webhooks.md` | Custom Webhooks (GraphQL) | 自定义 webhook 允许使用 Alchemy 托管的 GraphQL 查询进行灵活的事件过滤 |
| `references/webhooks-details.md` | Webhooks Overview (Notify) | Notify webhook 将区块链事件推送到你的服务器，免去轮询。非常适合近实时管道 |
| `references/webhooks-nft-activity.md` | NFT Activity Webhooks | 接收指定合约或合集的 NFT 转账、铸造和销毁通知 |
| `references/webhooks-verify-signatures.md` | Verify Webhook Signatures | 始终校验 webhook 签名，以确保负载真实且未被篡改 |
| `references/webhooks-webhook-payloads.md` | Webhook Payloads | Webhook 负载包含事件元数据及事件特定字段。将其视为不可信输入并仔细校验 |
| `references/webhooks-webhook-types.md` | Webhook Types | Webhook 类型决定你接收哪些事件以及如何过滤 |

### Solana
| 文件 | 名称 | 简要说明 |
| --- | --- | --- |
| `references/solana-overview.md` | solana | Solana 专用 API，包括标准 JSON-RPC、用于 NFT 和压缩资产的 Digital Asset Standard (DAS) 以及钱包集成。当构建需要 RPC 访问、NFT/资产查询或 Solana 钱包工具的 Solana 应用时使用。高吞吐流式传输请参阅 yellowstone-grpc 技能 |
| `references/solana-das-api.md` | Solana DAS (Digital Asset Standard) API | DAS 提供对 Solana NFT 和压缩资产数据的规范化访问 |
| `references/solana-grpc-best-practices.md` | Yellowstone Best Practices | 让 Yellowstone 消费者保持可靠高效的实用指引 |
| `references/solana-grpc-details.md` | Yellowstone gRPC Overview | Yellowstone gRPC 为区块、交易、账户和 slot 提供高吞吐 Solana 数据流。用于大规模实时索引 |
| `references/solana-grpc-examples.md` | Yellowstone Examples | 连接和订阅的最小示例。具体客户端取决于你的 gRPC 技术栈 |
| `references/solana-grpc-overview.md` | yellowstone-grpc | 通过 Yellowstone gRPC 实现高吞吐 Solana 事件流。当你需要大规模近实时的区块、交易、账户或 slot 流时使用。涵盖订阅配置、过滤、背压处理和重连策略 |
| `references/solana-grpc-subscribe-accounts.md` | Subscribe Accounts | 账户流在账户状态变化时投递更新 |
| `references/solana-grpc-subscribe-blocks.md` | Subscribe Blocks | 区块流提供含交易和元数据的完整区块数据 |
| `references/solana-grpc-subscribe-request.md` | Subscribe Request | 订阅请求配置你想从 Yellowstone 获取的流和过滤条件 |
| `references/solana-grpc-subscribe-slots.md` | Subscribe Slots | slot 更新提供心跳式更新，可用于跟踪链进度 |
| `references/solana-grpc-subscribe-transactions.md` | Subscribe Transactions | 交易流近实时投递原始或解码后的交易数据 |
| `references/solana-rpc.md` | Solana JSON-RPC | 用于账户、程序和交易数据的标准 Solana JSON-RPC 端点 |
| `references/solana-wallets.md` | Solana Wallet Integration | 集成 Solana 钱包及签署交易的高级指引 |

### Wallets
| 文件 | 名称 | 简要说明 |
| --- | --- | --- |
| `references/wallets-overview.md` | wallets | Alchemy Wallets 及智能钱包工具的集成指南，包括 Account Kit、账户抽象、bundler、gas manager 和 paymaster。当构建钱包引导流程、赞助 gas 或将智能钱包集成到应用时使用 |
| `references/wallets-account-kit.md` | Account Kit | Account Kit 是 Alchemy 用于引导用户和管理钱包 UX 的钱包 SDK。用于嵌入式钱包流程或无缝认证 |
| `references/wallets-bundler.md` | Bundler | bundler 聚合并提交账户抽象的 user operation。集成智能钱包时使用 |
| `references/wallets-details.md` | Wallets Overview | Alchemy Wallets 工具帮助开发者以最小基础设施嵌入或集成钱包。本节刻意保持基础，聚焦集成接触点 |
| `references/wallets-gas-manager.md` | Gas Manager | Gas Manager（paymaster）为智能钱包流程提供 gas 赞助和成本控制 |
| `references/wallets-smart-wallets.md` | Smart Wallets | 智能钱包（账户抽象）支持可编程账户，具备会话密钥、批量交易和 gas 赞助等特性 |
| `references/wallets-solana-notes.md` | Solana Wallet Notes | Solana 钱包集成不同于 EVM。请使用 Solana 专用工具和 RPC 语义 |
| `references/wallets-supported-chains.md` | Wallet Supported Chains | 钱包工具支持的链可能是原始 RPC 的子集。上线前务必确认链支持情况 |
| `references/wallets-wallet-apis.md` | Wallet APIs | 高级钱包 API 支持以编程方式进行钱包操作，如签名、交易准备或账户管理。本指南保持精简，聚焦集成认知 |

### Rollups
| 文件 | 名称 | 简要说明 |
| --- | --- | --- |
| `references/rollups-overview.md` | rollups | 用于部署自定义 L2/L3 链的 Alchemy Rollups 高层概览。当探索 rollup 部署选项或了解 Alchemy Rollups 提供的能力时使用。本节刻意精简，因为 rollup 部署并非典型的 API 集成任务 |
| `references/rollups-details.md` | Rollups Overview | Alchemy Rollups 为构建自有 rollup 链的团队提供基础设施。本节刻意保持高层，因为 rollup 部署通常需要销售或解决方案流程，而非纯编程式集成 |

### Recipes
| 文件 | 名称 | 简要说明 |
| --- | --- | --- |
| `references/recipes-overview.md` | recipes | 端到端可运行的工作流，组合多个 Alchemy API 以实现真实产品目标。包括 token 余额、NFT 查询、转账历史、portfolio 视图、价格源、交易模拟、待处理交易监控和 webhook 设置。当你需要完整的集成范式而非单次 API 调用时使用 |
| `references/recipes-get-nft-metadata.md` | Recipe: Get NFT Metadata | 使用 Alchemy NFT 端点获取某个 token 或合集的 NFT 元数据 |
| `references/recipes-get-nft-ownership.md` | Recipe: Get NFT Ownership | 带分页和过滤地检索钱包级 NFT 持有情况 |
| `references/recipes-get-portfolio.md` | Recipe: Get Full Portfolio | 跨支持的网络构建整合的钱包 portfolio 视图 |
| `references/recipes-get-prices-current-historical.md` | Recipe: Get Current and Historical Prices | 为分析和 UI 展示查询现价及历史 token 价格 |
| `references/recipes-get-token-balances.md` | Recipe: Get Token Balances | 获取钱包的 ERC-20 token 余额并处理分页响应 |
| `references/recipes-get-token-metadata.md` | Recipe: Get Token Metadata | 为合约地址解析 token 元数据（符号、小数位、logo） |
| `references/recipes-get-transfers-history.md` | Recipe: Get Transfer History | 带类别和区块范围过滤地拉取历史转账活动 |
| `references/recipes-simulate-transaction.md` | Recipe: Simulate a Transaction | 在提交前模拟交易效果，用于风险检查和 UX 预览 |
| `references/recipes-subscribe-pending-txs.md` | Recipe: Subscribe to Pending Transactions | 通过 WebSocket 订阅实时流式接收待处理交易 |
| `references/recipes-webhook-address-activity.md` | Recipe: Address Activity Webhook | 配置地址活动 webhook 并校验投递的签名 |

### Operational
| 文件 | 名称 | 简要说明 |
| --- | --- | --- |
| `references/operational-overview.md` | operational | 安全可靠地集成 Alchemy API 的运维指引。涵盖 API key 管理、JWT 认证、速率限制、计算单元预算、监控、告警和生产就绪。在将任何 Alchemy 集成部署到生产前使用 |
| `references/operational-alerts.md` | Alerts | 设置告警以捕捉速率限制问题、用量激增或 webhook 失败 |
| `references/operational-allowlists.md` | Allowlists | 白名单将 API key 的使用限制为已批准的 IP 或域名，降低 key 被滥用的风险 |
| `references/operational-auth-and-keys.md` | Auth and API Keys | Alchemy 大多数产品使用 API key。请将 key 保留在服务端，并按环境限定其范围 |
| `references/operational-best-practices.md` | Production Best Practices | 部署 Alchemy 支撑服务的运维清单 |
| `references/operational-dashboard-tools.md` | Dashboard Tools | 使用 Alchemy 控制台创建应用、管理 key、跟踪用量和配置 webhook |
| `references/operational-jwt-and-header-auth.md` | JWT and Header-Based Auth | 某些 Alchemy API 使用基于请求头的认证（如 JWT 或 API token）而非 URL 中的 API key。在需要更强访问控制的服务端集成中使用 |
| `references/operational-pricing-and-plans.md` | Pricing and Plans | Alchemy 套餐主要基于计算单元和产品访问权限。选择与预期流量和数据需求匹配的套餐 |
| `references/operational-rate-limits-and-compute-units.md` | Rate Limits and Compute Units | Alchemy 以计算单元（CU）计量用量，并对每个 key 实施速率限制。请据此规划请求模式 |
| `references/operational-request-logs.md` | Request Logs | 请求日志有助于调试失败的调用并监控延迟 |
| `references/operational-roles-and-sso.md` | Roles and SSO | 团队访问控制确保 API key 和计费设置得到安全管理 |
| `references/operational-sandbox.md` | Sandbox / Test Environment | 使用测试网或单独的 Alchemy 应用进行安全的开发与 QA |
| `references/operational-supported-networks.md` | Supported Networks | Alchemy 支持多个 EVM 和 Solana 网络。请始终在控制台中为每个产品确认网络可用性 |

### Ecosystem
| 文件 | 名称 | 简要说明 |
| --- | --- | --- |
| `references/ecosystem-overview.md` | ecosystem | 与 Alchemy 搭配良好、用于构建加密应用的流行开源库。涵盖 EVM 工具（viem、ethers、web3.js、wagmi、RainbowKit、Hardhat、Foundry）和 Solana 工具（solana/web3.js、spl-token、Anchor、Metaplex）。在为 Alchemy 集成选择或配置客户端库时使用 |
| `references/ecosystem-anchor.md` | Anchor | Anchor 是用于构建 Solana 程序的框架，提供更高级的 Rust 和 TypeScript SDK |
| `references/ecosystem-ethers.md` | Ethers.js | Ethers.js 是广泛使用的以太坊库，用于钱包、provider 和合约交互 |
| `references/ecosystem-foundry.md` | Foundry | Foundry 是一个快速、基于 Rust 的以太坊工具链，用于测试和部署 |
| `references/ecosystem-hardhat.md` | Hardhat | Hardhat 是流行的以太坊开发环境，用于编译、测试和部署合约 |
| `references/ecosystem-metaplex.md` | Metaplex | Metaplex 在 Solana 上提供 NFT 标准和工具，包括元数据和代币标准 |
| `references/ecosystem-rainbowkit.md` | RainbowKit | RainbowKit 是常与 wagmi 配合使用的钱包连接 UI 套件 |
| `references/ecosystem-solana-web3js.md` | @solana/web3.js | 用于 Solana RPC、交易和账户的主要 JavaScript 库 |
| `references/ecosystem-spl-token.md` | SPL Token | SPL Token 是 Solana 上的标准代币程序，包含铸造和代币账户管理工具 |
| `references/ecosystem-viem.md` | Viem | Viem 是现代 TypeScript 以太坊客户端库，具备强类型和函数式 API |
| `references/ecosystem-wagmi.md` | wagmi | wagmi 为以太坊提供 React hooks，常与钱包连接器和 UI 套件配合使用 |
| `references/ecosystem-web3js.md` | Web3.js | Web3.js 是历史悠久的以太坊 JavaScript 库，用于 provider 和合约 |

## 官方链接
- [开发者文档](https://www.alchemy.com/docs)
- [入门指南](https://www.alchemy.com/docs/get-started)
- [创建免费 API key](https://dashboard.alchemy.com)
