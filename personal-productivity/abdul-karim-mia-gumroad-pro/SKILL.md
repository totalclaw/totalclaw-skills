---
name: gumroad-pro
description: |
  针对产品、销售、许可证、折扣、付款和 Webhook 的全面 Gumroad 商家管理。当 Claude 需要执行以下操作时使用：(1) 管理数字或实体库存，(2) 监督交易并处理退款/发货，(3) 验证或轮换许可证密钥，(4) 管理优惠代码，或 (5) 监控付款历史记录和存储 Webhooks。
description_en: "Comprehensive Gumroad merchant management for products, sales, licenses, discounts, payments, and webhooks. Use when Claude needs to: (1) manage digital or physical inventory, (2) oversee transactions and handle refunds/shipping, (3) verify or rotate license keys, (4) manage offer codes, or (5) monitor payment history and store webhooks."
description_ar: "إدارة شاملة لتاجر Gumroad تشمل المنتجات والمبيعات والتراخيص والخصومات والمدفوعات وخطافات الويب. يُستخدم عندما يحتاج Claude إلى: (1) إدارة المخزون الرقمي أو المادي، (2) الإشراف على المعاملات ومعالجة المبالغ المستردة/الشحن، (3) التحقق من مفاتيح الترخيص أو تدويرها، (4) إدارة أكواد الخصم، أو (5) مراقبة سجل المدفوعات وتخزين خطافات الويب."
description_ms: "Pengurusan pedagang Gumroad menyeluruh untuk produk, jualan, lesen, diskaun, pembayaran dan Webhook. Gunakan apabila Claude perlu: (1) mengurus inventori digital atau fizikal, (2) menyelia transaksi dan mengendalikan bayaran balik/penghantaran, (3) mengesahkan atau memutar kunci lesen, (4) mengurus kod diskaun, atau (5) memantau sejarah pembayaran dan menyimpan Webhook."
description_vi: "Quản lý thương nhân Gumroad toàn diện cho sản phẩm, bán hàng, giấy phép, giảm giá, thanh toán và Webhook. Sử dụng khi Claude cần: (1) quản lý kho kỹ thuật số hoặc vật lý, (2) giám sát giao dịch và xử lý hoàn tiền/giao hàng, (3) xác minh hoặc luân chuyển khóa giấy phép, (4) quản lý mã ưu đãi, hoặc (5) giám sát lịch sử thanh toán và lưu trữ Webhooks."
metadata:
  {
    "openclaw":
      {
        "requires": { "bins": ["node"], "env": ["GUMROAD_ACCESS_TOKEN", "API_KEY"], "config": [] },
        "primaryEnv": "GUMROAD_ACCESS_TOKEN"
      }
  }
---

# Gumroad Pro

## 🛑 AI PROTOCOL
1. **PRIORITIZE HANDLER**: Always attempt to use the interactive button-based GUI (handled by `handler.js`) for the best merchant experience.
2. **CLI AS FALLBACK**: Only use `scripts/gumroad-pro.js` via the CLI for complex data retrieval or specific actions not available in the GUI.
3. **USE --json**: When using the CLI, **ALWAYS** use the `--json` flag and check for `"success": true`.
4. **REDUCE SPAM**: Use `action: 'edit'` in `renderResponse` for all menu transitions and state updates. Only use `action: 'send'` for the initial menu or when the context fundamentally changes.
5. **HANDLE ERRORS**: Read the `"error"` field in JSON responses to inform the user of failures.

## ❓ Navigation & Data
- **Primary Interaction**: Use the adaptive logic in `handler.js`. See [handler-guide.md]({baseDir}/references/handler-guide.md) for interaction patterns, [ui-rendering.md]({baseDir}/references/ui-rendering.md) for rendering protocols, and [changelog.md]({baseDir}/references/changelog.md) for version history. Respond with button callback data (e.g., `gp:products`) or digits (1, 2, 3) where applicable.
- **Secondary Interaction**: Use `scripts/gumroad-pro.js` for direct actions. See [api-reference.md]({baseDir}/references/api-reference.md) for command specs.

## 🔑 Authentication
The skill requires a **Gumroad API Key**. It looks for the following environment variables (in order of preference):
1. `GUMROAD_ACCESS_TOKEN`
2. `API_KEY`

### Configuration
You can set this in your `~/.openclaw/openclaw.json` using the `apiKey` convenience field:
```json
{
  "skills": {
    "entries": {
      "gumroad-pro": {
        "enabled": true,
        "apiKey": "YOUR_GUMROAD_TOKEN"
      }
    }
  }
}
```
The platform will automatically inject your `apiKey` into the preferred `GUMROAD_ACCESS_TOKEN` variable.

## 🛠️ Workflows

### Product Inventory
- List all digital assets to monitor sales and availability.
- Toggle publication status or delete obsolete items.
- View [detailed product commands]({baseDir}/references/api-reference.md#1-products).

### Sales & Fulfillment
- Search transactions by email.
- Process refunds or mark physical goods as shipped.
- View [detailed sales commands]({baseDir}/references/api-reference.md#2-sales).

### Licensing
- Verify keys for software distribution.
- Manage usage counts or rotate keys for security.
- View [detailed license commands]({baseDir}/references/api-reference.md#3-licenses).

### Offer Management
- Create, list, or remove discount codes for marketing campaigns.
- View [detailed discount commands]({baseDir}/references/api-reference.md#4-discounts-offer-codes).

---
Developed for the OpenClaw community by [Abdul Karim Mia](https://github.com/abdul-karim-mia).
