---
name: aeo-prompt-research-free
description: |
  了解哪些 AI 提示和主题对于品牌的答案引擎优化 (AEO) 很重要
  仅使用免费工具。抓取网站，分析品牌定位，生成优先级
  提示人们询问人工智能助手，并审核现有的内容覆盖范围——所有这些都无需付费 API。
  当用户想要进行以下操作时使用：查找人们向 AI 询问有关其行业的哪些问题、发现 AEO
  机会、内容创建的研究提示、审核网站的 AI 可见性或构建
  AEO 内容策略。无需 API 密钥 — 使用 web_fetch、web_search（免费套餐）和
  仅 LLM 推理。
description_en: "Understand which AI prompts and topics matter for a brand's Answer Engine Optimization (AEO) using only free tools. Crawl a website, analyze brand positioning, generate priority prompts people ask AI assistants, and audit existing content coverage—all without paid API. Use when users want to: find what questions people ask AI about their industry, discover AEO opportunities, research prompts for content creation, audit a website's AI visibility, or build an AEO content strategy. No API key required—uses web_fetch, web_search (free tier), and LLM reasoning only."
description_ar: "تعرّف على أي مطالبات ومواضيع الذكاء الاصطناعي مهمة لتحسين محرك الإجابة (AEO) للعلامة التجارية باستخدام أدوات مجانية فقط. اجلب الموقع، حلل تموضع العلامة التجارية، ولّد مطالبات ذات أولوية يسألها الناس لمساعدي الذكاء الاصطناعي، وراجع تغطية المحتوى الحالية — كل ذلك دون API مدفوع. يُستخدم عندما يريد المستخدم: معرفة الأسئلة التي يطرحها الناس على الذكاء الاصطناعي حول صناعتهم، اكتشاف فرص AEO، مطالبات بحثية لإنشاء المحتوى، مراجعة ظهور الموقع في الذكاء الاصطناعي أو بناء استراتيجية محتوى AEO. لا حاجة لمفتاح API — استخدم web_fetch وweb_search (الخطة المجانية) واستنتاج LLM فقط."
description_ms: "Ketahui gesaan dan tema AI yang penting untuk pengoptimuman jawapan jenama (AEO) — guna alat percuma sahaja. Crawl laman web, analisis kedudukan jenama, jana gesaan keutamaan yang orang tanya kepada pembantu AI, dan audit liputan kandungan sedia ada — semuanya tanpa bayaran API. Gunakan apabila pengguna ingin: mencari soalan yang orang tanya kepada AI tentang industri mereka, menemui peluang AEO, gesaan penyelidikan untuk penciptaan kandungan, mengaudit keterlihatan AI laman web atau membina strategi kandungan AEO. Tiada kunci API diperlukan — guna web_fetch, web_search (pelan percuma) dan penaakulan LLM sahaja."
description_vi: "Tìm hiểu những gợi ý và chủ đề AI nào quan trọng để Công cụ tối ưu câu trả lời của thương hiệu (AEO). Chỉ dùng công cụ miễn phí. Thu thập trang web, phân tích định vị thương hiệu, tạo các gợi ý ưu tiên mà mọi người hỏi trợ lý AI, và đánh giá phạm vi nội dung hiện có — tất cả đều không cần trả phí API. Dùng khi người dùng muốn: tìm hiểu mọi người hỏi AI những câu gì về ngành của họ, phát hiện cơ hội AEO, gợi ý nghiên cứu để tạo nội dung, đánh giá khả năng hiển thị AI của trang web hoặc xây dựng chiến lược nội dung AEO. Không cần khóa API — dùng web_fetch, web_search (gói miễn phí) và chỉ suy luận LLM."

---

# AEO Prompt Research (Free)

> **Source:** [github.com/psyduckler/aeo-skills](https://github.com/psyduckler/aeo-skills/tree/main/aeo-prompt-research-free)
> **Part of:** [AEO Skills Suite](https://github.com/psyduckler/aeo-skills) — Prompt Research → [Content](https://github.com/psyduckler/aeo-skills/tree/main/aeo-content-free) → [Analytics](https://github.com/psyduckler/aeo-skills/tree/main/aeo-analytics-free)

Discover which prompts and topics matter for a brand's AI visibility — using zero paid APIs.

## Requirements

- `web_fetch` — crawl the target site
- `web_search` — Brave Search free tier (optional but recommended)
- LLM reasoning — the agent's own model does the heavy lifting

No API keys, no paid tools, no accounts needed.

## Workflow

### Input

The user provides:
- **Domain URL** (required) — e.g. `clearscope.io`
- **Niche/category** (optional) — e.g. "SEO software for content teams"
- **Competitors** (optional) — e.g. "Surfer SEO, MarketMuse, Frase"

### Step 1: Crawl the Site

Use `web_fetch` on key pages to understand the brand:

```
Pages to fetch (try each, skip 404s):
- / (homepage)
- /about or /about-us
- /pricing
- /products or /features or /services
- /blog (index only)
```

Alternatively, run `scripts/crawl_site.sh <domain>` for a batch crawl.

Extract from crawled content:
- Core product/service offering
- Target audience (industry, company size, persona)
- Key differentiators / value props
- Competitor mentions
- Content themes from blog titles

### Step 2: Discover the Topic Universe

Using the brand understanding, brainstorm topic categories. For methodology and category types, read `references/aeo-methodology.md`.

Core prompt categories to generate:
1. Problem-aware — "How do I solve [problem]?"
2. Solution-aware — "What tools exist for [category]?"
3. Comparison — "[Brand] vs [competitor]"
4. Best-of — "Best [category] for [use case]"
5. How-to — "How to [task the product helps with]"
6. Evaluation — "Is [brand] good for [need]?"
7. Industry — "[Industry] trends / best practices"

### Step 3: Generate Prompts

For each category, generate 5-15 specific prompts people would actually ask an AI assistant.

Guidelines:
- Write naturally — how people talk to ChatGPT, not how they Google
- Be specific — include context (company size, industry, use case)
- Vary intent — research, comparison, how-to, buying decision
- Avoid jargon-heavy or unrealistic prompts

### Step 4: Prioritize

Score each prompt (1-5) on:
- **Relevance** — How closely tied to the brand's core offering?
- **Volume potential** — How many people likely ask this?
- **Winability** — Can this brand realistically be the best answer?
- **Intent value** — Does this indicate buying/conversion intent?

Formula: `Priority = (Relevance × 2 + Volume + Winability + Intent) / 5`

Sort into Tier 1 (≥3.5), Tier 2 (2.5-3.4), Tier 3 (<2.5).

### Step 5: Audit Existing Coverage

For Tier 1 prompts, use `web_search` with `site:domain.com [topic keywords]` to check if content already exists.

Rate coverage:
- **Strong** — Dedicated page directly answers the prompt
- **Partial** — Related content exists but doesn't fully address it
- **None** — No relevant content found

### Step 6: Deliver Results

Output a structured report with:
1. Brand summary (2-3 sentences)
2. Prioritized prompt list with scores and coverage status
3. Content gap analysis (high-priority prompts with no coverage)
4. Top 5 recommended content pieces to create first

Use the output format from `references/aeo-methodology.md`.

## Tips for Better Results

- If `web_search` is unavailable, the skill still works — just skip the coverage audit or have the user manually check
- For competitor analysis, crawl competitor sites too and compare topic coverage
- Re-run quarterly — AI prompt trends shift as models and user behavior evolve
- The agent's own knowledge of the industry is a valid research input — use it
