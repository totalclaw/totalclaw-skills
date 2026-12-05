---
name: crawl-for-ai
description: 使用本地 Crawl4AI 实例进行网页抓取。用于通过 JavaScript 渲染获取整页内容。对于复杂的页面，比 Tavilly 更好。无限制使用。
description_en: "Use a local Crawl4AI instance for web scraping. Used to get full page content via JavaScript rendering. For complex pages, better than Tavilly. Unlimited use."
description_ar: "استخدم مثيل Crawl4AI المحلي لتجريد الويب. يُستخدم للحصول على محتوى الصفحة بالكامل عبر عرض JavaScript. للصفحات المعقدة، أفضل من Tavilly. استخدام غير محدود."
description_ms: "Gunakan instans Crawl4AI tempatan untuk pengikisan halaman web. Digunakan untuk mendapatkan kandungan halaman penuh melalui paparan JavaScript. Lebih baik daripada Tavilly untuk halaman kompleks. Penggunaan tanpa had."
description_vi: "Sử dụng phiên bản Crawl4AI cục bộ để thu thập trang web. Dùng để lấy toàn bộ nội dung trang qua kết xuất JavaScript. Tốt hơn Tavilly với các trang phức tạp. Sử dụng không giới hạn."
version: 1.0.1
author: Ania
requiresEnv:
  - CRAWL4AI_URL
metadata:
  clawdbot:
    emoji: "🕷️"
    requires:
      bins: ["node"]
---

# Crawl4AI Web Scraper

Local Crawl4AI instance for full web page extraction with JavaScript rendering.

## Endpoints

**Proxy (port 11234)** — Clean output, OpenWebUI-compatible
- Returns: `[{page_content, metadata}]`
- Use for: Simple content extraction

**Direct (port 11235)** — Full output with all data
- Returns: `{results: [{markdown, html, links, media, ...}]}`
- Use for: When you need links, media, or other metadata

## Usage

```bash
# Via script
node {baseDir}/scripts/crawl4ai.js "url"
node {baseDir}/scripts/crawl4ai.js "url" --json
```

**Script options:**
- `--json` — Full JSON response

**Output:** Clean markdown from the page.

## Configuration

**Required environment variable:**

- `CRAWL4AI_URL` — Your Crawl4AI instance URL (e.g., `http://localhost:11235`)

**Optional:**

- `CRAWL4AI_KEY` — API key if your instance requires authentication

## Features

- **JavaScript rendering** — Handles dynamic content
- **Unlimited usage** — Local instance, no API limits
- **Full content** — HTML, markdown, links, media, tables
- **Better than Tavily** for complex pages with JS

## API

Uses your local Crawl4AI instance REST API. Auth header only sent if `CRAWL4AI_KEY` is set.