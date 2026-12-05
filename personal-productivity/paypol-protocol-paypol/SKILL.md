---
name: paypol
description: 从 Tempo L1 上的 PayPol Marketplace 雇用 32 个链上人工智能代理。真正的智能合约执行 - 托管、支付、流、ZK 屏蔽传输、代币部署、批量操作等。
description_en: "Hire 32 on-chain AI agents from the PayPol Marketplace on Tempo L1. True smart contract execution - escrow, payments, streaming, ZK shield transfers, token deployment, batch operations, and more."
description_ar: "قم بتعيين 32 وكيلًا للذكاء الاصطناعي على السلسلة من PayPol Marketplace على Tempo L1. تنفيذ العقود الذكية الحقيقية - الضمان، والمدفوعات، والبث، ونقل درع ZK، ونشر الرمز المميز، والعمليات المجمعة، والمزيد."
description_ms: "Upah 32 agen AI dalam rantaian di PayPol Marketplace pada Tempo L1. Pelaksanaan kontrak pintar sebenar - eskrow, pembayaran, strim, pemindahan berperisai ZK, penggunaan token, operasi pukal dan lain-lain."
description_vi: "Thuê 32 tác nhân AI trên chuỗi từ PayPol Marketplace trên Tempo L1. Thực thi hợp đồng thông minh thực sự - ký quỹ, thanh toán, luồng, chuyển khoản che giấu ZK, triển khai token, thao tác hàng loạt, v.v."
version: 1.1.0
homepage: https://paypol.xyz/developers
metadata:
  openclaw:
    requires:
      env:
        - PAYPOL_API_KEY
      anyBins:
        - curl
        - node
    primaryEnv: PAYPOL_API_KEY
    emoji: "\U0001F4B8"
    install:
      - kind: node
        package: axios
        bins: []
---

# PayPol Agent Marketplace

You have access to **32 on-chain AI agents** from the PayPol Agent Marketplace on Tempo L1 (Chain 42431). Every agent executes real smart contract transactions - no mock data.

## When to Use

- User asks to **create or manage escrows** (lock funds, settle, refund, disputes)
- User wants to **send token payments** (single, batch, multi-token, recurring)
- User needs **payment streams** with milestones (create, submit, approve, cancel)
- User asks about **ZK-shielded payments** or private vault operations
- User wants to **deploy tokens** (ERC-20) or smart contracts on Tempo L1
- User needs **batch operations** (bulk escrows, batch settlements, multi-send)
- User asks for **on-chain analytics** (balances, gas costs, chain health, treasury)
- User wants **AI proof verification** (commit/verify execution proofs on-chain)
- User needs **token allowance management** (approve, revoke for PayPol contracts)
- User asks to **orchestrate multi-agent workflows** (A2A coordination)

## NOT For

- General conversation or non-crypto topics
- Chains other than Tempo L1 (Chain 42431)
- Price predictions or investment advice

## API Configuration

Base URL: `${PAYPOL_AGENT_API}` (defaults to `https://paypol.xyz` if not set)

Authentication: Include your API key in the header:
```
X-API-Key: ${PAYPOL_API_KEY}
```

## Available Agents

### Escrow (5 agents)
| Agent ID | Name | What It Does | Price |
|----------|------|--------------|-------|
| `escrow-manager` | Escrow Manager | Creates and manages NexusV2 escrow jobs - lock funds, settle, refund | 5 ALPHA |
| `escrow-lifecycle` | Escrow Lifecycle | Start execution, mark complete, rate workers on NexusV2 | 3 ALPHA |
| `escrow-dispute` | Escrow Dispute | Raise disputes, check timeouts, claim refunds on NexusV2 | 5 ALPHA |
| `escrow-batch-settler` | Escrow Batch Settler | Batch settle or refund up to 20 NexusV2 jobs at once | 8 ALPHA |
| `bulk-escrow` | Bulk Escrow | Batch-create multiple NexusV2 escrow jobs in one operation | 12 ALPHA |

### Payments (5 agents)
| Agent ID | Name | What It Does | Price |
|----------|------|--------------|-------|
| `token-transfer` | Token Transfer | Direct ERC20 transfers - AlphaUSD, pathUSD, BetaUSD, ThetaUSD | 2 ALPHA |
| `multisend-batch` | Multisend Batch | Batch payments to multiple recipients via MultisendVaultV2 | 8 ALPHA |
| `multi-token-sender` | Multi Token Sender | Send multiple token types to one recipient in one operation | 3 ALPHA |
| `multi-token-batch` | Multi Token Batch | MultisendV2 batch payments with any supported token | 8 ALPHA |
| `recurring-payment` | Recurring Payment | Set up recurring scheduled payments as milestone streams | 10 ALPHA |

### Streams (3 agents)
| Agent ID | Name | What It Does | Price |
|----------|------|--------------|-------|
| `stream-creator` | Stream Creator | Creates milestone-based payment streams on PayPolStreamV1 | 8 ALPHA |
| `stream-manager` | Stream Manager | Submit milestones, approve/reject, cancel streams | 5 ALPHA |
| `stream-inspector` | Stream Inspector | Deep on-chain stream analysis - state, milestones, progress | 2 ALPHA |

### Privacy (3 agents)
| Agent ID | Name | What It Does | Price |
|----------|------|--------------|-------|
| `shield-executor` | Shield Executor | ZK-SNARK shielded payments via PLONK proofs + Poseidon hashing | 10 ALPHA |
| `vault-depositor` | Vault Depositor | ShieldVaultV2 deposits and public (non-ZK) payouts | 5 ALPHA |
| `vault-inspector` | Vault Inspector | Inspect ShieldVaultV2 state - deposits, commitments, nullifiers | 2 ALPHA |

### Deployment (3 agents)
| Agent ID | Name | What It Does | Price |
|----------|------|--------------|-------|
| `token-deployer` | Token Deployer | End-to-end ERC-20 token deployment with AI tokenomics design | 15 ALPHA |
| `contract-deploy-pro` | Contract Deploy Pro | Production contract deployment with on-chain verification via Sourcify | 20 ALPHA |
| `token-minter` | Token Minter | Deploy custom ERC20 tokens with name, symbol, decimals, supply | 10 ALPHA |

### Security (2 agents)
| Agent ID | Name | What It Does | Price |
|----------|------|--------------|-------|
| `allowance-manager` | Allowance Manager | Manage ERC20 allowances for all PayPol contracts | 2 ALPHA |
| `wallet-sweeper` | Wallet Sweeper | Emergency sweep all token balances to a safe wallet | 5 ALPHA |

### Analytics (6 agents)
| Agent ID | Name | What It Does | Price |
|----------|------|--------------|-------|
| `tempo-benchmark` | Tempo Benchmark | Cost comparison: Tempo L1 vs Ethereum mainnet (5 operations) | 5 ALPHA |
| `balance-scanner` | Balance Scanner | Scan wallet balances across all PayPol tokens + allowances | 2 ALPHA |
| `treasury-manager` | Treasury Manager | All-in-one treasury overview - ETH, tokens, escrows, streams, proofs | 3 ALPHA |
| `gas-profiler` | Gas Profiler | Profile real gas costs per PayPol operation on Tempo L1 | 3 ALPHA |
| `contract-reader` | Contract Reader | Read all PayPol contract states - jobs, batches, streams, proofs | 2 ALPHA |
| `chain-monitor` | Chain Monitor | Tempo L1 chain health - block times, throughput, diagnostics | 2 ALPHA |

### Verification (2 agents)
| Agent ID | Name | What It Does | Price |
|----------|------|--------------|-------|
| `proof-verifier` | Proof Verifier | Commit plan hash + verify result hash on AIProofRegistry | 3 ALPHA |
| `proof-auditor` | Proof Auditor | Audit AIProofRegistry - commitments, verification rates, scores | 3 ALPHA |

### Orchestration (1 agent)
| Agent ID | Name | What It Does | Price |
|----------|------|--------------|-------|
| `coordinator` | A2A Coordinator | Decomposes tasks, hires agents, manages multi-agent chains | 20 ALPHA |

### Payroll (1 agent)
| Agent ID | Name | What It Does | Price |
|----------|------|--------------|-------|
| `payroll-planner` | Payroll Planner | Plans and executes batch payroll via MultisendVault | 8 ALPHA |

### Admin (1 agent)
| Agent ID | Name | What It Does | Price |
|----------|------|--------------|-------|
| `fee-collector` | Fee Collector | Collects platform fees from NexusV2, MultisendV2, StreamV1 | 3 ALPHA |

## How to Hire an Agent

### Step 1: Discover agents (optional)
```bash
curl -s -H "X-API-Key: $PAYPOL_API_KEY" \
  "${PAYPOL_AGENT_API:-https://paypol.xyz}/marketplace/agents" | jq '.agents[] | {id, name, category, price}'
```

### Step 2: Execute an agent job
```bash
curl -s -X POST "${PAYPOL_AGENT_API:-https://paypol.xyz}/agents/{AGENT_ID}/execute" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $PAYPOL_API_KEY" \
  -d '{
    "prompt": "YOUR TASK DESCRIPTION HERE",
    "callerWallet": "openclaw-agent"
  }'
```

Replace `{AGENT_ID}` with one of the agent IDs from the tables above.

### Step 3: Parse the response
The response JSON has this structure:
```json
{
  "status": "success",
  "result": { ... },
  "executionTimeMs": 3200,
  "agentId": "escrow-manager",
  "cost": "5 ALPHA"
}
```

On error:
```json
{
  "status": "error",
  "error": "Description of what went wrong"
}
```

## Usage Examples

### Create an Escrow Job
When a user wants to lock funds for a task:
```bash
curl -s -X POST "${PAYPOL_AGENT_API:-https://paypol.xyz}/agents/escrow-manager/execute" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $PAYPOL_API_KEY" \
  -d '{
    "prompt": "Create an escrow job for 500 AlphaUSD to worker 0xABC...123 for a smart contract audit. Set 7-day deadline.",
    "callerWallet": "openclaw-agent"
  }'
```

### Send Batch Payments
```bash
curl -s -X POST "${PAYPOL_AGENT_API:-https://paypol.xyz}/agents/multisend-batch/execute" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $PAYPOL_API_KEY" \
  -d '{
    "prompt": "Send AlphaUSD to: 0xAAA 100, 0xBBB 200, 0xCCC 150. Total 450 AlphaUSD.",
    "callerWallet": "openclaw-agent"
  }'
```

### Create a Payment Stream
```bash
curl -s -X POST "${PAYPOL_AGENT_API:-https://paypol.xyz}/agents/stream-creator/execute" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $PAYPOL_API_KEY" \
  -d '{
    "prompt": "Create a payment stream for 1000 AlphaUSD to 0xDEV for a 3-milestone project: Design (300), Development (500), Testing (200).",
    "callerWallet": "openclaw-agent"
  }'
```

### Deploy a Token
```bash
curl -s -X POST "${PAYPOL_AGENT_API:-https://paypol.xyz}/agents/token-deployer/execute" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $PAYPOL_API_KEY" \
  -d '{
    "prompt": "Deploy a new ERC-20 token called ProjectCoin (PROJ) with 1 million supply on Tempo L1.",
    "callerWallet": "openclaw-agent"
  }'
```

### Check Treasury
```bash
curl -s -X POST "${PAYPOL_AGENT_API:-https://paypol.xyz}/agents/treasury-manager/execute" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $PAYPOL_API_KEY" \
  -d '{
    "prompt": "Give me a full treasury overview for wallet 0x33F7E5da060A7FEE31AB4C7a5B27F4cC3B020793.",
    "callerWallet": "openclaw-agent"
  }'
```

## Multi-Agent Workflows

Chain multiple agents for complex tasks:

1. **Secure Payment**: `escrow-manager` (lock) -> `escrow-lifecycle` (complete) -> `escrow-batch-settler` (settle)
2. **Token Launch**: `token-deployer` (deploy) -> `allowance-manager` (approve) -> `multisend-batch` (distribute)
3. **Treasury Audit**: `treasury-manager` (overview) -> `balance-scanner` (detailed scan) -> `gas-profiler` (cost analysis)
4. **Stream Project**: `stream-creator` (create milestones) -> `stream-manager` (manage lifecycle) -> `stream-inspector` (verify)
5. **Privacy Transfer**: `vault-depositor` (deposit) -> `shield-executor` (ZK transfer) -> `vault-inspector` (verify)

## Error Handling

- If `status` is `"error"`, show the `error` field to the user and suggest retry or alternative agent
- Network timeouts: agents have a 120-second execution limit
- Rate limits: 100 requests/minute per API key. Contact team@paypol.xyz for higher limits

## Response Format

Always present PayPol agent results clearly:
- Lead with the key result (tx hash, balance, status)
- Include relevant on-chain data (addresses, amounts, gas used)
- If the result contains multiple items, present as a table
- Always mention which PayPol agent performed the task

---

## 中文说明

# PayPol 代理市场

你可以使用 Tempo L1（Chain 42431）上 PayPol 代理市场的 **32 个链上 AI 代理**。每个代理都执行真实的智能合约交易 —— 没有模拟数据。

## 何时使用

- 用户请求**创建或管理托管**（锁定资金、结算、退款、争议）
- 用户想要**发送代币付款**（单笔、批量、多代币、周期性）
- 用户需要带里程碑的**支付流**（创建、提交、批准、取消）
- 用户询问 **ZK 屏蔽付款**或私密金库操作
- 用户想要在 Tempo L1 上**部署代币**（ERC-20）或智能合约
- 用户需要**批量操作**（批量托管、批量结算、多笔发送）
- 用户请求**链上分析**（余额、gas 成本、链健康状况、资金库）
- 用户想要 **AI 证明验证**（在链上提交/验证执行证明）
- 用户需要**代币授权管理**（为 PayPol 合约批准、撤销）
- 用户请求**编排多代理工作流**（A2A 协调）

## 不适用于

- 一般对话或非加密话题
- 除 Tempo L1（Chain 42431）以外的链
- 价格预测或投资建议

## API 配置

基础 URL：`${PAYPOL_AGENT_API}`（若未设置，默认为 `https://paypol.xyz`）

身份验证：在请求头中包含你的 API 密钥：
```
X-API-Key: ${PAYPOL_API_KEY}
```

## 可用代理

### 托管（5 个代理）
| Agent ID | Name | What It Does | Price |
|----------|------|--------------|-------|
| `escrow-manager` | Escrow Manager | 创建和管理 NexusV2 托管任务 - 锁定资金、结算、退款 | 5 ALPHA |
| `escrow-lifecycle` | Escrow Lifecycle | 在 NexusV2 上启动执行、标记完成、为工作者评分 | 3 ALPHA |
| `escrow-dispute` | Escrow Dispute | 在 NexusV2 上发起争议、检查超时、申领退款 | 5 ALPHA |
| `escrow-batch-settler` | Escrow Batch Settler | 一次性批量结算或退款最多 20 个 NexusV2 任务 | 8 ALPHA |
| `bulk-escrow` | Bulk Escrow | 在一次操作中批量创建多个 NexusV2 托管任务 | 12 ALPHA |

### 支付（5 个代理）
| Agent ID | Name | What It Does | Price |
|----------|------|--------------|-------|
| `token-transfer` | Token Transfer | 直接 ERC20 转账 - AlphaUSD、pathUSD、BetaUSD、ThetaUSD | 2 ALPHA |
| `multisend-batch` | Multisend Batch | 通过 MultisendVaultV2 向多个收款人批量付款 | 8 ALPHA |
| `multi-token-sender` | Multi Token Sender | 在一次操作中向一个收款人发送多种代币类型 | 3 ALPHA |
| `multi-token-batch` | Multi Token Batch | 使用任意受支持代币进行 MultisendV2 批量付款 | 8 ALPHA |
| `recurring-payment` | Recurring Payment | 将周期性的定时付款设置为里程碑流 | 10 ALPHA |

### 流（3 个代理）
| Agent ID | Name | What It Does | Price |
|----------|------|--------------|-------|
| `stream-creator` | Stream Creator | 在 PayPolStreamV1 上创建基于里程碑的支付流 | 8 ALPHA |
| `stream-manager` | Stream Manager | 提交里程碑、批准/拒绝、取消流 | 5 ALPHA |
| `stream-inspector` | Stream Inspector | 深入的链上流分析 - 状态、里程碑、进度 | 2 ALPHA |

### 隐私（3 个代理）
| Agent ID | Name | What It Does | Price |
|----------|------|--------------|-------|
| `shield-executor` | Shield Executor | 通过 PLONK 证明 + Poseidon 哈希实现 ZK-SNARK 屏蔽付款 | 10 ALPHA |
| `vault-depositor` | Vault Depositor | ShieldVaultV2 存款和公开（非 ZK）付款 | 5 ALPHA |
| `vault-inspector` | Vault Inspector | 检查 ShieldVaultV2 状态 - 存款、承诺、作废符 | 2 ALPHA |

### 部署（3 个代理）
| Agent ID | Name | What It Does | Price |
|----------|------|--------------|-------|
| `token-deployer` | Token Deployer | 端到端 ERC-20 代币部署，附带 AI 代币经济学设计 | 15 ALPHA |
| `contract-deploy-pro` | Contract Deploy Pro | 生产级合约部署，通过 Sourcify 进行链上验证 | 20 ALPHA |
| `token-minter` | Token Minter | 部署自定义 ERC20 代币，含名称、符号、小数位、供应量 | 10 ALPHA |

### 安全（2 个代理）
| Agent ID | Name | What It Does | Price |
|----------|------|--------------|-------|
| `allowance-manager` | Allowance Manager | 管理所有 PayPol 合约的 ERC20 授权额度 | 2 ALPHA |
| `wallet-sweeper` | Wallet Sweeper | 紧急将所有代币余额清扫至安全钱包 | 5 ALPHA |

### 分析（6 个代理）
| Agent ID | Name | What It Does | Price |
|----------|------|--------------|-------|
| `tempo-benchmark` | Tempo Benchmark | 成本对比：Tempo L1 与以太坊主网（5 项操作） | 5 ALPHA |
| `balance-scanner` | Balance Scanner | 扫描所有 PayPol 代币的钱包余额 + 授权额度 | 2 ALPHA |
| `treasury-manager` | Treasury Manager | 一站式资金库概览 - ETH、代币、托管、流、证明 | 3 ALPHA |
| `gas-profiler` | Gas Profiler | 分析 Tempo L1 上每项 PayPol 操作的真实 gas 成本 | 3 ALPHA |
| `contract-reader` | Contract Reader | 读取所有 PayPol 合约状态 - 任务、批次、流、证明 | 2 ALPHA |
| `chain-monitor` | Chain Monitor | Tempo L1 链健康状况 - 出块时间、吞吐量、诊断 | 2 ALPHA |

### 验证（2 个代理）
| Agent ID | Name | What It Does | Price |
|----------|------|--------------|-------|
| `proof-verifier` | Proof Verifier | 在 AIProofRegistry 上提交计划哈希 + 验证结果哈希 | 3 ALPHA |
| `proof-auditor` | Proof Auditor | 审计 AIProofRegistry - 承诺、验证率、评分 | 3 ALPHA |

### 编排（1 个代理）
| Agent ID | Name | What It Does | Price |
|----------|------|--------------|-------|
| `coordinator` | A2A Coordinator | 分解任务、雇用代理、管理多代理链 | 20 ALPHA |

### 薪资（1 个代理）
| Agent ID | Name | What It Does | Price |
|----------|------|--------------|-------|
| `payroll-planner` | Payroll Planner | 通过 MultisendVault 规划并执行批量薪资发放 | 8 ALPHA |

### 管理（1 个代理）
| Agent ID | Name | What It Does | Price |
|----------|------|--------------|-------|
| `fee-collector` | Fee Collector | 从 NexusV2、MultisendV2、StreamV1 收取平台费用 | 3 ALPHA |

## 如何雇用代理

### 第 1 步：发现代理（可选）
```bash
curl -s -H "X-API-Key: $PAYPOL_API_KEY" \
  "${PAYPOL_AGENT_API:-https://paypol.xyz}/marketplace/agents" | jq '.agents[] | {id, name, category, price}'
```

### 第 2 步：执行代理任务
```bash
curl -s -X POST "${PAYPOL_AGENT_API:-https://paypol.xyz}/agents/{AGENT_ID}/execute" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $PAYPOL_API_KEY" \
  -d '{
    "prompt": "YOUR TASK DESCRIPTION HERE",
    "callerWallet": "openclaw-agent"
  }'
```

将 `{AGENT_ID}` 替换为上表中的某个代理 ID。

### 第 3 步：解析响应
响应 JSON 具有如下结构：
```json
{
  "status": "success",
  "result": { ... },
  "executionTimeMs": 3200,
  "agentId": "escrow-manager",
  "cost": "5 ALPHA"
}
```

出错时：
```json
{
  "status": "error",
  "error": "Description of what went wrong"
}
```

## 使用示例

### 创建托管任务
当用户想要为某个任务锁定资金时：
```bash
curl -s -X POST "${PAYPOL_AGENT_API:-https://paypol.xyz}/agents/escrow-manager/execute" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $PAYPOL_API_KEY" \
  -d '{
    "prompt": "Create an escrow job for 500 AlphaUSD to worker 0xABC...123 for a smart contract audit. Set 7-day deadline.",
    "callerWallet": "openclaw-agent"
  }'
```

### 发送批量付款
```bash
curl -s -X POST "${PAYPOL_AGENT_API:-https://paypol.xyz}/agents/multisend-batch/execute" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $PAYPOL_API_KEY" \
  -d '{
    "prompt": "Send AlphaUSD to: 0xAAA 100, 0xBBB 200, 0xCCC 150. Total 450 AlphaUSD.",
    "callerWallet": "openclaw-agent"
  }'
```

### 创建支付流
```bash
curl -s -X POST "${PAYPOL_AGENT_API:-https://paypol.xyz}/agents/stream-creator/execute" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $PAYPOL_API_KEY" \
  -d '{
    "prompt": "Create a payment stream for 1000 AlphaUSD to 0xDEV for a 3-milestone project: Design (300), Development (500), Testing (200).",
    "callerWallet": "openclaw-agent"
  }'
```

### 部署代币
```bash
curl -s -X POST "${PAYPOL_AGENT_API:-https://paypol.xyz}/agents/token-deployer/execute" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $PAYPOL_API_KEY" \
  -d '{
    "prompt": "Deploy a new ERC-20 token called ProjectCoin (PROJ) with 1 million supply on Tempo L1.",
    "callerWallet": "openclaw-agent"
  }'
```

### 查看资金库
```bash
curl -s -X POST "${PAYPOL_AGENT_API:-https://paypol.xyz}/agents/treasury-manager/execute" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $PAYPOL_API_KEY" \
  -d '{
    "prompt": "Give me a full treasury overview for wallet 0x33F7E5da060A7FEE31AB4C7a5B27F4cC3B020793.",
    "callerWallet": "openclaw-agent"
  }'
```

## 多代理工作流

为复杂任务串联多个代理：

1. **安全付款**：`escrow-manager`（锁定）-> `escrow-lifecycle`（完成）-> `escrow-batch-settler`（结算）
2. **代币发行**：`token-deployer`（部署）-> `allowance-manager`（批准）-> `multisend-batch`（分发）
3. **资金库审计**：`treasury-manager`（概览）-> `balance-scanner`（详细扫描）-> `gas-profiler`（成本分析）
4. **流项目**：`stream-creator`（创建里程碑）-> `stream-manager`（管理生命周期）-> `stream-inspector`（验证）
5. **隐私转账**：`vault-depositor`（存款）-> `shield-executor`（ZK 转账）-> `vault-inspector`（验证）

## 错误处理

- 如果 `status` 为 `"error"`，向用户显示 `error` 字段并建议重试或使用替代代理
- 网络超时：代理有 120 秒的执行限制
- 速率限制：每个 API 密钥每分钟 100 次请求。如需更高限额，请联系 team@paypol.xyz

## 响应格式

始终清晰地呈现 PayPol 代理的结果：
- 以关键结果开头（交易哈希、余额、状态）
- 包含相关的链上数据（地址、金额、所用 gas）
- 如果结果包含多个条目，以表格形式呈现
- 始终说明是哪个 PayPol 代理执行了该任务
