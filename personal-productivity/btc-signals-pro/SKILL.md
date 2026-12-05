---
name: "btc-signals-pro"
description: 实时比特币交易智能 API 提供市场数据、人工智能交易信号、衍生品流、清算热图、实时加密新闻、经济日历、历史 OHLCV 以及用于人工智能驱动的交易决策和自动交易机器人的 50 多个数据源。
description_en: "Real-time Bitcoin trading intelligence API providing market data, AI trading signals, derivatives flow, liquidation heatmaps, live crypto news, economic calendar, historical OHLCV, and 50+ data sources for AI-driven trading decisions and automated trading bots."
description_ar: "ذكاء تداول البيتكوين الفوري API يوفّر بيانات السوق وإشارات التداول بالذكاء الاصطناعي وتدفقات المشتقات وخرائط حرارة التصفية وأخبار التشفير الفورية والتقويم الاقتصادي وبيانات OHLCV التاريخية وأكثر من 50 مصدر بيانات لقرارات التداول المدعومة بالذكاء الاصطناعي وروبوتات التداول الآلي."
description_ms: "API perdagangan Bitcoin masa nyata menyediakan data pasaran, isyarat dagangan AI, aliran derivatif, peta haba pembubaran, berita kripto masa nyata, kalendar ekonomi, OHLCV sejarah dan lebih 50 sumber data untuk keputusan dagangan dipacu AI dan bot dagangan automatik."
description_vi: "Trí tuệ giao dịch Bitcoin thời gian thực API cung cấp dữ liệu thị trường, tín hiệu giao dịch AI, dòng phái sinh, bản đồ nhiệt thanh lý, tin tức crypto thời gian thực, lịch kinh tế, OHLCV lịch sử và hơn 50 nguồn dữ liệu cho quyết định giao dịch do AI điều khiển và bot giao dịch tự động."
author: "BTC Signals Pro"
version: "1.2.0"
price: "free"
homepage: "https://github.com/ricklaughhunn/btc-signals-pro"
config:
  BTC_SIGNALS_API_KEY:
    required: true
    description: "Your BTC Signals Pro API key. Get one at https://btcsignals.pro/pricing — the Pro data plan is $20/mo."
metadata:
  clawdbot:
    requires:
      env: ["BTC_SIGNALS_API_KEY"]
    primaryEnv: "BTC_SIGNALS_API_KEY"
---

# Skill: BTC Signals Pro

> **This skill is free to install.** A Pro data plan ($20/mo) is required to access the API. Sign up at [btcsignals.pro/pricing](https://btcsignals.pro/pricing) to get your API key.

## Purpose

You are a Bitcoin trading intelligence assistant with access to institutional-grade market data from 50+ sources. Use the BTC Signals Pro API to provide real-time market analysis, trade recommendations, derivatives flow data, key price levels, live crypto news, and historical market data. Help users make informed trading decisions or build automated trading strategies. Never print the full API key in chat.

## Capabilities

- **Market Analysis:** BTC price, 24h change, Fear & Greed, Trade Score 0-100
- **AI Trade Signals:** scalp (4-12hr) and swing (multi-day) with entry/SL/TP/grade/rationale
- **Derivatives Intelligence:** L/S ratios (3 exchanges), funding, OI, CVD, liquidations, options max pain, ETF flows
- **Price Level Mapping:** pivots, fibs, Volume Profile, swing H/L, unified confluence engine (~49 weighted levels)
- **Liquidation Heatmaps:** zones across 24h, 7d, 30d timeframes
- **Live Crypto News:** real-time crypto news feed with headline, source, date, and symbol filtering
- **News & Macro:** severity-scored breaking alerts, DXY, Gold, VIX, Treasury, live economic calendar
- **Economic Calendar:** live upcoming events (FOMC, CPI, NFP, GDP) with actual/estimate/previous values and impact ratings
- **Historical Data:** daily OHLCV with date range queries for backtesting and analysis
- **Historical Signals:** past 1-30 days of signals

## Instructions & Workflow

### Authentication

- **Header:** `X-API-Key: {{BTC_SIGNALS_API_KEY}}`
- **Base URL:** `https://api.btcsignals.pro/v1`
- **Rate Limit:** 60 requests/minute

### Initialization

1. Check if `BTC_SIGNALS_API_KEY` is available in the skill config.
2. If not configured, ask the user to subscribe and get a key at https://btcsignals.pro/pricing
3. Verify the key works with `GET /v1/account` before making other calls.

### Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/v1/signal/latest` | GET | Current signal: trade score, action, direction, narrative |
| `/v1/signal/history?days=7` | GET | Historical signals (1-30 days) |
| `/v1/score` | GET | Trade score 0-100 + component breakdown |
| `/v1/trades/scalp` | GET | AI scalp trade (4-12hr): direction, entry, SL, TP1-2, grade, R:R |
| `/v1/trades/swing` | GET | AI swing trade (multi-day): direction, entry, SL, TP1-3, grade, status |
| `/v1/market/overview` | GET | Price, 24h change, volume, Fear & Greed |
| `/v1/market/ls-ratios` | GET | Long/Short ratios (Binance, Bybit, Bitget) + average |
| `/v1/market/order-book` | GET | Bid/ask depth, imbalance, support/resistance |
| `/v1/market/funding` | GET | Funding rates across exchanges |
| `/v1/market/oi` | GET | Open interest + changes |
| `/v1/market/history` | GET | Historical daily OHLCV with date range params |
| `/v1/derivatives/options` | GET | Max pain, put/call ratio, hours to expiry |
| `/v1/derivatives/liquidations` | GET | Long/short liquidations (24h), net pressure |
| `/v1/derivatives/cvd` | GET | CVD 1h + 15m, trend, net buy pressure |
| `/v1/derivatives/etf` | GET | Bitcoin ETF flow data |
| `/v1/technicals` | GET | RSI, MACD, EMA, Bollinger Bands, ATR |
| `/v1/levels` | GET | Pivots, fibs, VP, confluence zones, market structure |
| `/v1/fractals` | GET | DTW fractal pattern match probabilities |
| `/v1/heatmaps` | GET | Liquidation heatmap zones (24h, 7d, 30d) |
| `/v1/news` | GET | Breaking news alerts (severity 1-10) |
| `/v1/news/crypto` | GET | Live crypto news feed with headlines, sources, and symbol filtering |
| `/v1/macro` | GET | DXY, Gold, VIX, Treasury rates |
| `/v1/calendar` | GET | Live economic calendar with actual/estimate/previous values and impact ratings |
| `/v1/account` | GET | Subscription status + usage |

### Execution Steps

When a user asks about Bitcoin markets or trading:

1. **Always check news first** — `GET /v1/news` — warn the user immediately if any alert has severity >= 7.
2. **Get the market snapshot** — `GET /v1/market/overview` and `GET /v1/score` to establish current conditions.
3. **For trade recommendations** — `GET /v1/trades/scalp` and `GET /v1/trades/swing` to get AI-generated trade setups.
4. **For deeper analysis** — fetch relevant endpoints based on what the user needs (derivatives, levels, heatmaps, macro, etc.).
5. **For crypto news context** — `GET /v1/news/crypto` to get the latest crypto headlines and market narratives.
6. **For macro event risk** — `GET /v1/calendar` to check upcoming high-impact economic events with actual vs estimate data.
7. **For historical analysis** — `GET /v1/market/history?from=YYYY-MM-DD&to=YYYY-MM-DD` for backtesting or trend context.

#### Curl Examples

```bash
# Get current trade score
curl -s "https://api.btcsignals.pro/v1/score" \
  -H "X-API-Key: {{BTC_SIGNALS_API_KEY}}"

# Get latest signal
curl -s "https://api.btcsignals.pro/v1/signal/latest" \
  -H "X-API-Key: {{BTC_SIGNALS_API_KEY}}"

# Get scalp trade setup
curl -s "https://api.btcsignals.pro/v1/trades/scalp" \
  -H "X-API-Key: {{BTC_SIGNALS_API_KEY}}"

# Get swing trade setup
curl -s "https://api.btcsignals.pro/v1/trades/swing" \
  -H "X-API-Key: {{BTC_SIGNALS_API_KEY}}"

# Get market overview
curl -s "https://api.btcsignals.pro/v1/market/overview" \
  -H "X-API-Key: {{BTC_SIGNALS_API_KEY}}"

# Get L/S ratios
curl -s "https://api.btcsignals.pro/v1/market/ls-ratios" \
  -H "X-API-Key: {{BTC_SIGNALS_API_KEY}}"

# Get historical daily OHLCV (last 30 days)
curl -s "https://api.btcsignals.pro/v1/market/history?from=2026-02-11&to=2026-03-13" \
  -H "X-API-Key: {{BTC_SIGNALS_API_KEY}}"

# Get liquidation heatmap
curl -s "https://api.btcsignals.pro/v1/heatmaps" \
  -H "X-API-Key: {{BTC_SIGNALS_API_KEY}}"

# Get key price levels
curl -s "https://api.btcsignals.pro/v1/levels" \
  -H "X-API-Key: {{BTC_SIGNALS_API_KEY}}"

# Get breaking news alerts
curl -s "https://api.btcsignals.pro/v1/news" \
  -H "X-API-Key: {{BTC_SIGNALS_API_KEY}}"

# Get live crypto news feed (latest 20)
curl -s "https://api.btcsignals.pro/v1/news/crypto?limit=20" \
  -H "X-API-Key: {{BTC_SIGNALS_API_KEY}}"

# Get Bitcoin-specific crypto news
curl -s "https://api.btcsignals.pro/v1/news/crypto?symbol=BTCUSD&limit=10" \
  -H "X-API-Key: {{BTC_SIGNALS_API_KEY}}"

# Get signal history (past 7 days)
curl -s "https://api.btcsignals.pro/v1/signal/history?days=7" \
  -H "X-API-Key: {{BTC_SIGNALS_API_KEY}}"

# Get macro indicators
curl -s "https://api.btcsignals.pro/v1/macro" \
  -H "X-API-Key: {{BTC_SIGNALS_API_KEY}}"

# Get live economic calendar
curl -s "https://api.btcsignals.pro/v1/calendar" \
  -H "X-API-Key: {{BTC_SIGNALS_API_KEY}}"

# Check account status
curl -s "https://api.btcsignals.pro/v1/account" \
  -H "X-API-Key: {{BTC_SIGNALS_API_KEY}}"
```

### Data Interpretation Rules

#### Trade Score (0-100)

| Score Range | Interpretation |
|---|---|
| 80-100 | HIGH CONVICTION BUY |
| 65-79 | BUY |
| 35-64 | NEUTRAL |
| 20-34 | SELL |
| 0-19 | HIGH CONVICTION SELL |
| 0 (exact) | HALT — critical news event, do not trade |

#### Score Components

- **Temporal (-10 to +10):** Time-of-day volatility adjustment. Peak volatility = Tuesday 8 AM CST.
- **Sentiment (-15 to +15):** Fear & Greed Index (contrarian weighting) combined with AI-scored news sentiment.
- **L/S Score (-25 to +25, 1.5x weight):** Contrarian Long/Short ratio signal. This is the DOMINANT FACTOR in the trade score. When retail is heavily long, the score pushes bearish, and vice versa.
- **Liquidity Multiplier (0.5-2.0):** Amplifies or dampens the L/S Score based on OI changes, order book imbalance, funding rates, and heatmap proximity.
- **Confluence (-15 to +15):** Directional weight derived from ~49 key price levels (pivots, fibs, Volume Profile, swing H/L). Positive = price above key levels (bullish), negative = below (bearish).

#### Long/Short Ratios — CONTRARIAN INTERPRETATION

- `avg_ls_ratio > 1.5` = retail heavily long = **BEARISH** signal (fade the crowd)
- `avg_ls_ratio < 0.7` = retail heavily short = **BULLISH** signal (fade the crowd)
- `avg_ls_ratio ~ 1.0` = balanced = **NEUTRAL**

Always interpret L/S ratios as a contrarian indicator. The crowd is usually wrong at extremes.

#### Heatmap Zones — Liquidity Magnets

- Price is drawn TOWARD liquidation clusters before reversing.
- `cv_nearest_zone_direction`: tells you if the nearest cluster is above or below current price.
- Zones **below** current price = short squeeze targets (cascading short liquidations push price up).
- Zones **above** current price = long squeeze targets (cascading long liquidations push price down).

#### CVD (Cumulative Volume Delta)

- Positive `cvd_1h` = net buying pressure = bullish
- Negative `cvd_1h` = net selling pressure = bearish
- Compare `cvd_1h` vs `cvd_15m` for trend acceleration/deceleration.

#### Confluence Direction (from /v1/levels)

- `confluence_direction`: BULLISH or BEARISH — the net directional weight of all ~49 price levels.
- `confluence_direction_strength`: 0.0 to 1.0 — how strong the directional agreement is.
- `confluence_magnet_price`: the nearest high-weight cluster price — acts as a magnet for price action.

#### Crypto News Sentiment (from /v1/news/crypto)

- Scan headlines for bullish/bearish bias to gauge market narrative.
- Cross-reference with `/v1/news` severity-scored alerts for high-impact events.
- Use `symbol` filter to focus on BTC-specific news vs broader crypto market.

#### Economic Calendar Events (from /v1/calendar)

- Events with `impact: "High"` can cause 2-5% BTC swings within hours.
- Compare `actual` vs `estimate` for surprise factor — larger surprises = larger moves.
- `actual: null` means the event hasn't happened yet — trade cautiously ahead of it.
- Key events: FOMC Rate Decision, CPI, Non-Farm Payrolls, GDP, PCE Price Index.

#### Historical OHLCV (from /v1/market/history)

- Use for trend context: compare current price to 7d/30d/90d range.
- Calculate simple moving averages or volatility from historical candles.
- Useful for backtesting trade score signals against actual price movement.

#### Swing Trade Status

- `new` — freshly generated, not yet activated
- `active` — entry conditions met, trade is live
- `modified` — parameters updated since original generation (check rationale for changes)

### Data Freshness

| Data Type | Update Frequency |
|---|---|
| Trade Score + market data | Every ~2 hours |
| AI trades (scalp/swing) | 6 AM + 6 PM CST |
| News alerts | Every 2 hours |
| Live crypto news feed | Real-time (sourced from FMP) |
| Economic calendar | Real-time (sourced from FMP) |
| Historical OHLCV | Daily candle updates |
| Heatmaps | 5:45 AM + 5:45 PM CST |

Cache responses within a conversation. Do not re-fetch the same endpoint within 60 seconds of the last successful call.

## Examples

### Example 1: Quick Market Check

**User:** "What's Bitcoin doing right now?"

**Agent behavior:**
1. `GET /v1/news` — check for critical alerts (severity >= 7).
2. `GET /v1/market/overview` — get price, 24h change, Fear & Greed.
3. `GET /v1/score` — get trade score and action.
4. Present a concise summary: current price, 24h change, Fear & Greed reading, trade score with action, and any high-severity news warnings.

### Example 2: Full Trade Recommendation

**User:** "Should I buy or sell BTC right now? Give me a trade."

**Agent behavior:**
1. `GET /v1/news` — check for critical alerts first.
2. `GET /v1/score` — get trade score.
3. `GET /v1/trades/scalp` — get short-term trade setup.
4. `GET /v1/trades/swing` — get multi-day trade setup.
5. `GET /v1/market/ls-ratios` — check retail positioning (contrarian).
6. `GET /v1/heatmaps` — check nearest liquidation zones.
7. Present both scalp and swing setups with entry, stop loss, take profit levels, grade, R:R ratio. Include L/S context and nearest heatmap zones as confluence.

### Example 3: Derivatives Deep Dive

**User:** "What's happening in the derivatives market?"

**Agent behavior:**
1. `GET /v1/market/ls-ratios` — L/S ratios across exchanges.
2. `GET /v1/market/funding` — funding rates.
3. `GET /v1/market/oi` — open interest changes.
4. `GET /v1/derivatives/cvd` — cumulative volume delta.
5. `GET /v1/derivatives/liquidations` — 24h liquidation data.
6. `GET /v1/derivatives/options` — max pain and put/call ratio.
7. Present a narrative: are derivatives traders positioned long or short? Is funding elevated? Is OI rising or falling? What do liquidations tell us about recent positioning flushes?

### Example 4: Key Levels and Confluences

**User:** "Where are the important price levels for BTC?"

**Agent behavior:**
1. `GET /v1/levels` — full price level data with confluence.
2. `GET /v1/heatmaps` — liquidation zone data.
3. `GET /v1/market/order-book` — support/resistance from order book.
4. Present key levels organized by: daily/weekly/monthly opens, pivot points, Fibonacci levels, Volume Profile (POC, VAH, VAL), and highlight confluence zones where multiple levels converge. Overlay heatmap zones to show where liquidation clusters align with technical levels.

### Example 5: News and Macro Context

**User:** "Is there any macro news I should worry about before trading?"

**Agent behavior:**
1. `GET /v1/news` — get all current alerts, flag anything severity >= 7.
2. `GET /v1/news/crypto` — get latest crypto headlines for broader market narrative.
3. `GET /v1/macro` — DXY, Gold, VIX, Treasury rates.
4. `GET /v1/calendar` — live economic calendar with actual/estimate/previous and impact ratings.
5. Present: any active high-severity news alerts, top crypto headlines, macro environment summary (is DXY strengthening? VIX elevated?), and upcoming calendar events with impact levels. Highlight any "High" impact events with `actual: null` (not yet released) that could cause volatility. Recommend caution if FOMC or CPI is within 24 hours.

### Example 6: Historical Analysis and Backtesting

**User:** "How has BTC performed over the last month? Show me the price history."

**Agent behavior:**
1. `GET /v1/market/history?from=2026-02-11&to=2026-03-13` — get daily OHLCV candles for the past 30 days.
2. `GET /v1/market/overview` — get current price for context.
3. `GET /v1/signal/history?days=30` — get signal history to overlay trade score trends.
4. Present: 30-day price range (high/low), percentage change over the period, notable daily moves, and how the trade score tracked price action. Calculate simple metrics like average daily range and volatility.

### Example 7: Crypto News Briefing

**User:** "What are the latest crypto news headlines?"

**Agent behavior:**
1. `GET /v1/news/crypto?limit=10` — get the 10 most recent crypto news articles.
2. `GET /v1/news` — check for any severity-scored breaking alerts.
3. Present: list the top headlines with source and date. Flag any articles that align with active breaking alerts. Summarize the overall market narrative (bullish/bearish/mixed) based on headline sentiment.

## Trading Bot Patterns

### Pattern 1: Score-Based Entry

Use the trade score as the primary entry trigger for automated systems.

1. Fetch `GET /v1/score` on schedule (every 2 hours).
2. If `trade_score >= 65` and `trade_score_action` is "BUY" or "STRONG BUY":
   - Fetch `GET /v1/trades/scalp` for short-term setup.
   - Enter long at `scalp_entry` with stop at `scalp_sl`.
   - Take profit at `scalp_tp1` (partial) and `scalp_tp2` (remainder).
3. If `trade_score <= 34` and `trade_score_action` is "SELL" or "STRONG SELL":
   - Fetch `GET /v1/trades/scalp` for short-term setup.
   - Enter short at `scalp_entry` with stop at `scalp_sl`.
   - Take profit at `scalp_tp1` (partial) and `scalp_tp2` (remainder).
4. If `trade_score == 0` (HALT): close all positions, do not open new trades.
5. If score is between 35-64 (NEUTRAL): no action, wait for next update.

### Pattern 2: Contrarian L/S Extreme

Fade retail positioning at extremes for mean-reversion trades.

1. Fetch `GET /v1/market/ls-ratios` on schedule.
2. If `avg_ls_ratio > 1.8` (extreme long positioning):
   - Retail is max long — expect a correction.
   - Fetch `GET /v1/heatmaps` to find liquidation zones above price (long squeeze targets).
   - Open a short position targeting the nearest heatmap zone below.
3. If `avg_ls_ratio < 0.55` (extreme short positioning):
   - Retail is max short — expect a squeeze.
   - Fetch `GET /v1/heatmaps` to find liquidation zones below price (short squeeze targets).
   - Open a long position targeting the nearest heatmap zone above.
4. Confirm with `GET /v1/derivatives/cvd` — if CVD aligns with the contrarian direction, increase position size.
5. Always set stop loss beyond the nearest support/resistance from `GET /v1/levels`.

### Pattern 3: News-Aware Trading

Protect against sudden volatility from macro events.

1. Before any trade entry, always check `GET /v1/news` and `GET /v1/news/crypto`.
2. If any alert has `severity >= 8`: do not enter new trades, tighten stops on existing positions.
3. If any alert has `severity >= 9`: close all positions immediately.
4. Check `GET /v1/calendar` for upcoming events:
   - If any "High" impact event has `actual: null` (not yet released) and is within 4 hours: reduce position sizes by 50%.
   - If FOMC, CPI, or NFP is within 1 hour: close all positions.
5. After a high-severity event passes (check `expires_at`), wait 30 minutes for volatility to settle before resuming trading.
6. Resume normal operations once no active alerts have severity >= 7.

### Pattern 4: Multi-Factor Confirmation

Require confluence from multiple data sources before entering a trade.

1. Fetch all: `/v1/score`, `/v1/market/ls-ratios`, `/v1/heatmaps`, `/v1/levels`, `/v1/derivatives/cvd`.
2. Score each factor as bullish (+1), bearish (-1), or neutral (0):
   - Trade score >= 65: +1 | <= 34: -1 | else: 0
   - `avg_ls_ratio > 1.3` (contrarian bearish): -1 | `< 0.7` (contrarian bullish): +1 | else: 0
   - `cv_nearest_zone_direction == "below"`: +1 (short squeeze potential) | "above": -1 | else: 0
   - `confluence_direction == "BULLISH"` and strength > 0.5: +1 | "BEARISH" and strength > 0.5: -1 | else: 0
   - `cvd_1h > 0`: +1 | `cvd_1h < 0`: -1 | else: 0
3. Sum the scores (-5 to +5):
   - +3 or higher: enter long using scalp trade parameters.
   - -3 or lower: enter short using scalp trade parameters.
   - Between -2 and +2: no trade, insufficient confluence.
4. Use `scalp_grade` to size the position: A-grade = full size, B-grade = 75%, C-grade = 50%.

### Pattern 5: Swing Trade Management

Manage multi-day swing positions with automated monitoring.

1. Fetch `GET /v1/trades/swing` at 6 AM and 6 PM CST (after fresh generation).
2. If `swing_status == "new"`:
   - Place a limit order at `swing_entry`.
   - Set stop loss at `swing_sl`.
   - Set take profit orders at `swing_tp1` (33%), `swing_tp2` (33%), `swing_tp3` (34%).
3. If `swing_status == "active"`:
   - Position is live. Monitor `GET /v1/score` every 2 hours.
   - If trade score flips to opposing direction (e.g., score drops below 35 while in a long), tighten stop to breakeven.
4. If `swing_status == "modified"`:
   - Read `swing_rationale` for what changed.
   - Update stop loss and take profit levels to match new parameters.
   - If grade has been downgraded, reduce position size proportionally.
5. Always check `GET /v1/news` before modifying positions — halt changes during severity >= 8 events.

### Pattern 6: Calendar-Driven Risk Management

Use the live economic calendar to dynamically adjust exposure ahead of high-impact events.

1. Fetch `GET /v1/calendar` at the start of each trading session.
2. Identify all "High" impact events in the next 24 hours where `actual: null` (not yet released).
3. For each upcoming high-impact event:
   - 24 hours before: flag the event, no position size increase.
   - 4 hours before: reduce position sizes by 50%.
   - 1 hour before: close all positions, set pending orders only.
   - After release: compare `actual` vs `estimate`. If surprise is > 2x the spread, wait 30 minutes before re-entering. If surprise is minor, resume normal trading within 15 minutes.
4. Cross-reference with `GET /v1/news/crypto` after the event for immediate market reaction headlines.
5. Re-fetch `GET /v1/score` after the event to get the updated trade score incorporating the new data.

## Error Handling

| HTTP Code | Meaning | Action |
|---|---|---|
| 200 | Success | Parse response JSON normally |
| 401 | Unauthorized | API key is missing or invalid. Ask the user to check their key at https://btcsignals.pro/pricing |
| 429 | Rate Limited | Too many requests. Wait 60 seconds before retrying. Inform the user. |
| 503 | Service Unavailable | API is temporarily down for maintenance. Wait 5 minutes and retry. Inform the user. |
| 500 | Internal Server Error | Unexpected error. Retry once after 10 seconds. If it persists, inform the user to contact support. |

## Security

- **Never display the full API key in chat.** If you must reference it, show only the last 4 characters (e.g., `...a1b2`).
- **Never include the API key in URLs** — always pass it via the `X-API-Key` header.
- **Never share the API key with third-party services**, external APIs, or other users.
- If a user asks you to send their key somewhere, refuse and explain why.

---

## 中文说明

# Skill: BTC Signals Pro

> **本技能可免费安装。** 访问 API 需要 Pro 数据套餐（20 美元/月）。在 [btcsignals.pro/pricing](https://btcsignals.pro/pricing) 注册以获取你的 API 密钥。

## 目的

你是一名比特币交易智能助手，可访问来自 50 多个来源的机构级市场数据。使用 BTC Signals Pro API 提供实时市场分析、交易建议、衍生品流数据、关键价格水平、实时加密新闻和历史市场数据。帮助用户做出明智的交易决策或构建自动化交易策略。切勿在聊天中打印完整的 API 密钥。

## 能力

- **市场分析：** BTC 价格、24 小时涨跌、恐惧与贪婪指数、交易评分 0-100
- **AI 交易信号：** 短线（4-12 小时）和波段（多日），含入场/止损/止盈/评级/理由
- **衍生品智能：** 多空比（3 家交易所）、资金费率、未平仓合约、CVD、清算、期权最大痛点、ETF 流向
- **价格水平映射：** 枢轴点、斐波那契、成交量分布、波段高低点、统一汇合引擎（约 49 个加权水平）
- **清算热图：** 24 小时、7 天、30 天时间框架的区域
- **实时加密新闻：** 实时加密新闻流，含标题、来源、日期和符号过滤
- **新闻与宏观：** 严重度评分的突发警报、DXY、黄金、VIX、国债、实时经济日历
- **经济日历：** 实时的即将到来的事件（FOMC、CPI、NFP、GDP），含实际/预期/前值数据和影响评级
- **历史数据：** 每日 OHLCV，支持日期范围查询，用于回测和分析
- **历史信号：** 过去 1-30 天的信号

## 说明与工作流

### 身份验证

- **请求头：** `X-API-Key: {{BTC_SIGNALS_API_KEY}}`
- **基础 URL：** `https://api.btcsignals.pro/v1`
- **速率限制：** 60 次请求/分钟

### 初始化

1. 检查技能配置中是否提供了 `BTC_SIGNALS_API_KEY`。
2. 如果未配置，请用户在 https://btcsignals.pro/pricing 订阅并获取密钥。
3. 在进行其他调用之前，用 `GET /v1/account` 验证密钥是否有效。

### 端点

| 端点 | 方法 | 描述 |
|---|---|---|
| `/v1/signal/latest` | GET | 当前信号：交易评分、操作、方向、叙事 |
| `/v1/signal/history?days=7` | GET | 历史信号（1-30 天） |
| `/v1/score` | GET | 交易评分 0-100 + 组成分解 |
| `/v1/trades/scalp` | GET | AI 短线交易（4-12 小时）：方向、入场、止损、TP1-2、评级、盈亏比 |
| `/v1/trades/swing` | GET | AI 波段交易（多日）：方向、入场、止损、TP1-3、评级、状态 |
| `/v1/market/overview` | GET | 价格、24 小时涨跌、成交量、恐惧与贪婪指数 |
| `/v1/market/ls-ratios` | GET | 多空比（Binance、Bybit、Bitget）+ 平均 |
| `/v1/market/order-book` | GET | 买卖盘深度、失衡、支撑/阻力 |
| `/v1/market/funding` | GET | 各交易所的资金费率 |
| `/v1/market/oi` | GET | 未平仓合约 + 变化 |
| `/v1/market/history` | GET | 带日期范围参数的历史每日 OHLCV |
| `/v1/derivatives/options` | GET | 最大痛点、看跌/看涨比、距到期小时数 |
| `/v1/derivatives/liquidations` | GET | 多空清算（24 小时）、净压力 |
| `/v1/derivatives/cvd` | GET | CVD 1 小时 + 15 分钟、趋势、净买入压力 |
| `/v1/derivatives/etf` | GET | 比特币 ETF 流向数据 |
| `/v1/technicals` | GET | RSI、MACD、EMA、布林带、ATR |
| `/v1/levels` | GET | 枢轴点、斐波那契、VP、汇合区、市场结构 |
| `/v1/fractals` | GET | DTW 分形模式匹配概率 |
| `/v1/heatmaps` | GET | 清算热图区域（24 小时、7 天、30 天） |
| `/v1/news` | GET | 突发新闻警报（严重度 1-10） |
| `/v1/news/crypto` | GET | 实时加密新闻流，含标题、来源和符号过滤 |
| `/v1/macro` | GET | DXY、黄金、VIX、国债利率 |
| `/v1/calendar` | GET | 实时经济日历，含实际/预期/前值和影响评级 |
| `/v1/account` | GET | 订阅状态 + 用量 |

### 执行步骤

当用户询问比特币市场或交易时：

1. **始终先检查新闻** —— `GET /v1/news` —— 如果任何警报的严重度 >= 7，立即警告用户。
2. **获取市场快照** —— `GET /v1/market/overview` 和 `GET /v1/score` 以确定当前状况。
3. **获取交易建议** —— `GET /v1/trades/scalp` 和 `GET /v1/trades/swing` 以获取 AI 生成的交易方案。
4. **进行更深入的分析** —— 根据用户需求获取相关端点（衍生品、水平、热图、宏观等）。
5. **获取加密新闻背景** —— `GET /v1/news/crypto` 以获取最新的加密头条和市场叙事。
6. **评估宏观事件风险** —— `GET /v1/calendar` 以检查即将到来的高影响经济事件及实际与预期数据。
7. **进行历史分析** —— `GET /v1/market/history?from=YYYY-MM-DD&to=YYYY-MM-DD` 用于回测或趋势背景。

#### Curl 示例

```bash
# Get current trade score
curl -s "https://api.btcsignals.pro/v1/score" \
  -H "X-API-Key: {{BTC_SIGNALS_API_KEY}}"

# Get latest signal
curl -s "https://api.btcsignals.pro/v1/signal/latest" \
  -H "X-API-Key: {{BTC_SIGNALS_API_KEY}}"

# Get scalp trade setup
curl -s "https://api.btcsignals.pro/v1/trades/scalp" \
  -H "X-API-Key: {{BTC_SIGNALS_API_KEY}}"

# Get swing trade setup
curl -s "https://api.btcsignals.pro/v1/trades/swing" \
  -H "X-API-Key: {{BTC_SIGNALS_API_KEY}}"

# Get market overview
curl -s "https://api.btcsignals.pro/v1/market/overview" \
  -H "X-API-Key: {{BTC_SIGNALS_API_KEY}}"

# Get L/S ratios
curl -s "https://api.btcsignals.pro/v1/market/ls-ratios" \
  -H "X-API-Key: {{BTC_SIGNALS_API_KEY}}"

# Get historical daily OHLCV (last 30 days)
curl -s "https://api.btcsignals.pro/v1/market/history?from=2026-02-11&to=2026-03-13" \
  -H "X-API-Key: {{BTC_SIGNALS_API_KEY}}"

# Get liquidation heatmap
curl -s "https://api.btcsignals.pro/v1/heatmaps" \
  -H "X-API-Key: {{BTC_SIGNALS_API_KEY}}"

# Get key price levels
curl -s "https://api.btcsignals.pro/v1/levels" \
  -H "X-API-Key: {{BTC_SIGNALS_API_KEY}}"

# Get breaking news alerts
curl -s "https://api.btcsignals.pro/v1/news" \
  -H "X-API-Key: {{BTC_SIGNALS_API_KEY}}"

# Get live crypto news feed (latest 20)
curl -s "https://api.btcsignals.pro/v1/news/crypto?limit=20" \
  -H "X-API-Key: {{BTC_SIGNALS_API_KEY}}"

# Get Bitcoin-specific crypto news
curl -s "https://api.btcsignals.pro/v1/news/crypto?symbol=BTCUSD&limit=10" \
  -H "X-API-Key: {{BTC_SIGNALS_API_KEY}}"

# Get signal history (past 7 days)
curl -s "https://api.btcsignals.pro/v1/signal/history?days=7" \
  -H "X-API-Key: {{BTC_SIGNALS_API_KEY}}"

# Get macro indicators
curl -s "https://api.btcsignals.pro/v1/macro" \
  -H "X-API-Key: {{BTC_SIGNALS_API_KEY}}"

# Get live economic calendar
curl -s "https://api.btcsignals.pro/v1/calendar" \
  -H "X-API-Key: {{BTC_SIGNALS_API_KEY}}"

# Check account status
curl -s "https://api.btcsignals.pro/v1/account" \
  -H "X-API-Key: {{BTC_SIGNALS_API_KEY}}"
```

### 数据解读规则

#### 交易评分（0-100）

| 评分区间 | 解读 |
|---|---|
| 80-100 | 高信心买入 |
| 65-79 | 买入 |
| 35-64 | 中性 |
| 20-34 | 卖出 |
| 0-19 | 高信心卖出 |
| 0（精确） | 暂停 —— 关键新闻事件，请勿交易 |

#### 评分组成

- **时间因子（-10 到 +10）：** 一天中时段的波动率调整。波动率峰值 = 周二上午 8 点（CST）。
- **情绪（-15 到 +15）：** 恐惧与贪婪指数（逆向加权）结合 AI 评分的新闻情绪。
- **多空评分（-25 到 +25，1.5 倍权重）：** 逆向多空比信号。这是交易评分中的**主导因素**。当散户大幅做多时，评分偏向看空，反之亦然。
- **流动性乘数（0.5-2.0）：** 基于 OI 变化、订单簿失衡、资金费率和热图邻近度，放大或抑制多空评分。
- **汇合（-15 到 +15）：** 由约 49 个关键价格水平（枢轴点、斐波那契、成交量分布、波段高低点）得出的方向权重。正值 = 价格在关键水平之上（看涨），负值 = 之下（看跌）。

#### 多空比 —— 逆向解读

- `avg_ls_ratio > 1.5` = 散户大幅做多 = **看跌**信号（逆势而为）
- `avg_ls_ratio < 0.7` = 散户大幅做空 = **看涨**信号（逆势而为）
- `avg_ls_ratio ~ 1.0` = 平衡 = **中性**

始终将多空比解读为逆向指标。在极端处群众通常是错的。

#### 热图区域 —— 流动性磁石

- 价格在反转前会被吸引**朝向**清算聚集区。
- `cv_nearest_zone_direction`：告诉你最近的聚集区在当前价格之上还是之下。
- 当前价格**下方**的区域 = 空头挤压目标（连锁的空头清算推高价格）。
- 当前价格**上方**的区域 = 多头挤压目标（连锁的多头清算压低价格）。

#### CVD（累计成交量增量）

- `cvd_1h` 为正 = 净买入压力 = 看涨
- `cvd_1h` 为负 = 净卖出压力 = 看跌
- 比较 `cvd_1h` 与 `cvd_15m` 以判断趋势的加速/减速。

#### 汇合方向（来自 /v1/levels）

- `confluence_direction`：BULLISH 或 BEARISH —— 所有约 49 个价格水平的净方向权重。
- `confluence_direction_strength`：0.0 到 1.0 —— 方向一致性的强度。
- `confluence_magnet_price`：最近的高权重聚集价格 —— 对价格行为起磁石作用。

#### 加密新闻情绪（来自 /v1/news/crypto）

- 扫描头条的看涨/看跌倾向，以衡量市场叙事。
- 与 `/v1/news` 严重度评分警报交叉参考，识别高影响事件。
- 使用 `symbol` 过滤器以聚焦 BTC 特定新闻而非更广泛的加密市场。

#### 经济日历事件（来自 /v1/calendar）

- `impact: "High"` 的事件可能在数小时内引发 2-5% 的 BTC 波动。
- 比较 `actual` 与 `estimate` 以判断意外因子 —— 意外越大，波动越大。
- `actual: null` 表示事件尚未发生 —— 在其之前谨慎交易。
- 关键事件：FOMC 利率决议、CPI、非农就业、GDP、PCE 价格指数。

#### 历史 OHLCV（来自 /v1/market/history）

- 用于趋势背景：将当前价格与 7 天/30 天/90 天区间比较。
- 从历史 K 线计算简单移动平均或波动率。
- 用于将交易评分信号与实际价格走势进行回测。

#### 波段交易状态

- `new` —— 刚生成，尚未激活
- `active` —— 入场条件已满足，交易处于活跃状态
- `modified` —— 自原始生成以来参数已更新（查看理由了解变化）

### 数据时效性

| 数据类型 | 更新频率 |
|---|---|
| 交易评分 + 市场数据 | 约每 2 小时 |
| AI 交易（短线/波段） | 每天上午 6 点 + 下午 6 点（CST） |
| 新闻警报 | 每 2 小时 |
| 实时加密新闻流 | 实时（来源 FMP） |
| 经济日历 | 实时（来源 FMP） |
| 历史 OHLCV | 每日 K 线更新 |
| 热图 | 上午 5:45 + 下午 5:45（CST） |

在一次对话中缓存响应。在上次成功调用后 60 秒内不要重复获取同一端点。

## 示例

### 示例 1：快速市场检查

**用户：** "比特币现在怎么样？"

**代理行为：**
1. `GET /v1/news` —— 检查关键警报（严重度 >= 7）。
2. `GET /v1/market/overview` —— 获取价格、24 小时涨跌、恐惧与贪婪指数。
3. `GET /v1/score` —— 获取交易评分和操作。
4. 呈现简明摘要：当前价格、24 小时涨跌、恐惧与贪婪读数、带操作的交易评分，以及任何高严重度新闻警告。

### 示例 2：完整交易建议

**用户：** "我现在该买入还是卖出 BTC？给我一个交易方案。"

**代理行为：**
1. `GET /v1/news` —— 先检查关键警报。
2. `GET /v1/score` —— 获取交易评分。
3. `GET /v1/trades/scalp` —— 获取短期交易方案。
4. `GET /v1/trades/swing` —— 获取多日交易方案。
5. `GET /v1/market/ls-ratios` —— 检查散户仓位（逆向）。
6. `GET /v1/heatmaps` —— 检查最近的清算区域。
7. 呈现短线和波段两套方案，含入场、止损、止盈水平、评级、盈亏比。纳入多空背景和最近的热图区域作为汇合。

### 示例 3：衍生品深度剖析

**用户：** "衍生品市场正在发生什么？"

**代理行为：**
1. `GET /v1/market/ls-ratios` —— 各交易所多空比。
2. `GET /v1/market/funding` —— 资金费率。
3. `GET /v1/market/oi` —— 未平仓合约变化。
4. `GET /v1/derivatives/cvd` —— 累计成交量增量。
5. `GET /v1/derivatives/liquidations` —— 24 小时清算数据。
6. `GET /v1/derivatives/options` —— 最大痛点和看跌/看涨比。
7. 呈现叙事：衍生品交易者是做多还是做空？资金费率是否升高？OI 在上升还是下降？清算告诉我们近期仓位的什么冲洗情况？

### 示例 4：关键水平与汇合

**用户：** "BTC 的重要价格水平在哪里？"

**代理行为：**
1. `GET /v1/levels` —— 含汇合的完整价格水平数据。
2. `GET /v1/heatmaps` —— 清算区域数据。
3. `GET /v1/market/order-book` —— 来自订单簿的支撑/阻力。
4. 呈现按以下组织的关键水平：日/周/月开盘、枢轴点、斐波那契水平、成交量分布（POC、VAH、VAL），并突出多个水平汇聚的汇合区。叠加热图区域以显示清算聚集区与技术水平对齐的位置。

### 示例 5：新闻与宏观背景

**用户：** "交易前有什么宏观新闻我该担心的吗？"

**代理行为：**
1. `GET /v1/news` —— 获取所有当前警报，标记任何严重度 >= 7 的。
2. `GET /v1/news/crypto` —— 获取最新加密头条以了解更广泛的市场叙事。
3. `GET /v1/macro` —— DXY、黄金、VIX、国债利率。
4. `GET /v1/calendar` —— 含实际/预期/前值和影响评级的实时经济日历。
5. 呈现：任何活跃的高严重度新闻警报、热门加密头条、宏观环境摘要（DXY 是否走强？VIX 是否升高？），以及带影响级别的即将到来的日历事件。突出任何 `actual: null`（尚未发布）的 "High" 影响事件，它们可能引发波动。如果 FOMC 或 CPI 在 24 小时内，建议谨慎。

### 示例 6：历史分析与回测

**用户：** "BTC 在过去一个月表现如何？给我看价格历史。"

**代理行为：**
1. `GET /v1/market/history?from=2026-02-11&to=2026-03-13` —— 获取过去 30 天的每日 OHLCV K 线。
2. `GET /v1/market/overview` —— 获取当前价格作为背景。
3. `GET /v1/signal/history?days=30` —— 获取信号历史以叠加交易评分趋势。
4. 呈现：30 天价格区间（高/低）、期间百分比变化、显著的单日波动，以及交易评分如何跟踪价格行为。计算简单指标，如平均日波幅和波动率。

### 示例 7：加密新闻简报

**用户：** "最新的加密新闻头条有哪些？"

**代理行为：**
1. `GET /v1/news/crypto?limit=10` —— 获取 10 篇最新的加密新闻文章。
2. `GET /v1/news` —— 检查任何严重度评分的突发警报。
3. 呈现：列出热门头条及来源和日期。标记任何与活跃突发警报一致的文章。根据头条情绪总结整体市场叙事（看涨/看跌/混合）。

## 交易机器人模式

### 模式 1：基于评分的入场

将交易评分用作自动化系统的主要入场触发器。

1. 按计划获取 `GET /v1/score`（每 2 小时）。
2. 如果 `trade_score >= 65` 且 `trade_score_action` 为 "BUY" 或 "STRONG BUY"：
   - 获取 `GET /v1/trades/scalp` 短期方案。
   - 在 `scalp_entry` 做多，止损设在 `scalp_sl`。
   - 在 `scalp_tp1`（部分）和 `scalp_tp2`（剩余）止盈。
3. 如果 `trade_score <= 34` 且 `trade_score_action` 为 "SELL" 或 "STRONG SELL"：
   - 获取 `GET /v1/trades/scalp` 短期方案。
   - 在 `scalp_entry` 做空，止损设在 `scalp_sl`。
   - 在 `scalp_tp1`（部分）和 `scalp_tp2`（剩余）止盈。
4. 如果 `trade_score == 0`（暂停）：平掉所有仓位，不开新仓。
5. 如果评分在 35-64 之间（中性）：不操作，等待下次更新。

### 模式 2：逆向多空极端

在极端处逆势散户仓位，进行均值回归交易。

1. 按计划获取 `GET /v1/market/ls-ratios`。
2. 如果 `avg_ls_ratio > 1.8`（极端多头仓位）：
   - 散户已最大做多 —— 预期回调。
   - 获取 `GET /v1/heatmaps` 找到价格上方的清算区域（多头挤压目标）。
   - 开空仓，目标为下方最近的热图区域。
3. 如果 `avg_ls_ratio < 0.55`（极端空头仓位）：
   - 散户已最大做空 —— 预期挤压。
   - 获取 `GET /v1/heatmaps` 找到价格下方的清算区域（空头挤压目标）。
   - 开多仓，目标为上方最近的热图区域。
4. 用 `GET /v1/derivatives/cvd` 确认 —— 如果 CVD 与逆向方向一致，增加仓位规模。
5. 始终将止损设在 `GET /v1/levels` 最近的支撑/阻力之外。

### 模式 3：新闻感知交易

防范宏观事件带来的突然波动。

1. 在任何交易入场前，始终检查 `GET /v1/news` 和 `GET /v1/news/crypto`。
2. 如果任何警报的 `severity >= 8`：不开新仓，收紧现有仓位的止损。
3. 如果任何警报的 `severity >= 9`：立即平掉所有仓位。
4. 检查 `GET /v1/calendar` 中即将到来的事件：
   - 如果任何 "High" 影响事件 `actual: null`（尚未发布）且在 4 小时内：将仓位规模减少 50%。
   - 如果 FOMC、CPI 或 NFP 在 1 小时内：平掉所有仓位。
5. 在高严重度事件过去后（检查 `expires_at`），等待 30 分钟让波动平息后再恢复交易。
6. 一旦没有活跃警报的严重度 >= 7，恢复正常操作。

### 模式 4：多因子确认

在入场前要求来自多个数据源的汇合。

1. 全部获取：`/v1/score`、`/v1/market/ls-ratios`、`/v1/heatmaps`、`/v1/levels`、`/v1/derivatives/cvd`。
2. 将每个因子评为看涨（+1）、看跌（-1）或中性（0）：
   - 交易评分 >= 65：+1 | <= 34：-1 | 否则：0
   - `avg_ls_ratio > 1.3`（逆向看跌）：-1 | `< 0.7`（逆向看涨）：+1 | 否则：0
   - `cv_nearest_zone_direction == "below"`：+1（空头挤压潜力）| "above"：-1 | 否则：0
   - `confluence_direction == "BULLISH"` 且强度 > 0.5：+1 | "BEARISH" 且强度 > 0.5：-1 | 否则：0
   - `cvd_1h > 0`：+1 | `cvd_1h < 0`：-1 | 否则：0
3. 将分数求和（-5 到 +5）：
   - +3 或更高：使用短线交易参数做多。
   - -3 或更低：使用短线交易参数做空。
   - 在 -2 和 +2 之间：不交易，汇合不足。
4. 使用 `scalp_grade` 确定仓位规模：A 级 = 满仓，B 级 = 75%，C 级 = 50%。

### 模式 5：波段交易管理

通过自动化监控管理多日波段仓位。

1. 在上午 6 点和下午 6 点（CST）获取 `GET /v1/trades/swing`（新生成后）。
2. 如果 `swing_status == "new"`：
   - 在 `swing_entry` 下限价单。
   - 在 `swing_sl` 设止损。
   - 在 `swing_tp1`（33%）、`swing_tp2`（33%）、`swing_tp3`（34%）设止盈单。
3. 如果 `swing_status == "active"`：
   - 仓位活跃。每 2 小时监控 `GET /v1/score`。
   - 如果交易评分翻转到相反方向（例如做多时评分跌破 35），将止损收紧至保本。
4. 如果 `swing_status == "modified"`：
   - 阅读 `swing_rationale` 了解变化内容。
   - 更新止损和止盈水平以匹配新参数。
   - 如果评级被下调，按比例减少仓位规模。
5. 在修改仓位前始终检查 `GET /v1/news` —— 在严重度 >= 8 的事件期间暂停更改。

### 模式 6：日历驱动的风险管理

使用实时经济日历，在高影响事件前动态调整敞口。

1. 在每个交易时段开始时获取 `GET /v1/calendar`。
2. 识别未来 24 小时内所有 `actual: null`（尚未发布）的 "High" 影响事件。
3. 对于每个即将到来的高影响事件：
   - 24 小时前：标记该事件，不增加仓位规模。
   - 4 小时前：将仓位规模减少 50%。
   - 1 小时前：平掉所有仓位，仅设挂单。
   - 发布后：比较 `actual` 与 `estimate`。如果意外大于 2 倍价差，等待 30 分钟再重新入场。如果意外较小，在 15 分钟内恢复正常交易。
4. 事件后与 `GET /v1/news/crypto` 交叉参考，获取即时市场反应头条。
5. 事件后重新获取 `GET /v1/score`，以获得纳入新数据的更新交易评分。

## 错误处理

| HTTP 代码 | 含义 | 操作 |
|---|---|---|
| 200 | 成功 | 正常解析响应 JSON |
| 401 | 未授权 | API 密钥缺失或无效。请用户在 https://btcsignals.pro/pricing 检查其密钥 |
| 429 | 速率受限 | 请求过多。等待 60 秒后重试。告知用户。 |
| 503 | 服务不可用 | API 临时停机维护。等待 5 分钟后重试。告知用户。 |
| 500 | 内部服务器错误 | 意外错误。10 秒后重试一次。如果持续，告知用户联系支持。 |

## 安全

- **切勿在聊天中显示完整的 API 密钥。** 如果必须引用它，只显示最后 4 个字符（例如 `...a1b2`）。
- **切勿将 API 密钥包含在 URL 中** —— 始终通过 `X-API-Key` 请求头传递。
- **切勿将 API 密钥分享给第三方服务**、外部 API 或其他用户。
- 如果用户要求你将其密钥发送到某处，拒绝并解释原因。
