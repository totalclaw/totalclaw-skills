---
name: apewisdom
description: 使用 ApeWisdom API（免费）扫描 Reddit，了解趋势股票和情绪峰值。使用它来查找 r/wallstreetbets 上的“模因股票”、零售势头和情绪变化。
description_en: >-
  Scan Reddit for trending stocks and sentiment spikes with ApeWisdom API (free). Use it to find "meme stocks," retail momentum, and sentiment changes on r/wallstreetbets.
description_ar: >-
  قم بمسح Reddit بحثًا عن الأسهم الرائجة وارتفاع المعنويات باستخدام ApeWisdom API (مجانًا). استخدمه للعثور على "أسهم الميمات" وزخم البيع بالتجزئة وتغيرات المعنويات على r/wallstreetbets.
description_ms: "Imbas Reddit untuk saham trending dan lonjakan sentimen menggunakan ApeWisdom API (percuma). Gunakan untuk mencari 'saham meme', momentum runcit dan perubahan sentimen di r/wallstreetbets."
description_vi: >-
  Quét Reddit để tìm cổ phiếu đang thịnh hành và đỉnh điểm cảm xúc bằng ApeWisdom API (miễn phí). Dùng để tìm "cổ phiếu meme", động lực bán lẻ và thay đổi cảm xúc trên r/wallstreetbets.

---

# ApeWisdom Reddit Scanner

Scan Reddit (r/wallstreetbets, r/stocks, etc.) for trending tickers and sentiment spikes.

## Usage

This skill uses a Python script to fetch live data from ApeWisdom.

### Basic Scan (Top Mentions)
Get the top 20 most discussed stocks right now.

```bash
skills/apewisdom/scripts/scan_reddit.py
```

### Find Spikes (Momentum)
Find stocks with the biggest **24h increase** in mentions (ignoring low volume noise). This is the best way to find "breaking" meme stocks like $SNDK.

```bash
skills/apewisdom/scripts/scan_reddit.py --sort spike
```

### Specific Subreddits
Filter by specific communities.

```bash
# WallStreetBets only
skills/apewisdom/scripts/scan_reddit.py --filter wallstreetbets

# SPACs
skills/apewisdom/scripts/scan_reddit.py --filter SPACs

# Crypto
skills/apewisdom/scripts/scan_reddit.py --filter all-crypto
```

## Output Fields

- `ticker`: Stock symbol
- `mentions`: Mentions in the last 24h
- `mentions_24h_ago`: Mentions in the previous 24h period
- `change_pct`: Percentage increase/decrease in chatter
- `upvotes`: Total upvotes on posts mentioning the ticker
