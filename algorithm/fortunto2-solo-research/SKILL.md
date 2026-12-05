---
name: solo-research
description: |
  深入的市场研究——竞争对手分析、用户痛点、SEO/ASO 关键词、命名/域名可用性以及 TAM/SAM/SOM 规模。当用户说“研究这个想法”、“寻找竞争对手”、“检查市场”、“域名可用性”、“市场规模”或“分析机会”时使用。请勿用于创意评分（使用 /validate）或 SEO 审核现有页面（使用 /seo-audit）。
description_en: >-
  Deep market research — competitor analysis, user pain points, SEO/ASO keywords, naming/domain availability, and TAM/SAM/SOM sizing. Use when the user says "research this idea", "find competitors", "check the market", "domain availability", "market size", or "analyze the opportunity". Do not use for idea scoring (use /validate) or SEO audits of existing pages (use /seo-audit).
description_ar: >-
  أبحاث سوق معمّقة — تحليل المنافسين، وآلام المستخدمين، وكلمات SEO/ASO المفتاحية، وتوافر الأسماء/النطاقات، وتقدير TAM/SAM/SOM. يُستخدم عندما يقول المستخدم "ابحث في هذه الفكرة"، "ابحث عن منافسين"، "افحص السوق"، "توافر النطاق"، "حجم السوق"، أو "حلّل الفرصة". لا يُستخدم لتقييم الأفكار (استخدم /validate) أو لتدقيق SEO للصفحات القائمة (استخدم /seo-audit).
description_ms: >-
  Penyelidikan pasaran mendalam — analisis pesaing, titik kesakitan pengguna, kata kunci SEO/ASO, ketersediaan penamaan/domain serta saiz TAM/SAM/SOM. Gunakan apabila pengguna berkata "kaji idea ini", "cari pesaing", "semak pasaran", "ketersediaan domain", "saiz pasaran" atau "analisis peluang". Jangan gunakan untuk penilaian idea (gunakan /validate) atau audit SEO halaman sedia ada (gunakan /seo-audit).
description_vi: >-
  Nghiên cứu thị trường chuyên sâu——phân tích đối thủ, điểm đau người dùng, từ khóa SEO/ASO, tính khả dụng tên miền/tên gọi và quy mô TAM/SAM/SOM. Dùng khi người dùng nói "nghiên cứu ý tưởng này", "tìm đối thủ", "kiểm tra thị trường", "tính khả dụng tên miền", "quy mô thị trường" hoặc "phân tích cơ hội". Không dùng để chấm điểm ý tưởng (dùng /validate) hoặc kiểm tra SEO trang hiện có (dùng /seo-audit).
license: MIT
metadata:
  author: fortunto2
  version: "1.7.1"
  openclaw:
    emoji: "🔍"
allowed-tools: Read, Grep, Bash, Glob, Write, Edit, WebSearch, WebFetch, AskUserQuestion, mcp__solograph__kb_search, mcp__solograph__web_search, mcp__solograph__session_search, mcp__solograph__project_info, mcp__solograph__codegraph_query, mcp__solograph__codegraph_explain, mcp__solograph__project_code_search, mcp__playwright__browser_navigate, mcp__playwright__browser_snapshot, mcp__playwright__browser_close
argument-hint: "[idea name or description]"
---

# /research

Deep research before PRD generation. Produces a structured `research.md` with competitive analysis, user pain points, SEO/ASO keywords, naming/domain options, and market sizing.

## MCP Tools (use if available)

If MCP tools are available, prefer them over CLI:
- `kb_search(query, n_results)` — search knowledge base for related docs
- `web_search(query, engines, include_raw_content)` — web search with engine routing
- `session_search(query, project)` — find how similar research was done before
- `project_info(name)` — check project details and stacks
- `codegraph_explain(project)` — architecture overview of an existing project (stack, patterns, deps)
- `codegraph_query(query)` — raw Cypher queries against code graph (find shared packages, dependencies)
- `project_code_search(query, project)` — semantic search over project source code

MCP `web_search` supports engine override: `engines="reddit"`, `engines="youtube"`, etc.
If MCP tools are not available, use WebSearch/WebFetch as primary. If MCP web_search tool is available, use it for better results.

### Reddit Search Best Practices

- **Max 3 keywords** in reddit queries — more keywords = fewer results
- Good: `"product hunt outreach launch"` — Bad: `"product hunt scraper maker profiles linkedin outreach launch strategy"`
- `include_raw_content=true` rarely works for Reddit — use fallback chain below

### Reddit Content Access — Fallback Chain

When a search finds a relevant Reddit post, reading its full content requires a fallback chain:

```
1. MCP Playwright (old.reddit.com)     ← BEST: bypasses CAPTCHA, full post + comments
2. PullPush API (api.pullpush.io)      ← search by query/subreddit/author/score/date
3. MCP web_search include_raw_content   ← sometimes works, often truncated
4. WebFetch / WebSearch snippets        ← last resort, partial data only
```

**Method 1: MCP Playwright** (recommended for full post content)
- Use `browser_navigate("https://old.reddit.com/r/...")` — old.reddit.com loads without CAPTCHA
- `www.reddit.com` shows CAPTCHA ("Prove your humanity"), always use `old.reddit.com`
- Snapshot contains full post text + comments in structured YAML
- Example: `old.reddit.com/r/indiehackers/comments/abc123/post_title/`

**Method 2: PullPush API** (for search/discovery)
- Endpoint: `https://api.pullpush.io/reddit/submission/search`
- Params: `q`, `subreddit`, `author`, `score` (e.g. `>10,<100`), `since`/`until` (unix timestamps), `size` (max 100)
- Rate limits: soft 15 req/min, hard 30 req/min, 1000 req/hr. Sleep 4 sec between requests.
- Returns JSON with full `selftext`, author, score, created_utc
- Comment search: `/reddit/comment/search` (same params)
- Can use via curl:
```bash
curl -s "https://api.pullpush.io/reddit/submission/search?q=product+hunt+launch&subreddit=indiehackers&size=10"
```

**Method 3: Reddit .json endpoint** (often blocked)
- Append `.json` to any Reddit URL: `reddit.com/r/sub/comments/id.json`
- Returns raw JSON with full post + comments
- Frequently blocked (403/429) — use as opportunistic fallback only

**Method 4: PRAW** (Reddit Official API, for live search/user profiles)
- [praw-dev/praw](https://github.com/praw-dev/praw) — Python Reddit API Wrapper
- OAuth2 auth, built-in rate limiting, sync/async support
- Best for: live subreddit search, user profiles, comment trees
- `pip install praw` / `uv add praw`

## Search Strategy: Hybrid (MCP + WebSearch)

Use **multiple** search backends together. Each has strengths:

| Step | Best backend | Why |
|------|-------------|-----|
| **Competitors** | WebSearch + `site:producthunt.com` + `site:g2.com` | Broad discovery + Product Hunt + B2B reviews |
| **Reddit / Pain points** | MCP `web_search` with `engines: reddit` (max 3 keywords!) + MCP Playwright for full posts | PullPush API, selftext in content |
| **YouTube reviews** | MCP `web_search` with `engines: youtube` | Video reviews (views = demand) |
| **Market size** | WebSearch | Synthesizes numbers from 10 sources |
| **SEO / ASO** | WebSearch | Broader coverage, trend data |
| **Page scraping** | WebFetch or MCP `web_search` with `include_raw_content` | Up to 5000 chars of page content |
| **Hacker News** | WebSearch `site:news.ycombinator.com` | HN discussions and opinions |
| **Funding / Companies** | WebSearch `site:crunchbase.com` | Competitor funding, team size |
| **Verified revenue** | WebFetch `trustmrr.com/startup/<slug>` | Stripe-verified MRR, growth, tech stack, traffic |

### Search Availability

Use WebSearch/WebFetch as primary. If MCP `web_search` tool is available, use it for better results (supports engine routing and raw content extraction).

## Steps

1. **Parse the idea** from `$ARGUMENTS`. If empty, ask the user what idea they want to research.

2. **Detect product type** — infer from the idea description:
   - Keywords like "app", "mobile", "iPhone", "Android" → mobile (ios/android)
   - Keywords like "website", "SaaS", "dashboard", "web app" → web
   - Keywords like "CLI", "terminal", "command line" → cli
   - Keywords like "API", "backend", "service" → api
   - Keywords like "extension", "plugin", "browser" → web (extension)
   - Default if unclear → web
   - Only ask via AskUserQuestion if truly ambiguous (e.g., "build a todo app" could be web or mobile)
   - This determines which research sections apply (ASO for mobile, SEO for web, etc.)

3. **Search knowledge base and past work:**
   - If MCP `kb_search` available: `kb_search(query="<idea keywords>", n_results=5)`
   - If MCP `session_search` available: `session_search(query="<idea keywords>")` — check if this idea was researched before
   - Otherwise: Grep for keywords in `.md` files
   - Check if `research.md` or `prd.md` already exist for this idea.

4. **Check existing portfolio** (if MCP codegraph tools available):
   - `codegraph_explain(project="<similar project>")` — architecture overview of related projects in the portfolio
   - `project_code_search(query="<relevant pattern>", project="<sibling>")` — find reusable code, patterns, infrastructure
   - `codegraph_query("MATCH (p:Project)-[:DEPENDS_ON]->(pkg:Package) WHERE pkg.name CONTAINS '<relevant tech>' RETURN p.name, pkg.name")` — find projects using similar tech
   - This helps assess: feasibility, reusable code, stack decisions, and time estimates
   - If no MCP tools available, skip this step.

5. **Competitive analysis** — use WebSearch (primary) + MCP web_search (if available):
   - `"<idea> competitors alternatives 2026"` — broad discovery
   - `"<idea> app review pricing"` — pricing data
   - WebFetch or MCP `include_raw_content=true`: scrape competitor URLs for detailed pricing
   - MCP `engines: reddit` or WebSearch: `"<idea> vs"` — user opinions
   - `"site:producthunt.com <idea>"` — Product Hunt launches
   - `"site:g2.com <idea>"` or `"site:capterra.com <idea>"` — B2B reviews
   - `"site:crunchbase.com <competitor>"` — funding, team size
   - `"site:trustmrr.com <idea>"` or WebFetch `trustmrr.com/startup/<slug>` — Stripe-verified MRR, growth %, tech stack, traffic (24h/7d/30d)
   - For each competitor extract: name, URL, pricing, key features, weaknesses, verified MRR (if on TrustMRR)

6. **User pain points** — use MCP web_search / WebSearch + YouTube:
   - MCP `engines: reddit` or WebSearch: `"<problem>"` — Reddit discussions (**max 3 keywords!**)
   - If Reddit post found but content not available → open via MCP Playwright: `browser_navigate("https://old.reddit.com/r/...")` — old.reddit.com bypasses CAPTCHA
   - MCP `engines: youtube` or WebSearch: `"<problem> review"` — video reviews
   - `"site:news.ycombinator.com <problem>"` — Hacker News opinions
   - WebSearch: `"<problem> frustrating OR annoying"` — broader sweep
   - Synthesis: top 5 pain points with quotes and source URLs

7. **SEO / ASO analysis** (depends on product type from step 2):

   **For web apps:**
   - `"<competitor> SEO keywords ranking"` — competitor keywords
   - `"<problem domain> search volume trends 2026"` — demand signals
   - WebFetch or MCP `include_raw_content`: scrape competitor pages for meta tags
   - Result: keyword table (keyword, intent, competition, relevance)

   **For mobile apps:**
   - `"<category> App Store top apps keywords 2026"` — category landscape
   - `"site:reddit.com <competitor app> review"` — user complaints
   - Result: ASO keywords, competitor ratings, common complaints

8. **Naming, domains, and company registration:**
   - Generate 7-10 name candidates (mix of descriptive + invented/brandable)
   - Domain availability: triple verification (whois → dig → RDAP)
   - Trademark + company name conflict checks

   See `references/domain-check.md` (bundled with this skill) for TLD priority tiers, bash scripts, gotchas, and trademark check methods.

9. **Market sizing** (TAM/SAM/SOM) — use WebSearch (primary):
   - WebSearch: `"<market> market size 2025 2026 report"` — synthesizes numbers
   - WebSearch: `"<market> growth rate CAGR billion"` — growth projections
   - Extrapolation: TAM → SAM → SOM (Year 1)

10. **Write `research.md`** — write to `docs/research.md` in the current project directory. Create the directory if needed.

11. **Output summary:**
    - Key findings (3-5 bullets)
    - Recommendation: GO / NO-GO / PIVOT with brief reasoning
    - Path to generated research.md
    - Suggested next step: `/validate <idea>`

## research.md Format

See `references/research-template.md` (bundled with this skill) for the full output template (frontmatter, 6 sections, tables).

## Notes

- Always use kebab-case for project directory names
- If research.md already exists, ask before overwriting
- Run search queries in parallel when independent

## Common Issues

### MCP web_search not available
**Cause:** MCP server not running or not configured.
**Fix:** Use WebSearch/WebFetch as primary. For better results with engine routing (Reddit, GitHub, YouTube), set up [SearXNG](https://github.com/fortunto2/searxng-docker-tavily-adapter) (private, self-hosted, free) and configure solograph MCP.

### Domain check returns wrong results
**Cause:** `.app`/`.dev` whois shows TLD creation date for unregistered domains.
**Fix:** Use the triple verification method (whois -> dig -> RDAP). Check Name Server and Registrar fields, not creation date.

### research.md already exists
**Cause:** Previous research run for this idea.
**Fix:** Skill asks before overwriting. Choose to merge new findings or start fresh.

## Proactive Search Practices

### Reddit Deep Dive

1. **MCP web_search or WebSearch** — use for discovery (max 3 keywords for Reddit), get post URLs
2. **MCP Playwright** — open `old.reddit.com` URLs to read full post + comments (bypasses CAPTCHA)
3. **Extract quotes** — copy key phrases with attribution (u/username, subreddit, date)
4. **Cross-post detection** — same post in multiple subreddits = higher signal

### Product Hunt Research

1. **producthunt.com/visit-streaks** — streak leaderboard (scrapeable via Playwright)
2. **producthunt.com/@username** — profile with social links, maker history, points
3. **PH API v2 is broken** — redacts usernames/Twitter since Feb 2023, use scraping
4. **Apify actors** — check for DEPRECATED status before relying on them (mass deprecation Sep 2025)

### TrustMRR Revenue Validation

1. **`trustmrr.com/startup/<slug>`** — Stripe-verified MRR, growth %, subscriptions, traffic
2. **WebFetch works** — no auth needed, returns full page with JSON-LD structured data
3. **Data fields:** MRR, all-time revenue, last 30 days, active subs, tech stack, traffic (24h/7d/30d), category, founder X handle
4. **Use for:** competitor revenue validation, market sizing with real data, tech stack discovery
5. **Search:** `"site:trustmrr.com <category or idea>"` to find similar startups with verified revenue
6. **Apify scrapers:** [TrustMRR Scraper](https://apify.com/actor_builder/trustmrr-scraper/api) for bulk extraction

### GitHub Library Discovery

1. **MCP `engines: github`** — often returns empty, use WebSearch as primary
2. **github.com/topics/<keyword>** — browse topic pages via Playwright or WebFetch
3. **Check stars, last update, open issues** — avoid abandoned repos

### Blocked Content Fallback Chain

```
MCP Playwright (best) → PullPush API (Reddit) → WebFetch → WebSearch snippets → MCP web_search include_raw_content
```

If a page returns 403/CAPTCHA via WebFetch:
1. **Reddit:** MCP Playwright → `old.reddit.com` (always works, no CAPTCHA)
2. **Reddit search:** PullPush API `api.pullpush.io` (structured JSON, full selftext)
3. **Product Hunt / other sites:** MCP Playwright `browser_navigate` (no captcha on most sites)
4. **General:** WebSearch snippets + WebSearch synthesis

---

## 中文说明

# /research

在生成 PRD 之前进行深入研究。产出一份结构化的 `research.md`，包含竞争对手分析、用户痛点、SEO/ASO 关键词、命名/域名选项以及市场规模测算。

## MCP 工具（如可用则使用）

如果 MCP 工具可用，优先使用它们而非 CLI：
- `kb_search(query, n_results)` — 在知识库中搜索相关文档
- `web_search(query, engines, include_raw_content)` — 带引擎路由的网络搜索
- `session_search(query, project)` — 查找之前类似研究是如何完成的
- `project_info(name)` — 检查项目详情和技术栈
- `codegraph_explain(project)` — 现有项目的架构概览（技术栈、模式、依赖）
- `codegraph_query(query)` — 针对代码图的原始 Cypher 查询（查找共享包、依赖）
- `project_code_search(query, project)` — 对项目源代码的语义搜索

MCP `web_search` 支持引擎覆盖：`engines="reddit"`、`engines="youtube"` 等。
如果 MCP 工具不可用，则以 WebSearch/WebFetch 为主。如果 MCP web_search 工具可用，用它以获得更好的结果。

### Reddit 搜索最佳实践

- Reddit 查询中**最多 3 个关键词**——关键词越多 = 结果越少
- 好：`"product hunt outreach launch"` —— 坏：`"product hunt scraper maker profiles linkedin outreach launch strategy"`
- `include_raw_content=true` 对 Reddit 很少奏效——使用下面的回退链

### Reddit 内容访问 —— 回退链

当搜索找到相关的 Reddit 帖子时，读取其完整内容需要一条回退链：

```
1. MCP Playwright (old.reddit.com)     ← BEST: bypasses CAPTCHA, full post + comments
2. PullPush API (api.pullpush.io)      ← search by query/subreddit/author/score/date
3. MCP web_search include_raw_content   ← sometimes works, often truncated
4. WebFetch / WebSearch snippets        ← last resort, partial data only
```

**方法 1：MCP Playwright**（推荐用于获取完整帖子内容）
- 使用 `browser_navigate("https://old.reddit.com/r/...")` —— old.reddit.com 加载时不带 CAPTCHA
- `www.reddit.com` 会显示 CAPTCHA（"Prove your humanity"），始终使用 `old.reddit.com`
- 快照包含完整的帖子正文 + 评论，以结构化 YAML 形式呈现
- 示例：`old.reddit.com/r/indiehackers/comments/abc123/post_title/`

**方法 2：PullPush API**（用于搜索/发现）
- 端点：`https://api.pullpush.io/reddit/submission/search`
- 参数：`q`、`subreddit`、`author`、`score`（例如 `>10,<100`）、`since`/`until`（unix 时间戳）、`size`（最大 100）
- 速率限制：软限 15 req/min，硬限 30 req/min，1000 req/hr。请求间隔休眠 4 秒。
- 返回包含完整 `selftext`、author、score、created_utc 的 JSON
- 评论搜索：`/reddit/comment/search`（参数相同）
- 可通过 curl 使用：
```bash
curl -s "https://api.pullpush.io/reddit/submission/search?q=product+hunt+launch&subreddit=indiehackers&size=10"
```

**方法 3：Reddit .json 端点**（常被封锁）
- 在任意 Reddit URL 后追加 `.json`：`reddit.com/r/sub/comments/id.json`
- 返回包含完整帖子 + 评论的原始 JSON
- 经常被封锁（403/429）——仅作为机会性回退使用

**方法 4：PRAW**（Reddit 官方 API，用于实时搜索/用户资料）
- [praw-dev/praw](https://github.com/praw-dev/praw) —— Python Reddit API Wrapper
- OAuth2 认证、内置速率限制、同步/异步支持
- 最适合：实时子版块搜索、用户资料、评论树
- `pip install praw` / `uv add praw`

## 搜索策略：混合（MCP + WebSearch）

**同时**使用多个搜索后端。各有所长：

| Step | Best backend | Why |
|------|-------------|-----|
| **竞争对手** | WebSearch + `site:producthunt.com` + `site:g2.com` | 广泛发现 + Product Hunt + B2B 评论 |
| **Reddit / 痛点** | 带 `engines: reddit` 的 MCP `web_search`（最多 3 个关键词！）+ MCP Playwright 获取完整帖子 | PullPush API，内容中的 selftext |
| **YouTube 评测** | 带 `engines: youtube` 的 MCP `web_search` | 视频评测（观看量 = 需求） |
| **市场规模** | WebSearch | 从 10 个来源综合数字 |
| **SEO / ASO** | WebSearch | 覆盖更广，趋势数据 |
| **页面抓取** | WebFetch 或带 `include_raw_content` 的 MCP `web_search` | 至多 5000 字符的页面内容 |
| **Hacker News** | WebSearch `site:news.ycombinator.com` | HN 讨论和观点 |
| **融资 / 公司** | WebSearch `site:crunchbase.com` | 竞争对手融资、团队规模 |
| **已验证营收** | WebFetch `trustmrr.com/startup/<slug>` | Stripe 验证的 MRR、增长、技术栈、流量 |

### 搜索可用性

以 WebSearch/WebFetch 为主。如果 MCP `web_search` 工具可用，用它以获得更好的结果（支持引擎路由和原始内容提取）。

## 步骤

1. **解析想法**，来自 `$ARGUMENTS`。如果为空，询问用户想研究什么想法。

2. **检测产品类型** —— 从想法描述中推断：
   - 像 "app"、"mobile"、"iPhone"、"Android" 这样的关键词 → mobile（ios/android）
   - 像 "website"、"SaaS"、"dashboard"、"web app" 这样的关键词 → web
   - 像 "CLI"、"terminal"、"command line" 这样的关键词 → cli
   - 像 "API"、"backend"、"service" 这样的关键词 → api
   - 像 "extension"、"plugin"、"browser" 这样的关键词 → web（extension）
   - 不明确时默认 → web
   - 仅在确实含糊时才通过 AskUserQuestion 询问（例如 "build a todo app" 可能是 web 也可能是 mobile）
   - 这决定了哪些研究小节适用（移动端用 ASO，web 用 SEO 等）

3. **搜索知识库和过往工作：**
   - 如果 MCP `kb_search` 可用：`kb_search(query="<idea keywords>", n_results=5)`
   - 如果 MCP `session_search` 可用：`session_search(query="<idea keywords>")` —— 检查这个想法之前是否研究过
   - 否则：在 `.md` 文件中用 Grep 搜索关键词
   - 检查此想法是否已存在 `research.md` 或 `prd.md`。

4. **检查现有作品集**（如果 MCP codegraph 工具可用）：
   - `codegraph_explain(project="<similar project>")` —— 作品集中相关项目的架构概览
   - `project_code_search(query="<relevant pattern>", project="<sibling>")` —— 查找可复用的代码、模式、基础设施
   - `codegraph_query("MATCH (p:Project)-[:DEPENDS_ON]->(pkg:Package) WHERE pkg.name CONTAINS '<relevant tech>' RETURN p.name, pkg.name")` —— 查找使用类似技术的项目
   - 这有助于评估：可行性、可复用代码、技术栈决策和工时估算
   - 如果没有 MCP 工具可用，跳过此步骤。

5. **竞争对手分析** —— 使用 WebSearch（主）+ MCP web_search（如可用）：
   - `"<idea> competitors alternatives 2026"` —— 广泛发现
   - `"<idea> app review pricing"` —— 定价数据
   - WebFetch 或 MCP `include_raw_content=true`：抓取竞争对手 URL 以获取详细定价
   - MCP `engines: reddit` 或 WebSearch：`"<idea> vs"` —— 用户观点
   - `"site:producthunt.com <idea>"` —— Product Hunt 发布
   - `"site:g2.com <idea>"` 或 `"site:capterra.com <idea>"` —— B2B 评论
   - `"site:crunchbase.com <competitor>"` —— 融资、团队规模
   - `"site:trustmrr.com <idea>"` 或 WebFetch `trustmrr.com/startup/<slug>` —— Stripe 验证的 MRR、增长 %、技术栈、流量（24h/7d/30d）
   - 对每个竞争对手提取：名称、URL、定价、关键功能、弱点、已验证 MRR（如果在 TrustMRR 上）

6. **用户痛点** —— 使用 MCP web_search / WebSearch + YouTube：
   - MCP `engines: reddit` 或 WebSearch：`"<problem>"` —— Reddit 讨论（**最多 3 个关键词！**）
   - 如果找到 Reddit 帖子但内容不可用 → 通过 MCP Playwright 打开：`browser_navigate("https://old.reddit.com/r/...")` —— old.reddit.com 绕过 CAPTCHA
   - MCP `engines: youtube` 或 WebSearch：`"<problem> review"` —— 视频评测
   - `"site:news.ycombinator.com <problem>"` —— Hacker News 观点
   - WebSearch：`"<problem> frustrating OR annoying"` —— 更广泛的扫描
   - 综合：附带引语和来源 URL 的前 5 大痛点

7. **SEO / ASO 分析**（取决于步骤 2 的产品类型）：

   **对于 web 应用：**
   - `"<competitor> SEO keywords ranking"` —— 竞争对手关键词
   - `"<problem domain> search volume trends 2026"` —— 需求信号
   - WebFetch 或 MCP `include_raw_content`：抓取竞争对手页面的 meta 标签
   - 结果：关键词表（关键词、意图、竞争度、相关性）

   **对于移动应用：**
   - `"<category> App Store top apps keywords 2026"` —— 类别全景
   - `"site:reddit.com <competitor app> review"` —— 用户抱怨
   - 结果：ASO 关键词、竞争对手评分、常见抱怨

8. **命名、域名和公司注册：**
   - 生成 7-10 个名称候选（描述性 + 杜撰/可品牌化的混合）
   - 域名可用性：三重验证（whois → dig → RDAP）
   - 商标 + 公司名冲突检查

   TLD 优先级层级、bash 脚本、坑点和商标检查方法见 `references/domain-check.md`（随本技能一同提供）。

9. **市场规模测算**（TAM/SAM/SOM）—— 使用 WebSearch（主）：
   - WebSearch：`"<market> market size 2025 2026 report"` —— 综合数字
   - WebSearch：`"<market> growth rate CAGR billion"` —— 增长预测
   - 外推：TAM → SAM → SOM（第 1 年）

10. **撰写 `research.md`** —— 写入当前项目目录下的 `docs/research.md`。如有需要则创建该目录。

11. **输出摘要：**
    - 关键发现（3-5 条要点）
    - 建议：GO / NO-GO / PIVOT，附简要理由
    - 生成的 research.md 路径
    - 建议的下一步：`/validate <idea>`

## research.md 格式

完整的输出模板（frontmatter、6 个小节、表格）见 `references/research-template.md`（随本技能一同提供）。

## 注意事项

- 项目目录名始终使用 kebab-case
- 如果 research.md 已存在，覆盖前先询问
- 各查询相互独立时并行运行

## 常见问题

### MCP web_search 不可用
**原因：** MCP 服务器未运行或未配置。
**修复：** 以 WebSearch/WebFetch 为主。如需带引擎路由（Reddit、GitHub、YouTube）的更好结果，搭建 [SearXNG](https://github.com/fortunto2/searxng-docker-tavily-adapter)（私有、自托管、免费）并配置 solograph MCP。

### 域名检查返回错误结果
**原因：** `.app`/`.dev` 的 whois 对未注册域名显示的是 TLD 的创建日期。
**修复：** 使用三重验证方法（whois -> dig -> RDAP）。检查 Name Server 和 Registrar 字段，而非创建日期。

### research.md 已存在
**原因：** 此前为这个想法运行过研究。
**修复：** 技能在覆盖前会询问。选择合并新发现或重新开始。

## 主动搜索实践

### Reddit 深度挖掘

1. **MCP web_search 或 WebSearch** —— 用于发现（Reddit 最多 3 个关键词），获取帖子 URL
2. **MCP Playwright** —— 打开 `old.reddit.com` URL 以读取完整帖子 + 评论（绕过 CAPTCHA）
3. **提取引语** —— 复制带出处的关键短语（u/username、subreddit、日期）
4. **跨版块转帖检测** —— 同一帖子出现在多个子版块 = 更强的信号

### Product Hunt 研究

1. **producthunt.com/visit-streaks** —— 连续打卡排行榜（可通过 Playwright 抓取）
2. **producthunt.com/@username** —— 含社交链接、maker 历史、积分的资料页
3. **PH API v2 已损坏** —— 自 2023 年 2 月起屏蔽用户名/Twitter，改用抓取
4. **Apify actors** —— 在依赖它们之前检查是否处于 DEPRECATED 状态（2025 年 9 月大规模弃用）

### TrustMRR 营收验证

1. **`trustmrr.com/startup/<slug>`** —— Stripe 验证的 MRR、增长 %、订阅、流量
2. **WebFetch 有效** —— 无需认证，返回带 JSON-LD 结构化数据的完整页面
3. **数据字段：** MRR、历史总营收、近 30 天、活跃订阅、技术栈、流量（24h/7d/30d）、类别、创始人 X 账号
4. **用于：** 竞争对手营收验证、用真实数据进行市场规模测算、技术栈发现
5. **搜索：** `"site:trustmrr.com <category or idea>"` 以查找具有已验证营收的类似初创公司
6. **Apify 抓取器：** [TrustMRR Scraper](https://apify.com/actor_builder/trustmrr-scraper/api) 用于批量提取

### GitHub 库发现

1. **MCP `engines: github`** —— 常返回空，以 WebSearch 为主
2. **github.com/topics/<keyword>** —— 通过 Playwright 或 WebFetch 浏览主题页
3. **检查 stars、最近更新、open issues** —— 避免已废弃的仓库

### 被封锁内容回退链

```
MCP Playwright (best) → PullPush API (Reddit) → WebFetch → WebSearch snippets → MCP web_search include_raw_content
```

如果某页面通过 WebFetch 返回 403/CAPTCHA：
1. **Reddit：** MCP Playwright → `old.reddit.com`（始终有效，无 CAPTCHA）
2. **Reddit 搜索：** PullPush API `api.pullpush.io`（结构化 JSON，完整 selftext）
3. **Product Hunt / 其他站点：** MCP Playwright `browser_navigate`（大多数站点无验证码）
4. **通用：** WebSearch 摘要 + WebSearch 综合
