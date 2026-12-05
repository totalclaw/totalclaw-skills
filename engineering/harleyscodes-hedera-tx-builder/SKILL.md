---
name: hedera-tx-builder
description: 构建并签署 Hedera 交易。用于：(1) 创建 HBAR 转账，(2) 代币操作，(3) 智能合约调用，(4) 提交到 Hedera 网络。
description_en: "Build and sign Hedera transactions. Used for: (1) creating HBAR transfers, (2) token operations, (3) smart contract calls, (4) submitting to the Hedera network."
description_ar: "بناء وتوقيع معاملات الخضيرة. يستخدم من أجل: (1) إنشاء تحويلات HBAR، (2) عمليات الرمز المميز، (3) مكالمات العقود الذكية، (4) التقديم إلى شبكة Hedera."
description_ms: "Bina dan tandatangani transaksi Hedera. Untuk: (1) cipta pemindahan HBAR, (2) operasi token, (3) panggilan kontrak pintar, (4) hantar ke rangkaian Hedera."
description_vi: "Xây dựng và ký giao dịch Hedera. Dùng để: (1) tạo chuyển khoản HBAR, (2) thao tác token, (3) gọi hợp đồng thông minh, (4) gửi lên mạng Hedera."

---

# Hedera Transaction Builder

## Setup

```bash
npm install @hashgraph/sdk
```

## Client Setup

```typescript
import { Client, AccountBalanceQuery, Hbar } from '@hashgraph/sdk';

const client = Client.forMainnet();
// Or for testnet:
const client = Client.forTestnet();
```

## Transfer HBAR

```typescript
import { TransferTransaction, Hbar } from '@hashgraph/sdk';

const tx = new TransferTransaction()
  .addHbarTransfer(fromAccountId, new Hbar(-100)) // send
  .addHbarTransfer(toAccountId, new Hbar(100))    // receive
  .setTransactionMemo("Payment for goods");

// Sign with hashpack or operator
const signTx = await tx.sign(operatorKey);
const result = await signTx.execute(client);
```

## Key Transaction Types

### AccountCreate
```typescript
new AccountCreateTransaction()
  .setKey(publicKey)
  .setInitialBalance(new Hbar(10))
  .setAccountMemo("My account");
```

### TokenAssociate
```typescript
new TokenAssociateTransaction()
  .setAccountId(accountId)
  .setTokenIds([tokenId1, tokenId2]);
```

### TopicMessage
```typescript
new TopicMessageTransaction()
  .setTopicId(topicId)
  .setMessage("Hello Hedera!");
```

## Network Endpoints

- **Mainnet**: `https://mainnet.hashio.io/api`
- **Testnet**: `https://testnet.hashio.io/api`

## Important Concepts

- **Hbar**: 1 HBAR = 100,000,000 tinybars
- **Account ID**: Format `shard.realm.num` (e.g., `0.0.12345`)
- **Transaction Fee**: Small HBAR fee for each transaction
- **Transaction Valid Duration**: 180 seconds by default
