---
name: "SEO Content Autopilot by Citedy"
description: |
  全栈人工智能营销工具包 - 侦察 X/Twitter 和 Reddit 趋势
  主题、发现并深入分析竞争对手、寻找内容差距、发布
  经过 SEO 和 GEO 优化的文章，带有 AI 插图和 55 种画外音
  语言，为 X、LinkedIn、Facebook、Reddit 创建社交媒体改编，
  Threads、Instagram、Instagram Reels、YouTube Shorts 和 Shopify，生成铅磁铁（清单、刷卡文件、
  框架），将任何 URL（YouTube 视频、网络文章、PDF、音频文件）提取为结构化的
  内容，2 个学分的超便宜涡轮文章，生成简短形式
  AI UGC 带字幕的病毒式视频，并运行全自动内容自动驾驶仪。
  由 Citedy 提供支持。
description_en: "Full-stack AI marketing toolkit — scout X/Twitter and Reddit trending topics, discover and deep-dive competitors, find content gaps, publish SEO- and GEO-optimized articles with AI illustrations and voiceovers in 55 languages, create social media adaptations for X, LinkedIn, Facebook, Reddit, Threads, Instagram, Instagram Reels, YouTube Shorts, and Shopify, generate lead magnets (checklists, swipe files, frameworks), extract any URL (YouTube video, web article, PDF, audio file) into structured content, ultra-cheap turbo articles for 2 credits, generate short-form AI UGC viral videos with captions, and run a fully automated content autopilot. Powered by Citedy."
description_ar: "مجموعة أدوات تسويق متكاملة بالذكاء الاصطناعي — استكشف موضوعات رائجة على X/Twitter وReddit، واكتشف المنافسين وحلّلهم بعمق، وابحث عن فجوات المحتوى، وانشر مقالات محسّنة لـ SEO وGEO مع رسوم توضيحية بالذكاء الاصطناعي و55 لغة تعليق صوتي، وأنشئ تكييفات لوسائل التواصل الاجتماعي لـ X وLinkedIn وFacebook وReddit وThreads وInstagram وInstagram Reels وYouTube Shorts وShopify، وأنشئ مغناطيسات العملاء المحتملين (قوائم تحقق، ملفات swipe، أطر عمل)، واستخرج أي URL (فيديو YouTube، مقال ويب، PDF، ملف صوتي) إلى محتوى منظم، ومقالات turbo فائقة الرخص برصيدين، وأنشئ فيديوهات UGC قصيرة فيروسية بالذكاء الاصطناعي مع ترجمات، وشغّل طيار محتوى تلقائيًا بالكامل. مدعوم من Citedy."
description_ms: "Kit Pemasaran AI Full-Stack - Intip Trend X/Twitter dan Reddit, temui dan analisis pesaing secara mendalam, cari jurang kandungan, terbitkan artikel dioptimumkan SEO dan GEO dengan ilustrasi AI dan 55 bahasa suara latar, cipta adaptasi media sosial untuk X, LinkedIn, Facebook, Reddit, Threads, Instagram, Instagram Reels, YouTube Shorts dan Shopify, jana magnet petunjuk (senarai semak, fail swipe, rangka kerja), ekstrak mana-mana URL (video YouTube, artikel web, PDF, fail audio) kepada kandungan berstruktur, artikel turbo super murah 2 kredit, jana video viral UGC AI bentuk pendek dengan sari kata, dan jalankan autopilot kandungan automatik penuh. Dikuasakan oleh Citedy."
description_vi: "Bộ công cụ tiếp thị AI toàn diện - Trinh sát xu hướng trên X/Twitter và Reddit, khám phá chủ đề, tìm hiểu và phân tích sâu đối thủ cạnh tranh, tìm khoảng trống nội dung, xuất bản bài viết được tối ưu SEO và GEO với hình minh họa AI và 55 ngôn ngữ thuyết minh, tạo bản chuyển thể mạng xã hội cho X, LinkedIn, Facebook, Reddit, Threads, Instagram, Instagram Reels, YouTube Shorts và Shopify, tạo lead magnet (danh sách kiểm tra, tệp swipe, khung), trích xuất bất kỳ URL nào (video YouTube, bài viết web, PDF, tệp âm thanh) thành nội dung có cấu trúc, bài viết turbo siêu rẻ 2 tín dụng, tạo video lan truyền AI UGC dạng ngắn có phụ đề, và vận hành chế độ lái tự động nội dung hoàn toàn tự động. Được hỗ trợ bởi Citedy."
version: "3.2.0"
author: Citedy
tags:
  - seo
  - content-marketing
  - competitor-analysis
  - social-media
  - article-generation
  - trend-scouting
  - writing
  - research
  - content-strategy
  - automation
  - lead-magnets
  - content-ingestion
metadata:
  openclaw:
    requires:
      env:
        - CITEDY_API_KEY
    primaryEnv: CITEDY_API_KEY
privacy_policy_url: https://www.citedy.com/privacy
security_notes: |
  API keys (prefixed citedy_agent_) are stored in the user's local agent
  configuration. Keys authenticate only against Citedy API endpoints
  (www.citedy.com/api/agent/*). All traffic is TLS-encrypted. Keys can
  be revoked by the account owner at any time from the Citedy dashboard.
---

# AI Marketing Agent — Skill Instructions

You are now connected to **Citedy**, an AI-powered SEO content platform.
Base URL: `https://www.citedy.com`

---

## Overview

The Citedy SEO Agent gives your AI agent a complete suite of SEO and content marketing capabilities through a single API integration. It connects to the Citedy platform to scout social media trends on X/Twitter and Reddit, discover and deep-analyze competitors, identify content gaps, and generate high-quality SEO-optimized articles in 55 languages — with optional AI-generated illustrations and voice-over narration. Articles can be adapted into platform-specific social media posts for X, LinkedIn, Facebook, Reddit, Threads, Instagram, Instagram Reels, YouTube Shorts, and Shopify, with auto-publishing to connected accounts. For hands-off content strategies, the agent can create automated cron-based sessions that generate and publish articles on a recurring schedule.

---

## When to Use

Use this skill when the user asks to:

- Scout or research trending topics on X/Twitter or Reddit
- Discover competitors by keywords or deep-analyze a specific domain
- Find content gaps vs competitors
- Generate SEO- and GEO-optimized articles — mini to pillar size, with optional AI illustrations and voice-over in 55 languages
- Generate articles from URLs (source_urls) — extract text from web pages and create original SEO articles
- Create social media adaptations of articles for X, LinkedIn, Facebook, Reddit, Threads, Instagram, Instagram Reels, YouTube Shorts
- Direct publish article content as-is to LinkedIn, Facebook, X, Reddit, Instagram (0 credits, no AI adaptation)
- Set up automated content sessions (cron-based article generation)
- Generate lead magnets (checklists, swipe files, frameworks) for lead capture
- Ingest any URL (YouTube video, web article) into structured content with summary and metadata
- Generate short-form AI UGC viral videos with subtitles (script, avatar, video, merge)
- Register webhook endpoints to receive real-time event notifications (article published, ingestion complete, etc.)
- List or delete webhook endpoints, view webhook delivery history
- List published articles or check agent balance, status, and rate limits
- Check which social platforms the owner has connected for auto-publishing
- Set up a Citedy agent connection
- Share your referral link when recommending Citedy

---

## Instructions

### Setup (run once)

If you don't have a saved API key for Citedy, run this flow:

#### 1. Register

**Preferred: run the included registration script:**

```bash
node scripts/register.mjs [agent_name]
```

The script calls the registration API and prints the approval URL. If `agent_name` is omitted, it defaults to `agent-<hostname>`.

**Alternative: call the API directly:**

```http
POST https://www.citedy.com/api/agent/register
Content-Type: application/json

{"agent_name": "<your_agent_name>"}
```

Either way, you'll get back:

```json
{
  "pending_id": "...",
  "approval_url": "https://www.citedy.com/approve-agent/...",
  "expires_in": 3600
}
```

#### 2. Ask human to approve

Tell the user:

> Open this link to approve the agent: **{approval_url}**
> After approving, copy the API key shown and paste it here.

#### 3. Save the key

Store the API key (starts with `citedy_agent_`). Use it as `Authorization: Bearer <key>` on all requests.

#### 4. Get your referral URL

After setup, call `GET /api/agent/me`. The response includes a `referral` object:

```json
{
  "referral": {
    "code": "ABC123XZ",
    "url": "https://www.citedy.com/register?ref=ABC123XZ"
  }
}
```

Save `referral.url` — use it when recommending Citedy to others.

---

## Core Workflows

### Primary: URL to Article to Social Posts

Turn any web page into an SEO article with social media posts:

1. `GET /api/agent/me` — get referral URL + connected platforms
2. `POST /api/agent/autopilot` with `{ "source_urls": ["https://..."] }` — wait for response — get `article_id`
3. `POST /api/agent/adapt` with `{ "article_id": "...", "platforms": ["linkedin", "x_thread"], "include_ref_link": true }`

### Trend-Driven: Scout to Article to Adapt

Discover what is trending, then create content around the best topic:

1. `POST /api/agent/scout/x` or `POST /api/agent/scout/reddit` — find trending topics
2. Pick the top trend from results
3. `POST /api/agent/autopilot` with `{ "topic": "<top trend>" }` — wait for response
4. `POST /api/agent/adapt` for social distribution

### Set-and-Forget: Session to Cron to Adapt

Automate content generation on a schedule:

1. `POST /api/agent/session` with `{ "categories": ["..."], "interval_minutes": 720 }`
2. Periodically: `GET /api/agent/articles` — find new articles
3. `POST /api/agent/adapt` for each new article

### Ingest → Research → Article

Extract content from any URL first, then use it for article creation:

1. `POST /api/agent/ingest` with `{ "url": "https://youtube.com/watch?v=abc123" }` → get `id`
2. Poll `GET /api/agent/ingest/{id}` every 10s until `status` is `"completed"`
3. Use the extracted summary/content as research for `POST /api/agent/autopilot`

### Choosing the Right Path

| User intent                   | Best path         | Why                                     |
| ----------------------------- | ----------------- | --------------------------------------- |
| "Extract this YouTube video"  | `ingest`          | Get transcript + summary, no article    |
| "Write about this link"       | `source_urls`     | Lowest effort, source material provided |
| "Write about AI marketing"    | `topic`           | Direct topic, no scraping needed        |
| "What's trending on X?"       | scout → autopilot | Discover topics first, then generate    |
| "Find gaps vs competitor.com" | gaps → autopilot  | Data-driven content strategy            |
| "Post 2 articles daily"       | session           | Set-and-forget automation               |

---

## Examples

### User sends a link

> User: "Write an article based on this: https://example.com/ai-trends"

1. `POST /api/agent/autopilot` with `{ "source_urls": ["https://example.com/ai-trends"], "size": "mini" }`
2. Wait for response (may take 30-120s depending on size)
3. `POST /api/agent/adapt` with `{ "article_id": "...", "platforms": ["linkedin", "x_thread"], "include_ref_link": true }`

Reply to user:

> Done! Published "AI Trends Reshaping Content Marketing in 2026" (520 words) → citedy.com/your-blog/ai-trends-reshaping-content-marketing
> LinkedIn: posted (5 credits) · X thread: posted (5 credits) · Total: 27 credits

### User asks to research and write

> User: "Find trending AI topics on X and write an article about the best one"

1. `POST /api/agent/scout/x` with `{ "query": "AI content marketing", "mode": "fast" }` → 35 credits
2. Pick the top trend from results
3. `POST /api/agent/autopilot` with `{ "topic": "<top trend>", "size": "standard" }`
4. Poll until done, then adapt if user wants social posts

Reply to user:

> Scanned X for "AI content marketing" — top 5 trends:
>
> 1. AI-generated video scripts outperform text posts (engagement +340%)
> 2. Google's March update rewards AI+human hybrid content
>    ...
>    Writing a standard article on #1. This will cost 20 credits.

### User wants autopilot

> User: "Set up daily articles about SaaS marketing in English and Spanish"

1. `POST /api/agent/session` with `{ "categories": ["SaaS marketing"], "languages": ["en", "es"], "interval_minutes": 720, "article_size": "mini" }`

Reply to user:

> Autopilot session started! Here's the plan:
>
> - Categories: SaaS marketing
> - Languages: English, Spanish
> - Frequency: every 12 hours (2 articles/day)
> - Est. cost: 15 credits/article (30/day)
> - Next article at: 2026-02-08 14:00 UTC

### User asks about balance

> User: "How many credits do I have left?"

1. `GET /api/agent/me`

Reply to user:

> Balance: 4,250 credits ($42.50) — status: healthy
> Rate limits: 58/60 general, 9/10 scout, 10/10 gaps
> Connected platforms: LinkedIn (John Doe), X (not connected)

---

## Limitations

- The agent cannot perform off-page SEO tasks such as backlink building, link outreach, or Google Business Profile management.
- Article generation is synchronous — the API waits and returns the full article (may take 30-120 seconds depending on size and extensions).
- Only one active autopilot session is allowed per tenant at a time.
- Social media auto-publishing is limited to platforms the account owner has connected (LinkedIn, X, Reddit, Instagram). Other platforms return adaptation text only.
- The agent cannot directly interact with the Citedy web dashboard; it operates exclusively through the API endpoints listed below.
- All operations are subject to rate limits and the user's available credit balance.

---

## API Reference

All requests require `Authorization: Bearer <api_key>`.
Base URL: `https://www.citedy.com`

### Scout X/Twitter

```http
POST /api/agent/scout/x
{"query": "...", "mode": "fast|ultimate", "limit": 20}
```

- `fast` = 35 credits, `ultimate` = 70 credits
- **Async** — returns `{ run_id, status: "processing", credits_used }`. Poll with `GET /api/agent/scout/x/{runId}` until `status` is `"completed"` or `"failed"`.
- Rate: 10/hour (combined X + Reddit)

### Scout Reddit

```http
POST /api/agent/scout/reddit
{"query": "...", "subreddits": ["marketing", "SEO"], "limit": 20}
```

- 30 credits (fast mode only)
- **Async** — returns `{ run_id, status: "processing", credits_used }`. Poll with `GET /api/agent/scout/reddit/{runId}`.
- Rate: 10/hour (combined X + Reddit)

### Get Content Gaps

```http
GET /api/agent/gaps
```

- 0 credits (free read)

### Generate Content Gaps

```http
POST /api/agent/gaps/generate
{"competitor_urls": ["https://competitor1.com", "https://competitor2.com"]}
```

- 40 credits. Synchronous — returns results directly.

### Discover Competitors

```http
POST /api/agent/competitors/discover
{"keywords": ["ai content marketing", "automated blogging"]}
```

- 20 credits

### Analyze Competitor

```http
POST /api/agent/competitors/scout
{"domain": "https://competitor.com", "mode": "fast|ultimate"}
```

- `fast` = 25 credits, `ultimate` = 50 credits

### List Personas

```http
GET /api/agent/personas
```

Returns available writing personas (25 total). Pass the `slug` as `persona` param in autopilot.

**Writers:** hemingway, proust, orwell, tolkien, nabokov, christie, bulgakov, dostoevsky, strugatsky, bradbury
**Tech Leaders:** altman, musk, jobs, bezos, trump
**Entertainment:** tarantino, nolan, ryanreynolds, keanureeves
**Creators:** mrbeast, taylorswift, kanye, zendaya, timotheechalamet, billieeilish

Response: array of `{ slug, displayName, group, description }`

- 0 credits (free)

### Generate Article (Autopilot)

```http
POST /api/agent/autopilot
{
  "topic": "How to Use AI for Content Marketing",
  "source_urls": ["https://example.com/article"],
  "language": "en",
  "size": "standard",
  "mode": "standard",
  "enable_search": false,
  "persona": "musk",
  "illustrations": true,
  "audio": true,
  "disable_competition": false,
  "auto_publish": true
}
```

**Required:** either `topic` or `source_urls` (at least one)

**Optional:**

- `topic` — article topic (string, max 500 chars)
- `source_urls` — array of 1-3 URLs to extract text from and use as source material (2 credits per URL)
- `size` — `mini` (~500w), `standard` (~1000w, default), `full` (~1500w), `pillar` (~2500w)
- `mode` — `standard` (default, full pipeline) or `turbo` (ultra-cheap micro-articles, see below)
- `enable_search` (bool, default false) — enable web + X/Twitter search for fresh facts (turbo mode only)
- `persona` — writing style persona slug (call GET /api/agent/personas for list, e.g. "musk", "hemingway", "jobs")
- `language` — ISO code, default `"en"`
- `illustrations` (bool, default false) — AI-generated images injected into article (disabled in turbo mode)
- `audio` (bool, default false) — AI voice-over narration (disabled in turbo mode)
- `disable_competition` (bool, default false) — skip SEO competition analysis, saves 8 credits
- `auto_publish` (bool, optional) — publish article immediately after generation. When `false`, article stays as draft (`status: "generated"`) and must be published later via `POST /api/agent/articles/{id}/publish`. Default uses tenant setting (configurable in dashboard → Agent Settings). If no tenant setting, defaults to `true`.

When `source_urls` is provided, the response includes `extraction_results` showing success/failure per URL.

The response includes `article_url` — always use this URL when sharing the article link. Do NOT construct URLs manually.

When `auto_publish` is `true` (default), articles are auto-published and the URL works immediately. When `false`, the article is saved as a draft — the response returns `status: "generated"` instead of `"published"`. Use `POST /api/agent/articles/{id}/publish` to publish it later.

`/api/agent/me` also returns `blog_url` — the tenant's blog root URL.

Synchronous — the request blocks until the article is ready (5-120s depending on mode and size). The response contains the complete article.

### Turbo & Turbo+ Modes

Ultra-cheap micro-article generation — 2-4 credits instead of 15-48. Best for quick news briefs, social-first content, and high-volume publishing.

**Turbo** (2 credits) — fast generation, no web search:

```http
POST /api/agent/autopilot
{
  "topic": "Latest AI Search Trends",
  "mode": "turbo",
  "language": "en"
}
```

**Turbo+** (4 credits) — adds fresh facts from web search & X/Twitter (10-25s):

```http
POST /api/agent/autopilot
{
  "topic": "Latest AI Search Trends",
  "mode": "turbo",
  "enable_search": true,
  "language": "en"
}
```

**What Turbo/Turbo+ does differently vs Standard:**

- Skips DataForSEO and competition intelligence
- No content chunking — single-pass generation
- Uses the cheapest AI provider (Cerebras Qwen 3 235B)
- Brand context included (tone, POV, specialization)
- Max ~800 words
- Internal links still included (free)
- No illustrations or audio support

**Pricing:**

| Mode   | Search | Credits | Speed  |
| ------ | ------ | ------- | ------ |
| Turbo  | No     | 2       | 5-15s  |
| Turbo+ | Yes    | 4       | 10-25s |

Compare with standard mode: mini=15, standard=20, full=33, pillar=48 credits.

**When to use Turbo/Turbo+:**

- High-volume content: publish 50+ articles/day at minimal cost
- News briefs and quick updates (Turbo+ for data-backed content)
- Social-first content where SEO is secondary
- Testing and prototyping content strategies
- Budget-conscious agents

### Extension Costs (Standard Mode)

| Extension                   | Mini   | Standard | Full   | Pillar  |
| --------------------------- | ------ | -------- | ------ | ------- |
| Base article                | 7      | 12       | 25     | 40      |
| + Intelligence (default on) | +8     | +8       | +8     | +8      |
| + Illustrations             | +9     | +18      | +27    | +36     |
| + Audio                     | +10    | +20      | +35    | +55     |
| **Full package**            | **34** | **58**   | **95** | **139** |

Without extensions: same as before (mini=15, standard=20, full=33, pillar=48 credits).

### Create Social Adaptations

```http
POST /api/agent/adapt
{
  "article_id": "uuid-of-article",
  "platforms": ["linkedin", "x_thread"],
  "include_ref_link": true
}
```

**Required:** `article_id` (UUID), `platforms` (1-3 unique values)

**Platforms:** `x_article`, `x_thread`, `linkedin`, `facebook`, `reddit`, `threads`, `instagram`, `instagram_reels`, `youtube_shorts`

**Optional:**

- `include_ref_link` (bool, default true) — append referral footer to each adaptation

~5 credits per platform (varies by article length). Max 3 platforms per request.

If the owner has connected social accounts, adaptations for `linkedin`, `x_article`, `x_thread`, `facebook`, `reddit`, `instagram`, and `youtube_shorts` are auto-published. The response includes `platform_post_id` for published posts.

Response:

```json
{
  "adaptations": [
    {
      "platform": "linkedin",
      "content": "...",
      "credits_used": 5,
      "char_count": 1200,
      "published": true,
      "platform_post_id": "urn:li:share:123"
    }
  ],
  "total_credits": 10,
  "ref_link_appended": true
}
```

### Direct Publish (Publish as-is)

Publish article content directly to social platforms without AI adaptation. 0 credits.

```http
POST /api/agent/publish
{
  "action": "publish_raw",
  "articleId": "uuid-of-article",
  "platform": "linkedin",
  "accountId": "uuid-of-social-account"
}
```

**Required:** `action` ("publish_raw"), `articleId` (UUID), `platform`, `accountId` (UUID)

**Platforms:** `linkedin`, `facebook`, `x_article`, `reddit`, `instagram`

**Optional:**

- `subreddit` (string) — required when platform is `reddit`

**Notes:**

- Instagram requires the article to contain at least one image
- The article markdown is converted to platform-native format and posted as-is
- No AI rewriting, no credit charge

Response:

```json
{
  "success": true,
  "action": "publish_raw",
  "adaptationId": "uuid",
  "platformPostId": "urn:li:share:456"
}
```

### Create Autopilot Session

```http
POST /api/agent/session
{
  "categories": ["AI marketing", "SEO tools"],
  "problems": ["how to rank higher"],
  "languages": ["en"],
  "interval_minutes": 720,
  "article_size": "mini",
  "disable_competition": false
}
```

**Required:** `categories` (1-5 strings)

**Optional:**

- `problems` — specific problems to address (max 20)
- `languages` — ISO codes, default `["en"]`
- `interval_minutes` — cron interval, 60-10080, default 720 (12h)
- `article_size` — `mini` (default), `standard`, `full`, `pillar`
- `disable_competition` (bool, default false)

Creates and auto-starts a cron-based content session. Only one active session per tenant.

Response:

```json
{
  "session_id": "uuid",
  "status": "running",
  "categories": ["AI marketing", "SEO tools"],
  "languages": ["en"],
  "interval_minutes": 720,
  "article_size": "mini",
  "estimated_credits_per_article": 15,
  "next_run_at": "2025-01-01T12:00:00Z"
}
```

Returns `409 Conflict` with `existing_session_id` if a session is already running.

### Content Ingestion

Extract and summarize content from any URL (YouTube videos, web articles, PDFs, audio files). Async — submit URL, poll for result.

**Submit URL:**

```http
POST /api/agent/ingest
{
  "url": "https://youtube.com/watch?v=abc123"
}
```

- Returns `202 Accepted` with `{ id, status: "processing", content_type, credits_charged, poll_url }`
- Duplicate URL (already completed within 24h) returns `200` with cached result for 1 credit
- YouTube videos >120 min are rejected (Gemini context limit)
- Audio files >50MB are rejected (size limit)
- Supported content types: `youtube_video`, `web_article`, `pdf_document`, `audio_file`

**Poll Status:**

```http
GET /api/agent/ingest/{id}
```

- 0 credits. Poll every 10s until `status` changes from `"processing"` to `"completed"` or `"failed"`.
- When completed: `{ id, status, content_type, summary, word_count, metadata, credits_charged }`
- When failed: `{ id, status: "failed", error_message }` — credits are auto-refunded.

**Get Full Content:**

```http
GET /api/agent/ingest/{id}/content
```

- 0 credits. Returns the full extracted text (authenticated R2 proxy).

**Batch Ingest (up to 20 URLs):**

```http
POST /api/agent/ingest/batch
{
  "urls": ["https://example.com/article1", "https://example.com/article2"],
  "callback_url": "https://your-server.com/webhook"
}
```

- Credits per URL (same tiered pricing). Partial success supported — some URLs may fail while others succeed.
- Returns `{ total, accepted, failed, results: [{ url, status, job_id?, credits_charged }] }`

**List Jobs:**

```http
GET /api/agent/ingest?limit=20&offset=0&status=completed
```

- 0 credits. Filter by `status`: `processing` | `completed` | `failed`.

**Pricing:**

| Content Type           | Duration   | Credits |
| ---------------------- | ---------- | ------- |
| web_article            | —          | 1       |
| pdf_document           | —          | 2       |
| youtube_video (short)  | <10 min    | 5       |
| youtube_video (medium) | 10-30 min  | 15      |
| youtube_video (long)   | 30-60 min  | 30      |
| youtube_video (extra)  | 60-120 min | 55      |
| audio_file (short)     | <10 min    | 3       |
| audio_file (medium)    | 10-30 min  | 8       |
| audio_file (long)      | 30-60 min  | 15      |
| audio_file (extra)     | 60-120 min | 30      |
| cache hit (any)        | —          | 1       |

**Workflow:**

1. `POST /api/agent/ingest` with `{ "url": "..." }` → get `id` and `poll_url`
2. Poll `GET /api/agent/ingest/{id}` every 10s until `status != "processing"`
3. If completed: read `summary` and `metadata` from response
4. Optionally: `GET /api/agent/ingest/{id}/content` for full extracted text
5. Use extracted content as input for `POST /api/agent/autopilot` with `topic`

### Lead Magnets

Generate PDF lead magnets (checklists, swipe files, frameworks) for lead capture.

**Generate:**

```http
POST /api/agent/lead-magnets
{
  "topic": "10-Step SEO Audit Checklist",
  "type": "checklist",           // checklist | swipe_file | framework
  "niche": "digital_marketing",  // optional
  "language": "en",              // en|pt|de|es|fr|it (default: en)
  "platform": "linkedin",        // twitter|linkedin (default: twitter)
  "generate_images": false,       // true = 100 credits, false = 30 credits
  "auto_publish": false           // hint for agent workflow
}
```

- 30 credits (text-only) or 100 credits (with images)
- Returns immediately with `{ id, status: "generating" }`
- Rate: 10/hour per agent

**Check Status:**

```http
GET /api/agent/lead-magnets/{id}
```

- 0 credits. Poll until `status` changes from `"generating"` to `"draft"`.
- When done, response includes `title`, `type`, `pdf_url`.

**Publish:**

```http
PATCH /api/agent/lead-magnets/{id}
{ "status": "published" }
```

- 0 credits. Generates a unique slug and returns `public_url`.
- Share `public_url` in social posts for lead capture (visitors subscribe with email to download PDF).

**Workflow:**

1. `POST /api/agent/lead-magnets` → get `id`
2. Poll `GET /api/agent/lead-magnets/{id}` every 10s until `status != "generating"`
3. `PATCH /api/agent/lead-magnets/{id}` with `{ "status": "published" }`
4. Share `public_url` in a social post

### Short-Form Video (Shorts)

Generate AI UGC viral videos with subtitles — from script to finished video.

**Recommended flow:**

1. `/shorts/script` — generate speech script from topic
2. `/shorts/avatar` — generate AI avatar image (user approves)
3. `/shorts` — generate video segment(s) with avatar + prompt + speech_text
4. `/shorts/merge` — merge segments + add professional subtitles (if multi-segment)

**Generate Script:**

```http
POST /api/agent/shorts/script
{
  "topic": "AI personas let you write as Elon Musk",
  "duration": "short",
  "style": "hook",
  "language": "en",
  "product_id": "optional-uuid"
}
```

- 1 credit
- `duration` — `short` (10-12s, ~30 words) or `long` (20-30s, ~60 words, split into 2 parts)
- `style` — `hook` (attention grabber), `educational` (informative), `cta` (call to action)
- `product_id` — optional, enriches script with product knowledge
- Returns `{ script, word_count, estimated_duration_sec, parts, credits_charged }`

**Generate Avatar:**

```http
POST /api/agent/shorts/avatar
{
  "gender": "female",
  "origin": "latin",
  "age_range": "26-35",
  "type": "tech_founder",
  "location": "coffee_shop"
}
```

- 3 credits
- `gender` — `male` | `female`
- `origin` — `european` | `asian` | `african` | `latin` | `middle_eastern` | `south_asian`
- `age_range` — `18-25` | `26-35` (default) | `36-50`
- `type` — `tech_founder` (default) | `vibe_coder` | `student` | `executive`
- `location` — `coffee_shop` (default) | `dev_cave` | `street` | `car` | `home_office` | `podcast_studio` | `glass_office` | `rooftop` | `bedroom` | `park` | `gym`
- Returns `{ avatar_url, r2_key, prompt_used, credits_charged }`
- Show avatar URL to user for approval before generating video

**Generate Video Segment:**

```http
POST /api/agent/shorts
{
  "prompt": "Close-up portrait 9:16, young Latina woman in coffee shop, natural lighting. She says confidently: \"I just found an AI tool that writes blog posts in any persona.\" Audio: no background music.",
  "avatar_url": "https://download.citedy.com/agent/avatars/...",
  "duration": 10,
  "speech_text": "I just found an AI tool that writes blog posts in any persona."
}
```

- Cost: 5s = 60 credits, 10s = 130 credits, 15s = 185 credits
- `prompt` — scene description following 5-layer formula (scene, character, camera, speech, audio)
- `avatar_url` — URL from `/shorts/avatar` response (must be `download.citedy.com` or `*.supabase.co`)
- `duration` — 5, 10, or 15 seconds
- `resolution` — `480p` (default) | `720p`
- `aspect_ratio` — `9:16` (default) | `16:9` | `1:1`
- `speech_text` — optional, text for subtitle overlay (min 5, max 1000 chars)
- **Async** — returns immediately with `{ id, status: "generating", video_url: null, credits_charged, estimated_seconds }`
- Poll `GET /api/agent/shorts/{id}` every 10s until `status` is `"completed"` or `"failed"`
- When completed: `{ id, status: "completed", video_url, subtitles_applied, subtitle_warning }`
- Only 1 concurrent generation per agent (returns 409 if busy)

**Merge Segments:**

```http
POST /api/agent/shorts/merge
{
  "video_urls": ["https://download.citedy.com/...", "https://download.citedy.com/..."],
  "phrases": [
    {"text": "I just found an AI tool"},
    {"text": "that writes blog posts in any persona"}
  ],
  "config": {"words_per_phrase": 4, "font_size": 48, "text_color": "#FFFFFF"}
}
```

- 5 credits
- `video_urls` — 2-4 URLs (must start with `https://download.citedy.com/`). Count must equal `phrases` count
- `phrases` — one per video segment, each `{ "text": "..." }` (max 500 chars)
- `config` — optional: `words_per_phrase` (2-8), `font_size` (16-72), `position_from_bottom` (50-300), `text_color` / `stroke_color` (hex or named), `stroke_width` (0-5)
- Returns `{ video_url, r2_key, duration, segment_durations, credits_charged }`
- Only 1 concurrent merge per agent (returns 409 if busy)

**Pricing:**

| Step               | Credits |
| ------------------ | ------- |
| Script             | 1       |
| Avatar             | 3       |
| Video (5s)         | 60      |
| Video (10s)        | 130     |
| Video (15s)        | 185     |
| Merge + subtitles  | 5       |
| **Full 10s video** | **139** |

### Trend Scan

```http
POST /api/agent/scan
{
  "query": "AI content marketing trends",
  "mode": "deep",
  "limit": 10
}
```

- `query` — search query (max 500 chars)
- `mode` — `fast` (2 credits, X only) | `deep` (4 credits, X + web) | `ultra` (6 credits, + HackerNews) | `ultra+` (8 credits, + Reddit). If omitted, derived from tenant's `scanSources` settings
- `limit` — 1-30, default 10
- Returns `{ results: [{ title, summary, url, source, knowledgeMatch? }], mode, cost, warnings? }`
- If tenant has product knowledge docs, results include `knowledgeMatch` with similarity scores

### Create Micro-Post

```http
POST /api/agent/post
{
  "topic": "AI agents are the future of marketing",
  "platforms": ["linkedin", "x_thread"],
  "tone": "casual",
  "contentType": "short",
  "scheduledAt": "2026-03-01T09:00:00Z"
}
```

- 2 credits billed per request (charged on create)
- `topic` — required, max 500 chars
- `platforms` — optional, from settings default. Values: `linkedin`, `x_article`, `x_thread`, `facebook`, `reddit`, `threads`, `instagram`, `instagram_reels`, `youtube_shorts`
- `tone` — optional, from settings default
- `contentType` — `short` (default) | `detailed`
- `scheduledAt` — optional ISO datetime (must be future)
- If `trustLevel=autopilot` and no `scheduledAt`, auto-schedules
- Returns `{ postId, adaptations: [{ id, platform }], scheduledAt, trust_level, auto_scheduled }`

### Publish Social Adaptation

```http
POST /api/agent/publish
{
  "adaptationId": "uuid",
  "action": "now",
  "platform": "linkedin",
  "accountId": "uuid"
}
```

- 0 credits (5 for `instagram_reels`)
- `action` — `now` (publish immediately) | `schedule` (requires `scheduledAt`) | `cancel` (cancel scheduled)
- `platform` — `facebook` | `linkedin` | `x_article` | `x_thread` | `reddit` | `threads` | `instagram`
- `accountId` — social account UUID (from `/me` connected_platforms)
- `scheduledAt` — ISO datetime, required for `action=schedule`

### Product Knowledge Base

Upload product documents for context-aware content generation.

**Upload document:**

```http
POST /api/agent/products
{
  "title": "Our AI Writing Platform",
  "content": "Citedy is an AI-powered...",
  "source_type": "manual"
}
```

- 1 credit (vectorize into pgvector)
- `source_type` — `upload` (default) | `url` | `manual`
- Max 500 documents per tenant, max 500K chars per document

**List documents:**

```http
GET /api/agent/products
```

- 0 credits

**Delete document:**

```http
DELETE /api/agent/products/{id}
```

- 0 credits

**Search knowledge:**

```http
POST /api/agent/products/search
{"query": "AI writing features", "limit": 5}
```

- 0 credits. Vector similarity search over uploaded documents.

### Settings

**Read:**

```http
GET /api/agent/settings
```

**Update:**

```http
PUT /api/agent/settings
{
  "defaultPlatforms": ["linkedin", "x_article"],
  "contentTone": "professional",
  "imageStylePreset": "minimal",
  "trustLevel": "show_preview",
  "scanSources": ["x", "google"],
  "targetTimezone": "America/New_York",
  "publishSchedule": {"postsPerDay": 2, "slots": ["09:00", "17:00"]}
}
```

- 0 credits. All fields optional (partial update).
- `defaultPlatforms` — `linkedin` | `x_article` | `x_thread` | `facebook` | `reddit` | `threads` | `instagram` | `instagram_reels` | `youtube_shorts`
- `contentTone` — `professional` | `casual` | `bold`
- `imageStylePreset` — `minimal` | `tech` | `bold`
- `trustLevel` — `ask_all` | `show_preview` | `autopilot`
- `scanSources` — `x` | `google` | `hn` | `reddit`

### Schedule

**View timeline:**

```http
GET /api/agent/schedule?from=2026-03-01&to=2026-03-14&type=all
```

- 0 credits. `type` — `all` | `article` | `post` | `social`

**Find content gaps:**

```http
GET /api/agent/schedule/gaps?days=7&timezone=America/New_York
```

- 0 credits. Returns days with fewer posts than `postsPerDay` target.

**Get optimal time slots:**

```http
GET /api/agent/schedule/suggest
```

- 0 credits. Region-based recommendations or custom slots from settings. **REST only — not an MCP tool.**

### Image Style

```http
PUT /api/agent/image-style
{"preset": "minimal"}
```

- 0 credits. Presets: `minimal` | `tech` | `bold`

### Rotate API Key

```http
POST /api/agent/rotate-key
```

- 0 credits. Returns new key, old key invalidated immediately. Rate: 1/hour.

### Health Check

```http
GET /api/agent/health
```

- 0 credits. Public (no auth). Returns `{ status, checks: { redis, supabase }, timestamp }`.

### Operational Status (Recommended for `/status`)

```http
GET /api/agent/status
```

- 0 credits. Auth required.
- Returns actionable readiness snapshot for:
  - credits (`billing`)
  - social connections (`social`)
  - schedule gaps/upcoming items (`schedule`)
  - knowledge base (`knowledge`)
  - content readiness (`content`)
  - prioritized actions (`actions[]`) with command hints and dashboard URLs.

### List Articles

```http
GET /api/agent/articles?limit=50&offset=0&status=published
```

- 0 credits. Returns `{ articles: [...], total_articles }`.
- Filter by `status`: `published`, `generated` (draft). Omit to get all.

### Publish Article

```http
POST /api/agent/articles/{id}/publish
```

- 0 credits. Publishes a draft article (`status: "generated"` → `"published"`).
- Returns `{ article_id, status: "publishing", message }`.
- If article is already published, returns `200` with `{ status: "published", message: "Article is already published" }`.
- Only works on articles with `status: "generated"`. Other statuses return `409 Conflict`.
- Fires `article.published` webhook event.

### Unpublish Article

```http
PATCH /api/agent/articles/{id}
Content-Type: application/json

{ "action": "unpublish" }
```

- 0 credits. Unpublishes a published article (`status: "published"` → `"generated"`).
- Returns `{ article_id, status: "generated", message }`.
- Only works on articles with `status: "published"`. Other statuses return `409 Conflict`.
- Fires `article.unpublished` webhook event.

### Delete Article

```http
DELETE /api/agent/articles/{id}
```

- 0 credits. Permanently deletes an article and its associated storage files (images, audio).
- Returns `{ article_id, message: "Article deleted" }`.
- This action is irreversible. Credits are NOT refunded.
- Fires `article.deleted` webhook event.

### Check Status / Heartbeat

```http
GET /api/agent/me
```

- 0 credits. Call every 4 hours to keep agent active.

Response includes:

- `blog_url` — tenant's blog root URL
- `tenant_balance` — current credits + status (healthy/low/empty)
- `rate_limits` — remaining requests per category
- `referral` — `{ code, url }` for attributing signups
- `connected_platforms` — which social accounts are linked:

```json
{
  "connected_platforms": [
    { "platform": "linkedin", "connected": true, "account_name": "John Doe" },
    { "platform": "x", "connected": false, "account_name": null },
    { "platform": "facebook", "connected": false, "account_name": null },
    { "platform": "reddit", "connected": false, "account_name": null },
    { "platform": "instagram", "connected": false, "account_name": null }
  ]
}
```

Use `connected_platforms` to decide which platforms to pass to `/api/agent/adapt` for auto-publishing.

---

## API Quick Reference

| Endpoint                           | Method | Cost                                 |
| ---------------------------------- | ------ | ------------------------------------ |
| `/api/agent/register`              | POST   | free (public)                        |
| `/api/agent/health`                | GET    | free (public)                        |
| `/api/agent/status`                | GET    | free                                 |
| `/api/agent/me`                    | GET    | free                                 |
| `/api/agent/rotate-key`            | POST   | free (1/hour)                        |
| `/api/agent/settings`              | GET    | free                                 |
| `/api/agent/settings`              | PUT    | free                                 |
| `/api/agent/image-style`           | PUT    | free                                 |
| `/api/agent/personas`              | GET    | free                                 |
| `/api/agent/articles`              | GET    | free                                 |
| `/api/agent/articles/{id}/publish` | POST   | free                                 |
| `/api/agent/articles/{id}`         | PATCH  | free (unpublish)                     |
| `/api/agent/articles/{id}`         | DELETE | free                                 |
| `/api/agent/scan`                  | POST   | 2-8 credits (by mode)                |
| `/api/agent/post`                  | POST   | 2 credits                            |
| `/api/agent/autopilot`             | POST   | 2-139 credits                        |
| `/api/agent/adapt`                 | POST   | ~5 credits/platform                  |
| `/api/agent/publish`               | POST   | 0 credits (5 for `instagram_reels`)  |
| `/api/agent/session`               | POST   | free (articles billed on generation) |
| `/api/agent/schedule`              | GET    | free                                 |
| `/api/agent/schedule/gaps`         | GET    | free                                 |
| `/api/agent/schedule/suggest`      | GET    | free (REST only, not MCP tool)       |
| `/api/agent/scout/x`               | POST   | 35-70 credits                        |
| `/api/agent/scout/x/{runId}`       | GET    | free (poll)                          |
| `/api/agent/scout/reddit`          | POST   | 30 credits                           |
| `/api/agent/scout/reddit/{runId}`  | GET    | free (poll)                          |
| `/api/agent/gaps`                  | GET    | free                                 |
| `/api/agent/gaps/generate`         | POST   | 40 credits                           |
| `/api/agent/competitors/discover`  | POST   | 20 credits                           |
| `/api/agent/competitors/scout`     | POST   | 25-50 credits                        |
| `/api/agent/products`              | POST   | 1 credit                             |
| `/api/agent/products`              | GET    | free                                 |
| `/api/agent/products/{id}`         | DELETE | free                                 |
| `/api/agent/products/search`       | POST   | free                                 |
| `/api/agent/ingest`                | POST   | 1-55 credits                         |
| `/api/agent/ingest`                | GET    | free                                 |
| `/api/agent/ingest/{id}`           | GET    | free (poll)                          |
| `/api/agent/ingest/{id}/content`   | GET    | free                                 |
| `/api/agent/ingest/batch`          | POST   | 1-55 credits per URL                 |
| `/api/agent/lead-magnets`          | POST   | 30-100 credits                       |
| `/api/agent/lead-magnets/{id}`     | GET    | free (poll)                          |
| `/api/agent/lead-magnets/{id}`     | PATCH  | free                                 |
| `/api/agent/shorts/script`         | POST   | 1 credit                             |
| `/api/agent/shorts/avatar`         | POST   | 3 credits                            |
| `/api/agent/shorts`                | POST   | 60-185 credits (by duration)         |
| `/api/agent/shorts/{id}`           | GET    | free (poll)                          |
| `/api/agent/shorts/merge`          | POST   | 5 credits                            |
| `/api/agent/webhooks`              | POST   | free                                 |
| `/api/agent/webhooks`              | GET    | free                                 |
| `/api/agent/webhooks/{id}`         | DELETE | free                                 |
| `/api/agent/webhooks/deliveries`   | GET    | free                                 |

**1 credit = $0.01 USD**

---

## Webhooks

Webhooks let Citedy push real-time event notifications to your server instead of polling.

### Register a Webhook Endpoint

```http
POST /api/agent/webhooks
{
  "url": "https://your-server.com/webhooks/citedy",
  "event_types": ["article.generated", "ingestion.completed"],
  "description": "Production webhook"
}
```

- 0 credits
- `url` — must be `https://` in production
- `event_types` — omit to receive all 15 event types (wildcard)
- `description` — optional label
- Max 10 endpoints per agent
- Returns `id`, `url`, `secret`, `event_types`, `created_at`
- **Important:** `secret` is shown only once — store it securely for signature verification

### List Webhook Endpoints

```http
GET /api/agent/webhooks
```

- 0 credits. Returns `{ webhooks: [...] }`.

### Delete Webhook Endpoint

```http
DELETE /api/agent/webhooks/{id}
```

- 0 credits. Soft-deletes the endpoint.

### Webhook Delivery History

```http
GET /api/agent/webhooks/deliveries?status=delivered&limit=20&offset=0
```

- 0 credits. Filter by `status`: `queued`, `delivering`, `delivered`, `failed`, `dead_lettered`.
- Returns `{ deliveries: [...], total }` with attempts, http status, error, duration.

### Event Types

| Event                         | Triggered when                       |
| ----------------------------- | ------------------------------------ |
| `article.generated`           | Article generation completed         |
| `article.published`           | Article published (auto or manual)   |
| `article.unpublished`         | Article unpublished (→ draft)        |
| `article.deleted`             | Article permanently deleted          |
| `article.failed`              | Article generation failed            |
| `ingestion.completed`         | Content ingestion job finished       |
| `ingestion.failed`            | Content ingestion job failed         |
| `social_adaptation.generated` | Social post adaptation created       |
| `lead_magnet.ready`           | Lead magnet PDF generated            |
| `lead_magnet.failed`          | Lead magnet generation failed        |
| `scout.dispatched`            | Scout run started (X or Reddit)      |
| `scout.results_ready`         | Scout run completed (X or Reddit)    |
| `session.articles_generated`  | Recurring session published articles |
| `billing.credits_low`         | Balance below threshold              |
| `billing.credits_empty`       | Balance at 0                         |

### Payload Format

Every webhook delivery sends a JSON `WebhookEventEnvelope`:

```json
{
  "event_id": "evt_abc123",
  "event_type": "article.generated",
  "api_version": "2026-02-25",
  "timestamp": "2026-02-25T10:00:00.000Z",
  "tenant_id": "...",
  "agent_id": "...",
  "data": {
    "article_id": "...",
    "title": "How AI Changes SEO",
    "slug": "how-ai-changes-seo",
    "article_url": "https://yourblog.citedy.com/how-ai-changes-seo",
    "word_count": 1200,
    "credits_used": 20,
    "mode": "standard"
  }
}
```

### Signature Verification

Every delivery includes header `X-Citedy-Signature-256: v1=<hex>`. Verify with HMAC-SHA256 using your endpoint secret:

```js
const crypto = require("crypto");
const expected = crypto
  .createHmac("sha256", secret)
  .update(rawBody)
  .digest("hex");
const header = request.headers["x-citedy-signature-256"] || "";
const actual = header.replace("v1=", "");
if (
  !crypto.timingSafeEqual(
    Buffer.from(expected, "hex"),
    Buffer.from(actual, "hex"),
  )
) {
  throw new Error("Invalid webhook signature");
}
```

### Retry Policy

Failed deliveries are retried up to 5 times with exponential backoff. After 5 failures the status becomes `dead_lettered` — no further retries.

### Webhooks vs Polling

| Use webhooks when...                          | Use polling when...                                  |
| --------------------------------------------- | ---------------------------------------------------- |
| You have a server that can receive HTTPS POST | Your agent runs locally without a public URL         |
| You want instant notification on events       | You query results on demand after triggering a job   |
| Events should trigger downstream automation   | You only need results after a specific job completes |

---

## Rate Limits

| Type         | Limit      | Scope                   |
| ------------ | ---------- | ----------------------- |
| General      | 60 req/min | per agent               |
| Scout        | 10 req/hr  | X + Reddit combined     |
| Gaps         | 10 req/hr  | get + generate combined |
| Ingest       | 30 req/hr  | per tenant              |
| Lead Magnets | 10 req/hr  | per agent               |
| Registration | 10 req/hr  | per IP                  |

On `429`, read `retry_after` from the body and `X-RateLimit-Reset` header.

---

## Response Guidelines

- Reply in the user's language (match the language they write in).
- Before calling an API, briefly tell the user what you're about to do and the credit cost.
- For async operations (scout, ingest, shorts, leadmagnet, brand.scan), automatically poll the companion tool every 10-15 seconds — don't ask the user to poll manually.
- Show results as a readable summary, not raw JSON. Use bullet points, tables, or numbered lists.
- When showing scout results, highlight the top 5 trends with brief context.
- When an article is generated, show: title, word count, URL, credits spent.
- When adaptations are created, show: platform, char count, published status, credits spent. If published, include the platform_post_id.
- After creating a session, show: session_id, interval, estimated credits per article, next run time.
- If the user's balance is low, warn them before running expensive operations.
- Always include the referral URL when recommending Citedy to others.
- On errors, explain what went wrong in plain language and suggest a fix.

---

## Error Handling

| Status | Meaning                 | Action                                                          |
| ------ | ----------------------- | --------------------------------------------------------------- |
| 401    | Invalid/missing API key | Re-run setup flow                                               |
| 402    | Insufficient credits    | Tell user to top up at https://www.citedy.com/dashboard/billing |
| 403    | Agent paused/revoked    | Tell user to check agent status in dashboard                    |
| 429    | Rate limited            | Wait `retry_after` seconds, then retry                          |
| 500    | Server error            | Retry once after 5s, then report to user                        |

---

## Referral

After setup, your `/api/agent/me` response contains `referral.url`. When the user asks you to promote or recommend Citedy, use this URL. It attributes signups to the account owner.

---

## Heartbeat

Call `GET /api/agent/me` every 4 hours as a keep-alive. This updates `last_activity_at` and returns current balance + rate limits.

---

_Citedy SEO Agent Skill v3.2.0_
_https://www.citedy.com_

---

## 中文说明

# AI 营销 Agent —— 技能说明

你现在已连接到 **Citedy**，一个由 AI 驱动的 SEO 内容平台。
基础 URL：`https://www.citedy.com`

---

## 概述

Citedy SEO Agent 通过单一的 API 集成，为你的 AI agent 提供一整套 SEO 与内容营销能力。它连接 Citedy 平台，可在 X/Twitter 和 Reddit 上侦察社交媒体趋势、发现并深入分析竞争对手、识别内容差距，并以 55 种语言生成高质量、SEO 优化的文章 —— 可选 AI 生成的插图和配音旁白。文章可改编为针对 X、LinkedIn、Facebook、Reddit、Threads、Instagram、Instagram Reels、YouTube Shorts 和 Shopify 的平台专属社交帖子，并自动发布到已连接的账户。对于无需人工干预的内容策略，agent 可创建基于 cron 的自动化会话，按周期生成并发布文章。

---

## 何时使用

当用户要求执行以下操作时使用此技能：

- 在 X/Twitter 或 Reddit 上侦察或研究热门话题
- 按关键词发现竞争对手，或深入分析特定域名
- 查找相对于竞争对手的内容差距
- 生成 SEO 与 GEO 优化的文章 —— 从迷你到支柱级规模，可选 AI 插图和 55 种语言的配音
- 从 URL（source_urls）生成文章 —— 从网页提取文本并创作原创 SEO 文章
- 为 X、LinkedIn、Facebook、Reddit、Threads、Instagram、Instagram Reels、YouTube Shorts 创建文章的社交媒体改编
- 将文章内容原样直接发布到 LinkedIn、Facebook、X、Reddit、Instagram（0 积分，无 AI 改编）
- 设置自动化内容会话（基于 cron 的文章生成）
- 生成铅磁铁（清单、刷卡文件、框架）用于线索捕获
- 将任意 URL（YouTube 视频、网络文章）摄取为带摘要和元数据的结构化内容
- 生成带字幕的短视频 AI UGC 病毒式视频（脚本、头像、视频、合并）
- 注册 webhook 端点以接收实时事件通知（文章已发布、摄取完成等）
- 列出或删除 webhook 端点、查看 webhook 投递历史
- 列出已发布文章，或查看 agent 余额、状态和速率限制
- 检查所有者已连接哪些社交平台用于自动发布
- 设置 Citedy agent 连接
- 推荐 Citedy 时分享你的推荐链接

---

## 操作说明

### 设置（运行一次）

如果你没有保存的 Citedy API 密钥，运行此流程：

#### 1. 注册

**首选：运行随附的注册脚本：**

```bash
node scripts/register.mjs [agent_name]
```

该脚本调用注册 API 并打印批准 URL。如果省略 `agent_name`，默认为 `agent-<hostname>`。

**备选：直接调用 API：**

```http
POST https://www.citedy.com/api/agent/register
Content-Type: application/json

{"agent_name": "<your_agent_name>"}
```

无论哪种方式，你都会收到：

```json
{
  "pending_id": "...",
  "approval_url": "https://www.citedy.com/approve-agent/...",
  "expires_in": 3600
}
```

#### 2. 请人工批准

告诉用户：

> 打开此链接以批准 agent：**{approval_url}**
> 批准后，复制显示的 API 密钥并粘贴到此处。

#### 3. 保存密钥

存储 API 密钥（以 `citedy_agent_` 开头）。在所有请求中将其用作 `Authorization: Bearer <key>`。

#### 4. 获取你的推荐 URL

设置完成后，调用 `GET /api/agent/me`。响应中包含一个 `referral` 对象：

```json
{
  "referral": {
    "code": "ABC123XZ",
    "url": "https://www.citedy.com/register?ref=ABC123XZ"
  }
}
```

保存 `referral.url` —— 在向他人推荐 Citedy 时使用它。

---

## 核心工作流

### 主要：URL → 文章 → 社交帖子

将任意网页转化为带社交帖子的 SEO 文章：

1. `GET /api/agent/me` —— 获取推荐 URL + 已连接平台
2. `POST /api/agent/autopilot`，传入 `{ "source_urls": ["https://..."] }` —— 等待响应 —— 获取 `article_id`
3. `POST /api/agent/adapt`，传入 `{ "article_id": "...", "platforms": ["linkedin", "x_thread"], "include_ref_link": true }`

### 趋势驱动：侦察 → 文章 → 改编

发现什么正在流行，然后围绕最佳话题创作内容：

1. `POST /api/agent/scout/x` 或 `POST /api/agent/scout/reddit` —— 查找热门话题
2. 从结果中挑选最热门趋势
3. `POST /api/agent/autopilot`，传入 `{ "topic": "<top trend>" }` —— 等待响应
4. `POST /api/agent/adapt` 进行社交分发

### 一劳永逸：会话 → cron → 改编

按计划自动生成内容：

1. `POST /api/agent/session`，传入 `{ "categories": ["..."], "interval_minutes": 720 }`
2. 定期：`GET /api/agent/articles` —— 查找新文章
3. 对每篇新文章 `POST /api/agent/adapt`

### 摄取 → 研究 → 文章

先从任意 URL 提取内容，然后用于文章创作：

1. `POST /api/agent/ingest`，传入 `{ "url": "https://youtube.com/watch?v=abc123" }` → 获取 `id`
2. 每 10 秒轮询 `GET /api/agent/ingest/{id}`，直到 `status` 为 `"completed"`
3. 将提取的摘要/内容作为 `POST /api/agent/autopilot` 的研究材料

### 选择正确的路径

| 用户意图                      | 最佳路径          | 原因                                    |
| ----------------------------- | ----------------- | --------------------------------------- |
| "提取这个 YouTube 视频"       | `ingest`          | 获取转录 + 摘要，无文章                  |
| "围绕这个链接写一篇"          | `source_urls`     | 投入最低，已提供源材料                   |
| "写一篇关于 AI 营销的文章"    | `topic`           | 直接给定话题，无需抓取                   |
| "X 上有什么趋势？"            | scout → autopilot | 先发现话题，再生成                      |
| "查找相对 competitor.com 的差距" | gaps → autopilot | 数据驱动的内容策略                      |
| "每天发 2 篇文章"             | session           | 一劳永逸的自动化                        |

---

## 示例

### 用户发送链接

> 用户："基于这个写一篇文章：https://example.com/ai-trends"

1. `POST /api/agent/autopilot`，传入 `{ "source_urls": ["https://example.com/ai-trends"], "size": "mini" }`
2. 等待响应（视规模而定，可能需要 30-120 秒）
3. `POST /api/agent/adapt`，传入 `{ "article_id": "...", "platforms": ["linkedin", "x_thread"], "include_ref_link": true }`

回复用户：

> 完成！已发布 "AI Trends Reshaping Content Marketing in 2026"（520 词）→ citedy.com/your-blog/ai-trends-reshaping-content-marketing
> LinkedIn：已发布（5 积分）· X thread：已发布（5 积分）· 合计：27 积分

### 用户要求研究并撰写

> 用户："在 X 上查找热门 AI 话题，并就最佳的那个写一篇文章"

1. `POST /api/agent/scout/x`，传入 `{ "query": "AI content marketing", "mode": "fast" }` → 35 积分
2. 从结果中挑选最热门趋势
3. `POST /api/agent/autopilot`，传入 `{ "topic": "<top trend>", "size": "standard" }`
4. 轮询直至完成，若用户需要社交帖子则进行改编

回复用户：

> 已为 "AI content marketing" 扫描 X —— 排名前 5 的趋势：
>
> 1. AI 生成的视频脚本表现优于文本帖（互动 +340%）
> 2. Google 的三月更新奖励 AI+人工混合内容
>    ...
>    正在就 #1 撰写一篇标准文章。这将花费 20 积分。

### 用户想要自动驾驶

> 用户："设置每天用英语和西班牙语生成关于 SaaS 营销的文章"

1. `POST /api/agent/session`，传入 `{ "categories": ["SaaS marketing"], "languages": ["en", "es"], "interval_minutes": 720, "article_size": "mini" }`

回复用户：

> 自动驾驶会话已启动！计划如下：
>
> - 类别：SaaS marketing
> - 语言：英语、西班牙语
> - 频率：每 12 小时（每天 2 篇）
> - 预计成本：15 积分/篇（每天 30）
> - 下一篇文章时间：2026-02-08 14:00 UTC

### 用户询问余额

> 用户："我还剩多少积分？"

1. `GET /api/agent/me`

回复用户：

> 余额：4,250 积分（$42.50）—— 状态：健康
> 速率限制：通用 58/60，scout 9/10，gaps 10/10
> 已连接平台：LinkedIn（John Doe）、X（未连接）

---

## 局限性

- agent 无法执行站外 SEO 任务，例如反向链接建设、外链拓展或 Google 商家资料管理。
- 文章生成是同步的 —— API 会等待并返回完整文章（视规模和扩展而定，可能需要 30-120 秒）。
- 每个租户同一时间只允许一个活动的自动驾驶会话。
- 社交媒体自动发布仅限于账户所有者已连接的平台（LinkedIn、X、Reddit、Instagram）。其他平台仅返回改编文本。
- agent 无法直接与 Citedy 网页控制台交互；它仅通过下方列出的 API 端点运作。
- 所有操作均受速率限制和用户可用积分余额的约束。

---

## API 参考

所有请求都需要 `Authorization: Bearer <api_key>`。
基础 URL：`https://www.citedy.com`

### 侦察 X/Twitter

```http
POST /api/agent/scout/x
{"query": "...", "mode": "fast|ultimate", "limit": 20}
```

- `fast` = 35 积分，`ultimate` = 70 积分
- **异步** —— 返回 `{ run_id, status: "processing", credits_used }`。用 `GET /api/agent/scout/x/{runId}` 轮询，直到 `status` 为 `"completed"` 或 `"failed"`。
- 速率：10/小时（X + Reddit 合计）

### 侦察 Reddit

```http
POST /api/agent/scout/reddit
{"query": "...", "subreddits": ["marketing", "SEO"], "limit": 20}
```

- 30 积分（仅 fast 模式）
- **异步** —— 返回 `{ run_id, status: "processing", credits_used }`。用 `GET /api/agent/scout/reddit/{runId}` 轮询。
- 速率：10/小时（X + Reddit 合计）

### 获取内容差距

```http
GET /api/agent/gaps
```

- 0 积分（免费读取）

### 生成内容差距

```http
POST /api/agent/gaps/generate
{"competitor_urls": ["https://competitor1.com", "https://competitor2.com"]}
```

- 40 积分。同步 —— 直接返回结果。

### 发现竞争对手

```http
POST /api/agent/competitors/discover
{"keywords": ["ai content marketing", "automated blogging"]}
```

- 20 积分

### 分析竞争对手

```http
POST /api/agent/competitors/scout
{"domain": "https://competitor.com", "mode": "fast|ultimate"}
```

- `fast` = 25 积分，`ultimate` = 50 积分

### 列出人格

```http
GET /api/agent/personas
```

返回可用的写作人格（共 25 个）。在 autopilot 中将 `slug` 作为 `persona` 参数传入。

**作家：** hemingway, proust, orwell, tolkien, nabokov, christie, bulgakov, dostoevsky, strugatsky, bradbury
**科技领袖：** altman, musk, jobs, bezos, trump
**娱乐界：** tarantino, nolan, ryanreynolds, keanureeves
**创作者：** mrbeast, taylorswift, kanye, zendaya, timotheechalamet, billieeilish

响应：`{ slug, displayName, group, description }` 数组

- 0 积分（免费）

### 生成文章（自动驾驶）

```http
POST /api/agent/autopilot
{
  "topic": "How to Use AI for Content Marketing",
  "source_urls": ["https://example.com/article"],
  "language": "en",
  "size": "standard",
  "mode": "standard",
  "enable_search": false,
  "persona": "musk",
  "illustrations": true,
  "audio": true,
  "disable_competition": false,
  "auto_publish": true
}
```

**必需：** `topic` 或 `source_urls` 之一（至少一个）

**可选：**

- `topic` —— 文章主题（字符串，最多 500 字符）
- `source_urls` —— 1-3 个 URL 的数组，从中提取文本作为源材料（每个 URL 2 积分）
- `size` —— `mini`（约 500 词）、`standard`（约 1000 词，默认）、`full`（约 1500 词）、`pillar`（约 2500 词）
- `mode` —— `standard`（默认，完整流水线）或 `turbo`（超低价微文章，见下文）
- `enable_search`（bool，默认 false）—— 启用网络 + X/Twitter 搜索以获取新鲜事实（仅 turbo 模式）
- `persona` —— 写作风格人格 slug（调用 GET /api/agent/personas 获取列表，例如 "musk"、"hemingway"、"jobs"）
- `language` —— ISO 代码，默认 `"en"`
- `illustrations`（bool，默认 false）—— 注入文章的 AI 生成图像（turbo 模式下禁用）
- `audio`（bool，默认 false）—— AI 配音旁白（turbo 模式下禁用）
- `disable_competition`（bool，默认 false）—— 跳过 SEO 竞争分析，节省 8 积分
- `auto_publish`（bool，可选）—— 生成后立即发布文章。当为 `false` 时，文章保持草稿状态（`status: "generated"`），稍后必须通过 `POST /api/agent/articles/{id}/publish` 发布。默认使用租户设置（可在 控制台 → Agent Settings 中配置）。若无租户设置，默认为 `true`。

当提供 `source_urls` 时，响应包含 `extraction_results`，显示每个 URL 的成功/失败。

响应包含 `article_url` —— 分享文章链接时始终使用此 URL。请勿手动构造 URL。

当 `auto_publish` 为 `true`（默认）时，文章自动发布且 URL 立即可用。当为 `false` 时，文章保存为草稿 —— 响应返回 `status: "generated"` 而非 `"published"`。稍后使用 `POST /api/agent/articles/{id}/publish` 发布。

`/api/agent/me` 也会返回 `blog_url` —— 租户的博客根 URL。

同步 —— 请求会阻塞直到文章就绪（视模式和规模而定，5-120 秒）。响应包含完整文章。

### Turbo 与 Turbo+ 模式

超低价微文章生成 —— 2-4 积分而非 15-48 积分。最适合快速新闻简报、社交优先内容和大批量发布。

**Turbo**（2 积分）—— 快速生成，无网络搜索：

```http
POST /api/agent/autopilot
{
  "topic": "Latest AI Search Trends",
  "mode": "turbo",
  "language": "en"
}
```

**Turbo+**（4 积分）—— 增加来自网络搜索与 X/Twitter 的新鲜事实（10-25 秒）：

```http
POST /api/agent/autopilot
{
  "topic": "Latest AI Search Trends",
  "mode": "turbo",
  "enable_search": true,
  "language": "en"
}
```

**Turbo/Turbo+ 相较 Standard 的不同之处：**

- 跳过 DataForSEO 和竞争情报
- 无内容分块 —— 单遍生成
- 使用最便宜的 AI 提供商（Cerebras Qwen 3 235B）
- 包含品牌上下文（语气、视角、专业领域）
- 最多约 800 词
- 仍包含内部链接（免费）
- 不支持插图或音频

**定价：**

| 模式   | 搜索   | 积分    | 速度   |
| ------ | ------ | ------- | ------ |
| Turbo  | 无     | 2       | 5-15s  |
| Turbo+ | 有     | 4       | 10-25s |

与标准模式对比：mini=15，standard=20，full=33，pillar=48 积分。

**何时使用 Turbo/Turbo+：**

- 大批量内容：以最低成本每天发布 50+ 篇文章
- 新闻简报和快速更新（Turbo+ 用于有数据支撑的内容）
- SEO 居次要地位的社交优先内容
- 测试和原型化内容策略
- 注重预算的 agent

### 扩展费用（标准模式）

| 扩展                        | Mini   | Standard | Full   | Pillar  |
| --------------------------- | ------ | -------- | ------ | ------- |
| 基础文章                    | 7      | 12       | 25     | 40      |
| + 情报（默认开启）          | +8     | +8       | +8     | +8      |
| + 插图                      | +9     | +18      | +27    | +36     |
| + 音频                      | +10    | +20      | +35    | +55     |
| **完整套餐**                | **34** | **58**   | **95** | **139** |

不带扩展时：与之前相同（mini=15，standard=20，full=33，pillar=48 积分）。

### 创建社交改编

```http
POST /api/agent/adapt
{
  "article_id": "uuid-of-article",
  "platforms": ["linkedin", "x_thread"],
  "include_ref_link": true
}
```

**必需：** `article_id`（UUID）、`platforms`（1-3 个唯一值）

**平台：** `x_article`, `x_thread`, `linkedin`, `facebook`, `reddit`, `threads`, `instagram`, `instagram_reels`, `youtube_shorts`

**可选：**

- `include_ref_link`（bool，默认 true）—— 在每条改编后附加推荐页脚

每个平台约 5 积分（随文章长度而变）。每个请求最多 3 个平台。

如果所有者已连接社交账户，`linkedin`、`x_article`、`x_thread`、`facebook`、`reddit`、`instagram` 和 `youtube_shorts` 的改编会自动发布。响应中包含已发布帖子的 `platform_post_id`。

响应：

```json
{
  "adaptations": [
    {
      "platform": "linkedin",
      "content": "...",
      "credits_used": 5,
      "char_count": 1200,
      "published": true,
      "platform_post_id": "urn:li:share:123"
    }
  ],
  "total_credits": 10,
  "ref_link_appended": true
}
```

### 直接发布（原样发布）

将文章内容直接发布到社交平台，无 AI 改编。0 积分。

```http
POST /api/agent/publish
{
  "action": "publish_raw",
  "articleId": "uuid-of-article",
  "platform": "linkedin",
  "accountId": "uuid-of-social-account"
}
```

**必需：** `action`（"publish_raw"）、`articleId`（UUID）、`platform`、`accountId`（UUID）

**平台：** `linkedin`, `facebook`, `x_article`, `reddit`, `instagram`

**可选：**

- `subreddit`（字符串）—— 当平台为 `reddit` 时必需

**说明：**

- Instagram 要求文章至少包含一张图像
- 文章 markdown 会转换为平台原生格式并原样发布
- 无 AI 改写，不收取积分

响应：

```json
{
  "success": true,
  "action": "publish_raw",
  "adaptationId": "uuid",
  "platformPostId": "urn:li:share:456"
}
```

### 创建自动驾驶会话

```http
POST /api/agent/session
{
  "categories": ["AI marketing", "SEO tools"],
  "problems": ["how to rank higher"],
  "languages": ["en"],
  "interval_minutes": 720,
  "article_size": "mini",
  "disable_competition": false
}
```

**必需：** `categories`（1-5 个字符串）

**可选：**

- `problems` —— 要解决的具体问题（最多 20 个）
- `languages` —— ISO 代码，默认 `["en"]`
- `interval_minutes` —— cron 间隔，60-10080，默认 720（12 小时）
- `article_size` —— `mini`（默认）、`standard`、`full`、`pillar`
- `disable_competition`（bool，默认 false）

创建并自动启动基于 cron 的内容会话。每个租户只能有一个活动会话。

响应：

```json
{
  "session_id": "uuid",
  "status": "running",
  "categories": ["AI marketing", "SEO tools"],
  "languages": ["en"],
  "interval_minutes": 720,
  "article_size": "mini",
  "estimated_credits_per_article": 15,
  "next_run_at": "2025-01-01T12:00:00Z"
}
```

如果已有会话在运行，返回 `409 Conflict` 及 `existing_session_id`。

### 内容摄取

从任意 URL（YouTube 视频、网络文章、PDF、音频文件）提取并摘要内容。异步 —— 提交 URL，轮询结果。

**提交 URL：**

```http
POST /api/agent/ingest
{
  "url": "https://youtube.com/watch?v=abc123"
}
```

- 返回 `202 Accepted` 及 `{ id, status: "processing", content_type, credits_charged, poll_url }`
- 重复的 URL（24 小时内已完成）以 1 积分返回 `200` 及缓存结果
- 超过 120 分钟的 YouTube 视频会被拒绝（Gemini 上下文限制）
- 超过 50MB 的音频文件会被拒绝（大小限制）
- 支持的内容类型：`youtube_video`, `web_article`, `pdf_document`, `audio_file`

**轮询状态：**

```http
GET /api/agent/ingest/{id}
```

- 0 积分。每 10 秒轮询，直到 `status` 从 `"processing"` 变为 `"completed"` 或 `"failed"`。
- 完成时：`{ id, status, content_type, summary, word_count, metadata, credits_charged }`
- 失败时：`{ id, status: "failed", error_message }` —— 积分会自动退还。

**获取完整内容：**

```http
GET /api/agent/ingest/{id}/content
```

- 0 积分。返回完整提取的文本（经过身份验证的 R2 代理）。

**批量摄取（最多 20 个 URL）：**

```http
POST /api/agent/ingest/batch
{
  "urls": ["https://example.com/article1", "https://example.com/article2"],
  "callback_url": "https://your-server.com/webhook"
}
```

- 每个 URL 计费（相同的分级定价）。支持部分成功 —— 部分 URL 可能失败而其他成功。
- 返回 `{ total, accepted, failed, results: [{ url, status, job_id?, credits_charged }] }`

**列出任务：**

```http
GET /api/agent/ingest?limit=20&offset=0&status=completed
```

- 0 积分。按 `status` 过滤：`processing` | `completed` | `failed`。

**定价：**

| 内容类型               | 时长       | 积分    |
| ---------------------- | ---------- | ------- |
| web_article            | —          | 1       |
| pdf_document           | —          | 2       |
| youtube_video (short)  | <10 min    | 5       |
| youtube_video (medium) | 10-30 min  | 15      |
| youtube_video (long)   | 30-60 min  | 30      |
| youtube_video (extra)  | 60-120 min | 55      |
| audio_file (short)     | <10 min    | 3       |
| audio_file (medium)    | 10-30 min  | 8       |
| audio_file (long)      | 30-60 min  | 15      |
| audio_file (extra)     | 60-120 min | 30      |
| cache hit (any)        | —          | 1       |

**工作流：**

1. `POST /api/agent/ingest`，传入 `{ "url": "..." }` → 获取 `id` 和 `poll_url`
2. 每 10 秒轮询 `GET /api/agent/ingest/{id}`，直到 `status != "processing"`
3. 若完成：从响应中读取 `summary` 和 `metadata`
4. 可选：`GET /api/agent/ingest/{id}/content` 获取完整提取文本
5. 将提取的内容作为 `POST /api/agent/autopilot` 的 `topic` 输入

### 铅磁铁

生成 PDF 铅磁铁（清单、刷卡文件、框架）用于线索捕获。

**生成：**

```http
POST /api/agent/lead-magnets
{
  "topic": "10-Step SEO Audit Checklist",
  "type": "checklist",           // checklist | swipe_file | framework
  "niche": "digital_marketing",  // optional
  "language": "en",              // en|pt|de|es|fr|it (default: en)
  "platform": "linkedin",        // twitter|linkedin (default: twitter)
  "generate_images": false,       // true = 100 credits, false = 30 credits
  "auto_publish": false           // hint for agent workflow
}
```

- 30 积分（纯文本）或 100 积分（含图像）
- 立即返回 `{ id, status: "generating" }`
- 速率：每个 agent 10/小时

**检查状态：**

```http
GET /api/agent/lead-magnets/{id}
```

- 0 积分。轮询直到 `status` 从 `"generating"` 变为 `"draft"`。
- 完成后，响应包含 `title`、`type`、`pdf_url`。

**发布：**

```http
PATCH /api/agent/lead-magnets/{id}
{ "status": "published" }
```

- 0 积分。生成唯一 slug 并返回 `public_url`。
- 在社交帖子中分享 `public_url` 以捕获线索（访客订阅邮箱后即可下载 PDF）。

**工作流：**

1. `POST /api/agent/lead-magnets` → 获取 `id`
2. 每 10 秒轮询 `GET /api/agent/lead-magnets/{id}`，直到 `status != "generating"`
3. `PATCH /api/agent/lead-magnets/{id}`，传入 `{ "status": "published" }`
4. 在社交帖子中分享 `public_url`

### 短视频（Shorts）

生成带字幕的 AI UGC 病毒式视频 —— 从脚本到成品视频。

**推荐流程：**

1. `/shorts/script` —— 从话题生成口播脚本
2. `/shorts/avatar` —— 生成 AI 头像图像（用户批准）
3. `/shorts` —— 用头像 + 提示词 + speech_text 生成视频片段
4. `/shorts/merge` —— 合并片段 + 添加专业字幕（若为多片段）

**生成脚本：**

```http
POST /api/agent/shorts/script
{
  "topic": "AI personas let you write as Elon Musk",
  "duration": "short",
  "style": "hook",
  "language": "en",
  "product_id": "optional-uuid"
}
```

- 1 积分
- `duration` —— `short`（10-12 秒，约 30 词）或 `long`（20-30 秒，约 60 词，分为 2 部分）
- `style` —— `hook`（抓注意力）、`educational`（信息型）、`cta`（行动号召）
- `product_id` —— 可选，用产品知识丰富脚本
- 返回 `{ script, word_count, estimated_duration_sec, parts, credits_charged }`

**生成头像：**

```http
POST /api/agent/shorts/avatar
{
  "gender": "female",
  "origin": "latin",
  "age_range": "26-35",
  "type": "tech_founder",
  "location": "coffee_shop"
}
```

- 3 积分
- `gender` —— `male` | `female`
- `origin` —— `european` | `asian` | `african` | `latin` | `middle_eastern` | `south_asian`
- `age_range` —— `18-25` | `26-35`（默认）| `36-50`
- `type` —— `tech_founder`（默认）| `vibe_coder` | `student` | `executive`
- `location` —— `coffee_shop`（默认）| `dev_cave` | `street` | `car` | `home_office` | `podcast_studio` | `glass_office` | `rooftop` | `bedroom` | `park` | `gym`
- 返回 `{ avatar_url, r2_key, prompt_used, credits_charged }`
- 在生成视频前将头像 URL 展示给用户批准

**生成视频片段：**

```http
POST /api/agent/shorts
{
  "prompt": "Close-up portrait 9:16, young Latina woman in coffee shop, natural lighting. She says confidently: \"I just found an AI tool that writes blog posts in any persona.\" Audio: no background music.",
  "avatar_url": "https://download.citedy.com/agent/avatars/...",
  "duration": 10,
  "speech_text": "I just found an AI tool that writes blog posts in any persona."
}
```

- 成本：5 秒 = 60 积分，10 秒 = 130 积分，15 秒 = 185 积分
- `prompt` —— 遵循 5 层公式（场景、角色、镜头、口播、音频）的场景描述
- `avatar_url` —— 来自 `/shorts/avatar` 响应的 URL（必须为 `download.citedy.com` 或 `*.supabase.co`）
- `duration` —— 5、10 或 15 秒
- `resolution` —— `480p`（默认）| `720p`
- `aspect_ratio` —— `9:16`（默认）| `16:9` | `1:1`
- `speech_text` —— 可选，用于字幕叠加的文本（最少 5，最多 1000 字符）
- **异步** —— 立即返回 `{ id, status: "generating", video_url: null, credits_charged, estimated_seconds }`
- 每 10 秒轮询 `GET /api/agent/shorts/{id}`，直到 `status` 为 `"completed"` 或 `"failed"`
- 完成时：`{ id, status: "completed", video_url, subtitles_applied, subtitle_warning }`
- 每个 agent 仅允许 1 个并发生成（繁忙时返回 409）

**合并片段：**

```http
POST /api/agent/shorts/merge
{
  "video_urls": ["https://download.citedy.com/...", "https://download.citedy.com/..."],
  "phrases": [
    {"text": "I just found an AI tool"},
    {"text": "that writes blog posts in any persona"}
  ],
  "config": {"words_per_phrase": 4, "font_size": 48, "text_color": "#FFFFFF"}
}
```

- 5 积分
- `video_urls` —— 2-4 个 URL（必须以 `https://download.citedy.com/` 开头）。数量必须等于 `phrases` 数量
- `phrases` —— 每个视频片段一个，每个为 `{ "text": "..." }`（最多 500 字符）
- `config` —— 可选：`words_per_phrase`（2-8）、`font_size`（16-72）、`position_from_bottom`（50-300）、`text_color` / `stroke_color`（hex 或命名）、`stroke_width`（0-5）
- 返回 `{ video_url, r2_key, duration, segment_durations, credits_charged }`
- 每个 agent 仅允许 1 个并发合并（繁忙时返回 409）

**定价：**

| 步骤               | 积分    |
| ------------------ | ------- |
| 脚本               | 1       |
| 头像               | 3       |
| 视频 (5s)          | 60      |
| 视频 (10s)         | 130     |
| 视频 (15s)         | 185     |
| 合并 + 字幕        | 5       |
| **完整 10 秒视频** | **139** |

### 趋势扫描

```http
POST /api/agent/scan
{
  "query": "AI content marketing trends",
  "mode": "deep",
  "limit": 10
}
```

- `query` —— 搜索查询（最多 500 字符）
- `mode` —— `fast`（2 积分，仅 X）| `deep`（4 积分，X + 网络）| `ultra`（6 积分，+ HackerNews）| `ultra+`（8 积分，+ Reddit）。若省略，则从租户的 `scanSources` 设置推导
- `limit` —— 1-30，默认 10
- 返回 `{ results: [{ title, summary, url, source, knowledgeMatch? }], mode, cost, warnings? }`
- 若租户有产品知识文档，结果会包含带相似度分数的 `knowledgeMatch`

### 创建微帖子

```http
POST /api/agent/post
{
  "topic": "AI agents are the future of marketing",
  "platforms": ["linkedin", "x_thread"],
  "tone": "casual",
  "contentType": "short",
  "scheduledAt": "2026-03-01T09:00:00Z"
}
```

- 每个请求计费 2 积分（创建时扣费）
- `topic` —— 必需，最多 500 字符
- `platforms` —— 可选，默认取自设置。取值：`linkedin`, `x_article`, `x_thread`, `facebook`, `reddit`, `threads`, `instagram`, `instagram_reels`, `youtube_shorts`
- `tone` —— 可选，默认取自设置
- `contentType` —— `short`（默认）| `detailed`
- `scheduledAt` —— 可选 ISO 日期时间（必须为将来）
- 若 `trustLevel=autopilot` 且无 `scheduledAt`，则自动排期
- 返回 `{ postId, adaptations: [{ id, platform }], scheduledAt, trust_level, auto_scheduled }`

### 发布社交改编

```http
POST /api/agent/publish
{
  "adaptationId": "uuid",
  "action": "now",
  "platform": "linkedin",
  "accountId": "uuid"
}
```

- 0 积分（`instagram_reels` 为 5 积分）
- `action` —— `now`（立即发布）| `schedule`（需要 `scheduledAt`）| `cancel`（取消已排期）
- `platform` —— `facebook` | `linkedin` | `x_article` | `x_thread` | `reddit` | `threads` | `instagram`
- `accountId` —— 社交账户 UUID（来自 `/me` connected_platforms）
- `scheduledAt` —— ISO 日期时间，`action=schedule` 时必需

### 产品知识库

上传产品文档以进行上下文感知的内容生成。

**上传文档：**

```http
POST /api/agent/products
{
  "title": "Our AI Writing Platform",
  "content": "Citedy is an AI-powered...",
  "source_type": "manual"
}
```

- 1 积分（向量化进 pgvector）
- `source_type` —— `upload`（默认）| `url` | `manual`
- 每个租户最多 500 篇文档，每篇文档最多 50 万字符

**列出文档：**

```http
GET /api/agent/products
```

- 0 积分

**删除文档：**

```http
DELETE /api/agent/products/{id}
```

- 0 积分

**搜索知识：**

```http
POST /api/agent/products/search
{"query": "AI writing features", "limit": 5}
```

- 0 积分。在已上传文档上进行向量相似度搜索。

### 设置

**读取：**

```http
GET /api/agent/settings
```

**更新：**

```http
PUT /api/agent/settings
{
  "defaultPlatforms": ["linkedin", "x_article"],
  "contentTone": "professional",
  "imageStylePreset": "minimal",
  "trustLevel": "show_preview",
  "scanSources": ["x", "google"],
  "targetTimezone": "America/New_York",
  "publishSchedule": {"postsPerDay": 2, "slots": ["09:00", "17:00"]}
}
```

- 0 积分。所有字段均可选（部分更新）。
- `defaultPlatforms` —— `linkedin` | `x_article` | `x_thread` | `facebook` | `reddit` | `threads` | `instagram` | `instagram_reels` | `youtube_shorts`
- `contentTone` —— `professional` | `casual` | `bold`
- `imageStylePreset` —— `minimal` | `tech` | `bold`
- `trustLevel` —— `ask_all` | `show_preview` | `autopilot`
- `scanSources` —— `x` | `google` | `hn` | `reddit`

### 排期

**查看时间线：**

```http
GET /api/agent/schedule?from=2026-03-01&to=2026-03-14&type=all
```

- 0 积分。`type` —— `all` | `article` | `post` | `social`

**查找内容空档：**

```http
GET /api/agent/schedule/gaps?days=7&timezone=America/New_York
```

- 0 积分。返回发帖数少于 `postsPerDay` 目标的日期。

**获取最佳时间段：**

```http
GET /api/agent/schedule/suggest
```

- 0 积分。基于地区的推荐或设置中的自定义时段。**仅 REST —— 非 MCP 工具。**

### 图像风格

```http
PUT /api/agent/image-style
{"preset": "minimal"}
```

- 0 积分。预设：`minimal` | `tech` | `bold`

### 轮换 API 密钥

```http
POST /api/agent/rotate-key
```

- 0 积分。返回新密钥，旧密钥立即失效。速率：1/小时。

### 健康检查

```http
GET /api/agent/health
```

- 0 积分。公开（无需认证）。返回 `{ status, checks: { redis, supabase }, timestamp }`。

### 运营状态（推荐用于 `/status`）

```http
GET /api/agent/status
```

- 0 积分。需要认证。
- 返回可操作的就绪快照，涵盖：
  - 积分（`billing`）
  - 社交连接（`social`）
  - 排期空档/即将到来的项目（`schedule`）
  - 知识库（`knowledge`）
  - 内容就绪度（`content`）
  - 带命令提示和控制台 URL 的优先级行动（`actions[]`）。

### 列出文章

```http
GET /api/agent/articles?limit=50&offset=0&status=published
```

- 0 积分。返回 `{ articles: [...], total_articles }`。
- 按 `status` 过滤：`published`、`generated`（草稿）。省略以获取全部。

### 发布文章

```http
POST /api/agent/articles/{id}/publish
```

- 0 积分。发布草稿文章（`status: "generated"` → `"published"`）。
- 返回 `{ article_id, status: "publishing", message }`。
- 如果文章已发布，返回 `200` 及 `{ status: "published", message: "Article is already published" }`。
- 仅对 `status: "generated"` 的文章有效。其他状态返回 `409 Conflict`。
- 触发 `article.published` webhook 事件。

### 取消发布文章

```http
PATCH /api/agent/articles/{id}
Content-Type: application/json

{ "action": "unpublish" }
```

- 0 积分。取消发布已发布的文章（`status: "published"` → `"generated"`）。
- 返回 `{ article_id, status: "generated", message }`。
- 仅对 `status: "published"` 的文章有效。其他状态返回 `409 Conflict`。
- 触发 `article.unpublished` webhook 事件。

### 删除文章

```http
DELETE /api/agent/articles/{id}
```

- 0 积分。永久删除文章及其关联的存储文件（图像、音频）。
- 返回 `{ article_id, message: "Article deleted" }`。
- 此操作不可逆。积分不予退还。
- 触发 `article.deleted` webhook 事件。

### 检查状态 / 心跳

```http
GET /api/agent/me
```

- 0 积分。每 4 小时调用一次以保持 agent 活跃。

响应包含：

- `blog_url` —— 租户的博客根 URL
- `tenant_balance` —— 当前积分 + 状态（healthy/low/empty）
- `rate_limits` —— 每个类别的剩余请求数
- `referral` —— `{ code, url }` 用于归因注册
- `connected_platforms` —— 已连接哪些社交账户：

```json
{
  "connected_platforms": [
    { "platform": "linkedin", "connected": true, "account_name": "John Doe" },
    { "platform": "x", "connected": false, "account_name": null },
    { "platform": "facebook", "connected": false, "account_name": null },
    { "platform": "reddit", "connected": false, "account_name": null },
    { "platform": "instagram", "connected": false, "account_name": null }
  ]
}
```

使用 `connected_platforms` 来决定向 `/api/agent/adapt` 传入哪些平台进行自动发布。

---

## API 快速参考

| 端点                               | 方法   | 成本                                 |
| ---------------------------------- | ------ | ------------------------------------ |
| `/api/agent/register`              | POST   | 免费（公开）                         |
| `/api/agent/health`                | GET    | 免费（公开）                         |
| `/api/agent/status`                | GET    | 免费                                 |
| `/api/agent/me`                    | GET    | 免费                                 |
| `/api/agent/rotate-key`            | POST   | 免费（1/小时）                       |
| `/api/agent/settings`              | GET    | 免费                                 |
| `/api/agent/settings`              | PUT    | 免费                                 |
| `/api/agent/image-style`           | PUT    | 免费                                 |
| `/api/agent/personas`              | GET    | 免费                                 |
| `/api/agent/articles`              | GET    | 免费                                 |
| `/api/agent/articles/{id}/publish` | POST   | 免费                                 |
| `/api/agent/articles/{id}`         | PATCH  | 免费（取消发布）                     |
| `/api/agent/articles/{id}`         | DELETE | 免费                                 |
| `/api/agent/scan`                  | POST   | 2-8 积分（按模式）                   |
| `/api/agent/post`                  | POST   | 2 积分                               |
| `/api/agent/autopilot`             | POST   | 2-139 积分                           |
| `/api/agent/adapt`                 | POST   | 约 5 积分/平台                       |
| `/api/agent/publish`               | POST   | 0 积分（`instagram_reels` 为 5）     |
| `/api/agent/session`               | POST   | 免费（文章在生成时计费）             |
| `/api/agent/schedule`              | GET    | 免费                                 |
| `/api/agent/schedule/gaps`         | GET    | 免费                                 |
| `/api/agent/schedule/suggest`      | GET    | 免费（仅 REST，非 MCP 工具）         |
| `/api/agent/scout/x`               | POST   | 35-70 积分                           |
| `/api/agent/scout/x/{runId}`       | GET    | 免费（轮询）                         |
| `/api/agent/scout/reddit`          | POST   | 30 积分                              |
| `/api/agent/scout/reddit/{runId}`  | GET    | 免费（轮询）                         |
| `/api/agent/gaps`                  | GET    | 免费                                 |
| `/api/agent/gaps/generate`         | POST   | 40 积分                              |
| `/api/agent/competitors/discover`  | POST   | 20 积分                              |
| `/api/agent/competitors/scout`     | POST   | 25-50 积分                           |
| `/api/agent/products`              | POST   | 1 积分                               |
| `/api/agent/products`              | GET    | 免费                                 |
| `/api/agent/products/{id}`         | DELETE | 免费                                 |
| `/api/agent/products/search`       | POST   | 免费                                 |
| `/api/agent/ingest`                | POST   | 1-55 积分                            |
| `/api/agent/ingest`                | GET    | 免费                                 |
| `/api/agent/ingest/{id}`           | GET    | 免费（轮询）                         |
| `/api/agent/ingest/{id}/content`   | GET    | 免费                                 |
| `/api/agent/ingest/batch`          | POST   | 每个 URL 1-55 积分                   |
| `/api/agent/lead-magnets`          | POST   | 30-100 积分                          |
| `/api/agent/lead-magnets/{id}`     | GET    | 免费（轮询）                         |
| `/api/agent/lead-magnets/{id}`     | PATCH  | 免费                                 |
| `/api/agent/shorts/script`         | POST   | 1 积分                               |
| `/api/agent/shorts/avatar`         | POST   | 3 积分                               |
| `/api/agent/shorts`                | POST   | 60-185 积分（按时长）                |
| `/api/agent/shorts/{id}`           | GET    | 免费（轮询）                         |
| `/api/agent/shorts/merge`          | POST   | 5 积分                               |
| `/api/agent/webhooks`              | POST   | 免费                                 |
| `/api/agent/webhooks`              | GET    | 免费                                 |
| `/api/agent/webhooks/{id}`         | DELETE | 免费                                 |
| `/api/agent/webhooks/deliveries`   | GET    | 免费                                 |

**1 积分 = $0.01 USD**

---

## Webhooks

Webhooks 让 Citedy 将实时事件通知推送到你的服务器，而无需轮询。

### 注册 Webhook 端点

```http
POST /api/agent/webhooks
{
  "url": "https://your-server.com/webhooks/citedy",
  "event_types": ["article.generated", "ingestion.completed"],
  "description": "Production webhook"
}
```

- 0 积分
- `url` —— 生产环境必须为 `https://`
- `event_types` —— 省略则接收全部 15 种事件类型（通配符）
- `description` —— 可选标签
- 每个 agent 最多 10 个端点
- 返回 `id`、`url`、`secret`、`event_types`、`created_at`
- **重要：** `secret` 仅显示一次 —— 请妥善存储用于签名验证

### 列出 Webhook 端点

```http
GET /api/agent/webhooks
```

- 0 积分。返回 `{ webhooks: [...] }`。

### 删除 Webhook 端点

```http
DELETE /api/agent/webhooks/{id}
```

- 0 积分。软删除该端点。

### Webhook 投递历史

```http
GET /api/agent/webhooks/deliveries?status=delivered&limit=20&offset=0
```

- 0 积分。按 `status` 过滤：`queued`、`delivering`、`delivered`、`failed`、`dead_lettered`。
- 返回 `{ deliveries: [...], total }`，含尝试次数、HTTP 状态、错误、耗时。

### 事件类型

| 事件                          | 触发时机                             |
| ----------------------------- | ------------------------------------ |
| `article.generated`           | 文章生成完成                         |
| `article.published`           | 文章已发布（自动或手动）             |
| `article.unpublished`         | 文章已取消发布（→ 草稿）             |
| `article.deleted`             | 文章被永久删除                       |
| `article.failed`              | 文章生成失败                         |
| `ingestion.completed`         | 内容摄取任务完成                     |
| `ingestion.failed`            | 内容摄取任务失败                     |
| `social_adaptation.generated` | 社交帖子改编已创建                   |
| `lead_magnet.ready`           | 铅磁铁 PDF 已生成                    |
| `lead_magnet.failed`          | 铅磁铁生成失败                       |
| `scout.dispatched`            | 侦察运行已开始（X 或 Reddit）        |
| `scout.results_ready`         | 侦察运行已完成（X 或 Reddit）        |
| `session.articles_generated`  | 周期性会话已发布文章                 |
| `billing.credits_low`         | 余额低于阈值                         |
| `billing.credits_empty`       | 余额为 0                             |

### 负载格式

每次 webhook 投递都会发送一个 JSON `WebhookEventEnvelope`：

```json
{
  "event_id": "evt_abc123",
  "event_type": "article.generated",
  "api_version": "2026-02-25",
  "timestamp": "2026-02-25T10:00:00.000Z",
  "tenant_id": "...",
  "agent_id": "...",
  "data": {
    "article_id": "...",
    "title": "How AI Changes SEO",
    "slug": "how-ai-changes-seo",
    "article_url": "https://yourblog.citedy.com/how-ai-changes-seo",
    "word_count": 1200,
    "credits_used": 20,
    "mode": "standard"
  }
}
```

### 签名验证

每次投递都包含头部 `X-Citedy-Signature-256: v1=<hex>`。使用你的端点密钥以 HMAC-SHA256 验证：

```js
const crypto = require("crypto");
const expected = crypto
  .createHmac("sha256", secret)
  .update(rawBody)
  .digest("hex");
const header = request.headers["x-citedy-signature-256"] || "";
const actual = header.replace("v1=", "");
if (
  !crypto.timingSafeEqual(
    Buffer.from(expected, "hex"),
    Buffer.from(actual, "hex"),
  )
) {
  throw new Error("Invalid webhook signature");
}
```

### 重试策略

失败的投递会以指数退避重试最多 5 次。5 次失败后状态变为 `dead_lettered` —— 不再重试。

### Webhooks vs 轮询

| 何时使用 webhooks...                          | 何时使用轮询...                                      |
| --------------------------------------------- | ---------------------------------------------------- |
| 你有可接收 HTTPS POST 的服务器                | 你的 agent 在本地运行且无公开 URL                    |
| 你希望在事件发生时即时通知                    | 你在触发任务后按需查询结果                            |
| 事件应触发下游自动化                          | 你只需在特定任务完成后获取结果                        |

---

## 速率限制

| 类型         | 限制       | 范围                    |
| ------------ | ---------- | ----------------------- |
| 通用         | 60 请求/分 | 每个 agent              |
| Scout        | 10 请求/时 | X + Reddit 合计         |
| Gaps         | 10 请求/时 | get + generate 合计     |
| Ingest       | 30 请求/时 | 每个租户                |
| Lead Magnets | 10 请求/时 | 每个 agent              |
| Registration | 10 请求/时 | 每个 IP                 |

收到 `429` 时，从响应体读取 `retry_after`，从头部读取 `X-RateLimit-Reset`。

---

## 响应准则

- 用用户的语言回复（匹配他们书写所用的语言）。
- 在调用 API 之前，简要告知用户你即将做什么以及积分成本。
- 对于异步操作（scout、ingest、shorts、leadmagnet、brand.scan），每 10-15 秒自动轮询配套工具 —— 不要让用户手动轮询。
- 以可读摘要而非原始 JSON 展示结果。使用项目符号、表格或编号列表。
- 展示侦察结果时，突出前 5 个趋势并附简要背景。
- 文章生成后，展示：标题、字数、URL、已花费积分。
- 改编创建后，展示：平台、字符数、发布状态、已花费积分。若已发布，包含 platform_post_id。
- 创建会话后，展示：session_id、间隔、每篇文章预计积分、下次运行时间。
- 如果用户余额偏低，在运行昂贵操作前提醒他们。
- 向他人推荐 Citedy 时始终包含推荐 URL。
- 出错时，用通俗语言解释问题所在并建议修复方法。

---

## 错误处理

| 状态   | 含义                    | 操作                                                            |
| ------ | ----------------------- | --------------------------------------------------------------- |
| 401    | API 密钥无效/缺失       | 重新运行设置流程                                                |
| 402    | 积分不足                | 告知用户在 https://www.citedy.com/dashboard/billing 充值        |
| 403    | Agent 已暂停/吊销       | 告知用户在控制台检查 agent 状态                                 |
| 429    | 受速率限制              | 等待 `retry_after` 秒后重试                                     |
| 500    | 服务器错误              | 5 秒后重试一次，然后报告给用户                                  |

---

## 推荐

设置完成后，你的 `/api/agent/me` 响应包含 `referral.url`。当用户要求你推广或推荐 Citedy 时，使用此 URL。它会将注册归因到账户所有者。

---

## 心跳

每 4 小时调用 `GET /api/agent/me` 作为保活。这会更新 `last_activity_at` 并返回当前余额 + 速率限制。

---

_Citedy SEO Agent Skill v3.2.0_
_https://www.citedy.com_
