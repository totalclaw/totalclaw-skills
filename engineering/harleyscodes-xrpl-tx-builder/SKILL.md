---
name: xrpl-tx-builder
description: 构建并签署 XRP 账本交易。用于：(1) 创建支付交易，(2) 构建 NFT 铸币/销毁交易，(3) 使用 Xaman 钱包签名，(4) 提交到 XRPL。
description_en: "Construct and sign XRP ledger transactions. Used to: (1) create payment transactions, (2) construct NFT mint/burn transactions, (3) sign using a Xaman wallet, (4) submit to XRPL."
description_ar: "إنشاء وتوقيع معاملات دفتر الأستاذ XRP. يُستخدم من أجل: (1) إنشاء معاملات الدفع، (2) إنشاء معاملات NFT Mint/Burn، (3) التوقيع باستخدام محفظة Xaman، (4) الإرسال إلى XRPL."
description_ms: "Bina dan tandatangani transaksi lejar XRP. Untuk: (1) cipta transaksi pembayaran, (2) bina transaksi cetak/bakar NFT, (3) tandatangan dengan dompet Xaman, (4) hantar ke XRPL."
description_vi: "Xây dựng và ký giao dịch sổ cái XRP. Dùng để: (1) tạo giao dịch thanh toán, (2) xây dựng giao dịch đúc/hủy NFT, (3) ký bằng ví Xaman, (4) gửi lên XRPL."

---

# XRPL Transaction Builder

## Setup

```bash
npm install xrpl
```

## Basic Payment

```typescript
import { Client, Wallet, Payment } from 'xrpl';

const client = new Client('wss://xrplcluster.com');

// Build payment tx
const tx: Payment = {
  TransactionType: 'Payment',
  Account: wallet.address,
  Destination: 'rDestinationAddress...',
  Amount: '1000000', // drops (1 XRP = 1,000,000 drops)
  DestinationTag: 12345 // optional
};
```

## Submit Transaction (Xaman Signed)

```typescript
// After user signs with Xaman, submit:
const txBlob = signedTransactionBlob; // from Xaman payload
const result = await client.submit(txBlob);
```

## Common Transaction Types

### Payment
```typescript
{
  TransactionType: 'Payment',
  Account: 'r...',
  Destination: 'r...',
  Amount: '1000000', // drops
  DestinationTag: 123
}
```

### NFTokenMint
```typescript
{
  TransactionType: 'NFTokenMint',
  Account: 'r...',
  NFTokenTaxon: 0,
  Issuer: 'r...',
  TransferFee: 5000, // 5% royalty
  Flags: 8, // burnable
  URI: 'ipfs://...'
}
```

### SetAccountRoot
```typescript
{
  TransactionType: 'SetAccountRoot',
  Account: 'r...',
  EmailHash: 'abc123...',
  Domain: 'example.com'
}
```

## Key Concepts

- **Drops**: 1 XRP = 1,000,000 drops
- **Address**: Classic r-address (starts with 'r')
- **Destination Tag**: Optional memo for payments
- **Flags**: Transaction-specific options (see XRPL docs)

## RPC Endpoints

- `wss://xrplcluster.com` (public)
- `wss://s1.ripple.com` (Ripple)
