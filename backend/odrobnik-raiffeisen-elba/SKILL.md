---
name: raiffeisen-elba
description: 自动化 Raiffeisen ELBA 网上银行：登录/注销、列出帐户以及通过 Playwright 获取交易。
description_en: "Automate Raiffeisen ELBA Online Banking: login/logout, list accounts and get transactions via Playwright."
description_ar: "أتمتة الخدمات المصرفية عبر الإنترنت في Raiffeisen ELBA: تسجيل الدخول/الخروج، وقائمة الحسابات والحصول على المعاملات عبر Playwright."
description_ms: "Automasikan perbankan dalam talian Raiffeisen ELBA: log masuk/keluar, senaraikan akaun dan dapatkan transaksi melalui Playwright."
description_vi: "Tự động hóa ngân hàng trực tuyến Raiffeisen ELBA: đăng nhập/đăng xuất, liệt kê tài khoản và lấy giao dịch qua Playwright."
summary: "Raiffeisen ELBA banking automation: login, accounts, transactions."
version: "1.4.4"
homepage: https://github.com/odrobnik/raiffeisen-elba-skill
metadata:
  openclaw:
    emoji: "🏦"
    requires:
      bins: ["python3"]
      python: ["requests", "playwright"]
      config: ["config.json"]
---

# Raiffeisen ELBA Banking Automation

Fetch current account balances, securities depot positions, and transactions for all account types in JSON format for automatic processing. Uses Playwright to automate Raiffeisen ELBA online banking.

## ⚠️ Security & Data Handling

This skill performs browser automation and requires you to understand its data handling before use:

1. **Local Credential File (`config.json`):** You must create a `config.json` file containing your ELBA user ID and 5-digit PIN. This file is stored locally with strict `0600` permissions (owner read/write only). The PIN alone cannot access your account — it only initiates the login flow.

2. **Mandatory 2FA Approval:** Every login requires you to manually approve a pushTAN request on your registered mobile device. Without this approval, the skill cannot access any bank data.

3. **Ephemeral Bearer Token:** After successful 2FA approval, the skill extracts the Bearer token from browser storage (or by observing outgoing API requests within the same browser context). This token enables chaining multiple operations (accounts → transactions → portfolio) without re-authenticating. The token is short-lived (expires within minutes) and is stored in a local cache file with `0600` permissions.

4. **Always Logout:** Run `logout` after completing your operations. This deletes the browser profile and cached token, ensuring no valid session state remains on disk.

**If you are not comfortable with browser automation that extracts session tokens, do not use this skill with real credentials.**

## Setup

See [SETUP.md](SETUP.md) for prerequisites and configuration instructions.

## Commands

```bash
python3 {baseDir}/scripts/elba.py login      # Authenticate (requires pushTAN approval)
python3 {baseDir}/scripts/elba.py accounts   # List all accounts
python3 {baseDir}/scripts/elba.py transactions --account <iban> --from YYYY-MM-DD --until YYYY-MM-DD
python3 {baseDir}/scripts/elba.py portfolio --depot-id <id>
python3 {baseDir}/scripts/elba.py logout     # Clear session and cached token
```

## Recommended Flow

```
login → accounts → transactions → portfolio → logout
```

**Entry point:** `{baseDir}/scripts/elba.py`
