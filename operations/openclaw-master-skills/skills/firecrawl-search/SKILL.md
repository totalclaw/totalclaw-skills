---
name: firecrawl
description: Web search and scraping via Firecrawl API. Use when you need to search the web, scrape websites (including JS-heavy pages), crawl entire sites, or extract structured data from web pages. Requires FIRECRAWL_API_KEY environment variable.
description_zh: "通过 Firecrawl API 进行网页搜索和抓取。当你需要搜索网页、抓取网站（包括 JS 密集型页面）、爬取整个站点或从网页提取结构化数据时使用。需要 FIRECRAWL_API_KEY 环境变量。"
description_ar: "البحث على الويب واستخراج البيانات عبر واجهة Firecrawl API. استخدمه عندما تحتاج إلى البحث على الويب أو استخراج بيانات المواقع (بما فيها الصفحات المعتمدة على JavaScript) أو الزحف إلى مواقع كاملة أو استخراج بيانات منظمة من صفحات الويب. يتطلب متغير البيئة FIRECRAWL_API_KEY."
description_ms: "Carian web dan pengikisan melalui API Firecrawl. Gunakan apabila anda perlu mencari di web, mengikis laman web (termasuk halaman berat JS), merangkak seluruh tapak, atau mengekstrak data berstruktur daripada halaman web. Memerlukan pemboleh ubah persekitaran FIRECRAWL_API_KEY."
description_vi: "Tìm kiếm và thu thập dữ liệu web qua API Firecrawl. Dùng khi bạn cần tìm kiếm web, thu thập dữ liệu trang web (kể cả trang nặng JS), thu thập toàn bộ site hoặc trích xuất dữ liệu có cấu trúc từ trang web. Yêu cầu biến môi trường FIRECRAWL_API_KEY."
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
