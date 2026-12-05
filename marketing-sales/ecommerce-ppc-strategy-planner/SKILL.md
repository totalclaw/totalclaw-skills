---
name: ecommerce-ppc-strategy-planner
description: |
  电子商务企业的跨平台 PPC 策略规划器。分析您的产品和利润，推荐合适的广告平台（Google Ads、Meta Ads、TikTok Ads），计算 ROAS 目标，跨渠道分配预算，并生成包含广告文案和创意方向的特定于平台的活动简介。两种模式：(A) 构建 — 从头开始​​设计多平台广告策略，(B) 优化 — 审核现有的跨平台广告活动并重新分配预算。适用于 Shopify、WooCommerce、独立商店以及扩展到外部流量的市场卖家。无需 API 密钥。
description_en: "Cross-platform PPC strategy planner for e-commerce businesses. Analyze your products and margins, recommend suitable ad platforms (Google Ads, Meta Ads, TikTok Ads), calculate ROAS targets, allocate budget across channels, and generate platform-specific campaign briefs with ad copy and creative direction. Two modes: (A) Build — design a multi-platform ad strategy from scratch, (B) Optimize — audit existing cross-platform campaigns and reallocate budget. Suitable for Shopify, WooCommerce, standalone stores, and marketplace sellers expanding to external traffic. No API key required."
description_ar: "مخطط استراتيجية PPC متعدد المنصات لمؤسسات التجارة الإلكترونية. يحلل منتجاتك وأرباحك، ويوصي بمنصات الإعلان المناسبة (Google Ads وMeta Ads وTikTok Ads)، ويحسب أهداف ROAS، ويوزع الميزانية عبر القنوات، وينشئ موجزات حملات خاصة بكل منصة تتضمن نصوص الإعلانات واتجاهات المحتوى الإبداعي. وضعان: (أ) البناء — تصميم استراتيجية إعلانية متعددة المنصات من الصفر، (ب) التحسين — مراجعة الحملات الإعلانية الحالية عبر المنصات وإعادة توزيع الميزانية. مناسب لـ Shopify وWooCommerce والمتاجر المستقلة وبائعي الأسواق الذين يتوسعون إلى حركة مرور خارجية. لا حاجة إلى مفتاح API."
description_ms: "Perancang strategi PPC merentas platform untuk perniagaan e-dagang. Menganalisis produk dan keuntungan anda, mengesyorkan platform pengiklanan yang sesuai (Google Ads, Meta Ads, TikTok Ads), mengira sasaran ROAS, mengagihkan bajet merentas saluran, dan menjana ringkasan kempen khusus platform dengan teks iklan dan arah kreatif. Dua mod: (A) Bina — reka strategi pengiklanan berbilang platform dari awal, (B) Optimum — semak kempen pengiklanan merentas platform sedia ada dan agihkan semula bajet. Sesuai untuk Shopify, WooCommerce, kedai berdikari dan penjual marketplace yang berkembang ke trafik luaran. Tiada kunci API diperlukan."
description_vi: "Trình lập kế hoạch chiến lược PPC đa nền tảng cho doanh nghiệp thương mại điện tử. Phân tích sản phẩm và lợi nhuận của bạn, đề xuất nền tảng quảng cáo phù hợp (Google Ads, Meta Ads, TikTok Ads), tính mục tiêu ROAS, phân bổ ngân sách đa kênh và tạo bản tóm tắt chiến dịch theo từng nền tảng gồm nội dung quảng cáo và định hướng sáng tạo. Hai chế độ: (A) Xây dựng — thiết kế chiến lược quảng cáo đa nền tảng từ đầu, (B) Tối ưu — rà soát chiến dịch quảng cáo đa nền tảng hiện có và phân bổ lại ngân sách. Phù hợp cho người bán trên Shopify, WooCommerce, cửa hàng độc lập và sàn mở rộng ra lưu lượng bên ngoài. Không cần khóa API."
metadata: {"nexscope":{"emoji":"📊","category":"ecommerce"}}
---

# E-Commerce PPC Strategy Planner 📊

Plan your cross-platform advertising strategy: which platforms to use, how much to spend on each, and what campaigns to run. Generates actionable briefs for Google Ads, Meta Ads, and TikTok Ads — with ad copy and creative direction included.

## Installation

```bash
npx skills add nexscope-ai/eCommerce-Skills --skill ecommerce-ppc-strategy-planner -g
```

## Two Modes

| Mode | When to Use | Input | Output |
|------|-------------|-------|--------|
| **A — Build** | Starting ads for the first time | Product info + budget + margins | Platform recommendation + budget split + campaign briefs + ad copy |
| **B — Optimize** | Running ads but want better results | Per-platform ROAS/CPA data | Cross-platform audit + budget reallocation + optimization actions |

## Capabilities

- **ROAS financial framework**: Calculate break-even ROAS, target ROAS, and max CPA from product margins — the foundation for all platform decisions
- **Platform recommendation**: Match your product type to the right ad channels (search-intent → Google, visual/impulse → Meta, demo/novelty → TikTok)
- **Cross-platform budget allocation**: Split budget across channels based on expected ROAS and funnel stage
- **Google Ads brief**: Shopping, Search, and Performance Max campaign structures with keyword direction
- **Meta Ads brief**: Audience targeting, ad set structure, and creative hooks for Facebook + Instagram
- **TikTok Ads brief**: Video hook concepts, Spark Ads strategy, and audience targeting
- **Ad copy generation**: Headlines, descriptions, and CTAs for each platform
- **Creative brief**: Image/video specs, style direction, hook angles (not actual image/video creation)
- **Cross-platform audit**: Compare ROAS/CPA across channels and identify where to shift budget

## Usage Examples

### Mode A — Build New Strategy

```
I sell handmade candles on Shopify. Price $34, cost $8. Monthly ad budget $2,000. Help me plan which platforms to advertise on.
```

```
I'm launching a fitness resistance band set, $29.99, 60% margin. $5,000/month budget. Where should I advertise and how much on each platform?
```

```
I have a Shopify store selling pet accessories. Best sellers are dog bandanas ($15) and cat toys ($12). $1,000/month to start. What's my ad strategy?
```

### Mode B — Optimize Existing

```
Running Google Shopping (ROAS 3.2x, $3,000/mo) and Facebook ($1,800/mo, ROAS 1.4x). Margin is 45%. Should I shift budget?
```

```
My TikTok ads get tons of views but barely convert. Google Shopping is profitable. Total budget $4,000/month. Help me optimize.
```

---

## How This Skill Collects Information

**Step 1: Extract from the prompt.** Parse product type, price, margins, budget, platforms mentioned, ROAS data, store type.

**Step 2: Identify gaps.** Compare against what's needed:

Mode A critical info:
| Info | Why It's Needed |
|------|----------------|
| Product price + cost/margin | Calculate break-even ROAS and Max CPA |
| Monthly ad budget | Allocate across platforms |
| **Buyer behavior type** | Determines which platform is primary (see below) |
| Existing website traffic / email list | Determines if retargeting is viable |

Mode B critical info:
| Info | Why It's Needed |
|------|----------------|
| Per-platform spend + ROAS/CPA | Audit each platform's performance |
| Profit margin | Calculate break-even ROAS |
| Campaign duration | New campaigns need 2-4 weeks before optimization |

**Step 3: One follow-up.** Ask only for missing critical items. Always include the buyer behavior question for Mode A:

```
Mode A example:
"Nice — handmade candles at $34 with $2,000/month budget. To plan your 
strategy, I need a few things:

  1. Your product cost per unit (to calculate break-even ROAS)
  2. How do customers typically find products like yours?
     a) They search for it (e.g., 'soy candles') — they know what they want
     b) They discover it visually — they see it and want it (lifestyle, fashion, decor)
     c) They need to see it in action — demo/video is what sells it
     d) Not sure — I'll analyze and recommend
  3. Do you have existing website traffic or an email list?
     (This affects whether retargeting is viable from day one)"

Mode B example:
"Got it — Google and Facebook running. To audit properly:
  1. Your product margin (or cost + price, I'll calculate)
  2. How long have these campaigns been running? (New campaigns 
     need 2-4 weeks before optimization)"
```

The buyer behavior answer directly determines platform selection:
- **a) Search** → Google Shopping / Search is primary
- **b) Visual** → Meta Ads (Facebook / Instagram) is primary
- **c) Demo** → TikTok Ads is primary
- **d) Not sure** → Infer from product type, mark as ⚠️ estimated

**Step 4: Use estimates when stuck.** Don't block on missing data — use category benchmarks, but:
- **Mark every estimate clearly** in the output with ⚠️ (e.g., "⚠️ Estimated: conversion rate 2.5% based on home decor category average")
- **Explain what better data would change** (e.g., "If you can share your actual Shopify conversion rate, I can recalculate the ROAS target and budget split more accurately")
- **List what to provide next time** at the end of the report for more precise results

---

## Key Concepts

### ROAS (Return on Ad Spend)
The universal metric across all platforms. ROAS = Revenue ÷ Ad Spend. A 4:1 ROAS means $4 revenue for every $1 spent.

### Break-even ROAS
The minimum ROAS needed to not lose money: **Break-even ROAS = 1 ÷ Profit Margin**

| Profit Margin | Break-even ROAS | Meaning |
|:-------------:|:---------------:|---------|
| 25% | 4.0x | Need $4 revenue per $1 ad spend just to break even |
| 33% | 3.0x | |
| 50% | 2.0x | |
| 60% | 1.67x | |
| 75% | 1.33x | Higher margin = more room for ad spend |

### Target ROAS
Break-even ROAS + profit buffer. Typically 1.5-2x the break-even ROAS for sustainable growth.

### Platform ROAS Benchmarks (2025-2026)

| Platform | Average ROAS | Top Quartile | Best For |
|----------|:-----------:|:------------:|----------|
| Google Ads (Shopping) | 4.5x | 6x+ | High-intent buyers (they're already searching) |
| Meta Ads (FB/IG) | 2.2x | 4-5x | Visual products, impulse buys, retargeting (3.6x) |
| TikTok Ads | 1.4x | 2x+ | Product discovery, demo-driven, younger audiences |

Industry-wide ecommerce average: 2.87x

### Max CPA (Cost per Acquisition)
Maximum you can pay to acquire one customer: **Max CPA = Average Order Value × Profit Margin**. Example: $34 product × 50% margin = $17 max CPA.

---

## Mode A Workflow — Build Strategy

### Step A1: Collect Product Info

| Detail | How to Get It | Critical? |
|--------|--------------|:---------:|
| Product type and description | From user's prompt | ✅ Yes |
| Selling price (or AOV) | Ask or infer | ✅ Yes |
| Product cost / profit margin | Must ask user | ✅ Yes |
| Monthly ad budget | Must ask user | ✅ Yes |
| Buyer behavior type | Asked in follow-up (see "How This Skill Collects Information") | ✅ Yes |
| Store platform (Shopify, WooCommerce, etc.) | Ask or infer | Helpful |
| Existing website traffic / email list | Asked in follow-up | Helpful |
| Target market / geography | Ask or infer | Helpful |

### Step A2: Calculate ROAS Framework

```
📊 CROSS-PLATFORM FINANCIAL FRAMEWORK

Product Price (AOV):     $34.00
Product Cost:            $8.00
Profit Margin:           76.5%

Break-even ROAS:         1.31x ($1 ad spend must generate $1.31 revenue)
Target ROAS:             2.5x (maintains ~36% profit after ads)
Max CPA:                 $26.01 (max cost to acquire one sale)

Monthly Ad Budget:       $2,000
At Target ROAS (2.5x):   $5,000 expected monthly ad revenue
At Break-even (1.31x):   $2,620 minimum monthly ad revenue
```

### Step A3: Recommend Platform Mix

Match the product to the right platforms based on product characteristics:

| Product Type | Primary Platform | Secondary | Why |
|-------------|-----------------|-----------|-----|
| Commodities (people search for them) | Google Shopping | Meta retargeting | Capture existing demand |
| Visual / lifestyle products | Meta Ads | Google Shopping | Create demand through imagery |
| Novel / demo-driven products | TikTok Ads | Meta Ads | "Wow" factor drives discovery |
| High-ticket / considered purchases | Google Search | Meta retargeting | Research-heavy buyer journey |
| Repeat consumables | Meta + Email | Google Brand | Build loyalty, retarget buyers |

**Platform selection logic (based on buyer behavior answer from follow-up):**
1. User answered **a) Search** → Google Shopping is primary
2. User answered **b) Visual** → Meta is primary
3. User answered **c) Demo** → TikTok is primary
4. User answered **d) Not sure** → infer from product type using the table above (mark as ⚠️ estimated, explain reasoning)
5. Always include retargeting (Meta or Google Display) if budget > $1,000/mo AND user has existing website traffic or email list
6. If budget < $1,000/mo → pick ONE primary platform only, don't spread thin

### Step A4: Allocate Budget Across Platforms

Use this framework, adjusted for product type:

**For search-intent products (Google primary):**
| Channel | % of Budget | Purpose |
|---------|:-----------:|---------|
| Google Shopping / PMax | 50-60% | Capture high-intent buyers |
| Meta Ads (prospecting) | 20-25% | Create demand + build audiences |
| Meta/Google retargeting | 10-15% | Convert visitors who didn't buy |
| Testing (TikTok / new) | 5-10% | Discover new channels |

**For visual/impulse products (Meta primary):**
| Channel | % of Budget | Purpose |
|---------|:-----------:|---------|
| Meta Ads (prospecting) | 45-55% | Primary demand creation |
| Google Shopping | 20-25% | Capture search spillover |
| Meta/Google retargeting | 15-20% | Highest ROAS channel |
| TikTok Ads | 5-10% | Discovery + younger audience |

**For demo/novelty products (TikTok primary):**
| Channel | % of Budget | Purpose |
|---------|:-----------:|---------|
| TikTok Ads | 40-50% | Product discovery via video |
| Meta Ads | 20-30% | Broader audience + retargeting |
| Google Shopping | 10-20% | Capture search from viral interest |
| Retargeting | 10-15% | Convert viewers who didn't buy |

### Step A5: Generate Platform Briefs

For each recommended platform, output a campaign brief:

**Google Ads Brief:**
- Campaign type recommendation (Shopping, Search, Performance Max)
- Keyword themes (not full keyword list — that's for google-ads-ecommerce skill)
- Bidding strategy recommendation (Target ROAS, Maximize Conversions)
- Daily budget
- Key settings (location targeting, device bids, scheduling)

**Meta Ads Brief:**
- Campaign objective (Sales, Traffic, Engagement)
- Audience targeting: demographics, interests, behaviors, lookalikes
- Ad set structure (how many ad sets, what audiences)
- Placement recommendations (Feed, Stories, Reels)
- Daily budget per ad set

**TikTok Ads Brief:**
- Campaign objective (Conversions, Traffic)
- Targeting: demographics, interests, behaviors
- Spark Ads vs In-Feed vs TopView recommendation
- Content style recommendation (UGC, product demo, before/after)
- Daily budget

### Step A6: Generate Ad Copy and Creative Direction

For each platform, generate 3 ad copy variations AND a creative brief using these specs:

#### Google Ads Copy Specs

| Element | Max Length | Notes |
|---------|:---------:|-------|
| Headline | **30 characters** | Write 3-5 headlines; Google rotates them |
| Long headline | **90 characters** | For Performance Max / Display |
| Description | **90 characters** | Write 2-4 descriptions |
| Display path | **15 characters × 2** | e.g., /soy-candles/shop |

CTA: Chosen from Google's preset list (Shop Now, Learn More, Get Offer, Sign Up).

**Example:**
```
Headline 1: Handmade Soy Candles – $34    (30 chars)
Headline 2: 60+ Hour Clean Burn            (22 chars)
Headline 3: Free Shipping Over $50         (25 chars)
Description 1: Hand-poured soy candles with natural essential oils. Clean burn, long-lasting fragrance. Shop now.  (90 chars)
Description 2: Eco-friendly candles perfect for gifts or self-care. Made in small batches with premium soy wax.    (90 chars)
```

#### Meta Ads (Facebook / Instagram) Copy Specs

| Element | Recommended | Max | Notes |
|---------|:----------:|:---:|-------|
| Primary text | **125 chars** | 2,200 | First 125 visible before "See more" |
| Headline | **40 chars** | 255 | Below the image/video |
| Description | **30 chars** | — | Shows in some placements only |
| Image | **1080×1080** | — | Square for Feed |
| Stories/Reels | **1080×1920** | — | Vertical 9:16 |
| Video length | **15-60s** | 240 min | 15-30s performs best |

CTA: Shop Now, Learn More, Get Offer, Sign Up, Order Now.

**Example:**
```
Primary text: Your evening ritual, upgraded. Hand-poured soy candles that fill your space with natural fragrance for 60+ hours. 🕯️
Headline: Shop Handmade Soy Candles
Description: From $34 · Free Shipping
CTA: Shop Now
```

#### TikTok Ads Copy Specs

| Element | Max Length | Notes |
|---------|:---------:|-------|
| Ad text / caption | **100 characters** | Keep short — users scroll fast |
| Display name | **40 characters** | Your brand name |
| Video | **9:16 vertical** | 720×1280 minimum |
| Video length | **9-15 seconds** | Sweet spot; max 60s |
| Spark Ads | N/A | Boost existing organic posts — no separate copy needed |

CTA: Shop Now, Learn More, Download, Contact Us.

**Hook rule:** First 2-3 seconds must grab attention. Start with motion, a question, or a surprising visual — never a logo or slow intro.

**Example:**
```
Hook (0-3s): [Close-up of match striking, candle being lit in cozy room]
Caption: The only candle that lasts 60+ hours 🕯️ #soycandle #cozyvibes
CTA: Shop Now
```

#### Creative Brief (all platforms)

For each platform, also provide:
- **Visual style direction**: lifestyle, product-only, UGC, comparison, or before/after
- **Video hook concept**: What happens in the first 3 seconds (the make-or-break moment)
- **Key messages**: 2-3 bullet points the creative must communicate
- **What NOT to do**: Common mistakes for this product type (e.g., "Don't use stock photos for a handmade product")

#### Creative Asset Prompts

Generate ready-to-use prompts that users can take directly to a designer or AI image tool (Midjourney, DALL-E, Flux, etc.):

**For each recommended platform, provide 2-3 image prompts:**

```
📸 AI Image Prompt (Product Shot):
"[Product] on [surface/background], [lighting style], [camera angle], 
[mood/aesthetic], commercial product photography, [aspect ratio]"

📸 AI Image Prompt (Lifestyle):
"[Scene description with product in context], [lighting], [color palette], 
[mood], editorial photography style, [aspect ratio]"

📸 AI Image Prompt (Ad Creative):
"[Scene] with space for text overlay on [top/bottom/left], 
[style], [dimensions for platform]"
```

**For video ads, provide a shot list:**
```
🎬 Video Shot List (15s):
0-3s: [Hook — what grabs attention]
3-8s: [Product showcase — key features/benefits]
8-12s: [Social proof or lifestyle context]
12-15s: [CTA — clear next step + end card]
```

**For designer briefs, include:**
- Deliverables: exact sizes and quantities needed per platform
- Reference mood/style (e.g., "Aesop-style minimalist" or "Glossier-style friendly")
- Brand colors and fonts (if user provides them)
- What assets the designer should deliver (PSD, PNG, video files)

This section ensures the user can immediately act on the strategy — either by generating visuals with AI tools or briefing a designer/photographer.

### Step A7: Generate Complete Strategy

Compile Steps A1-A6 into the Mode A Output template below.

---

## Mode B Workflow — Optimize Existing

### Step B1: Collect Platform Data

| Detail | Critical? | Notes |
|--------|:---------:|-------|
| Platforms running | ✅ Yes | Google, Meta, TikTok, etc. |
| Per-platform spend | ✅ Yes | Monthly or daily |
| Per-platform ROAS or CPA | ✅ Yes | The core metric |
| Product profit margin | ✅ Yes | To calculate break-even |
| Campaign duration | Helpful | New campaigns need 2-4 weeks before optimization |
| CTR and conversion rates | Bonus | Deeper performance analysis |
| Best/worst performing audiences | Bonus | For audience optimization |

### Step B2: Cross-Platform Audit

Compare each platform against break-even and target ROAS:

| Platform | Spend | ROAS | vs Break-even | vs Target | Status | Action |
|----------|------:|:----:|:-------------:|:---------:|:------:|--------|
| Google Shopping | $3,000 | 4.5x | ✅ +3.2x | ✅ +2.0x | 🟢 | Scale budget |
| Meta Prospecting | $1,200 | 1.8x | ✅ +0.5x | ❌ -0.7x | 🟡 | Optimize audiences |
| Meta Retargeting | $600 | 5.2x | ✅ +3.9x | ✅ +2.7x | 🟢 | Scale budget |
| TikTok | $800 | 0.9x | ❌ -0.4x | ❌ -1.6x | 🔴 | Cut or restructure |

### Step B3: Budget Reallocation

Shift money from underperformers to winners:
- 🟢 Platforms beating target ROAS → increase budget 20-30%
- 🟡 Platforms between break-even and target → optimize before scaling
- 🔴 Platforms below break-even → cut budget 50% or pause

### Step B4: Per-Platform Optimization

For each underperforming platform, provide specific actions:
- **Google:** keyword negative list, bidding strategy change, campaign type switch
- **Meta:** audience refinement, creative refresh, placement optimization, lookalike expansion
- **TikTok:** creative hook changes, targeting adjustments, Spark Ads pivot

### Step B5: Generate Optimization Plan

Compile into the Mode B Output template below with prioritized actions and timeline.

---

## Output Formats

### Mode A Output — Multi-Platform Strategy

```
# ✅ E-Commerce PPC Strategy — Ready to Implement

## Financial Framework
Product: [name] | Price: $XX | Margin: XX%
Break-even ROAS: X.Xx | Target ROAS: X.Xx | Max CPA: $XX
Monthly Budget: $X,XXX

## Platform Mix
[Visual showing recommended platforms and % allocation]

## Platform 1: [Google Ads / Meta / TikTok]
  Budget: $XXX/month (XX%)
  Campaign Type: [type]
  Targeting: [audiences / keywords]
  Bidding: [strategy]

  Ad Copy (3 variations):
    V1: [headline] | [description] | [CTA]
    V2: ...
    V3: ...

  Creative Brief:
    Format: [dimensions + type]
    Style: [lifestyle / UGC / product demo / comparison]
    Hook: [first 3 seconds concept for video, or key visual for static]
    Key Messages: [2-3 bullet points]

  Creative Asset Prompts:
    📸 Product Shot: "[AI image prompt ready to paste into Midjourney/DALL-E]"
    📸 Lifestyle: "[AI image prompt for lifestyle scene]"
    📸 Ad Creative: "[AI image prompt with text overlay space]"
    🎬 Video (15s):
      0-3s: [Hook]
      3-8s: [Product showcase]
      8-12s: [Social proof / lifestyle]
      12-15s: [CTA + end card]

## Platform 2: [...]
  [same structure]

## Budget Summary
| Platform | Monthly | Daily | % | Expected ROAS | Expected Revenue |
|----------|---------|-------|---|:-------------:|-----------------:|
| [name]   | $XXX    | $XX   | XX% | X.Xx       | $X,XXX           |

## 30-Day Test Plan
Week 1: [launch actions]
Week 2: [check metrics, early optimizations]
Week 3: [scale winners, cut losers]
Week 4: [full review, reallocate]
```

### Mode B Output — Cross-Platform Optimization

```
# ✅ PPC Optimization Actions — Ready to Implement

## Priority 1: Budget Shifts (Do Today)
  [Platform]: $XX/mo → $XX/mo (reason)
  [Platform]: $XX/mo → $XX/mo (reason)

## Priority 2: Platform-Specific Fixes (This Week)
  [Platform]: [specific actions — audience changes, creative refresh, etc.]

## Priority 3: Testing (Next Week)
  [New audience / creative / platform to test]

## Cross-Platform Audit
[Full comparison table from Step B2]

## Expected Results (4 Weeks)
| Metric | Current | Target | Impact |
|--------|---------|--------|--------|
| Blended ROAS | X.Xx | X.Xx | +XX% |
| Monthly Revenue | $X,XXX | $X,XXX | +$X,XXX |
```

---

## Other Skills

This skill covers cross-platform strategy. For platform-specific execution, check out these dedicated skills:

- **google-ads-ecommerce** — Google Shopping, Search, and Performance Max campaign setup (coming soon)
- **meta-ads-ecommerce** — Facebook and Instagram ad campaign setup (coming soon)
- **tiktok-ads-ecommerce** — TikTok ad campaign setup (coming soon)

More e-commerce skills: [nexscope-ai/eCommerce-Skills](https://github.com/nexscope-ai/eCommerce-Skills)

### Selling on Amazon?

**[amazon-ppc-campaign](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-ppc-campaign)** — Build and optimize Amazon Sponsored Products / Brands / Display campaigns. Calculates ACoS targets, groups keywords by campaign type, sets bid strategies based on Amazon's suggested ranges. Output follows Seller Central hierarchy — ready to implement.

```bash
npx skills add nexscope-ai/Amazon-Skills --skill amazon-ppc-campaign -g
```

See all Amazon seller skills: [nexscope-ai/Amazon-Skills](https://github.com/nexscope-ai/Amazon-Skills)

## Limitations

This skill provides strategic planning and creative direction based on industry benchmarks and product analysis. It cannot access live ad platform data, create actual images/videos, set up tracking pixels, or manage ad accounts directly. For deeper optimization with live data, check out **[Nexscope](https://www.nexscope.ai/)** — Your AI Assistant for smarter E-commerce decisions.

---

**Built by [Nexscope](https://www.nexscope.ai/)** — research, validate, and act on e-commerce opportunities with AI.

---

## 中文说明

# E-Commerce PPC Strategy Planner 📊

规划你的跨平台广告策略：使用哪些平台、在每个平台投入多少、运行哪些广告活动。为 Google Ads、Meta Ads 和 TikTok Ads 生成可执行的简报 —— 包含广告文案和创意方向。

## 安装

```bash
npx skills add nexscope-ai/eCommerce-Skills --skill ecommerce-ppc-strategy-planner -g
```

## 两种模式

| Mode | When to Use | Input | Output |
|------|-------------|-------|--------|
| **A — Build** | 首次开始投放广告 | 产品信息 + 预算 + 利润率 | 平台推荐 + 预算分配 + 广告活动简报 + 广告文案 |
| **B — Optimize** | 正在投放广告但希望获得更好的结果 | 各平台 ROAS/CPA 数据 | 跨平台审核 + 预算重新分配 + 优化操作 |

## 能力

- **ROAS 财务框架**：根据产品利润率计算盈亏平衡 ROAS、目标 ROAS 和最大 CPA —— 这是所有平台决策的基础
- **平台推荐**：将你的产品类型匹配到合适的广告渠道（搜索意图 → Google，视觉/冲动 → Meta，演示/新奇 → TikTok）
- **跨平台预算分配**：根据预期 ROAS 和漏斗阶段在各渠道间拆分预算
- **Google Ads 简报**：Shopping、Search 和 Performance Max 活动结构及关键词方向
- **Meta Ads 简报**：受众定向、广告组结构，以及 Facebook + Instagram 的创意钩子
- **TikTok Ads 简报**：视频钩子概念、Spark Ads 策略和受众定向
- **广告文案生成**：每个平台的标题、描述和 CTA
- **创意简报**：图片/视频规格、风格方向、钩子角度（不包括实际的图片/视频制作）
- **跨平台审核**：比较各渠道的 ROAS/CPA，找出应将预算转移到何处

## 使用示例

### 模式 A —— 构建新策略

```
I sell handmade candles on Shopify. Price $34, cost $8. Monthly ad budget $2,000. Help me plan which platforms to advertise on.
```

```
I'm launching a fitness resistance band set, $29.99, 60% margin. $5,000/month budget. Where should I advertise and how much on each platform?
```

```
I have a Shopify store selling pet accessories. Best sellers are dog bandanas ($15) and cat toys ($12). $1,000/month to start. What's my ad strategy?
```

### 模式 B —— 优化现有

```
Running Google Shopping (ROAS 3.2x, $3,000/mo) and Facebook ($1,800/mo, ROAS 1.4x). Margin is 45%. Should I shift budget?
```

```
My TikTok ads get tons of views but barely convert. Google Shopping is profitable. Total budget $4,000/month. Help me optimize.
```

---

## 此技能如何收集信息

**第 1 步：从提示中提取。** 解析产品类型、价格、利润率、预算、提到的平台、ROAS 数据、店铺类型。

**第 2 步：识别缺口。** 对照所需信息进行比较：

模式 A 关键信息：
| Info | Why It's Needed |
|------|----------------|
| 产品价格 + 成本/利润率 | 计算盈亏平衡 ROAS 和最大 CPA |
| 每月广告预算 | 在各平台间分配 |
| **买家行为类型** | 决定哪个平台为主（见下文） |
| 现有网站流量 / 邮件列表 | 决定再营销是否可行 |

模式 B 关键信息：
| Info | Why It's Needed |
|------|----------------|
| 各平台支出 + ROAS/CPA | 审核每个平台的表现 |
| 利润率 | 计算盈亏平衡 ROAS |
| 活动运行时长 | 新活动需要运行 2-4 周后才能优化 |

**第 3 步：一次追问。** 仅询问缺失的关键项。对模式 A 始终包含买家行为问题：

```
Mode A example:
"Nice — handmade candles at $34 with $2,000/month budget. To plan your 
strategy, I need a few things:

  1. Your product cost per unit (to calculate break-even ROAS)
  2. How do customers typically find products like yours?
     a) They search for it (e.g., 'soy candles') — they know what they want
     b) They discover it visually — they see it and want it (lifestyle, fashion, decor)
     c) They need to see it in action — demo/video is what sells it
     d) Not sure — I'll analyze and recommend
  3. Do you have existing website traffic or an email list?
     (This affects whether retargeting is viable from day one)"

Mode B example:
"Got it — Google and Facebook running. To audit properly:
  1. Your product margin (or cost + price, I'll calculate)
  2. How long have these campaigns been running? (New campaigns 
     need 2-4 weeks before optimization)"
```

买家行为的回答直接决定平台选择：
- **a) Search** → Google Shopping / Search 为主
- **b) Visual** → Meta Ads（Facebook / Instagram）为主
- **c) Demo** → TikTok Ads 为主
- **d) Not sure** → 根据产品类型推断，并标记为 ⚠️ 估算

**第 4 步：受阻时使用估算。** 不要因缺失数据而停滞 —— 使用品类基准，但：
- **清晰标记每一处估算**，在输出中用 ⚠️ 标注（例如，"⚠️ Estimated: conversion rate 2.5% based on home decor category average"）
- **说明更好的数据会改变什么**（例如，"If you can share your actual Shopify conversion rate, I can recalculate the ROAS target and budget split more accurately"）
- **在报告末尾列出下次应提供的内容**，以获得更精确的结果

---

## 核心概念

### ROAS（广告支出回报率）
所有平台通用的指标。ROAS = 收入 ÷ 广告支出。4:1 的 ROAS 意味着每花费 $1 带来 $4 收入。

### 盈亏平衡 ROAS
不亏钱所需的最低 ROAS：**Break-even ROAS = 1 ÷ Profit Margin**

| Profit Margin | Break-even ROAS | Meaning |
|:-------------:|:---------------:|---------|
| 25% | 4.0x | 每 $1 广告支出需要 $4 收入才能保本 |
| 33% | 3.0x | |
| 50% | 2.0x | |
| 60% | 1.67x | |
| 75% | 1.33x | 利润率越高 = 广告支出空间越大 |

### 目标 ROAS
盈亏平衡 ROAS + 利润缓冲。通常为盈亏平衡 ROAS 的 1.5-2 倍，以实现可持续增长。

### 平台 ROAS 基准（2025-2026）

| Platform | Average ROAS | Top Quartile | Best For |
|----------|:-----------:|:------------:|----------|
| Google Ads (Shopping) | 4.5x | 6x+ | 高意图买家（他们已经在搜索） |
| Meta Ads (FB/IG) | 2.2x | 4-5x | 视觉型产品、冲动购买、再营销 (3.6x) |
| TikTok Ads | 1.4x | 2x+ | 产品发现、演示驱动、更年轻的受众 |

全行业电商平均值：2.87x

### 最大 CPA（每次获客成本）
你为获取一个客户所能支付的最高金额：**Max CPA = Average Order Value × Profit Margin**。例如：$34 产品 × 50% 利润率 = $17 最大 CPA。

---

## 模式 A 工作流 —— 构建策略

### 第 A1 步：收集产品信息

| Detail | How to Get It | Critical? |
|--------|--------------|:---------:|
| 产品类型和描述 | 来自用户提示 | ✅ Yes |
| 售价（或 AOV） | 询问或推断 | ✅ Yes |
| 产品成本 / 利润率 | 必须询问用户 | ✅ Yes |
| 每月广告预算 | 必须询问用户 | ✅ Yes |
| 买家行为类型 | 在追问中询问（见"此技能如何收集信息"） | ✅ Yes |
| 店铺平台（Shopify、WooCommerce 等） | 询问或推断 | Helpful |
| 现有网站流量 / 邮件列表 | 在追问中询问 | Helpful |
| 目标市场 / 地区 | 询问或推断 | Helpful |

### 第 A2 步：计算 ROAS 框架

```
📊 CROSS-PLATFORM FINANCIAL FRAMEWORK

Product Price (AOV):     $34.00
Product Cost:            $8.00
Profit Margin:           76.5%

Break-even ROAS:         1.31x ($1 ad spend must generate $1.31 revenue)
Target ROAS:             2.5x (maintains ~36% profit after ads)
Max CPA:                 $26.01 (max cost to acquire one sale)

Monthly Ad Budget:       $2,000
At Target ROAS (2.5x):   $5,000 expected monthly ad revenue
At Break-even (1.31x):   $2,620 minimum monthly ad revenue
```

### 第 A3 步：推荐平台组合

根据产品特征将产品匹配到合适的平台：

| Product Type | Primary Platform | Secondary | Why |
|-------------|-----------------|-----------|-----|
| 大众商品（人们会搜索它们） | Google Shopping | Meta retargeting | 捕获现有需求 |
| 视觉 / 生活方式产品 | Meta Ads | Google Shopping | 通过图像创造需求 |
| 新奇 / 演示驱动产品 | TikTok Ads | Meta Ads | "哇"效应驱动发现 |
| 高客单价 / 深思熟虑的购买 | Google Search | Meta retargeting | 研究密集型的买家旅程 |
| 重复消耗品 | Meta + Email | Google Brand | 建立忠诚度、再营销买家 |

**平台选择逻辑（基于追问中的买家行为回答）：**
1. 用户回答 **a) Search** → Google Shopping 为主
2. 用户回答 **b) Visual** → Meta 为主
3. 用户回答 **c) Demo** → TikTok 为主
4. 用户回答 **d) Not sure** → 使用上表根据产品类型推断（标记为 ⚠️ 估算，说明理由）
5. 如果预算 > $1,000/mo 且用户有现有网站流量或邮件列表，则始终包含再营销（Meta 或 Google Display）
6. 如果预算 < $1,000/mo → 仅选择一个主平台，不要分散得太薄

### 第 A4 步：在各平台间分配预算

使用此框架，并根据产品类型调整：

**对于搜索意图产品（Google 为主）：**
| Channel | % of Budget | Purpose |
|---------|:-----------:|---------|
| Google Shopping / PMax | 50-60% | 捕获高意图买家 |
| Meta Ads (prospecting) | 20-25% | 创造需求 + 建立受众 |
| Meta/Google retargeting | 10-15% | 转化未购买的访客 |
| Testing (TikTok / new) | 5-10% | 发现新渠道 |

**对于视觉/冲动产品（Meta 为主）：**
| Channel | % of Budget | Purpose |
|---------|:-----------:|---------|
| Meta Ads (prospecting) | 45-55% | 主要需求创造 |
| Google Shopping | 20-25% | 捕获搜索溢出 |
| Meta/Google retargeting | 15-20% | ROAS 最高的渠道 |
| TikTok Ads | 5-10% | 发现 + 更年轻受众 |

**对于演示/新奇产品（TikTok 为主）：**
| Channel | % of Budget | Purpose |
|---------|:-----------:|---------|
| TikTok Ads | 40-50% | 通过视频进行产品发现 |
| Meta Ads | 20-30% | 更广受众 + 再营销 |
| Google Shopping | 10-20% | 捕获来自病毒式关注的搜索 |
| Retargeting | 10-15% | 转化未购买的观看者 |

### 第 A5 步：生成平台简报

为每个推荐的平台输出一份活动简报：

**Google Ads 简报：**
- 活动类型推荐（Shopping、Search、Performance Max）
- 关键词主题（不是完整关键词列表 —— 那是 google-ads-ecommerce 技能的工作）
- 出价策略推荐（Target ROAS、Maximize Conversions）
- 每日预算
- 关键设置（地理定向、设备出价、排期）

**Meta Ads 简报：**
- 活动目标（Sales、Traffic、Engagement）
- 受众定向：人口统计、兴趣、行为、相似受众
- 广告组结构（多少广告组、哪些受众）
- 版位推荐（Feed、Stories、Reels）
- 每个广告组的每日预算

**TikTok Ads 简报：**
- 活动目标（Conversions、Traffic）
- 定向：人口统计、兴趣、行为
- Spark Ads vs In-Feed vs TopView 推荐
- 内容风格推荐（UGC、产品演示、前后对比）
- 每日预算

### 第 A6 步：生成广告文案与创意方向

为每个平台生成 3 个广告文案变体以及一份使用以下规格的创意简报：

#### Google Ads 文案规格

| Element | Max Length | Notes |
|---------|:---------:|-------|
| Headline | **30 characters** | 写 3-5 个标题；Google 会轮换它们 |
| Long headline | **90 characters** | 用于 Performance Max / Display |
| Description | **90 characters** | 写 2-4 个描述 |
| Display path | **15 characters × 2** | 例如 /soy-candles/shop |

CTA：从 Google 的预设列表中选择（Shop Now、Learn More、Get Offer、Sign Up）。

**示例：**
```
Headline 1: Handmade Soy Candles – $34    (30 chars)
Headline 2: 60+ Hour Clean Burn            (22 chars)
Headline 3: Free Shipping Over $50         (25 chars)
Description 1: Hand-poured soy candles with natural essential oils. Clean burn, long-lasting fragrance. Shop now.  (90 chars)
Description 2: Eco-friendly candles perfect for gifts or self-care. Made in small batches with premium soy wax.    (90 chars)
```

#### Meta Ads（Facebook / Instagram）文案规格

| Element | Recommended | Max | Notes |
|---------|:----------:|:---:|-------|
| Primary text | **125 chars** | 2,200 | 前 125 字符在"See more"前可见 |
| Headline | **40 chars** | 255 | 在图片/视频下方 |
| Description | **30 chars** | — | 仅在部分版位显示 |
| Image | **1080×1080** | — | Feed 用方形 |
| Stories/Reels | **1080×1920** | — | 竖向 9:16 |
| Video length | **15-60s** | 240 min | 15-30 秒表现最佳 |

CTA：Shop Now、Learn More、Get Offer、Sign Up、Order Now。

**示例：**
```
Primary text: Your evening ritual, upgraded. Hand-poured soy candles that fill your space with natural fragrance for 60+ hours. 🕯️
Headline: Shop Handmade Soy Candles
Description: From $34 · Free Shipping
CTA: Shop Now
```

#### TikTok Ads 文案规格

| Element | Max Length | Notes |
|---------|:---------:|-------|
| Ad text / caption | **100 characters** | 保持简短 —— 用户滚动很快 |
| Display name | **40 characters** | 你的品牌名称 |
| Video | **9:16 vertical** | 最低 720×1280 |
| Video length | **9-15 seconds** | 最佳区间；最长 60 秒 |
| Spark Ads | N/A | 推广现有自然帖子 —— 无需单独文案 |

CTA：Shop Now、Learn More、Download、Contact Us。

**钩子规则：** 前 2-3 秒必须抓住注意力。以动作、问题或令人惊讶的视觉开场 —— 绝不要用 logo 或缓慢的开场。

**示例：**
```
Hook (0-3s): [Close-up of match striking, candle being lit in cozy room]
Caption: The only candle that lasts 60+ hours 🕯️ #soycandle #cozyvibes
CTA: Shop Now
```

#### 创意简报（所有平台）

为每个平台还需提供：
- **视觉风格方向**：生活方式、纯产品、UGC、对比，或前后对比
- **视频钩子概念**：前 3 秒发生什么（成败关键时刻）
- **关键信息**：创意必须传达的 2-3 个要点
- **不应做什么**：此产品类型的常见错误（例如，"Don't use stock photos for a handmade product"）

#### 创意资产提示词

生成用户可直接拿给设计师或 AI 图像工具（Midjourney、DALL-E、Flux 等）使用的现成提示词：

**为每个推荐的平台提供 2-3 个图像提示词：**

```
📸 AI Image Prompt (Product Shot):
"[Product] on [surface/background], [lighting style], [camera angle], 
[mood/aesthetic], commercial product photography, [aspect ratio]"

📸 AI Image Prompt (Lifestyle):
"[Scene description with product in context], [lighting], [color palette], 
[mood], editorial photography style, [aspect ratio]"

📸 AI Image Prompt (Ad Creative):
"[Scene] with space for text overlay on [top/bottom/left], 
[style], [dimensions for platform]"
```

**对于视频广告，提供一份分镜清单：**
```
🎬 Video Shot List (15s):
0-3s: [Hook — what grabs attention]
3-8s: [Product showcase — key features/benefits]
8-12s: [Social proof or lifestyle context]
12-15s: [CTA — clear next step + end card]
```

**对于设计师简报，包含：**
- 交付物：每个平台所需的确切尺寸和数量
- 参考情绪/风格（例如，"Aesop-style minimalist" 或 "Glossier-style friendly"）
- 品牌色彩和字体（如果用户提供）
- 设计师应交付哪些资产（PSD、PNG、视频文件）

此部分确保用户能够立即根据策略行动 —— 无论是用 AI 工具生成视觉素材，还是给设计师/摄影师下简报。

### 第 A7 步：生成完整策略

将第 A1-A6 步编译为下方的模式 A 输出模板。

---

## 模式 B 工作流 —— 优化现有

### 第 B1 步：收集平台数据

| Detail | Critical? | Notes |
|--------|:---------:|-------|
| 正在运行的平台 | ✅ Yes | Google、Meta、TikTok 等 |
| 各平台支出 | ✅ Yes | 每月或每日 |
| 各平台 ROAS 或 CPA | ✅ Yes | 核心指标 |
| 产品利润率 | ✅ Yes | 用于计算盈亏平衡 |
| 活动运行时长 | Helpful | 新活动需要运行 2-4 周后才能优化 |
| CTR 和转化率 | Bonus | 更深入的表现分析 |
| 表现最佳/最差的受众 | Bonus | 用于受众优化 |

### 第 B2 步：跨平台审核

将每个平台与盈亏平衡和目标 ROAS 进行比较：

| Platform | Spend | ROAS | vs Break-even | vs Target | Status | Action |
|----------|------:|:----:|:-------------:|:---------:|:------:|--------|
| Google Shopping | $3,000 | 4.5x | ✅ +3.2x | ✅ +2.0x | 🟢 | Scale budget |
| Meta Prospecting | $1,200 | 1.8x | ✅ +0.5x | ❌ -0.7x | 🟡 | Optimize audiences |
| Meta Retargeting | $600 | 5.2x | ✅ +3.9x | ✅ +2.7x | 🟢 | Scale budget |
| TikTok | $800 | 0.9x | ❌ -0.4x | ❌ -1.6x | 🔴 | Cut or restructure |

### 第 B3 步：预算重新分配

将资金从表现不佳者转移到赢家：
- 🟢 超过目标 ROAS 的平台 → 增加预算 20-30%
- 🟡 处于盈亏平衡与目标之间的平台 → 扩量前先优化
- 🔴 低于盈亏平衡的平台 → 削减预算 50% 或暂停

### 第 B4 步：各平台优化

为每个表现不佳的平台提供具体操作：
- **Google：** 关键词否定列表、出价策略变更、活动类型切换
- **Meta：** 受众细化、创意刷新、版位优化、相似受众扩展
- **TikTok：** 创意钩子变更、定向调整、Spark Ads 转向

### 第 B5 步：生成优化计划

编译为下方的模式 B 输出模板，包含按优先级排序的操作和时间线。

---

## 输出格式

### 模式 A 输出 —— 多平台策略

```
# ✅ E-Commerce PPC Strategy — Ready to Implement

## Financial Framework
Product: [name] | Price: $XX | Margin: XX%
Break-even ROAS: X.Xx | Target ROAS: X.Xx | Max CPA: $XX
Monthly Budget: $X,XXX

## Platform Mix
[Visual showing recommended platforms and % allocation]

## Platform 1: [Google Ads / Meta / TikTok]
  Budget: $XXX/month (XX%)
  Campaign Type: [type]
  Targeting: [audiences / keywords]
  Bidding: [strategy]

  Ad Copy (3 variations):
    V1: [headline] | [description] | [CTA]
    V2: ...
    V3: ...

  Creative Brief:
    Format: [dimensions + type]
    Style: [lifestyle / UGC / product demo / comparison]
    Hook: [first 3 seconds concept for video, or key visual for static]
    Key Messages: [2-3 bullet points]

  Creative Asset Prompts:
    📸 Product Shot: "[AI image prompt ready to paste into Midjourney/DALL-E]"
    📸 Lifestyle: "[AI image prompt for lifestyle scene]"
    📸 Ad Creative: "[AI image prompt with text overlay space]"
    🎬 Video (15s):
      0-3s: [Hook]
      3-8s: [Product showcase]
      8-12s: [Social proof / lifestyle]
      12-15s: [CTA + end card]

## Platform 2: [...]
  [same structure]

## Budget Summary
| Platform | Monthly | Daily | % | Expected ROAS | Expected Revenue |
|----------|---------|-------|---|:-------------:|-----------------:|
| [name]   | $XXX    | $XX   | XX% | X.Xx       | $X,XXX           |

## 30-Day Test Plan
Week 1: [launch actions]
Week 2: [check metrics, early optimizations]
Week 3: [scale winners, cut losers]
Week 4: [full review, reallocate]
```

### 模式 B 输出 —— 跨平台优化

```
# ✅ PPC Optimization Actions — Ready to Implement

## Priority 1: Budget Shifts (Do Today)
  [Platform]: $XX/mo → $XX/mo (reason)
  [Platform]: $XX/mo → $XX/mo (reason)

## Priority 2: Platform-Specific Fixes (This Week)
  [Platform]: [specific actions — audience changes, creative refresh, etc.]

## Priority 3: Testing (Next Week)
  [New audience / creative / platform to test]

## Cross-Platform Audit
[Full comparison table from Step B2]

## Expected Results (4 Weeks)
| Metric | Current | Target | Impact |
|--------|---------|--------|--------|
| Blended ROAS | X.Xx | X.Xx | +XX% |
| Monthly Revenue | $X,XXX | $X,XXX | +$X,XXX |
```

---

## 其他技能

此技能涵盖跨平台策略。对于特定平台的执行，请查看这些专用技能：

- **google-ads-ecommerce** —— Google Shopping、Search 和 Performance Max 活动设置（即将推出）
- **meta-ads-ecommerce** —— Facebook 和 Instagram 广告活动设置（即将推出）
- **tiktok-ads-ecommerce** —— TikTok 广告活动设置（即将推出）

更多电商技能：[nexscope-ai/eCommerce-Skills](https://github.com/nexscope-ai/eCommerce-Skills)

### 在 Amazon 上销售？

**[amazon-ppc-campaign](https://github.com/nexscope-ai/Amazon-Skills/tree/main/amazon-ppc-campaign)** —— 构建并优化 Amazon Sponsored Products / Brands / Display 活动。计算 ACoS 目标，按活动类型分组关键词，基于 Amazon 的建议范围设置出价策略。输出遵循 Seller Central 层级 —— 可直接实施。

```bash
npx skills add nexscope-ai/Amazon-Skills --skill amazon-ppc-campaign -g
```

查看所有 Amazon 卖家技能：[nexscope-ai/Amazon-Skills](https://github.com/nexscope-ai/Amazon-Skills)

## 局限性

此技能基于行业基准和产品分析提供战略规划与创意方向。它无法访问实时广告平台数据、制作实际的图片/视频、设置追踪像素或直接管理广告账户。如需基于实时数据进行更深入的优化，请查看 **[Nexscope](https://www.nexscope.ai/)** —— 你的 AI 助手，助你做出更明智的电商决策。

---

**Built by [Nexscope](https://www.nexscope.ai/)** —— 用 AI 研究、验证并把握电商机会。
