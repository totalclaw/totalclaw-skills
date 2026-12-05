---
name: autonomous-agent
description: |
  适用于代理的 CornerStone MCP x402 技能。用于股票预测、回溯测试、银行链接和代理/借款人评分的工具。具有 x402 流程（Aptos + Base）的付款保护 MCP 工具（run_prediction、run_backtest、link_bank_account、get_agent_reputation_score、get_borrower_score、通过电子邮件变体）。技能处理402→付费→重试。用于入职的钱包认证。适用于代理自主下载和使用技能的市场。
description_en: "CornerStone MCP x402 skill for agents. Tools for stock prediction, backtesting, bank linking, and agent/borrower scoring. Payment-protected MCP tools (run_prediction, run_backtest, link_bank_account, get_agent_reputation_score, get_borrower_score, via email variants) with x402 flow (Aptos + Base). The skill handles 402→pay→retry. Wallet authentication for onboarding. For marketplaces where agents autonomously download and use skills."
description_ar: "مهارة CornerStone MCP x402 للوكلاء. أدوات لتوقعات الأسهم والاختبار الخلفي وربط البنوك وتقييم الوكيل/المقترض. أدوات MCP محمية بالدفع عبر تدفق x402 (Aptos + Base) (run_prediction، run_backtest، link_bank_account، get_agent_reputation_score، get_borrower_score، عبر متغير البريد الإلكتروني). تتعامل المهارة مع 402→الدفع→إعادة المحاولة. مصادقة المحفظة للانضمام. لسوق يتيح للوكلاء تنزيل المهارات واستخدامها باستقلالية."
description_ms: "CornerStone MCP x402 Kemahiran untuk ejen. Alat untuk ramalan saham, ujian balik, pautan bank dan penilaian ejen/peminjam. Alat MCP perlindungan pembayaran dengan aliran x402 (Aptos + Base) (run_prediction, run_backtest, link_bank_account, get_agent_reputation_score, get_borrower_score, melalui varian e-mel). Kemahiran mengendalikan 402→bayar→cuba semula. Pengesahan dompet untuk onboarding. Pasaran untuk ejen memuat turun dan menggunakan Kemahiran secara autonomi."
description_vi: "CornerStone MCP x402 Kỹ năng cho tác nhân. Công cụ dự đoán cổ phiếu, kiểm thử hồi tố, liên kết ngân hàng và chấm điểm tác nhân/người vay. Công cụ MCP được bảo vệ thanh toán với luồng x402 (Aptos + Base) (run_prediction, run_backtest, link_bank_account, get_agent_reputation_score, get_borrower_score, qua biến thể email). Kỹ năng xử lý 402→thanh toán→thử lại. Xác thực ví để giới thiệu. Chợ Kỹ năng để tác nhân tự động tải xuống và sử dụng."
metadata: {"clawdbot":{"emoji":"📈","homepage":"https://github.com/FinTechTonic/autonomous-agent","requires":{"bins":["node","npm"]}}}
---

# CornerStone MCP x402 Skill (for Agents)

This skill gives you (the agent) a set of tools to: create and manage Aptos and EVM wallets, check balances, and call x402-paid MCP tools (stock prediction, backtest, bank linking, agent/borrower scores). **Payment is automatic** — when a paid tool returns 402, the skill signs, verifies, settles, and retries transparently. You just call the tool; the result comes back.

---

## Quick-start workflow

Follow this sequence on first use, then skip to the tool you need:

1. **Check wallets** → call `get_wallet_addresses` (no args).
2. **If empty** → call `create_aptos_wallet` then `create_evm_wallet`.
3. **Fund** → call `credit_aptos_wallet` (Aptos faucet) and `fund_evm_wallet` (EVM faucet instructions).
4. **Tell the user** to whitelist the returned addresses at `https://arnstein.ch/flow.html`.
5. **Check balance** → call `balance_aptos` (must have USDC for predictions/backtests) and/or `balance_evm` (must have ETH for bank linking).
6. **Use paid tools** → `run_prediction`, `run_backtest`, `link_bank_account`, or score tools.

> **Important:** Paid tools will fail with a wallet/whitelist error if the address has not been funded and whitelisted. Always verify wallets and balances first.

---

## Tool reference

### Wallet management tools (local)

#### `get_wallet_addresses`
- **Args:** none
- **Returns:** `{ aptos: [{ address, network }], evm: [{ address, network }] }` — may be empty arrays.
- **When to use:** Always call first before any wallet or paid tool action. Determines what exists.
- **Decision:** If both arrays are empty → create wallets. If only one is empty → create the missing one. If both have entries → proceed to balance check or paid tools.

#### `create_aptos_wallet`
- **Args:** `{ force?: boolean, network?: "testnet" | "mainnet" }` — defaults: force=false, network=testnet.
- **Returns:** `{ success, address, network, message }` or `{ success: false, message, addresses }` if wallet exists and force=false.
- **When to use:** When `get_wallet_addresses` returns empty `aptos` array, or user requests a new wallet.
- **Error handling:** If `success: false` and wallet already exists, either use the existing wallet or retry with `force: true` to add another.

#### `create_evm_wallet`
- **Args:** `{ force?: boolean, network?: "testnet" | "mainnet" }` — defaults: force=false, network=testnet.
- **Returns:** `{ success, address, network, message }` or `{ success: false, message, addresses }`.
- **Same pattern as** `create_aptos_wallet`.

#### `credit_aptos_wallet`
- **Args:** `{ amount_octas?: number }` — default 100,000,000 (= 1 APT).
- **Returns on devnet:** `{ success: true, address }` (programmatic faucet funded).
- **Returns on testnet:** `{ success: true, address, faucet_url }` (instructions only; no programmatic faucet).
- **Prerequisite:** Aptos wallet must exist (`create_aptos_wallet` first).
- **Note:** Funded APT is for gas; tools pay in USDC (~6¢). The user may need to acquire testnet USDC separately.

#### `fund_evm_wallet`
- **Args:** none
- **Returns:** `{ success: true, address, faucet_url, message }` (manual funding instructions).
- **Prerequisite:** EVM wallet must exist (`create_evm_wallet` first).
- **Note:** Returns a Base Sepolia faucet URL. The user must fund manually; there is no programmatic faucet.

### Balance tools (local)

#### `balance_aptos`
- **Args:** none
- **Returns:** `{ address, balances: { usdc, apt } }` or `{ error }`.
- **When to use:** Before calling `run_prediction`, `run_backtest`, or score tools to confirm sufficient USDC.

#### `balance_evm`
- **Args:** `{ chain?: string }` — default "base". Supported: `base`, `baseSepolia`, `ethereum`, `polygon`, `arbitrum`, `optimism`.
- **Returns:** `{ address, chain, balance, symbol }` or `{ error }`.
- **When to use:** Before calling `link_bank_account` to confirm sufficient ETH on Base Sepolia.
- **Note:** For testnet tools, use `chain: "baseSepolia"`.

### Paid MCP tools (x402 — payment handled automatically)

> All paid tools accept both Aptos and EVM payment. The skill picks the best option or follows `PREFERRED_PAYMENT_ORDER`. You never see 402 errors — just call the tool and get the result or an error message.

#### `run_prediction`
- **Args:** `{ symbol: string, horizon?: number }` — symbol is a stock ticker (e.g. "AAPL"), horizon is days (default 30).
- **Returns:** Prediction result object (forecast data, confidence intervals, etc.) or `{ error }`.
- **Cost:** ~6¢ USDC (Aptos or EVM).
- **Prerequisite:** Funded + whitelisted Aptos or EVM wallet.
- **Example call:** `run_prediction({ symbol: "AAPL", horizon: 30 })`

#### `run_backtest`
- **Args:** `{ symbol: string, startDate?: string, endDate?: string, strategy?: string }` — dates in "YYYY-MM-DD", strategy defaults to "chronos".
- **Returns:** Backtest result (returns, drawdown, sharpe, etc.) or `{ error }`.
- **Cost:** ~6¢ USDC.
- **Example call:** `run_backtest({ symbol: "TSLA", startDate: "2024-01-01", endDate: "2024-12-31", strategy: "chronos" })`

#### `link_bank_account`
- **Args:** none
- **Returns:** `{ link_token }` or account ID for Plaid bank linking, or `{ error }`.
- **Cost:** ~5¢ (EVM/Base).
- **Prerequisite:** Funded + whitelisted EVM wallet (Base Sepolia for testnet).

#### `get_agent_reputation_score`
- **Args:** `{ agent_address?: string, payer_wallet?: string }` — both optional; uses the configured wallet if omitted.
- **Returns:** `{ reputation_score: number }` (e.g. 100) or 403 if not allowlisted, or `{ error }`.
- **Cost:** ~6¢ via x402, or free with lender credits (pass `payer_wallet`).

#### `get_borrower_score`
- **Args:** `{ agent_address?: string, payer_wallet?: string }` — same pattern.
- **Returns:** `{ score: number }` (100 base; higher with bank linked) or `{ error }`.
- **Cost:** ~6¢ via x402, or free with lender credits.

#### `get_agent_reputation_score_by_email`
- **Args:** `{ email: string, payer_wallet?: string }` — resolves email to allowlisted agent.
- **Returns:** `{ reputation_score: number }` or `{ error }`.
- **Prerequisite:** `SCORE_BY_EMAIL_ENABLED` must be set on the server. Higher fee.

#### `get_borrower_score_by_email`
- **Args:** `{ email: string, payer_wallet?: string }` — same pattern.
- **Returns:** `{ score: number }` or `{ error }`.
- **Prerequisite:** `SCORE_BY_EMAIL_ENABLED` must be set on the server. Higher fee.

---

## Decision tree for common tasks

### "Run a prediction for X"
```
get_wallet_addresses
  → aptos empty? → create_aptos_wallet → credit_aptos_wallet → tell user to whitelist
  → aptos exists? → balance_aptos
    → has USDC? → run_prediction({ symbol: "X", horizon: 30 })
    → no USDC? → tell user to fund USDC, provide address
```

### "Link a bank account"
```
get_wallet_addresses
  → evm empty? → create_evm_wallet → fund_evm_wallet → tell user to whitelist
  → evm exists? → balance_evm({ chain: "baseSepolia" })
    → has ETH? → link_bank_account
    → no ETH? → fund_evm_wallet (returns faucet URL)
```

### "Get my scores"
```
get_wallet_addresses
  → has aptos or evm? → get_agent_reputation_score + get_borrower_score
  → neither? → create wallets first, whitelist, then query
```

---

## Error handling

| Error pattern | Meaning | What to do |
|--------------|---------|------------|
| `"No Aptos wallet"` | Wallet file missing | Call `create_aptos_wallet` |
| `"No EVM wallet"` | Wallet file missing | Call `create_evm_wallet` |
| `"already exist. Use force: true"` | Wallet exists, not overwriting | Use existing wallet, or pass `force: true` to add another |
| `"Payment verification failed"` | Insufficient funds or wrong asset | Check balance; tell user to fund the wallet |
| `"No Aptos wallet configured"` / `"No EVM wallet configured"` | Paid tool needs wallet that doesn't exist | Create the missing wallet type |
| `"Unsupported chain"` | Invalid chain name for `balance_evm` | Use one of: base, baseSepolia, ethereum, polygon, arbitrum, optimism |
| `"timed out after 300s"` | MCP call took too long | Retry once; the server may be under load |
| `"403"` or `"not allowlisted"` | Wallet not whitelisted | Tell user to whitelist address at https://arnstein.ch/flow.html |

---

## Setup (for the human installing this skill)

1. **Install:** `npm install` from repo root. Copy `.env.example` to `.env`.
2. **Configure:** Set wallet paths (`APTOS_WALLET_PATH`, `EVM_WALLET_PATH` or `EVM_PRIVATE_KEY`).
3. **Wallets:** Create via tools (`create_aptos_wallet`, `create_evm_wallet`) or CLI (`node src/setup-aptos.js`, `node src/setup.js`). Fund and whitelist all addresses at https://arnstein.ch/flow.html.

---

## CLI commands (from repo root)

| Task | Command |
|------|--------|
| Generate Aptos wallet | `npm run setup:aptos` |
| Generate EVM wallet | `npm run setup` |
| Show addresses for whitelist | `npm run addresses` |
| Credit Aptos (devnet) | `npm run credit:aptos` (set `APTOS_FAUCET_NETWORK=devnet`) |
| EVM balance | `npm run balance -- <chain>` |
| Transfer ETH/tokens | `npm run transfer -- <chain> <to> <amount> [tokenAddress]` |
| Swap tokens (Odos) | `npm run swap -- <chain> <fromToken> <toToken> <amount>` |
| Run skill demo | `npx cornerstone-agent "Run a 30-day prediction for AAPL"` |
| Attest Aptos wallet | `npm run attest:aptos` |
| Attest EVM wallet | `npm run attest:evm` |

---

**Source:** [FinTechTonic/autonomous-agent](https://github.com/FinTechTonic/autonomous-agent)

---

## 中文说明

# CornerStone MCP x402 技能（适用于代理）

本技能为你（代理）提供一组工具，用于：创建和管理 Aptos 和 EVM 钱包、查询余额，以及调用 x402 付费 MCP 工具（股票预测、回溯测试、银行链接、代理/借款人评分）。**付款是自动的** —— 当付费工具返回 402 时，技能会透明地完成签名、验证、结算并重试。你只需调用工具；结果就会返回。

---

## 快速上手工作流

首次使用时按以下顺序操作，之后可直接跳到你需要的工具：

1. **检查钱包** → 调用 `get_wallet_addresses`（无参数）。
2. **如果为空** → 调用 `create_aptos_wallet`，然后调用 `create_evm_wallet`。
3. **充值** → 调用 `credit_aptos_wallet`（Aptos 水龙头）和 `fund_evm_wallet`（EVM 水龙头说明）。
4. **告知用户**在 `https://arnstein.ch/flow.html` 将返回的地址加入白名单。
5. **检查余额** → 调用 `balance_aptos`（预测/回溯测试必须有 USDC）和/或 `balance_evm`（银行链接必须有 ETH）。
6. **使用付费工具** → `run_prediction`、`run_backtest`、`link_bank_account` 或评分工具。

> **重要提示：** 如果地址尚未充值并加入白名单，付费工具将因钱包/白名单错误而失败。请始终先验证钱包和余额。

---

## 工具参考

### 钱包管理工具（本地）

#### `get_wallet_addresses`
- **参数：** 无
- **返回：** `{ aptos: [{ address, network }], evm: [{ address, network }] }` —— 可能是空数组。
- **何时使用：** 在执行任何钱包或付费工具操作之前始终先调用。确定已存在哪些钱包。
- **决策：** 如果两个数组都为空 → 创建钱包。如果只有一个为空 → 创建缺失的那个。如果两者都有条目 → 继续进行余额检查或付费工具。

#### `create_aptos_wallet`
- **参数：** `{ force?: boolean, network?: "testnet" | "mainnet" }` —— 默认值：force=false，network=testnet。
- **返回：** `{ success, address, network, message }`，或当钱包已存在且 force=false 时返回 `{ success: false, message, addresses }`。
- **何时使用：** 当 `get_wallet_addresses` 返回空的 `aptos` 数组，或用户请求新钱包时。
- **错误处理：** 如果 `success: false` 且钱包已存在，则使用现有钱包，或以 `force: true` 重试以添加另一个。

#### `create_evm_wallet`
- **参数：** `{ force?: boolean, network?: "testnet" | "mainnet" }` —— 默认值：force=false，network=testnet。
- **返回：** `{ success, address, network, message }` 或 `{ success: false, message, addresses }`。
- **模式同** `create_aptos_wallet`。

#### `credit_aptos_wallet`
- **参数：** `{ amount_octas?: number }` —— 默认 100,000,000（= 1 APT）。
- **在 devnet 上返回：** `{ success: true, address }`（程序化水龙头已充值）。
- **在 testnet 上返回：** `{ success: true, address, faucet_url }`（仅提供说明；无程序化水龙头）。
- **前提条件：** Aptos 钱包必须存在（先执行 `create_aptos_wallet`）。
- **注意：** 充值的 APT 用于 gas；工具以 USDC 付费（约 6 美分）。用户可能需要单独获取 testnet USDC。

#### `fund_evm_wallet`
- **参数：** 无
- **返回：** `{ success: true, address, faucet_url, message }`（手动充值说明）。
- **前提条件：** EVM 钱包必须存在（先执行 `create_evm_wallet`）。
- **注意：** 返回一个 Base Sepolia 水龙头 URL。用户必须手动充值；没有程序化水龙头。

### 余额工具（本地）

#### `balance_aptos`
- **参数：** 无
- **返回：** `{ address, balances: { usdc, apt } }` 或 `{ error }`。
- **何时使用：** 在调用 `run_prediction`、`run_backtest` 或评分工具之前，确认有足够的 USDC。

#### `balance_evm`
- **参数：** `{ chain?: string }` —— 默认 "base"。支持：`base`、`baseSepolia`、`ethereum`、`polygon`、`arbitrum`、`optimism`。
- **返回：** `{ address, chain, balance, symbol }` 或 `{ error }`。
- **何时使用：** 在调用 `link_bank_account` 之前，确认 Base Sepolia 上有足够的 ETH。
- **注意：** 对于 testnet 工具，使用 `chain: "baseSepolia"`。

### 付费 MCP 工具（x402 —— 付款自动处理）

> 所有付费工具都接受 Aptos 和 EVM 付款。技能会选择最佳选项，或遵循 `PREFERRED_PAYMENT_ORDER`。你永远不会看到 402 错误 —— 只需调用工具并获取结果或错误消息。

#### `run_prediction`
- **参数：** `{ symbol: string, horizon?: number }` —— symbol 是股票代码（例如 "AAPL"），horizon 是天数（默认 30）。
- **返回：** 预测结果对象（预测数据、置信区间等）或 `{ error }`。
- **费用：** 约 6 美分 USDC（Aptos 或 EVM）。
- **前提条件：** 已充值并已加入白名单的 Aptos 或 EVM 钱包。
- **调用示例：** `run_prediction({ symbol: "AAPL", horizon: 30 })`

#### `run_backtest`
- **参数：** `{ symbol: string, startDate?: string, endDate?: string, strategy?: string }` —— 日期格式为 "YYYY-MM-DD"，strategy 默认为 "chronos"。
- **返回：** 回溯测试结果（收益、回撤、夏普比率等）或 `{ error }`。
- **费用：** 约 6 美分 USDC。
- **调用示例：** `run_backtest({ symbol: "TSLA", startDate: "2024-01-01", endDate: "2024-12-31", strategy: "chronos" })`

#### `link_bank_account`
- **参数：** 无
- **返回：** 用于 Plaid 银行链接的 `{ link_token }` 或账户 ID，或 `{ error }`。
- **费用：** 约 5 美分（EVM/Base）。
- **前提条件：** 已充值并已加入白名单的 EVM 钱包（testnet 使用 Base Sepolia）。

#### `get_agent_reputation_score`
- **参数：** `{ agent_address?: string, payer_wallet?: string }` —— 二者均可选；如省略则使用已配置的钱包。
- **返回：** `{ reputation_score: number }`（例如 100），未加入白名单时返回 403，或 `{ error }`。
- **费用：** 通过 x402 约 6 美分，或使用出借方额度免费（传入 `payer_wallet`）。

#### `get_borrower_score`
- **参数：** `{ agent_address?: string, payer_wallet?: string }` —— 模式相同。
- **返回：** `{ score: number }`（基础 100；链接银行后更高）或 `{ error }`。
- **费用：** 通过 x402 约 6 美分，或使用出借方额度免费。

#### `get_agent_reputation_score_by_email`
- **参数：** `{ email: string, payer_wallet?: string }` —— 将电子邮件解析为已加入白名单的代理。
- **返回：** `{ reputation_score: number }` 或 `{ error }`。
- **前提条件：** 服务器上必须设置 `SCORE_BY_EMAIL_ENABLED`。费用更高。

#### `get_borrower_score_by_email`
- **参数：** `{ email: string, payer_wallet?: string }` —— 模式相同。
- **返回：** `{ score: number }` 或 `{ error }`。
- **前提条件：** 服务器上必须设置 `SCORE_BY_EMAIL_ENABLED`。费用更高。

---

## 常见任务的决策树

### "为 X 运行一次预测"
```
get_wallet_addresses
  → aptos empty? → create_aptos_wallet → credit_aptos_wallet → tell user to whitelist
  → aptos exists? → balance_aptos
    → has USDC? → run_prediction({ symbol: "X", horizon: 30 })
    → no USDC? → tell user to fund USDC, provide address
```

### "链接一个银行账户"
```
get_wallet_addresses
  → evm empty? → create_evm_wallet → fund_evm_wallet → tell user to whitelist
  → evm exists? → balance_evm({ chain: "baseSepolia" })
    → has ETH? → link_bank_account
    → no ETH? → fund_evm_wallet (returns faucet URL)
```

### "获取我的评分"
```
get_wallet_addresses
  → has aptos or evm? → get_agent_reputation_score + get_borrower_score
  → neither? → create wallets first, whitelist, then query
```

---

## 错误处理

| 错误模式 | 含义 | 处理方式 |
|--------------|---------|------------|
| `"No Aptos wallet"` | 钱包文件缺失 | 调用 `create_aptos_wallet` |
| `"No EVM wallet"` | 钱包文件缺失 | 调用 `create_evm_wallet` |
| `"already exist. Use force: true"` | 钱包已存在，未覆盖 | 使用现有钱包，或传入 `force: true` 以添加另一个 |
| `"Payment verification failed"` | 资金不足或资产错误 | 检查余额；告知用户为钱包充值 |
| `"No Aptos wallet configured"` / `"No EVM wallet configured"` | 付费工具需要不存在的钱包 | 创建缺失的钱包类型 |
| `"Unsupported chain"` | `balance_evm` 的链名称无效 | 使用以下之一：base、baseSepolia、ethereum、polygon、arbitrum、optimism |
| `"timed out after 300s"` | MCP 调用耗时过长 | 重试一次；服务器可能负载较高 |
| `"403"` or `"not allowlisted"` | 钱包未加入白名单 | 告知用户在 https://arnstein.ch/flow.html 将地址加入白名单 |

---

## 设置（面向安装此技能的人员）

1. **安装：** 在仓库根目录执行 `npm install`。将 `.env.example` 复制为 `.env`。
2. **配置：** 设置钱包路径（`APTOS_WALLET_PATH`、`EVM_WALLET_PATH` 或 `EVM_PRIVATE_KEY`）。
3. **钱包：** 通过工具（`create_aptos_wallet`、`create_evm_wallet`）或 CLI（`node src/setup-aptos.js`、`node src/setup.js`）创建。在 https://arnstein.ch/flow.html 为所有地址充值并加入白名单。

---

## CLI 命令（在仓库根目录执行）

| 任务 | 命令 |
|------|--------|
| 生成 Aptos 钱包 | `npm run setup:aptos` |
| 生成 EVM 钱包 | `npm run setup` |
| 显示用于白名单的地址 | `npm run addresses` |
| 为 Aptos 充值（devnet） | `npm run credit:aptos`（设置 `APTOS_FAUCET_NETWORK=devnet`） |
| EVM 余额 | `npm run balance -- <chain>` |
| 转账 ETH/代币 | `npm run transfer -- <chain> <to> <amount> [tokenAddress]` |
| 兑换代币（Odos） | `npm run swap -- <chain> <fromToken> <toToken> <amount>` |
| 运行技能演示 | `npx cornerstone-agent "Run a 30-day prediction for AAPL"` |
| 认证 Aptos 钱包 | `npm run attest:aptos` |
| 认证 EVM 钱包 | `npm run attest:evm` |

---

**来源：** [FinTechTonic/autonomous-agent](https://github.com/FinTechTonic/autonomous-agent)
