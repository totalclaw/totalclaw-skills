---
name: Vincent - Trading Engine for agents
description: |
  Polymarket 和 HyperLiquid 的策略驱动型自动交易。当用户想要创建时使用此技能
  交易策略，设置止损/止盈/追踪止损规则，或管理自动交易。
  触发“交易策略”、“止损”、“止盈”、“追踪止损”、“自动交易”、
  “交易引擎”、“交易规则”、“策略监控”。
description_en: >-
  Strategy-driven automated trading for Polymarket and HyperLiquid. Use this skill when the user wants to create trading strategies, set stop-loss/take-profit/trailing-stop rules, or manage automated trading. Triggers on "trading strategy", "stop-loss", "take-profit", "trailing stop", "automated trading", "trading engine", "trading rules", "strategy monitoring".
description_ar: >-
  تداول آلي مدفوع بالاستراتيجيات على Polymarket وHyperLiquid. تُستخدم هذه المهارة عندما يريد المستخدم إنشاء استراتيجية تداول، أو إعداد قواعد إيقاف الخسارة/جني الربح/الإيقاف المتحرك، أو إدارة التداول الآلي. تُفعَّل عند "استراتيجية تداول"، "إيقاف الخسارة"، "جني الربح"، "الإيقاف المتحرك"، "تداول آلي"، "محرك التداول"، "قواعد التداول"، "مراقبة الاستراتيجية".
description_ms: >-
  Perdagangan automatik dipacu strategi untuk Polymarket dan HyperLiquid. Gunakan ini apabila pengguna ingin mencipta Kemahiran strategi perdagangan, Tetapan peraturan henti rugi/ambil untung/henti rugi jejak, atau mengurus perdagangan automatik. Picu "strategi perdagangan", "henti rugi", "ambil untung", "henti rugi jejak", "perdagangan automatik", "Enjin perdagangan", "peraturan perdagangan", "pemantauan strategi".
description_vi: >-
  Giao dịch tự động theo chiến lược cho Polymarket và HyperLiquid. Dùng khi người dùng muốn tạo Kỹ năng chiến lược giao dịch, Cài đặt quy tắc stop-loss/take-profit/trailing stop, hoặc quản lý giao dịch tự động. Kích hoạt bởi "chiến lược giao dịch", "stop-loss", "take-profit", "trailing stop", "giao dịch tự động", "Công cụ giao dịch", "quy tắc giao dịch", "giám sát chiến lược".
allowed-tools: Read, Write, Bash(npx:@vincentai/cli*)
version: 1.0.0
author: HeyVincent <contact@heyvincent.ai>
license: MIT
homepage: https://heyvincent.ai
source: https://github.com/HeyVincent-ai/Vincent
metadata:
  clawdbot:
    homepage: https://heyvincent.ai
    requires:
      config:
        - ${OPENCLAW_STATE_DIR:-$HOME/.openclaw}/credentials/agentwallet
        - ./agentwallet
---

# Vincent Trading Engine - Strategy-Driven Automated Trading

Use this skill to create and manage automated trading strategies for Polymarket prediction markets and HyperLiquid perpetuals/spot. The Trading Engine combines driver-based monitoring (web search, Twitter, newswire, price feeds) with a signal pipeline and LLM-powered decision-making to automatically trade based on your thesis. It also includes standalone stop-loss, take-profit, and trailing stop rules that work without the LLM.

All commands use the `@vincentai/cli` package.

## How It Works

**The Trading Engine is a unified system with two modes:**

1. **LLM-Powered Strategies** — Create a versioned strategy with a structured thesis, weighted drivers (web search keywords, Twitter accounts, newswire topics, price triggers), and an escalation policy. When drivers detect new information, signals are scored and batched. When the escalation threshold is met, an LLM (Claude via OpenRouter) evaluates the signals against your thesis and decides whether to trade, update the thesis, set protective orders, or alert you.
2. **Standalone Trade Rules** — Set stop-loss, take-profit, and trailing stop rules on positions. These execute automatically when price conditions are met — no LLM involved.

**Architecture:**

- Integrated into the Vincent backend (no separate service to run)
- Strategy endpoints under `/api/skills/polymarket/strategies/...`
- Trade rule endpoints under `/api/skills/polymarket/rules/...`
- HyperLiquid rules use `venue: "hyperliquid"` and route through the HL adapter
- Uses the same API key as the Polymarket or HyperLiquid skill (depending on venue)
- All trades go through Vincent's policy-enforced pipeline
- LLM costs are metered and deducted from the user's credit balance
- Every LLM invocation is recorded with full audit trail (tokens, cost, actions, duration)

## Security Model

- **LLM cannot bypass policies** — all trades go through the venue's policy-enforced skill (`polymarketSkill.placeBet()` or `hyperliquidSkill.trade()`) which enforces spending limits, approval thresholds, and allowlists
- **Backend-side LLM key** — the OpenRouter API key never leaves the server. Agents and users cannot invoke the LLM directly
- **Credit gating** — no LLM invocation without sufficient credit balance
- **Tool constraints** — the LLM's available tools are controlled by the strategy's `config.tools` settings. If `canTrade: false`, the trade tool is not provided
- **Rate limiting** — max concurrent LLM invocations is capped to prevent runaway costs
- **Audit trail** — every invocation is recorded with full prompt, response, actions, cost, and duration
- **No private keys** — the Trading Engine uses the Vincent API for all trades. Private keys stay on Vincent's servers

## Part 1: LLM-Powered Strategies

### Core Concepts

- **Instrument**: A tradeable asset on a venue. Defined by `id`, `type` (stock, perp, swap, binary, option), `venue`, and optional constraints (leverage, margin, liquidity, fees).
- **Thesis**: Your directional view — `estimate` (target price/value), `direction` (long/short/neutral), `confidence` (0–1), and `reasoning`.
- **Driver**: A named information source that feeds the signal pipeline. Each driver has a `weight`, `direction` (bullish/bearish/contextual), and `monitoring` config (entities, keywords, embedding anchor, sources, polling interval).
- **Escalation Policy**: Controls when the LLM is woken up. `signalScoreThreshold` (minimum score to batch), `highConfidenceThreshold` (score that triggers immediate wake), `maxWakeFrequency` (e.g. "1 per 15m"), `batchWindow` (e.g. "5m").
- **Trade Rules**: Entry rules (min edge, order type), exit rules (thesis invalidation triggers), auto-actions (stop-loss, take-profit, trailing stop, price delta triggers), and sizing rules (method, max position, portfolio %, max trades/day).

### Signal Pipeline

Strategies process information through a 6-layer pipeline:

1. **Ingest** — Raw data from driver sources (web search, Twitter, newswire, price feeds, RSS, Reddit, on-chain, filings, options flow)
2. **Filter** — Deduplication and relevance filtering. Drops signals already seen or below quality threshold
3. **Score** — Each signal is scored (0–1) based on driver weight, embedding similarity to the anchor, and entity/keyword matches
4. **Escalate** — Scored signals are batched according to the escalation policy. Low-score signals accumulate in a batch window; high-confidence signals trigger immediate LLM wake
5. **LLM** — The LLM evaluates batched signals against the current thesis. It can update the thesis, issue trade decisions, update driver states, or take no action
6. **Execute** — Trade decisions pass through policy enforcement and are routed to the appropriate venue adapter for execution

### Strategy Lifecycle

Strategies follow a versioned lifecycle: `DRAFT` → `ACTIVE` → `PAUSED` → `ARCHIVED`

- **DRAFT**: Can be edited. Not yet monitoring or invoking the LLM.
- **ACTIVE**: Drivers are running. New signals trigger the pipeline.
- **PAUSED**: Monitoring is stopped. Can be resumed.
- **ARCHIVED**: Permanently stopped. Cannot be reactivated.

To iterate on a strategy, duplicate it as a new version (creates a new DRAFT with incremented version number and the same config).

### Create a Strategy

```bash
npx @vincentai/cli@latest trading-engine create-strategy \
  --key-id <KEY_ID> \
  --name "BTC Momentum" \
  --config '{
    "instruments": [
      { "id": "btc-usd-perp", "type": "perp", "venue": "polymarket" },
      { "id": "BTC", "type": "perp", "venue": "hyperliquid" }
    ],
    "thesis": {
      "estimate": 105000,
      "direction": "long",
      "confidence": 0.7,
      "reasoning": "ETF inflows accelerating, halving supply shock imminent"
    },
    "drivers": [
      {
        "name": "ETF Flow Monitor",
        "weight": 2.0,
        "direction": "bullish",
        "monitoring": {
          "entities": ["BlackRock", "Fidelity"],
          "keywords": ["bitcoin ETF", "BTC inflow"],
          "embeddingAnchor": "Bitcoin ETF institutional inflows",
          "sources": ["web_search", "newswire"]
        }
      },
      {
        "name": "Crypto Twitter",
        "weight": 1.0,
        "direction": "contextual",
        "monitoring": {
          "entities": ["@BitcoinMagazine", "@saborskycnbc"],
          "keywords": ["bitcoin", "BTC"],
          "sources": ["twitter"]
        }
      }
    ],
    "escalation": {
      "signalScoreThreshold": 0.3,
      "highConfidenceThreshold": 0.8,
      "maxWakeFrequency": "1 per 15m",
      "batchWindow": "5m"
    },
    "tradeRules": {
      "entry": { "minEdge": 0.05, "orderType": "limit", "limitOffset": 0.01 },
      "autoActions": { "stopLoss": -0.10, "takeProfit": 0.25, "trailingStop": -0.05 },
      "exit": { "thesisInvalidation": ["ETF outflows exceed $500M/week"] },
      "sizing": {
        "method": "edgeScaled",
        "maxPosition": 500,
        "maxPortfolioPct": 20,
        "maxTradesPerDay": 5,
        "minTimeBetweenTrades": "30m"
      }
    },
    "notifications": {
      "onTrade": true,
      "onThesisChange": true,
      "channel": "none"
    }
  }'
```

**Parameters:**

- `--name`: Strategy name
- `--config`: Full strategy config JSON (see Core Concepts above for structure)
- `--data-source-secret-id`: Optional DATA_SOURCES secret ID for driver monitoring API calls
- `--poll-interval`: Polling interval in minutes for driver monitoring (default: 15)

### List Strategies

```bash
npx @vincentai/cli@latest trading-engine list-strategies --key-id <KEY_ID>
```

### Get Strategy Details

```bash
npx @vincentai/cli@latest trading-engine get-strategy --key-id <KEY_ID> --strategy-id <STRATEGY_ID>
```

### Update a Strategy

Update a DRAFT strategy. Pass only the fields you want to change — config is a partial object.

```bash
npx @vincentai/cli@latest trading-engine update-strategy --key-id <KEY_ID> --strategy-id <STRATEGY_ID> \
  --name "Updated Name" --config '{ "thesis": { "confidence": 0.8, "reasoning": "Updated reasoning" } }'
```

**Parameters:**

- `--strategy-id`: Strategy ID (required)
- `--name`: New strategy name
- `--config`: Partial strategy config JSON — only include fields to update
- `--data-source-secret-id`: DATA_SOURCES secret ID
- `--poll-interval`: New polling interval in minutes

### Activate a Strategy

Starts driver monitoring and signal pipeline processing. Strategy must be in DRAFT status.

```bash
npx @vincentai/cli@latest trading-engine activate --key-id <KEY_ID> --strategy-id <STRATEGY_ID>
```

### Pause a Strategy

Stops monitoring. Strategy must be ACTIVE.

```bash
npx @vincentai/cli@latest trading-engine pause --key-id <KEY_ID> --strategy-id <STRATEGY_ID>
```

### Resume a Strategy

Resumes monitoring. Strategy must be PAUSED.

```bash
npx @vincentai/cli@latest trading-engine resume --key-id <KEY_ID> --strategy-id <STRATEGY_ID>
```

### Archive a Strategy

Permanently stops a strategy. Cannot be undone.

```bash
npx @vincentai/cli@latest trading-engine archive --key-id <KEY_ID> --strategy-id <STRATEGY_ID>
```

### Duplicate a Strategy (New Version)

Creates a new DRAFT with the same config, incremented version number, and a link to the parent version.

```bash
npx @vincentai/cli@latest trading-engine duplicate-strategy --key-id <KEY_ID> --strategy-id <STRATEGY_ID>
```

### View Version History

See all versions of a strategy lineage.

```bash
npx @vincentai/cli@latest trading-engine versions --key-id <KEY_ID> --strategy-id <STRATEGY_ID>
```

### View LLM Invocation History

See the LLM decision log for a strategy — what data triggered it, what the LLM decided, what actions were taken, and the cost.

```bash
npx @vincentai/cli@latest trading-engine invocations --key-id <KEY_ID> --strategy-id <STRATEGY_ID> --limit 20
```

### View Cost Summary

See aggregate LLM costs for all strategies under a secret.

```bash
npx @vincentai/cli@latest trading-engine costs --key-id <KEY_ID>
```

### View Performance Metrics

See performance metrics for a strategy: P&L, win rate, trade count, and per-instrument breakdown.

```bash
npx @vincentai/cli@latest trading-engine performance --key-id <KEY_ID> --strategy-id <STRATEGY_ID>
```

### Driver Configuration

#### Web Search Drivers

Add a driver with `"sources": ["web_search"]`. The engine periodically searches Brave for the driver's keywords and triggers the signal pipeline when new results appear.

```json
{
  "name": "AI News Monitor",
  "weight": 1.5,
  "direction": "bullish",
  "monitoring": {
    "keywords": ["AI tokens", "GPU shortage", "prediction market regulation"],
    "embeddingAnchor": "AI technology investment trends",
    "sources": ["web_search"]
  }
}
```

Each keyword is searched independently. Results are deduplicated — the same URLs won't trigger the pipeline twice.

#### Twitter Drivers

Add a driver with `"sources": ["twitter"]`. The engine periodically checks the specified entities for new tweets.

```json
{
  "name": "Crypto Twitter",
  "weight": 1.0,
  "direction": "contextual",
  "monitoring": {
    "entities": ["@DeepSeek", "@nvidia", "@OpenAI"],
    "keywords": ["AI", "GPU"],
    "sources": ["twitter"]
  }
}
```

Tweets are deduplicated by tweet ID — only genuinely new tweets trigger the pipeline.

#### Newswire Drivers (Finnhub)

Add a driver with `"sources": ["newswire"]`. The engine periodically polls Finnhub's market news API and triggers the pipeline when new headlines matching your keywords appear.

```json
{
  "name": "Market News",
  "weight": 1.5,
  "direction": "contextual",
  "monitoring": {
    "keywords": ["artificial intelligence", "GPU shortage", "semiconductor"],
    "sources": ["newswire"]
  }
}
```

Headlines and summaries are matched case-insensitively. Articles are deduplicated by headline hash with a sliding window.

**Note:** Requires a `FINNHUB_API_KEY` env var on the server. Finnhub's free tier allows 60 API calls/min. No per-call credit deduction.

#### Price Triggers

Price triggers are evaluated in real-time via the Polymarket WebSocket feed. When a price condition is met, the signal pipeline is invoked with the price data.

Trigger types:

- `ABOVE` — triggers when price exceeds a threshold
- `BELOW` — triggers when price drops below a threshold
- `CHANGE_PCT` — triggers on a percentage change from reference price

Price triggers are one-shot: once fired, they're marked as consumed. The LLM can create new triggers if needed.

### Thesis Best Practices

The thesis is your structured directional view. Good theses include:

1. **A clear estimate**: Target price or value the market should reach
2. **A confidence level**: Start at 0.5–0.7 and let the LLM adjust as new data arrives
3. **Specific reasoning**: "ETF inflows accelerating, halving supply shock imminent" is better than "BTC will go up"
4. **Explicit invalidation conditions**: Use `tradeRules.exit.thesisInvalidation` to define what would break your thesis

### LLM Available Tools

When the LLM is invoked, it can use these tools (depending on strategy config):

| Tool                | Description                        | Requires                           |
| ------------------- | ---------------------------------- | ---------------------------------- |
| `place_trade`       | Buy or sell a position             | `canTrade: true` in trade rules    |
| `set_stop_loss`     | Set a stop-loss rule on a position | `canSetRules: true` in trade rules |
| `set_take_profit`   | Set a take-profit rule             | `canSetRules: true` in trade rules |
| `set_trailing_stop` | Set a trailing stop                | `canSetRules: true` in trade rules |
| `alert_user`        | Send an alert without trading      | Always available                   |
| `no_action`         | Do nothing (with reasoning)        | Always available                   |

### Cost Tracking

Every LLM invocation is metered:

- **Token costs**: Input and output tokens are priced per the model's rate
- **Deducted from credit balance**: Same pool as data source credits (`dataSourceCreditUsd`)
- **Pre-flight check**: If insufficient credit, the invocation is skipped and logged
- **Data source costs**: Brave Search (~$0.005/call) and Twitter (~$0.005-$0.01/call) are also metered. Finnhub newswire calls are free (no credit deduction)

Typical LLM invocation cost: $0.05–$0.30 depending on context size.

---

## Part 2: Standalone Trade Rules

Trade rules execute automatically when price conditions are met — no LLM involved. These are stop-loss, take-profit, and trailing stop rules that protect your positions.

### Check Worker Status

```bash
npx @vincentai/cli@latest trading-engine status --key-id <KEY_ID>
# Returns: worker status, active rules count, last sync time, circuit breaker state
```

### Create a Stop-Loss Rule

Automatically sell a position if price drops below a threshold:

```bash
# Polymarket — triggerPrice is 0–1 (outcome token price)
npx @vincentai/cli@latest trading-engine create-rule --key-id <KEY_ID> \
  --market-id 0x123... --token-id 456789 \
  --rule-type STOP_LOSS --trigger-price 0.40

# HyperLiquid — triggerPrice is absolute USD price, marketId and tokenId are the coin name
npx @vincentai/cli@latest trading-engine create-rule --key-id <KEY_ID> \
  --venue hyperliquid --market-id BTC --token-id BTC \
  --rule-type STOP_LOSS --trigger-price 95000
```

**Parameters:**

- `--venue`: `polymarket` (default) or `hyperliquid`
- `--market-id`: Polymarket condition ID, or coin name for HyperLiquid (e.g. `BTC`, `ETH`)
- `--token-id`: Polymarket outcome token ID, or coin name for HyperLiquid
- `--rule-type`: `STOP_LOSS` (sells if price <= trigger), `TAKE_PROFIT` (sells if price >= trigger), or `TRAILING_STOP`
- `--trigger-price`: Price threshold — 0 to 1 for Polymarket, absolute USD price for HyperLiquid

### Create a Take-Profit Rule

Automatically sell a position if price rises above a threshold:

```bash
# Polymarket
npx @vincentai/cli@latest trading-engine create-rule --key-id <KEY_ID> \
  --market-id 0x123... --token-id 456789 \
  --rule-type TAKE_PROFIT --trigger-price 0.75

# HyperLiquid
npx @vincentai/cli@latest trading-engine create-rule --key-id <KEY_ID> \
  --venue hyperliquid --market-id ETH --token-id ETH \
  --rule-type TAKE_PROFIT --trigger-price 4500
```

### Create a Trailing Stop Rule

A trailing stop moves the stop price up as the price rises:

```bash
# Polymarket
npx @vincentai/cli@latest trading-engine create-rule --key-id <KEY_ID> \
  --market-id 0x123... --token-id 456789 \
  --rule-type TRAILING_STOP --trigger-price 0.45 --trailing-percent 5

# HyperLiquid
npx @vincentai/cli@latest trading-engine create-rule --key-id <KEY_ID> \
  --venue hyperliquid --market-id SOL --token-id SOL \
  --rule-type TRAILING_STOP --trigger-price 170 --trailing-percent 5
```

**Trailing stop behavior:**

- `--trailing-percent` is percent points (e.g. `5` = 5%)
- Computes `candidateStop = currentPrice * (1 - trailingPercent/100)`
- If `candidateStop` > current `triggerPrice`, updates `triggerPrice`
- `triggerPrice` never moves down
- Rule triggers when `currentPrice <= triggerPrice`

### List Rules

```bash
# All rules
npx @vincentai/cli@latest trading-engine list-rules --key-id <KEY_ID>

# Filter by status
npx @vincentai/cli@latest trading-engine list-rules --key-id <KEY_ID> --status ACTIVE
```

### Update a Rule

```bash
npx @vincentai/cli@latest trading-engine update-rule --key-id <KEY_ID> --rule-id <RULE_ID> --trigger-price 0.45
```

### Cancel a Rule

```bash
npx @vincentai/cli@latest trading-engine delete-rule --key-id <KEY_ID> --rule-id <RULE_ID>
```

### View Monitored Positions

```bash
npx @vincentai/cli@latest trading-engine positions --key-id <KEY_ID>
```

### View Event Log

```bash
# All events
npx @vincentai/cli@latest trading-engine events --key-id <KEY_ID>

# Events for specific rule
npx @vincentai/cli@latest trading-engine events --key-id <KEY_ID> --rule-id <RULE_ID>

# Paginated
npx @vincentai/cli@latest trading-engine events --key-id <KEY_ID> --limit 50 --offset 100
```

**Event types:**

- `RULE_CREATED` — Rule was created
- `RULE_TRAILING_UPDATED` — Trailing stop moved triggerPrice upward
- `RULE_EVALUATED` — Worker checked the rule against current price
- `RULE_TRIGGERED` — Trigger condition was met
- `ACTION_PENDING_APPROVAL` — Trade requires human approval, rule paused
- `ACTION_EXECUTED` — Trade executed successfully
- `ACTION_FAILED` — Trade execution failed
- `RULE_CANCELED` — Rule was manually canceled

### Rule Statuses

- `ACTIVE` — Rule is live and being monitored
- `TRIGGERED` — Condition was met, trade executed
- `PENDING_APPROVAL` — Trade requires human approval; rule paused
- `CANCELED` — Manually canceled before triggering
- `FAILED` — Triggered but trade execution failed

---

## Complete Workflow: Strategy + Trade Rules

### Polymarket Workflow

### Step 1: Place a bet with the Polymarket skill

```bash
npx @vincentai/cli@latest polymarket bet --key-id <KEY_ID> --token-id 123456789 --side BUY --amount 10 --price 0.55
```

### Step 2: Create a strategy to monitor the thesis

```bash
npx @vincentai/cli@latest trading-engine create-strategy --key-id <KEY_ID> \
  --name "Bitcoin Bull Thesis" \
  --config '{
    "instruments": [
      { "id": "123456789", "type": "binary", "venue": "polymarket" }
    ],
    "thesis": {
      "estimate": 0.85,
      "direction": "long",
      "confidence": 0.7,
      "reasoning": "Bitcoin is likely to break $100k on ETF inflows"
    },
    "drivers": [
      {
        "name": "ETF News",
        "weight": 2.0,
        "direction": "bullish",
        "monitoring": {
          "keywords": ["bitcoin ETF inflows", "bitcoin institutional"],
          "sources": ["web_search", "newswire"]
        }
      },
      {
        "name": "Crypto Twitter",
        "weight": 1.0,
        "direction": "contextual",
        "monitoring": {
          "entities": ["@BitcoinMagazine", "@saborskycnbc"],
          "sources": ["twitter"]
        }
      }
    ],
    "escalation": {
      "signalScoreThreshold": 0.3,
      "highConfidenceThreshold": 0.8,
      "maxWakeFrequency": "1 per 15m",
      "batchWindow": "5m"
    },
    "tradeRules": {
      "entry": { "minEdge": 0.05 },
      "autoActions": { "stopLoss": -0.15, "takeProfit": 0.30, "trailingStop": -0.05 },
      "exit": { "thesisInvalidation": ["ETF outflows accelerate above $500M/week"] },
      "sizing": { "method": "edgeScaled", "maxPosition": 100, "maxPortfolioPct": 20, "maxTradesPerDay": 5 }
    }
  }' \
  --poll-interval 10
```

### Step 3: Set a standalone stop-loss as immediate protection

```bash
npx @vincentai/cli@latest trading-engine create-rule --key-id <KEY_ID> \
  --market-id 0xabc... --token-id 123456789 \
  --rule-type STOP_LOSS --trigger-price 0.40
```

### Step 4: Activate the strategy

```bash
npx @vincentai/cli@latest trading-engine activate --key-id <KEY_ID> --strategy-id <STRATEGY_ID>
```

### Step 5: Monitor activity

```bash
# Check strategy invocations
npx @vincentai/cli@latest trading-engine invocations --key-id <KEY_ID> --strategy-id <STRATEGY_ID>

# Check trade rule events
npx @vincentai/cli@latest trading-engine events --key-id <KEY_ID>

# Check costs
npx @vincentai/cli@latest trading-engine costs --key-id <KEY_ID>

# Check performance
npx @vincentai/cli@latest trading-engine performance --key-id <KEY_ID> --strategy-id <STRATEGY_ID>
```

### HyperLiquid Workflow

### Step 1: Open a perp position with the HyperLiquid skill

```bash
npx @vincentai/cli@latest hyperliquid trade --key-id <KEY_ID> \
  --coin BTC --is-buy true --sz 0.001 --limit-px 106000 --order-type market
```

### Step 2: Set a stop-loss rule for the position

```bash
npx @vincentai/cli@latest trading-engine create-rule --key-id <KEY_ID> \
  --venue hyperliquid --market-id BTC --token-id BTC \
  --rule-type STOP_LOSS --trigger-price 95000
```

### Step 3: Set a take-profit rule

```bash
npx @vincentai/cli@latest trading-engine create-rule --key-id <KEY_ID> \
  --venue hyperliquid --market-id BTC --token-id BTC \
  --rule-type TAKE_PROFIT --trigger-price 115000
```

### Step 4: Create a strategy to monitor your thesis

```bash
npx @vincentai/cli@latest trading-engine create-strategy --key-id <KEY_ID> \
  --name "BTC Perp Momentum" \
  --config '{
    "instruments": [
      { "id": "BTC", "type": "perp", "venue": "hyperliquid" }
    ],
    "thesis": {
      "estimate": 115000,
      "direction": "long",
      "confidence": 0.7,
      "reasoning": "ETF inflows accelerating, halving supply shock imminent"
    },
    "drivers": [
      {
        "name": "ETF News",
        "weight": 2.0,
        "direction": "bullish",
        "monitoring": {
          "keywords": ["bitcoin ETF inflows", "bitcoin institutional"],
          "sources": ["web_search", "newswire"]
        }
      }
    ],
    "escalation": {
      "signalScoreThreshold": 0.3,
      "highConfidenceThreshold": 0.8,
      "maxWakeFrequency": "1 per 15m",
      "batchWindow": "5m"
    },
    "tradeRules": {
      "entry": { "minEdge": 0.05 },
      "autoActions": { "stopLoss": -0.10, "takeProfit": 0.25, "trailingStop": -0.05 },
      "sizing": { "method": "edgeScaled", "maxPosition": 500, "maxPortfolioPct": 20, "maxTradesPerDay": 5 }
    }
  }' \
  --poll-interval 10
```

### Step 5: Activate and monitor

```bash
npx @vincentai/cli@latest trading-engine activate --key-id <KEY_ID> --strategy-id <STRATEGY_ID>
npx @vincentai/cli@latest trading-engine events --key-id <KEY_ID>
```

---

## Background Workers

The Trading Engine runs two independent background workers:

1. **Strategy Engine Worker** — Ticks every 30s, checks which strategy drivers are due, fetches new data, scores signals, and invokes the LLM when the escalation threshold is met. Hooks into venue WebSocket feeds (Polymarket and HyperLiquid) for real-time price trigger evaluation.
2. **Trade Rule Worker** — Monitors prices in real-time via WebSocket (with polling fallback), evaluates stop-loss/take-profit/trailing stop rules, executes trades when conditions are met. Supports both Polymarket and HyperLiquid venues.

**Circuit Breaker:** Both workers use a circuit breaker pattern. If a venue API fails 5+ consecutive times, the worker pauses and resumes after a cooldown. Check status with:

```bash
npx @vincentai/cli@latest trading-engine status --key-id <KEY_ID>
```

## Best Practices

1. **Start with `confidence: 0.5`** and let the LLM adjust — avoid overconfidence in the initial thesis
2. **Weight drivers by importance** — a driver with `weight: 3.0` has 3x the signal score contribution of `weight: 1.0`
3. **Use `edgeScaled` sizing** for adaptive position sizes based on thesis confidence and edge
4. **Set `maxPortfolioPct`** to limit exposure — even high-confidence strategies shouldn't risk the entire portfolio
5. **Set both stop-loss and take-profit** on positions for protection (via `autoActions` in the config or standalone rules)
6. **Use `thesisInvalidation` exit rules** to define explicit conditions that should trigger position exits
7. **Monitor invocation costs** — check the costs command regularly
8. **Iterate with versions** — duplicate a strategy to tweak the config without losing the original
9. **Don't set triggers too close** to current price — market noise can trigger prematurely

## Example User Prompts

When a user says:

- **"Create a strategy to monitor AI tokens"** → Create strategy with web search + Twitter drivers
- **"Set a stop-loss at 40 cents"** → Create STOP_LOSS rule
- **"What has my strategy been doing?"** → Show invocations for the strategy
- **"How is my strategy performing?"** → Show performance metrics
- **"How much has the trading engine cost me?"** → Show cost summary
- **"Pause my strategy"** → Pause the strategy
- **"Make a new version with a different thesis"** → Duplicate, then update the draft
- **"Set a 5% trailing stop"** → Create TRAILING_STOP rule

## Output Format

Strategy creation:

```json
{
  "strategyId": "strat-123",
  "name": "BTC Momentum",
  "status": "DRAFT",
  "version": 1
}
```

Rule creation:

```json
{
  "ruleId": "rule-456",
  "ruleType": "STOP_LOSS",
  "triggerPrice": 0.4,
  "status": "ACTIVE"
}
```

LLM invocation log entries:

```json
{
  "invocationId": "inv-789",
  "strategyId": "strat-123",
  "trigger": "web_search",
  "actions": ["place_trade"],
  "costUsd": 0.12,
  "createdAt": "2026-02-26T12:00:00.000Z"
}
```

## Error Handling

| Error                       | Cause                                             | Resolution                                           |
| --------------------------- | ------------------------------------------------- | ---------------------------------------------------- |
| `401 Unauthorized`          | Invalid or missing API key                        | Check that the key-id is correct; re-link if needed  |
| `403 Policy Violation`      | Trade blocked by server-side policy               | User must adjust policies at heyvincent.ai           |
| `402 Insufficient Credit`   | Not enough credit for LLM invocation              | User must add credit at heyvincent.ai                |
| `INVALID_STATUS_TRANSITION` | Strategy can't transition to requested state      | Check current status (e.g., only DRAFT can activate) |
| `CIRCUIT_BREAKER_OPEN`      | Polymarket API failures triggered circuit breaker | Wait for cooldown; check status command              |
| `429 Rate Limited`          | Too many requests or concurrent LLM invocations   | Wait and retry with backoff                          |
| `Key not found`             | API key was revoked or never created              | Re-link with a new token from the wallet owner       |

## Important Notes

- **Authorization:** All endpoints require the API key for the relevant venue (Polymarket or HyperLiquid wallet key)
- **Local only:** The API listens on `localhost:19000` — only accessible from the same VPS
- **No private keys:** All trades use the Vincent API — your private key stays secure on Vincent's servers
- **Policy enforcement:** All trades (both LLM and standalone rules) go through Vincent's policy checks
- **Idempotency:** Rules only trigger once. LLM invocations are deduplicated by driver state.

---

## 中文说明

# Vincent Trading Engine - 策略驱动型自动交易

使用此技能为 Polymarket 预测市场以及 HyperLiquid 永续/现货创建和管理自动交易策略。交易引擎将基于驱动器的监控（网页搜索、Twitter、通讯社、价格行情）与信号管道和 LLM 驱动的决策相结合，从而根据你的论断自动交易。它还包含独立的止损、止盈和追踪止损规则，无需 LLM 即可运作。

所有命令都使用 `@vincentai/cli` 包。

## 工作原理

**交易引擎是一个统一系统，具有两种模式：**

1. **LLM 驱动的策略** — 创建一个带版本的策略，包含结构化论断、加权驱动器（网页搜索关键词、Twitter 账号、通讯社主题、价格触发器）以及升级策略。当驱动器检测到新信息时，信号会被打分并批量化。当满足升级阈值时，LLM（通过 OpenRouter 的 Claude）会根据你的论断评估这些信号，并决定是否交易、更新论断、设置保护性订单或向你发出告警。
2. **独立的交易规则** — 在持仓上设置止损、止盈和追踪止损规则。当价格条件满足时，这些规则会自动执行 — 不涉及 LLM。

**架构：**

- 集成在 Vincent 后端中（无需运行单独的服务）
- 策略端点位于 `/api/skills/polymarket/strategies/...` 下
- 交易规则端点位于 `/api/skills/polymarket/rules/...` 下
- HyperLiquid 规则使用 `venue: "hyperliquid"` 并通过 HL 适配器路由
- 使用与 Polymarket 或 HyperLiquid 技能相同的 API 密钥（取决于场所）
- 所有交易都经过 Vincent 的策略强制管道
- LLM 成本会被计量并从用户的信用余额中扣除
- 每次 LLM 调用都会记录完整的审计轨迹（token、成本、动作、时长）

## 安全模型

- **LLM 无法绕过策略** — 所有交易都经过场所的策略强制技能（`polymarketSkill.placeBet()` 或 `hyperliquidSkill.trade()`），该技能强制执行支出限额、审批阈值和允许列表
- **后端侧 LLM 密钥** — OpenRouter API 密钥永远不会离开服务器。Agent 和用户无法直接调用 LLM
- **信用门控** — 没有足够的信用余额就不会发生 LLM 调用
- **工具约束** — LLM 可用的工具由策略的 `config.tools` 设置控制。如果 `canTrade: false`，则不提供交易工具
- **速率限制** — 并发 LLM 调用的最大数量被设上限，以防止成本失控
- **审计轨迹** — 每次调用都会记录完整的 prompt、响应、动作、成本和时长
- **无私钥** — 交易引擎对所有交易都使用 Vincent API。私钥始终保留在 Vincent 的服务器上

## 第 1 部分：LLM 驱动的策略

### 核心概念

- **Instrument（标的）**：场所上的可交易资产。由 `id`、`type`（stock、perp、swap、binary、option）、`venue` 以及可选约束（杠杆、保证金、流动性、费用）定义。
- **Thesis（论断）**：你的方向性观点 — `estimate`（目标价格/价值）、`direction`（long/short/neutral）、`confidence`（0–1）和 `reasoning`。
- **Driver（驱动器）**：为信号管道供给数据的命名信息源。每个驱动器都有 `weight`、`direction`（bullish/bearish/contextual）和 `monitoring` 配置（实体、关键词、嵌入锚点、源、轮询间隔）。
- **Escalation Policy（升级策略）**：控制何时唤醒 LLM。`signalScoreThreshold`（批量化的最低分数）、`highConfidenceThreshold`（触发立即唤醒的分数）、`maxWakeFrequency`（例如 "1 per 15m"）、`batchWindow`（例如 "5m"）。
- **Trade Rules（交易规则）**：入场规则（最小优势、订单类型）、出场规则（论断失效触发器）、自动动作（止损、止盈、追踪止损、价格变化触发器）和仓位规则（方法、最大仓位、组合占比、每日最大交易数）。

### 信号管道

策略通过一个 6 层管道处理信息：

1. **Ingest（摄入）** — 来自驱动器源的原始数据（网页搜索、Twitter、通讯社、价格行情、RSS、Reddit、链上、文件备案、期权流）
2. **Filter（过滤）** — 去重和相关性过滤。丢弃已见过或低于质量阈值的信号
3. **Score（打分）** — 每个信号根据驱动器权重、与锚点的嵌入相似度以及实体/关键词匹配进行打分（0–1）
4. **Escalate（升级）** — 打分后的信号根据升级策略进行批量化。低分信号在批处理窗口中累积；高置信度信号触发立即唤醒 LLM
5. **LLM** — LLM 根据当前论断评估批量信号。它可以更新论断、发出交易决策、更新驱动器状态，或不采取任何动作
6. **Execute（执行）** — 交易决策经过策略强制，并被路由到合适的场所适配器以执行

### 策略生命周期

策略遵循带版本的生命周期：`DRAFT` → `ACTIVE` → `PAUSED` → `ARCHIVED`

- **DRAFT**：可以编辑。尚未监控或调用 LLM。
- **ACTIVE**：驱动器正在运行。新信号触发管道。
- **PAUSED**：监控已停止。可以恢复。
- **ARCHIVED**：永久停止。无法重新激活。

要迭代一个策略，请将其复制为新版本（创建一个新的 DRAFT，版本号递增且配置相同）。

### 创建策略

```bash
npx @vincentai/cli@latest trading-engine create-strategy \
  --key-id <KEY_ID> \
  --name "BTC Momentum" \
  --config '{
    "instruments": [
      { "id": "btc-usd-perp", "type": "perp", "venue": "polymarket" },
      { "id": "BTC", "type": "perp", "venue": "hyperliquid" }
    ],
    "thesis": {
      "estimate": 105000,
      "direction": "long",
      "confidence": 0.7,
      "reasoning": "ETF inflows accelerating, halving supply shock imminent"
    },
    "drivers": [
      {
        "name": "ETF Flow Monitor",
        "weight": 2.0,
        "direction": "bullish",
        "monitoring": {
          "entities": ["BlackRock", "Fidelity"],
          "keywords": ["bitcoin ETF", "BTC inflow"],
          "embeddingAnchor": "Bitcoin ETF institutional inflows",
          "sources": ["web_search", "newswire"]
        }
      },
      {
        "name": "Crypto Twitter",
        "weight": 1.0,
        "direction": "contextual",
        "monitoring": {
          "entities": ["@BitcoinMagazine", "@saborskycnbc"],
          "keywords": ["bitcoin", "BTC"],
          "sources": ["twitter"]
        }
      }
    ],
    "escalation": {
      "signalScoreThreshold": 0.3,
      "highConfidenceThreshold": 0.8,
      "maxWakeFrequency": "1 per 15m",
      "batchWindow": "5m"
    },
    "tradeRules": {
      "entry": { "minEdge": 0.05, "orderType": "limit", "limitOffset": 0.01 },
      "autoActions": { "stopLoss": -0.10, "takeProfit": 0.25, "trailingStop": -0.05 },
      "exit": { "thesisInvalidation": ["ETF outflows exceed $500M/week"] },
      "sizing": {
        "method": "edgeScaled",
        "maxPosition": 500,
        "maxPortfolioPct": 20,
        "maxTradesPerDay": 5,
        "minTimeBetweenTrades": "30m"
      }
    },
    "notifications": {
      "onTrade": true,
      "onThesisChange": true,
      "channel": "none"
    }
  }'
```

**参数：**

- `--name`：策略名称
- `--config`：完整的策略配置 JSON（结构见上文核心概念）
- `--data-source-secret-id`：可选的 DATA_SOURCES secret ID，用于驱动器监控 API 调用
- `--poll-interval`：驱动器监控的轮询间隔（分钟）（默认：15）

### 列出策略

```bash
npx @vincentai/cli@latest trading-engine list-strategies --key-id <KEY_ID>
```

### 获取策略详情

```bash
npx @vincentai/cli@latest trading-engine get-strategy --key-id <KEY_ID> --strategy-id <STRATEGY_ID>
```

### 更新策略

更新一个 DRAFT 策略。仅传入你想更改的字段 — config 是一个部分对象。

```bash
npx @vincentai/cli@latest trading-engine update-strategy --key-id <KEY_ID> --strategy-id <STRATEGY_ID> \
  --name "Updated Name" --config '{ "thesis": { "confidence": 0.8, "reasoning": "Updated reasoning" } }'
```

**参数：**

- `--strategy-id`：策略 ID（必需）
- `--name`：新的策略名称
- `--config`：部分策略配置 JSON — 仅包含要更新的字段
- `--data-source-secret-id`：DATA_SOURCES secret ID
- `--poll-interval`：新的轮询间隔（分钟）

### 激活策略

启动驱动器监控和信号管道处理。策略必须处于 DRAFT 状态。

```bash
npx @vincentai/cli@latest trading-engine activate --key-id <KEY_ID> --strategy-id <STRATEGY_ID>
```

### 暂停策略

停止监控。策略必须为 ACTIVE。

```bash
npx @vincentai/cli@latest trading-engine pause --key-id <KEY_ID> --strategy-id <STRATEGY_ID>
```

### 恢复策略

恢复监控。策略必须为 PAUSED。

```bash
npx @vincentai/cli@latest trading-engine resume --key-id <KEY_ID> --strategy-id <STRATEGY_ID>
```

### 归档策略

永久停止一个策略。无法撤销。

```bash
npx @vincentai/cli@latest trading-engine archive --key-id <KEY_ID> --strategy-id <STRATEGY_ID>
```

### 复制策略（新版本）

创建一个新的 DRAFT，配置相同、版本号递增，并带有指向父版本的链接。

```bash
npx @vincentai/cli@latest trading-engine duplicate-strategy --key-id <KEY_ID> --strategy-id <STRATEGY_ID>
```

### 查看版本历史

查看某个策略谱系的所有版本。

```bash
npx @vincentai/cli@latest trading-engine versions --key-id <KEY_ID> --strategy-id <STRATEGY_ID>
```

### 查看 LLM 调用历史

查看某个策略的 LLM 决策日志 — 是什么数据触发了它、LLM 决定了什么、采取了哪些动作以及成本。

```bash
npx @vincentai/cli@latest trading-engine invocations --key-id <KEY_ID> --strategy-id <STRATEGY_ID> --limit 20
```

### 查看成本汇总

查看某个 secret 下所有策略的聚合 LLM 成本。

```bash
npx @vincentai/cli@latest trading-engine costs --key-id <KEY_ID>
```

### 查看绩效指标

查看某个策略的绩效指标：盈亏、胜率、交易次数以及按标的的细分。

```bash
npx @vincentai/cli@latest trading-engine performance --key-id <KEY_ID> --strategy-id <STRATEGY_ID>
```

### 驱动器配置

#### 网页搜索驱动器

添加一个带 `"sources": ["web_search"]` 的驱动器。引擎会定期在 Brave 上搜索该驱动器的关键词，并在出现新结果时触发信号管道。

```json
{
  "name": "AI News Monitor",
  "weight": 1.5,
  "direction": "bullish",
  "monitoring": {
    "keywords": ["AI tokens", "GPU shortage", "prediction market regulation"],
    "embeddingAnchor": "AI technology investment trends",
    "sources": ["web_search"]
  }
}
```

每个关键词都独立搜索。结果会被去重 — 相同的 URL 不会两次触发管道。

#### Twitter 驱动器

添加一个带 `"sources": ["twitter"]` 的驱动器。引擎会定期检查指定实体是否有新推文。

```json
{
  "name": "Crypto Twitter",
  "weight": 1.0,
  "direction": "contextual",
  "monitoring": {
    "entities": ["@DeepSeek", "@nvidia", "@OpenAI"],
    "keywords": ["AI", "GPU"],
    "sources": ["twitter"]
  }
}
```

推文按 tweet ID 去重 — 只有真正的新推文才会触发管道。

#### 通讯社驱动器（Finnhub）

添加一个带 `"sources": ["newswire"]` 的驱动器。引擎会定期轮询 Finnhub 的市场新闻 API，并在出现匹配你关键词的新头条时触发管道。

```json
{
  "name": "Market News",
  "weight": 1.5,
  "direction": "contextual",
  "monitoring": {
    "keywords": ["artificial intelligence", "GPU shortage", "semiconductor"],
    "sources": ["newswire"]
  }
}
```

头条和摘要以大小写不敏感方式匹配。文章按头条哈希以滑动窗口去重。

**注意：** 需要在服务器上设置 `FINNHUB_API_KEY` 环境变量。Finnhub 的免费层允许每分钟 60 次 API 调用。无逐次调用信用扣除。

#### 价格触发器

价格触发器通过 Polymarket WebSocket 行情实时评估。当某个价格条件满足时，信号管道会以价格数据被调用。

触发器类型：

- `ABOVE` — 当价格超过某阈值时触发
- `BELOW` — 当价格跌破某阈值时触发
- `CHANGE_PCT` — 当相对参考价格发生百分比变化时触发

价格触发器是一次性的：一旦触发，就会被标记为已消费。LLM 可以在需要时创建新的触发器。

### 论断最佳实践

论断是你的结构化方向性观点。好的论断包括：

1. **明确的估计**：市场应达到的目标价格或价值
2. **置信度水平**：从 0.5–0.7 开始，让 LLM 随着新数据到来进行调整
3. **具体的推理**："ETF inflows accelerating, halving supply shock imminent" 比 "BTC will go up" 更好
4. **明确的失效条件**：使用 `tradeRules.exit.thesisInvalidation` 来定义什么会推翻你的论断

### LLM 可用工具

当 LLM 被调用时，它可以使用这些工具（取决于策略配置）：

| 工具                | 描述                        | 需要                           |
| ------------------- | ---------------------------------- | ---------------------------------- |
| `place_trade`       | 买入或卖出一个仓位             | 交易规则中 `canTrade: true`    |
| `set_stop_loss`     | 在仓位上设置止损规则 | 交易规则中 `canSetRules: true` |
| `set_take_profit`   | 设置止盈规则             | 交易规则中 `canSetRules: true` |
| `set_trailing_stop` | 设置追踪止损                | 交易规则中 `canSetRules: true` |
| `alert_user`        | 发出告警而不交易      | 始终可用                   |
| `no_action`         | 不做任何事（附带推理）        | 始终可用                   |

### 成本跟踪

每次 LLM 调用都会被计量：

- **Token 成本**：输入和输出 token 按模型的费率计价
- **从信用余额扣除**：与数据源信用同一资金池（`dataSourceCreditUsd`）
- **预检查**：如果信用不足，调用会被跳过并记录
- **数据源成本**：Brave Search（约 $0.005/次调用）和 Twitter（约 $0.005-$0.01/次调用）也会被计量。Finnhub 通讯社调用免费（无信用扣除）

典型的 LLM 调用成本：$0.05–$0.30，取决于上下文大小。

---

## 第 2 部分：独立的交易规则

交易规则在价格条件满足时自动执行 — 不涉及 LLM。这些是保护你仓位的止损、止盈和追踪止损规则。

### 检查 Worker 状态

```bash
npx @vincentai/cli@latest trading-engine status --key-id <KEY_ID>
# Returns: worker status, active rules count, last sync time, circuit breaker state
```

### 创建止损规则

如果价格跌破某阈值则自动卖出仓位：

```bash
# Polymarket — triggerPrice is 0–1 (outcome token price)
npx @vincentai/cli@latest trading-engine create-rule --key-id <KEY_ID> \
  --market-id 0x123... --token-id 456789 \
  --rule-type STOP_LOSS --trigger-price 0.40

# HyperLiquid — triggerPrice is absolute USD price, marketId and tokenId are the coin name
npx @vincentai/cli@latest trading-engine create-rule --key-id <KEY_ID> \
  --venue hyperliquid --market-id BTC --token-id BTC \
  --rule-type STOP_LOSS --trigger-price 95000
```

**参数：**

- `--venue`：`polymarket`（默认）或 `hyperliquid`
- `--market-id`：Polymarket condition ID，或 HyperLiquid 的币名（例如 `BTC`、`ETH`）
- `--token-id`：Polymarket outcome token ID，或 HyperLiquid 的币名
- `--rule-type`：`STOP_LOSS`（价格 <= 触发价时卖出）、`TAKE_PROFIT`（价格 >= 触发价时卖出）或 `TRAILING_STOP`
- `--trigger-price`：价格阈值 — Polymarket 为 0 到 1，HyperLiquid 为绝对美元价格

### 创建止盈规则

如果价格升破某阈值则自动卖出仓位：

```bash
# Polymarket
npx @vincentai/cli@latest trading-engine create-rule --key-id <KEY_ID> \
  --market-id 0x123... --token-id 456789 \
  --rule-type TAKE_PROFIT --trigger-price 0.75

# HyperLiquid
npx @vincentai/cli@latest trading-engine create-rule --key-id <KEY_ID> \
  --venue hyperliquid --market-id ETH --token-id ETH \
  --rule-type TAKE_PROFIT --trigger-price 4500
```

### 创建追踪止损规则

追踪止损会随着价格上涨而向上移动止损价：

```bash
# Polymarket
npx @vincentai/cli@latest trading-engine create-rule --key-id <KEY_ID> \
  --market-id 0x123... --token-id 456789 \
  --rule-type TRAILING_STOP --trigger-price 0.45 --trailing-percent 5

# HyperLiquid
npx @vincentai/cli@latest trading-engine create-rule --key-id <KEY_ID> \
  --venue hyperliquid --market-id SOL --token-id SOL \
  --rule-type TRAILING_STOP --trigger-price 170 --trailing-percent 5
```

**追踪止损行为：**

- `--trailing-percent` 是百分点（例如 `5` = 5%）
- 计算 `candidateStop = currentPrice * (1 - trailingPercent/100)`
- 如果 `candidateStop` > 当前 `triggerPrice`，则更新 `triggerPrice`
- `triggerPrice` 永远不会向下移动
- 当 `currentPrice <= triggerPrice` 时规则触发

### 列出规则

```bash
# All rules
npx @vincentai/cli@latest trading-engine list-rules --key-id <KEY_ID>

# Filter by status
npx @vincentai/cli@latest trading-engine list-rules --key-id <KEY_ID> --status ACTIVE
```

### 更新规则

```bash
npx @vincentai/cli@latest trading-engine update-rule --key-id <KEY_ID> --rule-id <RULE_ID> --trigger-price 0.45
```

### 取消规则

```bash
npx @vincentai/cli@latest trading-engine delete-rule --key-id <KEY_ID> --rule-id <RULE_ID>
```

### 查看受监控的仓位

```bash
npx @vincentai/cli@latest trading-engine positions --key-id <KEY_ID>
```

### 查看事件日志

```bash
# All events
npx @vincentai/cli@latest trading-engine events --key-id <KEY_ID>

# Events for specific rule
npx @vincentai/cli@latest trading-engine events --key-id <KEY_ID> --rule-id <RULE_ID>

# Paginated
npx @vincentai/cli@latest trading-engine events --key-id <KEY_ID> --limit 50 --offset 100
```

**事件类型：**

- `RULE_CREATED` — 规则已创建
- `RULE_TRAILING_UPDATED` — 追踪止损向上移动了 triggerPrice
- `RULE_EVALUATED` — Worker 根据当前价格检查了规则
- `RULE_TRIGGERED` — 触发条件已满足
- `ACTION_PENDING_APPROVAL` — 交易需要人工审批，规则已暂停
- `ACTION_EXECUTED` — 交易成功执行
- `ACTION_FAILED` — 交易执行失败
- `RULE_CANCELED` — 规则被手动取消

### 规则状态

- `ACTIVE` — 规则处于活跃状态并正在被监控
- `TRIGGERED` — 条件已满足，交易已执行
- `PENDING_APPROVAL` — 交易需要人工审批；规则已暂停
- `CANCELED` — 在触发前被手动取消
- `FAILED` — 已触发但交易执行失败

---

## 完整工作流：策略 + 交易规则

### Polymarket 工作流

### 步骤 1：使用 Polymarket 技能下注

```bash
npx @vincentai/cli@latest polymarket bet --key-id <KEY_ID> --token-id 123456789 --side BUY --amount 10 --price 0.55
```

### 步骤 2：创建一个策略来监控论断

```bash
npx @vincentai/cli@latest trading-engine create-strategy --key-id <KEY_ID> \
  --name "Bitcoin Bull Thesis" \
  --config '{
    "instruments": [
      { "id": "123456789", "type": "binary", "venue": "polymarket" }
    ],
    "thesis": {
      "estimate": 0.85,
      "direction": "long",
      "confidence": 0.7,
      "reasoning": "Bitcoin is likely to break $100k on ETF inflows"
    },
    "drivers": [
      {
        "name": "ETF News",
        "weight": 2.0,
        "direction": "bullish",
        "monitoring": {
          "keywords": ["bitcoin ETF inflows", "bitcoin institutional"],
          "sources": ["web_search", "newswire"]
        }
      },
      {
        "name": "Crypto Twitter",
        "weight": 1.0,
        "direction": "contextual",
        "monitoring": {
          "entities": ["@BitcoinMagazine", "@saborskycnbc"],
          "sources": ["twitter"]
        }
      }
    ],
    "escalation": {
      "signalScoreThreshold": 0.3,
      "highConfidenceThreshold": 0.8,
      "maxWakeFrequency": "1 per 15m",
      "batchWindow": "5m"
    },
    "tradeRules": {
      "entry": { "minEdge": 0.05 },
      "autoActions": { "stopLoss": -0.15, "takeProfit": 0.30, "trailingStop": -0.05 },
      "exit": { "thesisInvalidation": ["ETF outflows accelerate above $500M/week"] },
      "sizing": { "method": "edgeScaled", "maxPosition": 100, "maxPortfolioPct": 20, "maxTradesPerDay": 5 }
    }
  }' \
  --poll-interval 10
```

### 步骤 3：设置一个独立的止损作为即时保护

```bash
npx @vincentai/cli@latest trading-engine create-rule --key-id <KEY_ID> \
  --market-id 0xabc... --token-id 123456789 \
  --rule-type STOP_LOSS --trigger-price 0.40
```

### 步骤 4：激活策略

```bash
npx @vincentai/cli@latest trading-engine activate --key-id <KEY_ID> --strategy-id <STRATEGY_ID>
```

### 步骤 5：监控活动

```bash
# Check strategy invocations
npx @vincentai/cli@latest trading-engine invocations --key-id <KEY_ID> --strategy-id <STRATEGY_ID>

# Check trade rule events
npx @vincentai/cli@latest trading-engine events --key-id <KEY_ID>

# Check costs
npx @vincentai/cli@latest trading-engine costs --key-id <KEY_ID>

# Check performance
npx @vincentai/cli@latest trading-engine performance --key-id <KEY_ID> --strategy-id <STRATEGY_ID>
```

### HyperLiquid 工作流

### 步骤 1：使用 HyperLiquid 技能开一个永续仓位

```bash
npx @vincentai/cli@latest hyperliquid trade --key-id <KEY_ID> \
  --coin BTC --is-buy true --sz 0.001 --limit-px 106000 --order-type market
```

### 步骤 2：为该仓位设置止损规则

```bash
npx @vincentai/cli@latest trading-engine create-rule --key-id <KEY_ID> \
  --venue hyperliquid --market-id BTC --token-id BTC \
  --rule-type STOP_LOSS --trigger-price 95000
```

### 步骤 3：设置止盈规则

```bash
npx @vincentai/cli@latest trading-engine create-rule --key-id <KEY_ID> \
  --venue hyperliquid --market-id BTC --token-id BTC \
  --rule-type TAKE_PROFIT --trigger-price 115000
```

### 步骤 4：创建一个策略来监控你的论断

```bash
npx @vincentai/cli@latest trading-engine create-strategy --key-id <KEY_ID> \
  --name "BTC Perp Momentum" \
  --config '{
    "instruments": [
      { "id": "BTC", "type": "perp", "venue": "hyperliquid" }
    ],
    "thesis": {
      "estimate": 115000,
      "direction": "long",
      "confidence": 0.7,
      "reasoning": "ETF inflows accelerating, halving supply shock imminent"
    },
    "drivers": [
      {
        "name": "ETF News",
        "weight": 2.0,
        "direction": "bullish",
        "monitoring": {
          "keywords": ["bitcoin ETF inflows", "bitcoin institutional"],
          "sources": ["web_search", "newswire"]
        }
      }
    ],
    "escalation": {
      "signalScoreThreshold": 0.3,
      "highConfidenceThreshold": 0.8,
      "maxWakeFrequency": "1 per 15m",
      "batchWindow": "5m"
    },
    "tradeRules": {
      "entry": { "minEdge": 0.05 },
      "autoActions": { "stopLoss": -0.10, "takeProfit": 0.25, "trailingStop": -0.05 },
      "sizing": { "method": "edgeScaled", "maxPosition": 500, "maxPortfolioPct": 20, "maxTradesPerDay": 5 }
    }
  }' \
  --poll-interval 10
```

### 步骤 5：激活并监控

```bash
npx @vincentai/cli@latest trading-engine activate --key-id <KEY_ID> --strategy-id <STRATEGY_ID>
npx @vincentai/cli@latest trading-engine events --key-id <KEY_ID>
```

---

## 后台 Worker

交易引擎运行两个独立的后台 worker：

1. **Strategy Engine Worker** — 每 30 秒滴答一次，检查哪些策略驱动器到期、获取新数据、为信号打分，并在满足升级阈值时调用 LLM。挂接到场所的 WebSocket 行情（Polymarket 和 HyperLiquid）以进行实时价格触发器评估。
2. **Trade Rule Worker** — 通过 WebSocket 实时监控价格（带轮询回退），评估止损/止盈/追踪止损规则，并在条件满足时执行交易。同时支持 Polymarket 和 HyperLiquid 场所。

**断路器：** 两个 worker 都使用断路器模式。如果某个场所 API 连续失败 5 次以上，worker 会暂停并在冷却后恢复。用以下命令检查状态：

```bash
npx @vincentai/cli@latest trading-engine status --key-id <KEY_ID>
```

## 最佳实践

1. **从 `confidence: 0.5` 开始**，让 LLM 进行调整 — 避免在初始论断中过度自信
2. **按重要性给驱动器加权** — `weight: 3.0` 的驱动器对信号分数的贡献是 `weight: 1.0` 的 3 倍
3. **使用 `edgeScaled` 仓位** 以根据论断置信度和优势实现自适应仓位大小
4. **设置 `maxPortfolioPct`** 以限制敞口 — 即使是高置信度策略也不应拿整个组合去冒险
5. **在仓位上同时设置止损和止盈** 以获得保护（通过配置中的 `autoActions` 或独立规则）
6. **使用 `thesisInvalidation` 出场规则** 来定义应触发平仓的明确条件
7. **监控调用成本** — 定期检查 costs 命令
8. **用版本进行迭代** — 复制一个策略以调整配置而不丢失原始版本
9. **不要把触发器设得离当前价格太近** — 市场噪声可能导致过早触发

## 示例用户提示

当用户说：

- **"Create a strategy to monitor AI tokens"** → 创建带网页搜索 + Twitter 驱动器的策略
- **"Set a stop-loss at 40 cents"** → 创建 STOP_LOSS 规则
- **"What has my strategy been doing?"** → 显示该策略的调用记录
- **"How is my strategy performing?"** → 显示绩效指标
- **"How much has the trading engine cost me?"** → 显示成本汇总
- **"Pause my strategy"** → 暂停该策略
- **"Make a new version with a different thesis"** → 复制，然后更新草稿
- **"Set a 5% trailing stop"** → 创建 TRAILING_STOP 规则

## 输出格式

策略创建：

```json
{
  "strategyId": "strat-123",
  "name": "BTC Momentum",
  "status": "DRAFT",
  "version": 1
}
```

规则创建：

```json
{
  "ruleId": "rule-456",
  "ruleType": "STOP_LOSS",
  "triggerPrice": 0.4,
  "status": "ACTIVE"
}
```

LLM 调用日志条目：

```json
{
  "invocationId": "inv-789",
  "strategyId": "strat-123",
  "trigger": "web_search",
  "actions": ["place_trade"],
  "costUsd": 0.12,
  "createdAt": "2026-02-26T12:00:00.000Z"
}
```

## 错误处理

| 错误                       | 原因                                             | 解决方法                                           |
| --------------------------- | ------------------------------------------------- | ---------------------------------------------------- |
| `401 Unauthorized`          | API 密钥无效或缺失                        | 检查 key-id 是否正确；必要时重新关联  |
| `403 Policy Violation`      | 交易被服务器端策略阻止               | 用户必须在 heyvincent.ai 调整策略           |
| `402 Insufficient Credit`   | 信用不足以进行 LLM 调用              | 用户必须在 heyvincent.ai 添加信用                |
| `INVALID_STATUS_TRANSITION` | 策略无法转换到所请求的状态      | 检查当前状态（例如，只有 DRAFT 才能激活） |
| `CIRCUIT_BREAKER_OPEN`      | Polymarket API 失败触发了断路器 | 等待冷却；检查 status 命令              |
| `429 Rate Limited`          | 请求过多或并发 LLM 调用过多   | 等待并以退避方式重试                      |
| `Key not found`             | API 密钥已被吊销或从未创建            | 用钱包所有者提供的新 token 重新关联       |

## 重要说明

- **授权：** 所有端点都需要相关场所的 API 密钥（Polymarket 或 HyperLiquid 钱包密钥）
- **仅限本地：** API 监听 `localhost:19000` — 只能从同一 VPS 访问
- **无私钥：** 所有交易都使用 Vincent API — 你的私钥安全地保留在 Vincent 的服务器上
- **策略强制：** 所有交易（LLM 和独立规则）都经过 Vincent 的策略检查
- **幂等性：** 规则只触发一次。LLM 调用按驱动器状态去重。
