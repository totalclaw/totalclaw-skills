---
name: smart-web-scraper
description: 从任何网页中提取结构化数据。支持 CSS 选择器、自动检测表格和列表、JSON/CSV 输出格式。当被要求抓取网站、从页面提取数据、提取产品信息、收集联系方式或从 URL 收集列表时使用。
description_en: "Extract structured data from any web page. Supports CSS selectors, auto-detection of tables and lists, JSON/CSV output format. Used when asked to crawl a website, extract data from pages, extract product information, collect contact details, or collect lists from URL."
description_ar: "استخراج البيانات المنظمة من أي صفحة ويب. يدعم محددات CSS، والاكتشاف التلقائي للجداول والقوائم، وتنسيق إخراج JSON/CSV. يُستخدم عندما يُطلب منك الزحف إلى موقع ويب، أو استخراج البيانات من الصفحات، أو استخراج معلومات المنتج، أو جمع تفاصيل الاتصال، أو جمع القوائم من URL."
description_ms: "Ekstrak data berstruktur daripada mana-mana halaman web. Menyokong pemilih CSS, pengesanan automatik jadual dan senarai, format output JSON/CSV. Digunakan apabila diminta untuk scrape laman web, ekstrak data daripada halaman, ekstrak maklumat produk, kumpul maklumat hubungan atau kumpul senarai daripada URL."
description_vi: "Trích xuất dữ liệu có cấu trúc từ bất kỳ trang web nào. Hỗ trợ bộ chọn CSS, tự động phát hiện bảng và danh sách, định dạng đầu ra JSON/CSV. Dùng khi được yêu cầu cào trang web, trích xuất dữ liệu từ trang, trích xuất thông tin sản phẩm, thu thập thông tin liên hệ hoặc thu thập danh sách từ URL."

---

# Smart Web Scraper

Extract structured data from web pages into clean JSON or CSV.

## Quick Start

```bash
# Scrape a page, extract all text content
uv run --with beautifulsoup4 --with lxml python scripts/scraper.py extract "https://example.com"

# Extract specific elements with CSS selector
uv run --with beautifulsoup4 --with lxml python scripts/scraper.py extract "https://example.com/products" -s ".product-card"

# Auto-detect and extract tables
uv run --with beautifulsoup4 --with lxml python scripts/scraper.py tables "https://example.com/pricing"

# Extract all links from a page
uv run --with beautifulsoup4 --with lxml python scripts/scraper.py links "https://example.com"

# Extract structured data (title, meta, headings, links)
uv run --with beautifulsoup4 --with lxml python scripts/scraper.py structure "https://example.com"

# Output as JSON
uv run --with beautifulsoup4 --with lxml python scripts/scraper.py extract "https://example.com" -s ".item" -f json

# Output as CSV
uv run --with beautifulsoup4 --with lxml python scripts/scraper.py extract "https://example.com" -s "table tr" -f csv

# Save to file
uv run --with beautifulsoup4 --with lxml python scripts/scraper.py extract "https://example.com" -s ".product" -f json -o products.json

# Multi-page scrape (follow pagination)
uv run --with beautifulsoup4 --with lxml python scripts/scraper.py crawl "https://example.com/page/1" --pages 5 -s ".article"
```

## Commands

| Command | Args | Description |
|---------|------|-------------|
| `extract` | `<url> [-s selector] [-f format] [-o file]` | Extract content, optionally filtered by CSS selector |
| `tables` | `<url> [-f format] [-o file]` | Auto-detect and extract all HTML tables |
| `links` | `<url> [--external] [--internal]` | Extract all links (href + text) |
| `structure` | `<url>` | Extract page structure: title, meta, headings, images, links |
| `crawl` | `<url> --pages N [-s selector] [-f format] [-o file]` | Follow pagination links, extract from multiple pages |

## Output Formats

| Format | Flag | Description |
|--------|------|-------------|
| Text | `-f text` | Plain text (default) |
| JSON | `-f json` | Structured JSON array |
| CSV | `-f csv` | Comma-separated values |
| Markdown | `-f md` | Markdown-formatted |

## Examples

### Extract product listings
```bash
uv run --with beautifulsoup4 --with lxml python scripts/scraper.py extract "https://shop.example.com" -s ".product" -f json
```
Output:
```json
[
  {"text": "Widget Pro - $29.99", "tag": "div", "class": "product"},
  {"text": "Widget Max - $49.99", "tag": "div", "class": "product"}
]
```

### Extract pricing table
```bash
uv run --with beautifulsoup4 --with lxml python scripts/scraper.py tables "https://example.com/pricing" -f csv
```

### Get all external links
```bash
uv run --with beautifulsoup4 --with lxml python scripts/scraper.py links "https://example.com" --external
```

## Rate Limiting

- Default: 1 request per second (respectful crawling)
- Override with `--delay 0.5` (seconds between requests)
- Respects `robots.txt` by default (override with `--ignore-robots`)

## Notes

- Requires `beautifulsoup4` and `lxml` (auto-installed by `uv run --with`)
- Uses a standard browser User-Agent to avoid blocks
- Handles redirects, encoding detection, and error pages gracefully
- No JavaScript rendering (use for static HTML pages)
