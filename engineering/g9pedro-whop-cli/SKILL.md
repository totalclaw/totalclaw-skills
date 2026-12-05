---
name: whop-cli
version: 1.0.0
description: 管理 Whop 数字产品商店 — 创建产品、计划、跟踪付款、管理会员资格。使用场合：销售数字产品、管理 Whop 商店。请勿在以下情况下使用：非 Whop 支付平台。
description_en: "Manage Whop digital product store—create products, programs, track payments, manage memberships. Use cases: Selling digital products, managing Whop stores. Do not use under the following circumstances: Non-Whop payment platforms."
description_ar: "إدارة متجر المنتجات الرقمية Whop - إنشاء المنتجات والبرامج وتتبع المدفوعات وإدارة العضويات. حالات الاستخدام: بيع المنتجات الرقمية، وإدارة متاجر Whop. لا تستخدمه في الظروف التالية: منصات الدفع غير التابعة لشركة Whop."
description_ms: "Urus kedai produk digital Whop — cipta produk, pelan, jejak pembayaran, urus keahlian. Bila digunakan: menjual produk digital, mengurus kedai Whop. Jangan gunakan: platform pembayaran bukan Whop."
description_vi: "Quản lý cửa hàng sản phẩm số Whop — tạo sản phẩm, gói, theo dõi thanh toán, quản lý tư cách thành viên. Trường hợp sử dụng: bán sản phẩm số, quản lý cửa hàng Whop. Không sử dụng trong trường hợp: nền tảng thanh toán không phải Whop."
metadata:
  openclaw:
    emoji: "🏪"
    requires:
      bins: []
      env: ["WHOP_API_KEY", "WHOP_COMPANY_ID"]
    install:
      - id: npm-sdk
        kind: command
        command: "npm install -g @whop/sdk"
        label: "Install Whop SDK"
---

# Whop Store Management

Manage your Whop digital products store via API.

## Setup

1. Get API key from Whop dashboard → Settings → Developer
2. Set environment variables:
   ```bash
   export WHOP_API_KEY="apik_..."
   export WHOP_COMPANY_ID="biz_..."
   ```

## Usage

```javascript
import { default as Whop } from '@whop/sdk';
const client = new Whop();
const CID = process.env.WHOP_COMPANY_ID;

// List products
const products = await client.products.list({ company_id: CID });

// Create product
const product = await client.products.create({
  company_id: CID,
  title: 'My Product'
});

// Create pricing plan
const plan = await client.plans.create({
  product_id: product.id,
  company_id: CID,
  plan_type: 'one_time', // or 'renewal'
  initial_price: 29,
  base_currency: 'usd'
});
// plan.purchase_url = checkout link

// Check payments
const payments = await client.payments.list({ company_id: CID });

// Check memberships
const members = await client.memberships.list({ company_id: CID });
```

## Available Resources

products, plans, payments, memberships, experiences, files, webhooks,
promoCodes, courses, forums, chatChannels, checkoutConfigurations,
reviews, leads, notifications

## Built by Versatly

Store: https://whop.com/versatly-holdings/
Products: https://store.versatlygroup.com
