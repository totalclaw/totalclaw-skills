---
name: tavily-search
description: "Web search via Tavily API (alternative to Brave). Use when the user asks to search the web / look up sources / find links and Brave web_search is unavailable or undesired. Returns a small set of relevant results (title, url, snippet) and can optionally include short answer summaries."
description_zh: "通过 Tavily API 进行 Web 搜索（Brave 的替代方案）。当用户要求搜索 Web / 查找来源 / 查找链接，而 Brave web_search 不可用或不希望使用时使用。返回一小组相关结果（标题、URL、摘要），并可选包含简短答案摘要。"
description_ar: "بحث ويب عبر واجهة Tavily API (بديل لـ Brave). استخدمه عندما يطلب المستخدم البحث في الويب / البحث عن مصادر / إيجاد روابط وتكون أداة Brave web_search غير متاحة أو غير مرغوبة. يعيد مجموعة صغيرة من النتائج ذات الصلة (العنوان، الرابط، المقتطف) ويمكنه اختيارياً تضمين ملخصات إجابات قصيرة."
description_ms: "Carian web melalui API Tavily (alternatif kepada Brave). Gunakan apabila pengguna meminta untuk mencari di web / mencari sumber / mencari pautan dan web_search Brave tidak tersedia atau tidak dikehendaki. Memulangkan satu set kecil hasil yang relevan (tajuk, url, coretan) dan boleh menyertakan ringkasan jawapan pendek secara pilihan."
description_vi: "Tìm kiếm web qua API Tavily (thay thế Brave). Dùng khi người dùng yêu cầu tìm kiếm web / tra cứu nguồn / tìm liên kết và Brave web_search không khả dụng hoặc không mong muốn. Trả về một tập nhỏ kết quả liên quan (tiêu đề, url, đoạn trích) và tùy chọn kèm tóm tắt câu trả lời ngắn."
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
