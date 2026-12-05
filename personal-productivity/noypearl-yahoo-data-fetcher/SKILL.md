---
name: yahoo-data-fetcher
description: 从雅虎财经获取实时股票报价。
description_en: "Get real-time stock quotes from Yahoo Finance."
description_ar: "احصل على أسعار الأسهم في الوقت الحقيقي من Yahoo Finance."
description_ms: "Dapatkan sebut harga saham masa nyata daripada Yahoo Finance."
description_vi: "Lấy báo giá cổ phiếu thời gian thực từ Yahoo Finance."
user-invocable: true
metadata:
  moltbot:
    emoji: "📈"
    requires:
      bins: ["node"]
    homepage: https://query1.finance.yahoo.com/v7/finance/quote
---

# Yahoo Data Fetcher – Stock Quote

Get current stock price data from Yahoo Finance.

This skill fetches the latest market quote for one or more stock symbols and returns normalized JSON output.

---

## Command

### `/stock quote`

Fetch the latest quote for one or more stock symbols.

---

## Input

- `symbols` (string or array of strings)

Examples:
- `"AAPL"`
- `"AAPL MSFT TSLA"`
- `"AAPL,MSFT,TSLA"`
- `["AAPL", "MSFT"]`
- `{ "symbols": ["AAPL", "MSFT"] }`

---

## Output

For each symbol:

- `symbol` – stock ticker
- `price` – latest market price
- `change` – absolute price change
- `changePercent` – percentage change
- `currency` – trading currency
- `marketState` – market status (e.g. `REGULAR`, `CLOSED`)

Example output:

```json
[
  {
    "symbol": "AAPL",
    "price": 189.12,
    "change": 1.23,
    "changePercent": 0.65,
    "currency": "USD",
    "marketState": "REGULAR"
  }
]

---

## 中文说明

# Yahoo Data Fetcher – 股票报价

从雅虎财经（Yahoo Finance）获取当前股价数据。

该技能获取一个或多个股票代码的最新市场报价，并返回规范化的 JSON 输出。

---

## 命令

### `/stock quote`

获取一个或多个股票代码的最新报价。

---

## 输入

- `symbols`（字符串或字符串数组）

示例：
- `"AAPL"`
- `"AAPL MSFT TSLA"`
- `"AAPL,MSFT,TSLA"`
- `["AAPL", "MSFT"]`
- `{ "symbols": ["AAPL", "MSFT"] }`

---

## 输出

对每个股票代码：

- `symbol` – 股票代码
- `price` – 最新市场价格
- `change` – 价格绝对变动
- `changePercent` – 百分比变动
- `currency` – 交易货币
- `marketState` – 市场状态（例如 `REGULAR`、`CLOSED`）

示例输出：

```json
[
  {
    "symbol": "AAPL",
    "price": 189.12,
    "change": 1.23,
    "changePercent": 0.65,
    "currency": "USD",
    "marketState": "REGULAR"
  }
]
