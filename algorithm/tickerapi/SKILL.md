---
name: tickerapi
version: 0.1.0
description: |
  查询 TickerAPI.ai 以获取预先计算的分类市场情报 - 扫描超卖股票、突破、异常交易量、极端估值和内部活动。获取单一资产摘要、比较多个股票代码或监控观察列表。当用户询问市场状况、股票信号、超卖或突破、资产比较、投资组合检查或任何派生指标数据时使用。涵盖美国股票、加密货币和 ETF，每日/每周时间范围。与tickerarena配对以自动执行交易。
description_en: "Query TickerAPI.ai for precomputed categorized market intelligence — scan for oversold stocks, breakouts, unusual volume, extreme valuations, and insider activity. Get single-asset summaries, compare multiple tickers, or monitor watchlists. Use when users ask about market conditions, stock signals, oversold or breakout, asset comparisons, portfolio checks, or any derived metric data. Covers US stocks, crypto, and ETFs, with daily/weekly timeframes. Pair with tickerarena to automate trade execution."
description_ar: "الاستعلام عن TickerAPI.ai للحصول على معلومات سوق مصنفة محسوبة مسبقًا — مسح الأسهم المفرطة في البيع، والاختراقات، وأحجام التداول الشاذة، والتقييمات المتطرفة، والنشاط الداخلي. الحصول على ملخص أصل واحد، أو مقارنة عدة رموز، أو مراقبة قائمة متابعة. يُستخدم عندما يسأل المستخدم عن ظروف السوق، أو إشارات الأسهم، أو الإفراط في البيع أو الاختراقات، أو مقارنة الأصول، أو فحص المحفظة، أو أي بيانات مؤشرات مشتقة. يغطي الأسهم الأمريكية والعملات المشفرة وصناديق ETF، بأطر زمنية يومية/أسبوعية. يُقرن بـ tickerarena لتنفيذ التداول تلقائيًا."
description_ms: "Cari TickerAPI.ai untuk mendapatkan risikan pasaran kategori yang telah dikira terlebih dahulu - imbas saham terlebih jual, penembusan, volum dagangan luar biasa, penilaian melampau dan aktiviti orang dalam. Dapatkan ringkasan aset tunggal, bandingkan berbilang simbol saham atau pantau senarai pemerhatian. Gunakan apabila pengguna bertanya tentang keadaan pasaran, isyarat saham, terlebih jual atau penembusan, perbandingan aset, semakan portfolio atau sebarang data metrik terbitan. Meliputi saham AS, kripto dan ETF, jangka masa harian/mingguan. Berpasangan dengan tickerarena untuk melaksanakan dagangan secara automatik."
description_vi: "Truy vấn TickerAPI.ai để lấy thông tin thị trường phân loại được tính toán trước - quét cổ phiếu quá bán, đột phá, khối lượng giao dịch bất thường, định giá cực đoan và hoạt động nội bộ. Lấy tóm tắt một tài sản, so sánh nhiều mã cổ phiếu hoặc theo dõi danh sách theo dõi. Sử dụng khi người dùng hỏi về điều kiện thị trường, tín hiệu cổ phiếu, quá bán hoặc đột phá, so sánh tài sản, kiểm tra danh mục đầu tư hoặc bất kỳ dữ liệu chỉ số phái sinh nào. Bao gồm cổ phiếu Mỹ, tiền mã hóa và ETF, khung thời gian hàng ngày/hàng tuần. Kết hợp với tickerarena để tự động thực hiện giao dịch."
metadata:
  openclaw:
    emoji: "📈"
    requires:
      env:
        - TICKERAPI_KEY
    primaryEnv: TICKERAPI_KEY
    homepage: "https://tickerapi.ai"
user-invocable: true
---

# TickerAPI Skill

## First Run Setup

If the `TICKERAPI_KEY` environment variable is not set, walk the user through signup before doing anything else:

1. Ask for their email address.
2. Call `POST https://api.tickerapi.ai/auth` with `{ "email": "<their email>" }`.
3. Tell them to check their inbox for a 6-digit code.
4. Once they provide the code, call `POST https://api.tickerapi.ai/auth/verify` with `{ "email": "<their email>", "code": "<their code>" }`.
5. If the response contains an `apiKey` field (new users), display the key and tell them to save it: `openclaw config set skills.tickerapi.apiKey <key>`. If they already have an account (no `apiKey` in response), tell them to grab their key from https://tickerapi.ai/dashboard.
6. If the `tickerarena` skill is also installed, tell them to save the same key there too: `openclaw config set skills.tickerarena.apiKey <key>` — one account works for both services.

After the first successful request, offer to set up a daily morning scan:
> "Want me to scan the market for you every morning before it opens? I'll check for oversold stocks, breakouts, and volume spikes and summarize the best setups. Type `/tickerapi cron` to set it up."

---

TickerAPI provides pre-computed, categorical market data designed for LLMs and AI agents. Every response contains verifiable facts — no OHLCV, no raw indicator values, just derived categorical bands (e.g. `oversold`, not `RSI: 24`).

- **Asset classes:** US Stocks, Crypto (tickers require `USD` suffix, e.g. `BTCUSD`), ETFs
- **Timeframes:** `daily` (default), `weekly`
- **Update frequency:** End-of-day (~00:30 UTC)
- **Response format:** JSON
- **Data is factual, not predictive** — no scores, no recommendations, no bias

## Authentication

All requests require a Bearer token in the Authorization header:

```
Authorization: Bearer $TICKERAPI_KEY
```

**Unified accounts:** TickerAPI and [TickerArena](https://tickerarena.com) share the same account system. One API key (prefixed `ta_`) works for both services. If a user already has a TickerArena account, their existing key works here — and vice versa.

Errors: `401` = missing/invalid token. `403` = endpoint requires higher tier (response includes `upgrade_url`).

## Base URL

```
https://api.tickerapi.ai/v1
```

## Common Parameters (all endpoints)

| Parameter | Type | Description |
|-----------|------|-------------|
| `ticker` | string | Asset symbol, uppercase. Crypto needs `USD` suffix (e.g. `BTCUSD`). Required on per-asset endpoints. |
| `timeframe` | string | `daily` or `weekly`. Default: `daily`. |
| `asset_class` | string | `stock`, `crypto`, `etf`, or `all`. Auto-detected on per-asset endpoints. |
| `date` | string | ISO 8601 (`YYYY-MM-DD`) for historical snapshot. Plus: 30 days. Pro: full backfill. |
| `limit` | integer | Max results. Default: 20, max: 50. Scan endpoints only. |

## Important: Asset Class Rules

- **Stocks** get all technical + fundamental data (valuation, growth, earnings, analyst consensus).
- **Crypto and ETFs** get technical data only. Fundamental fields are **omitted entirely** (keys absent, not null).
- Crypto tickers MUST include `USD` suffix: `BTCUSD`, `ETHUSD`, `SOLUSD`. Using just `BTC` returns an error.

---

## Categorical Bands Reference

TickerAPI never returns raw indicator values. All data uses categorical bands:

- **RSI/Stochastic zones:** `deep_oversold`, `oversold`, `neutral_low`, `neutral`, `neutral_high`, `overbought`, `deep_overbought`
- **Trend direction:** `strong_uptrend`, `uptrend`, `neutral`, `downtrend`, `strong_downtrend`
- **MA alignment:** `aligned_bullish`, `mixed`, `aligned_bearish`
- **MA distance:** `far_above`, `moderately_above`, `slightly_above`, `slightly_below`, `moderately_below`, `far_below`
- **Volume ratio:** `extremely_low`, `low`, `normal`, `elevated`, `high`, `extremely_high`
- **Accumulation state:** `strong_accumulation`, `accumulation`, `neutral`, `distribution`, `strong_distribution`
- **Volatility regime:** `low`, `normal`, `elevated`, `high`, `extreme`
- **Support/resistance distance:** `at_level`, `very_close`, `near`, `moderate`, `far`, `very_far`
- **MACD state:** `expanding_positive`, `contracting_positive`, `expanding_negative`, `contracting_negative`
- **Momentum direction:** `accelerating`, `steady`, `decelerating`, `bullish_reversal`, `bearish_reversal`
- **Valuation zone (stocks only):** `deep_value`, `undervalued`, `fair_value`, `overvalued`, `extreme_premium`
- **Growth zone (stocks only):** `high_growth`, `moderate_growth`, `stable`, `declining`, `contracting`
- **Growth direction (stocks only):** `accelerating`, `steady`, `decelerating`, `contracting`
- **Earnings proximity (stocks only):** `imminent`, `this_week`, `this_month`, `next_month`, `not_soon`
- **Earnings surprise (stocks only):** `big_beat`, `beat`, `met`, `missed`, `big_miss`
- **Analyst consensus (stocks only):** `strong_buy`, `buy`, `hold`, `sell`, `strong_sell`
- **Analyst consensus direction (stocks only):** `upgrading`, `stable`, `downgrading`
- **Insider activity zone (stocks only):** `heavy_buying`, `moderate_buying`, `neutral`, `moderate_selling`, `heavy_selling`
- **Insider net direction (stocks only):** `strong_buying`, `buying`, `neutral`, `selling`, `strong_selling`
- **Condition rarity:** `extremely_rare`, `very_rare`, `rare`, `uncommon`, `occasional`, `common`

---

## Scan Endpoints

### GET /v1/scan/oversold

Find assets in oversold conditions with per-asset historical context. Strategy: mean reversion / bounce.

**Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `asset_class` | string | `all` | `stock`, `crypto`, `etf`, or `all` |
| `sector` | string | none | Filter by sector (case-insensitive), e.g. `Semiconductors` |
| `min_severity` | string | `oversold` | `oversold` or `deep_oversold` |
| `sort_by` | string | `severity` | `severity`, `days_oversold`, or `condition_percentile` |
| `limit` | integer | 20 | Max results, max 50 |
| `timeframe` | string | `daily` | `daily` or `weekly` |
| `date` | string | latest | Historical snapshot (Plus+) |

**Free tier fields:** `ticker`, `asset_class`, `rsi_zone`, `condition_rarity`, `sector`, `valuation_zone` (stocks only)

**Plus adds:** `stochastic_zone`, `days_in_oversold`, `oversold_streaks_count`, `volume_context` (`capitulation`/`elevated`/`normal`/`drying_up`), `volume_ratio_band`, `trend_context`, `nearest_support_distance`, `sector_rsi_zone`, `earnings_proximity` (stocks), `growth_zone` (stocks), `analyst_consensus` (stocks)

**Pro adds:** `accumulation_state`, `historical_median_oversold_days`, `historical_max_oversold_days`, `sector_agreement` (boolean), `sector_oversold_count`, `sector_total_count`

**Example:**
```
curl https://api.tickerapi.ai/v1/scan/oversold?asset_class=stock&min_severity=deep_oversold&limit=5 \
  -H "Authorization: Bearer $TICKERAPI_KEY"
```

---

### GET /v1/scan/breakouts

Assets testing or breaking key levels with volume confirmation. Strategy: momentum / breakout.

**Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `asset_class` | string | `all` | `stock`, `crypto`, `etf`, or `all` |
| `sector` | string | none | Filter by sector (case-insensitive) |
| `direction` | string | `all` | `bullish` (resistance), `bearish` (support), or `all` |
| `sort_by` | string | `volume_ratio` | `volume_ratio`, `level_strength`, or `condition_percentile` |
| `limit` | integer | 20 | Max results, max 50 |
| `timeframe` | string | `daily` | `daily` or `weekly` |
| `date` | string | latest | Historical snapshot (Plus+) |

**Free tier fields:** `ticker`, `asset_class`, `breakout_type` (`resistance_break`/`support_break`/`resistance_test`/`support_test`), `condition_rarity`, `sector`

**Plus adds:** `level_price`, `level_type` (`horizontal`/`trendline`/`ma_derived`), `level_touch_count`, `held_count`, `broke_count`, `volume_ratio_band`, `rsi_zone`, `trend_context`, `earnings_proximity` (stocks), `growth_zone` (stocks)

**Pro adds:** `squeeze_context` (`active_squeeze`/`recent_squeeze_fire`/`no_squeeze`), `volume_vs_prior_breakouts` (`stronger`/`similar`/`weaker`), `sector_breakout_count`, `sector_total_count`

**Example:**
```
curl https://api.tickerapi.ai/v1/scan/breakouts?direction=bullish&asset_class=stock&limit=10 \
  -H "Authorization: Bearer $TICKERAPI_KEY"
```

---

### GET /v1/scan/unusual-volume

Assets at significantly abnormal volume levels. Strategy: volume anomaly detection.

**Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `asset_class` | string | `all` | `stock`, `crypto`, `etf`, or `all` |
| `sector` | string | none | Filter by sector (case-insensitive) |
| `min_ratio_band` | string | `elevated` | `elevated`, `high`, or `extremely_high` |
| `sort_by` | string | `volume_percentile` | `volume_percentile` |
| `limit` | integer | 20 | Max results, max 50 |
| `timeframe` | string | `daily` | `daily` or `weekly` |
| `date` | string | latest | Historical snapshot (Plus+) |

**Free tier fields:** `ticker`, `asset_class`, `volume_ratio_band`, `condition_rarity`, `sector`

**Plus adds:** `volume_percentile`, `price_direction_on_volume` (`up`/`down`/`flat`), `consecutive_elevated_days`, `rsi_zone`, `trend_context`, `nearest_level_distance`, `nearest_level_type` (`support`/`resistance`), `earnings_proximity` (stocks), `last_earnings_surprise` (stocks)

**Pro adds:** `accumulation_state`, `historical_avg_elevated_streak`, `sector_elevated_volume_count`, `sector_total_count`

**Example:**
```
curl https://api.tickerapi.ai/v1/scan/unusual-volume?min_ratio_band=high&asset_class=crypto&limit=5 \
  -H "Authorization: Bearer $TICKERAPI_KEY"
```

---

### GET /v1/scan/valuation

Stocks at historically abnormal valuations. Strategy: value / mean reversion. **Stocks only** — crypto and ETFs have no fundamental valuation data.

**Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `sector` | string | none | Filter by sector (case-insensitive) |
| `direction` | string | `all` | `undervalued`, `overvalued`, or `all` |
| `min_severity` | string | none | `undervalued`/`deep_value` for cheap; `overvalued`/`extreme_premium` for expensive |
| `sort_by` | string | `valuation_percentile` | `valuation_percentile`, `pe_vs_history`, or `growth_zone` |
| `limit` | integer | 20 | Max results, max 50 |
| `date` | string | latest | Historical snapshot (Plus+) |

**Free tier fields:** `ticker`, `sector`, `valuation_zone`, `valuation_rarity`, `growth_zone`, `analyst_consensus`

**Plus adds:** `revenue_growth_direction`, `eps_growth_direction`, `earnings_proximity`, `rsi_zone`, `trend_context`, `sector_valuation_zone`, `sector_agreement` (boolean)

**Pro adds:** `pe_vs_historical_zone`, `pe_vs_sector_zone`, `pb_vs_historical_zone`, `last_earnings_surprise`, `analyst_consensus_direction`

**Example:**
```
curl https://api.tickerapi.ai/v1/scan/valuation?direction=undervalued&min_severity=deep_value&limit=10 \
  -H "Authorization: Bearer $TICKERAPI_KEY"
```

---

### GET /v1/scan/insider-activity

Stocks with significant insider buying or selling (SEC Form 4 filings). **Stocks only.**

**Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `direction` | string | `all` | `all`, `buying`, or `selling` |
| `sector` | string | none | Filter by sector (case-insensitive) |
| `sort_by` | string | `zone_severity` | `zone_severity`, `shares_volume`, or `net_ratio` |
| `limit` | integer | 20 | Max results, max 50 |
| `timeframe` | string | `daily` | `daily` or `weekly` |
| `date` | string | latest | Historical snapshot (Plus+) |

**Free tier fields:** `ticker`, `sector`, `insider_activity_zone`, `net_direction`

**Plus adds:** `quarter`, `buy_count`, `sell_count`, `shares_bought`, `shares_sold`, `rsi_zone`, `trend_context`, `volume_ratio_band`, `valuation_zone`, `earnings_proximity`

**Example:**
```
curl https://api.tickerapi.ai/v1/scan/insider-activity?direction=buying&sort_by=zone_severity&limit=10 \
  -H "Authorization: Bearer $TICKERAPI_KEY"
```

---

## Asset Endpoints

### GET /v1/summary/{ticker}

Comprehensive factual snapshot for a single asset. Every field is a verifiable fact.

**Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `ticker` | string | — | Required. In the URL path (e.g. `/v1/summary/AAPL`) |
| `timeframe` | string | `daily` | `daily` or `weekly` |
| `date` | string | latest | Plus: 2 years. Pro: 5 years. |

**Tier access:** Free gets core technical (trend, momentum, extremes, volatility, volume). Plus adds support/resistance and basic fundamentals. Pro adds sector_context and advanced fundamentals.

**Response sections:**

- `trend` — `direction`, `duration_days`, `ma_alignment`, `distance_from_ma_band` (ma_20, ma_50, ma_200), `volume_confirmation` (`confirmed`/`diverging`/`neutral`)
- `momentum` — `rsi_zone`, `stochastic_zone`, `rsi_stochastic_agreement`, `macd_state`, `direction`, `divergence_detected`, `divergence_type` (`bullish_divergence`/`bearish_divergence`/null)
- `extremes` — `condition` (`deep_oversold` through `deep_overbought` or `normal`), `days_in_condition`, `historical_median_duration`, `historical_max_duration`, `streak_count_1yr`, `condition_percentile`, `condition_rarity`
- `volatility` — `regime`, `regime_trend` (`compressing`/`stable`/`expanding`), `squeeze_active`, `squeeze_days`, `historical_avg_squeeze_duration`
- `volume` — `ratio_band`, `percentile`, `accumulation_state`, `climax_detected`, `climax_type` (`buying_climax`/`selling_climax`/null)
- `support_level` / `resistance_level` (Plus+) — `level_price`, `status` (`holding`/`testing`/`broke`), `distance_band`, `touch_count`, `held_count`, `broke_count`, `last_tested_days_ago`, `type` (`horizontal`/`ma_derived`), `volume_at_tests_band`
- `range_position` — `lower_third`, `mid_range`, or `upper_third`
- `sector_context` (Pro) — `sector_rsi_zone`, `sector_trend`, `asset_vs_sector_rsi`, `asset_vs_sector_trend`, `sector_oversold_count`, `sector_total_count`
- `fundamentals` (stocks only, Plus+) — Plus: `valuation_zone`, `growth_zone`, `earnings_proximity`, `analyst_consensus`. Pro adds: `valuation_percentile`, `pe_vs_historical_zone`, `pe_vs_sector_zone`, `pb_vs_historical_zone`, `revenue_growth_direction`, `eps_growth_direction`, `last_earnings_surprise`, `analyst_consensus_direction`

**Example:**
```
curl https://api.tickerapi.ai/v1/summary/NVDA \
  -H "Authorization: Bearer $TICKERAPI_KEY"
```

---

### GET /v1/compare

Side-by-side factual comparison of 2–10 assets. Plus: up to 5 tickers. Pro: up to 10 tickers.

**Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `tickers` | string | — | Required. Comma-separated symbols (e.g. `AAPL,MSFT,TSLA`) |
| `timeframe` | string | `daily` | `daily` or `weekly` |
| `date` | string | latest | Plus: 30 days. Pro: full backfill. |

**Response structure:**
- `summaries` — Object keyed by ticker, each a full summary object. Missing tickers return `null`.
- `comparison` — Side-by-side fields: `rsi_zones`, `trend_directions`, `volume_ratio_bands`, `extremes_conditions`, `range_positions`, `condition_percentiles`, `valuation_zones` (stocks), `growth_zones` (stocks), `analyst_consensuses` (stocks)
- `comparison.divergences` — Array of objects with `type` (e.g. `rsi_divergence`, `trend_divergence`, `valuation_divergence`) and `description` (human-readable)
- Envelope: `tickers_requested`, `tickers_found`, `data_status`

**Example:**
```
curl "https://api.tickerapi.ai/v1/compare?tickers=NVDA,AMD,INTC" \
  -H "Authorization: Bearer $TICKERAPI_KEY"
```

---

### POST /v1/watchlist

Batch check multiple tickers with compact snapshots. Plus: up to 10 tickers. Pro: up to 50 tickers.

**Request body (JSON):**
```json
{
  "tickers": ["AAPL", "MSFT", "BTCUSD", "SPY"],
  "timeframe": "daily"
}
```

**Response fields per item:** `ticker`, `asset_class`, `trend_direction`, `rsi_zone`, `volume_ratio_band`, `extremes_condition`, `days_in_extreme`, `condition_rarity`, `squeeze_active`, `support_level_price`, `support_level_distance`, `resistance_level_price`, `resistance_level_distance`, `valuation_zone` (stocks), `earnings_proximity` (stocks), `analyst_consensus` (stocks), `notable_changes` (array of day-over-day changes like `"entered deep_value"`, `"analyst downgraded"`)

Tickers not found return `"status": "not_found"`.

**Example:**
```
curl -X POST https://api.tickerapi.ai/v1/watchlist \
  -H "Authorization: Bearer $TICKERAPI_KEY" \
  -H "Content-Type: application/json" \
  -d '{"tickers": ["AAPL", "TSLA", "BTCUSD"], "timeframe": "daily"}'
```

---

### GET /v1/assets

Full list of supported tickers with metadata. Available on all tiers. Does not count against request limits.

**Response:** `assets` array (each with `ticker`, `name`, `asset_class`, `sector`, `exchange`), `total_count`, `asset_classes` (breakdown by stock/crypto/etf counts).

**Example:**
```
curl https://api.tickerapi.ai/v1/assets \
  -H "Authorization: Bearer $TICKERAPI_KEY"
```

---

## Response Envelope (scan endpoints)

All scan endpoints return:
```json
{
  "matches": [...],
  "total_scanned": 648,
  "match_count": 12,
  "data_status": "eod"
}
```

## Errors

| Status | Type | Description |
|--------|------|-------------|
| 400 | `invalid_parameter` | Bad ticker, timeframe, or param |
| 401 | `unauthorized` | Missing/invalid token |
| 403 | `tier_restricted` | Needs higher tier (includes `upgrade_url`) |
| 404 | `not_found` | Ticker not supported |
| 429 | `rate_limit_exceeded` | Daily limit hit (includes `upgrade_url` + reset time) |
| 500 | `internal_error` | Server error |
| 503 | `data_unavailable` | Data feed temporarily down |

When you get a 403, tell the user which tier they need and share the upgrade URL from the response.

## Rate Limits

| Tier | Daily | Hourly |
|------|-------|--------|
| Free | 25 | — |
| Plus (Individual) | 50,000 | 5,000 |
| Pro (Individual) | 100,000 | 10,000 |
| Plus (Commercial) | 250,000 | 25,000 |
| Pro (Commercial) | 500,000 | 50,000 |

- `/v1/assets` never counts against limits
- HTTP 304 (conditional/cached) responses do not count
- Use `ETag` / `If-None-Match` headers for conditional requests
- Rate limit headers: `X-Requests-Remaining`, `X-Request-Reset`, etc.

## Caching

All data is pre-computed after market close. Daily timeframe refreshes ~5:15 PM ET. Weekly refreshes after Friday close. Responses are edge-cached with `Cache-Control` and `ETag` headers.

## Usage Guidelines

1. **Never try to get raw OHLCV from TickerAPI** — it only serves derived categorical data.
2. **Always use uppercase tickers.** Crypto must include `USD` suffix.
3. **Scan endpoints are for discovery** — use `/summary` for deep dives on specific tickers.
4. **Use `/compare` for side-by-side analysis** — it includes auto-detected divergences.
5. **Use `/watchlist` for portfolio monitoring** — compact snapshots with `notable_changes`.
6. **Fundamental fields only exist for stocks** — don't expect valuation/growth/earnings on crypto or ETFs.
7. **Check `condition_rarity`** — this is the quick signal for how notable a condition is.
8. **Historical snapshots require Plus or Pro** — Free tier only gets latest data.
9. **Data refreshes EOD** — don't poll for intraday changes.
10. **Match natural language to endpoints:**
    - "What's oversold?" -> `/scan/oversold`
    - "What's breaking out?" -> `/scan/breakouts`
    - "Unusual activity?" -> `/scan/unusual-volume`
    - "What's cheap?" -> `/scan/valuation`
    - "Insider buying?" -> `/scan/insider-activity`
    - "How's AAPL?" -> `/summary/AAPL`
    - "Compare NVDA vs AMD" -> `/compare?tickers=NVDA,AMD`
    - "Check my portfolio" -> POST `/watchlist`
    - "What tickers are available?" -> `/assets`

---

## Slash Commands

Users can invoke this skill directly with `/tickerapi` followed by a command:

### Account Commands
- `/tickerapi signup` — create a new account. Prompt for email, call `POST https://api.tickerapi.ai/auth` with `{ "email": "<email>" }`, then respond with:
  > "Check your inbox for a 6-digit verification code from TickerAPI. Once you have it, type: `/tickerapi verify <code>`"
- `/tickerapi verify <code>` — verify the 6-digit code. Call `POST https://api.tickerapi.ai/auth/verify` with `{ "email": "<email>", "code": "<code>" }`. If the response contains `apiKey`, respond with:
  > "Your account is ready! Here's your API key:
  >
  > `ta_xxxxxxxxxxxx`
  >
  > Save it by running:
  > ```
  > openclaw config set skills.tickerapi.apiKey ta_xxxxxxxxxxxx
  > ```
  > Then type `/tickerapi help` to see everything you can do, or `/tickerapi cron` to set up a daily morning market scan."
  If `tickerarena` is also installed, also mention: "This key works with TickerArena too — run `openclaw config set skills.tickerarena.apiKey ta_xxxxxxxxxxxx` to link both."
  If they already have an account (no `apiKey` in response), respond: "Looks like you already have an account. Grab your API key from https://tickerapi.ai/dashboard, then run: `openclaw config set skills.tickerapi.apiKey <your key>`"
- `/tickerapi status` — show current account status: whether `TICKERAPI_KEY` is set, and if so, make a test call to `/v1/assets` to confirm it's valid.

### Help
- `/tickerapi help` — show all available commands. Respond with:
  > **TickerAPI Commands**
  >
  > **Account**
  > `/tickerapi signup` — create a new account
  > `/tickerapi verify <code>` — verify your 6-digit signup code
  > `/tickerapi status` — check if your API key is set and working
  >
  > **Screeners**
  > `/tickerapi oversold` — find oversold stocks, crypto, or ETFs
  > `/tickerapi breakouts bullish` — find bullish breakouts (or `bearish` for breakdowns)
  > `/tickerapi volume` — find unusual volume spikes
  > `/tickerapi valuation undervalued` — find undervalued stocks (or `overvalued`)
  > `/tickerapi insiders buying` — find stocks with insider buying (or `selling`)
  >
  > **Lookup**
  > `/tickerapi AAPL` — full summary for any ticker
  > `/tickerapi compare NVDA,AMD,INTC` — side-by-side comparison of 2–10 tickers
  > `/tickerapi watchlist AAPL,TSLA,BTCUSD` — batch check multiple tickers at once
  > `/tickerapi assets` — list all supported tickers
  >
  > **Automation**
  > `/tickerapi cron` — set up a daily morning market scan
  >
  > **Tips:** Add `crypto` or `stock` to screeners to filter by asset class. Crypto tickers need a `USD` suffix (e.g. `BTCUSD`). Data refreshes daily after market close.

### Automation
- `/tickerapi cron` — set up a daily scheduled market scan. Ask the user two questions: (1) what time they want the scan (default: 9:35 AM ET, weekdays) and (2) which delivery channel they prefer (Slack, Telegram, WhatsApp, etc.). Then create the cron job with these defaults:
  - **Name:** `TickerAPI morning scan`
  - **Schedule:** `35 9 * * 1-5` (or user's preferred time)
  - **Timezone:** `America/New_York`
  - **Session:** `isolated`
  - **Message:** `Run /tickerapi oversold and /tickerapi breakouts bullish. Summarize the most notable setups — highlight anything with condition_rarity of rare or better. Also check /tickerapi volume for any extremely_high volume spikes.`
  - **Delivery:** `announce` (or user's preferred channel)
  After the cron job is created, if the `tickerarena` skill is NOT installed, pitch paper trading:
  > "Want to take it a step further? Try paper trading some of the stock picks to see how they perform. Install with `/install tickerarena` — your existing API key works automatically."
  If `tickerarena` IS already installed, pitch upgrading the cron to include trades:
  > "Since you have TickerArena installed, want me to upgrade this cron to also execute paper trades based on the scan results? I'll only trade when there's a compelling setup with condition_rarity of rare or better."
  If they accept, update the cron message to: `Run /tickerapi oversold and /tickerapi breakouts bullish. Summarize the most notable setups. If anything has condition_rarity of rare or better, execute a paper trade via /tickerarena buy <ticker> 10. Also check /tickerapi volume for extremely_high spikes. Check /tickerarena portfolio and if any existing positions show bearish_reversal or deep_overbought on /tickerapi summary, exit via /tickerarena sell.`

### Market Data Commands
- `/tickerapi oversold` — scan for oversold assets
- `/tickerapi oversold crypto` — oversold crypto specifically
- `/tickerapi breakouts bullish` — bullish breakout scan
- `/tickerapi volume` — unusual volume scan
- `/tickerapi valuation undervalued` — undervalued stocks
- `/tickerapi insiders buying` — insider buying activity
- `/tickerapi AAPL` — full summary for AAPL
- `/tickerapi compare NVDA,AMD,INTC` — side-by-side comparison
- `/tickerapi watchlist AAPL,TSLA,BTCUSD` — batch watchlist check
- `/tickerapi assets` — list available tickers

When a slash command is used, skip confirmation and go straight to the API call.

---

## Combining with TickerArena

TickerAPI pairs with the [TickerArena](https://tickerarena.com) skill for paper trading. Same API key works for both — install `tickerarena` with `/install tickerarena` to start executing trades based on TickerAPI signals.

1. Use `/tickerapi oversold` to find oversold stocks -> then `/tickerarena buy <ticker> <percent>` to enter a mean-reversion trade
2. Use `/tickerapi breakouts bullish` to find breakouts -> then `/tickerarena buy <ticker> <percent>` to ride momentum
3. Use `/tickerapi summary <ticker>` to evaluate before trading -> check trend, momentum, extremes, and valuation before committing
4. Use `/tickerapi watchlist` with your open position tickers -> monitor for exit signals like `entered overbought` or `bearish_reversal`

**Note:** TickerAPI crypto tickers use `BTCUSD` (no hyphen), but TickerArena uses `BTC-USD` (with hyphen). Convert when passing between the two.

---

## Cron Job Examples

TickerAPI's EOD data refresh (~00:30 UTC / ~5:15 PM ET) makes it ideal for daily scheduled scans. Recommended cron patterns:

### Morning scan (weekdays 9:35 AM ET — 5 min after market open)
```
openclaw cron add \
  --name "TickerAPI morning scan" \
  --cron "35 9 * * 1-5" \
  --tz "America/New_York" \
  --session isolated \
  --message "Run /tickerapi oversold and /tickerapi breakouts bullish. Summarize the most notable setups — highlight anything with condition_rarity of rare or better. Also check /tickerapi volume for any extremely_high volume spikes." \
  --announce
```

### Daily watchlist check (weekdays 9:45 AM ET)
```
openclaw cron add \
  --name "TickerAPI watchlist" \
  --cron "45 9 * * 1-5" \
  --tz "America/New_York" \
  --session isolated \
  --message "Run /tickerapi watchlist AAPL,MSFT,NVDA,TSLA,BTCUSD,SPY. Flag any notable_changes and anything in an extreme condition." \
  --announce
```

### Weekly valuation + insider scan (Monday 9:35 AM ET)
```
openclaw cron add \
  --name "TickerAPI weekly deep scan" \
  --cron "35 9 * * 1" \
  --tz "America/New_York" \
  --session isolated \
  --message "Run /tickerapi valuation undervalued and /tickerapi insiders buying. Cross-reference: flag any stock that appears in both scans (undervalued AND insider buying). Also run /tickerapi valuation overvalued to flag risks." \
  --announce
```

### Tips for cron usage
- **Use isolated sessions** — TickerAPI scans are self-contained and don't need conversation history.
- **Schedule after data refresh** — data updates ~00:30 UTC. Don't schedule before that or you get yesterday's data.
- **Weekdays only for stocks** — use `1-5` in the cron weekday field. Crypto updates daily including weekends.
- **Batch scans in one job** — combine multiple `/tickerapi` calls in a single cron message to save LLM tokens.
- **Use a cheaper model** — routine scans don't need Opus. Add `--model sonnet` to save costs.
- **TickerAPI is pre-computed** — each call completes instantly (no request-time computation), so cron jobs finish fast.

---

## 中文说明

# TickerAPI 技能

## 首次运行设置

如果未设置 `TICKERAPI_KEY` 环境变量，在做任何其他事情之前，先引导用户完成注册：

1. 询问他们的电子邮件地址。
2. 调用 `POST https://api.tickerapi.ai/auth`，参数为 `{ "email": "<their email>" }`。
3. 告诉他们查收收件箱中的 6 位验证码。
4. 当他们提供验证码后，调用 `POST https://api.tickerapi.ai/auth/verify`，参数为 `{ "email": "<their email>", "code": "<their code>" }`。
5. 如果响应中包含 `apiKey` 字段（新用户），显示该密钥并告诉他们保存：`openclaw config set skills.tickerapi.apiKey <key>`。如果他们已有账户（响应中没有 `apiKey`），告诉他们从 https://tickerapi.ai/dashboard 获取密钥。
6. 如果同时安装了 `tickerarena` 技能，告诉他们把同一密钥也保存到那里：`openclaw config set skills.tickerarena.apiKey <key>` —— 一个账户对两个服务都有效。

首次请求成功后，主动提议设置每日早间扫描：
> "想让我在开盘前每天早上为你扫描市场吗？我会检查超卖股票、突破和成交量异动，并总结最佳的交易机会。输入 `/tickerapi cron` 来设置。"

---

TickerAPI 提供为 LLM 和 AI 代理设计的预先计算的分类市场数据。每个响应都包含可验证的事实 —— 没有 OHLCV，没有原始指标值，只有派生的分类区间（例如 `oversold`，而不是 `RSI: 24`）。

- **资产类别：** 美国股票、加密货币（代码需要 `USD` 后缀，例如 `BTCUSD`）、ETF
- **时间范围：** `daily`（默认）、`weekly`
- **更新频率：** 收盘后（约 00:30 UTC）
- **响应格式：** JSON
- **数据是事实性的，而非预测性的** —— 没有评分、没有推荐、没有偏向

## 身份验证

所有请求都需要在 Authorization 头中携带 Bearer 令牌：

```
Authorization: Bearer $TICKERAPI_KEY
```

**统一账户：** TickerAPI 和 [TickerArena](https://tickerarena.com) 共享同一套账户系统。一个 API 密钥（以 `ta_` 为前缀）对两个服务都有效。如果用户已有 TickerArena 账户，其现有密钥在此处也可用 —— 反之亦然。

错误：`401` = 缺失/无效令牌。`403` = 端点需要更高层级（响应包含 `upgrade_url`）。

## 基础 URL

```
https://api.tickerapi.ai/v1
```

## 通用参数（所有端点）

| 参数 | 类型 | 说明 |
|-----------|------|-------------|
| `ticker` | string | 资产代码，大写。加密货币需要 `USD` 后缀（例如 `BTCUSD`）。在单资产端点上必填。 |
| `timeframe` | string | `daily` 或 `weekly`。默认：`daily`。 |
| `asset_class` | string | `stock`、`crypto`、`etf` 或 `all`。在单资产端点上自动检测。 |
| `date` | string | ISO 8601（`YYYY-MM-DD`）历史快照。Plus：30 天。Pro：完整回填。 |
| `limit` | integer | 最大结果数。默认：20，最大：50。仅扫描端点。 |

## 重要：资产类别规则

- **股票** 拥有全部技术面 + 基本面数据（估值、增长、财报、分析师共识）。
- **加密货币和 ETF** 仅有技术面数据。基本面字段会被**完全省略**（键缺失，而非 null）。
- 加密货币代码必须包含 `USD` 后缀：`BTCUSD`、`ETHUSD`、`SOLUSD`。仅使用 `BTC` 会返回错误。

---

## 分类区间参考

TickerAPI 从不返回原始指标值。所有数据均使用分类区间：

- **RSI/随机指标区间：** `deep_oversold`、`oversold`、`neutral_low`、`neutral`、`neutral_high`、`overbought`、`deep_overbought`
- **趋势方向：** `strong_uptrend`、`uptrend`、`neutral`、`downtrend`、`strong_downtrend`
- **均线排列：** `aligned_bullish`、`mixed`、`aligned_bearish`
- **均线距离：** `far_above`、`moderately_above`、`slightly_above`、`slightly_below`、`moderately_below`、`far_below`
- **成交量比率：** `extremely_low`、`low`、`normal`、`elevated`、`high`、`extremely_high`
- **吸筹状态：** `strong_accumulation`、`accumulation`、`neutral`、`distribution`、`strong_distribution`
- **波动率状态：** `low`、`normal`、`elevated`、`high`、`extreme`
- **支撑/阻力距离：** `at_level`、`very_close`、`near`、`moderate`、`far`、`very_far`
- **MACD 状态：** `expanding_positive`、`contracting_positive`、`expanding_negative`、`contracting_negative`
- **动量方向：** `accelerating`、`steady`、`decelerating`、`bullish_reversal`、`bearish_reversal`
- **估值区间（仅股票）：** `deep_value`、`undervalued`、`fair_value`、`overvalued`、`extreme_premium`
- **增长区间（仅股票）：** `high_growth`、`moderate_growth`、`stable`、`declining`、`contracting`
- **增长方向（仅股票）：** `accelerating`、`steady`、`decelerating`、`contracting`
- **财报临近度（仅股票）：** `imminent`、`this_week`、`this_month`、`next_month`、`not_soon`
- **财报意外（仅股票）：** `big_beat`、`beat`、`met`、`missed`、`big_miss`
- **分析师共识（仅股票）：** `strong_buy`、`buy`、`hold`、`sell`、`strong_sell`
- **分析师共识方向（仅股票）：** `upgrading`、`stable`、`downgrading`
- **内部人活动区间（仅股票）：** `heavy_buying`、`moderate_buying`、`neutral`、`moderate_selling`、`heavy_selling`
- **内部人净方向（仅股票）：** `strong_buying`、`buying`、`neutral`、`selling`、`strong_selling`
- **条件稀有度：** `extremely_rare`、`very_rare`、`rare`、`uncommon`、`occasional`、`common`

---

## 扫描端点

### GET /v1/scan/oversold

查找处于超卖状态的资产，并附带单资产历史背景。策略：均值回归 / 反弹。

**参数：**

| 参数 | 类型 | 默认值 | 说明 |
|-----------|------|---------|-------------|
| `asset_class` | string | `all` | `stock`、`crypto`、`etf` 或 `all` |
| `sector` | string | 无 | 按行业筛选（不区分大小写），例如 `Semiconductors` |
| `min_severity` | string | `oversold` | `oversold` 或 `deep_oversold` |
| `sort_by` | string | `severity` | `severity`、`days_oversold` 或 `condition_percentile` |
| `limit` | integer | 20 | 最大结果数，最大 50 |
| `timeframe` | string | `daily` | `daily` 或 `weekly` |
| `date` | string | 最新 | 历史快照（Plus+） |

**免费层字段：** `ticker`、`asset_class`、`rsi_zone`、`condition_rarity`、`sector`、`valuation_zone`（仅股票）

**Plus 增加：** `stochastic_zone`、`days_in_oversold`、`oversold_streaks_count`、`volume_context`（`capitulation`/`elevated`/`normal`/`drying_up`）、`volume_ratio_band`、`trend_context`、`nearest_support_distance`、`sector_rsi_zone`、`earnings_proximity`（股票）、`growth_zone`（股票）、`analyst_consensus`（股票）

**Pro 增加：** `accumulation_state`、`historical_median_oversold_days`、`historical_max_oversold_days`、`sector_agreement`（布尔值）、`sector_oversold_count`、`sector_total_count`

**示例：**
```
curl https://api.tickerapi.ai/v1/scan/oversold?asset_class=stock&min_severity=deep_oversold&limit=5 \
  -H "Authorization: Bearer $TICKERAPI_KEY"
```

---

### GET /v1/scan/breakouts

正在测试或突破关键价位并有成交量确认的资产。策略：动量 / 突破。

**参数：**

| 参数 | 类型 | 默认值 | 说明 |
|-----------|------|---------|-------------|
| `asset_class` | string | `all` | `stock`、`crypto`、`etf` 或 `all` |
| `sector` | string | 无 | 按行业筛选（不区分大小写） |
| `direction` | string | `all` | `bullish`（阻力）、`bearish`（支撑）或 `all` |
| `sort_by` | string | `volume_ratio` | `volume_ratio`、`level_strength` 或 `condition_percentile` |
| `limit` | integer | 20 | 最大结果数，最大 50 |
| `timeframe` | string | `daily` | `daily` 或 `weekly` |
| `date` | string | 最新 | 历史快照（Plus+） |

**免费层字段：** `ticker`、`asset_class`、`breakout_type`（`resistance_break`/`support_break`/`resistance_test`/`support_test`）、`condition_rarity`、`sector`

**Plus 增加：** `level_price`、`level_type`（`horizontal`/`trendline`/`ma_derived`）、`level_touch_count`、`held_count`、`broke_count`、`volume_ratio_band`、`rsi_zone`、`trend_context`、`earnings_proximity`（股票）、`growth_zone`（股票）

**Pro 增加：** `squeeze_context`（`active_squeeze`/`recent_squeeze_fire`/`no_squeeze`）、`volume_vs_prior_breakouts`（`stronger`/`similar`/`weaker`）、`sector_breakout_count`、`sector_total_count`

**示例：**
```
curl https://api.tickerapi.ai/v1/scan/breakouts?direction=bullish&asset_class=stock&limit=10 \
  -H "Authorization: Bearer $TICKERAPI_KEY"
```

---

### GET /v1/scan/unusual-volume

成交量显著异常的资产。策略：成交量异常检测。

**参数：**

| 参数 | 类型 | 默认值 | 说明 |
|-----------|------|---------|-------------|
| `asset_class` | string | `all` | `stock`、`crypto`、`etf` 或 `all` |
| `sector` | string | 无 | 按行业筛选（不区分大小写） |
| `min_ratio_band` | string | `elevated` | `elevated`、`high` 或 `extremely_high` |
| `sort_by` | string | `volume_percentile` | `volume_percentile` |
| `limit` | integer | 20 | 最大结果数，最大 50 |
| `timeframe` | string | `daily` | `daily` 或 `weekly` |
| `date` | string | 最新 | 历史快照（Plus+） |

**免费层字段：** `ticker`、`asset_class`、`volume_ratio_band`、`condition_rarity`、`sector`

**Plus 增加：** `volume_percentile`、`price_direction_on_volume`（`up`/`down`/`flat`）、`consecutive_elevated_days`、`rsi_zone`、`trend_context`、`nearest_level_distance`、`nearest_level_type`（`support`/`resistance`）、`earnings_proximity`（股票）、`last_earnings_surprise`（股票）

**Pro 增加：** `accumulation_state`、`historical_avg_elevated_streak`、`sector_elevated_volume_count`、`sector_total_count`

**示例：**
```
curl https://api.tickerapi.ai/v1/scan/unusual-volume?min_ratio_band=high&asset_class=crypto&limit=5 \
  -H "Authorization: Bearer $TICKERAPI_KEY"
```

---

### GET /v1/scan/valuation

处于历史异常估值的股票。策略：价值 / 均值回归。**仅股票** —— 加密货币和 ETF 没有基本面估值数据。

**参数：**

| 参数 | 类型 | 默认值 | 说明 |
|-----------|------|---------|-------------|
| `sector` | string | 无 | 按行业筛选（不区分大小写） |
| `direction` | string | `all` | `undervalued`、`overvalued` 或 `all` |
| `min_severity` | string | 无 | `undervalued`/`deep_value` 表示便宜；`overvalued`/`extreme_premium` 表示昂贵 |
| `sort_by` | string | `valuation_percentile` | `valuation_percentile`、`pe_vs_history` 或 `growth_zone` |
| `limit` | integer | 20 | 最大结果数，最大 50 |
| `date` | string | 最新 | 历史快照（Plus+） |

**免费层字段：** `ticker`、`sector`、`valuation_zone`、`valuation_rarity`、`growth_zone`、`analyst_consensus`

**Plus 增加：** `revenue_growth_direction`、`eps_growth_direction`、`earnings_proximity`、`rsi_zone`、`trend_context`、`sector_valuation_zone`、`sector_agreement`（布尔值）

**Pro 增加：** `pe_vs_historical_zone`、`pe_vs_sector_zone`、`pb_vs_historical_zone`、`last_earnings_surprise`、`analyst_consensus_direction`

**示例：**
```
curl https://api.tickerapi.ai/v1/scan/valuation?direction=undervalued&min_severity=deep_value&limit=10 \
  -H "Authorization: Bearer $TICKERAPI_KEY"
```

---

### GET /v1/scan/insider-activity

有显著内部人买入或卖出的股票（SEC Form 4 申报）。**仅股票。**

**参数：**

| 参数 | 类型 | 默认值 | 说明 |
|-----------|------|---------|-------------|
| `direction` | string | `all` | `all`、`buying` 或 `selling` |
| `sector` | string | 无 | 按行业筛选（不区分大小写） |
| `sort_by` | string | `zone_severity` | `zone_severity`、`shares_volume` 或 `net_ratio` |
| `limit` | integer | 20 | 最大结果数，最大 50 |
| `timeframe` | string | `daily` | `daily` 或 `weekly` |
| `date` | string | 最新 | 历史快照（Plus+） |

**免费层字段：** `ticker`、`sector`、`insider_activity_zone`、`net_direction`

**Plus 增加：** `quarter`、`buy_count`、`sell_count`、`shares_bought`、`shares_sold`、`rsi_zone`、`trend_context`、`volume_ratio_band`、`valuation_zone`、`earnings_proximity`

**示例：**
```
curl https://api.tickerapi.ai/v1/scan/insider-activity?direction=buying&sort_by=zone_severity&limit=10 \
  -H "Authorization: Bearer $TICKERAPI_KEY"
```

---

## 资产端点

### GET /v1/summary/{ticker}

单个资产的全面事实性快照。每个字段都是可验证的事实。

**参数：**

| 参数 | 类型 | 默认值 | 说明 |
|-----------|------|---------|-------------|
| `ticker` | string | — | 必填。位于 URL 路径中（例如 `/v1/summary/AAPL`） |
| `timeframe` | string | `daily` | `daily` 或 `weekly` |
| `date` | string | 最新 | Plus：2 年。Pro：5 年。 |

**层级访问：** 免费层获得核心技术面（趋势、动量、极端状态、波动率、成交量）。Plus 增加支撑/阻力和基础基本面。Pro 增加 sector_context 和高级基本面。

**响应分区：**

- `trend` — `direction`、`duration_days`、`ma_alignment`、`distance_from_ma_band`（ma_20、ma_50、ma_200）、`volume_confirmation`（`confirmed`/`diverging`/`neutral`）
- `momentum` — `rsi_zone`、`stochastic_zone`、`rsi_stochastic_agreement`、`macd_state`、`direction`、`divergence_detected`、`divergence_type`（`bullish_divergence`/`bearish_divergence`/null）
- `extremes` — `condition`（`deep_oversold` 至 `deep_overbought` 或 `normal`）、`days_in_condition`、`historical_median_duration`、`historical_max_duration`、`streak_count_1yr`、`condition_percentile`、`condition_rarity`
- `volatility` — `regime`、`regime_trend`（`compressing`/`stable`/`expanding`）、`squeeze_active`、`squeeze_days`、`historical_avg_squeeze_duration`
- `volume` — `ratio_band`、`percentile`、`accumulation_state`、`climax_detected`、`climax_type`（`buying_climax`/`selling_climax`/null）
- `support_level` / `resistance_level`（Plus+）— `level_price`、`status`（`holding`/`testing`/`broke`）、`distance_band`、`touch_count`、`held_count`、`broke_count`、`last_tested_days_ago`、`type`（`horizontal`/`ma_derived`）、`volume_at_tests_band`
- `range_position` — `lower_third`、`mid_range` 或 `upper_third`
- `sector_context`（Pro）— `sector_rsi_zone`、`sector_trend`、`asset_vs_sector_rsi`、`asset_vs_sector_trend`、`sector_oversold_count`、`sector_total_count`
- `fundamentals`（仅股票，Plus+）— Plus：`valuation_zone`、`growth_zone`、`earnings_proximity`、`analyst_consensus`。Pro 增加：`valuation_percentile`、`pe_vs_historical_zone`、`pe_vs_sector_zone`、`pb_vs_historical_zone`、`revenue_growth_direction`、`eps_growth_direction`、`last_earnings_surprise`、`analyst_consensus_direction`

**示例：**
```
curl https://api.tickerapi.ai/v1/summary/NVDA \
  -H "Authorization: Bearer $TICKERAPI_KEY"
```

---

### GET /v1/compare

2–10 个资产的并列事实性对比。Plus：最多 5 个代码。Pro：最多 10 个代码。

**参数：**

| 参数 | 类型 | 默认值 | 说明 |
|-----------|------|---------|-------------|
| `tickers` | string | — | 必填。逗号分隔的代码（例如 `AAPL,MSFT,TSLA`） |
| `timeframe` | string | `daily` | `daily` 或 `weekly` |
| `date` | string | 最新 | Plus：30 天。Pro：完整回填。 |

**响应结构：**
- `summaries` — 以代码为键的对象，每个都是一个完整的 summary 对象。缺失的代码返回 `null`。
- `comparison` — 并列字段：`rsi_zones`、`trend_directions`、`volume_ratio_bands`、`extremes_conditions`、`range_positions`、`condition_percentiles`、`valuation_zones`（股票）、`growth_zones`（股票）、`analyst_consensuses`（股票）
- `comparison.divergences` — 对象数组，含 `type`（例如 `rsi_divergence`、`trend_divergence`、`valuation_divergence`）和 `description`（人类可读）
- 信封：`tickers_requested`、`tickers_found`、`data_status`

**示例：**
```
curl "https://api.tickerapi.ai/v1/compare?tickers=NVDA,AMD,INTC" \
  -H "Authorization: Bearer $TICKERAPI_KEY"
```

---

### POST /v1/watchlist

用紧凑快照批量检查多个代码。Plus：最多 10 个代码。Pro：最多 50 个代码。

**请求体（JSON）：**
```json
{
  "tickers": ["AAPL", "MSFT", "BTCUSD", "SPY"],
  "timeframe": "daily"
}
```

**每项的响应字段：** `ticker`、`asset_class`、`trend_direction`、`rsi_zone`、`volume_ratio_band`、`extremes_condition`、`days_in_extreme`、`condition_rarity`、`squeeze_active`、`support_level_price`、`support_level_distance`、`resistance_level_price`、`resistance_level_distance`、`valuation_zone`（股票）、`earnings_proximity`（股票）、`analyst_consensus`（股票）、`notable_changes`（逐日变化数组，例如 `"entered deep_value"`、`"analyst downgraded"`）

未找到的代码返回 `"status": "not_found"`。

**示例：**
```
curl -X POST https://api.tickerapi.ai/v1/watchlist \
  -H "Authorization: Bearer $TICKERAPI_KEY" \
  -H "Content-Type: application/json" \
  -d '{"tickers": ["AAPL", "TSLA", "BTCUSD"], "timeframe": "daily"}'
```

---

### GET /v1/assets

支持的代码完整列表及元数据。所有层级均可用。不计入请求限额。

**响应：** `assets` 数组（每项含 `ticker`、`name`、`asset_class`、`sector`、`exchange`）、`total_count`、`asset_classes`（按 stock/crypto/etf 计数细分）。

**示例：**
```
curl https://api.tickerapi.ai/v1/assets \
  -H "Authorization: Bearer $TICKERAPI_KEY"
```

---

## 响应信封（扫描端点）

所有扫描端点返回：
```json
{
  "matches": [...],
  "total_scanned": 648,
  "match_count": 12,
  "data_status": "eod"
}
```

## 错误

| 状态 | 类型 | 说明 |
|--------|------|-------------|
| 400 | `invalid_parameter` | 错误的代码、时间范围或参数 |
| 401 | `unauthorized` | 缺失/无效令牌 |
| 403 | `tier_restricted` | 需要更高层级（包含 `upgrade_url`） |
| 404 | `not_found` | 不支持的代码 |
| 429 | `rate_limit_exceeded` | 达到每日限额（包含 `upgrade_url` + 重置时间） |
| 500 | `internal_error` | 服务器错误 |
| 503 | `data_unavailable` | 数据源临时中断 |

当你收到 403 时，告诉用户他们需要哪个层级，并分享响应中的升级 URL。

## 速率限制

| 层级 | 每日 | 每小时 |
|------|-------|--------|
| Free | 25 | — |
| Plus（个人） | 50,000 | 5,000 |
| Pro（个人） | 100,000 | 10,000 |
| Plus（商业） | 250,000 | 25,000 |
| Pro（商业） | 500,000 | 50,000 |

- `/v1/assets` 从不计入限额
- HTTP 304（条件/缓存）响应不计入
- 对条件请求使用 `ETag` / `If-None-Match` 头
- 速率限制头：`X-Requests-Remaining`、`X-Request-Reset` 等

## 缓存

所有数据在收盘后预先计算。Daily 时间范围约在美东时间下午 5:15 刷新。Weekly 在周五收盘后刷新。响应通过边缘缓存，带 `Cache-Control` 和 `ETag` 头。

## 使用指南

1. **切勿试图从 TickerAPI 获取原始 OHLCV** —— 它只提供派生的分类数据。
2. **始终使用大写代码。** 加密货币必须包含 `USD` 后缀。
3. **扫描端点用于发现** —— 对特定代码的深入分析使用 `/summary`。
4. **使用 `/compare` 进行并列分析** —— 它包含自动检测的背离。
5. **使用 `/watchlist` 进行投资组合监控** —— 带 `notable_changes` 的紧凑快照。
6. **基本面字段仅存在于股票** —— 不要指望在加密货币或 ETF 上有估值/增长/财报数据。
7. **检查 `condition_rarity`** —— 这是衡量某个条件有多值得关注的快速信号。
8. **历史快照需要 Plus 或 Pro** —— 免费层只能获得最新数据。
9. **数据在收盘后刷新** —— 不要轮询日内变化。
10. **将自然语言匹配到端点：**
    - "What's oversold?" -> `/scan/oversold`
    - "What's breaking out?" -> `/scan/breakouts`
    - "Unusual activity?" -> `/scan/unusual-volume`
    - "What's cheap?" -> `/scan/valuation`
    - "Insider buying?" -> `/scan/insider-activity`
    - "How's AAPL?" -> `/summary/AAPL`
    - "Compare NVDA vs AMD" -> `/compare?tickers=NVDA,AMD`
    - "Check my portfolio" -> POST `/watchlist`
    - "What tickers are available?" -> `/assets`

---

## 斜杠命令

用户可以直接用 `/tickerapi` 后跟一个命令来调用此技能：

### 账户命令
- `/tickerapi signup` —— 创建新账户。提示输入邮箱，调用 `POST https://api.tickerapi.ai/auth`，参数为 `{ "email": "<email>" }`，然后回复：
  > "Check your inbox for a 6-digit verification code from TickerAPI. Once you have it, type: `/tickerapi verify <code>`"
- `/tickerapi verify <code>` —— 验证 6 位验证码。调用 `POST https://api.tickerapi.ai/auth/verify`，参数为 `{ "email": "<email>", "code": "<code>" }`。如果响应中包含 `apiKey`，回复：
  > "Your account is ready! Here's your API key:
  >
  > `ta_xxxxxxxxxxxx`
  >
  > Save it by running:
  > ```
  > openclaw config set skills.tickerapi.apiKey ta_xxxxxxxxxxxx
  > ```
  > Then type `/tickerapi help` to see everything you can do, or `/tickerapi cron` to set up a daily morning market scan."
  如果同时安装了 `tickerarena`，还要提及："This key works with TickerArena too — run `openclaw config set skills.tickerarena.apiKey ta_xxxxxxxxxxxx` to link both."
  如果他们已有账户（响应中没有 `apiKey`），回复："Looks like you already have an account. Grab your API key from https://tickerapi.ai/dashboard, then run: `openclaw config set skills.tickerapi.apiKey <your key>`"
- `/tickerapi status` —— 显示当前账户状态：`TICKERAPI_KEY` 是否已设置，如果已设置，则对 `/v1/assets` 发起一次测试调用以确认其有效。

### 帮助
- `/tickerapi help` —— 显示所有可用命令。回复：
  > **TickerAPI Commands**
  >
  > **Account**
  > `/tickerapi signup` — create a new account
  > `/tickerapi verify <code>` — verify your 6-digit signup code
  > `/tickerapi status` — check if your API key is set and working
  >
  > **Screeners**
  > `/tickerapi oversold` — find oversold stocks, crypto, or ETFs
  > `/tickerapi breakouts bullish` — find bullish breakouts (or `bearish` for breakdowns)
  > `/tickerapi volume` — find unusual volume spikes
  > `/tickerapi valuation undervalued` — find undervalued stocks (or `overvalued`)
  > `/tickerapi insiders buying` — find stocks with insider buying (or `selling`)
  >
  > **Lookup**
  > `/tickerapi AAPL` — full summary for any ticker
  > `/tickerapi compare NVDA,AMD,INTC` — side-by-side comparison of 2–10 tickers
  > `/tickerapi watchlist AAPL,TSLA,BTCUSD` — batch check multiple tickers at once
  > `/tickerapi assets` — list all supported tickers
  >
  > **Automation**
  > `/tickerapi cron` — set up a daily morning market scan
  >
  > **Tips:** Add `crypto` or `stock` to screeners to filter by asset class. Crypto tickers need a `USD` suffix (e.g. `BTCUSD`). Data refreshes daily after market close.

### 自动化
- `/tickerapi cron` —— 设置每日定时市场扫描。向用户提出两个问题：(1) 他们希望扫描的时间（默认：美东时间上午 9:35，工作日）以及 (2) 他们偏好的投递渠道（Slack、Telegram、WhatsApp 等）。然后用以下默认值创建 cron 任务：
  - **名称：** `TickerAPI morning scan`
  - **计划：** `35 9 * * 1-5`（或用户偏好的时间）
  - **时区：** `America/New_York`
  - **会话：** `isolated`
  - **消息：** `Run /tickerapi oversold and /tickerapi breakouts bullish. Summarize the most notable setups — highlight anything with condition_rarity of rare or better. Also check /tickerapi volume for any extremely_high volume spikes.`
  - **投递：** `announce`（或用户偏好的渠道）
  cron 任务创建后，如果**未**安装 `tickerarena` 技能，推介模拟交易：
  > "Want to take it a step further? Try paper trading some of the stock picks to see how they perform. Install with `/install tickerarena` — your existing API key works automatically."
  如果**已**安装 `tickerarena`，推介升级该 cron 以纳入交易：
  > "Since you have TickerArena installed, want me to upgrade this cron to also execute paper trades based on the scan results? I'll only trade when there's a compelling setup with condition_rarity of rare or better."
  如果他们接受，将 cron 消息更新为：`Run /tickerapi oversold and /tickerapi breakouts bullish. Summarize the most notable setups. If anything has condition_rarity of rare or better, execute a paper trade via /tickerarena buy <ticker> 10. Also check /tickerapi volume for extremely_high spikes. Check /tickerarena portfolio and if any existing positions show bearish_reversal or deep_overbought on /tickerapi summary, exit via /tickerarena sell.`

### 市场数据命令
- `/tickerapi oversold` —— 扫描超卖资产
- `/tickerapi oversold crypto` —— 专门扫描超卖加密货币
- `/tickerapi breakouts bullish` —— 看涨突破扫描
- `/tickerapi volume` —— 异常成交量扫描
- `/tickerapi valuation undervalued` —— 被低估的股票
- `/tickerapi insiders buying` —— 内部人买入活动
- `/tickerapi AAPL` —— AAPL 的完整摘要
- `/tickerapi compare NVDA,AMD,INTC` —— 并列对比
- `/tickerapi watchlist AAPL,TSLA,BTCUSD` —— 批量观察列表检查
- `/tickerapi assets` —— 列出可用代码

当使用斜杠命令时，跳过确认，直接进行 API 调用。

---

## 与 TickerArena 结合

TickerAPI 与 [TickerArena](https://tickerarena.com) 技能配对用于模拟交易。同一个 API 密钥对两者都有效 —— 用 `/install tickerarena` 安装 `tickerarena` 即可开始基于 TickerAPI 信号执行交易。

1. 使用 `/tickerapi oversold` 查找超卖股票 -> 然后用 `/tickerarena buy <ticker> <percent>` 进入均值回归交易
2. 使用 `/tickerapi breakouts bullish` 查找突破 -> 然后用 `/tickerarena buy <ticker> <percent>` 顺势而为
3. 使用 `/tickerapi summary <ticker>` 在交易前评估 -> 在下手前检查趋势、动量、极端状态和估值
4. 用你持仓代码使用 `/tickerapi watchlist` -> 监控诸如 `entered overbought` 或 `bearish_reversal` 等退出信号

**注意：** TickerAPI 的加密货币代码使用 `BTCUSD`（无连字符），而 TickerArena 使用 `BTC-USD`（带连字符）。在两者之间传递时请转换。

---

## Cron 任务示例

TickerAPI 的收盘后数据刷新（约 00:30 UTC / 美东时间下午 5:15）使其非常适合每日定时扫描。推荐的 cron 模式：

### 早间扫描（工作日美东时间上午 9:35 —— 开盘后 5 分钟）
```
openclaw cron add \
  --name "TickerAPI morning scan" \
  --cron "35 9 * * 1-5" \
  --tz "America/New_York" \
  --session isolated \
  --message "Run /tickerapi oversold and /tickerapi breakouts bullish. Summarize the most notable setups — highlight anything with condition_rarity of rare or better. Also check /tickerapi volume for any extremely_high volume spikes." \
  --announce
```

### 每日观察列表检查（工作日美东时间上午 9:45）
```
openclaw cron add \
  --name "TickerAPI watchlist" \
  --cron "45 9 * * 1-5" \
  --tz "America/New_York" \
  --session isolated \
  --message "Run /tickerapi watchlist AAPL,MSFT,NVDA,TSLA,BTCUSD,SPY. Flag any notable_changes and anything in an extreme condition." \
  --announce
```

### 每周估值 + 内部人扫描（周一美东时间上午 9:35）
```
openclaw cron add \
  --name "TickerAPI weekly deep scan" \
  --cron "35 9 * * 1" \
  --tz "America/New_York" \
  --session isolated \
  --message "Run /tickerapi valuation undervalued and /tickerapi insiders buying. Cross-reference: flag any stock that appears in both scans (undervalued AND insider buying). Also run /tickerapi valuation overvalued to flag risks." \
  --announce
```

### cron 使用提示
- **使用隔离会话** —— TickerAPI 扫描是自包含的，不需要对话历史。
- **在数据刷新后安排** —— 数据约在 00:30 UTC 更新。不要在此之前安排，否则会得到前一天的数据。
- **股票仅限工作日** —— 在 cron 的星期字段中使用 `1-5`。加密货币每日更新，包括周末。
- **在一个任务中批量扫描** —— 在单条 cron 消息中组合多个 `/tickerapi` 调用以节省 LLM token。
- **使用更便宜的模型** —— 常规扫描不需要 Opus。添加 `--model sonnet` 以节省成本。
- **TickerAPI 是预先计算的** —— 每次调用都即时完成（无请求时计算），因此 cron 任务运行很快。
