---
name: brave-search
description: Web search and content extraction via Brave Search API. Use for searching documentation, facts, or any web content. Lightweight, no browser required.
description_zh: "通过 Brave Search API 进行网页搜索和内容提取。用于搜索文档、事实或任何网页内容。轻量级，无需浏览器。"
description_ar: "البحث على الويب واستخراج المحتوى عبر Brave Search API. استخدمه للبحث في الوثائق أو الحقائق أو أي محتوى ويب. خفيف الوزن، لا يتطلب متصفحًا."
description_ms: "Carian web dan pengekstrakan kandungan melalui API Brave Search. Gunakan untuk mencari dokumentasi, fakta atau sebarang kandungan web. Ringan, tidak memerlukan pelayar."
description_vi: "Tìm kiếm web và trích xuất nội dung qua API Brave Search. Dùng để tìm tài liệu, sự kiện hoặc bất kỳ nội dung web nào. Nhẹ, không cần trình duyệt."
---

# Brave Search

Headless web search and content extraction using Brave Search. No browser required.

## Setup

Run once before first use:

```bash
cd ~/Projects/agent-scripts/skills/brave-search
npm ci
```

Needs env: `BRAVE_API_KEY`.

## Search

```bash
./search.js "query"                    # Basic search (5 results)
./search.js "query" -n 10              # More results
./search.js "query" --content          # Include page content as markdown
./search.js "query" -n 3 --content     # Combined
```

## Extract Page Content

```bash
./content.js https://example.com/article
```

Fetches a URL and extracts readable content as markdown.

## Output Format

```
--- Result 1 ---
Title: Page Title
Link: https://example.com/page
Snippet: Description from search results
Content: (if --content flag used)
  Markdown content extracted from the page...

--- Result 2 ---
...
```

## When to Use

- Searching for documentation or API references
- Looking up facts or current information
- Fetching content from specific URLs
- Any task requiring web search without interactive browsing
