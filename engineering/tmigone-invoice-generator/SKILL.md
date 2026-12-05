---
name: invoice-generator
description: 从 JSON 数据生成专业的 PDF 发票。当用户需要创建包含公司/客户详细信息和行项目的发票、开票凭证或付款请求时使用。
description_en: "Generate professional PDF invoices from JSON data. Used when the user needs to create an invoice, billing voucher or payment request containing company/customer details and line items."
description_ar: "قم بإنشاء فواتير PDF احترافية من بيانات JSON. يتم استخدامه عندما يحتاج المستخدم إلى إنشاء فاتورة أو قسيمة فواتير أو طلب دفع يحتوي على تفاصيل الشركة/العميل والبنود."
description_ms: "Jana invois PDF profesional daripada data JSON. Gunakan apabila pengguna perlu mencipta invois, baucar bil atau permintaan pembayaran yang mengandungi butiran syarikat/pelanggan dan item baris."
description_vi: "Tạo hóa đơn PDF chuyên nghiệp từ dữ liệu JSON. Sử dụng khi người dùng cần tạo hóa đơn, chứng từ thanh toán hoặc yêu cầu thanh toán có thông tin chi tiết công ty/khách hàng và các mục hàng."
metadata: {"clawdbot":{"emoji":"🧾","requires":{"bins":["node","jq","weasyprint"],"env":["INVOICE_DIR"]},"primaryEnv":"INVOICE_DIR"}}
---

# Invoice Generator

Generate PDF invoices from structured JSON data.

## Setup

1. Install Node.js dependencies:

```bash
cd invoice-generator && npm install
```

2. Set `INVOICE_DIR` environment variable (or in `skills.entries.invoice-generator.env`):

```bash
export INVOICE_DIR="/path/to/your/invoices"
```

This creates the directory structure:
```
$INVOICE_DIR/
├── configs/    # Optional: saved invoice configs
└── invoices/   # Generated PDF output
```

## Usage

```bash
# From stdin (on-the-fly)
cat invoice-data.json | {baseDir}/scripts/generate.sh

# From a full file path
{baseDir}/scripts/generate.sh /path/to/invoice-data.json

# From a saved config (looks in $INVOICE_DIR/configs/)
{baseDir}/scripts/generate.sh client-template
# Loads: $INVOICE_DIR/configs/client-template.json

# Output goes to: $INVOICE_DIR/invoices/invoice-{number}.pdf (auto-versions if exists)
```

## Input Data Format

The JSON input must contain these fields:

```json
{
  "company": {
    "name": "Your Company",
    "address": "123 Main St",
    "cityStateZip": "City, State, 12345",
    "country": "Country"
  },
  "client": {
    "name": "Client Name",
    "address": "456 Client Ave",
    "cityStateZip": "City, State, 67890",
    "country": "Country",
    "taxId": "TAX123"
  },
  "invoice": {
    "number": "INV-2025.01",
    "date": "Jan 15 2025",
    "dueDate": "Jan 30 2025"
  },
  "items": [
    {
      "description": "Service description",
      "rate": "1000.00",
      "currency": "USD"
    }
  ],
  "totals": {
    "currency": "USD",
    "total": "1,000.00"
  }
}
```

See [references/data-schema.md](references/data-schema.md) for complete field documentation.

## Output

The script outputs the path to the generated PDF file on success:

```
$INVOICE_DIR/invoices/invoice-INV-2025.01.pdf
# If that filename already exists, the script will write:
# $INVOICE_DIR/invoices/invoice-INV-2025.01-2.pdf (then -3, etc.)
```

## Error Handling

- Exits with code 1 if JSON is invalid or missing required fields
- Exits with code 2 if weasyprint fails to generate PDF
- Error messages are written to stderr
