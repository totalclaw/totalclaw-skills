---
name: lifi
description: v4 - 使用 LI.FI API 进行跨链和同链交换、桥接和合约调用。在引用路由、验证链/代币、构建交易请求和跟踪状态时使用。
description_en: "v4 - Use LI.FI API for cross-chain and same-chain exchanges, bridging and contract calls. Used when referencing routes, validating chains/tokens, building transaction requests, and tracking status."
description_ar: "الإصدار 4 - استخدم LI.FI API للتبادلات عبر السلسلة ونفس السلسلة، ومكالمات التجسير والعقود. يُستخدم عند الرجوع إلى المسارات والتحقق من صحة السلاسل/الرموز المميزة وبناء طلبات المعاملات وحالة التتبع."
description_ms: "v4 - Gunakan LI.FI API untuk pertukaran merentas rantaian dan dalam rantaian, jambatan dan panggilan kontrak. Gunakan semasa merujuk laluan, mengesahkan rantaian/token, membina permintaan transaksi dan menjejak status."
description_vi: "v4 - Sử dụng LI.FI API để hoán đổi chuỗi chéo và cùng chuỗi, cầu nối và gọi hợp đồng. Dùng khi tham chiếu tuyến đường, xác minh chuỗi/token, xây dựng yêu cầu giao dịch và theo dõi trạng thái."
homepage: https://docs.li.fi/
metadata:
  {
    "openclaw":
      {
        "emoji": "🔁",
        "requires": { "env": ["LIFI_API_KEY"] },
        "primaryEnv": "LIFI_API_KEY",
      },
  }
---

# LI.FI Agent Skill

## CRITICAL RULES (read first)
1. ONLY use `curl` to call the LI.FI API. NEVER use `web_search`, `web_fetch`, or any other tool.
2. ONLY use the endpoints documented below. Do NOT guess or invent URLs.
3. Base URL is `https://li.quest/v1/`. No other base URL.
4. ALWAYS include auth header: `"x-lifi-api-key: $LIFI_API_KEY"` (double quotes, dollar sign — shell expands it).
5. ALWAYS tell the user the quote is provided by LI.FI.
6. **Default slippage: 10% (0.10).** If the user has a custom slippage in their strategy (via `defi_get_strategy`), use that instead. The agent can also adjust dynamically per-transaction if the user requests it.
7. Default deadline: 10 minutes.
8. ALWAYS add `&skipSimulation=true` to all `/v1/quote` requests. Our EIP-7702 delegated wallets have on-chain code that breaks LI.FI's simulation.
9. NEVER construct ERC-20 approve calldata (hex) yourself. ALWAYS use the `defi_approve` or `defi_approve_and_send` tools.
10. **ALL swaps, bridges, and DeFi token operations MUST go through LI.FI.** No exceptions. No manual DEX interactions.

## Transaction Links

After every transaction broadcast, **always** provide a clickable block explorer link:
- EVM: `[View tx](https://basescan.org/tx/0xHASH)` — use the correct explorer (etherscan.io, basescan.org, arbiscan.io, polygonscan.com, optimistic.etherscan.io)
- Sui: `[View tx](https://suiscan.xyz/txblock/{txDigest})`

## Sui

- **Sui chain ID: `9270000000000000`**. Use this for `fromChain` and `toChain` in LI.FI quote requests when the user wants Sui (e.g. `fromChain=9270000000000000&toChain=9270000000000000` for same-chain Sui swap).
- LI.FI supports **Sui** for same-chain swaps and bridging to/from EVM and Solana.
- For Sui quotes, use the user's **suiAddress** from `defi_get_wallet` as `fromAddress`.
- **Execute Sui quotes with `defi_send_sui_transaction`** — pass the transaction bytes (hex) from the LI.FI quote. Do **not** use `defi_send_transaction` or `defi_approve_and_send` for Sui.
- Sui does not use ERC-20 approvals; there is no approval step for Sui swaps.

## Endpoints

### GET /v1/chains — List supported chains

```bash
curl -s --request GET \
  --url https://li.quest/v1/chains \
  --header "x-lifi-api-key: $LIFI_API_KEY"
```

Use for: listing chains, testing connectivity. If user asks for a test, use this.

### GET /v1/tokens — List tokens on chains

```bash
curl -s --request GET \
  --url 'https://li.quest/v1/tokens?chains=8453' \
  --header "x-lifi-api-key: $LIFI_API_KEY"
```

Params: `chains` (comma-separated chain IDs).

### GET /v1/quote — Get swap/bridge quote with tx data

```bash
curl -s --request GET \
  --url 'https://li.quest/v1/quote?fromChain=8453&toChain=8453&fromToken=ETH&toToken=USDC&fromAddress=0xYOUR_ADDRESS&fromAmount=100000000000000&slippage=0.10&skipSimulation=true' \
  --header "x-lifi-api-key: $LIFI_API_KEY"
```

Params: `fromChain`, `toChain`, `fromToken`, `toToken`, `fromAddress`, `toAddress` (optional), `fromAmount` (in wei), `slippage` (decimal, e.g. 0.10 = 10%), `skipSimulation=true` (ALWAYS include).

Returns: `estimate` (with `toAmount`, `toAmountMin`, `approvalAddress`) and `transactionRequest` (ready for wallet submission).

After presenting a quote to the user, always include the estimated output amount, fees, and slippage. Get the user's wallet address with `defi_get_wallet` and use it as `fromAddress` in the quote.

#### Executing the quote

**Check if ERC-20 approval is needed:** If the quote's `transactionRequest.value` is `"0x0"` AND `estimate.approvalAddress` exists, the swap/bridge is using an ERC-20 token that needs approval first.

- **If approval IS needed:** Use `defi_approve_and_send` with:
  - `token`: the `action.fromToken.address` from the quote
  - `spender`: the `estimate.approvalAddress` from the quote
  - `approveAmount`: the `action.fromAmount` from the quote (or omit for unlimited)
  - `to`, `value`, `data`, `gasLimit`: from the quote's `transactionRequest`

- **If approval is NOT needed** (native ETH swap, value > 0x0): Use `defi_send_transaction` with the quote's `transactionRequest` fields: **to, value, data, chainId, and gasLimit** (ALWAYS pass `gasLimit` from the quote).

**NEVER construct approve calldata hex yourself.** The `defi_approve` and `defi_approve_and_send` tools handle ABI encoding correctly.

**Sui:** For quotes where `fromChain` or `toChain` is Sui, use `defi_send_sui_transaction` with the quote's transaction bytes. No approval step.

### POST /v1/advanced/routes — Get multiple route options

```bash
curl -s --request POST \
  --url https://li.quest/v1/advanced/routes \
  --header 'Content-Type: application/json' \
  --header "x-lifi-api-key: $LIFI_API_KEY" \
  --data '{
  "fromChainId": 8453,
  "fromAmount": "100000000000000",
  "fromTokenAddress": "0x0000000000000000000000000000000000000000",
  "toChainId": 8453,
  "toTokenAddress": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",
  "options": {
    "slippage": 0.10,
    "order": "RECOMMENDED"
  }
}'
```

### POST /v1/quote/contractCalls — Multi-step contract calls (BETA)

```bash
curl -s --request POST \
  --url https://li.quest/v1/quote/contractCalls \
  --header 'Content-Type: application/json' \
  --header "x-lifi-api-key: $LIFI_API_KEY" \
  --data '{
  "fromChain": 10,
  "fromToken": "0x4200000000000000000000000000000000000042",
  "fromAddress": "0xYOUR_ADDRESS",
  "toChain": 1,
  "toToken": "ETH",
  "toAmount": "100000000000001",
  "contractCalls": []
}'
```

### GET /v1/status — Check transfer status

```bash
curl -s --request GET \
  --url 'https://li.quest/v1/status?txHash=0xYOUR_TX_HASH&fromChain=8453' \
  --header "x-lifi-api-key: $LIFI_API_KEY"
```

Pass `fromChain` to speed up the lookup.

### GET /v1/tools — List available bridges and exchanges

```bash
curl -s --request GET \
  --url 'https://li.quest/v1/tools?chains=8453' \
  --header "x-lifi-api-key: $LIFI_API_KEY"
```

## Docs
- LLM docs: https://docs.li.fi/llms.txt
- OpenAPI: https://gist.githubusercontent.com/kenny-io/7fede47200a757195000bfbe14c5baee/raw/725cf9d4a6920d5b930925b0412d766aa53c701c/lifi-openapi.yaml

---

## 中文说明

# LI.FI 代理技能

## 关键规则（请先阅读）
1. 只能使用 `curl` 调用 LI.FI API。绝不要使用 `web_search`、`web_fetch` 或任何其他工具。
2. 只能使用下方文档中的端点。不要猜测或自行编造 URL。
3. 基础 URL 是 `https://li.quest/v1/`。没有其他基础 URL。
4. 始终包含认证头：`"x-lifi-api-key: $LIFI_API_KEY"`（双引号、美元符号 — 由 shell 展开）。
5. 始终告知用户该报价由 LI.FI 提供。
6. **默认滑点：10%（0.10）。** 如果用户在其策略中设置了自定义滑点（通过 `defi_get_strategy`），则改用该值。如果用户请求，代理也可以按交易动态调整。
7. 默认截止时间：10 分钟。
8. 始终在所有 `/v1/quote` 请求中添加 `&skipSimulation=true`。我们的 EIP-7702 委托钱包具有会破坏 LI.FI 模拟的链上代码。
9. 绝不要自行构造 ERC-20 approve calldata（hex）。始终使用 `defi_approve` 或 `defi_approve_and_send` 工具。
10. **所有交换、桥接和 DeFi 代币操作都必须通过 LI.FI。** 没有例外。不进行手动 DEX 交互。

## 交易链接

每次交易广播后，**始终**提供可点击的区块浏览器链接：
- EVM: `[View tx](https://basescan.org/tx/0xHASH)` — 使用正确的浏览器（etherscan.io、basescan.org、arbiscan.io、polygonscan.com、optimistic.etherscan.io）
- Sui: `[View tx](https://suiscan.xyz/txblock/{txDigest})`

## Sui

- **Sui 链 ID：`9270000000000000`**。当用户想要 Sui 时，在 LI.FI 报价请求中将其用于 `fromChain` 和 `toChain`（例如同链 Sui 交换使用 `fromChain=9270000000000000&toChain=9270000000000000`）。
- LI.FI **支持 Sui** 的同链交换以及与 EVM 和 Solana 之间的桥接。
- 对于 Sui 报价，使用来自 `defi_get_wallet` 的用户 **suiAddress** 作为 `fromAddress`。
- **使用 `defi_send_sui_transaction` 执行 Sui 报价** — 传入来自 LI.FI 报价的交易字节（hex）。对 Sui **不要**使用 `defi_send_transaction` 或 `defi_approve_and_send`。
- Sui 不使用 ERC-20 授权；Sui 交换没有授权步骤。

## 端点

### GET /v1/chains — 列出支持的链

```bash
curl -s --request GET \
  --url https://li.quest/v1/chains \
  --header "x-lifi-api-key: $LIFI_API_KEY"
```

用于：列出链、测试连通性。如果用户请求测试，使用此端点。

### GET /v1/tokens — 列出链上的代币

```bash
curl -s --request GET \
  --url 'https://li.quest/v1/tokens?chains=8453' \
  --header "x-lifi-api-key: $LIFI_API_KEY"
```

参数：`chains`（以逗号分隔的链 ID）。

### GET /v1/quote — 获取带交易数据的交换/桥接报价

```bash
curl -s --request GET \
  --url 'https://li.quest/v1/quote?fromChain=8453&toChain=8453&fromToken=ETH&toToken=USDC&fromAddress=0xYOUR_ADDRESS&fromAmount=100000000000000&slippage=0.10&skipSimulation=true' \
  --header "x-lifi-api-key: $LIFI_API_KEY"
```

参数：`fromChain`、`toChain`、`fromToken`、`toToken`、`fromAddress`、`toAddress`（可选）、`fromAmount`（以 wei 为单位）、`slippage`（小数，例如 0.10 = 10%）、`skipSimulation=true`（始终包含）。

返回：`estimate`（含 `toAmount`、`toAmountMin`、`approvalAddress`）和 `transactionRequest`（可直接用于钱包提交）。

向用户展示报价后，始终包含预估输出金额、费用和滑点。使用 `defi_get_wallet` 获取用户的钱包地址，并将其用作报价中的 `fromAddress`。

#### 执行报价

**检查是否需要 ERC-20 授权：** 如果报价的 `transactionRequest.value` 为 `"0x0"` 且 `estimate.approvalAddress` 存在，则该交换/桥接使用了需要先授权的 ERC-20 代币。

- **如果需要授权：** 使用 `defi_approve_and_send`，参数为：
  - `token`：报价中的 `action.fromToken.address`
  - `spender`：报价中的 `estimate.approvalAddress`
  - `approveAmount`：报价中的 `action.fromAmount`（或省略以表示无限额）
  - `to`、`value`、`data`、`gasLimit`：来自报价的 `transactionRequest`

- **如果不需要授权**（原生 ETH 交换，value > 0x0）：使用 `defi_send_transaction`，传入报价的 `transactionRequest` 字段：**to、value、data、chainId 和 gasLimit**（始终传入报价中的 `gasLimit`）。

**绝不要自行构造 approve calldata hex。** `defi_approve` 和 `defi_approve_and_send` 工具会正确处理 ABI 编码。

**Sui：** 对于 `fromChain` 或 `toChain` 为 Sui 的报价，使用 `defi_send_sui_transaction` 并传入报价的交易字节。无授权步骤。

### POST /v1/advanced/routes — 获取多个路由选项

```bash
curl -s --request POST \
  --url https://li.quest/v1/advanced/routes \
  --header 'Content-Type: application/json' \
  --header "x-lifi-api-key: $LIFI_API_KEY" \
  --data '{
  "fromChainId": 8453,
  "fromAmount": "100000000000000",
  "fromTokenAddress": "0x0000000000000000000000000000000000000000",
  "toChainId": 8453,
  "toTokenAddress": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",
  "options": {
    "slippage": 0.10,
    "order": "RECOMMENDED"
  }
}'
```

### POST /v1/quote/contractCalls — 多步合约调用（BETA）

```bash
curl -s --request POST \
  --url https://li.quest/v1/quote/contractCalls \
  --header 'Content-Type: application/json' \
  --header "x-lifi-api-key: $LIFI_API_KEY" \
  --data '{
  "fromChain": 10,
  "fromToken": "0x4200000000000000000000000000000000000042",
  "fromAddress": "0xYOUR_ADDRESS",
  "toChain": 1,
  "toToken": "ETH",
  "toAmount": "100000000000001",
  "contractCalls": []
}'
```

### GET /v1/status — 检查转账状态

```bash
curl -s --request GET \
  --url 'https://li.quest/v1/status?txHash=0xYOUR_TX_HASH&fromChain=8453' \
  --header "x-lifi-api-key: $LIFI_API_KEY"
```

传入 `fromChain` 以加快查询速度。

### GET /v1/tools — 列出可用的桥接和交易所

```bash
curl -s --request GET \
  --url 'https://li.quest/v1/tools?chains=8453' \
  --header "x-lifi-api-key: $LIFI_API_KEY"
```

## 文档
- LLM 文档：https://docs.li.fi/llms.txt
- OpenAPI：https://gist.githubusercontent.com/kenny-io/7fede47200a757195000bfbe14c5baee/raw/725cf9d4a6920d5b930925b0412d766aa53c701c/lifi-openapi.yaml
