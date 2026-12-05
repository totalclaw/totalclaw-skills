---
name: amazon-ppc-campaign
description: "面向卖家的亚马逊 PPC 广告活动搭建与优化工具。两种模式：(A) 搭建 — 从零设计完整的广告活动结构，包含关键词分组、出价计算和否定关键词列表；(B) 优化 — 利用搜索词报告审计现有广告活动，识别关键词漏斗机会，计算出价调整，并生成逐周行动计划。可与 amazon-keyword-research 集成以提供关键词输入。无需 API 密钥。适用场景：(1) 为新产品搭建亚马逊 PPC 广告活动，(2) 审计现有广告活动的表现和 ACoS，(3) 优化关键词出价和否定关键词，(4) 搭建 Auto/Manual/Exact 广告活动结构，(5) 分析搜索词报告寻找机会，(6) 计算盈亏平衡 ACoS 和目标 ACoS，(7) 将盈利的广告活动扩展到 Sponsored Brands 或 Display。"
description_en: "Amazon PPC campaign setup and optimization tool for sellers. Two modes: (A) Setup — design a complete campaign structure from scratch, including keyword grouping, bid calculations, and negative keyword lists; (B) Optimization — audit existing campaigns using search term reports, identify keyword funnel opportunities, calculate bid adjustments, and generate a week-by-week action plan. Integrates with amazon-keyword-research for keyword inputs. No API key required. Use when: (1) setting up Amazon PPC campaigns for a new product, (2) auditing existing campaign performance and ACoS, (3) optimizing keyword bids and negative keywords, (4) building Auto/Manual/Exact campaign structures, (5) analyzing search term reports for opportunities, (6) calculating break-even ACoS and target ACoS, (7) scaling profitable campaigns to Sponsored Brands or Display."
description_ar: "أداة لإنشاء حملات إعلانات Amazon PPC وتحسينها للم sellers. وضعان: (A) الإنشاء — تصميم هيكل حملة إعلانية كامل من الصفر، بما في ذلك تجميع الكلمات المفتاحية وحساب العروض وقوائم الكلمات المفتاحية السلبية؛ (B) التحسين — تدقيق الحملات الحالية باستخدام تقرير مصطلحات البحث، وتحديد فرص قمع الكلمات المفتاحية، وحساب تعديلات العروض، وإنشاء خطة عمل أسبوعية. يمكن دمجها مع amazon-keyword-research لتوفير مدخلات الكلمات المفتاحية. لا حاجة لمفتاح API. حالات الاستخدام: (1) إنشاء حملات Amazon PPC لمنتج جديد، (2) تدقيق أداء الحملات الحالية وACoS، (3) تحسين عروض الكلمات المفتاحية والكلمات السلبية، (4) إنشاء هيكل حملات Auto/Manual/Exact، (5) تحليل تقرير مصطلحات البحث لاكتشاف الفرص، (6) حساب ACoS نقطة التعادل وACoS المستهدف، (7) توسيع الحملات المربحة إلى Sponsored Brands أو Display."
description_ms: "Alat pembinaan dan pengoptimuman kempen iklan Amazon PPC untuk penjual. Dua mod: (A) Bina — reka struktur kempen lengkap dari awal, termasuk pengelompokan kata kunci, pengiraan bida dan senarai kata kunci negatif; (B) Optimum — audit kempen sedia ada menggunakan laporan istilah carian, kenal pasti peluang corong kata kunci, kira pelarasan bida dan jana pelan tindakan mingguan. Boleh disepadukan dengan amazon-keyword-research untuk input kata kunci. Tiada kunci API diperlukan. Digunakan untuk: (1) membina kempen Amazon PPC untuk produk baharu, (2) mengaudit prestasi dan ACoS kempen sedia ada, (3) mengoptimumkan bida kata kunci dan kata kunci negatif, (4) membina struktur kempen Auto/Manual/Exact, (5) menganalisis laporan istilah carian untuk peluang, (6) mengira ACoS pulang modal dan ACoS sasaran, (7) mengembangkan kempen menguntungkan ke Sponsored Brands atau Display."
description_vi: "Công cụ xây dựng và tối ưu chiến dịch quảng cáo Amazon PPC dành cho người bán. Hai chế độ: (A) Xây dựng — thiết kế cấu trúc chiến dịch hoàn chỉnh từ đầu, bao gồm nhóm từ khóa, tính toán giá thầu và danh sách từ khóa phủ định; (B) Tối ưu — kiểm tra các chiến dịch hiện có bằng báo cáo search term, xác định cơ hội phễu từ khóa, tính toán điều chỉnh giá thầu và tạo kế hoạch hành động theo từng tuần. Có thể tích hợp với amazon-keyword-research để cung cấp đầu vào từ khóa. Không cần API key. Dùng khi: (1) xây dựng chiến dịch Amazon PPC cho sản phẩm mới, (2) kiểm tra hiệu suất và ACoS của chiến dịch hiện có, (3) tối ưu giá thầu từ khóa và từ khóa phủ định, (4) xây dựng cấu trúc chiến dịch Auto/Manual/Exact, (5) phân tích báo cáo search term để tìm cơ hội, (6) tính ACoS hòa vốn và ACoS mục tiêu, (7) mở rộng chiến dịch có lợi nhuận sang Sponsored Brands hoặc Display."
metadata: {"nexscope":{"emoji":"📢","category":"amazon"}}
---

# Amazon PPC Campaign Optimization 📢

Build profitable PPC campaign structures from scratch, or audit and optimize existing campaigns with data-driven bid adjustments. No API key — works out of the box.

## Installation

```bash
npx skills add nexscope-ai/Amazon-Skills --skill amazon-ppc -g
```

## Two Modes

| Mode | When to Use | Input | Output |
|------|-------------|-------|--------|
| **A — Build** | Launching PPC for a new product | Product info + keywords + margins | Complete campaign blueprint + keyword groupings + initial bids |
| **B — Optimize** | Improving existing campaigns | Campaign data + search term reports + current ACoS | Optimization plan + bid adjustments + negative keyword list |

## Capabilities

- **ACoS financial framework**: Calculate break-even ACoS, target ACoS, and Max CPC from product margins — the foundation for every bid decision
- **Campaign architecture design**: Build a structured Auto → Broad → Exact funnel with proper negative keyword isolation between campaigns
- **Keyword grouping**: Organize keywords into campaign buckets with match types and initial bids based on confidence level
- **Bid optimization**: Apply ACoS-based bid adjustment rules using industry-standard formulas (cut/increase by percentage based on ACoS range)
- **Keyword funnel analysis**: Identify migration opportunities (Auto→Broad→Exact) and wasted spend (high-click zero-sale terms)
- **Negative keyword management**: Generate seed lists (cross-campaign, irrelevant terms, generic waste modifiers) and ongoing additions from search term data
- **Search term report analysis**: Parse user-provided campaign data to find profitable terms, wasteful terms, and optimization gaps
- **Competitor ASIN targeting**: Build product targeting campaigns aimed at competitor product pages
- **Integration chain**: Works with [amazon-keyword-research](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-keyword-research) for keyword input and [amazon-listing-optimization](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-listing-optimization) for pre-launch listing quality checks

## Usage Examples

### Mode A — Build New Campaigns

```
I'm launching a portable blender on Amazon US. Price: $39.99. Product cost: $8, shipping: $3, Amazon fees: $7.50. Here are my keywords: portable blender, personal blender, smoothie maker. Build me a PPC campaign structure.
```

```
Use amazon-keyword-research to find keywords for "bamboo cutting board", then build a PPC campaign structure. Product costs $6, sells for $29.99. Brand new product launch.
```

```
I want to advertise my dog t-shirt (ASIN B0D72TSM62, price $5.99, cost $2). Look at competitors B0CMD17929 and B0B76519ZG, extract their keywords, and build my PPC campaigns.
```

### Mode B — Optimize Existing Campaigns

```
My PPC ACoS is 58% and my target is 30%. I have 3 campaigns: Auto ($800/month, ACoS 67%), Manual Broad ($1,100, ACoS 48%), Manual Exact ($500, ACoS 33%). Product margin is 54%. Help me optimize.
```

```
Here's my search term report [paste CSV data]. Break-even ACoS is 40%. Find wasted spend, tell me what to negate and what to migrate.
```

```
Weekly PPC check: here are this week's search terms with clicks and sales [data]. Add negatives for 10+ clicks with no sales, move 2+ orders to Exact.
```

### Short Prompts Work Too

```
Help me set up PPC for my product B0D72TSM62
```
```
My ACoS is too high, help me fix it
```
```
I want to start advertising on Amazon
```

---

## How This Skill Collects Information

Users rarely provide everything upfront — and they don't need to. This skill follows a **progressive information gathering** approach:

**Step 1: Extract from the prompt.** Parse whatever the user already provided — ASIN, price, ACoS numbers, campaign names, keywords, etc.

**Step 2: Auto-discover.** If an ASIN is given, run the bundled `scripts/fetch-competitor.sh <ASIN>` to get price, category, BSR, and competitor context. This script handles Amazon's anti-bot protections. If the user mentions a product type without an ASIN, use `web_search` to understand the market.

**Step 3: Identify gaps.** Compare what you have against what's needed (see the Required Information tables in Mode A Step A1 and Mode B Step B1 below). Focus on what's **critical** to proceed:
- Mode A critical: **product costs** (to calculate ACoS) + **monthly ad budget** (to size campaigns) + **keywords or competitor ASINs** (to build campaigns)
- Mode B critical: **current ACoS** + **profit margin** (to know the gap and set targets)

**Step 4: One consolidated follow-up.** Ask only for missing critical items — in one conversational message, not a questionnaire:

```
Mode A example:
"I found your product — Paiaite Dog T-Shirt, $5.99 on Amazon. To build your
campaigns, I need three things:
  1. Your product cost per unit (so I can calculate your break-even ACoS)
  2. Your monthly ad budget (so I can size the campaigns right)
  3. Any target keywords or competitor ASINs? (Or I can research for you)"

Mode B example:
"Got it — ACoS is too high. To give you specific actions, can you share:
  1. Your profit margin (or product cost, I'll calculate it)
  2. Which campaigns are running and their rough ACoS?
Search term report data is a bonus but not required to start."
```

**Step 5: Use estimates when stuck.** If the user can't provide something (e.g., doesn't know exact fees), use reasonable category-based estimates and clearly note the assumption. Never block progress waiting for perfect data.

---

## Key Concepts

Three formulas drive every recommendation in this skill. They're introduced here and applied in Step A2 (for Mode A) and Step B2 (for Mode B).

**Break-even ACoS** = Profit margin before ad spend. If your product sells for $40 with $15 in costs after Amazon fees, your margin is $25/$40 = 62.5%. At 62.5% ACoS you spend all profit on ads — break even.

**Target ACoS** = Break-even ACoS − Desired profit margin. Want 25% profit after ads? Target ACoS = 62.5% − 25% = 37.5%.

**Keyword Funnel** = The core PPC optimization loop, applied in Steps A4/A6 (building) and B3 (optimizing):
```
Auto Campaign (discover new terms)
    ↓ terms with 2+ orders
Manual Broad (test at broader match)
    ↓ terms with 2+ sales
Manual Exact (scale winners with precision)

At each step: add the migrated term as NEGATIVE in the source campaign to prevent duplicate spend.
```

---

## Mode A Workflow — Build Campaign Structure

### Step A1: Collect Product Info

The following details are needed. Many can be extracted automatically (see "How This Skill Collects Information" above) — only ask for what's truly missing.

| Detail | How to Get It | Critical? |
|--------|--------------|:---------:|
| ASIN | From user's prompt | Helpful |
| Product name and category | Fetch from ASIN or ask | Helpful |
| Selling price | Fetch from ASIN or ask | ✅ Yes |
| Product cost (landed) | Must ask user | ✅ Yes |
| Monthly ad budget | Must ask user | ✅ Yes |
| Amazon fees (referral + FBA) | Estimate ~15% referral + FBA by size | Can estimate |
| Launch vs mature product | Ask or infer from context | Helpful |

### Step A2: Calculate ACoS Targets

Using the formulas from Key Concepts, compute the financial framework that governs all bid decisions:

```
📊 PPC FINANCIAL FRAMEWORK

Selling Price:           $39.99
Total Costs:             $18.50 (product $8 + shipping $3 + Amazon fees $7.50)
Profit Before Ads:       $21.49
Profit Margin:           53.7%

Break-even ACoS:         53.7% (spending ALL profit on ads)
Target ACoS (Mature):    30.0% (keeps ~24% profit margin)
Target ACoS (Launch):    50.0% (aggressive — acceptable for first 4-8 weeks)

Max CPC at Target ACoS:  $1.20 (at 10% conversion rate)
Formula: Max CPC = Selling Price × Target ACoS × Conversion Rate
```

If user doesn't know their conversion rate, use category benchmarks: 10-15% is average.

### Step A3: Collect Keywords

Keywords can come from three sources (use one or combine):

1. **From [amazon-keyword-research](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-keyword-research) skill** (recommended): Run keyword research first, then feed the ranked keyword list into this skill.
2. **From competitor ASINs**: User provides 1-3 competitor ASINs → run `scripts/fetch-competitor.sh <ASIN>` for each → extract keywords from their titles and bullet points. The script returns title, brand, bullets, price, category, BSR, and review count.
3. **From user's list**: User provides their own keywords (e.g., from Helium 10, search term reports, or manual research).

Additionally, expand keywords using Amazon autocomplete: `curl -s "https://completion.amazon.com/api/2017/suggestions?mid=ATVPDKIKX0DER&alias=aps&prefix=<URL-ENCODED-KEYWORD>" | python3 -c "import sys,json; [print(s['value']) for s in json.load(sys.stdin).get('suggestions',[])]"`

### Step A4: Build Campaign Structure and Group Keywords

**Default: 4 campaigns.** This is the standard structure for a new product launch:

| Priority | Campaign | What It Does | Always Include? |
|:--------:|----------|--------------|:---------------:|
| 1 | **Auto Discovery** | Amazon auto-matches your ad to search terms — collects data on what shoppers actually search | ✅ Yes |
| 2 | **Manual Exact** | Your top 10-15 proven keywords with exact match — highest control, lowest ACoS | ✅ Yes |
| 3 | **Manual Broad** | All research keywords with broad match — discovers variations and long-tail terms | ✅ Yes |
| 4 | **Product Targeting** | Shows your ad on competitor product pages — steals their traffic | ✅ If competitor ASINs available |

**If budget is tight:** Launch Priority 1+2 first (Auto + Exact). Add Priority 3 after one week of data. Add Priority 4 when you have competitor ASINs identified.

Organize keywords into these campaign buckets:

See the **Mode A Output** template below for the exact format of keyword groupings per campaign.

### Step A5: Set Initial Bids

**Max CPC (from Step A2) is your profitability ceiling** — not your actual bid. Actual competitive bids depend on the category and keyword competition.

**How to recommend bids:**
1. Calculate Max CPC as the financial guardrail (what you can afford)
2. For actual starting bids, tell the user to check Amazon's **suggested bid range** when creating the campaign in Seller Central — this reflects real auction data
3. If Amazon's suggested bid > Max CPC, flag the gap and explain: either accept a loss (ranking launch), raise product price, or skip that keyword

**When you don't have suggested bid data**, use these category-relative starting points:
| Campaign Type | Starting Bid | Adjust After |
|--------------|-------------|-------------|
| Manual Exact | Amazon suggested bid or Max CPC (whichever is lower) | 7 days with 20+ clicks |
| Manual Broad | 70-80% of Exact bid | 7 days |
| Auto | 50-70% of Exact bid | 7 days |
| Product Targeting | 50-70% of Exact bid | 7 days |

**Important:** These are starting points. The real optimization happens after 1-2 weeks of data — adjust based on actual ACoS per keyword.

### Step A6: Build Negative Keyword Seed List

Generate an initial negative keyword list before launch. Three types:

1. **Cross-campaign negatives**: Add all Exact campaign keywords as negatives in Broad and Auto campaigns (prevents internal competition — this is the Keyword Funnel isolation from Key Concepts).
2. **Irrelevant term negatives**: Terms that share words with your product but are wrong category/intent. Example for "bamboo cutting board":
   - Wrong material: "plastic cutting board", "glass cutting board"
   - Wrong product: "cutting board oil", "cutting board stand"
   - Wrong intent: "how to clean cutting board", "cutting board DIY"
3. **Generic waste negatives**: Common low-intent modifiers: "free", "cheap", "used", "DIY", "review", "reddit", "how to"

### Step A7: Generate Campaign Blueprint

Compile everything from Steps A1-A6 into the final deliverable. Follow the **Mode A Output** template in the Output Formats section below.

---

## Mode B Workflow — Optimize Existing Campaigns

### Step B1: Collect Campaign Data

The following details are needed. Follow the same progressive gathering approach — extract from the user's prompt first, then ask for missing critical items in one follow-up (see "How This Skill Collects Information" above).

| Detail | Critical? | Notes |
|--------|:---------:|-------|
| Campaign names and types | ✅ Yes | Auto/Manual/Broad/Exact |
| Overall ACoS | ✅ Yes | And per-campaign if available |
| Monthly ad spend and ad sales | ✅ Yes | For budget efficiency analysis |
| Product profit margin | ✅ Yes | To calculate break-even ACoS |
| Top spending keywords + their ACoS | Helpful | Enables specific bid adjustments |
| Search term report (CSV) | Bonus | Enables keyword funnel analysis |
| CTR and conversion rates | Bonus | Deeper performance insights |

### Step B2: Performance Audit

Using the ACoS formulas from Key Concepts, analyze across five dimensions: (1) Financial Health — break-even vs current ACoS, monthly profit/loss; (2) Campaign Efficiency — per-campaign ACoS with 🔴🟡🟢 status; (3) Keyword Performance — group keywords by profitable/marginal/unprofitable/zero-sales; (4) Budget Allocation — is spend proportional to revenue? recommend shifts; (5) Missed Opportunities — converting terms not in Manual, high-spend zero-sale terms without negatives, underfunded winners.

### Step B3: Keyword Funnel Analysis

Apply the Keyword Funnel from Key Concepts to the user's actual data. Three actions:
- **Migrate up** (2+ orders): Auto → Exact or Broad → Exact. Add as negative in source campaign.
- **Add negatives** (10+ clicks, 0 sales): Add as negative exact or phrase in the source campaign.
- **Watch list** (<20 clicks): Not enough data yet — flag for next review cycle.

### Step B4: Bid Adjustments

Apply ACoS-based bid adjustments to keywords with 20+ clicks (minimum for statistical significance):
- ACoS > 200%: cut bid 30-50%
- ACoS 100-199%: cut bid 20%
- ACoS target+10% to 99%: cut bid 10-15%
- ACoS at target (±10%): no change
- ACoS below target: increase bid 10-20%
- 10+ clicks with 0 sales: pause keyword

Output a table: Keyword | Current Bid | Current ACoS | New Bid | Reason

### Step B5: Generate Optimization Action Plan

Compile everything from Steps B1-B4 into a prioritized action plan. Follow the **Mode B Output** template in the Output Formats section below.

---

## Output Formats

The primary deliverable is always an **actionable campaign plan** the seller can implement directly in Seller Central.

### Mode A Output — New Campaign Blueprint

```
# ✅ PPC Campaign Blueprint — Ready to Implement

## Financial Framework
Selling Price: $XX.XX | Profit Before Ads: $XX.XX | Break-even ACoS: XX%
Target ACoS (Launch): XX% | Target ACoS (Mature): XX%
Max CPC: $X.XX (at XX% conversion rate)

## How These Campaigns Work Together

Standard: 4 campaigns. If budget is tight, start P1+P2, add the rest later.

  Auto (P1) → finds new search terms        ↓ terms with 2+ orders
  Broad (P3) → tests keywords at wider match ↓ terms with 2+ sales
  Exact (P2) → best keywords, lowest ACoS
  Product Targeting (P4) → ads on competitor pages

Separate campaigns prevent internal competition (bidding against yourself).

## Campaign Setup — Follow This in Seller Central

For each campaign below, create it in Seller Central with these exact settings.
Bids marked "use suggested" mean: use Amazon's suggested bid shown during setup.
If suggested bid > your Max CPC, that keyword may not be profitable — see the
⚠️ flag in the Financial Framework for guidance.

### Campaign 1: [Product] - Auto Discovery (Priority 1)
CAMPAIGN SETTINGS:
  Campaign Name:    [Product] - Auto
  Daily Budget:     $XX
  Start Date:       [today]
  End Date:         No end date
  Bid Strategy:     Dynamic Bids - Down Only

AD GROUP:
  Ad Group Name:    Auto - Discovery
  Default Bid:      $X.XX (use suggested bid × 0.5-0.7)
  ASIN:             [your ASIN]

KEYWORDS:           None — Amazon auto-selects based on your listing

NEGATIVE KEYWORDS:
  [keyword] | Negative Exact
  [keyword] | Negative Exact
  (add all Exact campaign keywords here — prevents Auto from
   competing with Exact on the same terms)

### Campaign 2: [Product] - Manual Exact (Priority 2)
CAMPAIGN SETTINGS:
  Campaign Name:    [Product] - Exact
  Daily Budget:     $XX
  Start Date:       [today]
  End Date:         No end date
  Bid Strategy:     Fixed Bids

AD GROUP:
  Ad Group Name:    Exact - Primary
  Default Bid:      $X.XX (use suggested bid, or Max CPC if lower)
  ASIN:             [your ASIN]

KEYWORDS:
  [keyword] | Exact | $X.XX (use suggested bid)
  [keyword] | Exact | $X.XX
  [10-15 keywords, each with match type and bid]

NEGATIVE KEYWORDS:  None needed (exact match is already precise)

### Campaign 3: [Product] - Manual Broad (Priority 3)
CAMPAIGN SETTINGS:
  Campaign Name:    [Product] - Broad
  Daily Budget:     $XX
  Start Date:       [today or Week 2]
  End Date:         No end date
  Bid Strategy:     Dynamic Bids - Down Only

AD GROUP:
  Ad Group Name:    Broad - Discovery
  Default Bid:      $X.XX (use suggested bid × 0.7-0.8)
  ASIN:             [your ASIN]

KEYWORDS:
  [keyword] | Broad | $X.XX
  [keyword] | Broad | $X.XX
  [15-20 keywords]

NEGATIVE KEYWORDS:
  [keyword] | Negative Exact
  (add all Exact campaign keywords — prevents Broad from competing)

### Campaign 4: [Product] - Product Targeting (Priority 4)
CAMPAIGN SETTINGS:
  Campaign Name:    [Product] - ASIN Targeting
  Daily Budget:     $XX
  Start Date:       [today or Week 2]
  End Date:         No end date
  Bid Strategy:     Fixed Bids

AD GROUP:
  Ad Group Name:    Competitor ASINs
  Default Bid:      $X.XX (use suggested bid × 0.5-0.7)
  ASIN:             [your ASIN]

TARGETS:
  B0XXXXXXXX | [competitor name, price, reviews] | $X.XX
  B0XXXXXXXX | [competitor name, price, reviews] | $X.XX

NEGATIVE KEYWORDS:
  [your own ASIN] | Negative Exact (prevent ads on your own page)

## Negative Keyword Master List (apply to Auto + Broad + Product Targeting)
  [term] | Negative Exact     (irrelevant terms)
  [term] | Negative Phrase     (waste modifiers: free, cheap, used, DIY, etc.)

## Budget Summary
| Campaign | Priority | Daily | Monthly | Role |
|----------|:--------:|-------|---------|------|
| Auto     | P1 | $XX | $XXX | Discover search terms |
| Exact    | P2 | $XX | $XXX | Scale best keywords |
| Broad    | P3 | $XX | $XXX | Test variations |
| Product  | P4 | $XX | $XXX | Competitor pages |
| TOTAL    |    | $XX | $XXX | |

## Launch Schedule
Day 1:  Create P1 (Auto) + P2 (Exact). Check that ads are active.
Day 3:  Check impressions. If very low, your bids are below competitive
        range — increase toward Amazon's suggested bid.
Day 7:  Add P3 (Broad) + P4 (Product Targeting). Review Auto search
        terms — add obvious negatives.
Day 14: Full analysis — migrate winners (2+ orders) from Auto/Broad → Exact.
Day 21: Bid optimization — adjust bids for keywords with 20+ clicks.

---

# 📊 Campaign Design Rationale

## Keyword Sources
[How keywords were discovered — fetch-competitor.sh, autocomplete, etc.]

## Bid Notes
Max CPC (profitability ceiling): $X.XX
Amazon suggested bids for this category typically range $X.XX - $X.XX.
[Flag any keywords where suggested bid > Max CPC and explain the tradeoff]
```

### Mode B Output — Optimization Report

```
# ✅ PPC Optimization Actions — Ready to Implement

## Priority 1: Immediate Negative Keywords (Do Today)
Add these as Negative Exact in their respective campaigns:
  Campaign "[name]": "term1", "term2", "term3"
  Campaign "[name]": "term4", "term5"
Expected savings: $XXX/month

## Priority 2: Keyword Migrations (This Week)
Move to Manual Exact (and add as negative in source):
  "[keyword]" from Auto → Exact, bid: $X.XX
  "[keyword]" from Broad → Exact, bid: $X.XX

## Priority 3: Bid Adjustments (This Week)
  "[keyword]": $X.XX → $X.XX (ACoS XX% → target XX%)
  "[keyword]": $X.XX → $X.XX (increase — profitable at XX%)
  "[keyword]": PAUSE (XX clicks, 0 sales)

## Priority 4: Budget Reallocation (Next Week)
  Auto: $XX/day → $XX/day (reduce — low efficiency)
  Exact: $XX/day → $XX/day (increase — best ACoS)

---

# 📊 Full Audit Report

## Performance Summary
| Metric | Current | Target | Status |
|--------|---------|--------|--------|
| Overall ACoS | XX% | XX% | 🔴🟡🟢 |
| TACoS | XX% | <XX% | 🔴🟡🟢 |
| Monthly Ad Profit | $XXX | $XXX | 🔴🟡🟢 |
| Budget Utilization | XX% | >90% | 🔴🟡🟢 |

## Keyword Funnel Analysis
[Full table from Step B3]

## Bid Adjustment Details  
[Full table from Step B4]

## Week-by-Week Action Plan
Week 1: [specific tasks with expected outcomes]
Week 2: [specific tasks]
Week 3: [specific tasks]
Week 4: [review and next cycle planning]

## Expected Results After 4 Weeks
ACoS: XX% → XX%
Monthly savings: $XXX
Sales increase: +XX% (from better targeting)
```

---

## Ongoing Management & Integration

After setup, offer weekly reminders (cron/heartbeat): search term analysis + bid adjustments + monthly full audit. Recommended skill chain: [amazon-keyword-research](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-keyword-research) → [amazon-listing-optimization](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-listing-optimization) → amazon-ppc. Always check listing quality before spending on ads. More skills: [Amazon-Skills](https://github.com/nexscope-ai/Amazon-Skills) | [eCommerce-Skills](https://github.com/nexscope-ai/eCommerce-Skills)

## Limitations

This skill uses publicly available data and user-provided campaign reports. It cannot access Seller Central directly, pull real-time bid landscapes, or automate campaign changes via API. For deeper PPC analytics with automated bid management, check out **[Nexscope](https://www.nexscope.ai/)** — Your AI Assistant for smarter E-commerce decisions.

---

**Built by [Nexscope](https://www.nexscope.ai/)** — research, validate, and act on e-commerce opportunities with AI.

---

## 中文说明

# 亚马逊 PPC 广告活动优化 📢

从零搭建可盈利的 PPC 广告活动结构，或通过数据驱动的出价调整审计和优化现有广告活动。无需 API 密钥 — 开箱即用。

## 安装

```bash
npx skills add nexscope-ai/Amazon-Skills --skill amazon-ppc -g
```

## 两种模式

| 模式 | 何时使用 | 输入 | 输出 |
|------|----------|------|------|
| **A — 搭建** | 为新产品启动 PPC | 产品信息 + 关键词 + 利润率 | 完整广告活动蓝图 + 关键词分组 + 初始出价 |
| **B — 优化** | 改进现有广告活动 | 广告活动数据 + 搜索词报告 + 当前 ACoS | 优化计划 + 出价调整 + 否定关键词列表 |

## 能力

- **ACoS 财务框架**：根据产品利润率计算盈亏平衡 ACoS、目标 ACoS 和最高 CPC — 每一个出价决策的基础
- **广告活动架构设计**：搭建结构化的 Auto → Broad → Exact 漏斗，并在各广告活动之间做好否定关键词隔离
- **关键词分组**：根据置信度，将关键词按匹配类型和初始出价归入各广告活动桶
- **出价优化**：使用行业标准公式应用基于 ACoS 的出价调整规则（根据 ACoS 区间按百分比削减/提高）
- **关键词漏斗分析**：识别迁移机会（Auto→Broad→Exact）和浪费性支出（高点击零成交词）
- **否定关键词管理**：生成种子列表（跨广告活动、不相关词、通用浪费修饰词），并从搜索词数据中持续补充
- **搜索词报告分析**：解析用户提供的广告活动数据，找出盈利词、浪费词和优化空白
- **竞品 ASIN 定向**：搭建针对竞品产品页面的产品定向广告活动
- **集成链路**：可与 [amazon-keyword-research](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-keyword-research) 配合提供关键词输入，并与 [amazon-listing-optimization](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-listing-optimization) 配合做上架前的 Listing 质量检查

## 用法示例

### 模式 A — 搭建新广告活动

```
I'm launching a portable blender on Amazon US. Price: $39.99. Product cost: $8, shipping: $3, Amazon fees: $7.50. Here are my keywords: portable blender, personal blender, smoothie maker. Build me a PPC campaign structure.
```

```
Use amazon-keyword-research to find keywords for "bamboo cutting board", then build a PPC campaign structure. Product costs $6, sells for $29.99. Brand new product launch.
```

```
I want to advertise my dog t-shirt (ASIN B0D72TSM62, price $5.99, cost $2). Look at competitors B0CMD17929 and B0B76519ZG, extract their keywords, and build my PPC campaigns.
```

### 模式 B — 优化现有广告活动

```
My PPC ACoS is 58% and my target is 30%. I have 3 campaigns: Auto ($800/month, ACoS 67%), Manual Broad ($1,100, ACoS 48%), Manual Exact ($500, ACoS 33%). Product margin is 54%. Help me optimize.
```

```
Here's my search term report [paste CSV data]. Break-even ACoS is 40%. Find wasted spend, tell me what to negate and what to migrate.
```

```
Weekly PPC check: here are this week's search terms with clicks and sales [data]. Add negatives for 10+ clicks with no sales, move 2+ orders to Exact.
```

### 简短提示也可以

```
Help me set up PPC for my product B0D72TSM62
```
```
My ACoS is too high, help me fix it
```
```
I want to start advertising on Amazon
```

---

## 本技能如何收集信息

用户很少会一开始就提供全部信息 — 也不需要。本技能遵循**渐进式信息收集**方法：

**第 1 步：从提示中提取。** 解析用户已经提供的一切 — ASIN、价格、ACoS 数字、广告活动名称、关键词等。

**第 2 步：自动发现。** 如果给出了 ASIN，运行随附的 `scripts/fetch-competitor.sh <ASIN>` 以获取价格、类目、BSR 和竞品上下文。该脚本可处理亚马逊的反爬保护。如果用户提到某种产品类型但没有 ASIN，使用 `web_search` 了解市场。

**第 3 步：识别缺口。** 将你已有的信息与所需信息对比（参见下文模式 A 步骤 A1 和模式 B 步骤 B1 中的"所需信息"表格）。聚焦于推进所**必需**的信息：
- 模式 A 必需：**产品成本**（用于计算 ACoS）+ **月度广告预算**（用于确定广告活动规模）+ **关键词或竞品 ASIN**（用于搭建广告活动）
- 模式 B 必需：**当前 ACoS** + **利润率**（用于了解差距并设定目标）

**第 4 步：一次性的统一追问。** 仅询问缺失的必需项 — 用一条对话式消息，而不是问卷：

```
Mode A example:
"I found your product — Paiaite Dog T-Shirt, $5.99 on Amazon. To build your
campaigns, I need three things:
  1. Your product cost per unit (so I can calculate your break-even ACoS)
  2. Your monthly ad budget (so I can size the campaigns right)
  3. Any target keywords or competitor ASINs? (Or I can research for you)"

Mode B example:
"Got it — ACoS is too high. To give you specific actions, can you share:
  1. Your profit margin (or product cost, I'll calculate it)
  2. Which campaigns are running and their rough ACoS?
Search term report data is a bonus but not required to start."
```

**第 5 步：卡住时使用估算值。** 如果用户无法提供某项（例如不知道确切费用），使用基于类目的合理估算值，并清楚地标注该假设。绝不要为了等待完美数据而阻断进度。

---

## 核心概念

三个公式驱动本技能中的每一条建议。它们在此处介绍，并在步骤 A2（模式 A）和步骤 B2（模式 B）中应用。

**盈亏平衡 ACoS** = 广告支出前的利润率。如果你的产品售价 $40，在扣除亚马逊费用后成本为 $15，那么你的利润率是 $25/$40 = 62.5%。在 62.5% 的 ACoS 下，你将全部利润都花在广告上 — 盈亏平衡。

**目标 ACoS** = 盈亏平衡 ACoS − 期望利润率。想在广告后保留 25% 利润？目标 ACoS = 62.5% − 25% = 37.5%。

**关键词漏斗** = PPC 优化的核心循环，应用于步骤 A4/A6（搭建）和 B3（优化）：
```
Auto Campaign (discover new terms)
    ↓ terms with 2+ orders
Manual Broad (test at broader match)
    ↓ terms with 2+ sales
Manual Exact (scale winners with precision)

At each step: add the migrated term as NEGATIVE in the source campaign to prevent duplicate spend.
```

---

## 模式 A 工作流 — 搭建广告活动结构

### 步骤 A1：收集产品信息

需要以下信息。其中许多可自动提取（参见上文"本技能如何收集信息"） — 只需询问真正缺失的部分。

| 信息项 | 如何获取 | 是否必需？ |
|--------|----------|:----------:|
| ASIN | 来自用户提示 | 有帮助 |
| 产品名称和类目 | 从 ASIN 获取或询问 | 有帮助 |
| 售价 | 从 ASIN 获取或询问 | ✅ 是 |
| 产品成本（到岸价） | 必须询问用户 | ✅ 是 |
| 月度广告预算 | 必须询问用户 | ✅ 是 |
| 亚马逊费用（佣金 + FBA） | 估算约 15% 佣金 + 按尺寸的 FBA | 可估算 |
| 新品 vs 成熟产品 | 询问或从上下文推断 | 有帮助 |

### 步骤 A2：计算 ACoS 目标

使用核心概念中的公式，计算支配所有出价决策的财务框架：

```
📊 PPC FINANCIAL FRAMEWORK

Selling Price:           $39.99
Total Costs:             $18.50 (product $8 + shipping $3 + Amazon fees $7.50)
Profit Before Ads:       $21.49
Profit Margin:           53.7%

Break-even ACoS:         53.7% (spending ALL profit on ads)
Target ACoS (Mature):    30.0% (keeps ~24% profit margin)
Target ACoS (Launch):    50.0% (aggressive — acceptable for first 4-8 weeks)

Max CPC at Target ACoS:  $1.20 (at 10% conversion rate)
Formula: Max CPC = Selling Price × Target ACoS × Conversion Rate
```

如果用户不知道自己的转化率，使用类目基准：10-15% 为平均水平。

### 步骤 A3：收集关键词

关键词可来自三个来源（任选其一或组合使用）：

1. **来自 [amazon-keyword-research](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-keyword-research) 技能**（推荐）：先进行关键词调研，然后将排序后的关键词列表输入本技能。
2. **来自竞品 ASIN**：用户提供 1-3 个竞品 ASIN → 对每个运行 `scripts/fetch-competitor.sh <ASIN>` → 从其标题和五点描述中提取关键词。该脚本返回标题、品牌、五点描述、价格、类目、BSR 和评论数。
3. **来自用户的列表**：用户提供自己的关键词（例如来自 Helium 10、搜索词报告或人工调研）。

此外，使用亚马逊自动补全扩展关键词：`curl -s "https://completion.amazon.com/api/2017/suggestions?mid=ATVPDKIKX0DER&alias=aps&prefix=<URL-ENCODED-KEYWORD>" | python3 -c "import sys,json; [print(s['value']) for s in json.load(sys.stdin).get('suggestions',[])]"`

### 步骤 A4：搭建广告活动结构并分组关键词

**默认：4 个广告活动。** 这是新产品上市的标准结构：

| 优先级 | 广告活动 | 作用 | 是否始终包含？ |
|:------:|----------|------|:--------------:|
| 1 | **Auto Discovery** | 亚马逊自动将你的广告匹配到搜索词 — 收集购物者实际搜索内容的数据 | ✅ 是 |
| 2 | **Manual Exact** | 你最优的 10-15 个已验证关键词，精确匹配 — 控制力最强，ACoS 最低 | ✅ 是 |
| 3 | **Manual Broad** | 所有调研关键词，广泛匹配 — 发现变体和长尾词 | ✅ 是 |
| 4 | **Product Targeting** | 将你的广告展示在竞品产品页上 — 抢夺其流量 | ✅ 如有竞品 ASIN |

**如果预算紧张：** 先启动优先级 1+2（Auto + Exact）。在积累一周数据后加入优先级 3。在识别出竞品 ASIN 后加入优先级 4。

将关键词归入这些广告活动桶：

请参见下文的 **模式 A 输出** 模板，了解每个广告活动中关键词分组的确切格式。

### 步骤 A5：设置初始出价

**最高 CPC（来自步骤 A2）是你的盈利上限** — 而不是你的实际出价。实际有竞争力的出价取决于类目和关键词竞争。

**如何建议出价：**
1. 计算最高 CPC 作为财务护栏（你能承受的上限）
2. 对于实际起始出价，告诉用户在 Seller Central 中创建广告活动时查看亚马逊的**建议出价区间** — 这反映了真实的竞价数据
3. 如果亚马逊的建议出价 > 最高 CPC，标记这一差距并说明：要么接受亏损（冲排名上市），要么提高产品价格，要么放弃该关键词

**当你没有建议出价数据时**，使用这些基于类目的起始点：
| 广告活动类型 | 起始出价 | 多久后调整 |
|--------------|----------|------------|
| Manual Exact | 亚马逊建议出价或最高 CPC（取较低者） | 7 天且 20+ 点击 |
| Manual Broad | Exact 出价的 70-80% | 7 天 |
| Auto | Exact 出价的 50-70% | 7 天 |
| Product Targeting | Exact 出价的 50-70% | 7 天 |

**重要：** 这些只是起始点。真正的优化发生在积累 1-2 周数据之后 — 根据每个关键词的实际 ACoS 进行调整。

### 步骤 A6：搭建否定关键词种子列表

在上市前生成一份初始否定关键词列表。三种类型：

1. **跨广告活动否定**：将所有 Exact 广告活动的关键词作为否定词加入 Broad 和 Auto 广告活动（防止内部竞争 — 这就是核心概念中的关键词漏斗隔离）。
2. **不相关词否定**：与你产品有共同词但属于错误类目/意图的词。以 "bamboo cutting board" 为例：
   - 错误材质："plastic cutting board"、"glass cutting board"
   - 错误产品："cutting board oil"、"cutting board stand"
   - 错误意图："how to clean cutting board"、"cutting board DIY"
3. **通用浪费否定**：常见的低意图修饰词："free"、"cheap"、"used"、"DIY"、"review"、"reddit"、"how to"

### 步骤 A7：生成广告活动蓝图

将步骤 A1-A6 的所有内容汇编成最终交付物。遵循下文"输出格式"小节中的 **模式 A 输出** 模板。

---

## 模式 B 工作流 — 优化现有广告活动

### 步骤 B1：收集广告活动数据

需要以下信息。遵循同样的渐进式收集方法 — 先从用户提示中提取，然后在一次追问中询问缺失的必需项（参见上文"本技能如何收集信息"）。

| 信息项 | 是否必需？ | 备注 |
|--------|:----------:|------|
| 广告活动名称和类型 | ✅ 是 | Auto/Manual/Broad/Exact |
| 整体 ACoS | ✅ 是 | 如有，也包括各广告活动的 ACoS |
| 月度广告支出和广告销售额 | ✅ 是 | 用于预算效率分析 |
| 产品利润率 | ✅ 是 | 用于计算盈亏平衡 ACoS |
| 高支出关键词 + 其 ACoS | 有帮助 | 可进行具体的出价调整 |
| 搜索词报告（CSV） | 加分项 | 可进行关键词漏斗分析 |
| 点击率和转化率 | 加分项 | 更深入的表现洞察 |

### 步骤 B2：表现审计

使用核心概念中的 ACoS 公式，从五个维度分析：(1) 财务健康 — 盈亏平衡 vs 当前 ACoS、月度盈亏；(2) 广告活动效率 — 各广告活动 ACoS 配以 🔴🟡🟢 状态；(3) 关键词表现 — 将关键词按盈利/勉强/亏损/零成交分组；(4) 预算分配 — 支出是否与收入成比例？建议调整；(5) 错失的机会 — 不在 Manual 中的成交词、无否定词的高支出零成交词、资金不足的优胜者。

### 步骤 B3：关键词漏斗分析

将核心概念中的关键词漏斗应用到用户的实际数据上。三种动作：
- **向上迁移**（2+ 订单）：Auto → Exact 或 Broad → Exact。在源广告活动中加为否定词。
- **添加否定**（10+ 点击，0 成交）：在源广告活动中加为否定精确或短语匹配。
- **观察列表**（<20 点击）：数据尚不充分 — 标记到下一轮复查。

### 步骤 B4：出价调整

对点击数 20+ 的关键词（统计显著性的最低要求）应用基于 ACoS 的出价调整：
- ACoS > 200%：削减出价 30-50%
- ACoS 100-199%：削减出价 20%
- ACoS 目标+10% 至 99%：削减出价 10-15%
- ACoS 处于目标（±10%）：不变
- ACoS 低于目标：提高出价 10-20%
- 10+ 点击且 0 成交：暂停关键词

输出一张表格：Keyword | Current Bid | Current ACoS | New Bid | Reason

### 步骤 B5：生成优化行动计划

将步骤 B1-B4 的所有内容汇编成一份按优先级排序的行动计划。遵循下文"输出格式"小节中的 **模式 B 输出** 模板。

---

## 输出格式

主要交付物始终是一份卖家可在 Seller Central 中直接实施的**可操作广告活动计划**。

### 模式 A 输出 — 新广告活动蓝图

```
# ✅ PPC Campaign Blueprint — Ready to Implement

## Financial Framework
Selling Price: $XX.XX | Profit Before Ads: $XX.XX | Break-even ACoS: XX%
Target ACoS (Launch): XX% | Target ACoS (Mature): XX%
Max CPC: $X.XX (at XX% conversion rate)

## How These Campaigns Work Together

Standard: 4 campaigns. If budget is tight, start P1+P2, add the rest later.

  Auto (P1) → finds new search terms        ↓ terms with 2+ orders
  Broad (P3) → tests keywords at wider match ↓ terms with 2+ sales
  Exact (P2) → best keywords, lowest ACoS
  Product Targeting (P4) → ads on competitor pages

Separate campaigns prevent internal competition (bidding against yourself).

## Campaign Setup — Follow This in Seller Central

For each campaign below, create it in Seller Central with these exact settings.
Bids marked "use suggested" mean: use Amazon's suggested bid shown during setup.
If suggested bid > your Max CPC, that keyword may not be profitable — see the
⚠️ flag in the Financial Framework for guidance.

### Campaign 1: [Product] - Auto Discovery (Priority 1)
CAMPAIGN SETTINGS:
  Campaign Name:    [Product] - Auto
  Daily Budget:     $XX
  Start Date:       [today]
  End Date:         No end date
  Bid Strategy:     Dynamic Bids - Down Only

AD GROUP:
  Ad Group Name:    Auto - Discovery
  Default Bid:      $X.XX (use suggested bid × 0.5-0.7)
  ASIN:             [your ASIN]

KEYWORDS:           None — Amazon auto-selects based on your listing

NEGATIVE KEYWORDS:
  [keyword] | Negative Exact
  [keyword] | Negative Exact
  (add all Exact campaign keywords here — prevents Auto from
   competing with Exact on the same terms)

### Campaign 2: [Product] - Manual Exact (Priority 2)
CAMPAIGN SETTINGS:
  Campaign Name:    [Product] - Exact
  Daily Budget:     $XX
  Start Date:       [today]
  End Date:         No end date
  Bid Strategy:     Fixed Bids

AD GROUP:
  Ad Group Name:    Exact - Primary
  Default Bid:      $X.XX (use suggested bid, or Max CPC if lower)
  ASIN:             [your ASIN]

KEYWORDS:
  [keyword] | Exact | $X.XX (use suggested bid)
  [keyword] | Exact | $X.XX
  [10-15 keywords, each with match type and bid]

NEGATIVE KEYWORDS:  None needed (exact match is already precise)

### Campaign 3: [Product] - Manual Broad (Priority 3)
CAMPAIGN SETTINGS:
  Campaign Name:    [Product] - Broad
  Daily Budget:     $XX
  Start Date:       [today or Week 2]
  End Date:         No end date
  Bid Strategy:     Dynamic Bids - Down Only

AD GROUP:
  Ad Group Name:    Broad - Discovery
  Default Bid:      $X.XX (use suggested bid × 0.7-0.8)
  ASIN:             [your ASIN]

KEYWORDS:
  [keyword] | Broad | $X.XX
  [keyword] | Broad | $X.XX
  [15-20 keywords]

NEGATIVE KEYWORDS:
  [keyword] | Negative Exact
  (add all Exact campaign keywords — prevents Broad from competing)

### Campaign 4: [Product] - Product Targeting (Priority 4)
CAMPAIGN SETTINGS:
  Campaign Name:    [Product] - ASIN Targeting
  Daily Budget:     $XX
  Start Date:       [today or Week 2]
  End Date:         No end date
  Bid Strategy:     Fixed Bids

AD GROUP:
  Ad Group Name:    Competitor ASINs
  Default Bid:      $X.XX (use suggested bid × 0.5-0.7)
  ASIN:             [your ASIN]

TARGETS:
  B0XXXXXXXX | [competitor name, price, reviews] | $X.XX
  B0XXXXXXXX | [competitor name, price, reviews] | $X.XX

NEGATIVE KEYWORDS:
  [your own ASIN] | Negative Exact (prevent ads on your own page)

## Negative Keyword Master List (apply to Auto + Broad + Product Targeting)
  [term] | Negative Exact     (irrelevant terms)
  [term] | Negative Phrase     (waste modifiers: free, cheap, used, DIY, etc.)

## Budget Summary
| Campaign | Priority | Daily | Monthly | Role |
|----------|:--------:|-------|---------|------|
| Auto     | P1 | $XX | $XXX | Discover search terms |
| Exact    | P2 | $XX | $XXX | Scale best keywords |
| Broad    | P3 | $XX | $XXX | Test variations |
| Product  | P4 | $XX | $XXX | Competitor pages |
| TOTAL    |    | $XX | $XXX | |

## Launch Schedule
Day 1:  Create P1 (Auto) + P2 (Exact). Check that ads are active.
Day 3:  Check impressions. If very low, your bids are below competitive
        range — increase toward Amazon's suggested bid.
Day 7:  Add P3 (Broad) + P4 (Product Targeting). Review Auto search
        terms — add obvious negatives.
Day 14: Full analysis — migrate winners (2+ orders) from Auto/Broad → Exact.
Day 21: Bid optimization — adjust bids for keywords with 20+ clicks.

---

# 📊 Campaign Design Rationale

## Keyword Sources
[How keywords were discovered — fetch-competitor.sh, autocomplete, etc.]

## Bid Notes
Max CPC (profitability ceiling): $X.XX
Amazon suggested bids for this category typically range $X.XX - $X.XX.
[Flag any keywords where suggested bid > Max CPC and explain the tradeoff]
```

### 模式 B 输出 — 优化报告

```
# ✅ PPC Optimization Actions — Ready to Implement

## Priority 1: Immediate Negative Keywords (Do Today)
Add these as Negative Exact in their respective campaigns:
  Campaign "[name]": "term1", "term2", "term3"
  Campaign "[name]": "term4", "term5"
Expected savings: $XXX/month

## Priority 2: Keyword Migrations (This Week)
Move to Manual Exact (and add as negative in source):
  "[keyword]" from Auto → Exact, bid: $X.XX
  "[keyword]" from Broad → Exact, bid: $X.XX

## Priority 3: Bid Adjustments (This Week)
  "[keyword]": $X.XX → $X.XX (ACoS XX% → target XX%)
  "[keyword]": $X.XX → $X.XX (increase — profitable at XX%)
  "[keyword]": PAUSE (XX clicks, 0 sales)

## Priority 4: Budget Reallocation (Next Week)
  Auto: $XX/day → $XX/day (reduce — low efficiency)
  Exact: $XX/day → $XX/day (increase — best ACoS)

---

# 📊 Full Audit Report

## Performance Summary
| Metric | Current | Target | Status |
|--------|---------|--------|--------|
| Overall ACoS | XX% | XX% | 🔴🟡🟢 |
| TACoS | XX% | <XX% | 🔴🟡🟢 |
| Monthly Ad Profit | $XXX | $XXX | 🔴🟡🟢 |
| Budget Utilization | XX% | >90% | 🔴🟡🟢 |

## Keyword Funnel Analysis
[Full table from Step B3]

## Bid Adjustment Details  
[Full table from Step B4]

## Week-by-Week Action Plan
Week 1: [specific tasks with expected outcomes]
Week 2: [specific tasks]
Week 3: [specific tasks]
Week 4: [review and next cycle planning]

## Expected Results After 4 Weeks
ACoS: XX% → XX%
Monthly savings: $XXX
Sales increase: +XX% (from better targeting)
```

---

## 持续管理与集成

设置完成后，提供每周提醒（cron/heartbeat）：搜索词分析 + 出价调整 + 每月完整审计。推荐的技能链：[amazon-keyword-research](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-keyword-research) → [amazon-listing-optimization](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-listing-optimization) → amazon-ppc。在投放广告前，务必先检查 Listing 质量。更多技能：[Amazon-Skills](https://github.com/nexscope-ai/Amazon-Skills) | [eCommerce-Skills](https://github.com/nexscope-ai/eCommerce-Skills)

## 局限性

本技能使用公开可得的数据和用户提供的广告活动报告。它无法直接访问 Seller Central、拉取实时竞价格局或通过 API 自动更改广告活动。如需带自动出价管理的更深入 PPC 分析，请查看 **[Nexscope](https://www.nexscope.ai/)** — 助你做出更明智电商决策的 AI 助手。

---

**Built by [Nexscope](https://www.nexscope.ai/)** — research, validate, and act on e-commerce opportunities with AI.