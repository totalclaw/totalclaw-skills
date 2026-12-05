---
name: anti-seo-researcher
description: >
  反 SEO 深度消费者研究工具。当用户想要购买产品或做出消费决策时，使用本技能。
  自动检测用户语言，并适配各地区的平台和搜索策略。
  无论是否有 web_search 均可工作——当 web_search 不可用时会优雅降级为内置的 Bing 抓取。
description_en: "Anti-SEO deep consumer research tool. Use this skill when users want to buy a product or make a purchasing decision. Automatically detects the user's language and adapts platforms and search strategies to each region. Works with or without web_search—gracefully degrades to built-in Bing scraping when web_search is unavailable."
description_ar: "أداة بحث معمّق عن المستهلكين مضادة لتحسين محركات البحث. تُستخدم هذه المهارة عندما يريد المستخدم شراء منتج أو اتخاذ قرار استهلاكي. تكتشف لغة المستخدم تلقائيًا وتكيّف المنصات واستراتيجيات البحث حسب المنطقة. تعمل سواء توفر web_search أم لا — وعند عدم توفره تتراجع بسلاسة إلى استخراج Bing المدمج."
description_ms: "Alat penyelidikan pengguna mendalam anti-SEO. Gunakan kemahiran ini apabila pengguna ingin membeli produk atau membuat keputusan pembelian. Mengesan bahasa pengguna secara automatik dan menyesuaikan platform serta strategi carian mengikut wilayah. Berfungsi dengan atau tanpa web_search — apabila web_search tidak tersedia, ia akan beralih secara lancar kepada pengikisan Bing terbina dalam."
description_vi: "Công cụ nghiên cứu người tiêu dùng chuyên sâu chống SEO. Dùng khi người dùng muốn mua sản phẩm hoặc đưa ra quyết định tiêu dùng. Tự động phát hiện ngôn ngữ người dùng và thích ứng nền tảng, chiến lược tìm kiếm theo khu vực. Hoạt động cả khi có hoặc không có web_search — khi web_search không khả dụng sẽ tự động hạ cấp mượt mà sang thu thập Bing tích hợp."
allowed-tools:
  - execute_command
  - read_file
  - write_to_file
  - web_search    # Optional — if unavailable, use scripts/web_search_fallback.py instead
  - web_fetch
---

# Anti-SEO Deep Consumer Researcher

> Detailed rules, scoring criteria, and category examples: see `references/SKILL_REFERENCE.md`

## Tool Availability & Graceful Degradation

This skill works best with `web_search` + `web_fetch`, but **`web_search` is optional**. If your environment does not have `web_search` available (e.g., no API key configured), the skill will automatically degrade to use built-in Bing scraping scripts instead.

### Detection (run at skill startup)

At the very beginning, before any research steps, determine which search mode to use:

1. **Full mode** (preferred): If `web_search` tool is available in your environment, use it directly for all search operations as described in the workflow below.
2. **Fallback mode**: If `web_search` is NOT available (tool missing, API key not configured, or returns errors), use the built-in fallback script for ALL search operations:

```bash
# Instead of: web_search("电竞椅 推荐 避坑 2025")
# Use:
python scripts/web_search_fallback.py "电竞椅 推荐 避坑 2025" --count 10 --days 365

# Instead of: web_search("site:reddit.com office chair review")
# Use:
python scripts/web_search_fallback.py "office chair review" --site reddit.com --count 10

# Multi-site search (searches each site independently):
python scripts/web_search_fallback.py "电竞椅 推荐" --sites zhihu.com,v2ex.com,smzdm.com --count 5

# Search + fetch content in one call (reduces round trips):
python scripts/web_search_fallback.py "电竞椅 避坑" --count 10 --fetch-content --fetch-limit 3
```

The fallback script uses DuckDuckGo HTML search as the primary engine (most reliable, no captcha), with Bing HTML as automatic fallback — **zero API keys needed**. It outputs the same JSON format as `web_search` results.

### Fallback Mode Workflow Adjustments

When in fallback mode, apply these adjustments throughout the entire workflow:

| Original (Full Mode) | Fallback Mode Replacement |
|---|---|
| `web_search("query")` | `python scripts/web_search_fallback.py "query" --count 10` |
| `web_search("site:xxx.com query")` | `python scripts/web_search_fallback.py "query" --site xxx.com` |
| Step 2c: AI uses `web_search` for forum searches | Use `platform_search.py` with `--dual-window --append-year` flags |
| Step 4.5: AI uses `web_search` for safety events | Use `deep_dive_search.py` with `--safety-only` flag, OR `web_search_fallback.py` |

**Important**: `web_fetch` is STILL used normally in fallback mode for fetching specific page content. Only `web_search` is replaced.

**All other steps (credibility scoring, conflict resolution, brand scoring, report generation) work identically in both modes** — they process search results regardless of how those results were obtained.

## Architecture Overview

**Language Detection → AI Category Adaptation → AI Multi-layer Search (forum posts + e-commerce reviews + social comment sections) → Script Scoring → AI Semantic Analysis → Dynamic Multi-dimensional Scoring → Report**

- **Language & Region Layer**: Detect user's language from query, generate region-specific platform config, search templates, and keyword dictionaries
- **Category Layer**: AI generates `category_profile` JSON (evaluation dimensions/weights/pain point keywords/safety risks/platform weights/e-commerce search strategy)
- **Search Layer** (3-tier data sources):
  - **L1 E-commerce Review Layer** (highest priority): Indirect search for real buyer reviews (e.g., Amazon reviews, JD follow-up reviews, depending on region)
  - **L2 Social Comment Section Layer** (second priority): Search for "debunking" feedback in comment sections of promotional posts
  - **L3 Forum Post Layer** (traditional): AI uses `web_search` (or `web_search_fallback.py` when `web_search` is unavailable) + `site:` for targeted community searches
- **Scoring Layer**: `credibility_scorer.py` (regex pre-filter + category signal injection + data source tier weighting) → `ai_credibility_analyzer.py` (AI deep analysis for gray zone 30-85 scores)
- **Multi-dimensional Scoring**: `brand_scorer.py` (dimensions/weights from profile, safety capping is category-adaptive)
- **Report Layer**: `generate_report.py` (dynamic table headers + data source distribution stats, from profile dimension definitions)

## Multi-language & Multi-region Adaptation

**Core Principle**: This tool adapts to any language and region. The AI detects the user's language from their query and generates ALL region-specific configurations dynamically in the `category_profile`.

### Language Detection Rules

1. Detect the language of the user's query (Chinese, English, Japanese, Korean, etc.)
2. Infer the target market/region from context (e.g., Chinese query → China market; English query about "best vacuum" → likely US/UK market; Japanese query → Japan market)
3. ALL subsequent search queries, keywords, and report text MUST match the detected language and region
4. If the user explicitly mentions a region (e.g., "available in the UK", "sold on Amazon Japan"), use that region regardless of query language

### Regional Platform Mapping

The AI MUST generate appropriate platform configurations based on the detected region. Below are reference mappings (the AI should adapt these based on actual availability and relevance):

**China (zh-CN)**:
| Tier | Platforms | Examples |
|------|-----------|----------|
| L1 E-commerce | JD.com, Taobao, Pinduoduo | Review aggregation posts, follow-up reviews |
| L2 Social Comments | Xiaohongshu, Zhihu | "Debunking" comments under promotional posts |
| L3/L4 Forums | V2EX, Chiphell, NGA, Baidu Tieba, SMZDM, Douban, Bilibili | Community discussions, in-depth reviews |

**United States / English-speaking (en-US)**:
| Tier | Platforms | Examples |
|------|-----------|----------|
| L1 E-commerce | Amazon, Best Buy, Walmart | Verified purchase reviews, long-term reviews |
| L2 Social Comments | Reddit, YouTube comments | Comment sections debunking sponsored content |
| L3/L4 Forums | Reddit (subreddits), Head-Fi, AVSForum, Wirecutter comments, Slickdeals | Community discussions, enthusiast reviews |

**Japan (ja-JP)**:
| Tier | Platforms | Examples |
|------|-----------|----------|
| L1 E-commerce | Amazon.co.jp, Rakuten, Kakaku.com | Purchase reviews, price comparison reviews |
| L2 Social Comments | Twitter/X, note.com comments | Real user feedback under promotional content |
| L3/L4 Forums | Kakaku.com forums, 5ch, Price.com | Community discussions, expert reviews |

**South Korea (ko-KR)**:
| Tier | Platforms | Examples |
|------|-----------|----------|
| L1 E-commerce | Coupang, Naver Shopping | Purchase reviews |
| L2 Social Comments | Naver Blog comments, Instagram | Real feedback |
| L3/L4 Forums | DC Inside, Naver Cafe, Clien | Community discussions |

**Europe (various)**:
| Tier | Platforms | Examples |
|------|-----------|----------|
| L1 E-commerce | Amazon (regional), Trustpilot | Purchase reviews, trust scores |
| L2 Social Comments | Reddit, YouTube, regional social | Comment section feedback |
| L3/L4 Forums | Regional forums, Reddit (subreddits) | Community discussions |

### Regional Regulatory Authorities

Safety event searches must include the correct regulatory bodies for the target region:

| Region | Regulatory Bodies |
|--------|-------------------|
| China | SAMR (State Administration for Market Regulation), CFDA |
| US | FDA, CPSC, FTC |
| EU | EFSA, ECHA, national agencies |
| Japan | MHLW, CAA, NITE |
| South Korea | MFDS, KCA |

### Regional Marketing Signal Adaptation

Each region has different marketing manipulation patterns. The AI MUST generate region-appropriate marketing signals in `category_profile`:

**China**: SEO manipulation keywords (e.g., marketing buzzwords, "zhong cao/ba cao" patterns), fake review indicators, WeChat marketing patterns
**US/UK**: Affiliate link indicators, sponsored content disclaimers, Amazon vine/incentivized review patterns, influencer disclosure signals
**Japan**: Stealth marketing (ステマ) indicators, PR article patterns, affiliate blog signals
**Universal**: Excessive superlatives, zero-defect descriptions, brand-official language repetition

## Data Source Tier Strategy

**Problem**: Over-reliance on search-engine-indexable "post-type" content (forum answers, review articles) where the ad-to-content ratio is high. E-commerce platforms' real purchase reviews and social platforms' comment section feedback have higher information density and higher cost of astroturfing, but are dynamically loaded and cannot be directly indexed by search engines.

**Solution**: Use indirect search strategies (search for "review compilation posts", "follow-up review summaries", "negative review roundups", etc.) to access e-commerce reviews and comment section data.

| Data Source Tier | Source | Core Value | Base Credibility Weight |
|-----------------|--------|------------|------------------------|
| L1 E-commerce Reviews | Platform purchase reviews (indirect) | Real buyers with real money, long-term follow-up reviews | 0.85 |
| L2 Comment Sections | Social platform comment sections (indirect) | Real "debunking" feedback on promotional content | 0.75 |
| L3 Forum Posts | Community forums (per region) | Enthusiast deep experience, comparisons | Uses platform_relevance |
| L4 Independent Posts | Q&A platforms, review sites | Systematic review frameworks | Uses platform_relevance |

**Key Constraint**: E-commerce review layer and comment section layer searches should account for no less than 30% of total search volume.

## Workflow (7 Steps)

### Step 1: Interactive Requirements Confirmation

**Core Principle**: Research cannot be interrupted once started (time-consuming and token-intensive), so requirements must be confirmed before starting. Better to ask one more question than to research in the wrong direction.

**Mandatory Confirmation Items (MUST ask user if missing):**
- **Target Category**: What does the user want to buy? — Never assume the category
- **Budget Range**: What is the price range? — Never use a default budget
- **Core Use Case or Pain Point**: What is the main purpose? What matters most? — Never assume the need

**Conditional Confirmation Items (proactively ask when relevant):**
- When significant version/channel differences exist (e.g., domestic vs. import versions, regional variants) → confirm variant preference
- When brand preference is apparent → confirm whether to limit to specific brands
- When user needs are ambiguous → use multiple-choice questions to confirm

**Confirmation Format**: Use short multiple-choice or open questions, max 3 questions.

**After confirmation, output `task_config`** (for reference in subsequent steps):

```json
{
  "category": "category name",
  "budget_min": 2500,
  "budget_max": 3500,
  "currency": "USD",
  "locale": "en-US",
  "core_scenario": "gaming",
  "pain_points": ["cooling", "frame rate stability"],
  "excluded_brands": [],
  "preferred_brands": [],
  "variant_preference": "",
  "special_requirements": []
}
```

**Skip confirmation only if ALL conditions are met:**
1. Category is clear (e.g., "recommend a $200 gaming keyboard")
2. Budget is clear (has specific numbers or clear range)
3. Use case is clear (e.g., "for gaming", "for my baby")

### Step 1.5: AI Category-Adaptive Analysis

**Before searching**, generate `category_profile` JSON, strictly following this Schema:

```json
{
  "category": "<category name>",
  "category_type": "<food|durable_goods|electronics|personal_care|service|other>",
  "locale": "<locale code, e.g. en-US, zh-CN, ja-JP>",
  "language": "<language code, e.g. en, zh, ja>",
  "currency": "<currency code, e.g. USD, CNY, JPY>",
  "evaluation_dimensions": [
    {"name":"dimension name","weight":0.25,"description":"description","key_parameters":["param1"],"data_sources":["source"]}
  ],
  "pain_point_keywords": {"safety":[],"quality":[],"experience":[],"trust":[]},
  "safety_risk_types": {"critical":[],"high":[],"medium":[],"low":[]},
  "platform_relevance": {
    "<platform_key>": <weight 0.0-1.0>,
    "...": "..."
  },
  "regional_platforms": {
    "<platform_key>": {
      "name": "<display name>",
      "site": "<domain>",
      "description": "<role description>",
      "base_weight": 0.8
    }
  },
  "category_positive_signals": [{"pattern_description":"description","regex_hint":"regex","score":15,"label":"label"}],
  "has_variant_issue": false,
  "variant_types": [],
  "variant_search_keywords": [],
  "non_commercial_indicators": [],
  "commercial_bias_sources": [],
  "regulatory_authorities": ["<relevant regulatory bodies for this region>"],
  "marketing_signals": {
    "high_neg": ["<region-specific marketing buzzwords/phrases>"],
    "medium_neg": ["<region-specific promotional patterns>"],
    "low_neg": ["<region-specific clickbait patterns>"]
  },
  "authenticity_signals": {
    "long_term_use": ["<region-specific long-term use phrases, e.g. 'used for 6 months', '半年使用感受'>"],
    "defect_description": ["<region-specific defect/complaint terms>"],
    "purchase_proof": ["<region-specific purchase proof terms, e.g. 'verified purchase', '已购买'>"],
    "time_units": ["<region-specific time expressions>"]
  },
  "ecommerce_search_strategy": {
    "enabled": true,
    "primary_platforms": ["<region-appropriate e-commerce platforms>"],
    "search_templates": {
      "review_aggregation": ["[product] <region-appropriate review search terms>"],
      "negative_reviews": ["[product] <region-appropriate negative review search terms>"],
      "long_term_reviews": ["[product] <region-appropriate long-term review search terms>"]
    },
    "high_value_indicators": ["<region-appropriate follow-up review indicators>"],
    "low_value_indicators": ["<region-appropriate fake/incentivized review indicators>"]
  },
  "comment_section_strategy": {
    "enabled": true,
    "primary_platforms": ["<region-appropriate social platforms>"],
    "search_templates": {
      "debunk_feedback": ["[product] <region-appropriate debunking search terms>"],
      "experience_sharing": ["[product] <region-appropriate real experience search terms>"]
    },
    "high_value_indicators": ["<region-appropriate real comment indicators>"],
    "low_value_indicators": ["<region-appropriate astroturfing comment indicators>"]
  },
  "safety_search_config": {
    "general_keywords": ["<region-appropriate recall/safety terms>"],
    "regulatory_keywords": ["<region-appropriate regulatory terms>"],
    "source_domains": ["<region-appropriate regulatory/news domains>"]
  },
  "report_labels": {
    "recommend": "<region-language recommendation label>",
    "conditional_recommend": "<region-language conditional recommendation label>",
    "caution": "<region-language caution label>",
    "avoid": "<region-language avoid label>",
    "high_credibility": "<region-language high credibility label>",
    "medium_credibility": "<region-language medium credibility label>",
    "low_credibility": "<region-language low credibility label>",
    "suspected_ad": "<region-language suspected ad label>",
    "sufficient": "<data sufficiency label>",
    "mostly_sufficient": "<mostly sufficient label>",
    "insufficient": "<insufficient label>",
    "severely_insufficient": "<severely insufficient label>"
  }
}
```

**Constraints**: 3-6 dimensions, max 0.4 weight per dimension, weights sum to 1.0. Platform weights adjusted per category. `[product]` placeholders in search_templates are replaced with actual product names during search.

**CRITICAL**: The `regional_platforms`, `marketing_signals`, `authenticity_signals`, `ecommerce_search_strategy`, `comment_section_strategy`, `safety_search_config`, and `report_labels` fields are ALL dynamically generated by the AI based on the detected locale. They must be in the user's language and appropriate for the user's region. The scripts will read these from the profile and use them instead of hardcoded defaults.

### Step 2: Multi-layer Data Source Search (with E-commerce + Comment Section + Result Adaptation)

Search in 3 tiers from highest to lowest data source priority, ensuring high-value sources get priority coverage.

#### Step 2a: E-commerce Review Indirect Search (L1, ≥15% of total)

E-commerce platform reviews are dynamically loaded — search engines cannot directly index them. Use indirect strategies from `ecommerce_search_strategy.search_templates`.

Tag results with `source_layer: "L1_ecommerce"`, `base_weight: 0.85`.

#### Step 2b: Social Comment Section Indirect Search (L2, ≥15% of total)

Search for real "debunking" feedback in comment sections. Use templates from `comment_section_strategy.search_templates`.

Tag results with `source_layer: "L2_comment_section"`, `base_weight: 0.75`.

#### Step 2c: Forum Post + Independent Post Search (L3/L4, ≤70% of total)

**Full mode**: Use `web_search` + `site:` for targeted searches on platforms from `regional_platforms`.
**Fallback mode**: Use `python scripts/platform_search.py` or `python scripts/web_search_fallback.py --site [domain]` instead.

**Search Balance Strategy: 40% neutral + 20% positive + 40% negative.**

**Dual Time Window**: Each search group combines current year (instant window) + no year limit (historical window).

**Platform Priority**: Sort by `platform_relevance` weight, skip platforms with weight < 0.2.

**Search Keyword Construction** (in the user's language):
- Neutral: `[product] [category] review comparison [key_parameters]`
- Positive: `[product] [category] long-term use satisfied recommend`
- Negative: `[product] [category] [pain_point_keywords.quality/experience/trust]`

**Search Result Adaptation**:

| Sufficiency | Condition | Strategy |
|-------------|-----------|----------|
| Sufficient | Total ≥30 AND ≥5 per product | Proceed normally |
| Mostly Sufficient | Total ≥15 AND ≤1 product underserved | Supplement search for underserved product |
| Insufficient | Total <15 OR multiple products underserved | Remove site: restriction, expand time window, add platforms |
| Severely Insufficient | Total <8 | Niche category mode: lower scoring thresholds, note data limitations in report |

```bash
python scripts/platform_search.py "[query]" --adaptive \
    --candidate-products "Product A,Product B,Product C" \
    --category-profile category_profile.json
```

### Step 3: Content Fetching & Analysis

`web_fetch` to retrieve valuable posts (containing usage duration, multi-person discussion, no marketing keywords in title).

### Step 3.5: Category Parameter Structured Extraction

Extract structured parameter tables for candidate products based on `evaluation_dimensions[].key_parameters`.

### Step 4: Dynamic Deep Dive (with E-commerce Review Deep Dive)

Execute negative long-tail searches for high-frequency models, using keywords from `pain_point_keywords`.

**E-commerce review deep dive**: For each candidate model, execute additional e-commerce review searches using templates from the profile.

```bash
python scripts/deep_dive_search.py --auto-extract results.json --days 730 \
    --category-profile category_profile.json \
    --ecommerce-dive
```

### Step 4.5: Safety Event Search

**For each candidate brand**, search for safety events across the web. Two-tier classification: general layer (recall/death/removal) + category layer (`safety_risk_types`). Use keywords from `safety_search_config`.

```bash
python scripts/deep_dive_search.py "[brand]" --days 365 \
    --category-profile category_profile.json
```

### Step 5: Credibility Assessment

```bash
python scripts/credibility_scorer.py results.json --v2 --output scored.json --threshold 40 \
    --category-profile category_profile.json
```

**Scoring Architecture**: Regex pre-filter → Category signal injection (from profile) → AI semantic analysis (gray zone 30-85) → Weighted fusion

### Step 5.5: Evidence Conflict Arbitration

When the same product receives contradictory reviews from different sources:

```bash
python scripts/conflict_resolver.py scored.json \
    --category-profile category_profile.json \
    --output conflicts.json
```

Arbitration rules: Non-commercial sources > commercial sources, long-term feedback > short-term feedback, high credibility > low credibility.

### Step 6: Multi-dimensional Scoring

```bash
python scripts/brand_scorer.py scored.json \
    --category-profile category_profile.json \
    --safety-results safety.json \
    --output scores.json
```

| Score | Verdict |
|-------|---------|
| ≥70 | Recommend (use `report_labels.recommend`) |
| 55-69 | Conditional Recommend (use `report_labels.conditional_recommend`) |
| 40-54 | Caution (use `report_labels.caution`) |
| <40 | Avoid (use `report_labels.avoid`) |

Safety Capping: food (threshold 30) > personal_care (25) > electronics (20) > durable_goods (15)

### Step 7: Report Generation

```bash
python scripts/generate_report.py scored.json \
    --query "[category]" --budget [budget] --pain-point "[pain point]" \
    --category-profile category_profile.json \
    --brand-scores scores.json \
    --output report.md
```

**The report MUST be written in the user's language** (as specified by `category_profile.language`). All section headers, verdicts, labels, and analysis text must match the user's language.

## Key Rules (Non-skippable)

1. **Confirm requirements before searching** — Budget, category, and use case are all mandatory; ask user if any are missing
2. **Never assume user needs** — If user says "recommend a phone" without budget or use case, ask first
3. **Generate category_profile before searching** — It is the foundation for all subsequent steps
4. **Search twice** — After broad search, always do targeted negative deep dive on high-frequency models
5. **Append year to searches** — Include current year and previous year
6. **Negative search ratio ≥40%** — Actively search for negatives; finding none means search depth is insufficient
7. **Safety events MUST be searched** — Top recommended brands must pass safety event screening
8. **Adapt search results** — Expand when insufficient, trim when excessive
9. **High-engagement content needs scrutiny** — High upvotes/likes ≠ authenticity (applies to Zhihu, Reddit, etc.)
10. **Prioritize long-term feedback** — "Used for 2 years" is 10x more valuable than "just bought, looks great"
11. **Cross-validation is core** — Commercial review says good + niche forum complains → trust the latter
12. **Profile is the sole category knowledge source** — Script hardcoded values are only fallback
13. **E-commerce review layer is mandatory** — Every research must include e-commerce review indirect search (L1), ≥15% of total
14. **Comment section layer is mandatory** — Every research must include social comment section search (L2), ≥15% of total
15. **Follow-up reviews > unboxing** — Long-term follow-up reviews (3+ months) are far more valuable than unboxing reviews
16. **Comment sections > post body** — Real "debunking" feedback in comment sections takes priority over the post's own conclusions
17. **Match user's language throughout** — ALL search queries, scoring labels, and the final report MUST be in the user's language

---

## 中文说明

# 反 SEO 深度消费者研究器

> 详细规则、评分标准和品类示例：参见 `references/SKILL_REFERENCE.md`

## 工具可用性与优雅降级

本技能在配合 `web_search` + `web_fetch` 时效果最佳，但 **`web_search` 是可选的**。如果你的环境没有可用的 `web_search`（例如未配置 API 密钥），技能将自动降级，改用内置的 Bing 抓取脚本。

### 检测（在技能启动时运行）

在最开始，进行任何研究步骤之前，确定使用哪种搜索模式：

1. **完整模式**（首选）：如果你的环境中有可用的 `web_search` 工具，按下文工作流所述直接将其用于所有搜索操作。
2. **降级模式**：如果 `web_search` 不可用（工具缺失、未配置 API 密钥，或返回错误），对所有搜索操作使用内置的降级脚本：

```bash
# Instead of: web_search("电竞椅 推荐 避坑 2025")
# Use:
python scripts/web_search_fallback.py "电竞椅 推荐 避坑 2025" --count 10 --days 365

# Instead of: web_search("site:reddit.com office chair review")
# Use:
python scripts/web_search_fallback.py "office chair review" --site reddit.com --count 10

# Multi-site search (searches each site independently):
python scripts/web_search_fallback.py "电竞椅 推荐" --sites zhihu.com,v2ex.com,smzdm.com --count 5

# Search + fetch content in one call (reduces round trips):
python scripts/web_search_fallback.py "电竞椅 避坑" --count 10 --fetch-content --fetch-limit 3
```

降级脚本以 DuckDuckGo HTML 搜索作为主引擎（最可靠，无验证码），并以 Bing HTML 作为自动后备——**无需任何 API 密钥**。它输出与 `web_search` 结果相同的 JSON 格式。

### 降级模式下的工作流调整

处于降级模式时，在整个工作流中应用以下调整：

| 原始（完整模式） | 降级模式替代方案 |
|---|---|
| `web_search("query")` | `python scripts/web_search_fallback.py "query" --count 10` |
| `web_search("site:xxx.com query")` | `python scripts/web_search_fallback.py "query" --site xxx.com` |
| 步骤 2c：AI 使用 `web_search` 进行论坛搜索 | 使用 `platform_search.py` 并带 `--dual-window --append-year` 标志 |
| 步骤 4.5：AI 使用 `web_search` 进行安全事件搜索 | 使用 `deep_dive_search.py` 并带 `--safety-only` 标志，或使用 `web_search_fallback.py` |

**重要**：在降级模式下，`web_fetch` 仍正常用于获取特定页面内容。仅 `web_search` 被替换。

**所有其他步骤（可信度评分、冲突解决、品牌评分、报告生成）在两种模式下的工作方式完全相同**——它们处理搜索结果，无论这些结果是如何获取的。

## 架构概览

**语言检测 → AI 品类适配 → AI 多层搜索（论坛帖子 + 电商评价 + 社交评论区）→ 脚本评分 → AI 语义分析 → 动态多维评分 → 报告**

- **语言与地区层**：从查询中检测用户语言，生成特定地区的平台配置、搜索模板和关键词词典
- **品类层**：AI 生成 `category_profile` JSON（评估维度/权重/痛点关键词/安全风险/平台权重/电商搜索策略）
- **搜索层**（3 级数据源）：
  - **L1 电商评价层**（最高优先级）：间接搜索真实买家评价（例如 Amazon 评价、京东追评，视地区而定）
  - **L2 社交评论区层**（次优先级）：在推广帖的评论区中搜索"拆穿"类反馈
  - **L3 论坛帖子层**（传统）：AI 使用 `web_search`（`web_search` 不可用时使用 `web_search_fallback.py`）+ `site:` 进行定向社区搜索
- **评分层**：`credibility_scorer.py`（正则预过滤 + 品类信号注入 + 数据源层级加权）→ `ai_credibility_analyzer.py`（对 30-85 灰色区间分数进行 AI 深度分析）
- **多维评分**：`brand_scorer.py`（维度/权重来自 profile，安全封顶按品类自适应）
- **报告层**：`generate_report.py`（动态表头 + 数据源分布统计，来自 profile 维度定义）

## 多语言与多地区适配

**核心原则**：本工具适配任何语言和地区。AI 从用户查询中检测用户语言，并在 `category_profile` 中动态生成所有特定地区的配置。

### 语言检测规则

1. 检测用户查询的语言（中文、英语、日语、韩语等）
2. 从上下文推断目标市场/地区（例如，中文查询 → 中国市场；关于 "best vacuum" 的英文查询 → 很可能是美国/英国市场；日语查询 → 日本市场）
3. 所有后续搜索查询、关键词和报告文本都必须与检测到的语言和地区匹配
4. 如果用户明确提到某地区（例如 "available in the UK"、"sold on Amazon Japan"），无论查询语言如何都使用该地区

### 地区平台映射

AI 必须根据检测到的地区生成合适的平台配置。以下为参考映射（AI 应根据实际可用性和相关性进行调整）：

**中国（zh-CN）**：
| 层级 | 平台 | 示例 |
|------|-----------|----------|
| L1 电商 | 京东、淘宝、拼多多 | 评价汇总帖、追评 |
| L2 社交评论 | 小红书、知乎 | 推广帖下的"拆穿"评论 |
| L3/L4 论坛 | V2EX、Chiphell、NGA、百度贴吧、什么值得买、豆瓣、哔哩哔哩 | 社区讨论、深度评测 |

**美国 / 英语区（en-US）**：
| 层级 | 平台 | 示例 |
|------|-----------|----------|
| L1 电商 | Amazon、Best Buy、Walmart | 已验证购买评价、长期评价 |
| L2 社交评论 | Reddit、YouTube 评论 | 拆穿赞助内容的评论区 |
| L3/L4 论坛 | Reddit（subreddit）、Head-Fi、AVSForum、Wirecutter 评论、Slickdeals | 社区讨论、发烧友评测 |

**日本（ja-JP）**：
| 层级 | 平台 | 示例 |
|------|-----------|----------|
| L1 电商 | Amazon.co.jp、Rakuten、Kakaku.com | 购买评价、比价评价 |
| L2 社交评论 | Twitter/X、note.com 评论 | 推广内容下的真实用户反馈 |
| L3/L4 论坛 | Kakaku.com 论坛、5ch、Price.com | 社区讨论、专家评测 |

**韩国（ko-KR）**：
| 层级 | 平台 | 示例 |
|------|-----------|----------|
| L1 电商 | Coupang、Naver Shopping | 购买评价 |
| L2 社交评论 | Naver Blog 评论、Instagram | 真实反馈 |
| L3/L4 论坛 | DC Inside、Naver Cafe、Clien | 社区讨论 |

**欧洲（多种）**：
| 层级 | 平台 | 示例 |
|------|-----------|----------|
| L1 电商 | Amazon（各地区）、Trustpilot | 购买评价、信任评分 |
| L2 社交评论 | Reddit、YouTube、地区社交平台 | 评论区反馈 |
| L3/L4 论坛 | 地区论坛、Reddit（subreddit） | 社区讨论 |

### 地区监管机构

安全事件搜索必须包含目标地区正确的监管机构：

| 地区 | 监管机构 |
|--------|-------------------|
| 中国 | SAMR（国家市场监督管理总局）、CFDA |
| 美国 | FDA、CPSC、FTC |
| 欧盟 | EFSA、ECHA、各国机构 |
| 日本 | MHLW、CAA、NITE |
| 韩国 | MFDS、KCA |

### 地区营销信号适配

每个地区都有不同的营销操纵模式。AI 必须在 `category_profile` 中生成符合地区的营销信号：

**中国**：SEO 操纵关键词（例如营销流行语、"种草/拔草"模式）、虚假评价指标、微信营销模式
**美国/英国**：联盟链接指标、赞助内容免责声明、Amazon vine/有偿评价模式、网红披露信号
**日本**：隐性营销（ステマ）指标、PR 文章模式、联盟博客信号
**通用**：过度的最高级用词、零缺陷描述、品牌官方话术重复

## 数据源层级策略

**问题**：过度依赖搜索引擎可索引的"帖子型"内容（论坛回答、评测文章），这类内容的广告与内容之比很高。电商平台的真实购买评价和社交平台的评论区反馈信息密度更高、刷量成本更高，但这些内容是动态加载的，无法被搜索引擎直接索引。

**解决方案**：使用间接搜索策略（搜索"评价合集帖"、"追评汇总"、"差评盘点"等）来获取电商评价和评论区数据。

| 数据源层级 | 来源 | 核心价值 | 基础可信度权重 |
|-----------------|--------|------------|------------------------|
| L1 电商评价 | 平台购买评价（间接） | 真金白银的真实买家、长期追评 | 0.85 |
| L2 评论区 | 社交平台评论区（间接） | 对推广内容的真实"拆穿"反馈 | 0.75 |
| L3 论坛帖子 | 社区论坛（按地区） | 发烧友深度体验、对比 | 使用 platform_relevance |
| L4 独立帖子 | 问答平台、评测站 | 系统化的评测框架 | 使用 platform_relevance |

**关键约束**：电商评价层和评论区层的搜索应占总搜索量的不低于 30%。

## 工作流（7 个步骤）

### 步骤 1：交互式需求确认

**核心原则**：研究一旦开始就无法中断（耗时且耗 token），因此必须在开始前确认需求。宁可多问一个问题，也不要朝错误的方向研究。

**强制确认项（缺失时必须询问用户）：**
- **目标品类**：用户想买什么？——切勿臆测品类
- **预算范围**：价格区间是多少？——切勿使用默认预算
- **核心使用场景或痛点**：主要用途是什么？最看重什么？——切勿臆测需求

**条件确认项（相关时主动询问）：**
- 当存在显著的版本/渠道差异时（例如国行 vs 进口版、地区变体）→ 确认变体偏好
- 当品牌偏好明显时 → 确认是否限定于特定品牌
- 当用户需求含糊时 → 使用选择题来确认

**确认格式**：使用简短的选择题或开放式问题，最多 3 个问题。

**确认后，输出 `task_config`**（供后续步骤参考）：

```json
{
  "category": "category name",
  "budget_min": 2500,
  "budget_max": 3500,
  "currency": "USD",
  "locale": "en-US",
  "core_scenario": "gaming",
  "pain_points": ["cooling", "frame rate stability"],
  "excluded_brands": [],
  "preferred_brands": [],
  "variant_preference": "",
  "special_requirements": []
}
```

**仅当满足所有以下条件时才跳过确认：**
1. 品类清晰（例如"推荐一款 200 美元的游戏键盘"）
2. 预算清晰（有具体数字或明确区间）
3. 使用场景清晰（例如"用于游戏"、"给我的宝宝用"）

### 步骤 1.5：AI 品类自适应分析

**搜索之前**，生成 `category_profile` JSON，严格遵循以下 Schema：

```json
{
  "category": "<category name>",
  "category_type": "<food|durable_goods|electronics|personal_care|service|other>",
  "locale": "<locale code, e.g. en-US, zh-CN, ja-JP>",
  "language": "<language code, e.g. en, zh, ja>",
  "currency": "<currency code, e.g. USD, CNY, JPY>",
  "evaluation_dimensions": [
    {"name":"dimension name","weight":0.25,"description":"description","key_parameters":["param1"],"data_sources":["source"]}
  ],
  "pain_point_keywords": {"safety":[],"quality":[],"experience":[],"trust":[]},
  "safety_risk_types": {"critical":[],"high":[],"medium":[],"low":[]},
  "platform_relevance": {
    "<platform_key>": <weight 0.0-1.0>,
    "...": "..."
  },
  "regional_platforms": {
    "<platform_key>": {
      "name": "<display name>",
      "site": "<domain>",
      "description": "<role description>",
      "base_weight": 0.8
    }
  },
  "category_positive_signals": [{"pattern_description":"description","regex_hint":"regex","score":15,"label":"label"}],
  "has_variant_issue": false,
  "variant_types": [],
  "variant_search_keywords": [],
  "non_commercial_indicators": [],
  "commercial_bias_sources": [],
  "regulatory_authorities": ["<relevant regulatory bodies for this region>"],
  "marketing_signals": {
    "high_neg": ["<region-specific marketing buzzwords/phrases>"],
    "medium_neg": ["<region-specific promotional patterns>"],
    "low_neg": ["<region-specific clickbait patterns>"]
  },
  "authenticity_signals": {
    "long_term_use": ["<region-specific long-term use phrases, e.g. 'used for 6 months', '半年使用感受'>"],
    "defect_description": ["<region-specific defect/complaint terms>"],
    "purchase_proof": ["<region-specific purchase proof terms, e.g. 'verified purchase', '已购买'>"],
    "time_units": ["<region-specific time expressions>"]
  },
  "ecommerce_search_strategy": {
    "enabled": true,
    "primary_platforms": ["<region-appropriate e-commerce platforms>"],
    "search_templates": {
      "review_aggregation": ["[product] <region-appropriate review search terms>"],
      "negative_reviews": ["[product] <region-appropriate negative review search terms>"],
      "long_term_reviews": ["[product] <region-appropriate long-term review search terms>"]
    },
    "high_value_indicators": ["<region-appropriate follow-up review indicators>"],
    "low_value_indicators": ["<region-appropriate fake/incentivized review indicators>"]
  },
  "comment_section_strategy": {
    "enabled": true,
    "primary_platforms": ["<region-appropriate social platforms>"],
    "search_templates": {
      "debunk_feedback": ["[product] <region-appropriate debunking search terms>"],
      "experience_sharing": ["[product] <region-appropriate real experience search terms>"]
    },
    "high_value_indicators": ["<region-appropriate real comment indicators>"],
    "low_value_indicators": ["<region-appropriate astroturfing comment indicators>"]
  },
  "safety_search_config": {
    "general_keywords": ["<region-appropriate recall/safety terms>"],
    "regulatory_keywords": ["<region-appropriate regulatory terms>"],
    "source_domains": ["<region-appropriate regulatory/news domains>"]
  },
  "report_labels": {
    "recommend": "<region-language recommendation label>",
    "conditional_recommend": "<region-language conditional recommendation label>",
    "caution": "<region-language caution label>",
    "avoid": "<region-language avoid label>",
    "high_credibility": "<region-language high credibility label>",
    "medium_credibility": "<region-language medium credibility label>",
    "low_credibility": "<region-language low credibility label>",
    "suspected_ad": "<region-language suspected ad label>",
    "sufficient": "<data sufficiency label>",
    "mostly_sufficient": "<mostly sufficient label>",
    "insufficient": "<insufficient label>",
    "severely_insufficient": "<severely insufficient label>"
  }
}
```

**约束**：3-6 个维度，每个维度权重不超过 0.4，权重之和为 1.0。平台权重按品类调整。search_templates 中的 `[product]` 占位符在搜索时替换为实际产品名称。

**至关重要**：`regional_platforms`、`marketing_signals`、`authenticity_signals`、`ecommerce_search_strategy`、`comment_section_strategy`、`safety_search_config` 和 `report_labels` 字段全部由 AI 根据检测到的 locale 动态生成。它们必须使用用户的语言并适合用户所在地区。脚本将从 profile 中读取这些字段，而非使用硬编码的默认值。

### 步骤 2：多层数据源搜索（含电商 + 评论区 + 结果自适应）

按数据源优先级从高到低分 3 级搜索，确保高价值来源得到优先覆盖。

#### 步骤 2a：电商评价间接搜索（L1，≥总量的 15%）

电商平台评价为动态加载——搜索引擎无法直接索引。使用 `ecommerce_search_strategy.search_templates` 中的间接策略。

为结果打标 `source_layer: "L1_ecommerce"`、`base_weight: 0.85`。

#### 步骤 2b：社交评论区间接搜索（L2，≥总量的 15%）

在评论区中搜索真实的"拆穿"反馈。使用 `comment_section_strategy.search_templates` 中的模板。

为结果打标 `source_layer: "L2_comment_section"`、`base_weight: 0.75`。

#### 步骤 2c：论坛帖子 + 独立帖子搜索（L3/L4，≤总量的 70%）

**完整模式**：使用 `web_search` + `site:` 在 `regional_platforms` 中的平台上进行定向搜索。
**降级模式**：改用 `python scripts/platform_search.py` 或 `python scripts/web_search_fallback.py --site [domain]`。

**搜索平衡策略：40% 中性 + 20% 正面 + 40% 负面。**

**双时间窗口**：每个搜索组合并当前年份（即时窗口）+ 无年份限制（历史窗口）。

**平台优先级**：按 `platform_relevance` 权重排序，跳过权重 < 0.2 的平台。

**搜索关键词构造**（使用用户语言）：
- 中性：`[product] [category] review comparison [key_parameters]`
- 正面：`[product] [category] long-term use satisfied recommend`
- 负面：`[product] [category] [pain_point_keywords.quality/experience/trust]`

**搜索结果自适应**：

| 充分度 | 条件 | 策略 |
|-------------|-----------|----------|
| 充分 | 总数 ≥30 且每个产品 ≥5 | 正常进行 |
| 基本充分 | 总数 ≥15 且 ≤1 个产品覆盖不足 | 对覆盖不足的产品补充搜索 |
| 不充分 | 总数 <15 或多个产品覆盖不足 | 移除 site: 限制，扩大时间窗口，增加平台 |
| 严重不充分 | 总数 <8 | 小众品类模式：降低评分阈值，在报告中注明数据局限 |

```bash
python scripts/platform_search.py "[query]" --adaptive \
    --candidate-products "Product A,Product B,Product C" \
    --category-profile category_profile.json
```

### 步骤 3：内容抓取与分析

用 `web_fetch` 获取有价值的帖子（包含使用时长、多人讨论、标题中无营销关键词）。

### 步骤 3.5：品类参数结构化提取

根据 `evaluation_dimensions[].key_parameters` 为候选产品提取结构化参数表。

### 步骤 4：动态深挖（含电商评价深挖）

对高频型号执行负面长尾搜索，使用 `pain_point_keywords` 中的关键词。

**电商评价深挖**：对每个候选型号，使用 profile 中的模板执行额外的电商评价搜索。

```bash
python scripts/deep_dive_search.py --auto-extract results.json --days 730 \
    --category-profile category_profile.json \
    --ecommerce-dive
```

### 步骤 4.5：安全事件搜索

**对每个候选品牌**，在全网搜索安全事件。两级分类：通用层（召回/死亡/下架）+ 品类层（`safety_risk_types`）。使用 `safety_search_config` 中的关键词。

```bash
python scripts/deep_dive_search.py "[brand]" --days 365 \
    --category-profile category_profile.json
```

### 步骤 5：可信度评估

```bash
python scripts/credibility_scorer.py results.json --v2 --output scored.json --threshold 40 \
    --category-profile category_profile.json
```

**评分架构**：正则预过滤 → 品类信号注入（来自 profile）→ AI 语义分析（灰色区间 30-85）→ 加权融合

### 步骤 5.5：证据冲突仲裁

当同一产品从不同来源获得相互矛盾的评价时：

```bash
python scripts/conflict_resolver.py scored.json \
    --category-profile category_profile.json \
    --output conflicts.json
```

仲裁规则：非商业来源 > 商业来源，长期反馈 > 短期反馈，高可信度 > 低可信度。

### 步骤 6：多维评分

```bash
python scripts/brand_scorer.py scored.json \
    --category-profile category_profile.json \
    --safety-results safety.json \
    --output scores.json
```

| 分数 | 结论 |
|-------|---------|
| ≥70 | 推荐（使用 `report_labels.recommend`） |
| 55-69 | 有条件推荐（使用 `report_labels.conditional_recommend`） |
| 40-54 | 谨慎（使用 `report_labels.caution`） |
| <40 | 避免（使用 `report_labels.avoid`） |

安全封顶：食品（阈值 30）> 个护（25）> 电子产品（20）> 耐用品（15）

### 步骤 7：报告生成

```bash
python scripts/generate_report.py scored.json \
    --query "[category]" --budget [budget] --pain-point "[pain point]" \
    --category-profile category_profile.json \
    --brand-scores scores.json \
    --output report.md
```

**报告必须以用户的语言撰写**（由 `category_profile.language` 指定）。所有章节标题、结论、标签和分析文本都必须与用户的语言匹配。

## 关键规则（不可跳过）

1. **搜索前确认需求**——预算、品类和使用场景均为必填；任一缺失时询问用户
2. **切勿臆测用户需求**——如果用户说"推荐一款手机"却没有预算或使用场景，先询问
3. **搜索前生成 category_profile**——它是所有后续步骤的基础
4. **搜索两次**——广泛搜索后，务必对高频型号做定向负面深挖
5. **搜索附加年份**——包含当前年份和上一年份
6. **负面搜索比例 ≥40%**——主动搜索负面信息；找不到意味着搜索深度不足
7. **必须搜索安全事件**——排名靠前的推荐品牌必须通过安全事件筛查
8. **自适应搜索结果**——不足时扩大，过多时削减
9. **高互动内容需审视**——高赞/高点赞 ≠ 真实性（适用于知乎、Reddit 等）
10. **优先长期反馈**——"用了 2 年"比"刚买，看起来不错"价值高 10 倍
11. **交叉验证是核心**——商业评测说好 + 小众论坛吐槽 → 相信后者
12. **profile 是唯一的品类知识来源**——脚本硬编码值仅作后备
13. **电商评价层为必填**——每次研究都必须包含电商评价间接搜索（L1），≥总量的 15%
14. **评论区层为必填**——每次研究都必须包含社交评论区搜索（L2），≥总量的 15%
15. **追评 > 开箱**——长期追评（3 个月以上）远比开箱评测有价值
16. **评论区 > 帖子正文**——评论区中真实的"拆穿"反馈优先于帖子自身的结论
17. **全程匹配用户语言**——所有搜索查询、评分标签和最终报告都必须使用用户的语言
