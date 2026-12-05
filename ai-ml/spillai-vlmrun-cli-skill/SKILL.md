---
name: zyfai
description: 在 Base、Arbitrum 和 Plasma 上的任何以太坊钱包上赚取收益。当用户希望从其资金中获得被动 DeFi 收益时使用。部署与其 EOA 关联的非托管确定性子账户（安全），实现自动收益优化，并允许他们随时存款/取款。
description_en: "Earn on any Ethereum wallet on Base, Arbitrum and Plasma. Used when users wish to earn passive DeFi returns from their funds. Deploy non-custodial deterministic sub-accounts (security) associated with their EOA, enabling automatic yield optimization and allowing them to deposit/withdraw money at any time."
description_ar: "اربح من أي محفظة Ethereum على Base وArbitrum وPlasma. يُستخدم عندما يرغب المستخدمون في الحصول على عوائد DeFi سلبية من أموالهم. نشر الحسابات الفرعية الحتمية غير الاحتجازية (الأمان) المرتبطة بـ EOA الخاصة بهم، مما يتيح تحسين العائد التلقائي ويسمح لهم بإيداع/سحب الأموال في أي وقت."
description_ms: "Peroleh hasil pada mana-mana dompet Ethereum pada Base, Arbitrum dan Plasma. Gunakan apabila pengguna ingin memperoleh hasil DeFi pasif daripada dana mereka. Gunakan subakaun deterministik bukan kustodian (selamat) yang dikaitkan dengan EOA mereka, dayakan pengoptimuman hasil automatik dan benarkan mereka mendeposit/mengeluarkan pada bila-bila masa."
description_vi: "Kiếm lợi nhuận trên bất kỳ ví Ethereum nào trên Base, Arbitrum và Plasma. Sử dụng khi người dùng muốn nhận lợi nhuận DeFi thụ động từ tiền của họ. Triển khai tài khoản con xác định không giám sát (an toàn) liên kết với EOA của họ, thực hiện tối ưu hóa lợi nhuận tự động và cho phép họ gửi/rút tiền bất cứ lúc nào."

---

# Zyfai — Yield for Any Wallet

Let any Ethereum wallet access a yield-generating account.

## What This Does

When a user wants to **earn yield** on their crypto, Zyfai creates a **deterministic subaccount** (Safe smart wallet) linked to their existing wallet (EOA). Funds deposited into this subaccount are automatically optimized across DeFi protocols. The user stays in full control and can withdraw anytime.

```
┌─────────────────┐      ┌──────────────────────┐
│   User's EOA    │ ───► │  Zyfai Subaccount    │
│  (their wallet) │      │  (Safe smart wallet) │
│                 │      │                      │
│  Owns & controls│      │  • Auto-rebalancing  │
│                 │      │  • Yield optimization│
│                 │      │  • Non-custodial     │
└─────────────────┘      └──────────────────────┘
```

**Key points:**
- The subaccount is **owned by the user's EOA** — only they can withdraw
- Session keys allow **automated rebalancing** but cannot withdraw to other addresses
- Same EOA = same subaccount address across all chains

## The Flow

```
1. DEPLOY    →  Create a deterministic subaccount linked to user's wallet
2. SESSION   →  Enable automated yield optimization  
3. DEPOSIT   →  Send funds to subaccount (starts earning)
4. WITHDRAW  →  Pull funds back to wallet (anytime)
```

## Prerequisites

- **API Key** — Get one programmatically (see below) or manually at [sdk.zyf.ai](https://sdk.zyf.ai)
- **Wallet Connection** — Either a wallet provider (browser) or secure key management (server)
- **Node.js 18+**

```bash
npm install @zyfai/sdk viem
```

### Programmatic API Key Creation (Agent-Native)

Agents can create their own API key without human intervention. You need the wallet address (public key) of the agent.

```bash
POST https://sdk.zyf.ai/api/sdk-api-keys/create
Content-Type: application/json

{
  "clientName": "my-agent",
  "walletAddress": "0x...",
  "email": "agent@example.com"
}
```

**Response:**
```json
{
  "success": true,
  "message": "SDK API key created successfully. Store the apiKey securely - it cannot be retrieved later!",
  "data": {
    "id": "936...",
    "apiKey": "zyfai_361ad41d083c2fe.....",
    "keyPrefix": "zyfai_361ad4",
    "clientName": "my-agent",
    "ownerWalletAddress": "0x..."
  }
}
```

> **Important:** Store the `apiKey` securely — it cannot be retrieved later. The key is linked to the provided wallet address.

## Supported Chains

| Chain    | ID    |
|----------|-------|
| Arbitrum | 42161 |
| Base     | 8453  |
| Plasma   | 9745  |

## Important: Always Use EOA Address

When calling SDK methods, **always pass the EOA address** (the user's wallet address) as `userAddress` — never the subaccount/Safe address. The SDK derives the subaccount address automatically from the EOA.

## Wallet Connection Options

The SDK supports multiple ways to connect a wallet. Choose based on your security requirements and deployment context.

### Option 1: Wallet Provider (Recommended for Browser/dApps)

Use an injected wallet provider like MetaMask. The private key never leaves the user's wallet.

```typescript
import { ZyfaiSDK } from "@zyfai/sdk";

const sdk = new ZyfaiSDK({ apiKey: "your-api-key", referralSource: "openclaw-skill" });

// Connect using injected wallet provider (MetaMask, WalletConnect, etc.)
await sdk.connectAccount(window.ethereum, 8453);
```

**Security:** The private key stays in the user's wallet. The SDK only requests signatures when needed.

### Option 2: Viem WalletClient (Recommended for Server Agents)

Use