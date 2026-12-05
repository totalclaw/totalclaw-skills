---
name: ddg-search
description: |
  使用 DuckDuckGo 搜索网络。免费，无需 API 密钥。当用户要求搜索网络、查找内容、在线查找信息、研究某个主题时，或者当您需要查找训练数据中没有的当前信息时使用。当 web_search 工具不可用或未配置 API 密钥时也可使用。
description_en: "Search the web with DuckDuckGo. Free, no API key required. Use when the user asks to search the web, find something, look up information online, research a topic, or when you need to find current information not in your training data. Also use when the web_search tool is unavailable or no API key is configured."
description_ar: "استخدم DuckDuckGo للبحث على الويب. مجاني، ولا يتطلب مفتاح API. استخدمه عندما يطلب المستخدم البحث على الويب، أو العثور على شيء، أو البحث عن معلومات عبر الإنترنت، أو البحث في موضوع ما، أو عندما تحتاج إلى العثور على معلومات حالية غير موجودة في بيانات التدريب. استخدمه أيضًا عندما تكون أداة web_search غير متاحة أو لم يُكوَّن مفتاح API."
description_ms: "Cari web dengan DuckDuckGo. Percuma, tanpa kunci API. Gunakan apabila pengguna meminta untuk mencari web, mencari sesuatu, mencari maklumat dalam talian, menyelidik sesuatu topik, atau apabila anda perlu mencari maklumat semasa yang tiada dalam data latihan. Juga boleh digunakan apabila alat web_search tidak tersedia atau kunci API tidak dikonfigurasikan."
description_vi: "Tìm kiếm web bằng DuckDuckGo. Miễn phí, không cần khóa API. Dùng khi người dùng yêu cầu tìm kiếm web, tìm nội dung, tìm thông tin trực tuyến, nghiên cứu một chủ đề, hoặc khi bạn cần tìm thông tin hiện tại không có trong dữ liệu huấn luyện. Cũng dùng khi công cụ web_search không khả dụng hoặc chưa cấu hình khóa API."

---

# DuckDuckGo Web Search

Search the web via DuckDuckGo using the `ddgs` Python library. No API key needed.

## Quick Usage

```bash
python3 skills/ddg-search/scripts/search.py "your search query" [count]
```

- `query` (required): Search terms
- `count` (optional): Number of results, default 5, max 20

## Output Format

Each result includes:
- **Title** — Page title
- **URL** — Direct link
- **Snippet** — Text excerpt

## Examples

```bash
# Basic search
python3 skills/ddg-search/scripts/search.py "latest AI news"

# More results
python3 skills/ddg-search/scripts/search.py "Python async tutorial" 10
```

## Follow-up

After searching, use `web_fetch` to read full content from any result URL.

## Dependencies

- `ddgs` Python package (install: `pip install --break-system-packages ddgs`)

## Limitations

- Unofficial scraping — may break if DuckDuckGo changes their frontend
- Rate limits possible under heavy use
- English-biased results by default
