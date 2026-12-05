---
name: ddg-search
description: Web search without an API key using DuckDuckGo Lite via web_fetch. Use as a fallback when web_search fails with missing_brave_api_key error, or whenever you need to search the web and no search API is configured. Provides titles, URLs, and snippets for research queries. Zero dependencies — works with just the built-in web_fetch tool.
description_zh: "使用 DuckDuckGo Lite 通过 web_fetch 进行无需 API 密钥的网页搜索。当 web_search 因缺少 brave_api_key 错误而失败时，或需要搜索网页但未配置搜索 API 时，可作为后备方案。为研究查询提供标题、URL 和摘要。零依赖——仅使用内置的 web_fetch 工具即可工作。"
description_ar: "بحث ويب دون مفتاح API باستخدام DuckDuckGo Lite عبر web_fetch. استخدمه كخيار احتياطي عندما يفشل web_search بخطأ missing_brave_api_key، أو عندما تحتاج إلى البحث في الويب دون تكوين واجهة بحث API. يوفر العناوين وعناوين URL والمقتطفات لاستعلامات البحث. بلا اعتماديات — يعمل بأداة web_fetch المدمجة فقط."
description_ms: "Carian web tanpa kunci API menggunakan DuckDuckGo Lite melalui web_fetch. Guna sebagai sandaran apabila web_search gagal dengan ralat missing_brave_api_key, atau bila-bila masa anda perlu mencari di web dan tiada API carian dikonfigurasikan. Menyediakan tajuk, URL, dan coretan untuk pertanyaan penyelidikan. Sifar kebergantungan — berfungsi dengan hanya alat web_fetch terbina dalam."
description_vi: "Tìm kiếm web không cần khóa API bằng DuckDuckGo Lite qua web_fetch. Dùng làm dự phòng khi web_search thất bại với lỗi missing_brave_api_key, hoặc bất cứ khi nào bạn cần tìm kiếm web mà chưa cấu hình API tìm kiếm. Cung cấp tiêu đề, URL và đoạn trích cho truy vấn nghiên cứu. Không phụ thuộc — chỉ cần công cụ web_fetch tích hợp."
---

# DuckDuckGo Search via web_fetch

Search the web using DuckDuckGo Lite's HTML interface, parsed via `web_fetch`. No API key or package install required.

## How to Search

```
web_fetch(url="https://lite.duckduckgo.com/lite/?q=QUERY", extractMode="text", maxChars=8000)
```

- URL-encode the query — use `+` for spaces
- Use `extractMode="text"` (not markdown) for clean results
- Increase `maxChars` for more results

## Region Filtering

Append `&kl=REGION` for regional results:

- `au-en` — Australia
- `us-en` — United States
- `uk-en` — United Kingdom
- `de-de` — Germany
- `fr-fr` — France

Full list: https://duckduckgo.com/params

### Example — Australian search

```
web_fetch(url="https://lite.duckduckgo.com/lite/?q=best+coffee+melbourne&kl=au-en", extractMode="text", maxChars=8000)
```

## Reading Results

Results appear as numbered items with title, snippet, and URL. Skip entries marked "Sponsored link" (ads) — organic results follow.

## Search-then-Fetch Pattern

1. **Search** — query DDG Lite for a list of results
2. **Pick** — identify the most relevant URLs
3. **Fetch** — use `web_fetch` on those URLs to read full content

## Tips

- First 1-2 results may be ads — skip to organic results
- For exact phrases, wrap in quotes: `q=%22exact+phrase%22`
- Add specific terms to narrow results (site name, year, location)

## Limitations

- No time/date filtering (DDG Lite doesn't support `&df=` reliably via fetch)
- Text results only — no images or videos
- Results sourced from Bing (may differ from Google)
- Google search does NOT work via web_fetch (captcha blocked)
