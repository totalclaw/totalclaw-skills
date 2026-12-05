---
name: dwlf
description: |
  与 DWLF (dwlf.co.uk) 互动，这是一个加密货币和股票市场分析平台。
  用于：市场数据、价格图表、技术指标（EMA、RSI、DSS、S/R、趋势线、
  烛台模式、SMC）、策略（视觉信号生成器）、回溯测试、自定义事件、
  交易信号、投资组合跟踪、观察列表、交易日志和学术内容。
  触发：市场分析、交易信号、回测、投资组合、DWLF、图表指标、
  支持/阻力、策略构建器、交易日志、观察列表、BTC 怎么样、市场怎么样。
description_en: "Interact with DWLF (dwlf.co.uk), a crypto and stock market analysis platform. Use for: market data, price charts, technical indicators (EMA, RSI, DSS, S/R, trendlines, candlestick patterns, SMC), strategies (visual signal generator), backtesting, custom events, trading signals, portfolio tracking, watchlists, trading logs, and academic content. Triggers: market analysis, trading signals, backtesting, portfolio, DWLF, chart indicators, support/resistance, strategy builder, trading log, watchlist, how's BTC, how's the market."
description_ar: "تفاعل مع DWLF (dwlf.co.uk)، وهي منصة تحليل للعملات المشفرة وأسواق الأسهم. تُستخدم لـ: بيانات السوق، ومخططات الأسعار، والمؤشرات الفنية (EMA، RSI، DSS، S/R، خطوط الاتجاه، أنماط الشموع، SMC)، والاستراتيجيات (مولّد إشارات مرئي)، والاختبار الخلفي، والأحداث المخصصة، وإشارات التداول، وتتبع المحفظة، وقوائم المراقبة، وسجل التداول، والمحتوى الأكاديمي. المحفزات: تحليل السوق، إشارات التداول، الاختبار الخلفي، المحفظة، DWLF، مؤشرات المخططات، الدعم/المقاومة، منشئ الاستراتيجيات، سجل التداول، قائمة المراقبة، كيف حال BTC، كيف حال السوق."
description_ms: "Berinteraksi dengan DWLF (dwlf.co.uk), platform analisis pasaran kripto dan saham. Digunakan untuk: data pasaran, carta harga, penunjuk teknikal (EMA, RSI, DSS, S/R, garis trend, corak candlestick, SMC), strategi (penjana isyarat visual), ujian balik, peristiwa tersuai, isyarat dagangan, penjejakan portfolio, senarai pantau, log dagangan dan kandungan akademik. Pencetus: analisis pasaran, isyarat dagangan, ujian balik, portfolio, DWLF, penunjuk carta, sokongan/rintangan, pembina strategi, log dagangan, senarai pantau, bagaimana BTC, bagaimana pasaran."
description_vi: "Tương tác với DWLF (dwlf.co.uk), một nền tảng phân tích thị trường tiền mã hóa và chứng khoán. Dùng cho: dữ liệu thị trường, biểu đồ giá, chỉ báo kỹ thuật (EMA, RSI, DSS, S/R, đường xu hướng, mẫu nến, SMC), chiến lược (trình tạo tín hiệu trực quan), kiểm thử hồi tố, sự kiện tùy chỉnh, tín hiệu giao dịch, theo dõi danh mục đầu tư, danh sách theo dõi, nhật ký giao dịch và nội dung học thuật. Kích hoạt: phân tích thị trường, tín hiệu giao dịch, kiểm thử hồi tố, danh mục đầu tư, DWLF, chỉ báo biểu đồ, hỗ trợ/kháng cự, trình tạo chiến lược, nhật ký giao dịch, danh sách theo dõi, BTC thế nào, thị trường thế nào."
metadata:
  clawdbot:
    emoji: "📊"
    requires:
      bins: ["curl", "jq"]
---

# DWLF — Market Analysis Platform

API base: `https://api.dwlf.co.uk/v2`

## Auth

Use API key auth. Check `TOOLS.md` for the key. Header:
```
Authorization: ApiKey dwlf_sk_...
```

Helper script: `scripts/dwlf-api.sh`

## Quick Start

```bash
# Generic GET request
./scripts/dwlf-api.sh GET /market-data/BTC-USD

# With query params
./scripts/dwlf-api.sh GET "/events?symbol=BTC-USD&limit=10"

# POST request
./scripts/dwlf-api.sh POST /visual-backtests '{"strategyId":"...","symbol":"BTC-USD"}'
```

## Symbol Format

- Crypto: `BTC-USD`, `ETH-USD`, `SOL-USD` (always with `-USD` suffix)
- Stocks/ETFs: `TSLA`, `NVDA`, `META`, `MARA`, `RIOT`
- Forex: `GBP-USD`, `EUR-USD`

If user says "BTC" → use `BTC-USD`. If "TSLA" → use `TSLA`.

## Core Endpoints

### Market Data
| Method | Path | Description |
|--------|------|-------------|
| GET | `/market-data/{symbol}?interval=1d&limit=50` | OHLCV candles |
| GET | `/market-data/symbols` | List all tracked symbols |
| GET | `/support-resistance/{symbol}` | S/R levels with scores |
| GET | `/chart-indicators/{symbol}?interval=1d` | All indicators (RSI, EMA, MACD, etc.) |
| GET | `/trendlines/{symbol}` | Auto-detected trendlines |
| GET | `/events?symbol={symbol}&limit=20` | System events (breakouts) |
| GET | `/events?type=custom_event&scope=user&symbol={symbol}&days=30` | User's custom events (wcl, dss, reversals etc.) |

### Strategies & Signals
| Method | Path | Description |
|--------|------|-------------|
| GET | `/visual-strategies` | List user's strategies |
| GET | `/visual-strategies/{id}` | Strategy details |
| POST | `/visual-strategies` | Create strategy |
| PUT | `/visual-strategies/{id}` | Update strategy |
| GET | `/user/trade-signals/active` | Active trade signals |
| GET | `/user/trade-signals/recent?limit=20` | Recent signals |
| GET | `/user/trade-signals/stats` | Signal performance stats |
| GET | `/user/trade-signals/symbol/{symbol}` | Signals for a symbol |

### Backtesting
| Method | Path | Description |
|--------|------|-------------|
| POST | `/visual-backtests` | Trigger backtest (async) |
| GET | `/visual-backtests/{id}` | Get backtest results |

Backtests are async — POST triggers, then poll GET until complete.

### Portfolio & Trades
| Method | Path | Description |
|--------|------|-------------|
| GET | `/portfolios` | List portfolios |
| GET | `/portfolios/{id}` | Portfolio details + holdings |
| GET | `/trades?status=open` | List trades |
| POST | `/trades` | Log a new trade |
| PUT | `/trades/{id}` | Update trade |
| GET | `/trade-plans` | List trade plans |

### Watchlist
| Method | Path | Description |
|--------|------|-------------|
| GET | `/watchlist` | Get watchlist |
| POST | `/watchlist` | Add symbol (`{"symbol":"BTC-USD"}`) |
| DELETE | `/watchlist/{symbol}` | Remove symbol |

### Custom Events
| Method | Path | Description |
|--------|------|-------------|
| GET | `/custom-events` | List custom events |
| POST | `/custom-events` | Create custom event |
| GET | `/custom-events/{id}` | Event details |

### Custom Event Symbol Activation
| Method | Path | Description |
|--------|------|-------------|
| POST | `/custom-event-symbols/:eventId/enable-all` | Bulk activate symbols for an event |
| POST | `/custom-event-symbols/:eventId/disable-all` | Bulk deactivate symbols for an event |
| GET | `/custom-event-symbols/event/:eventId` | Get active symbols for an event |
| GET | `/custom-event-symbols` | List all event-symbol associations |

### Strategy Symbol Activation
| Method | Path | Description |
|--------|------|-------------|
| POST | `/strategy-symbols/:strategyId/enable-all` | Bulk activate symbols for a strategy |
| POST | `/strategy-symbols/:strategyId/disable-all` | Bulk deactivate symbols for a strategy |
| GET | `/strategy-symbols/strategy/:strategyId` | Get active symbols for a strategy |
| GET | `/strategy-symbols` | List all strategy-symbol associations |

### Evaluations
| Method | Path | Description |
|--------|------|-------------|
| POST | `/evaluations` | Trigger evaluation run |
| GET | `/evaluations/{id}` | Get evaluation results |

## Symbol Activation (Required After Creation)

> ⚠️ **IMPORTANT:** Creating a custom event or strategy does **NOT** automatically activate it for any symbols. After creation, you **MUST** ask the user which symbols to activate it for, then call the enable endpoint. Without this step, the event/strategy will **not fire or generate signals**.

### Workflow: Custom Events
1. Create the event → `POST /custom-events`
2. Compile the event → `POST /custom-events/{id}/compile`
3. **Ask the user** which symbols to activate for
4. **Activate symbols** → `POST /custom-event-symbols/{eventId}/enable-all` with `{ "symbols": ["BTC-USD", "ETH-USD"] }`

### Workflow: Strategies
1. Create the strategy → `POST /visual-strategies`
2. Compile the strategy → `POST /visual-strategies/{id}/compile`
3. **Ask the user** which symbols to activate for
4. **Activate symbols** → `POST /strategy-symbols/{strategyId}/enable-all` with `{ "symbols": ["BTC-USD", "ETH-USD"] }`

### Checking Active Symbols
- Event symbols: `GET /custom-event-symbols/event/{eventId}`
- Strategy symbols: `GET /strategy-symbols/strategy/{strategyId}`
- All activations: `GET /custom-event-symbols` and `GET /strategy-symbols` (query: `?activeOnly=true`)

### Deactivating Symbols
- Event: `POST /custom-event-symbols/{eventId}/disable-all` with `{ "symbols": [...] }`
- Strategy: `POST /strategy-symbols/{strategyId}/disable-all` with `{ "symbols": [...] }`

## Response Formatting

When presenting data to users:

**Market overview:** Show price, % change, key S/R levels, and any recent events.

**Signals:** Show symbol, direction, entry, stop loss, confidence score, strategy name.

**S/R levels:** Sort by score (strongest first), show level and touch count.

**Backtests:** Show trade count, win rate, total return, Sharpe ratio, best/worst trades.

## Available Indicators

EMA (multiple periods), SMA, RSI, MACD, Bollinger Bands, DSS (Double Smoothed Stochastic),
Stochastic RSI, ATR, ADX, OBV, Volume Profile, Ichimoku Cloud, Fibonacci Retracement,
Support/Resistance, Trendlines, Candlestick Patterns, SMC (Order Blocks, FVGs, BOS/ChoCH).

## Academy

DWLF Academy is a CDN-hosted collection of educational content (15 tracks, 60+ lessons) covering indicators, events, strategies, charting, and more. No auth required.

Use academy tools to read lesson content and understand DWLF concepts:
- `dwlf_list_academy_tracks` — browse all tracks and lessons
- `dwlf_search_academy` — search by keyword
- `dwlf_get_academy_lesson` — read a specific lesson (markdown)

When a user asks "how does X work in DWLF?" or "what is DSS?", check the academy first — it likely has a lesson explaining it.

## Detailed Reference

- **API endpoints** (params, response shapes): read `references/api-endpoints.md`
- **Strategy builder** (node types, edge wiring, examples): read `references/strategy-builder.md`
