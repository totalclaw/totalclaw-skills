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

---

## 中文说明

# X Trends Scraper 📉

一款专业的命令行工具，无需账户即可获取 X (Twitter) 的热门趋势主题。
由 [getdaytrends.com](https://getdaytrends.com) 提供支持。

## 安装

```bash
clawdhub install x-trends
```

## 用法

直接运行该工具：

```bash
# Default (India, Top 20, Table View)
x-trends

# JSON Output (for scripts)
x-trends --json

# Specific Country & Limit
x-trends --country us --limit 5
```

## 功能特性
- **无需登录**：使用公共聚合器。
- **流量数据**：显示推文数量（<10K、50K 等）。
- **多国家支持**：支持 'us'、'uk'、'india'、'world' 等。
- **JSON 模式**：便于其他工具解析。

## 输出
显示整洁的彩色表格或原始 JSON。
