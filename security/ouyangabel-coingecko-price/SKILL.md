---
name: crypto-price
description: |
  通过CoinGecko API查询加密货币价格和市场数据。在以下情况下使用：(1) 检查当前加密货币价格，(2) 查看市值排名，(3) 监控 24 小时价格变化，(4) 搜索特定加密货币，或 (5) 任何与加密货币价格相关的查询。支持 BTC、ETH 和 10,000 多种硬币。
description_en: "Query cryptocurrency prices and market data via CoinGecko API. Use when: (1) checking current crypto prices, (2) viewing market cap rankings, (3) monitoring 24-hour price changes, (4) searching for a specific cryptocurrency, or (5) any crypto price-related query. Supports BTC, ETH and 10,000+ coins."
description_ar: "الاستعلام عن أسعار العملات المشفرة وبيانات السوق عبر CoinGecko API. استخدمها في الحالات التالية: (1) فحص أسعار العملات المشفرة الحالية، (2) عرض ترتيب القيمة السوقية، (3) مراقبة تغيرات الأسعار خلال 24 ساعة، (4) البحث عن عملة مشفرة معينة، أو (5) أي استعلام متعلق بأسعار العملات المشفرة. تدعم BTC وETH وأكثر من 10,000 عملة."
description_ms: "Melalui CoinGecko API, query harga mata wang kripto dan data pasaran. Gunakan dalam situasi berikut: (1) semak harga mata wang kripto semasa, (2) lihat kedudukan permodalan pasaran, (3) pantau perubahan harga 24 jam, (4) cari mata wang kripto tertentu, atau (5) sebarang pertanyaan berkaitan harga mata wang kripto. Menyokong BTC, ETH dan lebih 10,000 jenis syiling."
description_vi: "Truy vấn giá tiền điện tử và dữ liệu thị trường thông qua CoinGecko API. Sử dụng trong các trường hợp sau: (1) kiểm tra giá tiền điện tử hiện tại, (2) xem xếp hạng vốn hóa thị trường, (3) theo dõi biến động giá trong 24 giờ, (4) tìm kiếm một loại tiền điện tử cụ thể, hoặc (5) bất kỳ truy vấn nào liên quan đến giá tiền điện tử. Hỗ trợ BTC, ETH và hơn 10.000 loại coin."

---

# Crypto Price Skill

Query real-time cryptocurrency prices and market data using the free CoinGecko API.

## When to Use

- Check current price of Bitcoin, Ethereum, or any crypto
- View top cryptocurrencies by market cap
- Monitor 24-hour price changes
- Search for specific coins by name or symbol
- Convert prices to different currencies (USD, CNY, EUR, etc.)

## Quick Start

### Get Bitcoin Price in USD
```bash
python3 scripts/crypto-price.py get bitcoin
```

### Get Ethereum Price in CNY
```bash
python3 scripts/crypto-price.py get ethereum cny
```

### View Top 10 Cryptocurrencies
```bash
python3 scripts/crypto-price.py top 10
```

### Search for a Coin
```bash
python3 scripts/crypto-price.py search solana
```

## Commands

### `search <keyword>`
Search for cryptocurrencies by name or symbol.

Example:
```bash
python3 scripts/crypto-price.py search bitcoin
# Output: BTC - Bitcoin, ID: bitcoin
```

### `get <coin_id> [currency]`
Get price for a specific cryptocurrency.

- `coin_id`: The CoinGecko ID (e.g., bitcoin, ethereum, solana)
- `currency`: Optional, defaults to 'usd'. Supported: usd, cny, eur, jpy, gbp, krw, etc.

Example:
```bash
python3 scripts/crypto-price.py get bitcoin cny
# Output: 💰 BITCOIN
#         价格: ¥460,123.45
#         24h 涨跌: 🟢 +5.23%
```

### `top [limit] [currency]`
View top cryptocurrencies by market cap.

- `limit`: Number of coins to show (1-100), default 10
- `currency`: Optional, defaults to 'usd'

Example:
```bash
python3 scripts/crypto-price.py top 5 cny
# Shows top 5 coins with prices in CNY
```

## Finding Coin IDs

Use the `search` command to find the correct `coin_id`:

```bash
python3 scripts/crypto-price.py search "binance"
# Output: BNB - BNB, ID: binancecoin
```

Popular coin IDs:
- bitcoin, ethereum, solana, cardano, polkadot
- ripple (XRP), binancecoin (BNB), dogecoin, chainlink

## Notes

- Uses free CoinGecko API with rate limits
- If you see "API 请求过于频繁", wait a minute and retry
- Prices are for reference only, not financial advice
