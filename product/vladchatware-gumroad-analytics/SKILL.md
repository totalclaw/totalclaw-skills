---
name: gumroad-analytics
description: 安全地提取每日 Gumroad 产品/销售分析（默认情况下没有原始 PII 持久性）。
description_en: "Securely extract daily Gumroad product/sales analytics (no raw PII persistence by default)."
description_ar: "قم باستخراج تحليلات منتجات/مبيعات Gumroad اليومية بشكل آمن (لا يوجد ثبات أولي PII بشكل افتراضي)."
description_ms: "Ekstrak analisis produk/jualan Gumroad harian secara selamat (tanpa persistensi PII mentah secara lalai)."
description_vi: "Trích xuất an toàn phân tích sản phẩm/bán hàng Gumroad hằng ngày (mặc định không lưu trữ PII thô)."
metadata:
  openclaw:
    homepage: https://clawhub.ai/vladchatware/gumroad-analytics
    requires:
      bins: ["curl", "python3", "date"]
      config: ["~/.config/gumroad/credentials.json"]
---

# Gumroad Analytics

Collect Gumroad analytics in a privacy-conscious way.

## What this skill does

- Fetches **sales** and **products** from Gumroad API
- Produces a **daily summary JSON** (counts + revenue totals)
- **Does not store raw API payloads by default**

## Credentials

Expected file: `~/.config/gumroad/credentials.json`

Example:

```json
{
  "access_token": "YOUR_GUMROAD_ACCESS_TOKEN"
}
```

Harden permissions:

```bash
chmod 600 ~/.config/gumroad/credentials.json
```

## Run

```bash
bash skills/gumroad-analytics/scripts/fetch_metrics.sh
```

Optional raw storage (explicit opt-in):

```bash
bash skills/gumroad-analytics/scripts/fetch_metrics.sh --store-raw
```

## Output

Summary file (default):
- `memory/metrics/gumroad/YYYY-MM-DD-summary.json`

Raw files (only with `--store-raw`):
- `memory/metrics/gumroad/YYYY-MM-DD-raw-sales-redacted.json`
- `memory/metrics/gumroad/YYYY-MM-DD-raw-products.json`

## Notes

- Sales raw output is redacted before writing (`email` and buyer name fields removed).
- If you do not need raw data, avoid `--store-raw`.
