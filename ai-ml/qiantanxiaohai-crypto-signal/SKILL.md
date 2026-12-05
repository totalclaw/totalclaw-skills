---
name: crypto-signal
description: 来自 50 多个 Telegram 群组的人工智能驱动的加密情报。获取热门话题、阿尔法信号、鲸鱼警报和市场情绪——全部通过 API 实现。提供免费套餐。
description_en: "AI-powered crypto intelligence from over 50 Telegram groups. Get trending topics, alpha signals, whale alerts and market sentiment - all with API. Free tier available."
description_ar: "استخبارات التشفير المدعومة بالذكاء الاصطناعي من أكثر من 50 مجموعة Telegram. احصل على الموضوعات الشائعة وإشارات ألفا وتنبيهات الحيتان ومعنويات السوق - كل ذلك باستخدام API. الطبقة المجانية متاحة."
description_ms: "Perisikan kripto dikuasakan AI daripada lebih 50 kumpulan Telegram. Dapatkan topik trending, isyarat alfa, amaran paus dan sentimen pasaran — semuanya melalui API. Pelan percuma tersedia."
description_vi: "Thông tin tình báo tiền mã hóa được hỗ trợ bởi AI từ hơn 50 nhóm Telegram. Nhận chủ đề nóng, tín hiệu alpha, cảnh báo cá voi và tâm lý thị trường — tất cả qua API. Có gói miễn phí."

---

# Crypto Signal

Real-time crypto intelligence extracted from Telegram groups using AI.

## Setup

1. Get your free API key at https://api.qtxh.top (or ask the bot to create one)
2. Set the environment variable:

```bash
export CRYPTOSIGNAL_API_KEY="cs_your_key_here"
```

Or add to your OpenClaw config:

```yaml
env:
  CRYPTOSIGNAL_API_KEY: "cs_your_key_here"
```

## Commands

All commands use the `crypto-signal` CLI:

### Get trending topics (last 24h)
```bash
crypto-signal trending
crypto-signal trending --hours 12
```

### Get alpha signals
```bash
crypto-signal signals
crypto-signal signals --type whale_transfer
crypto-signal signals --type price_move --limit 10
```

### List monitored groups
```bash
crypto-signal groups
```

### Check service status
```bash
crypto-signal status
```

## Signal Types

| Type | Description |
|------|-------------|
| `whale_transfer` | Large token transfers (>$1M) |
| `price_move` | Significant price movements |
| `liquidation` | Large liquidation events |
| `regulatory` | SEC/CFTC/regulatory news |
| `security` | Hacks, exploits, breaches |
| `listing` | Exchange listings/delistings |
| `airdrop` | Airdrops and token launches |
| `partnership` | Major partnerships |

## Plans

| Feature | Free | Pro ($1/mo) |
|---------|------|-------------|
| Groups monitored | 3 | 50+ |
| API calls/day | 10 | Unlimited |
| Signal delay | 6h | Real-time |
| Custom groups | ❌ | ✅ (up to 20) |
| History & Search | ❌ | ✅ |
| Webhook push | ❌ | ✅ |

## Examples for OpenClaw

Tell your agent:
- "What's trending in crypto today?" → calls `crypto-signal trending`
- "Any whale alerts in the last 12 hours?" → calls `crypto-signal signals --type whale_transfer --hours 12`
- "Show me the latest alpha signals" → calls `crypto-signal signals`
