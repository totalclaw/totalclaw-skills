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

## 中文说明

# DuckDuckGo 网络搜索技能

目的
- 提供一个稳定、注重隐私的网络搜索技能，以 DuckDuckGo 的即时答案（Instant Answer）JSON API 作为主要来源，并以轻量级的 HTML SERP 抓取作为回退，以获得更丰富的链接列表。
- 返回结构化结果：简明摘要（如有）、带标题和摘要的前 5 个链接，以及在需要时对所访问页面的可选简短总结。

何时使用
- 当用户要求“搜索网络”、“查找关于 X 的链接”、“总结 Y 的搜索结果”，或任何需要快速网络查找而无需付费搜索 API 的任务时，使用此技能。
- 当可以接受注重隐私的来源，且其他搜索提供商的速率限制 / API 密钥不可用时，优先使用此技能。

设计原则
- 渐进式披露：SKILL.md 包含触发器和工作流。详细的解析与辅助逻辑放在 scripts/ 中，以便代理无需加载大量文本即可执行。
- 优雅降级：如果即时答案返回的数据有限，技能会回退到最小化的 HTML 抓取并解析以提取热门结果。
- 安全性：避免返回原始 HTML；始终对摘要进行净化处理并遵循 robots（基本检查）。

捆绑资源
- scripts/ddg_search.js — 执行搜索并返回 JSON（summary、links[]）的 Node 脚本。在调用此技能时可由代理执行。
- references/usage_examples.md — 应触发此技能的提示词简短示例。

输出
- scripts/ddg_search.js 返回的 JSON 结构：
  {
    "query": "...",
    "summary": "short abstract or empty",
    "links": [ {"title":"...","url":"...","snippet":"..."}, ... up to 5],
    "source": "instant-answer|serp-fallback",
    "notes": "any warnings"
  }

安全性与限制
- 该脚本使用 DuckDuckGo 的公开即时答案端点（无需密钥）。对于许多查询而言，这已足够；对于其他查询，SERP 回退将执行一次轻量级的 HTML 请求。请遵守速率限制并避免大量抓取。
- 不要跟随或抓取那些通过 robots.txt 明确禁止面向自动化用户代理爬取的页面。

安装 / 使用（面向维护者）
1. 将此技能放置在 ~/.openclaw/workspace/skills/duckduckgo-websearch
2. 确保 node 可用（Node 18+）。该脚本零外部依赖（使用内置的 https/http 和 node-html-parser）。
3. 手动测试：
   node scripts/ddg_search.js "query terms"

触发示例（参见 references/usage_examples.md）
- "Search DuckDuckGo for recent news about [topic] and give me top links."
- "Find the best tutorials for Django channels and summarize top results."


---
