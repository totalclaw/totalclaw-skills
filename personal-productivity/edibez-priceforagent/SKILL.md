---
name: priceforagent
description: 获取加密货币、股票和大宗商品的实时价格。当用户询问资产价格、市场数据或需要检查比特币、以太坊、NVDA/AAPL 等股票或黄金/白银等商品的价值时使用。支持自然语言查询（“比特币的价格是多少？”）和直接查找。
description_en: >-
  Get real-time prices for cryptocurrencies, stocks and commodities. Used when users are asking about asset prices, market data or need to check the value of stocks like Bitcoin, Ethereum, NVDA/AAPL, or commodities like gold/silver. Supports natural language queries ("What is the price of Bitcoin?") and direct lookups.
description_ar: >-
  احصل على الأسعار في الوقت الحقيقي للعملات المشفرة والأسهم والسلع. يُستخدم عندما يسأل المستخدمون عن أسعار الأصول أو بيانات السوق أو يحتاجون إلى التحقق من قيمة الأسهم مثل Bitcoin أو Ethereum أو NVDA/AAPL أو السلع مثل الذهب/الفضة. يدعم الاستعلامات باللغة الطبيعية ("ما هو سعر البيتكوين؟") وعمليات البحث المباشرة.
description_ms: >-
  Dapatkan harga masa nyata kripto, saham dan komoditi. Gunakan apabila pengguna bertanya tentang harga aset, data pasaran atau perlu menyemak nilai Bitcoin, Ethereum, saham seperti NVDA/AAPL atau komoditi seperti emas/perak. Menyokong pertanyaan bahasa semula jadi ("berapa harga Bitcoin?") dan carian terus.
description_vi: "Lấy giá thời gian thực của tiền mã hóa, cổ phiếu và hàng hóa. Dùng khi người dùng hỏi về giá tài sản, dữ liệu thị trường hoặc cần kiểm tra giá trị của Bitcoin, Ethereum, cổ phiếu như NVDA/AAPL hoặc hàng hóa như vàng/bạc. Hỗ trợ truy vấn ngôn ngữ tự nhiên (“Giá Bitcoin là bao nhiêu?”) và tra cứu trực tiếp."

---

# Price for Agent

LLM-friendly price service for crypto, stocks, and commodities.

**Base URL:** `https://p4ai.bitharga.com`

## Quick Start

### 1. Register for API Key

```bash
curl -X POST https://p4ai.bitharga.com/v1/register \
  -H "Content-Type: application/json" \
  -d '{"agent_id": "my-agent"}'
```

Response:
```json
{"api_key": "pfa_xxx...", "message": "API key generated successfully"}
```

### 2. Query Prices

**Natural language:**
```bash
curl -X POST https://p4ai.bitharga.com/v1/query \
  -H "X-API-Key: YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "What is the price of Bitcoin and Ethereum?"}'
```

**Direct lookup:**
```bash
curl -H "X-API-Key: YOUR_KEY" https://p4ai.bitharga.com/v1/price/bitcoin
```

**Batch:**
```bash
curl -X POST https://p4ai.bitharga.com/v1/batch \
  -H "X-API-Key: YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{"pairs": ["BTC", "ETH", "NVDA"]}'
```

## Supported Assets

| Type | Examples |
|------|----------|
| Crypto | BTC, ETH, SOL, DOGE, XRP, BNB |
| Stocks | NVDA, AAPL, TSLA, GOOGL |
| Commodities | GOLD, SILVER, OIL |

## Rate Limits

- 2 requests per second per API key
- Global limit: 10 million calls
- Usage tracked via `/v1/usage`

## Function Calling

```bash
curl https://p4ai.bitharga.com/v1/function-schema
```

## OpenAPI Spec

```bash
curl https://p4ai.bitharga.com/v1/openapi.yaml
```

## Response Format

```json
{
  "pair": "BTC",
  "price": 70494.63,
  "ask": 70565.13,
  "bid": 70424.14,
  "currency": "USDT",
  "market": "open",
  "timestamp": 1770433814
}
```
