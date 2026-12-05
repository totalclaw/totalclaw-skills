---
name: Amazon Product Research & Seller Analytics
version: 1.1.5
description: >
  面向 FBA 和 FBM 业务的亚马逊选品调研与卖家分析。
  通过 14 种选品策略发现爆款产品、追踪竞品、
  监控 BSR 趋势、分析评论、估算月销量、优化
  listing，并评估市场机会。基于 2 亿+ 产品数据库的实时 ASIN
  查询。由 APIClaw API 驱动的亚马逊卖家工具、细分市场调研、关键词
  分析、定价策略和品类洞察。
  当用户咨询以下内容时使用：亚马逊选品、寻找可售产品、
  ASIN 查询、BSR 分析、竞品追踪、市场机会、风险
  评估、FBA 调研、评论分析或 listing 优化。
  需要 APICLAW_API_KEY。
description_en: "Amazon product research and seller analysis for FBA and FBM businesses. Discover winning products with 14 product selection strategies, track competitors, monitor BSR trends, analyze reviews, estimate monthly sales, optimize listings, and assess market opportunities. Real-time ASIN lookup based on a 200M+ product database. Amazon seller tools, niche research, keyword analysis, pricing strategy, and category insights powered by the APIClaw API. Use when users ask about: Amazon product selection, finding products to sell, ASIN lookup, BSR analysis, competitor tracking, market opportunities, risk assessment, FBA research, review analysis, or listing optimization. Requires APICLAW_API_KEY."
description_ar: "بحث منتجات أمازون وتحليل البائعين لأعمال FBA وFBM. اكتشف المنتجات الرائجة عبر 14 استراتيجية لاختيار المنتجات، وتتبّع المنافسين، وراقب اتجاهات BSR، وحلّل المراجعات، وقدّر المبيعات الشهرية، وحسّن listing، وقيّم الفرص السوقية. استعلام فوري عن ASIN استنادًا إلى قاعدة بيانات تضم أكثر من 200 مليون منتج. أدوات بائع أمازون ودراسة الأسواق المتخصصة وتحليل الكلمات المفتاحية واستراتيجية التسعير ورؤى الفئات مدعومة بواجهة APIClaw API. تُستخدم عندما يستفسر المستخدم عن: اختيار منتجات أمازون، إيجاد منتجات للبيع، الاستعلام عن ASIN، تحليل BSR، تتبّع المنافسين، الفرص السوقية، تقييم المخاطر، بحث FBA، تحليل المراجعات، أو تحسين listing. تتطلب APICLAW_API_KEY."
description_ms: "Penyelidikan pemilihan produk dan analisis penjual Amazon untuk perniagaan FBA dan FBM. Temui produk laris melalui 14 strategi pemilihan produk, jejaki pesaing, pantau trend BSR, analisis ulasan, anggar jualan bulanan, optimumkan penyenaraian dan nilai peluang pasaran. Carian ASIN masa nyata berdasarkan pangkalan data lebih 200 juta produk. Alat penjual Amazon, penyelidikan niche, analisis kata kunci, strategi penetapan harga dan pandangan kategori dikuasakan oleh APIClaw API. Gunakan apabila pengguna bertanya tentang: pemilihan produk Amazon, mencari produk untuk dijual, carian ASIN, analisis BSR, penjejakan pesaing, peluang pasaran, penilaian risiko, penyelidikan FBA, analisis ulasan atau pengoptimuman penyenaraian. Memerlukan APICLAW_API_KEY."
description_vi: "Nghiên cứu chọn sản phẩm Amazon và phân tích người bán cho hoạt động FBA và FBM. Khám phá sản phẩm bán chạy qua 14 chiến lược chọn sản phẩm, theo dõi đối thủ, giám sát xu hướng BSR, phân tích đánh giá, ước tính doanh số hàng tháng, tối ưu listing và đánh giá cơ hội thị trường. Tra cứu ASIN thời gian thực dựa trên cơ sở dữ liệu hơn 200 triệu sản phẩm. Công cụ người bán Amazon, nghiên cứu ngách, phân tích từ khóa, chiến lược định giá và hiểu biết danh mục do APIClaw API cung cấp. Dùng khi người dùng hỏi về: chọn sản phẩm Amazon, tìm sản phẩm để bán, tra cứu ASIN, phân tích BSR, theo dõi đối thủ, cơ hội thị trường, đánh giá rủi ro, nghiên cứu FBA, phân tích đánh giá hoặc tối ưu listing. Cần APICLAW_API_KEY."
author: SerendipityOneInc
homepage: https://github.com/SerendipityOneInc/Amazon-analysis-skill
metadata: {"openclaw": {"requires": {"env": ["APICLAW_API_KEY"]}, "primaryEnv": "APICLAW_API_KEY"}}
---

# APIClaw — Amazon Seller Data Analysis

> AI-powered Amazon product research. From market discovery to daily operations.
>
> **Language rule**: Always respond in the user's language. If the user asks in Chinese, reply in Chinese. If in English, reply in English. The language of this skill document does not affect output language.
> All API calls go through `scripts/apiclaw.py` — one script, 5 endpoints, built-in error handling.

## Credentials

- Required: `APICLAW_API_KEY`
- Scope: used only for `https://api.apiclaw.io`
- Setup: Guide user to set the environment variable:
  ```bash
  export APICLAW_API_KEY='hms_live_xxxxxx'
  ```
- Fallback: The script also checks `config.json` in the skill root directory if the env var is not set.
- **Do NOT write keys to disk files.** Always recommend the environment variable approach.
- New keys may need 3-5 seconds to activate — if first call returns 403, wait 3 seconds and retry (max 2 retries).

## File Map

| File | When to Load |
|------|-------------|
| `SKILL.md` (this file) | Start here — covers 80% of tasks |
| `scripts/apiclaw.py` | **Execute** for all API calls (do NOT read into context) |
| `references/reference.md` | Need exact field names or filter parameter details |
| `references/scenarios-composite.md` | Comprehensive recommendations (2.10) or Chinese seller cases (3.4) |
| `references/scenarios-eval.md` | Product evaluation, risk assessment, review analysis (4.x) |
| `references/scenarios-pricing.md` | Pricing strategy, profit estimation, listing reference (5.x) |
| `references/scenarios-ops.md` | Market monitoring, competitor tracking, anomaly alerts (6.x) |
| `references/scenarios-expand.md` | Product expansion, trends, discontinuation decisions (7.x) |
| `references/scenarios-listing.md` | Listing writing, optimization, content creation (8.x) |

**Don't guess field names** — if uncertain, load `reference.md` first.

---

## Execution Mode

| Task Type | Mode | Behavior |
|-----------|------|----------|
| Single ASIN lookup, simple data query | **Quick** | Execute command, return key data. Skip evaluation criteria and output standard block. |
| Market analysis, product selection, competitor comparison, risk assessment | **Full** | Complete flow: command → analysis → evaluation criteria → output standard block. |

**Quick mode trigger:** User asks for a single specific data point ("B09XXX monthly sales?", "how many brands in cat litter?") — no decision analysis needed.

---

## ⚠️ Pre-Execution Checklist (MANDATORY for Full Mode)

Before running any Full-mode product selection or market analysis, **complete this checklist**:

- [ ] **Step 1 — Mode Selection:** Check the Product Selection Mode Mapping table below. If ANY of the 14 preset modes matches the user's intent, **USE IT** (`--mode xxx`). Do NOT manually piece together filters when a preset mode exists. Common mappings:
  - Small/lightweight/cheap products → `--mode low-price`
  - New seller / beginner → `--mode beginner`
  - Niche / long-tail → `--mode long-tail`
  - Trending / rising → `--mode emerging`
- [ ] **Step 2 — Realtime Supplement:** Plan to call `product --asin` for the top 3-5 ASINs from results (see Realtime Data Supplementation below).
- [ ] **Step 3 — Review Analysis:** Plan to call `analyze --asins` for top ASINs to get consumer insights (especially painPoints, improvements, buyingFactors).
- [ ] **Step 4 — Output Blocks:** Prepare to include both `📋 Data Source & Conditions` and `📊 API Usage` at the end.

> **Why this exists:** In testing, AI agents repeatedly skipped preset modes, realtime supplements, and review analysis — even though the instructions below clearly describe them. This checklist forces a pause-and-verify before execution.

---

## Execution Standards

**Prioritize script execution for API calls.** The script includes:
- Parameter format conversion (e.g. topN auto-converted to string)
- Retry logic (429/timeout auto-retry)
- Standardized error messages
- `_query` metadata injection (for query traceability)

**Fallback:** If script fails and can't be quickly fixed, use curl directly. Note "using curl direct call" in output.

---

## Realtime Data Supplementation

When `products` or `competitors` returns ASINs in Full-mode analysis, call `product --asin` for the top 3-5 most relevant ASINs to get current real-time data. For bulk lookups (>3 ASINs), confirm with the user before proceeding.

| Scenario | Supplement? | How many ASINs |
|----------|-------------|----------------|
| Single ASIN lookup (Quick mode) | Already using realtime | — |
| Market overview (no specific ASINs) | ❌ No | — |
| Product selection / competitor analysis | ✅ Yes | Top 3 by sales |
| Risk assessment | ✅ Yes | Target ASIN + top 2 competitors |
| Multi-product comparison | ✅ Yes | All compared ASINs (max 5) |
| Listing analysis | Already using realtime | — |

**Handling data conflicts** — `products`/`competitors` has ~T+1 delay; `realtime/product` is live:

| Field | Use from | Reason |
|-------|----------|--------|
| Price | **realtime** (`buyboxWinner.price`) | Changes frequently |
| BSR | **realtime** (`bestsellersRank`) | Updates hourly |
| Rating / ratingCount | **realtime** | More current |
| Monthly Sales | **products/competitors** | Realtime doesn't have this |
| Profit Margin / FBA Fee | **products/competitors** | Realtime doesn't have this |

When realtime data differs significantly, note it: e.g. "⚡ Price updated: database $29.99 → realtime $24.99 (likely promotion)"

---

## Script Usage

All commands output JSON. Progress messages go to stderr.

### categories — Category tree lookup

```bash
python3 scripts/apiclaw.py categories --keyword "pet supplies"
python3 scripts/apiclaw.py categories --parent "Pet Supplies"
```

Common fields: `categoryName` (not `name`), `categoryPath`, `productCount`, `hasChildren`

### market — Market-level aggregate data

```bash
python3 scripts/apiclaw.py market --category "Pet Supplies,Dogs" --topn 10
```

Key output fields: `sampleAvgMonthlySales`, `sampleAvgPrice`, `topSalesRate` (concentration), `topBrandSalesRate`, `sampleNewSkuRate`, `sampleFbaRate`, `sampleBrandCount`

### products — Product selection with filters

```bash
# Preset mode (14 built-in)
python3 scripts/apiclaw.py products --keyword "yoga mat" --mode beginner

# Explicit filters
python3 scripts/apiclaw.py products --keyword "yoga mat" --sales-min 300 --reviews-max 50

# Mode + overrides (overrides win)
python3 scripts/apiclaw.py products --keyword "yoga mat" --mode beginner --price-max 30
```

Available modes: `fast-movers`, `emerging`, `single-variant`, `high-demand-low-barrier`, `long-tail`, `underserved`, `new-release`, `fbm-friendly`, `low-price`, `broad-catalog`, `selective-catalog`, `speculative`, `beginner`, `top-bsr`

**Keyword matching:** Default is `fuzzy` (matches brand names too — e.g. "smart ring" matches "Smart Color Art" pens). Use `--keyword-match-type exact` or `phrase` for precise results. Always combine with `--category` when possible to reduce noise.

**Category path with commas:** Some category names contain commas (e.g. "Pacifiers, Teethers & Teething Relief"). Use ` > ` separator instead of `,` to avoid parsing errors:
```bash
# ❌ Wrong — comma in name breaks parsing
--category "Baby Products,Baby Care,Pacifiers, Teethers & Teething Relief"
# ✅ Correct — use ' > ' separator
--category "Baby Products > Baby Care > Pacifiers, Teethers & Teething Relief"
```

### competitors — Competitor lookup

```bash
python3 scripts/apiclaw.py competitors --keyword "wireless earbuds"
python3 scripts/apiclaw.py competitors --asin B09V3KXJPB
```

**Easily confused fields (products/competitors shared)**:

| ❌ Wrong | ✅ Correct | Note |
|----------|-----------|------|
| `reviewCount` | `ratingCount` | Review count |
| `bsr` | `bsrRank` | BSR ranking (integer, only in products/competitors) |
| `monthlySales` / `salesMonthly` | `atLeastMonthlySales` | Monthly sales (lower bound estimate, NOT in realtime/product) |
| `bestsellersRank` | `bsrRank` | `bestsellersRank` is realtime/product only (array format); use `bsrRank` for products/competitors |
| `price` (in realtime) | `buyboxWinner.price` | realtime/product nests price inside buyboxWinner object |
| `profitMargin` (in realtime) | ❌ N/A | realtime/product does NOT return profitMargin; use products/competitors |

> Complete field list: `reference.md` → Shared Product Object

### product — Single ASIN real-time detail

```bash
python3 scripts/apiclaw.py product --asin B09V3KXJPB
```

Returns: title, brand, rating, ratingBreakdown, features, topReviews, specifications, variants, bestsellersRank, buyboxWinner

### analyze — Review analysis (sentiment + consumer insights)

```bash
# Single ASIN
python3 scripts/apiclaw.py analyze --asin B09V3KXJPB

# Multiple ASINs (competitive review comparison)
python3 scripts/apiclaw.py analyze --asins B09V3KXJPB,B08YYYYY,B07ZZZZZ

# Category-level insights
python3 scripts/apiclaw.py analyze --category "Pet Supplies,Dogs,Toys" --period 90d

# Specific insight dimension
python3 scripts/apiclaw.py analyze --asin B09V3KXJPB --label-type painPoints,buyingFactors
```

Returns: `totalReviews`, `avgRating`, `sentimentDistribution`, `ratingDistribution`, `consumerInsights` (by labelType), `topKeywords`, `verifiedRatio`

Available labelType: `scenarios`, `issues`, `positives`, `improvements`, `buyingFactors`, `painPoints`, `keywords`, `userProfiles`, `usageTimes`, `usageLocations`, `behaviors`

### report — Full market analysis (composite)

```bash
python3 scripts/apiclaw.py report --keyword "pet supplies"
```

Runs: categories → market → products (top 50) → realtime detail (top 1).

### opportunity — Product opportunity discovery (composite)

```bash
python3 scripts/apiclaw.py opportunity --keyword "pet supplies" --mode fast-movers
```

Runs: categories → market → products (filtered) → realtime detail (top 3).

---

## ⚠️ Interface Data Differences

The 4 types of interfaces return **different fields**. Do NOT assume they share the same structure.

| Data | `market` | `products`/`competitors` | `realtime/product` | `reviews/analyze` |
|------|----------|--------------------------|--------------------|--------------------|
| Monthly Sales | `sampleAvgMonthlySales` | ✅ `atLeastMonthlySales` | ❌ | ❌ |
| Revenue | `sampleAvgMonthlyRevenue` | `salesRevenue` | ❌ | ❌ |
| Price | `sampleAvgPrice` | `price` | `buyboxWinner.price` | ❌ |
| BSR | `sampleAvgBsr` | `bsrRank` (integer) | `bestsellersRank` (array) | ❌ |
| Rating | `sampleAvgRating` | `rating` | `rating` | `avgRating` |
| Review Count | `sampleAvgReviewCount` | `ratingCount` | `ratingCount` | `totalReviews` |
| Review Details | ❌ | ❌ | ✅ `topReviews` + `ratingBreakdown` | ❌ (no raw reviews) |
| Sentiment Analysis | ❌ | ❌ | ❌ | ✅ `sentimentDistribution` |
| Consumer Insights | ❌ | ❌ | ❌ | ✅ `consumerInsights` (11 dimensions) |
| Pain Points/Issues | ❌ | ❌ | ❌ (manual from topReviews) | ✅ AI-analyzed |
| Top Keywords | ❌ | ❌ | ❌ | ✅ `topKeywords` |
| Seller | ❌ | `buyboxSeller` (string) | `buyboxWinner` (object) | ❌ |
| Profit Margin | ❌ | `profitMargin` | ❌ | ❌ |
| FBA Fee | ❌ | `fbaFee` | ❌ | ❌ |
| Seller Count | ❌ | `sellerCount` | ❌ | ❌ |
| Features/Bullets | ❌ | ❌ | ✅ `features` | ❌ |
| Variants | ❌ | `variantCount` (integer) | `variants` (full list) | ❌ |

**Usage rule:**
- Use `products` / `competitors` for **sales, pricing, and competition data**
- Use `realtime/product` for **review details, listing content, and seller info**
- Use `market` for **category-level aggregate metrics**
- Use `reviews/analyze` for **AI-powered review insights** (sentiment, pain points, buying factors — covers all reviews, not just topReviews)
- For reports: combine `products`/`competitors` (quantitative) + `realtime/product` (qualitative) + `reviews/analyze` (consumer insights) as evidence

## Data Structure Reminder

All interfaces return `.data` as an **array**. Use `.data[0]` to get the first record, NOT `.data.fieldName`.

---

## Intent Routing

| User Says | Run This | Scenario File? |
|-----------|----------|----------------|
| "which category has opportunity" | `market` + `categories` | No |
| "check B09XXX" / "analyze ASIN" | `product --asin XXX` | No |
| "Chinese seller cases" | `competitors --keyword XXX --page-size 50` | `scenarios-composite.md` → 3.4 |
| "pain points" / "negative reviews" / "consumer insights" | `analyze --asin XXX` + `product --asin XXX` | `scenarios-eval.md` → 4.2 |
| "category pain points" / "category user portrait" | `analyze --category XXX` | `scenarios-eval.md` → 4.6 |
| "compare products" | `competitors` or multiple `product` | `scenarios-eval.md` → 4.3 |
| "risk assessment" / "can I do this" | `product` + `market` + `competitors` | `scenarios-eval.md` → 4.4 |
| "monthly sales" / "estimate sales" | `competitors --asin XXX` | `scenarios-eval.md` → 4.5 |
| "help me select products" / "find products" | `products --mode XXX` (see mode table) | No |
| "comprehensive recommendations" / "what should I sell" | `products` (multi-mode) + `market` | `scenarios-composite.md` → 2.10 |
| "pricing strategy" / "how much to price" | `market` + `products` | `scenarios-pricing.md` → 5.1 |
| "profit estimation" | `competitors` | `scenarios-pricing.md` → 5.2 |
| "listing reference" | `product --asin XXX` | `scenarios-pricing.md` → 5.3 |
| "market changes" / "recent changes" | `market` + `products` | `scenarios-ops.md` → 6.1 |
| "competitor updates" | `competitors --brand XXX` | `scenarios-ops.md` → 6.2 |
| "anomaly alerts" | `market` + `products` | `scenarios-ops.md` → 6.4 |
| "what else can I sell" / "related products" | `categories` + `market` | `scenarios-expand.md` → 7.1 |
| "trends" | `products --growth-min 0.2` | `scenarios-expand.md` → 7.3 |
| "should I delist" | `competitors --asin XXX` + `market` | `scenarios-expand.md` → 7.4 |
| "write listing" / "generate bullet points" / "write title" | `product --asin XXX` (competitors) | `scenarios-listing.md` → 8.2 |
| "analyze competitor listing" / "their selling points" | `product --asin XXX` (multiple) | `scenarios-listing.md` → 8.1 |
| "optimize my listing" / "listing diagnosis" | `product --asin XXX` + `competitors` | `scenarios-listing.md` → 8.3 |
| Need exact filters or field names | — | Load `reference.md` |

**Product Selection Mode Mapping (14 types)**:

| User Intent | Mode | Key Filters |
|-------------|------|-------------|
| "beginner friendly" / "new seller" | `--mode beginner` | Sales≥300, growth≥3%, $15-60, FBA, ≤1yr, auto-excludes 150+ red ocean keywords |
| "fast turnover" / "hot selling" | `--mode fast-movers` | Sales≥300, growth≥10% |
| "emerging" / "rising" | `--mode emerging` | Sales≤600, growth≥10%, ≤180d |
| "single variant" / "small but beautiful" | `--mode single-variant` | Growth≥20%, variants=1, ≤180d |
| "high demand low barrier" / "easy entry" | `--mode high-demand-low-barrier` | Sales≥300, reviews≤50, ≤180d |
| "long tail" / "niche" | `--mode long-tail` | Sales≤300, BSR 10K-50K, ≤$30, sellers≤1 |
| "underserved" / "has pain points" | `--mode underserved` | Sales≥300, rating≤3.7, ≤180d |
| "new products" / "new release" | `--mode new-release` | Sales≤500, NR tag, FBA+FBM |
| "FBM" / "self-fulfillment" / "low stock" | `--mode fbm-friendly` | Sales≥300, FBM, ≤180d |
| "low price" / "cheap" | `--mode low-price` | ≤$10 |
| "broad catalog" / "cast wide net" | `--mode broad-catalog` | BSR growth≥99%, reviews≤10, ≤90d |
| "selective catalog" | `--mode selective-catalog` | BSR growth≥99%, ≤90d |
| "speculative" / "piggyback" | `--mode speculative` | Sales≥600, sellers≥3, ≤180d |
| "top sellers" / "best sellers" | `--mode top-bsr` | Sub-category BSR≤1000 |

---

## Quick Evaluation Criteria

### Market Viability (from `market` output)

| Metric | Good | Medium | Warning |
|--------|------|--------|---------|
| Market value (avgRevenue × skuCount) | > $10M | $5–10M | < $5M |
| Concentration (topSalesRate, topN=10) | < 40% | 40–60% | > 60% |
| New SKU rate (sampleNewSkuRate) | > 15% | 5–15% | < 5% |
| FBA rate (sampleFbaRate) | > 50% | 30–50% | < 30% |
| Brand count (sampleBrandCount) | > 50 | 20–50 | < 20 |

### Product Potential (from `product` output)

| Metric | High | Medium | Low |
|--------|------|--------|-----|
| BSR | Top 1000 | 1000–5000 | > 5000 |
| Reviews | < 200 | 200–1000 | > 1000 |
| Rating | > 4.3 | 4.0–4.3 | < 4.0 |
| Negative reviews (1-2★ %) | < 10% | 10–20% | > 20% |

### Sales Estimation Fallback

When `atLeastMonthlySales` is null: **Monthly sales ≈ 300,000 / BSR^0.65**

---

## ⚠️ Output Standards (Full Mode — MANDATORY, DO NOT SKIP)

> **Two blocks are REQUIRED at the end of every Full-mode analysis: ① Data Source & Conditions, ② API Usage. Missing either one = violating the skill contract.**

### ① Data Source & Conditions (Full Mode Only)

```markdown
---
📋 **Data Source & Conditions**
| Item | Value |
|----|-----|
| Data Source | APIClaw API |
| Interface | [interfaces used] |
| Category | [category path] |
| Time Range | [dateRange] |
| Sampling | [sampleType] |
| Top N | [topN value] |
| Sort | [sortBy + sortOrder] |
| Filters | [specific parameter values] |

**Data Notes**
- Monthly sales are **lower bound estimates** (Amazon displays "10,000+ bought"), actual may be higher
- Database data has ~T+1 delay; realtime/product is current real-time data
- Concentration metrics based on Top N sample; different topN → different results
```

**Rules**:
1. Every Full-mode analysis MUST end with this block
2. Filter conditions MUST list specific parameter values
3. If multiple interfaces used, list each one
4. If data has limitations, proactively explain
5. ⚠️ **Self-check:** scan your response — if you don't see `📋 **Data Source & Conditions**`, ADD IT before replying

### ⚠️ API Usage Summary (All Modes — MANDATORY, DO NOT SKIP)

> **This block is NON-NEGOTIABLE.** Every single response — Quick or Full mode — MUST end with this table. No exceptions. If you forget, you are violating the skill contract.

```markdown
📊 **API Usage**
| Interface | Calls |
|-----------|-------|
| categories | 1 |
| markets/search | 1 |
| products/search | 2 |
| realtime/product | 3 |
| reviews/analyze | 1 |
| **Total** | **8** |
| **Credits consumed** | **8** |
| **Credits remaining** | **492** |
```

**Tracking rules:**
1. Count each `apiclaw.py` execution as 1 call to the corresponding interface
2. Sum `_credits.consumed` from every API response for total consumed
3. Use `_credits.remaining` from the **last** API response as remaining balance
4. If `_credits` fields are null, show "N/A"
5. ⚠️ **Self-check before sending:** scan your response — if you don't see `📊 **API Usage**` at the bottom, ADD IT before replying

---

## Limitations

### What This Skill Cannot Do

- Keyword research / reverse ASIN / ABA data
- Traffic source analysis
- Historical sales trends (14-month curves)
- Historical price / BSR charts
- Raw individual review text export (use `realtime/product` topReviews for specific review quotes)

### API Coverage Boundaries

| Scenario | Coverage | Suggestion |
|----------|----------|------------|
| Market data: Popular keywords | ✅ Has data | Use `--keyword` directly |
| Market data: Niche/long-tail keywords | ⚠️ May be empty | Use `--category` instead |
| Product data: Active ASIN | ✅ Has data | — |
| Product data: Delisted/variant ASIN | ❌ No data | Try parent ASIN or realtime |
| Real-time data: US site | ✅ Full support | — |
| Real-time data: Non-US sites | ⚠️ Partial | Core fields OK, sales may be null |

---

## Error Handling

HTTP errors (401/402/403/404/429) are handled by the script with structured JSON output.
Self-check: `python3 scripts/apiclaw.py check`

| Error | Fix |
|-------|-----|
| `Cannot index array with string` | Use `.data[0].fieldName` (`.data` is array) |
| Empty `data: []` | Use `categories` to confirm category exists |
| `atLeastMonthlySales: null` | BSR estimate: 300,000 / BSR^0.65 |

---

## 中文说明

# APIClaw —— 亚马逊卖家数据分析

> AI 驱动的亚马逊选品调研。从市场发现到日常运营。
>
> **语言规则**：始终用用户的语言回复。如果用户用中文提问，就用中文回复。如果用英文，就用英文回复。本 skill 文档的语言不影响输出语言。
> 所有 API 调用都通过 `scripts/apiclaw.py` —— 一个脚本，5 个端点，内置错误处理。

## 凭据

- 必需：`APICLAW_API_KEY`
- 范围：仅用于 `https://api.apiclaw.io`
- 设置：引导用户设置环境变量：
  ```bash
  export APICLAW_API_KEY='hms_live_xxxxxx'
  ```
- 回退：如果未设置 env 变量，脚本还会检查 skill 根目录下的 `config.json`。
- **不要将 key 写入磁盘文件。** 始终推荐使用环境变量方式。
- 新 key 可能需要 3-5 秒才能激活 —— 如果首次调用返回 403，等待 3 秒后重试（最多重试 2 次）。

## 文件地图

| 文件 | 何时加载 |
|------|-------------|
| `SKILL.md`（本文件） | 从这里开始 —— 覆盖 80% 的任务 |
| `scripts/apiclaw.py` | 所有 API 调用都**执行**它（不要读入上下文） |
| `references/reference.md` | 需要精确的字段名或 filter 参数细节 |
| `references/scenarios-composite.md` | 综合推荐（2.10）或中国卖家案例（3.4） |
| `references/scenarios-eval.md` | 产品评估、风险评估、评论分析（4.x） |
| `references/scenarios-pricing.md` | 定价策略、利润估算、listing 参考（5.x） |
| `references/scenarios-ops.md` | 市场监控、竞品追踪、异常告警（6.x） |
| `references/scenarios-expand.md` | 产品拓展、趋势、下架决策（7.x） |
| `references/scenarios-listing.md` | listing 撰写、优化、内容创作（8.x） |

**不要猜测字段名** —— 如果不确定，先加载 `reference.md`。

---

## 执行模式

| 任务类型 | 模式 | 行为 |
|-----------|------|----------|
| 单个 ASIN 查询、简单数据查询 | **Quick** | 执行命令，返回关键数据。跳过评估标准和输出标准块。 |
| 市场分析、选品、竞品对比、风险评估 | **Full** | 完整流程：命令 → 分析 → 评估标准 → 输出标准块。 |

**Quick 模式触发条件：** 用户询问单个具体数据点（"B09XXX 月销量？"、"猫砂有多少个品牌？"）—— 无需决策分析。

---

## ⚠️ 执行前清单（Full 模式必做）

在运行任何 Full 模式选品或市场分析之前，**完成此清单**：

- [ ] **第 1 步 —— 模式选择：** 查看下方的选品模式映射表。如果 14 个预设模式中有任何一个匹配用户意图，**使用它**（`--mode xxx`）。当存在预设模式时，不要手动拼凑 filter。常见映射：
  - 小件/轻量/便宜产品 → `--mode low-price`
  - 新卖家/新手 → `--mode beginner`
  - 利基/长尾 → `--mode long-tail`
  - 趋势/上升 → `--mode emerging`
- [ ] **第 2 步 —— 实时补充：** 计划对结果中前 3-5 个 ASIN 调用 `product --asin`（见下方实时数据补充）。
- [ ] **第 3 步 —— 评论分析：** 计划对前列 ASIN 调用 `analyze --asins` 以获取消费者洞察（尤其是 painPoints、improvements、buyingFactors）。
- [ ] **第 4 步 —— 输出块：** 准备在末尾同时包含 `📋 Data Source & Conditions` 和 `📊 API Usage`。

> **为什么存在这个清单：** 在测试中，AI 智能体反复跳过预设模式、实时补充和评论分析 —— 尽管下方说明已清晰描述了它们。此清单强制在执行前进行暂停-验证。

---

## 执行规范

**API 调用优先使用脚本执行。** 该脚本包含：
- 参数格式转换（例如 topN 自动转为字符串）
- 重试逻辑（429/超时自动重试）
- 标准化的错误消息
- `_query` 元数据注入（用于查询可追溯性）

**回退：** 如果脚本失败且无法快速修复，直接使用 curl。在输出中注明"使用 curl 直接调用"。

---

## 实时数据补充

当 `products` 或 `competitors` 在 Full 模式分析中返回 ASIN 时，对前 3-5 个最相关的 ASIN 调用 `product --asin` 以获取当前实时数据。对于批量查询（>3 个 ASIN），在继续前与用户确认。

| 场景 | 是否补充？ | 多少个 ASIN |
|----------|-------------|----------------|
| 单 ASIN 查询（Quick 模式） | 已使用实时 | —— |
| 市场概览（无特定 ASIN） | ❌ 否 | —— |
| 选品 / 竞品分析 | ✅ 是 | 按销量前 3 |
| 风险评估 | ✅ 是 | 目标 ASIN + 前 2 个竞品 |
| 多产品对比 | ✅ 是 | 所有对比的 ASIN（最多 5 个） |
| listing 分析 | 已使用实时 | —— |

**处理数据冲突** —— `products`/`competitors` 有约 T+1 延迟；`realtime/product` 是实时的：

| 字段 | 取自 | 原因 |
|-------|----------|--------|
| Price | **realtime**（`buyboxWinner.price`） | 频繁变动 |
| BSR | **realtime**（`bestsellersRank`） | 每小时更新 |
| Rating / ratingCount | **realtime** | 更新更及时 |
| Monthly Sales | **products/competitors** | 实时接口没有此项 |
| Profit Margin / FBA Fee | **products/competitors** | 实时接口没有此项 |

当实时数据差异显著时，加以标注：例如"⚡ 价格已更新：数据库 $29.99 → 实时 $24.99（可能是促销）"

---

## 脚本用法

所有命令输出 JSON。进度消息输出到 stderr。

### categories —— 品类树查询

```bash
python3 scripts/apiclaw.py categories --keyword "pet supplies"
python3 scripts/apiclaw.py categories --parent "Pet Supplies"
```

常见字段：`categoryName`（不是 `name`）、`categoryPath`、`productCount`、`hasChildren`

### market —— 市场级聚合数据

```bash
python3 scripts/apiclaw.py market --category "Pet Supplies,Dogs" --topn 10
```

关键输出字段：`sampleAvgMonthlySales`、`sampleAvgPrice`、`topSalesRate`（集中度）、`topBrandSalesRate`、`sampleNewSkuRate`、`sampleFbaRate`、`sampleBrandCount`

### products —— 带 filter 的选品

```bash
# Preset mode (14 built-in)
python3 scripts/apiclaw.py products --keyword "yoga mat" --mode beginner

# Explicit filters
python3 scripts/apiclaw.py products --keyword "yoga mat" --sales-min 300 --reviews-max 50

# Mode + overrides (overrides win)
python3 scripts/apiclaw.py products --keyword "yoga mat" --mode beginner --price-max 30
```

可用模式：`fast-movers`、`emerging`、`single-variant`、`high-demand-low-barrier`、`long-tail`、`underserved`、`new-release`、`fbm-friendly`、`low-price`、`broad-catalog`、`selective-catalog`、`speculative`、`beginner`、`top-bsr`

**关键词匹配：** 默认为 `fuzzy`（也匹配品牌名 —— 例如 "smart ring" 会匹配 "Smart Color Art" 笔）。使用 `--keyword-match-type exact` 或 `phrase` 获取精确结果。尽可能始终配合 `--category` 以减少噪声。

**含逗号的品类路径：** 有些品类名包含逗号（例如 "Pacifiers, Teethers & Teething Relief"）。使用 ` > ` 分隔符代替 `,` 以避免解析错误：
```bash
# ❌ Wrong — comma in name breaks parsing
--category "Baby Products,Baby Care,Pacifiers, Teethers & Teething Relief"
# ✅ Correct — use ' > ' separator
--category "Baby Products > Baby Care > Pacifiers, Teethers & Teething Relief"
```

### competitors —— 竞品查询

```bash
python3 scripts/apiclaw.py competitors --keyword "wireless earbuds"
python3 scripts/apiclaw.py competitors --asin B09V3KXJPB
```

**容易混淆的字段（products/competitors 共享）**：

| ❌ 错误 | ✅ 正确 | 说明 |
|----------|-----------|------|
| `reviewCount` | `ratingCount` | 评论数 |
| `bsr` | `bsrRank` | BSR 排名（整数，仅在 products/competitors 中） |
| `monthlySales` / `salesMonthly` | `atLeastMonthlySales` | 月销量（下限估算，不在 realtime/product 中） |
| `bestsellersRank` | `bsrRank` | `bestsellersRank` 仅在 realtime/product（数组格式）；products/competitors 用 `bsrRank` |
| `price`（在 realtime 中） | `buyboxWinner.price` | realtime/product 将 price 嵌套在 buyboxWinner 对象内 |
| `profitMargin`（在 realtime 中） | ❌ N/A | realtime/product 不返回 profitMargin；使用 products/competitors |

> 完整字段列表：`reference.md` → Shared Product Object

### product —— 单 ASIN 实时详情

```bash
python3 scripts/apiclaw.py product --asin B09V3KXJPB
```

返回：title、brand、rating、ratingBreakdown、features、topReviews、specifications、variants、bestsellersRank、buyboxWinner

### analyze —— 评论分析（情感 + 消费者洞察）

```bash
# Single ASIN
python3 scripts/apiclaw.py analyze --asin B09V3KXJPB

# Multiple ASINs (competitive review comparison)
python3 scripts/apiclaw.py analyze --asins B09V3KXJPB,B08YYYYY,B07ZZZZZ

# Category-level insights
python3 scripts/apiclaw.py analyze --category "Pet Supplies,Dogs,Toys" --period 90d

# Specific insight dimension
python3 scripts/apiclaw.py analyze --asin B09V3KXJPB --label-type painPoints,buyingFactors
```

返回：`totalReviews`、`avgRating`、`sentimentDistribution`、`ratingDistribution`、`consumerInsights`（按 labelType）、`topKeywords`、`verifiedRatio`

可用 labelType：`scenarios`、`issues`、`positives`、`improvements`、`buyingFactors`、`painPoints`、`keywords`、`userProfiles`、`usageTimes`、`usageLocations`、`behaviors`

### report —— 完整市场分析（组合）

```bash
python3 scripts/apiclaw.py report --keyword "pet supplies"
```

运行：categories → market → products（前 50）→ realtime detail（前 1）。

### opportunity —— 产品机会发现（组合）

```bash
python3 scripts/apiclaw.py opportunity --keyword "pet supplies" --mode fast-movers
```

运行：categories → market → products（过滤后）→ realtime detail（前 3）。

---

## ⚠️ 接口数据差异

这 4 类接口返回**不同的字段**。不要假设它们共享相同的结构。

| 数据 | `market` | `products`/`competitors` | `realtime/product` | `reviews/analyze` |
|------|----------|--------------------------|--------------------|--------------------|
| Monthly Sales | `sampleAvgMonthlySales` | ✅ `atLeastMonthlySales` | ❌ | ❌ |
| Revenue | `sampleAvgMonthlyRevenue` | `salesRevenue` | ❌ | ❌ |
| Price | `sampleAvgPrice` | `price` | `buyboxWinner.price` | ❌ |
| BSR | `sampleAvgBsr` | `bsrRank`（整数） | `bestsellersRank`（数组） | ❌ |
| Rating | `sampleAvgRating` | `rating` | `rating` | `avgRating` |
| Review Count | `sampleAvgReviewCount` | `ratingCount` | `ratingCount` | `totalReviews` |
| Review Details | ❌ | ❌ | ✅ `topReviews` + `ratingBreakdown` | ❌（无原始评论） |
| Sentiment Analysis | ❌ | ❌ | ❌ | ✅ `sentimentDistribution` |
| Consumer Insights | ❌ | ❌ | ❌ | ✅ `consumerInsights`（11 个维度） |
| Pain Points/Issues | ❌ | ❌ | ❌（从 topReviews 手动） | ✅ AI 分析 |
| Top Keywords | ❌ | ❌ | ❌ | ✅ `topKeywords` |
| Seller | ❌ | `buyboxSeller`（字符串） | `buyboxWinner`（对象） | ❌ |
| Profit Margin | ❌ | `profitMargin` | ❌ | ❌ |
| FBA Fee | ❌ | `fbaFee` | ❌ | ❌ |
| Seller Count | ❌ | `sellerCount` | ❌ | ❌ |
| Features/Bullets | ❌ | ❌ | ✅ `features` | ❌ |
| Variants | ❌ | `variantCount`（整数） | `variants`（完整列表） | ❌ |

**使用规则：**
- 用 `products` / `competitors` 获取**销量、定价和竞争数据**
- 用 `realtime/product` 获取**评论详情、listing 内容和卖家信息**
- 用 `market` 获取**品类级聚合指标**
- 用 `reviews/analyze` 获取 **AI 驱动的评论洞察**（情感、痛点、购买因素 —— 覆盖所有评论，不仅是 topReviews）
- 对于报告：组合 `products`/`competitors`（定量）+ `realtime/product`（定性）+ `reviews/analyze`（消费者洞察）作为证据

## 数据结构提醒

所有接口的 `.data` 返回为**数组**。用 `.data[0]` 获取第一条记录，而非 `.data.fieldName`。

---

## 意图路由

| 用户说 | 运行这个 | 场景文件？ |
|-----------|----------|----------------|
| "哪个品类有机会" | `market` + `categories` | 无 |
| "查一下 B09XXX" / "分析 ASIN" | `product --asin XXX` | 无 |
| "中国卖家案例" | `competitors --keyword XXX --page-size 50` | `scenarios-composite.md` → 3.4 |
| "痛点" / "差评" / "消费者洞察" | `analyze --asin XXX` + `product --asin XXX` | `scenarios-eval.md` → 4.2 |
| "品类痛点" / "品类用户画像" | `analyze --category XXX` | `scenarios-eval.md` → 4.6 |
| "对比产品" | `competitors` 或多个 `product` | `scenarios-eval.md` → 4.3 |
| "风险评估" / "我能做这个吗" | `product` + `market` + `competitors` | `scenarios-eval.md` → 4.4 |
| "月销量" / "估算销量" | `competitors --asin XXX` | `scenarios-eval.md` → 4.5 |
| "帮我选品" / "找产品" | `products --mode XXX`（见模式表） | 无 |
| "综合推荐" / "我该卖什么" | `products`（多模式）+ `market` | `scenarios-composite.md` → 2.10 |
| "定价策略" / "定价多少" | `market` + `products` | `scenarios-pricing.md` → 5.1 |
| "利润估算" | `competitors` | `scenarios-pricing.md` → 5.2 |
| "listing 参考" | `product --asin XXX` | `scenarios-pricing.md` → 5.3 |
| "市场变化" / "近期变化" | `market` + `products` | `scenarios-ops.md` → 6.1 |
| "竞品更新" | `competitors --brand XXX` | `scenarios-ops.md` → 6.2 |
| "异常告警" | `market` + `products` | `scenarios-ops.md` → 6.4 |
| "我还能卖什么" / "相关产品" | `categories` + `market` | `scenarios-expand.md` → 7.1 |
| "趋势" | `products --growth-min 0.2` | `scenarios-expand.md` → 7.3 |
| "我该下架吗" | `competitors --asin XXX` + `market` | `scenarios-expand.md` → 7.4 |
| "写 listing" / "生成 bullet points" / "写标题" | `product --asin XXX`（competitors） | `scenarios-listing.md` → 8.2 |
| "分析竞品 listing" / "他们的卖点" | `product --asin XXX`（多个） | `scenarios-listing.md` → 8.1 |
| "优化我的 listing" / "listing 诊断" | `product --asin XXX` + `competitors` | `scenarios-listing.md` → 8.3 |
| 需要精确的 filter 或字段名 | —— | 加载 `reference.md` |

**选品模式映射（14 种）**：

| 用户意图 | 模式 | 关键 filter |
|-------------|------|-------------|
| "新手友好" / "新卖家" | `--mode beginner` | 销量≥300，增长≥3%，$15-60，FBA，≤1年，自动排除 150+ 红海关键词 |
| "快周转" / "热销" | `--mode fast-movers` | 销量≥300，增长≥10% |
| "新兴" / "上升" | `--mode emerging` | 销量≤600，增长≥10%，≤180天 |
| "单变体" / "小而美" | `--mode single-variant` | 增长≥20%，variants=1，≤180天 |
| "高需求低门槛" / "易进入" | `--mode high-demand-low-barrier` | 销量≥300，评论≤50，≤180天 |
| "长尾" / "利基" | `--mode long-tail` | 销量≤300，BSR 10K-50K，≤$30，卖家≤1 |
| "供给不足" / "有痛点" | `--mode underserved` | 销量≥300，评分≤3.7，≤180天 |
| "新品" / "new release" | `--mode new-release` | 销量≤500，NR 标签，FBA+FBM |
| "FBM" / "自发货" / "低库存" | `--mode fbm-friendly` | 销量≥300，FBM，≤180天 |
| "低价" / "便宜" | `--mode low-price` | ≤$10 |
| "广撒网" / "撒大网" | `--mode broad-catalog` | BSR 增长≥99%，评论≤10，≤90天 |
| "精选目录" | `--mode selective-catalog` | BSR 增长≥99%，≤90天 |
| "投机" / "跟卖" | `--mode speculative` | 销量≥600，卖家≥3，≤180天 |
| "顶级卖家" / "畅销品" | `--mode top-bsr` | 子品类 BSR≤1000 |

---

## 快速评估标准

### 市场可行性（来自 `market` 输出）

| 指标 | 良好 | 中等 | 警告 |
|--------|------|--------|---------|
| 市场规模（avgRevenue × skuCount） | > $10M | $5–10M | < $5M |
| 集中度（topSalesRate，topN=10） | < 40% | 40–60% | > 60% |
| 新 SKU 率（sampleNewSkuRate） | > 15% | 5–15% | < 5% |
| FBA 率（sampleFbaRate） | > 50% | 30–50% | < 30% |
| 品牌数（sampleBrandCount） | > 50 | 20–50 | < 20 |

### 产品潜力（来自 `product` 输出）

| 指标 | 高 | 中 | 低 |
|--------|------|--------|-----|
| BSR | 前 1000 | 1000–5000 | > 5000 |
| 评论 | < 200 | 200–1000 | > 1000 |
| 评分 | > 4.3 | 4.0–4.3 | < 4.0 |
| 差评（1-2★ 占比） | < 10% | 10–20% | > 20% |

### 销量估算回退

当 `atLeastMonthlySales` 为 null 时：**月销量 ≈ 300,000 / BSR^0.65**

---

## ⚠️ 输出规范（Full 模式 —— 必做，不可跳过）

> **每次 Full 模式分析末尾都必须有两个块：① Data Source & Conditions，② API Usage。缺少任一个 = 违反 skill 契约。**

### ① Data Source & Conditions（仅 Full 模式）

```markdown
---
📋 **Data Source & Conditions**
| Item | Value |
|----|-----|
| Data Source | APIClaw API |
| Interface | [interfaces used] |
| Category | [category path] |
| Time Range | [dateRange] |
| Sampling | [sampleType] |
| Top N | [topN value] |
| Sort | [sortBy + sortOrder] |
| Filters | [specific parameter values] |

**Data Notes**
- Monthly sales are **lower bound estimates** (Amazon displays "10,000+ bought"), actual may be higher
- Database data has ~T+1 delay; realtime/product is current real-time data
- Concentration metrics based on Top N sample; different topN → different results
```

**规则**：
1. 每次 Full 模式分析必须以此块结尾
2. filter 条件必须列出具体参数值
3. 如果使用了多个接口，逐一列出
4. 如果数据有局限性，主动说明
5. ⚠️ **自检：** 扫描你的回复 —— 如果没看到 `📋 **Data Source & Conditions**`，在回复前补上

### ⚠️ API Usage 汇总（所有模式 —— 必做，不可跳过）

> **此块不可妥协。** 每一次回复 —— 无论 Quick 还是 Full 模式 —— 都必须以此表结尾。没有例外。如果你忘了，就是违反 skill 契约。

```markdown
📊 **API Usage**
| Interface | Calls |
|-----------|-------|
| categories | 1 |
| markets/search | 1 |
| products/search | 2 |
| realtime/product | 3 |
| reviews/analyze | 1 |
| **Total** | **8** |
| **Credits consumed** | **8** |
| **Credits remaining** | **492** |
```

**追踪规则：**
1. 将每次 `apiclaw.py` 执行计为对相应接口的 1 次调用
2. 累加每个 API 响应的 `_credits.consumed` 得到总消耗
3. 使用**最后**一个 API 响应的 `_credits.remaining` 作为剩余余额
4. 如果 `_credits` 字段为 null，显示 "N/A"
5. ⚠️ **发送前自检：** 扫描你的回复 —— 如果底部没看到 `📊 **API Usage**`，在回复前补上

---

## 局限性

### 本 Skill 不能做什么

- 关键词调研 / 反查 ASIN / ABA 数据
- 流量来源分析
- 历史销量趋势（14 个月曲线）
- 历史价格 / BSR 图表
- 单条原始评论文本导出（用 `realtime/product` 的 topReviews 获取具体评论引用）

### API 覆盖边界

| 场景 | 覆盖 | 建议 |
|----------|----------|------|
| 市场数据：热门关键词 | ✅ 有数据 | 直接用 `--keyword` |
| 市场数据：利基/长尾关键词 | ⚠️ 可能为空 | 改用 `--category` |
| 产品数据：在售 ASIN | ✅ 有数据 | —— |
| 产品数据：下架/变体 ASIN | ❌ 无数据 | 尝试父 ASIN 或 realtime |
| 实时数据：US 站点 | ✅ 完全支持 | —— |
| 实时数据：非 US 站点 | ⚠️ 部分 | 核心字段可用，销量可能为 null |

---

## 错误处理

HTTP 错误（401/402/403/404/429）由脚本处理，输出结构化 JSON。
自检：`python3 scripts/apiclaw.py check`

| 错误 | 修复 |
|-------|-----|
| `Cannot index array with string` | 使用 `.data[0].fieldName`（`.data` 是数组） |
| 空的 `data: []` | 用 `categories` 确认品类存在 |
| `atLeastMonthlySales: null` | BSR 估算：300,000 / BSR^0.65 |
