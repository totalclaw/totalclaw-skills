---
name: firecrawl
description: |
  使用 Firecrawl API 进行网页抓取和爬行。以降价形式获取网页内容、截取屏幕截图、提取结构化数据、搜索网络以及抓取文档站点。当用户需要抓取 URL、获取当前 Web 信息、捕获屏幕截图、从页面提取特定数据或抓取框架/库的文档时使用。
description_en: "Use Firecrawl API for web scraping and crawling. Get web content in markdown, capture screenshots, extract structured data, search the web, and crawl documentation sites. Use when users need to scrape URL, get current web information, capture screenshots, extract specific data from pages, or crawl framework/library documentation."
description_ar: "استخدم Firecrawl API لكشط صفحات الويب والزحف عليها. احصل على محتوى صفحات الويب بصيغة Markdown، والتقط لقطات شاشة، واستخرج بيانات منظمة، وابحث على الويب، وازحف على مواقع التوثيق. استخدمه عندما يحتاج المستخدم إلى كشط URL، أو الحصول على معلومات ويب حالية، أو التقاط لقطات شاشة، أو استخراج بيانات محددة من صفحة، أو الزحف على توثيق إطار عمل/مكتبة."
description_ms: "Gunakan API Firecrawl untuk pengikisan dan merangkak web. Dapatkan kandungan web dalam bentuk markdown, ambil tangkapan skrin, ekstrak data berstruktur, cari di web dan rangkak tapak dokumentasi. Gunakan apabila pengguna perlu mengikis URL, mendapatkan maklumat Web semasa, menangkap tangkapan skrin, mengekstrak data tertentu daripada halaman atau merangkak dokumentasi rangka kerja/pustaka."
description_vi: "Thu thập và quét web bằng Firecrawl API. Lấy nội dung trang dưới dạng markdown, chụp ảnh màn hình, trích xuất dữ liệu có cấu trúc, tìm kiếm web và quét trang tài liệu. Dùng khi người dùng cần quét URL, lấy thông tin web hiện tại, chụp ảnh màn hình, trích xuất dữ liệu cụ thể từ trang hoặc quét tài liệu của framework/thư viện."
version: 1.0.0
author: captmarbles
---

# Firecrawl Web Skill

Scrape, search, and crawl the web using [Firecrawl](https://firecrawl.dev).

## Setup

1. Get your API key from [firecrawl.dev/app/api-keys](https://www.firecrawl.dev/app/api-keys)
2. Set the environment variable:
   ```bash
   export FIRECRAWL_API_KEY=fc-your-key-here
   ```
3. Install the SDK:
   ```bash
   pip3 install firecrawl
   ```

## Usage

All commands use the bundled `fc.py` script in this skill's directory.

### Get Page as Markdown

Fetch any URL and convert to clean markdown. Handles JavaScript-rendered content.

```bash
python3 fc.py markdown "https://example.com"
python3 fc.py markdown "https://example.com" --main-only  # skip nav/footer
```

### Take Screenshot

Capture a full-page screenshot of any URL.

```bash
python3 fc.py screenshot "https://example.com" -o screenshot.png
```

### Extract Structured Data

Pull specific fields from a page using a JSON schema.

**Schema example** (`schema.json`):
```json
{
  "type": "object",
  "properties": {
    "title": { "type": "string" },
    "price": { "type": "number" },
    "features": { "type": "array", "items": { "type": "string" } }
  }
}
```

```bash
python3 fc.py extract "https://example.com/product" --schema schema.json
python3 fc.py extract "https://example.com/product" --schema schema.json --prompt "Extract the main product details"
```

### Web Search

Search the web and get content from results (may require paid tier).

```bash
python3 fc.py search "Python 3.13 new features" --limit 5
```

### Crawl Documentation

Crawl an entire documentation site. Great for learning new frameworks.

```bash
python3 fc.py crawl "https://docs.example.com" --limit 30
python3 fc.py crawl "https://docs.example.com" --limit 50 --output ./docs
```

**Note:** Each page costs 1 credit. Set reasonable limits.

### Map Site URLs

Discover all URLs on a website before deciding what to scrape.

```bash
python3 fc.py map "https://example.com" --limit 100
python3 fc.py map "https://example.com" --search "api"
```

## Example Prompts

- *"Scrape https://blog.example.com/post and summarize it"*
- *"Take a screenshot of stripe.com"*
- *"Extract the name, price, and features from this product page"*
- *"Crawl the Astro docs so you can help me build a site"*
- *"Map all the URLs on docs.stripe.com"*

## Pricing

Free tier includes 500 credits. 1 credit = 1 page/screenshot/search query.
