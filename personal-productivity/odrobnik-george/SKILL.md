---
name: george
description: 自动化 George 网上银行（Erste 银行 / Sparkasse Austria）：登录/注销、列出帐户以及通过 Playwright 获取交易。
description_en: "Automate George Online Banking (Erste Bank / Sparkasse Austria): login/logout, list accounts and get transactions via Playwright."
description_ar: "أتمتة الخدمات المصرفية عبر الإنترنت لجورج (Erste Bank / Sparkasse Austria): تسجيل الدخول/الخروج، وقائمة الحسابات والحصول على المعاملات عبر Playwright."
description_ms: "Automasikan perbankan dalam talian George (Erste Bank / Sparkasse Austria): log masuk/keluar, senaraikan akaun dan dapatkan transaksi melalui Playwright."
description_vi: "Tự động hóa ngân hàng trực tuyến George (Erste Bank / Sparkasse Austria): đăng nhập/đăng xuất, liệt kê tài khoản và lấy giao dịch qua Playwright."
summary: "George banking automation: login, accounts, transactions."
version: 1.5.3
homepage: https://github.com/odrobnik/george-skill
metadata:
  openclaw:
    emoji: "🏦"
    requires:
      bins: ["python3", "playwright"]
      python: ["playwright"]
---

# George Banking Automation

Fetch current account balances, stock portfolio, and transactions for all account types (checking, savings, depots) in JSON format for automatic processing. Uses Playwright to automate George (Erste Bank / Sparkasse Austria).

**Entry point:** `{baseDir}/scripts/george.py`

## Setup

See [SETUP.md](SETUP.md) for prerequisites and setup instructions.

## Commands

```bash
python3 {baseDir}/scripts/george.py login
python3 {baseDir}/scripts/george.py logout
python3 {baseDir}/scripts/george.py accounts
python3 {baseDir}/scripts/george.py transactions --account <id|iban> --from YYYY-MM-DD --until YYYY-MM-DD
python3 {baseDir}/scripts/george.py datacarrier-list [--json] [--state OPEN|CLOSED]
python3 {baseDir}/scripts/george.py datacarrier-upload <file> [--type pain.001] [--out <dir>] [--wait-done] [--wait-done-timeout 120]
python3 {baseDir}/scripts/george.py datacarrier-sign <datacarrier_id> [--sign-id <id>] [--out <dir>]
```

## Recommended Flow

```
login → accounts → transactions → portfolio → logout
login → datacarrier-upload → datacarrier-sign → logout
```

Always call `logout` after completing all operations to clear the stored browser session (cookies, local storage, Playwright profile). This minimizes persistent auth state on disk.

## Notes
- Session state stored in `{workspace}/george/` with restrictive permissions (dirs `700`, files `600`).
- Ephemeral exports default to `/tmp/openclaw/george` (override with `OPENCLAW_TMP`).
