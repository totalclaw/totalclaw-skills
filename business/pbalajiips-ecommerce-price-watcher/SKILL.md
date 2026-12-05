---
name: ecommerce-price-watcher
description: 跟踪电子商务网站上的产品价格，并对报价或达到目标价格发出警报。当用户想要监控一个或多个产品 URL 或商品查询、比较当前价格与之前的价格、检测折扣并生成包含产品名称、旧/新价格、下降百分比和直接链接的警报摘要时使用。
description_en: "Track product prices on e-commerce websites and get alerts when offers are made or when target prices are reached. Used when the user wants to monitor one or more product URL or item queries, compare current price with previous prices, detect discounts and generate an alert summary containing product name, old/new price, drop percentage and direct link."
description_ar: "تتبع أسعار المنتجات على مواقع التجارة الإلكترونية واحصل على تنبيهات عند تقديم العروض أو عند الوصول إلى الأسعار المستهدفة. يُستخدم عندما يريد المستخدم مراقبة منتج واحد أو أكثر URL أو استعلامات المنتج، ومقارنة السعر الحالي بالأسعار السابقة، واكتشاف الخصومات وإنشاء ملخص تنبيه يحتوي على اسم المنتج، والسعر القديم/الجديد، ونسبة الانخفاض والرابط المباشر."
description_ms: "Jejak harga produk di laman e-dagang dan beri amaran tentang tawaran atau apabila harga sasaran dicapai. Gunakan apabila pengguna ingin memantau satu atau lebih produk URL atau pertanyaan item, membandingkan harga semasa dengan harga sebelumnya, mengesan diskaun dan menjana ringkasan amaran yang mengandungi nama produk, harga lama/baru, peratus penurunan dan pautan terus."
description_vi: "Theo dõi giá sản phẩm trên các trang thương mại điện tử và cảnh báo khi có báo giá hoặc đạt giá mục tiêu. Sử dụng khi người dùng muốn giám sát một hoặc nhiều sản phẩm URL hoặc truy vấn hàng hóa, so sánh giá hiện tại với giá trước đó, phát hiện giảm giá và tạo bản tóm tắt cảnh báo bao gồm tên sản phẩm, giá cũ/mới, phần trăm giảm và liên kết trực tiếp."

---

# Ecommerce Price Watcher

Monitor product URLs, keep price history, detect offers, and output alert-ready JSON.

## Quick start

Use `scripts/price_watch.py`.

```bash
# URL mode
python3 skills/ecommerce-price-watcher/scripts/price_watch.py add \
  --url "https://example.com/product" \
  --target-price 399990 \
  --currency CLP

# Item mode (discover URLs from query)
python3 skills/ecommerce-price-watcher/scripts/price_watch.py add-item \
  --query "iPhone 13 128GB Chile" \
  --target-price 349990 \
  --currency CLP \
  --trusted-only \
  --max-results 5

python3 skills/ecommerce-price-watcher/scripts/price_watch.py check --all
```

## Commands

- `add`: add a single product URL
- `add-item`: discover product URLs from an item query, then add watches
- `list`: list watched products
- `check --id <id>`: check one product now
- `check --all`: check all products now
- `remove --id <id>`: delete watcher
- `history --id <id>`: print full price history

## Alert behavior

A check produces alerts when at least one condition matches:

1. `price_drop`: current price < previous price
2. `target_hit`: current price <= target price

Alert payload includes:
- product id
- title
- old/new price
- drop percent (when available)
- URL
- timestamp

## Item-query mode details

`add-item` uses a lightweight search discovery flow to find candidate product links.

- `--trusted-only` restricts discovered URLs to a curated trusted domain list.
- `--max-results` controls how many links are added.
- Duplicate URLs are skipped safely.

This gives users natural language entry ("track iPhone 13 128GB") instead of forcing direct URLs.

## Parsing strategy

Use a layered parser:
1. JSON-LD `offers.price`
2. Open Graph/meta price fields
3. Generic HTML regex fallback

When multiple prices are found, choose the lowest positive value as the current offer candidate.

## Security standards

- Accept only `http`/`https` URLs.
- Enforce request timeout.
- Enforce response body size cap.
- Do not execute remote JavaScript.
- Store no API keys/tokens in watcher data.
- Treat all page content as untrusted.
- Return structured JSON for safe downstream automation.

## Limits and operational notes

- Some stores block bot-like requests (403). This is expected on certain sites.
- Price extraction is best-effort and may need store-specific adapters over time.
- For production alerting, run `check --all` on schedule and forward only non-empty `alerts`.

## Suggested scheduled usage

Run every 30–120 minutes via cron, then send each alert to Telegram/WhatsApp/Discord.
