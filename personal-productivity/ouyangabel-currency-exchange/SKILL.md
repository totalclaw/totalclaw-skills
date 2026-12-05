---
name: exchange-rate
description: 使用 Exchangerate-api.com 进行货币汇率转换。在以下情况下使用：(1) 在货币之间进行转换，(2) 检查当前汇率，(3) 查看货币换算表，或 (4) 任何外汇/货币相关查询。支持 150 多种货币并提供实时汇率。
description_en: "Use Exchangerate-api.com for currency exchange rate conversion. Use when: (1) converting between currencies, (2) checking current exchange rates, (3) viewing currency conversion tables, or (4) for any FX/currency related inquiries. Supports over 150 currencies and provides real-time exchange rates."
description_ar: "استخدم Exchangerate-api.com لتحويل سعر صرف العملة. يُستخدم عندما: (1) التحويل بين العملات، أو (2) التحقق من أسعار الصرف الحالية، أو (3) عرض جداول تحويل العملات، أو (4) لأي استفسارات متعلقة بالعملات الأجنبية. يدعم أكثر من 150 عملة ويوفر أسعار صرف في الوقت الحقيقي."
description_ms: "Gunakan Exchangerate-api.com untuk penukaran kadar mata wang. Gunakan apabila: (1) menukar antara mata wang, (2) menyemak kadar semasa, (3) melihat jadual penukaran mata wang, atau (4) sebarang pertanyaan berkaitan pertukaran asing/mata wang. Menyokong lebih 150 mata wang dan menyediakan kadar masa nyata."
description_vi: "Chuyển đổi tỷ giá tiền tệ bằng Exchangerate-api.com. Dùng khi: (1) chuyển đổi giữa các loại tiền tệ, (2) kiểm tra tỷ giá hiện tại, (3) xem bảng quy đổi tiền tệ, hoặc (4) bất kỳ truy vấn nào liên quan đến ngoại hối/tiền tệ. Hỗ trợ hơn 150 loại tiền tệ và cung cấp tỷ giá thời gian thực."

---

# Exchange Rate Tool

Convert currencies and view exchange rates using free API from exchangerate-api.com. No API key required.

## When to Use

- Convert between any currencies
- Check current exchange rates
- View rate tables for multiple currencies
- Calculate cross-currency conversions

## Quick Start

### Convert Currency
```bash
python3 scripts/exchange-rate.py convert 100 USD CNY
# Output: $100.0000 = ¥692.0000
```

### View Exchange Rates
```bash
python3 scripts/exchange-rate.py rate USD
# Shows rates for major currencies against USD
```

### List Supported Currencies
```bash
python3 scripts/exchange-rate.py list
```

## Commands

### `convert <amount> <from> <to>`
Convert an amount from one currency to another.

**Examples:**
```bash
# USD to CNY
python3 scripts/exchange-rate.py convert 100 USD CNY

# EUR to USD
python3 scripts/exchange-rate.py convert 50 EUR USD

# JPY to CNY
python3 scripts/exchange-rate.py convert 10000 JPY CNY
```

### `rate <base_currency>`
View exchange rates for major currencies against a base currency.

**Examples:**
```bash
# Rates against USD (default)
python3 scripts/exchange-rate.py rate USD

# Rates against CNY
python3 scripts/exchange-rate.py rate CNY

# Rates against EUR
python3 scripts/exchange-rate.py rate EUR
```

### `list`
List all supported currency codes (150+ currencies).

```bash
python3 scripts/exchange-rate.py list
```

## Common Currency Codes

| Code | Currency | Code | Currency |
|------|----------|------|----------|
| USD | US Dollar | CNY | Chinese Yuan |
| EUR | Euro | JPY | Japanese Yen |
| GBP | British Pound | KRW | South Korean Won |
| AUD | Australian Dollar | HKD | Hong Kong Dollar |
| CAD | Canadian Dollar | TWD | New Taiwan Dollar |
| CHF | Swiss Franc | SGD | Singapore Dollar |
| INR | Indian Rupee | RUB | Russian Ruble |
| BRL | Brazilian Real | MXN | Mexican Peso |

## Notes

- Rates are updated daily (typically around 00:00 UTC)
- API is free and requires no authentication
- Results include the date of the rate data
- Supports 150+ world currencies

## Data Source

This skill uses the free tier of exchangerate-api.com, which provides:
- Daily updated rates
- 150+ supported currencies
- No API key required
- Rate limits apply (be reasonable with usage)

## Example Output

```
💱 汇率转换
$100.0000 = ¥692.0000
汇率: 1 USD = 6.920000 CNY
日期: 2026-02-24
```
