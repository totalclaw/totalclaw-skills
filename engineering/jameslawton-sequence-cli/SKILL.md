---
name: sequence-builder
description: 使用 Sequence Builder CLI 管理 Sequence 智能钱包、项目、API 密钥、ERC20 传输并查询区块链数据。当用户询问创建钱包、发送代币、检查余额、管理 Sequence 项目或与 EVM 区块链交互时使用。
description_en: "Use Sequence Builder CLI to manage Sequence smart wallets, projects, API keys, ERC20 transfers and query blockchain data. Used when users ask to create a wallet, send tokens, check balances, manage Sequence projects, or interact with the EVM blockchain."
description_ar: "استخدم Sequence Builder CLI لإدارة محافظ Sequence الذكية والمشاريع ومفاتيح API وعمليات نقل ERC20 والاستعلام عن بيانات blockchain. يتم استخدامه عندما يطلب المستخدمون إنشاء محفظة، أو إرسال الرموز، أو التحقق من الأرصدة، أو إدارة مشاريع التسلسل، أو التفاعل مع blockchain EVM."
description_ms: "Gunakan Sequence Builder CLI untuk mengurus dompet pintar Sequence, projek, kunci API, pemindahan ERC20 dan membuat pertanyaan data blockchain. Digunakan apabila pengguna bertanya tentang mencipta dompet, menghantar token, menyemak baki, mengurus projek Sequence atau berinteraksi dengan blockchain EVM."
description_vi: "Sử dụng Sequence Builder CLI để quản lý ví thông minh Sequence, dự án, khóa API, chuyển ERC20 và truy vấn dữ liệu chuỗi khối. Dùng khi người dùng hỏi về tạo ví, gửi token, kiểm tra số dư, quản lý dự án Sequence hoặc tương tác với chuỗi khối EVM."
homepage: https://github.com/0xsequence/builder-cli
metadata:
  clawdbot:
    emoji: "⛓️"
    os:
      - darwin
      - linux
    requires:
      bins:
        - node
        - npx
---

# Sequence Builder CLI

CLI for Sequence Builder — designed for AI agents and automation. Create wallets, authenticate, manage projects, query blockchain data, and send ERC20 transfers from the command line.

All commands support `--json` for machine-readable output. Always use `--json` when parsing results programmatically.

## Prerequisites

- Node.js 18+
- A Sequence Builder account (created automatically on first login)

## Quick Start

```bash
# 1. Create a wallet
npx @0xsequence/builder-cli create-wallet --json

# 2. Login with the private key from step 1
npx @0xsequence/builder-cli login -k <private-key> --json

# 3. Create a project and get an access key
npx @0xsequence/builder-cli projects create "My Project" --json

# 4. Get wallet addresses (EOA + Sequence smart wallet)
npx @0xsequence/builder-cli wallet-info -k <private-key> -a <access-key> --json

# 5. Fund the Sequence wallet via the Trails link from step 4

# 6. Send an ERC20 transfer
npx @0xsequence/builder-cli transfer \
  -k <private-key> -a <access-key> \
  -t <token-address> -r <recipient> \
  -m <amount> -c <chain-id> --json
```

## Encrypted Key Storage

Set `SEQUENCE_PASSPHRASE` to auto-encrypt and store the private key locally. Once stored, you no longer need to pass `-k` on every command.

```bash
export SEQUENCE_PASSPHRASE="your-strong-secret"
npx @0xsequence/builder-cli create-wallet --json
# Private key is now encrypted in ~/.sequence-builder/config.json
# All subsequent commands will use the stored key automatically
```

## Understanding Wallet Addresses

This CLI uses **Sequence Smart Wallets** for transfers:

- **EOA Address** — Standard Ethereum address from your private key. Used for login and project ownership.
- **Sequence Wallet Address** — Smart contract wallet that can pay gas fees with ERC20 tokens (no native token needed). Used for transfers.

**Always send tokens to the Sequence Wallet Address** for use with the `transfer` command. Use `wallet-info` to see both addresses.

## Command Reference

### create-wallet

Generate a new EOA keypair.

```bash
npx @0xsequence/builder-cli create-wallet --json
```

JSON output:
```json
{
  "privateKey": "0x4c0883a...",
  "address": "0x89D9F8f...",
  "keyStored": true
}
```

### wallet-info

Show EOA and Sequence smart wallet addresses.

```bash
npx @0xsequence/builder-cli wallet-info -k <private-key> -a <access-key> --json
```

Options:
- `-k, --private-key <key>` — Wallet private key (optional if stored)
- `-a, --access-key <key>` — Project access key (required)

JSON output:
```json
{
  "eoaAddress": "0x742BDb3...",
  "sequenceWalletAddress": "0xA71506...",
  "fundingUrl": "https://demo.trails.build/..."
}
```

### login

Authenticate with Sequence Builder.

```bash
npx @0xsequence/builder-cli login -k <private-key> --json
```

Options:
- `-k, --private-key <key>` — Wallet private key (optional if stored)
- `-e, --email <email>` — Email to associate with the account
- `--env <environment>` — Environment: `prod` (default) or `dev`
- `--api-url <url>` — Custom API URL

JSON output:
```json
{
  "success": true,
  "address": "0x742BDb3...",
  "expiresAt": "2026-02-07T12:00:00Z"
}
```

### projects

Manage Sequence Builder projects. Requires login.

```bash
# List all projects
npx @0xsequence/builder-cli projects --json

# Create a new project
npx @0xsequence/builder-cli projects create "My Game" --json

# Create with specific chains
npx @0xsequence/builder-cli projects create "My Game" --chain-ids 137,8453 --json

# Get project details
npx @0xsequence/builder-cli projects get <project-id> --json
```

### apikeys

Manage API keys for a project. Requires login.

```bash
# List all API keys
npx @0xsequence/builder-cli apikeys <project-id> --json

# Get the default API key
npx @0xsequence/builder-cli apikeys default <project-id> --json
```

### transfer

Send an ERC20 token transfer using the Sequence smart wallet. Gas fees are paid with the same token being transferred — no native token needed.

```bash
npx @0xsequence/builder-cli transfer \
  -k <private-key> \
  -a <access-key> \
  -t <token-address> \
  -r <recipient-address> \
  -m <amount> \
  -c <chain-id> \
  --json
```

Options:
- `-k, --private-key <key>` — Wallet private key (optional if stored)
- `-a, --access-key <key>` — Project access key (required)
- `-t, --token <address>` — ERC20 token contract address (required)
- `-r, --recipient <address>` — Recipient address (required)
- `-m, --amount <amount>` — Amount in token units, e.g. `10.5` (required)
- `-c, --chain-id <chainId>` — Chain ID (required)

JSON output:
```json
{
  "success": true,
  "transactionHash": "0xabc123...",
  "from": "0xA71506...",
  "to": "0x123456...",
  "token": "0x833589...",
  "amount": "10.5",
  "symbol": "USDC",
  "chainId": 8453
}
```

### indexer

Query blockchain data using the Sequence Indexer.

```bash
# Get token balances
npx @0xsequence/builder-cli indexer balances <address> \
  -a <access-key> -c <chain-id> --include-metadata --json

# Get native token balance (ETH, MATIC, etc.)
npx @0xsequence/builder-cli indexer native-balance <address> \
  -a <access-key> -c <chain-id> --json

# Get transaction history
npx @0xsequence/builder-cli indexer history <address> \
  -a <access-key> -c <chain-id> --limit 20 --json

# Get token contract info
npx @0xsequence/builder-cli indexer token-info <contract-address> \
  -a <access-key> -c <chain-id> --json
```

## Supported Networks

| Network | Chain ID |
|---------|----------|
| Ethereum | 1 |
| Polygon | 137 |
| Base | 8453 |
| Arbitrum | 42161 |
| Optimism | 10 |
| BSC | 56 |
| Avalanche | 43114 |

Full list: https://status.sequence.info/

## Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Success |
| 1 | General error |
| 10 | Not logged in |
| 11 | Invalid private key |
| 20 | Insufficient funds |
| 30 | No projects found |
| 31 | Project not found |
| 40 | API error |

## Common Workflows

### Full setup from scratch

```bash
export SEQUENCE_PASSPHRASE="my-secret"
npx @0xsequence/builder-cli create-wallet --json
# Save the output — privateKey and address
npx @0xsequence/builder-cli login --json
npx @0xsequence/builder-cli projects create "My App" --json
# Note the accessKey from the output
npx @0xsequence/builder-cli wallet-info -a <access-key> --json
# Fund the sequenceWalletAddress via the fundingUrl
```

### Check balance then transfer

```bash
# Check balance first
npx @0xsequence/builder-cli indexer balances <your-sequence-wallet> \
  -a <access-key> -c 8453 --json

# Send transfer
npx @0xsequence/builder-cli transfer \
  -a <access-key> -t <token> -r <recipient> -m 10 -c 8453 --json
```

### Multi-chain balance check

```bash
# Check across multiple chains
npx @0xsequence/builder-cli indexer balances <address> -a <key> -c 1 --json
npx @0xsequence/builder-cli indexer balances <address> -a <key> -c 137 --json
npx @0xsequence/builder-cli indexer balances <address> -a <key> -c 8453 --json
```

## Configuration

Stored in `~/.sequence-builder/config.json`:
- JWT token for authentication
- Environment settings (prod/dev)
- Encrypted private key (when `SEQUENCE_PASSPHRASE` is set)

## Troubleshooting

**"Not logged in" error:** Run `login` first. JWT tokens expire — re-run login if expired.

**"Invalid private key" error:** Key must be a 64-character hex string (with or without `0x` prefix). If using stored key, verify `SEQUENCE_PASSPHRASE` is correct.

**"Insufficient balance" error:** Send tokens to the **Sequence Wallet Address** (not the EOA). Use `wallet-info` to get the correct address.

**Transfer fails:** Ensure the Sequence wallet has enough of the token being transferred. The same token is used to pay gas fees.

---

## 中文说明

# Sequence Builder CLI

Sequence Builder 的 CLI —— 专为 AI 代理和自动化设计。可从命令行创建钱包、认证、管理项目、查询区块链数据并发送 ERC20 转账。

所有命令都支持 `--json` 以获得机器可读的输出。在以编程方式解析结果时，始终使用 `--json`。

## 前置条件

- Node.js 18+
- 一个 Sequence Builder 账户（首次登录时自动创建）

## 快速开始

```bash
# 1. Create a wallet
npx @0xsequence/builder-cli create-wallet --json

# 2. Login with the private key from step 1
npx @0xsequence/builder-cli login -k <private-key> --json

# 3. Create a project and get an access key
npx @0xsequence/builder-cli projects create "My Project" --json

# 4. Get wallet addresses (EOA + Sequence smart wallet)
npx @0xsequence/builder-cli wallet-info -k <private-key> -a <access-key> --json

# 5. Fund the Sequence wallet via the Trails link from step 4

# 6. Send an ERC20 transfer
npx @0xsequence/builder-cli transfer \
  -k <private-key> -a <access-key> \
  -t <token-address> -r <recipient> \
  -m <amount> -c <chain-id> --json
```

## 加密密钥存储

设置 `SEQUENCE_PASSPHRASE` 以自动加密并将私钥存储在本地。一旦存储，你便无需在每个命令上传递 `-k`。

```bash
export SEQUENCE_PASSPHRASE="your-strong-secret"
npx @0xsequence/builder-cli create-wallet --json
# Private key is now encrypted in ~/.sequence-builder/config.json
# All subsequent commands will use the stored key automatically
```

## 理解钱包地址

此 CLI 使用 **Sequence Smart Wallets** 进行转账：

- **EOA Address** —— 来自你私钥的标准以太坊地址。用于登录和项目所有权。
- **Sequence Wallet Address** —— 可以用 ERC20 代币支付 gas 费的智能合约钱包（无需原生代币）。用于转账。

**始终将代币发送到 Sequence Wallet Address**，以配合 `transfer` 命令使用。使用 `wallet-info` 查看两个地址。

## 命令参考

### create-wallet

生成一个新的 EOA 密钥对。

```bash
npx @0xsequence/builder-cli create-wallet --json
```

JSON 输出：
```json
{
  "privateKey": "0x4c0883a...",
  "address": "0x89D9F8f...",
  "keyStored": true
}
```

### wallet-info

显示 EOA 和 Sequence 智能钱包地址。

```bash
npx @0xsequence/builder-cli wallet-info -k <private-key> -a <access-key> --json
```

选项：
- `-k, --private-key <key>` —— 钱包私钥（已存储则可选）
- `-a, --access-key <key>` —— 项目访问密钥（必需）

JSON 输出：
```json
{
  "eoaAddress": "0x742BDb3...",
  "sequenceWalletAddress": "0xA71506...",
  "fundingUrl": "https://demo.trails.build/..."
}
```

### login

向 Sequence Builder 进行认证。

```bash
npx @0xsequence/builder-cli login -k <private-key> --json
```

选项：
- `-k, --private-key <key>` —— 钱包私钥（已存储则可选）
- `-e, --email <email>` —— 与账户关联的电子邮件
- `--env <environment>` —— 环境：`prod`（默认）或 `dev`
- `--api-url <url>` —— 自定义 API URL

JSON 输出：
```json
{
  "success": true,
  "address": "0x742BDb3...",
  "expiresAt": "2026-02-07T12:00:00Z"
}
```

### projects

管理 Sequence Builder 项目。需要登录。

```bash
# List all projects
npx @0xsequence/builder-cli projects --json

# Create a new project
npx @0xsequence/builder-cli projects create "My Game" --json

# Create with specific chains
npx @0xsequence/builder-cli projects create "My Game" --chain-ids 137,8453 --json

# Get project details
npx @0xsequence/builder-cli projects get <project-id> --json
```

### apikeys

管理项目的 API 密钥。需要登录。

```bash
# List all API keys
npx @0xsequence/builder-cli apikeys <project-id> --json

# Get the default API key
npx @0xsequence/builder-cli apikeys default <project-id> --json
```

### transfer

使用 Sequence 智能钱包发送 ERC20 代币转账。Gas 费用以所转账的同一代币支付 —— 无需原生代币。

```bash
npx @0xsequence/builder-cli transfer \
  -k <private-key> \
  -a <access-key> \
  -t <token-address> \
  -r <recipient-address> \
  -m <amount> \
  -c <chain-id> \
  --json
```

选项：
- `-k, --private-key <key>` —— 钱包私钥（已存储则可选）
- `-a, --access-key <key>` —— 项目访问密钥（必需）
- `-t, --token <address>` —— ERC20 代币合约地址（必需）
- `-r, --recipient <address>` —— 接收方地址（必需）
- `-m, --amount <amount>` —— 以代币单位计的数量，例如 `10.5`（必需）
- `-c, --chain-id <chainId>` —— 链 ID（必需）

JSON 输出：
```json
{
  "success": true,
  "transactionHash": "0xabc123...",
  "from": "0xA71506...",
  "to": "0x123456...",
  "token": "0x833589...",
  "amount": "10.5",
  "symbol": "USDC",
  "chainId": 8453
}
```

### indexer

使用 Sequence Indexer 查询区块链数据。

```bash
# Get token balances
npx @0xsequence/builder-cli indexer balances <address> \
  -a <access-key> -c <chain-id> --include-metadata --json

# Get native token balance (ETH, MATIC, etc.)
npx @0xsequence/builder-cli indexer native-balance <address> \
  -a <access-key> -c <chain-id> --json

# Get transaction history
npx @0xsequence/builder-cli indexer history <address> \
  -a <access-key> -c <chain-id> --limit 20 --json

# Get token contract info
npx @0xsequence/builder-cli indexer token-info <contract-address> \
  -a <access-key> -c <chain-id> --json
```

## 支持的网络

| 网络 | Chain ID |
|---------|----------|
| Ethereum | 1 |
| Polygon | 137 |
| Base | 8453 |
| Arbitrum | 42161 |
| Optimism | 10 |
| BSC | 56 |
| Avalanche | 43114 |

完整列表：https://status.sequence.info/

## 退出码

| 码 | 含义 |
|------|---------|
| 0 | 成功 |
| 1 | 一般错误 |
| 10 | 未登录 |
| 11 | 私钥无效 |
| 20 | 资金不足 |
| 30 | 未找到项目 |
| 31 | 项目未找到 |
| 40 | API 错误 |

## 常见工作流

### 从零开始的完整设置

```bash
export SEQUENCE_PASSPHRASE="my-secret"
npx @0xsequence/builder-cli create-wallet --json
# Save the output — privateKey and address
npx @0xsequence/builder-cli login --json
npx @0xsequence/builder-cli projects create "My App" --json
# Note the accessKey from the output
npx @0xsequence/builder-cli wallet-info -a <access-key> --json
# Fund the sequenceWalletAddress via the fundingUrl
```

### 先查询余额再转账

```bash
# Check balance first
npx @0xsequence/builder-cli indexer balances <your-sequence-wallet> \
  -a <access-key> -c 8453 --json

# Send transfer
npx @0xsequence/builder-cli transfer \
  -a <access-key> -t <token> -r <recipient> -m 10 -c 8453 --json
```

### 多链余额查询

```bash
# Check across multiple chains
npx @0xsequence/builder-cli indexer balances <address> -a <key> -c 1 --json
npx @0xsequence/builder-cli indexer balances <address> -a <key> -c 137 --json
npx @0xsequence/builder-cli indexer balances <address> -a <key> -c 8453 --json
```

## 配置

存储在 `~/.sequence-builder/config.json` 中：
- 用于认证的 JWT 令牌
- 环境设置（prod/dev）
- 加密的私钥（当设置了 `SEQUENCE_PASSPHRASE` 时）

## 故障排查

**“Not logged in”错误：** 先运行 `login`。JWT 令牌会过期 —— 过期时重新运行 login。

**“Invalid private key”错误：** 密钥必须是 64 字符的十六进制字符串（带或不带 `0x` 前缀）。如果使用已存储的密钥，请验证 `SEQUENCE_PASSPHRASE` 是否正确。

**“Insufficient balance”错误：** 将代币发送到 **Sequence Wallet Address**（而非 EOA）。使用 `wallet-info` 获取正确的地址。

**转账失败：** 确保 Sequence 钱包拥有足够的所转账代币。同一代币也用于支付 gas 费。
