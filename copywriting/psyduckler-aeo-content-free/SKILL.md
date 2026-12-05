---
name: aeo-content-free
description: |
  创建或刷新被 AI 助手引用的 AEO 优化内容（Gemini、ChatGPT、
  困惑）仅使用免费工具。两种模式：创建针对特定提示的新内容，
  或刷新现有内容以提高人工智能的引用价值。研究人工智能模型
  目前正在引用、构建有竞争力的摘要并生成值得引用的内容。
  当用户想要执行以下操作时使用：编写针对 AI 引用优化的内容、创建具有以下特点的文章：
  显示在 AI 答案中、刷新/更新现有内容以获得更好的 AI 可见性、构建
  答案引擎的权威内容，或无需付费工具即可生成 AEO 内容。
  无需 API 密钥 — 仅使用 web_fetch、web_search（免费套餐）和 LLM 推理。
  与 aeo-prompt-research-free 配对（确定要写什么；该技能
  处理如何写入或刷新它）。
description_en: "Create or refresh AEO-optimized content (Gemini, ChatGPT, Perplexity) referenced by AI assistants using only free tools. Two modes: create new content targeting a specific prompt, or refresh existing content to improve its AI citation value. Research what AI models currently cite, build competitive summaries, and generate citation-worthy content. Use when the user wants to: write content optimized for AI citations, create articles that appear in AI answers, refresh/update existing content for better AI visibility, build authoritative content for answer engines, or generate AEO content without paid tools. No API key required — uses only web_fetch, web_search (free tier), and LLM reasoning. Pairs with aeo-prompt-research-free (which determines what to write; this skill handles how to write or refresh it)."
description_ar: "إنشاء محتوى محسّن لـ AEO (Gemini وChatGPT وPerplexity) يُستشهد به مساعدو AI باستخدام أدوات مجانية فقط. وضعان: إنشاء محتوى جديد يستهدف مطالبة محددة، أو تحديث محتوى موجود لزيادة قيمته الاستشهادية للذكاء الاصطناعي. ابحث في نماذج AI التي تستشهد حاليًا، وابنِ ملخصات تنافسية وأنشئ محتوى جديرًا بالاستشهاد. يُستخدم عندما يريد المستخدم: كتابة محتوى محسّن للاستشهاد به من AI، أو إنشاء مقالات تظهر في إجابات AI، أو تحديث محتوى موجود لتحسين ظهوره في AI، أو بناء محتوى موثوق لمحركات الإجابات، أو توليد محتوى AEO دون أدوات مدفوعة. لا حاجة لمفتاح API — استخدم فقط web_fetch وweb_search (الخطة المجانية) واستدلال LLM. يُقرن مع aeo-prompt-research-free (لتحديد ما يجب كتابته؛ هذه المهارة تتولى كيفية كتابته أو تحديثه)."
description_ms: "Cipta atau segarkan kandungan dioptimumkan AEO yang dirujuk oleh pembantu AI (Gemini, ChatGPT, Perplexity) menggunakan alat percuma sahaja. Dua mod: cipta kandungan baharu untuk gesaan tertentu, atau segarkan kandungan sedia ada untuk meningkatkan nilai rujukan AI. Kaji model AI yang sedang dirujuk, bina ringkasan berdaya saing dan jana kandungan yang wajar dirujuk. Gunakan apabila pengguna mahu: menulis kandungan dioptimumkan untuk rujukan AI, mencipta artikel yang dipaparkan dalam jawapan AI, menyegarkan/mengemas kini kandungan sedia ada untuk keterlihatan AI yang lebih baik, membina kandungan berwibawa yang menjawab Enjin, atau menjana kandungan AEO tanpa alat berbayar. Tiada kunci API diperlukan — hanya guna web_fetch, web_search (pelan percuma) dan penaakulan LLM. Gandingkan dengan aeo-prompt-research-free (tentukan apa yang perlu ditulis; Kemahiran itu mengendalikan cara menulis atau menyegarkannya)."
description_vi: "Tạo hoặc làm mới nội dung tối ưu AEO được trợ lý AI trích dẫn (Gemini, ChatGPT, Perplexity) chỉ bằng công cụ miễn phí. Hai chế độ: tạo nội dung mới nhắm vào lời nhắc cụ thể, hoặc làm mới nội dung hiện có để tăng giá trị trích dẫn cho AI. Nghiên cứu các mô hình AI hiện đang trích dẫn gì, xây dựng tóm tắt cạnh tranh và tạo nội dung đáng trích dẫn. Dùng khi người dùng muốn: viết nội dung tối ưu cho trích dẫn AI, tạo bài viết có đặc điểm: hiển thị trong câu trả lời AI, làm mới/cập nhật nội dung hiện có để có hiển thị AI tốt hơn, xây dựng nội dung có thẩm quyền cho câu trả lời Công cụ, hoặc tạo nội dung AEO mà không cần công cụ trả phí. Không cần khóa API — chỉ dùng web_fetch, web_search (gói miễn phí) và suy luận LLM. Kết hợp với aeo-prompt-research-free (xác định viết gì; Kỹ năng xử lý cách viết hoặc làm mới nó)."

---

# AEO Content Skill (Free)

> **Source:** [github.com/psyduckler/aeo-skills](https://github.com/psyduckler/aeo-skills/tree/main/aeo-content-free)
> **Part of:** [AEO Skills Suite](https://github.com/psyduckler/aeo-skills) — [Prompt Research](https://github.com/psyduckler/aeo-skills/tree/main/aeo-prompt-research-free) → Content → [Analytics](https://github.com/psyduckler/aeo-skills/tree/main/aeo-analytics-free)

Create or refresh content that AI assistants want to cite — using zero paid APIs.

## Requirements

- `web_fetch` — analyze currently-cited sources and existing content
- `web_search` — find competing content (Brave free tier, optional)
- LLM reasoning — research, brief, draft, and evaluate

## Mode Detection

- **Create mode** — User provides a target prompt but no existing URL → write new content
- **Refresh mode** — User provides an existing page URL (+ optional target prompt) → audit and update

## Input

- **Target prompt** (required for create, optional for refresh) — the AI prompt this content should win
- **Brand/domain** (required) — who the content is for
- **Existing URL** (refresh mode) — the page to update
- **Topic context** (optional) — additional info about the brand's angle
- **Content type** (optional) — guide, comparison, how-to, explainer

---

## Create Mode Workflow

### Step 1: AI Landscape Research

Search the target prompt and close variants to understand the current answer landscape:

1. **Web search the exact prompt** — search engines show similar sources to what AI cites
2. **`web_fetch` the top 5-10 results** — these are the pages AI models draw from
3. **`web_search` for `"[topic]" site:reddit.com`** — find real user questions and discussions

For each top-ranking page, extract:
- Main points and structure
- Unique data, frameworks, or insights
- Gaps — what they miss or get wrong
- Freshness — when was it last updated?

### Step 2: Build the Content Brief

Use the template in `references/content-brief-template.md` to structure research.

Key decisions:
- **Mandatory topics** — every sub-topic the AI currently covers in its answer
- **Unique value angle** — what will this content add that no current source provides? (Most important decision.)
- **Content structure** — outline with H2/H3 headings that mirror question phrasing
- **Target specs** — word count, format, tone

### Step 3: Write Citation-Worthy Content

Draft following citation signals from `references/citation-signals.md`. Key principles:

- Lead each section with a direct, quotable 1-2 sentence answer
- Use descriptive headings that match question phrasing
- Include original data, frameworks, or expert perspective
- Name specific tools, companies, people, statistics
- Cover every sub-question the AI currently answers, then go deeper on 2-3 areas
- Cut fluff — every paragraph earns its place

### Step 4: Self-Evaluate

Before delivering, check the draft against currently-cited sources:

1. **Coverage** — addresses every topic the top sources cover?
2. **Depth** — goes deeper on at least 2-3 areas?
3. **Uniqueness** — offers something no current source has?
4. **Extractability** — AI can pull a direct answer from each section?
5. **Entity richness** — specific names, tools, numbers throughout?
6. **Freshness** — examples, data, references are current?

### Step 5: Deliver with Publishing Guidance

Output final content plus title, meta description (150-160 chars), and:
- Add publication date + author byline with credentials
- Ensure page is indexable (no noindex, no paywall)
- Add schema markup if applicable (FAQ, HowTo, Article)
- Internal link from existing related content
- Re-check target prompt in AI models 2-4 weeks after indexing

---

## Refresh Mode Workflow

### Step R0: Audit the Existing Page

Before any landscape research, analyze the current page:

1. **`web_fetch` the existing URL** — get the full content
2. Extract current structure: headings, topics covered, depth per section
3. Note: publication date, last updated date, author info
4. Check freshness: outdated stats, old tool names, expired examples, stale references
5. Identify what's already strong (keep these sections)

### Step R1: AI Landscape Research

Same as Create Step 1 — research what AI models currently cite for the target prompt. If no target prompt was provided, infer it from the page's topic and title.

### Step R2: Gap Analysis (Diff)

Compare existing content against the competitive landscape:

- **Missing topics** — sub-topics AI covers that the page doesn't → flag for addition
- **Outdated info** — old statistics, discontinued tools, expired examples → flag for replacement
- **Missing entities** — competitors, tools, people the AI mentions that the page doesn't → flag for inclusion
- **Structural issues** — buried answers, vague headings, no clear extractable statements → flag for restructure
- **Freshness gaps** — old dates, prior-year references → flag for update
- **Strengths to preserve** — sections already well-written, potentially already cited → keep as-is

Output: a prioritized list of changes with rationale for each.

### Step R3: Edit (Not Rewrite)

Apply changes surgically:

- **Add** new sections for coverage gaps (place them logically in the existing structure)
- **Update** outdated data points, examples, tool names, statistics
- **Restructure** weak sections — add extractable lead sentences, improve headings
- **Weave in** missing entities naturally (don't keyword-stuff)
- **Preserve** sections that are already strong
- **Update** publication/modified date

Output the refreshed content with clear markup showing changes:
- `[ADDED]` — new sections or paragraphs
- `[UPDATED]` — modified existing content
- `[RESTRUCTURED]` — reorganized for better extractability
- `[UNCHANGED]` — kept as-is (note why it's strong)

### Step R4: Before/After Summary

Provide a clear comparison:
- What was added (new sections, topics, entities)
- What was updated (stats, examples, references)
- What was restructured (headings, lead sentences)
- What was removed (outdated info)
- Expected impact on citation-worthiness

### Step R5: Self-Evaluate + Deliver

Same 6-point evaluation as Create Step 4, plus:
- Does the refresh maintain the page's existing voice and style?
- Are all internal/external links still valid?
- Is the updated date reflected?

Deliver with the same publishing guidance as Create Step 5.

---

## Tips

- The unique value angle is make-or-break for both modes
- For refresh: resist the urge to rewrite everything. Surgical edits that add missing pieces are more efficient and preserve existing authority
- First-party data is the strongest citation signal — if the brand has relevant data, use it prominently
- For comparison prompts ("X vs Y"), be balanced — AI models avoid citing biased sources
- Shorter, sharper content that directly answers the prompt beats long rambling pieces
- This skill pairs with `aeo-prompt-research-free` which identifies target prompts
