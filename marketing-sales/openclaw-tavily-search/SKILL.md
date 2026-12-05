---
name: tavily-search
description: 通过 Tavily API（Brave 的替代方案）进行网络搜索。当用户要求搜索网络/查找源/查找链接并且 Brave web_search 不可用或不需要时使用。返回一小组相关结果（标题、网址、片段），并且可以选择包含简短的答案摘要。
description_en: "Web search via Tavily API (Brave's replacement Solution). Used when the user asks to search the web/find sources/find links and Brave web_search is not available or not required. Returns a small set of relevant results (title, URL, snippet), optionally including a short answer summary."
description_ar: "البحث على الويب عبر Tavily API (بديل Brave حل). يُستخدم عندما يطلب المستخدم البحث في الويب/البحث عن مصادر/العثور على الروابط ويكون Brave web_search غير متاح أو غير مطلوب. لعرض مجموعة صغيرة من النتائج ذات الصلة (العنوان، وعنوان URL، والمقتطف)، بما في ذلك ملخص إجابة قصيرة اختياريًا."
description_ms: "Carian web melalui Tavily API (alternatif kepada Brave Penyelesaian). Gunakan apabila pengguna meminta carian web/cari sumber/cari pautan dan Brave web_search tidak tersedia atau tidak diperlukan. Kembalikan set kecil hasil relevan (tajuk, URL, coretan), dan pilihan termasuk ringkasan jawapan pendek."
description_vi: "Tìm kiếm web qua Tavily API (Giải pháp thay thế cho Brave). Dùng khi người dùng yêu cầu tìm kiếm web/tìm nguồn/tìm liên kết và Brave web_search không khả dụng hoặc không cần thiết. Trả về một nhóm nhỏ kết quả liên quan (tiêu đề, URL, đoạn trích), và tùy chọn kèm tóm tắt câu trả lời ngắn."

---

# Tavily Search

Use the bundled script to search the web with Tavily.

## Requirements

- Provide API key via either:
  - environment variable: `TAVILY_API_KEY`, or
  - `~/.openclaw/.env` line: `TAVILY_API_KEY=...`

## Commands

Run from the OpenClaw workspace:

```bash
# raw JSON (default)
python3 {baseDir}/scripts/tavily_search.py --query "..." --max-results 5

# include short answer (if available)
python3 {baseDir}/scripts/tavily_search.py --query "..." --max-results 5 --include-answer

# stable schema (closer to web_search): {query, results:[{title,url,snippet}], answer?}
python3 {baseDir}/scripts/tavily_search.py --query "..." --max-results 5 --format brave

# human-readable Markdown list
python3 {baseDir}/scripts/tavily_search.py --query "..." --max-results 5 --format md
```

## Output

### raw (default)
- JSON: `query`, optional `answer`, `results: [{title,url,content}]`

### brave
- JSON: `query`, optional `answer`, `results: [{title,url,snippet}]`

### md
- A compact Markdown list with title/url/snippet.

## Notes

- Keep `max-results` small by default (3–5) to reduce token/reading load.
- Prefer returning URLs + snippets; fetch full pages only when needed.
