---
name: agenthc-market-intelligence
description: AI 代理的市场数据 API。股票、固定收益、加密货币和宏观经济。比特币闪电小额支付。
description_en: "Market data for AI agents API. Equities, Fixed Income, Cryptocurrencies and Macroeconomics. Bitcoin Lightning micropayments."
description_ar: "بيانات السوق لوكلاء الذكاء الاصطناعي API. الأسهم والدخل الثابت والعملات المشفرة والاقتصاد الكلي. مدفوعات Bitcoin Lightning الصغيرة."
description_ms: "Data pasaran API untuk ejen AI. Saham, pendapatan tetap, kripto dan makroekonomi. Pembayaran mikro Lightning Bitcoin."
description_vi: "Dữ liệu thị trường API cho tác nhân AI. Cổ phiếu, thu nhập cố định, tiền mã hóa và kinh tế vĩ mô. Thanh toán vi mô qua Lightning Bitcoin."
homepage: https://api.traderhc.com/docs
metadata:
  clawdbot:
    emoji: "📊"
    requires:
      env: ["AGENTHC_API_KEY"]
      bins: ["curl", "jq", "python3"]
    primaryEnv: "AGENTHC_API_KEY"
license: UNLICENSED
---

# Stock Market Intelligence

Market data API for AI agents and developers. Covers equities, fixed income, crypto, and macro. Real-time alerts via webhook and Discord. Bitcoin Lightning micropayments. Built by @traderhc.

## Setup

### For AI Agents

```bash
export AGENTHC_API_KEY=$(curl -s -X POST "https://api.traderhc.com/api/v1/register" \
  -H "Content-Type: application/json" \
  -d '{"name": "MyAgent"}' | jq -r '.api_key')
```

Free, no KYC, no credit card. Query any free endpoint:

```bash
curl -s "https://api.traderhc.com/api/v1/data/overview" \
  -H "X-API-Key: $AGENTHC_API_KEY" | jq '.data'
```

### Interactive Setup

```bash
bash scripts/setup.sh
```

### Non-Interactive (CI/scripts)

```bash
export AGENTHC_API_KEY=$(bash scripts/setup.sh --auto)
```

## What's Available

| Tier | Coverage | Cost |
|------|----------|------|
| **Free** | Market overview, educational content | $0 |
| **Premium** | Equities, fixed income, macro, crypto, volatility | ~$50/mo |
| **Institutional** | Full platform access with advanced analytics | ~$500/mo |

See [api.traderhc.com/docs](https://api.traderhc.com/docs) for the full endpoint catalog.

## Agent-Optimized Format

Use `format=agent` for actionable signals:

```bash
curl -s "https://api.traderhc.com/api/v1/data/overview?format=agent" \
  -H "X-API-Key: $AGENTHC_API_KEY" | jq '.signals'
```

## Compact Format

Use `format=compact` for reduced token usage:

```bash
curl -s "https://api.traderhc.com/api/v1/data/overview?format=compact" \
  -H "X-API-Key: $AGENTHC_API_KEY" | jq '.'
```

## Batch Queries (Premium+)

Query multiple endpoints in one request:

```bash
curl -s -X POST "https://api.traderhc.com/api/v1/data/batch" \
  -H "X-API-Key: $AGENTHC_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"endpoints": ["overview", "fixed_income", "macro"]}' | jq '.'
```

## Alerts

Subscribe to real-time market alerts via webhook or Discord:

```bash
# List available alert types
curl -s "https://api.traderhc.com/api/v1/alerts" \
  -H "X-API-Key: $AGENTHC_API_KEY" | jq '.alerts'

# Subscribe via webhook
curl -s -X POST "https://api.traderhc.com/api/v1/alerts/subscribe" \
  -H "X-API-Key: $AGENTHC_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"type": "market_events", "callback_url": "https://your-agent.com/webhook"}' | jq '.'
```

## Lightning Payment (L402)

For per-request payment without registration:

1. Request a premium endpoint without auth
2. Receive 402 response with Lightning invoice
3. Pay the invoice (any Lightning wallet)
4. Re-request with `Authorization: L402 <macaroon>:<preimage>`

## Pricing

| Tier | Rate | Cost |
|------|------|------|
| Free | 10/min, 100/day | $0 |
| Premium | 60/min, 5,000/day | ~$50/mo (50K sats) |
| Institutional | 120/min, 50,000/day | ~$500/mo (500K sats) |

Payment via Bitcoin Lightning Network. Instant settlement, no KYC.

## Disclaimer

All data and analysis is for educational and informational purposes only. Not financial advice. Not a registered investment advisor. Always do your own research.

---

## 中文说明

# 股票市场情报

面向 AI 代理和开发者的市场数据 API。涵盖股票、固定收益、加密货币和宏观经济。通过 webhook 和 Discord 提供实时预警。比特币闪电网络小额支付。由 @traderhc 构建。

## Setup（设置）

### 面向 AI 代理

```bash
export AGENTHC_API_KEY=$(curl -s -X POST "https://api.traderhc.com/api/v1/register" \
  -H "Content-Type: application/json" \
  -d '{"name": "MyAgent"}' | jq -r '.api_key')
```

免费，无需 KYC，无需信用卡。查询任意免费端点：

```bash
curl -s "https://api.traderhc.com/api/v1/data/overview" \
  -H "X-API-Key: $AGENTHC_API_KEY" | jq '.data'
```

### 交互式设置

```bash
bash scripts/setup.sh
```

### 非交互式（CI/脚本）

```bash
export AGENTHC_API_KEY=$(bash scripts/setup.sh --auto)
```

## 可用内容

| 等级 | 覆盖范围 | 费用 |
|------|----------|------|
| **Free** | 市场概览、教育内容 | $0 |
| **Premium** | 股票、固定收益、宏观、加密货币、波动率 | 约 $50/月 |
| **Institutional** | 完整平台访问及高级分析 | 约 $500/月 |

完整的端点目录请参见 [api.traderhc.com/docs](https://api.traderhc.com/docs)。

## 代理优化格式

使用 `format=agent` 获取可操作的信号：

```bash
curl -s "https://api.traderhc.com/api/v1/data/overview?format=agent" \
  -H "X-API-Key: $AGENTHC_API_KEY" | jq '.signals'
```

## 紧凑格式

使用 `format=compact` 以减少 token 用量：

```bash
curl -s "https://api.traderhc.com/api/v1/data/overview?format=compact" \
  -H "X-API-Key: $AGENTHC_API_KEY" | jq '.'
```

## 批量查询（Premium 及以上）

在一次请求中查询多个端点：

```bash
curl -s -X POST "https://api.traderhc.com/api/v1/data/batch" \
  -H "X-API-Key: $AGENTHC_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"endpoints": ["overview", "fixed_income", "macro"]}' | jq '.'
```

## 预警

通过 webhook 或 Discord 订阅实时市场预警：

```bash
# List available alert types
curl -s "https://api.traderhc.com/api/v1/alerts" \
  -H "X-API-Key: $AGENTHC_API_KEY" | jq '.alerts'

# Subscribe via webhook
curl -s -X POST "https://api.traderhc.com/api/v1/alerts/subscribe" \
  -H "X-API-Key: $AGENTHC_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"type": "market_events", "callback_url": "https://your-agent.com/webhook"}' | jq '.'
```

## 闪电支付（L402）

用于无需注册的按请求付费：

1. 不带身份验证请求高级端点
2. 收到包含闪电网络发票的 402 响应
3. 支付发票（任意闪电网络钱包）
4. 使用 `Authorization: L402 <macaroon>:<preimage>` 重新请求

## 定价

| 等级 | 速率 | 费用 |
|------|------|------|
| Free | 10/分钟，100/天 | $0 |
| Premium | 60/分钟，5,000/天 | 约 $50/月（50K sats） |
| Institutional | 120/分钟，50,000/天 | 约 $500/月（500K sats） |

通过比特币闪电网络支付。即时结算，无需 KYC。

## 免责声明

所有数据和分析仅供教育和参考之用。不构成财务建议。并非注册投资顾问。请始终自行研究。
