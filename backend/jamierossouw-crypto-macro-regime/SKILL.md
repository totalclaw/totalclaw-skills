---
name: crypto-macro-regime
version: 1.0.0
description: 使用恐惧与贪婪指数、BTC 主导地位、Reddit 情绪、链上信号和宏观新闻对当前加密货币宏观制度（风险开启/风险关闭/中性）进行分类。返回制度标签、偏差方向和特定于资产的调整。用于宏观分析、制度检测、投资组合偏差或市场背景。
description_en: "Categorize current cryptocurrency macro regimes (risk on/risk off/neutral) using the Fear & Greed Index, BTC dominance, Reddit sentiment, on-chain signals, and macro news. Returns regime labels, bias direction, and asset-specific adjustments. Use for macro analysis, regime detection, portfolio bias, or market context."
description_ar: "قم بتصنيف الأنظمة الكلية الحالية للعملات المشفرة (المخاطرة/تجنب المخاطرة/المحايدة) باستخدام مؤشر الخوف والجشع، وهيمنة BTC، ومشاعر Reddit، والإشارات الموجودة على السلسلة، والأخبار الكلية. إرجاع تسميات النظام واتجاه التحيز والتعديلات الخاصة بالأصول. يُستخدم للتحليل الكلي، أو اكتشاف النظام، أو تحيز المحفظة، أو سياق السوق."
description_ms: "Klasifikasikan rejim makro kripto semasa (risk-on/risk-off/neutral) menggunakan Indeks Ketakutan dan Ketamakan, dominasi BTC, sentimen Reddit, isyarat on-chain dan berita makro. Kembalikan label rejim, arah berat sebelah dan pelarasan khusus aset. Digunakan untuk analisis makro, pengesanan rejim, berat sebelah portfolio atau konteks pasaran."
description_vi: "Phân loại chế độ vĩ mô tiền mã hóa hiện tại (ưa rủi ro/ngại rủi ro/trung tính) bằng chỉ số Sợ hãi & Tham lam, ưu thế BTC, cảm xúc Reddit, tín hiệu on-chain và tin tức vĩ mô. Trả về nhãn chế độ, hướng lệch và điều chỉnh theo từng tài sản. Dùng cho phân tích vĩ mô, phát hiện chế độ, độ lệch danh mục đầu tư hoặc bối cảnh thị trường."
author: JamieRossouw
tags: [macro, crypto, regime, fear-greed, sentiment, bitcoin, market-analysis]
---

# Crypto Macro Regime Classifier

Determines the current macro regime for crypto markets and adjusts trading bias accordingly.

## Regimes

| Regime | F&G | Signals | Bias |
|--------|-----|---------|------|
| A — Risk On | 50+ | Positive news, low dominance | Long bias +0.10 |
| B — Neutral | 25–50 | Mixed | No adjustment |
| C — Risk Off | <25 | Fear, macro shock | Short bias, reduce size |
| D — Extreme Fear | <15 | Capitulation | Contrarian long setup |

## What It Returns

- Current regime (A/B/C/D) with confidence
- Fear & Greed value + classification
- Asset-specific bias adjustments
- Key macro drivers (Fed, regulation, hack risks)
- Recommended portfolio allocation %

## Usage

```
Use crypto-macro-regime to get current market regime

Use crypto-macro-regime to check if now is a good time to go long BTC

Use crypto-macro-regime for today's macro briefing
```

## Data Sources
- alternative.me Fear & Greed API (free)
- Reddit r/CryptoCurrency, r/Bitcoin sentiment
- CoinDesk headlines
- BTC difficulty and dominance data

## Current Calibration
Regime D (Extreme Fear, F&G=8) = historically strong medium-term contrarian bullish signal. Best entries: RSI 35–55 range after panic selloff.

---

## 中文说明

# 加密货币宏观制度分类器

确定加密货币市场当前的宏观制度，并据此调整交易偏差。

## 制度

| 制度 | F&G | 信号 | 偏差 |
|--------|-----|---------|------|
| A — 风险开启 | 50+ | 利好消息、主导地位较低 | 多头偏差 +0.10 |
| B — 中性 | 25–50 | 涨跌互现 | 不做调整 |
| C — 风险关闭 | <25 | 恐慌、宏观冲击 | 空头偏差，减少仓位 |
| D — 极度恐惧 | <15 | 投降式抛售 | 逆势做多布局 |

## 返回内容

- 当前制度（A/B/C/D）及置信度
- 恐惧与贪婪指数值 + 分类
- 特定于资产的偏差调整
- 关键宏观驱动因素（美联储、监管、黑客风险）
- 推荐的投资组合配置百分比

## 用法

```
Use crypto-macro-regime to get current market regime

Use crypto-macro-regime to check if now is a good time to go long BTC

Use crypto-macro-regime for today's macro briefing
```

## 数据来源
- alternative.me 恐惧与贪婪指数 API（免费）
- Reddit r/CryptoCurrency、r/Bitcoin 情绪
- CoinDesk 头条新闻
- BTC 难度和主导地位数据

## 当前校准
制度 D（极度恐惧，F&G=8）= 历史上强劲的中期逆势看涨信号。最佳入场点：恐慌抛售后 RSI 处于 35–55 区间。
