---
name: "kuns9-upbit-market-data-skill"
description: "A CLI-based OpenClaw skill that fetches quotation/market data from the Upbit Open API."
description_zh: "一个基于命令行的 TotalClaw 技能，从 Upbit Open API 获取行情/市场数据。"
description_ar: "مهارة TotalClaw قائمة على سطر الأوامر تجلب بيانات عروض الأسعار/السوق من Upbit Open API."
description_ms: "Kemahiran TotalClaw berasaskan CLI yang mengambil data sebut harga/pasaran daripada Upbit Open API."
description_vi: "Một kỹ năng TotalClaw dựa trên CLI lấy dữ liệu báo giá/thị trường từ Upbit Open API."
---

# Upbit Market Data Skill

A CLI-based OpenClaw skill that fetches quotation/market data from the Upbit Open API.

This skill is designed to be executed via **OpenClaw `exec`** (run-once). It supports:
- Trading pair (market) list
- Candles (second/minute/day/week/month/year)
- Recent trades
- Tickers (by trading pairs / by quote currency)
- Orderbooks
- Watchlist tickers (from config)

All responses are JSON:
- Success → stdout: `{ "ok": true, "result": ... }`
- Error   → stderr: `{ "ok": false, "error": { ... } }` and exit code `1`

---

## Requirements

- Node.js **18+** (uses built-in `fetch`)
- NPM

---

## Installation

```bash
npm install
```

---

## Configuration (JSON)

Create `config/config.json`.

Example:

```json
{
  "upbit": {
    "baseUrl": "https://api.upbit.com",
    "accessKey": "",
    "secretKey": ""
  },
  "watchlist": ["KRW-BTC", "KRW-ETH", "KRW-SOL"]
}
```

### Config path override

Default path:
- `config/config.json`

Override at runtime:

```bash
node skill.js tickers --markets=KRW-BTC --config=./config/config.json
```

---

## CLI Grammar

General format:

```bash
node skill.js <command> [subcommand] [--option=value]
```

Rules:
1. `<command>` is required.
2. `[subcommand]` is optional and **MUST NOT** start with `--`.
3. Options must be provided as `--key=value` or `--key value`.
4. Outputs are always JSON.

---

## STRICT MODE (Recommended for OpenClaw)

OpenClaw/LLM agents may reorder arguments when generating CLI calls. To prevent confusion, enable **strict mode**.

### Enable strict mode

Add `--strict=true` to the command:

```bash
node skill.js tickers --markets=KRW-BTC,KRW-ETH --strict=true
```

### Strict mode rules (hard requirements)

When `--strict=true`:

1. Candle type **MUST** appear immediately after `candles`:
   - ✅ `node skill.js candles minutes --market=KRW-ETH --unit=5 --strict=true`
   - ❌ `node skill.js candles --market=KRW-ETH minutes --unit=5 --strict=true`
2. Candle type **MUST NOT** be passed as an option (do not use `--type=` in strict mode).
3. For non-candles commands, `subcommand` must be omitted.
4. Any unexpected positional arguments (extra words not starting with `--`) will cause an error.

Why strict mode helps:
- It forces a single canonical command shape, making it far harder for OpenClaw/LLM to generate ambiguous or reordered invocations.

---

## Commands

### 1) List trading pairs (markets)

```bash
node skill.js pairs --details=true --strict=true
```

---

### 2) Candles (CRITICAL STRUCTURE)

Candles require a **candle type immediately after `candles`**.

#### Canonical structure

```bash
node skill.js candles <type> --market=<MARKET> [options]
```

Where `<type>` MUST be one of:
- `seconds`
- `minutes`
- `days`
- `weeks`
- `months`
- `years`

⚠️ `<type>` is NOT passed as `--unit`.  
⚠️ `<type>` must appear immediately after `candles`.

#### Minutes candles (5-minute example)

```bash
node skill.js candles minutes --market=KRW-ETH --unit=5 --count=100 --strict=true
```

Allowed minute units:
`1, 3, 5, 10, 15, 30, 60, 240`

#### Other candles

```bash
node skill.js candles seconds --market=KRW-BTC --count=200 --strict=true
node skill.js candles days    --market=KRW-BTC --count=50  --strict=true
node skill.js candles weeks   --market=KRW-BTC --count=30  --strict=true
node skill.js candles months  --market=KRW-BTC --count=12  --strict=true
node skill.js candles years   --market=KRW-BTC --count=5   --strict=true
```

#### Incorrect examples (DO NOT USE)

```bash
# ❌ type passed as option
node skill.js candles --unit=minutes --market=KRW-ETH

# ❌ type after options
node skill.js candles --market=KRW-ETH minutes --unit=5
```

---

### 3) Recent trades

```bash
node skill.js trades --market=KRW-BTC --count=50 --strict=true
```

---

### 4) Tickers by trading pairs

```bash
node skill.js tickers --markets=KRW-BTC,KRW-ETH,KRW-SOL --strict=true
```

---

### 5) Tickers by quote currency

```bash
node skill.js quote-tickers --quote=KRW,BTC --strict=true
```

---

### 6) Orderbooks

```bash
node skill.js orderbook --markets=KRW-BTC --level=100000 --count=15 --strict=true
```

---

### 7) Watchlist tickers (from config)

```bash
node skill.js watchlist --strict=true
```

---

## Error handling & rate limits

Upbit may respond with:
- 429: Too Many Requests
- 418: Request blocked
- 400: Bad request

The skill passes Upbit error payloads (when present) under `error.upbit`.

Reference:
https://docs.upbit.com/kr/reference/rest-api-guide

---

## 中文说明

# Upbit Market Data Skill

一个基于 CLI 的 OpenClaw 技能，从 Upbit Open API 获取行情/市场数据。

该技能被设计为通过 **OpenClaw `exec`**（一次性运行）执行。它支持：
- 交易对（市场）列表
- K 线（秒/分钟/日/周/月/年）
- 最近成交
- 行情（按交易对 / 按计价货币）
- 盘口（订单簿）
- 关注列表行情（来自配置）

所有响应均为 JSON：
- 成功 → stdout：`{ "ok": true, "result": ... }`
- 错误 → stderr：`{ "ok": false, "error": { ... } }`，退出码为 `1`

---

## Requirements

- Node.js **18+**（使用内置 `fetch`）
- NPM

---

## Installation

```bash
npm install
```

---

## Configuration (JSON)

创建 `config/config.json`。

示例：

```json
{
  "upbit": {
    "baseUrl": "https://api.upbit.com",
    "accessKey": "",
    "secretKey": ""
  },
  "watchlist": ["KRW-BTC", "KRW-ETH", "KRW-SOL"]
}
```

### Config path override

默认路径：
- `config/config.json`

在运行时覆盖：

```bash
node skill.js tickers --markets=KRW-BTC --config=./config/config.json
```

---

## CLI Grammar

通用格式：

```bash
node skill.js <command> [subcommand] [--option=value]
```

规则：
1. `<command>` 是必需的。
2. `[subcommand]` 是可选的，且**不得**以 `--` 开头。
3. 选项必须以 `--key=value` 或 `--key value` 的形式提供。
4. 输出始终为 JSON。

---

## STRICT MODE (Recommended for OpenClaw)

OpenClaw/LLM 代理在生成 CLI 调用时可能会重新排列参数。为避免混淆，请启用**严格模式（strict mode）**。

### Enable strict mode

在命令中添加 `--strict=true`：

```bash
node skill.js tickers --markets=KRW-BTC,KRW-ETH --strict=true
```

### Strict mode rules (hard requirements)

当 `--strict=true` 时：

1. K 线类型**必须**紧跟在 `candles` 之后：
   - ✅ `node skill.js candles minutes --market=KRW-ETH --unit=5 --strict=true`
   - ❌ `node skill.js candles --market=KRW-ETH minutes --unit=5 --strict=true`
2. K 线类型**不得**作为选项传递（严格模式下不要使用 `--type=`）。
3. 对于非 candles 命令，必须省略 `subcommand`。
4. 任何意外的位置参数（不以 `--` 开头的额外单词）都会导致错误。

严格模式的好处：
- 它强制使用单一规范的命令形式，使 OpenClaw/LLM 更难生成含糊或顺序错乱的调用。

---

## Commands

### 1) List trading pairs (markets)

```bash
node skill.js pairs --details=true --strict=true
```

---

### 2) Candles (CRITICAL STRUCTURE)

K 线要求**在 `candles` 之后紧跟 K 线类型**。

#### Canonical structure

```bash
node skill.js candles <type> --market=<MARKET> [options]
```

其中 `<type>` 必须是以下之一：
- `seconds`
- `minutes`
- `days`
- `weeks`
- `months`
- `years`

⚠️ `<type>` 不作为 `--unit` 传递。  
⚠️ `<type>` 必须紧跟在 `candles` 之后。

#### Minutes candles (5-minute example)

```bash
node skill.js candles minutes --market=KRW-ETH --unit=5 --count=100 --strict=true
```

允许的分钟单位：
`1, 3, 5, 10, 15, 30, 60, 240`

#### Other candles

```bash
node skill.js candles seconds --market=KRW-BTC --count=200 --strict=true
node skill.js candles days    --market=KRW-BTC --count=50  --strict=true
node skill.js candles weeks   --market=KRW-BTC --count=30  --strict=true
node skill.js candles months  --market=KRW-BTC --count=12  --strict=true
node skill.js candles years   --market=KRW-BTC --count=5   --strict=true
```

#### Incorrect examples (DO NOT USE)

```bash
# ❌ type passed as option
node skill.js candles --unit=minutes --market=KRW-ETH

# ❌ type after options
node skill.js candles --market=KRW-ETH minutes --unit=5
```

---

### 3) Recent trades

```bash
node skill.js trades --market=KRW-BTC --count=50 --strict=true
```

---

### 4) Tickers by trading pairs

```bash
node skill.js tickers --markets=KRW-BTC,KRW-ETH,KRW-SOL --strict=true
```

---

### 5) Tickers by quote currency

```bash
node skill.js quote-tickers --quote=KRW,BTC --strict=true
```

---

### 6) Orderbooks

```bash
node skill.js orderbook --markets=KRW-BTC --level=100000 --count=15 --strict=true
```

---

### 7) Watchlist tickers (from config)

```bash
node skill.js watchlist --strict=true
```

---

## Error handling & rate limits

Upbit 可能返回以下响应：
- 429：请求过多（Too Many Requests）
- 418：请求被阻止（Request blocked）
- 400：错误请求（Bad request）

该技能会在 `error.upbit` 下传递 Upbit 的错误负载（如果存在）。

参考：
https://docs.upbit.com/kr/reference/rest-api-guide
