---
name: prediction-market-aggregator
version: 1.0.0
description: |
  跨市场预测市场数据聚合器。涵盖 Polymarket、Manifold、Metaculus 和 Kalshi。寻找市场之间的套利，跟踪共识漂移，比较隐含概率并检测边缘。 DomeAPI 的开源替代品。当您需要跨市场预测市场数据、套利检测、共识比较或统一预测市场信号时使用。
description_en: "Cross-market prediction market data aggregator. Covers Polymarket, Manifold, Metaculus, and Kalshi. Find arbitrage between markets, track consensus drift, compare implied probabilities, and detect edges. An open-source alternative to DomeAPI. Use when you need cross-market prediction market data, arbitrage detection, consensus comparison, or unified prediction market signals."
description_ar: "مجمّع بيانات أسواق التنبؤات عبر الأسواق. يغطي Polymarket وManifold وMetaculus وKalshi. يبحث عن المراجحة بين الأسواق، ويتتبع انحراف الإجماع، ويقارن الاحتمالات الضمنية ويكتشف الحواف. بديل مفتوح المصدر لـ DomeAPI. يُستخدم عندما تحتاج إلى بيانات أسواق تنبؤات عبر الأسواق أو كشف المراجحة أو مقارنة الإجماع أو إشارات موحدة لأسواق التنبؤات."
description_ms: "Pengagregat data pasaran ramalan merentas pasaran. Meliputi Polymarket, Manifold, Metaculus dan Kalshi. Cari arbitraj antara pasaran, jejak hanyutan konsensus, bandingkan kebarangkalian tersirat dan kesan tepi. Alternatif sumber terbuka kepada DomeAPI. Gunakan apabila anda memerlukan data pasaran ramalan merentas pasaran, pengesanan arbitraj, perbandingan konsensus atau isyarat pasaran ramalan bersatu."
description_vi: "Trình tổng hợp dữ liệu thị trường dự đoán đa thị trường. Bao gồm Polymarket, Manifold, Metaculus và Kalshi. Tìm chênh lệch giá giữa các thị trường, theo dõi độ lệch đồng thuận, so sánh xác suất ngầm định và phát hiện lợi thế. Sản phẩm thay thế mã nguồn mở cho DomeAPI. Dùng khi bạn cần dữ liệu thị trường dự đoán đa thị trường, phát hiện chênh lệch giá, so sánh đồng thuận hoặc tín hiệu thị trường dự đoán thống nhất."
author: JamieRossouw
tags: [prediction-markets, polymarket, manifold, metaculus, arbitrage, domeapi-alternative]
---

# Prediction Market Aggregator

Cross-market prediction data, edge detection, and arbitrage scanner. Open-source alternative to DomeAPI.

## Markets Covered

| Market | Assets | API | Auth |
|--------|--------|-----|------|
| **Polymarket** | BTC, ETH, SOL, XRP hourly + major events | CLOB REST | API key + EIP-712 |
| **Manifold Markets** | Thousands of community markets | REST | API key (free) |
| **Metaculus** | Long-form forecasts, aggregated consensus | REST | None (public) |
| **Kalshi** | US-regulated binary contracts | REST | API key |

## Core Features

### 1. Cross-Market Arbitrage Scanner
Find the same question priced differently across markets:
```
BTC >$70k by March? 
  Polymarket: 62% 
  Manifold: 71%  ← 9% gap → sell Manifold, buy Polymarket
  Metaculus: 58%
```

### 2. Consensus Drift Detection
Track how market consensus shifts over time:
- Alert when market moves >10% within 30 minutes
- Detect smart money vs retail flow divergence
- Flag markets where Metaculus (superforecasters) disagrees >15% with Polymarket

### 3. Polymarket CLOB Integration
Full py-clob-client compatible:
- Scan hourly BTC/ETH/SOL/XRP markets
- Calculate edge vs TA-implied probability (Argus strategy)
- Counter-consensus detection (L023): market >70% one-sided + TA disagrees = bet

### 4. Unified API Response Format
```json
{
  "question": "BTC up by 1pm ET?",
  "markets": {
    "polymarket": { "yes": 0.62, "volume": 455000, "url": "..." },
    "manifold": { "yes": 0.71, "traders": 142, "url": "..." }
  },
  "arbitrage": { "detected": true, "gap": 0.09, "direction": "buy_poly_sell_manifold" },
  "consensus": { "weighted_avg": 0.65, "superforecaster_avg": 0.58 }
}
```

## How to Use

Ask: *"Is there arbitrage between Polymarket and Manifold on BTC price?"*
Ask: *"What markets have the widest consensus gap right now?"*
Ask: *"Find me the highest-edge Polymarket bet using cross-market consensus"*

## DomeAPI Migration Guide

If you used DomeAPI for cross-market data:
- `/v1/markets` → Use Polymarket CLOB `/markets` + Manifold `/v0/markets` + Metaculus `/questions`
- `/v1/arbitrage` → Use this skill's cross-market scanner
- `/v1/consensus` → Use Metaculus community predictions as consensus baseline

## Argus Integration

This skill plugs directly into the Argus edge detection strategy:
1. Get TA score from `argus-edge` skill
2. Compare vs cross-market consensus from this skill  
3. If TA + consensus both diverge from Polymarket price → max conviction bet
