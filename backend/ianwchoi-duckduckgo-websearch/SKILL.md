---
name: duckduckgo-websearch
description: |
  使用 DuckDuckGo 进行高质量网络搜索（即时答案 + SERP 抓取回退）。当用户要求搜索网络、获取热门结果或总结网页时使用。触发器：(1) 一般网络查询（新闻、事实、链接），(2) 特定于站点的搜索，(3) 热门结果的简短摘要。更喜欢使用此技能进行私人/离线友好的搜索，无需 Brave API 密钥。
description_en: "High-quality web search with DuckDuckGo (instant answers + SERP scraping fallback). Use when the user asks to search the web, get top results, or summarize web pages. Triggers: (1) general web queries (news, facts, links), (2) site-specific searches, (3) brief summaries of top results. Prefer this skill for private/offline-friendly search without a Brave API key."
description_ar: "استخدم DuckDuckGo لإجراء بحث عالي الجودة على الويب (إجابات فورية + الرجوع إلى كشط SERP). استخدمه عندما يطلب المستخدم البحث على الويب، أو الحصول على أفضل النتائج، أو تلخيص صفحات الويب. شروط التفعيل: (1) استعلامات الويب العامة (الأخبار، والحقائق، والروابط)، (2) البحث الخاص بموقع معين، (3) ملخصات قصيرة لأفضل النتائج. يُفضَّل استخدام هذه المهارة للبحث الخاص/الصديق للعمل دون اتصال، دون الحاجة إلى مفتاح Brave API."
description_ms: "Lakukan carian web berkualiti tinggi dengan DuckDuckGo (jawapan segera + sandaran kikisan SERP). Gunakan apabila pengguna meminta untuk mencari web, mendapatkan hasil teratas atau meringkaskan halaman web. Cetusan: (1) kuiri web umum (berita, fakta, pautan), (2) carian khusus tapak, (3) ringkasan pendek hasil teratas. Utamakan Kemahiran ini untuk carian peribadi/mesra luar talian, tanpa kunci Brave API."
description_vi: "Thực hiện tìm kiếm web chất lượng cao bằng DuckDuckGo (câu trả lời tức thì + dự phòng thu thập SERP). Dùng khi người dùng yêu cầu tìm kiếm web, lấy kết quả hàng đầu hoặc tóm tắt trang web. Kích hoạt: (1) truy vấn web chung (tin tức, sự kiện, liên kết), (2) tìm kiếm theo trang cụ thể, (3) tóm tắt ngắn gọn kết quả hàng đầu. Ưu tiên dùng Kỹ năng này cho tìm kiếm riêng tư/thân thiện ngoại tuyến, không cần khóa Brave API."

---

# DuckDuckGo Websearch Skill

Purpose
- Provide a stable, privacy-minded websearch skill using DuckDuckGo's Instant Answer JSON API as primary source and a lightweight HTML SERP scrape as a fallback for richer link lists.
- Return structured results: concise summary (if available), top 5 links with titles and snippets, and optional short summary of a landed page when requested.

When to use
- Use this skill when the user asks to "search the web", "find links about X", "summarize search results for Y", or any task requiring quick web lookup without paid search APIs.
- Prefer the skill when privacy-friendly sources are acceptable and rate limits / API keys for other search providers are unavailable.

Design principles
- Progressive disclosure: SKILL.md contains the trigger and workflow. Detailed parsing and helpers are in scripts/ so the agent can execute them without loading large text.
- Fail gracefully: if Instant Answer returns limited data, the skill falls back to a minimal HTML fetch-and-parse to extract top results.
- Safety: avoid returning raw HTML; always sanitize snippets and obey robots (basic checks).

Bundled resources
- scripts/ddg_search.js — Node script that performs the search and returns JSON (summary, links[]). Executable by the agent when the skill is invoked.
- references/usage_examples.md — short examples of prompts that should trigger this skill.

Outputs
- JSON shape returned from scripts/ddg_search.js:
  {
    "query": "...",
    "summary": "short abstract or empty",
    "links": [ {"title":"...","url":"...","snippet":"..."}, ... up to 5],
    "source": "instant-answer|serp-fallback",
    "notes": "any warnings"
  }

Security & limits
- The script uses DuckDuckGo's public instant-answer endpoint (no key). For many queries this is enough; for others the SERP fallback will perform a lightweight HTML request. Respect rate limits and avoid heavy scraping.
- Do not follow or fetch pages that explicitly disallow crawling via robots.txt for automation-intended user agents.

Installation / Usage (for maintainer)
1. Place this skill in ~/.openclaw/workspace/skills/duckduckgo-websearch
2. Ensure node is available (Node 18+). The script has zero external dependencies (uses built-in https/http and node-html-parser).
3. Test manually:
   node scripts/ddg_search.js "query terms"

Trigger examples (see references/usage_examples.md)
- "Search DuckDuckGo for recent news about [topic] and give me top links."
- "Find the best tutorials for Django channels and summarize top results."


---
