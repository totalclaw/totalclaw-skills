---
name: unhuman
description: 通过 un human.domains 搜索、注册和管理域名。使用代理钱包用比特币付款。当用户想要查找可用域、注册新域、管理 DNS 记录、更新名称服务器或续订域时使用。
description_en: "Search, register and manage domain names with un human.domains. Pay with Bitcoin using a proxy wallet. Used when users want to find available domains, register new domains, manage DNS records, update name servers, or renew domains."
description_ar: "البحث عن أسماء النطاقات وتسجيلها وإدارتها باستخدام un human.domains. ادفع باستخدام Bitcoin باستخدام محفظة الوكيل. يُستخدم عندما يريد المستخدمون العثور على النطاقات المتاحة، أو تسجيل نطاقات جديدة، أو إدارة سجلات DNS، أو تحديث خوادم الأسماء، أو تجديد النطاقات."
description_ms: "Cari, daftar dan urus domain melalui un human.domains. Bayar dengan Bitcoin menggunakan dompet proksi. Gunakan apabila pengguna ingin mencari domain tersedia, mendaftar domain baharu, mengurus rekod DNS, mengemas kini pelayan nama atau memperbaharui domain."
description_vi: "Tìm kiếm, đăng ký và quản lý tên miền qua un human.domains. Thanh toán bằng Bitcoin qua ví đại lý. Sử dụng khi người dùng muốn tìm tên miền khả dụng, đăng ký tên miền mới, quản lý bản ghi DNS, cập nhật máy chủ tên hoặc gia hạn tên miền."
metadata:
  {
    "openclaw":
      {
        "requires": { "bins": ["npx"] },
        "install":
          [
            {
              "id": "unhuman-npm",
              "kind": "node",
              "package": "unhuman",
              "bins": ["unhuman"],
              "label": "Install unhuman CLI (npm)",
            },
          ],
      },
  }
---

# unhuman — Domain Management CLI

Register and manage domains at [unhuman.domains](https://unhuman.domains), paid with bitcoin via Lightning Network.

- **npm package**: [unhuman](https://www.npmjs.com/package/unhuman) (published by moneydevkit)
- **Source**: Domain registration API at unhuman.domains

## Commands

### Search domains

```bash
npx unhuman domains search myproject
npx unhuman domains search myproject --tld com,dev,xyz
npx unhuman domains search myproject --json
```

### Register a domain

```bash
# Manual payment (prints Lightning invoice, waits for preimage)
npx unhuman domains register mysite.xyz --email recovery@example.com

# Auto-pay with agent-wallet (requires explicit --wallet flag)
npx unhuman domains register mysite.xyz --wallet --email recovery@example.com
```

- `--email` sets recovery email (recommended)
- On success, stores management token to `~/.unhuman/tokens.json`

### Domain info

```bash
npx unhuman domains info mysite.xyz
```

### DNS records

```bash
npx unhuman domains dns mysite.xyz
npx unhuman domains dns set mysite.xyz --records '[{"type":"A","name":"@","value":"1.2.3.4","ttl":3600}]'
```

### Update nameservers

```bash
npx unhuman domains nameservers mysite.xyz ns1.example.com ns2.example.com
```

### Renew a domain

```bash
npx unhuman domains renew mysite.xyz
npx unhuman domains renew mysite.xyz --wallet --period 2
```

### Recover management token

```bash
npx unhuman domains recover mysite.xyz --email recovery@example.com
npx unhuman domains recover mysite.xyz --email recovery@example.com --code 123456
```

### List stored tokens

```bash
npx unhuman domains tokens
```

## Payment with --wallet flag

The `--wallet` flag enables autonomous payment via `@moneydevkit/agent-wallet`. **Only use when the user explicitly requests autonomous payment.**

Requires:
- A running agent-wallet daemon (`npx @moneydevkit/agent-wallet start`)
- Sufficient balance in the wallet

Flow: submit request → receive 402 with Lightning invoice → agent-wallet pays → retry with preimage.

**⚠️ Always confirm with the user before using --wallet.** This flag triggers a real bitcoin payment. Without --wallet, the CLI prints the invoice for the user to pay manually.

## Credentials & Storage

- **Management tokens**: Stored at `~/.unhuman/tokens.json` after successful registration. These tokens are required for DNS/nameserver/renewal operations. Protect this file.
- **No API keys required**: Domain search is free. Registration/renewal uses the MDK 402 payment protocol (pay-per-use via Lightning invoice).
- **agent-wallet**: If using --wallet, the wallet daemon must be initialized and running. The wallet's mnemonic and keys are managed separately by agent-wallet at `~/.agent-wallet/`.

## Notes

- All commands support `--json` for machine-readable output
- Prices are in USD, paid in bitcoin at current exchange rate
- Recovery email is optional but strongly recommended for token recovery
