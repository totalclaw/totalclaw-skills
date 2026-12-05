---
name: akaunting
description: 通过 REST API 与 Akaunting 开源会计软件交互。用于创建发票、跟踪收入/支出、管理帐户和簿记自动化。会计、簿记、发票、费用、收入跟踪或 Akaunting 提及的触发器。
description_en: "Interact with Akaunting open source accounting software via REST API. Used to create invoices, track income/expenses, manage accounts and automate bookkeeping. Accounting, bookkeeping, invoicing, expenses, revenue tracking, or Akaunting mention triggers."
description_ar: "تفاعل مع برنامج المحاسبة مفتوح المصدر Akaunting عبر REST API. يستخدم لإنشاء الفواتير وتتبع الدخل/المصروفات وإدارة الحسابات وأتمتة مسك الدفاتر. المحاسبة، ومسك الدفاتر، والفواتير، والنفقات، وتتبع الإيرادات، أو مشغلات الإشارة Akaunting."
description_ms: "Berinteraksi dengan perisian perakaunan sumber terbuka Akaunting melalui REST API. Untuk mencipta invois, menjejak hasil/perbelanjaan, mengurus akaun dan automasi pembukuan. Pencetus untuk perakaunan, pembukuan, invois, perbelanjaan, penjejakan hasil atau sebutan Akaunting."
description_vi: "Tương tác với phần mềm kế toán mã nguồn mở Akaunting qua REST API. Dùng để tạo hóa đơn, theo dõi thu nhập/chi phí, quản lý tài khoản và tự động hóa ghi sổ kế toán. Kích hoạt khi nhắc đến kế toán, ghi sổ, hóa đơn, chi phí, theo dõi thu nhập hoặc Akaunting."

---

# Akaunting Skill

CLI and API integration for Akaunting, a free open-source accounting platform.

## Quick Start

```bash
# Test connection
akaunting ping

# List data
akaunting accounts
akaunting categories  
akaunting transactions

# Create transactions
akaunting income --amount 100 --category Sales --description "Payment received"
akaunting expense --amount 50 --category Other --description "Office supplies"
```

## Setup

### 1. Deploy Akaunting

```bash
# Use the provided docker-compose
cp skills/akaunting/assets/docker-compose.yml ~/akaunting/
cd ~/akaunting && docker compose up -d
```

Access web UI at `http://YOUR_IP:8080` and complete the setup wizard.

### 2. Apply Required Fix

**Critical:** Akaunting has a bug where module event listeners don't auto-register. Run:

```bash
python3 skills/akaunting/scripts/fix_event_listener.py
```

Or manually add to `/var/www/html/app/Providers/Event.php` in the `$listen` array:

```php
'App\Events\Module\PaymentMethodShowing' => [
    'Modules\OfflinePayments\Listeners\ShowAsPaymentMethod',
],
```

### 3. Configure Credentials

```bash
mkdir -p ~/.config/akaunting
cat > ~/.config/akaunting/config.json << EOF
{
  "url": "http://YOUR_IP:8080",
  "email": "your@email.com",
  "password": "your-password"
}
EOF
```

Or set environment variables: `AKAUNTING_URL`, `AKAUNTING_EMAIL`, `AKAUNTING_PASSWORD`

## CLI Commands

| Command | Description |
|---------|-------------|
| `akaunting ping` | Test API connection |
| `akaunting accounts` | List bank accounts |
| `akaunting categories [--type income\|expense]` | List categories |
| `akaunting transactions [--type income\|expense]` | List transactions |
| `akaunting items` | List products/services |
| `akaunting income --amount X --category Y` | Create income |
| `akaunting expense --amount X --category Y` | Create expense |
| `akaunting item --name X --price Y` | Create item |

Add `--json` to any command for JSON output.

## API Reference

See `references/api.md` for full endpoint documentation.

### Key Endpoints

- `GET /api/ping` - Health check
- `GET/POST /api/accounts` - Bank accounts
- `GET/POST /api/categories` - Income/expense categories
- `GET/POST /api/transactions` - Income/expense records
- `GET/POST /api/items` - Products/services

Authentication: HTTP Basic Auth with user email/password. User needs `read-api` permission (Admin role has this by default).

## Troubleshooting

**"Payment method is invalid" error:**
The event listener fix wasn't applied. Run `fix_event_listener.py`.

**401 Unauthorized:**
Check credentials in config.json. User must have API access permission.

**403 Forbidden on contacts/documents:**
User needs additional permissions for these endpoints.
