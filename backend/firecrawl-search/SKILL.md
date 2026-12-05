---
name: firecrawl
description: 通过 Firecrawl API 进行网络搜索和抓取。当您需要搜索网络、抓取网站（包括大量 JS 页面）、抓取整个网站或从网页中提取结构化数据时使用。需要 FIRECRAWL_API_KEY 环境变量。
description_en: "Web search and crawling via Firecrawl API. Use when you need to search the web, crawl a website (including JS-heavy pages), crawl an entire website, or extract structured data from a web page. Requires FIRECRAWL_API_KEY environment variable."
description_ar: "البحث على الويب والزحف عبر Firecrawl API. يُستخدم عندما تحتاج إلى البحث في الويب، أو الزحف إلى موقع ويب (بما في ذلك صفحات JS الثقيلة)، أو الزحف إلى موقع ويب بأكمله، أو استخراج البيانات المنظمة من صفحة ويب. يتطلب FIRECRAWL_API_KEY متغير البيئة."
description_ms: "Lakukan carian dan penjajaran web melalui Firecrawl API. Gunakan apabila anda perlu mencari di web, mengikis laman web (termasuk halaman JS yang banyak), mengikis keseluruhan laman web atau mengekstrak data berstruktur daripada halaman web. Memerlukan pemboleh ubah persekitaran FIRECRAWL_API_KEY."
description_vi: "Tìm kiếm và thu thập dữ liệu web qua Firecrawl API. Dùng khi bạn cần tìm kiếm web, thu thập trang web (kể cả trang nhiều JS), thu thập toàn bộ trang web hoặc trích xuất dữ liệu có cấu trúc từ trang web. Yêu cầu biến môi trường FIRECRAWL_API_KEY."

---

# Firecrawl

Web search and scraping via Firecrawl API.

## Prerequisites

Set `FIRECRAWL_API_KEY` in your environment or `.env` file:
```bash
export FIRECRAWL_API_KEY=fc-xxxxxxxxxx
```

## Quick Start

### Search the web
```bash
firecrawl_search "your search query" --limit 10
```

### Scrape a single page
```bash
firecrawl_scrape "https://example.com"
```

### Crawl an entire site
```bash
firecrawl_crawl "https://example.com" --max-pages 50
```

## API Reference

See [references/api.md](references/api.md) for detailed API documentation and advanced options.

## Scripts

- `scripts/search.py` - Search the web with Firecrawl
- `scripts/scrape.py` - Scrape a single URL
- `scripts/crawl.py` - Crawl an entire website
