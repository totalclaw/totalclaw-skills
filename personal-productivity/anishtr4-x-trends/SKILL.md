---
name: x-trends
description: 使用公共聚合器获取任何国家/地区 X (Twitter) 上当前最热门的主题。
description_en: "Get the hottest topics currently trending on X (Twitter) in any country using a public aggregator."
description_ar: "احصل على أهم المواضيع المتداولة حاليًا على X (Twitter) في أي بلد باستخدام مجمع عام."
description_ms: "Gunakan agregator awam untuk mendapatkan topik paling hangat semasa di X (Twitter) bagi mana-mana negara/wilayah."
description_vi: "Sử dụng trình tổng hợp công khai để lấy các chủ đề đang thịnh hành nhất trên X (Twitter) cho bất kỳ quốc gia/khu vực nào."
version: 1.2.0
author: Ani
license: MIT
---

# X Trends Scraper 📉

A professional CLI tool to fetch X (Twitter) trending topics without an account.
Powered by [getdaytrends.com](https://getdaytrends.com).

## Installation

```bash
clawdhub install x-trends
```

## Usage

Run the tool directly:

```bash
# Default (India, Top 20, Table View)
x-trends

# JSON Output (for scripts)
x-trends --json

# Specific Country & Limit
x-trends --country us --limit 5
```

## Features
- **No Login Required**: Uses public aggregators.
- **Volume Data**: Shows tweet counts (<10K, 50K, etc).
- **Multi-Country**: Supports 'us', 'uk', 'india', 'world', etc.
- **JSON Mode**: Easy parsing for other tools.

## Output
Displays a clean, colorized table or raw JSON.
