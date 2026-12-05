---
name: argus-edge
version: 1.0.0
description: |
  阿格斯式预测市场边缘检测和投注策略。根据 TA 隐含概率与市场赔率计算预期值，通过凯利准则确定赌注大小，并应用新鲜度/共识防护。经验证，主要（新）Polymarket 投注胜率为 77.8%。用于预测市场投注、EV 计算、Polymarket 策略或做市。
description_en: "Argus-style prediction market edge detection and betting strategy. Calculates expected value from TA-implied probability vs. market odds, sizes bets via the Kelly criterion, and applies freshness/consensus guards. Validated at a 77.8% win rate on primary (new) Polymarket bets. Use for prediction market betting, EV calculation, Polymarket strategy, or market making."
description_ar: "كشف الحواف في أسواق التنبؤ على طريقة Argus واستراتيجية المراهنة. يحسب القيمة المتوقعة من الاحتمال الضمني لـ TA مقابل احتمالات السوق، ويحدد حجم الرهان بمعيار كيلي، ويطبق ضوابط الحداثة/الإجماع. مُثبت بمعدل فوز 77.8% في المراهنات الأساسية (الجديدة) على Polymarket. يُستخدم للمراهنة في أسواق التنبؤ أو حساب EV أو استراتيجية Polymarket أو صناعة السوق."
description_ms: "Pengesanan tepi dan strategi pertaruhan pasaran ramalan gaya Argus. Kira nilai jangkaan berdasarkan kebarangkalian tersirat TA dan odds pasaran, tentukan saiz pertaruhan melalui kriteria Kelly, dan gunakan perlindungan kesegaran/konsensus. Disahkan, kadar kemenangan pertaruhan Polymarket utama (baharu) ialah 77.8%. Untuk pertaruhan pasaran ramalan, pengiraan EV, strategi Polymarket atau pembuatan pasaran."
description_vi: "Phát hiện lợi thế thị trường dự đoán kiểu Argus và chiến lược đặt cược. Tính giá trị kỳ vọng dựa trên xác suất ngầm định từ TA và tỷ lệ cược thị trường, xác định quy mô cược theo tiêu chí Kelly, áp dụng bảo vệ độ mới/đồng thuận. Đã xác minh tỷ lệ thắng 77,8% trên các cược Polymarket chính (mới). Dùng cho đặt cược thị trường dự đoán, tính EV, chiến lược Polymarket hoặc tạo lập thị trường."
author: JamieRossouw
tags: [polymarket, prediction-markets, edge, kelly, betting-strategy, ev, crypto]
---

# Argus Edge — Prediction Market Betting Engine

The complete Argus strategy for finding and exploiting edge in crypto prediction markets.

## Core Formula

```
Edge = our_P(win) - market_implied_P(win)
Bet when: edge ≥ 10% AND fresh market (<30 min old) AND TA score ≥ ±2
Kelly stake = (edge × bankroll) / odds
```

## Strategy Rules

### Freshness Guard
- Skip markets >92% consensus (dead signal, L020)
- Prioritize markets <30 min old (primary window)
- Primary bets WR: 77.8% vs overall 56.6%

### Counter-Consensus Rule (L023)
TA score ≥+1 + market DOWN >80% + ≥20 min remaining → bet UP (counter-consensus has positive EV, validated at 5x+ payout)

### Asset Calibration
| Asset | TA Reliability | Bias | Min Score |
|-------|---------------|------|-----------|
| BTC | 0.75 | Neutral | ±3 |
| ETH | 0.80 | UP+0.05 | ±2 |
| SOL | 0.90 | UP+0.05 | ±1 |
| XRP | 0.70 | UP+0.08 | ±2 |

## Usage

```
Use argus-edge to find the best Polymarket bet right now

Use argus-edge to calculate edge on BTC 11am ET market

Use argus-edge for full market scan with Kelly sizing
```

## Battle-Tested
Derived from 100+ live Polymarket bets. 25 documented lessons (L001–L025).
