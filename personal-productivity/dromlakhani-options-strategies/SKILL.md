---
name: options-strategies
description: |
  流行期权交易策略的综合指南和执行框架。
  当用户要求解释、设置、分析或比较期权策略时使用
  包括方向性、中性、波动性和基于收入的投资。
description_en: "Comprehensive guide and execution framework for popular options trading strategies. Use when the user asks to explain, set up, analyze, or compare options strategies, including directional, neutral, volatility, and income-based investments."
description_ar: "دليل شامل وإطار تنفيذ لاستراتيجيات تداول الخيارات الشائعة. يُستخدم عندما يطلب المستخدم شرح أو إعداد أو تحليل أو مقارنة استراتيجيات الخيارات، بما في ذلك الاستراتيجيات الاتجاهية والمحايدة والتقلبية والقائمة على الدخل."
description_ms: "Panduan komprehensif dan rangka kerja pelaksanaan strategi dagangan opsyen popular. Digunakan apabila pengguna meminta penjelasan, Tetapan, analisis atau perbandingan strategi opsyen termasuk pelaburan berarah, neutral, volatiliti dan berasaskan pendapatan."
description_vi: "Hướng dẫn toàn diện và khung thực thi cho các chiến lược giao dịch quyền chọn phổ biến. Sử dụng khi người dùng yêu cầu giải thích, Cài đặt, phân tích hoặc so sánh các chiến lược quyền chọn, bao gồm đầu tư theo hướng, trung tính, biến động và dựa trên thu nhập."

---

# Options Strategies Skill

## Overview

This skill provides structured knowledge and step-by-step execution guidance
for the most popular options strategies — from basic single-leg trades to
complex multi-leg spreads.

---

## Strategy Taxonomy

### 1. Directional Bullish Strategies

#### Long Call
- **Setup**: Buy 1 call option
- **Max Profit**: Unlimited
- **Max Loss**: Premium paid
- **Breakeven**: Strike + Premium
- **Best For**: Strong bullish conviction with defined risk
- **Greeks**: +Delta, +Vega, -Theta

#### Bull Call Spread (Debit Spread)
- **Setup**: Buy lower strike call, Sell higher strike call (same expiry)
- **Max Profit**: Width of spread - net debit
- **Max Loss**: Net debit paid
- **Breakeven**: Lower strike + net debit
- **Best For**: Moderate bullish view, lower cost than long call
- **Greeks**: +Delta (reduced), -Vega (reduced), -Theta (reduced)

#### Bull Put Spread (Credit Spread)
- **Setup**: Sell higher strike put, Buy lower strike put (same expiry)
- **Max Profit**: Net credit received
- **Max Loss**: Width of spread - net credit
- **Breakeven**: Higher strike - net credit
- **Best For**: Moderately bullish, income generation, high probability trade
- **Greeks**: +Delta, -Vega, +Theta

#### Cash-Secured Put
- **Setup**: Sell a put, hold cash to cover assignment
- **Max Profit**: Premium received
- **Max Loss**: Strike price - premium (stock going to zero)
- **Breakeven**: Strike - premium
- **Best For**: Willing to own stock at a discount, income generation

#### Synthetic Long Stock
- **Setup**: Buy ATM call, Sell ATM put (same strike, same expiry)
- **Max Profit**: Unlimited
- **Max Loss**: Substantial (like owning stock)
- **Best For**: Bullish with less capital than buying stock

---

### 2. Directional Bearish Strategies

#### Long Put
- **Setup**: Buy 1 put option
- **Max Profit**: Strike - Premium (stock to zero)
- **Max Loss**: Premium paid
- **Breakeven**: Strike - Premium
- **Best For**: Strong bearish conviction, portfolio hedging
- **Greeks**: -Delta, +Vega, -Theta

#### Bear Put Spread (Debit Spread)
- **Setup**: Buy higher strike put, Sell lower strike put (same expiry)
- **Max Profit**: Width of spread - net debit
- **Max Loss**: Net debit paid
- **Breakeven**: Higher strike - net debit
- **Best For**: Moderate bearish view, lower cost than long put

#### Bear Call Spread (Credit Spread)
- **Setup**: Sell lower strike call, Buy higher strike call (same expiry)
- **Max Profit**: Net credit received
- **Max Loss**: Width of spread - net credit
- **Breakeven**: Lower strike + net credit
- **Best For**: Moderately bearish, income generation

---

### 3. Neutral / Range-Bound Strategies

#### Iron Condor
- **Setup**: 
  - Sell OTM call + Buy further OTM call (bear call spread)
  - Sell OTM put + Buy further OTM put (bull put spread)
  - All same expiry
- **Max Profit**: Total net credit received
- **Max Loss**: Width of wider wing - total credit
- **Breakeven**: Two breakevens (upper and lower)
- **Best For**: Low volatility expected, range-bound market
- **Greeks**: -Delta (near zero), -Vega, +Theta

#### Iron Butterfly
- **Setup**:
  - Sell ATM call + Buy OTM call
  - Sell ATM put + Buy OTM put
  - ATM strikes are the same (body)
- **Max Profit**: Net credit (at expiry at body strike)
- **Max Loss**: Wing width - net credit
- **Best For**: Very tight range expected around current price, higher credit than condor

#### Short Straddle
- **Setup**: Sell ATM call + Sell ATM put (same strike, same expiry)
- **Max Profit**: Total premium received
- **Max Loss**: Unlimited (on call side)
- **Breakeven**: Strike ± total premium
- **Best For**: Very low volatility expected — high risk, requires margin
- **Greeks**: -Vega (strong), +Theta (strong), near-zero Delta

#### Short Strangle
- **Setup**: Sell OTM call + Sell OTM put (different strikes, same expiry)
- **Max Profit**: Total premium received
- **Max Loss**: Unlimited (on call side)
- **Breakeven**: Call strike + premium / Put strike - premium
- **Best For**: Low volatility, wider profit zone than short straddle, still high risk

#### Covered Call
- **Setup**: Own 100 shares + Sell 1 OTM call
- **Max Profit**: (Call strike - stock cost) + premium
- **Max Loss**: Stock price - premium paid (stock goes to zero)
- **Best For**: Income generation on existing stock, mildly bullish to neutral
- **Greeks**: -Delta (capped), +Theta

---

### 4. Volatility Strategies (Volatility Long)

#### Long Straddle
- **Setup**: Buy ATM call + Buy ATM put (same strike, same expiry)
- **Max Profit**: Unlimited
- **Max Loss**: Total premium paid
- **Breakeven**: Strike ± total premium
- **Best For**: Big move expected but direction unknown (earnings, events)
- **Greeks**: Near-zero Delta, +Vega (strong), -Theta (strong)

#### Long Strangle
- **Setup**: Buy OTM call + Buy OTM put (different strikes, same expiry)
- **Max Profit**: Unlimited
- **Max Loss**: Total premium paid (less than straddle)
- **Breakeven**: Wider than straddle
- **Best For**: Big move expected, cheaper than straddle, needs larger move to profit

#### Long Guts
- **Setup**: Buy ITM call + Buy ITM put
- **Best For**: Rare; similar to straddle but higher premium, narrower loss zone

---

### 5. Advanced / Multi-Leg Strategies

#### Calendar Spread (Time Spread)
- **Setup**: Sell near-term option, Buy same-strike far-term option
- **Max Profit**: When stock at strike at near-term expiry
- **Max Loss**: Net debit paid
- **Best For**: Low near-term volatility, higher implied vol in back month
- **Greeks**: +Vega, +Theta (net positive theta from near-term short)

#### Diagonal Spread
- **Setup**: Sell near-term option, Buy far-term option at different strike
- **Max Profit**: Variable
- **Best For**: Directional bias with theta decay benefit

#### Ratio Spread (Call Ratio / Put Ratio)
- **Setup**: Buy 1 option, Sell 2 options at higher/lower strike (same expiry)
- **Max Profit**: Selling strike area
- **Max Loss**: Can be unlimited on uncovered side
- **Best For**: Directional with expectation of limited move; advanced traders only

#### Butterfly Spread
- **Setup**: 
  - Buy 1 low strike, Sell 2 middle strikes, Buy 1 high strike
  - All same expiry, equidistant strikes
- **Max Profit**: At middle strike at expiry
- **Max Loss**: Net debit
- **Best For**: Precise target price with minimal risk

#### Jade Lizard
- **Setup**: Sell OTM put + Sell OTM call spread (bear call spread)
- **Max Profit**: Total credit received (no upside risk if credit > call spread width)
- **Max Loss**: Put strike - total credit (downside)
- **Best For**: Bullish to neutral, eliminates upside risk

#### Broken Wing Butterfly
- **Setup**: Standard butterfly with unequal wing widths
- **Best For**: Directional bias with defined risk on one side, potential credit received

#### PMCC (Poor Man's Covered Call)
- **Setup**: Buy deep ITM long-dated call (LEAPS), Sell near-term OTM call
- **Best For**: Simulates covered call at fraction of capital

---

## Decision Framework: Which Strategy to Use?

```
Market Outlook
├── Strongly Bullish
│   ├── High conviction → Long Call
│   ├── Defined risk/reward → Bull Call Spread
│   └── Own stock → Covered Call (slight upside only)
│
├── Moderately Bullish
│   ├── Income focus → Bull Put Spread (credit)
│   └── Capital efficient → Bull Call Spread (debit)
│
├── Neutral / Sideways
│   ├── Low volatility expected
│   │   ├── Wide range → Iron Condor
│   │   ├── Tight range → Iron Butterfly / Short Straddle
│   │   └── Income on stock → Covered Call
│   └── Elevated IV → Sell premium (straddle, condor)
│
├── Moderately Bearish
│   ├── Income focus → Bear Call Spread (credit)
│   └── Capital efficient → Bear Put Spread (debit)
│
├── Strongly Bearish
│   ├── High conviction → Long Put
│   └── Hedging portfolio → Long Put / Bear Put Spread
│
└── Big Move Expected (No Direction)
    ├── High conviction → Long Straddle
    └── Lower cost → Long Strangle
```

---

## Greeks Quick Reference

| Greek | Meaning | Long Options | Short Options |
|-------|---------|-------------|--------------|
| **Delta** | Price sensitivity to underlying | + (calls) / - (puts) | Opposite |
| **Gamma** | Rate of delta change | + | - |
| **Theta** | Time decay per day | Negative (hurts you) | Positive (helps you) |
| **Vega** | Sensitivity to IV change | + (benefits from IV rise) | - (hurt by IV rise) |
| **Rho** | Sensitivity to interest rates | Minor for most retail trades | Minor |

---

## Key Metrics to Evaluate Any Strategy

1. **Max Profit** — What's the best case?
2. **Max Loss** — What's the worst case?
3. **Breakeven(s)** — Where must the stock be to not lose money?
4. **Probability of Profit (POP)** — Statistical likelihood of making money
5. **Risk/Reward Ratio** — Max profit ÷ Max loss
6. **Days to Expiration (DTE)** — Optimal DTE per strategy
7. **Implied Volatility (IV) Rank** — Is IV high (sell premium) or low (buy premium)?

---

## IV Rank Guide

| IV Rank | Strategy Preference |
|---------|-------------------|
| < 20 | Buy premium (long straddle, long calls/puts) |
| 20–40 | Neutral, directional debit spreads |
| 40–60 | Credit spreads, iron condors |
| > 60 | Sell premium (short straddle, strangle, iron condor) |

---

## Optimal DTE by Strategy Type

| Strategy | Typical DTE |
|----------|------------|
| Short premium (condor, straddle) | 30–45 DTE |
| Long premium (straddle, calls) | 60–90 DTE |
| Calendar spread | Near: 7–14 DTE / Far: 30–60 DTE |
| LEAPS strategies | 6–24 months |
| Earnings plays | 1–7 DTE |

---

## Output Format

When presenting a strategy analysis, always include:

1. **Strategy Name & Setup** (exact legs with strikes, expiry)
2. **Cost / Credit** (net debit or net credit)
3. **Max Profit / Max Loss / Breakeven(s)**
4. **Probability of Profit** (if calculable)
5. **Ideal Market Scenario**
6. **Risk Considerations**
7. **Adjustment Ideas** (if trade goes wrong)

---

## Common Adjustments

| Position Going Wrong | Adjustment |
|---------------------|-----------|
| Long call losing | Roll down or out, convert to spread |
| Short put being tested | Roll down and out to collect more credit |
| Iron condor — one side tested | Roll untested side toward price (inversion); or close |
| Long straddle not moving | Convert to directional by closing one leg |
| Covered call in-the-money | Roll call up and out for credit |

---

## 中文说明

# 期权策略技能（Options Strategies Skill）

## 概述

本技能为最流行的期权策略提供结构化的知识和分步执行指引——从基础的单腿交易到复杂的多腿价差。

---

## 策略分类

### 1. 方向性看涨策略

#### 买入看涨（Long Call）
- **构建**：买入 1 张看涨期权
- **最大盈利**：无限
- **最大亏损**：所付权利金
- **盈亏平衡点**：行权价 + 权利金
- **最适用于**：强烈看涨且风险明确的情形
- **希腊字母**：+Delta、+Vega、-Theta

#### 牛市看涨价差（Bull Call Spread，借记价差）
- **构建**：买入较低行权价看涨，卖出较高行权价看涨（同到期日）
- **最大盈利**：价差宽度 - 净借记
- **最大亏损**：所付净借记
- **盈亏平衡点**：较低行权价 + 净借记
- **最适用于**：温和看涨，成本低于直接买入看涨
- **希腊字母**：+Delta（减弱）、-Vega（减弱）、-Theta（减弱）

#### 牛市看跌价差（Bull Put Spread，贷记价差）
- **构建**：卖出较高行权价看跌，买入较低行权价看跌（同到期日）
- **最大盈利**：所收净贷记
- **最大亏损**：价差宽度 - 净贷记
- **盈亏平衡点**：较高行权价 - 净贷记
- **最适用于**：温和看涨、产生收入、高胜率交易
- **希腊字母**：+Delta、-Vega、+Theta

#### 现金担保看跌（Cash-Secured Put）
- **构建**：卖出一张看跌，持有现金以应对被行权
- **最大盈利**：所收权利金
- **最大亏损**：行权价 - 权利金（股票跌至零）
- **盈亏平衡点**：行权价 - 权利金
- **最适用于**：愿意以折价持有股票、产生收入

#### 合成多头股票（Synthetic Long Stock）
- **构建**：买入平值看涨，卖出平值看跌（同行权价、同到期日）
- **最大盈利**：无限
- **最大亏损**：巨大（如同持有股票）
- **最适用于**：看涨，但所需资金少于直接买入股票

---

### 2. 方向性看跌策略

#### 买入看跌（Long Put）
- **构建**：买入 1 张看跌期权
- **最大盈利**：行权价 - 权利金（股票跌至零）
- **最大亏损**：所付权利金
- **盈亏平衡点**：行权价 - 权利金
- **最适用于**：强烈看跌、投资组合对冲
- **希腊字母**：-Delta、+Vega、-Theta

#### 熊市看跌价差（Bear Put Spread，借记价差）
- **构建**：买入较高行权价看跌，卖出较低行权价看跌（同到期日）
- **最大盈利**：价差宽度 - 净借记
- **最大亏损**：所付净借记
- **盈亏平衡点**：较高行权价 - 净借记
- **最适用于**：温和看跌，成本低于直接买入看跌

#### 熊市看涨价差（Bear Call Spread，贷记价差）
- **构建**：卖出较低行权价看涨，买入较高行权价看涨（同到期日）
- **最大盈利**：所收净贷记
- **最大亏损**：价差宽度 - 净贷记
- **盈亏平衡点**：较低行权价 + 净贷记
- **最适用于**：温和看跌、产生收入

---

### 3. 中性 / 区间震荡策略

#### 铁鹰（Iron Condor）
- **构建**：
  - 卖出虚值看涨 + 买入更虚值看涨（熊市看涨价差）
  - 卖出虚值看跌 + 买入更虚值看跌（牛市看跌价差）
  - 全部同到期日
- **最大盈利**：所收净贷记总额
- **最大亏损**：较宽一翼的宽度 - 总贷记
- **盈亏平衡点**：两个（上方与下方）
- **最适用于**：预期低波动、区间震荡的市场
- **希腊字母**：-Delta（接近零）、-Vega、+Theta

#### 铁蝶（Iron Butterfly）
- **构建**：
  - 卖出平值看涨 + 买入虚值看涨
  - 卖出平值看跌 + 买入虚值看跌
  - 平值行权价相同（中枢）
- **最大盈利**：净贷记（到期时位于中枢行权价）
- **最大亏损**：翼宽 - 净贷记
- **最适用于**：预期价格在当前位置附近极窄区间内波动，贷记高于铁鹰

#### 卖出跨式（Short Straddle）
- **构建**：卖出平值看涨 + 卖出平值看跌（同行权价、同到期日）
- **最大盈利**：所收权利金总额
- **最大亏损**：无限（看涨一侧）
- **盈亏平衡点**：行权价 ± 总权利金
- **最适用于**：预期波动极低——高风险，需要保证金
- **希腊字母**：-Vega（强）、+Theta（强）、Delta 接近零

#### 卖出宽跨式（Short Strangle）
- **构建**：卖出虚值看涨 + 卖出虚值看跌（不同行权价、同到期日）
- **最大盈利**：所收权利金总额
- **最大亏损**：无限（看涨一侧）
- **盈亏平衡点**：看涨行权价 + 权利金 / 看跌行权价 - 权利金
- **最适用于**：低波动，盈利区间比卖出跨式更宽，但仍是高风险

#### 备兑看涨（Covered Call）
- **构建**：持有 100 股股票 + 卖出 1 张虚值看涨
- **最大盈利**：（看涨行权价 - 股票成本）+ 权利金
- **最大亏损**：股价 - 所付权利金（股票跌至零）
- **最适用于**：在已持有股票上产生收入，温和看涨到中性
- **希腊字母**：-Delta（封顶）、+Theta

---

### 4. 波动率策略（做多波动率）

#### 买入跨式（Long Straddle）
- **构建**：买入平值看涨 + 买入平值看跌（同行权价、同到期日）
- **最大盈利**：无限
- **最大亏损**：所付权利金总额
- **盈亏平衡点**：行权价 ± 总权利金
- **最适用于**：预期大幅波动但方向未知（财报、事件）
- **希腊字母**：Delta 接近零、+Vega（强）、-Theta（强）

#### 买入宽跨式（Long Strangle）
- **构建**：买入虚值看涨 + 买入虚值看跌（不同行权价、同到期日）
- **最大盈利**：无限
- **最大亏损**：所付权利金总额（少于跨式）
- **盈亏平衡点**：比跨式更宽
- **最适用于**：预期大幅波动，成本比跨式低，但需要更大波动才能盈利

#### 买入双实值（Long Guts）
- **构建**：买入实值看涨 + 买入实值看跌
- **最适用于**：较少见；类似跨式但权利金更高、亏损区间更窄

---

### 5. 进阶 / 多腿策略

#### 日历价差（Calendar Spread，时间价差）
- **构建**：卖出近月期权，买入同行权价的远月期权
- **最大盈利**：近月到期时股价位于行权价
- **最大亏损**：所付净借记
- **最适用于**：近月低波动、远月隐含波动率更高
- **希腊字母**：+Vega、+Theta（由近月空头带来净正 Theta）

#### 对角价差（Diagonal Spread）
- **构建**：卖出近月期权，买入不同行权价的远月期权
- **最大盈利**：可变
- **最适用于**：有方向性偏好，同时享受 Theta 衰减的好处

#### 比率价差（Ratio Spread，看涨比率 / 看跌比率）
- **构建**：买入 1 张期权，在更高/更低行权价卖出 2 张期权（同到期日）
- **最大盈利**：卖出行权价附近
- **最大亏损**：未覆盖一侧可能无限
- **最适用于**：有方向性预期但波动有限；仅适合进阶交易者

#### 蝶式价差（Butterfly Spread）
- **构建**：
  - 买入 1 张低行权价，卖出 2 张中间行权价，买入 1 张高行权价
  - 全部同到期日，行权价等距
- **最大盈利**：到期时位于中间行权价
- **最大亏损**：净借记
- **最适用于**：精确的目标价位且风险极小

#### 翡翠蜥蜴（Jade Lizard）
- **构建**：卖出虚值看跌 + 卖出虚值看涨价差（熊市看涨价差）
- **最大盈利**：所收贷记总额（若贷记 > 看涨价差宽度则无上行风险）
- **最大亏损**：看跌行权价 - 总贷记（下行）
- **最适用于**：看涨到中性，消除上行风险

#### 断翼蝶（Broken Wing Butterfly）
- **构建**：翼宽不等的标准蝶式
- **最适用于**：有方向性偏好，一侧风险明确，可能收取贷记

#### PMCC（穷人的备兑看涨，Poor Man's Covered Call）
- **构建**：买入深度实值的长期看涨（LEAPS），卖出近月虚值看涨
- **最适用于**：以少量资金模拟备兑看涨

---

## 决策框架：该用哪种策略？

```
Market Outlook
├── Strongly Bullish
│   ├── High conviction → Long Call
│   ├── Defined risk/reward → Bull Call Spread
│   └── Own stock → Covered Call (slight upside only)
│
├── Moderately Bullish
│   ├── Income focus → Bull Put Spread (credit)
│   └── Capital efficient → Bull Call Spread (debit)
│
├── Neutral / Sideways
│   ├── Low volatility expected
│   │   ├── Wide range → Iron Condor
│   │   ├── Tight range → Iron Butterfly / Short Straddle
│   │   └── Income on stock → Covered Call
│   └── Elevated IV → Sell premium (straddle, condor)
│
├── Moderately Bearish
│   ├── Income focus → Bear Call Spread (credit)
│   └── Capital efficient → Bear Put Spread (debit)
│
├── Strongly Bearish
│   ├── High conviction → Long Put
│   └── Hedging portfolio → Long Put / Bear Put Spread
│
└── Big Move Expected (No Direction)
    ├── High conviction → Long Straddle
    └── Lower cost → Long Strangle
```

---

## 希腊字母速查

| 希腊字母 | 含义 | 多头期权 | 空头期权 |
|-------|---------|-------------|--------------|
| **Delta** | 对标的价格的敏感度 | +（看涨）/ -（看跌） | 相反 |
| **Gamma** | Delta 变化的速率 | + | - |
| **Theta** | 每日时间衰减 | 负（对你不利） | 正（对你有利） |
| **Vega** | 对隐含波动率变化的敏感度 | +（IV 上升受益） | -（IV 上升受损） |
| **Rho** | 对利率的敏感度 | 对大多数零售交易影响很小 | 影响很小 |

---

## 评估任何策略的关键指标

1. **最大盈利** —— 最好的情况是什么？
2. **最大亏损** —— 最坏的情况是什么？
3. **盈亏平衡点** —— 股票要到哪里才不亏钱？
4. **盈利概率（POP）** —— 赚钱的统计可能性
5. **风险/回报比** —— 最大盈利 ÷ 最大亏损
6. **到期天数（DTE）** —— 每种策略的最佳 DTE
7. **隐含波动率（IV）排名** —— IV 是高（卖权利金）还是低（买权利金）？

---

## IV 排名指南

| IV 排名 | 策略偏好 |
|---------|-------------------|
| < 20 | 买入权利金（买入跨式、买入看涨/看跌） |
| 20–40 | 中性、方向性借记价差 |
| 40–60 | 贷记价差、铁鹰 |
| > 60 | 卖出权利金（卖出跨式、宽跨式、铁鹰） |

---

## 各类策略的最佳 DTE

| 策略 | 典型 DTE |
|----------|------------|
| 卖出权利金（铁鹰、跨式） | 30–45 DTE |
| 买入权利金（跨式、看涨） | 60–90 DTE |
| 日历价差 | 近月：7–14 DTE / 远月：30–60 DTE |
| LEAPS 策略 | 6–24 个月 |
| 财报博弈 | 1–7 DTE |

---

## 输出格式

在呈现策略分析时，始终包含：

1. **策略名称与构建**（精确的各腿，含行权价、到期日）
2. **成本 / 贷记**（净借记或净贷记）
3. **最大盈利 / 最大亏损 / 盈亏平衡点**
4. **盈利概率**（如可计算）
5. **理想的市场情景**
6. **风险考量**
7. **调整思路**（若交易出现不利）

---

## 常见调整

| 头寸出现不利 | 调整 |
|---------------------|-----------|
| 买入看涨亏损 | 向下或向远滚动，转换为价差 |
| 卖出看跌被测试 | 向下并向远滚动以收取更多贷记 |
| 铁鹰——一侧被测试 | 将未被测试一侧向价格方向滚动（反转）；或平仓 |
| 买入跨式无波动 | 通过平掉一条腿转换为方向性 |
| 备兑看涨进入实值 | 向上并向远滚动看涨以收取贷记 |
