---
name: html2md
description: |
  使用 Readability + Turndown 将 HTML 页面转换为干净、代理友好的 Markdown。剥离导航、广告、页脚、cookie 横幅、社交 CTA。支持 URL 获取、本地文件、标准输入、令牌预算和输出标志。非常适合代理工作流程中的研究任务、内容提取和网页抓取。
description_en: "Convert HTML pages into clean, agent-friendly Markdown with Readability + Turndown. Strips navigation, ads, footers, cookie banners, and social CTAs. Supports URL fetching, local files, stdin, token budgets, and output flags. Ideal for research tasks, content extraction, and web scraping in agent workflows."
description_ar: "استخدم Readability + Turndown لتحويل صفحات HTML إلى Markdown نظيف ومناسب للوكلاء. يزيل التنقل والإعلانات والتذييلات ولافتات ملفات تعريف الارتباط ودعوات التواصل الاجتماعي. يدعم جلب URL والملفات المحلية والإدخال القياسي وميزانية الرموز وعلامات الإخراج. مثالي لمهام البحث واستخراج المحتوى وكشط الويب في سير عمل الوكلاء."
description_ms: "Tukar halaman HTML kepada Markdown yang bersih dan mesra ejen menggunakan Readability + Turndown. Buang navigasi, iklan, pengaki, sepanduk kuki, CTA sosial. Menyokong pengambilan URL, fail tempatan, input standard, belanjawan token dan bendera output. Sesuai untuk tugas penyelidikan, pengekstrakan kandungan dan pengikisan web dalam Aliran Kerja ejen."
description_vi: "Chuyển đổi trang HTML thành Markdown sạch, thân thiện với tác nhân bằng Readability + Turndown. Loại bỏ điều hướng, quảng cáo, chân trang, biểu ngữ cookie, CTA xã hội. Hỗ trợ tải URL, tệp cục bộ, đầu vào chuẩn, ngân sách token và cờ đầu ra. Lý tưởng cho các tác vụ nghiên cứu, trích xuất nội dung và thu thập web trong Quy trình trình của tác nhân."

---

# html2md

Aggressive HTML-to-markdown converter for AI agents. Mozilla Readability isolates main content, Turndown converts to markdown, then heavy post-processing strips remaining noise.

> Full flag reference and advanced examples: `references/usage.md`

## Setup

```bash
cd <skill-dir>/scripts
npm install
npm link        # makes `html2md` globally available
```

Requires Node.js 22+.

## Quick Start

```bash
html2md https://example.com                    # fetch + convert
html2md --file page.html                       # local HTML file
cat page.html | html2md --stdin                # pipe from stdin
html2md --max-tokens 2000 https://example.com  # budget-aware truncation
html2md --no-links https://example.com         # strip hrefs, keep text
html2md --json https://example.com             # JSON: {title, url, markdown, tokens}
```

## Key Features

- **Readability extraction** — kills navbars, sidebars, ads, cookie banners. Falls back to cleaned `<body>` when Readability returns too little (e.g. HN's table layout).
- **Token budgeting** — `--max-tokens N` keeps all headings, fills remaining budget in document order, appends `[truncated — N more tokens]`. Uses 1 token ≈ 4 chars heuristic.
- **Post-processing** — strips HTML comments, zero-width chars, social CTAs, breadcrumbs, empty headings, collapses excess blank lines.
- **Error handling** — bad URLs, timeouts (15s), non-HTML content, missing files all exit code 1 with descriptive stderr.
- **Output modes** — plain markdown or `--json` for programmatic use.

## When to Use vs `web_fetch`

| Use `html2md` when | Use `web_fetch` when |
|-------------------|---------------------|
| Reading pages in cron jobs / sub-agents | Quick one-off fetch in main session |
| Token budget matters (`--max-tokens`) | Page is a JSON/XML API endpoint |
| Heavy nav/ads/footers to strip | JS rendering not needed |
| Need JSON output | Simple pages |

## Security Considerations

html2md fetches URLs and reads local files — that's its job. If you're passing untrusted input:

- **URL fetching**: the tool will fetch whatever URL it's given. Don't pass user-controlled URLs without validation if your threat model includes SSRF.
- **File reading**: `--file` reads any path the process can access. In agent workflows, the agent controls the path — this is equivalent to the agent using `cat`.
- **No shell execution**: the tool itself never spawns shells or runs commands. When calling from scripts, use `execFileSync` (not `execSync`) to avoid shell injection.
- **No data exfiltration**: output goes to stdout only. No network requests beyond the single URL fetch. No telemetry, no analytics, no phone-home.
- **Dependencies**: jsdom (Mozilla DOM implementation), Readability (Mozilla content extractor), Turndown (HTML→markdown). All widely audited, open source libraries.

## Examples

```bash
# Read a Paul Graham essay within 2000 tokens
html2md --max-tokens 2000 https://paulgraham.com/greatwork.html

# HN front page as clean text, no link noise
html2md --no-links --no-images https://news.ycombinator.com

# Get token count before committing
html2md --json https://example.com | jq .tokens

# Pipe to file
html2md https://docs.example.com/api > api-docs.md
```
