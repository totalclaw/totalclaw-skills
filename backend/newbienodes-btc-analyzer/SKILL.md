---
name: btc-analyzer
version: 1.0.0
description: 从 Binance 公共 API 获取实时 BTCUSDT 1500 万根蜡烛，并使用 EMA20 和 RSI14 分析市场方向 UP/DOWN/SKIP。当需要分析 BTC 价格方向、获取交易信号或检查市场趋势时使用。
description_en: "Get live BTCUSDT 15 million candles from Binance public API and analyze market direction UP/DOWN/SKIP using EMA20 and RSI14. Use when you need to analyze BTC price direction, get trading signals, or check market trends."
description_ar: "احصل على 15 مليون شمعة BTCUSDT مباشرة من Binance العامة API وقم بتحليل اتجاه السوق لأعلى/لأسفل/تخطي باستخدام EMA20 وRSI14. استخدمه عندما تحتاج إلى تحليل اتجاه سعر BTC، أو الحصول على إشارات التداول، أو التحقق من اتجاهات السوق."
description_ms: "Dapatkan 15 juta lilin BTCUSDT masa nyata daripada API awam Binance dan analisis arah pasaran UP/DOWN/SKIP menggunakan EMA20 dan RSI14. Gunakan apabila perlu menganalisis arah harga BTC, mendapatkan isyarat dagangan atau menyemak trend pasaran."
description_vi: "Lấy 15 triệu nến BTCUSDT thời gian thực từ API công khai của Binance và phân tích hướng thị trường UP/DOWN/SKIP bằng EMA20 và RSI14. Dùng khi cần phân tích hướng giá BTC, lấy tín hiệu giao dịch hoặc kiểm tra xu hướng thị trường."
metadata:
  {
    "openclaw":
      {
        "emoji": "📊",
        "requires": { "bins": ["python3"] },
      },
  }
---

# BTC Analyzer

Fetch real-time BTCUSDT candlestick data from Binance public REST API and compute a directional trading signal based on EMA20 slope and RSI14 momentum.

## When to Use

- User asks: "analisa BTC sekarang"
- User asks: "BTC akan naik atau turun?"
- User asks: "berikan sinyal trading BTC 15 menit"
- User asks: "cek market BTC sekarang"

## How It Works

This skill runs a local Python script that:
1. Fetches 200 candles of BTCUSDT 15m OHLCV data from Binance public API (no API key needed).
2. Computes EMA20 from closing prices.
3. Computes RSI14 from closing prices.
4. Determines direction based on: price vs EMA20, RSI level, and recent candle slope.
5. Returns a strict JSON object with decision, confidence score, and reasoning.

## Workflow

Step 1 — Run the analyzer script via bash tool:
python3 ~/.npm-global/lib/node_modules/openclaw/skills/btc-analyzer/analyze.py

Step 2 — Parse the JSON output.

Step 3 — Present the result to the user clearly, including:
- Decision (UP / DOWN / SKIP)
- Confidence percentage
- Reason (EMA, RSI, slope context)
- Last close price
- Timestamp

## Output Format

The script returns strict JSON:
{
  "decision": "UP",
  "confidence": 72,
  "reason": "price above EMA20, RSI 58, bullish slope last 3 candles",
  "lastClose": 94500.00,
  "ema20": 94200.00,
  "rsi14": 58.3,
  "timestamp": "2026-02-23T00:00:00Z"
}

Decision values:
- UP: bullish signal, consider long
- DOWN: bearish signal, consider short
- SKIP: no clear signal, stay out

Confidence range: 0-100 (higher = stronger signal)

## Signal Logic

- RSI < 30: decision = UP (oversold)
- RSI > 70: decision = DOWN (overbought)
- Price > EMA20 AND slope up: decision = UP
- Price < EMA20 AND slope down: decision = DOWN
- Otherwise: decision = SKIP

## Error Handling

If Binance API is unreachable or returns an error:
{"decision":"SKIP","confidence":0,"reason":"API error or network issue","lastClose":0,"timestamp":""}

## Guardrails

- Always run the script via bash tool — never fabricate or guess output values.
- Do not hardcode prices or decisions.
- If script fails, show the actual error message to the user.
- This skill uses Binance public API only — no API key or authentication required.
- Data is real-time; do not cache or reuse previous results.
