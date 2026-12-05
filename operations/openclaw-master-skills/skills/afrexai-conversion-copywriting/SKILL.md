---
name: afrexai-conversion-copywriting
description: 为任意载体撰写高转化文案——落地页、邮件、广告、销售页、产品描述、CTA、视频脚本等。完整的转化型文案系统，包含调研方法论、12 个经过验证的框架、滑动文件模板、评分量表和 A/B 测试规范。当你需要撰写或审查任何旨在驱动行动的文案时使用。
description_en: "Write high-converting copy for any medium—landing pages, emails, ads, sales pages, product descriptions, CTAs, video scripts, and more. A complete conversion copywriting system with research methodology, 12 proven frameworks, swipe file templates, scoring rubrics, and A/B testing specifications. Use when you need to write or review any copy designed to drive action."
description_ar: "كتابة نصوص عالية التحويل لأي وسيط — صفحات الهبوط والبريد الإلكتروني والإعلانات وصفحات البيع وأوصاف المنتجات وأزرار الحث على الإجراء ونصوص الفيديو وغيرها. نظام شامل للنصوص التحويلية يشمل منهجية البحث و12 إطارًا مجرّبًا وقوالب ملفات منزلقة ومقاييس تقييم ومواصفات اختبار A/B. يُستخدم عند الحاجة إلى كتابة أو مراجعة أي نص يهدف إلى دفع الجمهور إلى اتخاذ إجراء."
description_ms: "Tulis salinan berpenukaran tinggi untuk mana-mana medium—halaman pendaratan, e-mel, iklan, halaman jualan, penerangan produk, CTA, skrip video dan lain-lain. Sistem salinan penukaran lengkap dengan metodologi penyelidikan, 12 rangka kerja terbukti, templat fail gelangsar, skala pemarkahan dan spesifikasi ujian A/B. Gunakan apabila anda perlu menulis atau menyemak sebarang salinan yang bertujuan mendorong tindakan."
description_vi: "Viết nội dung chuyển đổi cao cho mọi kênh — trang đích, email, quảng cáo, trang bán hàng, mô tả sản phẩm, CTA, kịch bản video, v.v. Hệ thống copy chuyển đổi hoàn chỉnh với phương pháp nghiên cứu, 12 framework đã được kiểm chứng, mẫu sliding file, thang điểm và quy chuẩn A/B testing. Dùng khi bạn cần viết hoặc đánh giá bất kỳ nội dung nào nhằm thúc đẩy hành động."
---

# Conversion Copywriting Engine

> Copy is salesmanship in print. This isn't about writing — it's about selling. Every word earns its place or gets cut.

## Quick Health Check

Rate the copy 1-5 on each dimension. Score < 24 = rewrite needed:

| # | Dimension | Question |
|---|-----------|----------|
| 1 | Clarity | Can a 12-year-old understand the offer in 5 seconds? |
| 2 | Specificity | Are there numbers, timeframes, and concrete outcomes? |
| 3 | Desire | Does the reader WANT the outcome described? |
| 4 | Proof | Is there evidence (testimonials, data, logos, case studies)? |
| 5 | Urgency | Is there a reason to act NOW vs later? |
| 6 | Friction | Are objections addressed before they arise? |
| 7 | Voice | Does it sound like a human, not a corporation? |
| 8 | CTA | Is the next step crystal clear and low-risk? |

**Score: /40** — Below 32 = significant opportunity. Below 24 = copy is actively losing money.

---

## Phase 1: Research Before Writing

Never write a single word until you complete this. Bad research = bad copy, no matter how clever.

### 1.1 Voice of Customer (VoC) Mining

The goal: steal your customer's EXACT words and mirror them back.

**Sources (ranked by value):**

| Source | What to Extract | Where to Find |
|--------|----------------|---------------|
| Support tickets | Pain language, frustration words | Helpdesk, Intercom, Zendesk |
| Sales call recordings | Objections, "I wish...", buying triggers | Gong, call notes |
| Review sites | Praise patterns, complaint patterns | G2, Capterra, Trustpilot, Amazon |
| Reddit/forums | Unfiltered problems, slang, emotional language | r/[industry], Quora, niche forums |
| Competitor reviews | What competitors fail at (your opportunity) | G2, App Store, Amazon |
| Survey responses | Direct answers to "why did you buy/not buy?" | Typeform, post-purchase surveys |
| Social comments | Reaction language, share triggers | Twitter replies, LinkedIn comments |

**VoC Extraction Template:**

```yaml
voC_research:
  product: "[Product name]"
  date: "YYYY-MM-DD"
  
  pain_statements:  # Exact quotes about the problem
    - quote: "I spend 3 hours every morning just reconciling invoices"
      source: "G2 review - AccountingSoft competitor"
      frequency: "high"  # How often this sentiment appears
    - quote: ""
      source: ""
      frequency: ""
  
  desire_statements:  # What they WANT (outcome language)
    - quote: "I just want to click one button and have it done"
      source: "Reddit r/smallbusiness"
      frequency: "medium"
    - quote: ""
      source: ""
      frequency: ""
  
  objection_statements:  # Why they hesitate
    - quote: "Every tool like this requires a PhD to set up"
      source: "Support ticket"
      frequency: "high"
    - quote: ""
      source: ""
      frequency: ""
  
  trigger_events:  # What made them start looking
    - "Hired 5th employee and spreadsheets broke"
    - "Missed a tax deadline"
    - ""
  
  words_they_use:  # Industry/audience vocabulary
    - "reconciliation" not "financial harmonization"
    - "setup" not "onboarding flow"
    - ""
  
  competitors_they_mention: []
  
  buying_criteria:  # What matters most (ranked)
    - "Easy to set up (< 1 hour)"
    - "Integrates with QuickBooks"
    - ""
```

### 1.2 Awareness Levels (Eugene Schwartz)

Every piece of copy must match the reader's awareness level. Writing "Buy now!" to someone who doesn't know they have a problem = wasted words.

| Level | They Know... | Your Job | Lead With |
|-------|-------------|----------|-----------|
| **Unaware** | Nothing about the problem | Educate about the pain | Story, shocking stat, question |
| **Problem-Aware** | They have a problem | Agitate the pain, introduce solution category | "Tired of X? Here's why..." |
| **Solution-Aware** | Solutions exist | Differentiate YOUR solution | "Unlike other tools, we..." |
| **Product-Aware** | Your product exists | Overcome objections, prove value | Social proof, comparison, demo |
| **Most Aware** | Your product, ready to buy | Remove final friction | Deal, guarantee, urgency |

**Rule:** The less aware they are, the longer the copy needs to be. Unaware = long-form education. Most Aware = short CTA + offer.

### 1.3 One Reader, One Offer, One Action

Before writing, fill this in:

```yaml
copy_brief:
  surface: ""  # Landing page, email, ad, sales page, etc.
  one_reader: ""  # Specific person (not "small businesses" — "Sarah, ops manager at 50-person agency")
  awareness_level: ""  # Unaware / Problem / Solution / Product / Most Aware
  one_offer: ""  # What exactly are you offering?
  one_action: ""  # What exactly should they DO?
  primary_emotion: ""  # Fear, desire, curiosity, frustration, hope
  proof_available: []  # Testimonials, case studies, data points you can use
  objections_to_address: []  # Top 3 reasons they'd say no
  word_count_target: ""  # Constraint forces clarity
```

---

## Phase 2: Headline Writing

The headline does 80% of the work. If the headline fails, nothing else matters.

### 2.1 Headline Formulas (12 Proven Patterns)

| # | Formula | Example |
|---|---------|---------|
| 1 | **[Number] Ways to [Desired Outcome] Without [Pain]** | "7 Ways to Cut Hiring Time Without Lowering Standards" |
| 2 | **How [Specific Person] [Achieved Result] in [Timeframe]** | "How a 3-Person Agency Landed $240K in Clients in 90 Days" |
| 3 | **Stop [Bad Thing]. Start [Good Thing].** | "Stop Guessing at Pricing. Start Charging What You're Worth." |
| 4 | **The [Adjective] Way to [Outcome]** | "The Lazy Way to Write Emails That Get Replies" |
| 5 | **[Outcome] in [Timeframe] — or [Bold Guarantee]** | "Double Your Pipeline in 30 Days — or We Work Free Until You Do" |
| 6 | **Why [Counterintuitive Claim]** | "Why Your Best Salesperson Is Costing You Revenue" |
| 7 | **[Pain Statement] → [Outcome Statement]** | "From 60-Hour Weeks → Automated Operations in 14 Days" |
| 8 | **What [Respected Group] Knows About [Topic] That You Don't** | "What Top 1% of SaaS Founders Know About Pricing" |
| 9 | **Are You Making These [Number] [Mistake Type] Mistakes?** | "Are You Making These 5 Cold Email Mistakes?" |
| 10 | **[Big Number/Stat] + Implication** | "83% of Proposals Lose on Price. Here's How to Win on Value." |
| 11 | **The [Framework/Secret/Method] Behind [Impressive Result]** | "The 3-Step Method Behind $50M in Closed Deals" |
| 12 | **[Direct Command] + [Specific Benefit]** | "Cut Your Client Reporting Time by 80% This Week" |

### 2.2 Headline Quality Test

Score each headline candidate 0-2 per criterion:

| Criterion | 0 | 1 | 2 |
|-----------|---|---|---|
| **Specific** | Vague/generic | Somewhat specific | Has numbers, timeframes, or concrete nouns |
| **Benefit-driven** | Feature-focused | Implied benefit | Explicit outcome the reader wants |
| **Curiosity gap** | No reason to read on | Mild interest | "I NEED to know more" |
| **Believable** | Sounds like hype | Plausible | Backed by specificity or proof |
| **Emotional** | Flat/corporate | Slightly engaging | Hits fear, desire, curiosity, or frustration |

**Score: /10** — Ship at 7+. Below 5 = rewrite.

### 2.3 Subheadline Rules

The subheadline expands on the headline promise. It should:
- Add specificity the headline couldn't fit
- Address the reader directly ("you")
- Lower the perceived effort/risk
- Create a "nodding" effect (reader thinks "yes, that's me")

**Pattern:** `[Expand on headline promise] + [For whom] + [Without the main objection]`

Example: Headline: "Double Your Pipeline in 30 Days"  
Subheadline: "The AI-powered outreach system that books qualified calls for B2B founders — without cold calling or hiring SDRs."

---

## Phase 3: Copy Frameworks (The Arsenal)

### 3.1 Core Frameworks

**AIDA — Attention, Interest, Desire, Action**
Best for: Landing pages, sales pages, long-form emails

```
ATTENTION: Hook with the biggest pain or boldest promise
INTEREST: "Here's why this matters to YOU specifically..."
DESIRE: Paint the after-state. Make them feel the transformation.
ACTION: Single, clear, low-risk next step.
```

**PAS — Problem, Agitate, Solution**
Best for: Short emails, ads, social posts, pain-driven products

```
PROBLEM: State the problem in their words (from VoC research)
AGITATE: What happens if they don't solve it? Cost of inaction.
SOLUTION: Your product/offer as the bridge from pain to relief.
```

**BAB — Before, After, Bridge**
Best for: Case studies, testimonials, transformation stories

```
BEFORE: Paint their current painful reality (specific details)
AFTER: Paint the future they want (specific results)
BRIDGE: Your product is the bridge between the two.
```

**PASTOR — Problem, Amplify, Story, Transformation, Offer, Response**
Best for: Long-form sales pages, webinar scripts

```
PROBLEM: Identify the core pain
AMPLIFY: Consequences of not solving (emotional + financial)
STORY: Tell a relevant story (yours, a customer's, or a parable)
TRANSFORMATION: Show before → after with proof
OFFER: Present the solution with everything included
RESPONSE: Clear CTA with urgency
```

**4Ps — Promise, Picture, Proof, Push**
Best for: Ads, product pages, short landing pages

```
PROMISE: What will the reader get? (Specific outcome)
PICTURE: Help them visualize having it (sensory language)
PROOF: Evidence it works (testimonials, data, case studies)
PUSH: CTA with urgency or scarcity
```

**Star-Story-Solution**
Best for: Email sequences, personality-driven brands

```
STAR: Introduce the character (your customer or you)
STORY: The struggle and the journey
SOLUTION: How the product solved the problem
```

### 3.2 Framework Selection Guide

| Situation | Best Framework | Why |
|-----------|---------------|-----|
| Cold audience, long page | PASTOR | Needs full education arc |
| Warm audience, quick action | PAS | They know the pain, move fast |
| Case study / testimonial | BAB | Transformation is the proof |
| Product launch | AIDA | Classic structure, works everywhere |
| Ad copy (< 100 words) | 4Ps | Compact but complete |
| Email nurture sequence | Star-Story-Solution | Builds relationship through narrative |
| Retargeting / remarketing | PAS (short) | They already know you, agitate to return |

---

## Phase 4: Surface-Specific Templates

### 4.1 Landing Page Structure

```
[HERO SECTION]
├── Headline (formula from Phase 2)
├── Subheadline (expand + specify + de-risk)
├── Hero image or demo GIF
├── Primary CTA button
└── Social proof bar (logos, "Trusted by X companies", star rating)

[PROBLEM SECTION]
├── "Sound familiar?" or "You're here because..."
├── 3-4 pain bullets (from VoC, in their words)
└── Cost of inaction statement

[SOLUTION SECTION]
├── "Here's how [Product] fixes this"
├── 3 key benefits (NOT features) with icons
├── Each benefit: [Benefit headline] + [1-2 sentence expansion] + [Proof point]
└── Screenshot or visual

[SOCIAL PROOF SECTION]
├── 2-3 testimonials (name, company, result, photo)
├── OR case study snippet (Before → After with numbers)
└── Trust badges (security, integrations, awards)

[OBJECTION HANDLING SECTION]
├── FAQ or "Common questions" (address top 3-5 objections)
└── Each answer is a mini-sale (reframe objection → benefit)

[FINAL CTA SECTION]
├── Restate the core promise
├── Risk reversal (guarantee, free trial, no CC required)
├── CTA button (same as hero)
└── Urgency element if genuine (limited spots, price going up, deadline)
```

### 4.2 Email Copy Templates

**Cold Email (first touch):**
```
Subject: [Specific observation about their business]

[First name],

[Observation about their company — proves you did research, 1 sentence]

[Problem you solve — framed as "companies like yours" + specific pain, 1-2 sentences]

[Result you've delivered — specific number/outcome, 1 sentence]

[Soft CTA — question or offer, not "let me know if you want to chat"]

[Name]

P.S. [Proof point or curiosity hook]
```

**Welcome Email (post-signup):**
```
Subject: You're in — here's your [thing] + what to do first

[First name],

Welcome to [Product]. You just made a smart move.

Here's your [thing they signed up for]:
→ [Link or attachment]

**Your next step (takes 2 minutes):**
[Single specific action that gets them to first value]

If you hit any snags, reply to this email — I read every one.

[Name]
[Title] at [Company]
```

**Abandoned Cart / Trial Expiring:**
```
Subject: Still thinking it over?

[First name],

You [started a trial / added X to cart] [timeframe] ago but didn't [complete / continue].

Totally fine — here's what you might be wondering:

**"Is it worth the price?"**
[1-2 sentences with proof point / ROI calculation]

**"What if it doesn't work for me?"**
[Risk reversal — guarantee, refund policy, support]

**"I don't have time right now"**
[Time-to-value statement — "takes 10 minutes to set up"]

[CTA — "Pick up where you left off →"]

[Name]
```

### 4.3 Ad Copy Templates

**Facebook/Instagram Ad:**
```
[Hook — first line must stop the scroll, max 125 chars]
↓
[Problem — 1-2 lines, relatable pain]
↓
[Solution — what your product does differently, 1-2 lines]
↓
[Proof — number, testimonial snippet, or social proof]
↓
[CTA — "Click [Link] to [specific outcome]"]
```

**Google Search Ad:**
```
Headline 1: [Primary keyword + benefit] (30 chars)
Headline 2: [Proof/number + differentiator] (30 chars)
Headline 3: [CTA or offer] (30 chars)
Description: [Expand on benefit] + [Address objection] + [CTA] (90 chars)
```

**LinkedIn Ad:**
```
[Pattern interrupt — stat, question, or contrarian take]

[2-3 lines expanding on the problem — professional tone, specific to role]

[What we built / discovered / proved — 1-2 lines]

[CTA with specific value exchange — "Download the playbook" not "Learn more"]
```

### 4.4 Sales Page (Long-Form)

```
1. HEADLINE — Biggest promise or transformation
2. SUBHEADLINE — For whom + timeframe + de-risk
3. OPENING STORY — Paint the painful "before" state (2-3 paragraphs)
4. AGITATION — Cost of staying stuck (emotional + financial)
5. INTRODUCTION — "There's a better way" (introduce your solution concept)
6. WHAT'S INCLUDED — Bullet list of everything, each bullet = mini benefit
7. BONUSES — Additional value stacked on top
8. SOCIAL PROOF — 3-5 testimonials with results
9. PRICE REVEAL — Anchor high first, then show actual price
10. GUARANTEE — Risk reversal (money-back, satisfaction, results-based)
11. FAQ — Overcome remaining objections
12. FINAL CTA — Urgency + restate the transformation
13. P.S. — Restate the best benefit + guarantee (many people skip to P.S.)
```

### 4.5 Product Description

```
[One-line benefit headline — what it DOES for the buyer]

[2-3 sentences: who it's for, what problem it solves, key differentiator]

Key features:
• [Feature] — [Why it matters to the buyer]
• [Feature] — [Why it matters to the buyer]
• [Feature] — [Why it matters to the buyer]

[Social proof snippet — "Used by X", review quote, or stat]

[CTA]
```

### 4.6 Video Script (VSL / Demo)

```
[0:00-0:10] HOOK — Bold claim or question that creates curiosity gap
[0:10-0:45] PROBLEM — Paint the pain (specific, relatable scenario)
[0:45-1:30] AGITATE — What happens if they don't solve it (costs, risks)
[1:30-3:00] SOLUTION — Introduce your product, show it working
[3:00-4:00] PROOF — Results, testimonials, before/after
[4:00-4:30] OFFER — What they get, what it costs, guarantee
[4:30-5:00] CTA — Tell them exactly what to do next
```

---

## Phase 5: Persuasion Techniques

### 5.1 Power Words by Emotion

| Emotion | Words That Trigger It |
|---------|----------------------|
| **Urgency** | Now, today, deadline, before, expires, limited, last chance, final |
| **Curiosity** | Secret, hidden, little-known, discover, revealed, behind-the-scenes |
| **Fear** | Mistake, avoid, warning, risk, lose, miss, fail, never |
| **Desire** | Imagine, transform, unlock, achieve, breakthrough, freedom |
| **Trust** | Proven, guaranteed, tested, backed, certified, research-backed |
| **Exclusivity** | Exclusive, invitation-only, limited, handpicked, insider |
| **Simplicity** | Easy, simple, quick, effortless, done-for-you, turnkey, one-click |

### 5.2 Objection Handling in Copy

Every piece of copy must preemptively address objections. The top 5 universal objections:

| Objection | How to Handle It in Copy |
|-----------|-------------------------|
| **"Too expensive"** | Anchor to higher price first, show ROI, cost of NOT buying, payment plans |
| **"I don't have time"** | State time-to-value ("set up in 10 minutes"), show automation |
| **"I don't trust you"** | Social proof, guarantee, "cancel anytime", transparent pricing |
| **"I don't need it now"** | Cost of delay, urgency (genuine), "every day you wait = $X lost" |
| **"It won't work for me"** | Case studies from THEIR industry/role, guarantee, personalization |

### 5.3 Social Proof Hierarchy

Not all proof is equal. Use the highest-tier proof available:

| Tier | Type | Example | Power |
|------|------|---------|-------|
| 1 | Named result + photo | "Sarah at Acme grew revenue 40% in 90 days" [photo] | ★★★★★ |
| 2 | Specific metric | "Clients average 3.2x ROI in the first quarter" | ★★★★ |
| 3 | Volume proof | "Used by 2,400+ companies" | ★★★ |
| 4 | Logo bar | [Company logos] | ★★★ |
| 5 | Star ratings | "4.8/5 on G2 (200+ reviews)" | ★★ |
| 6 | Generic testimonial | "Great product, highly recommend!" | ★ |

**Rule:** Always aim for Tier 1-2. If you only have Tier 5-6, go get better proof before writing more copy.

### 5.4 CTA Writing Rules

| Rule | Bad | Good |
|------|-----|------|
| Be specific about what happens | "Submit" | "Get My Free Report" |
| Use first person | "Start your trial" | "Start my free trial" |
| Reduce perceived risk | "Buy now" | "Try it free for 14 days" |
| Show value, not action | "Sign up" | "Start saving 10 hours/week" |
| Add urgency if genuine | "Learn more" | "Claim your spot (12 left)" |
| One CTA per section | 3 different buttons | Same CTA repeated |

### 5.5 Price Anchoring

Always anchor before revealing price:

```
Pattern 1 — Value Stack:
"You'd normally pay $500/hr for a consultant to do this.
 You could hire a full-time person for $80K/year.
 Or you can get [Product] for $47/month."

Pattern 2 — Cost of Problem:
"The average company loses $23K/year to [problem].
 [Product] costs $97/month. That's a 19x return."

Pattern 3 — Competitor Anchor:
"[Competitor] charges $299/month for half the features.
 [Product] gives you everything for $97/month."
```

---

## Phase 6: Editing & Scoring

### 6.1 The Editing Checklist (run on every piece)

**Clarity Pass:**
- [ ] Remove every word that doesn't earn its place
- [ ] Replace jargon with plain language
- [ ] One idea per sentence. One point per paragraph.
- [ ] Read it aloud. If you stumble, rewrite.

**Specificity Pass:**
- [ ] Replace "many" with actual numbers
- [ ] Replace "quickly" with actual timeframes
- [ ] Replace "improve" with actual outcomes
- [ ] Replace "leading" with actual rankings or proof

**Engagement Pass:**
- [ ] First sentence hooks (would YOU keep reading?)
- [ ] Vary sentence length. Short. Then a longer one that builds. Then short again.
- [ ] Use "you" more than "we" (3:1 ratio minimum)
- [ ] Break up walls of text (no paragraph > 3 lines on mobile)

**Conversion Pass:**
- [ ] CTA is above the fold AND repeated
- [ ] Every section ends with a reason to keep reading or a CTA
- [ ] Objections are addressed BEFORE the CTA
- [ ] Guarantee or risk reversal is prominent

**Trust Pass:**
- [ ] No hype words without proof backing them up
- [ ] Testimonials have names, companies, and specific results
- [ ] Claims are believable (extraordinary claims need extraordinary proof)
- [ ] No AI-speak: cut "leverage", "streamline", "seamlessly", "I'd be happy to"

### 6.2 Copy Scoring Rubric (0-100)

| Dimension | Weight | 0-2 (Weak) | 3-4 (Average) | 5 (Strong) |
|-----------|--------|------------|----------------|------------|
| **Headline** | x4 | Generic, no hook | Has a benefit, somewhat specific | Specific, emotional, curiosity gap |
| **Clarity** | x3 | Confusing, jargon-heavy | Generally clear, some filler | Crystal clear, concise, scannable |
| **Persuasion** | x3 | Lists features only | Some benefits mentioned | Full desire arc with proof |
| **Proof** | x3 | No social proof | Generic testimonials | Named results, specific metrics |
| **CTA** | x3 | Missing or weak | Present but generic | Specific, low-risk, urgent |
| **Voice** | x2 | Corporate/robotic | Acceptable | Sounds like a human who cares |
| **Objection Handling** | x2 | None | FAQ section exists | Woven throughout the copy |

**Score = Sum of (rating × weight).** Max = 100.

| Score | Grade | Action |
|-------|-------|--------|
| 85-100 | A | Ship it |
| 70-84 | B | Minor tweaks, then ship |
| 55-69 | C | Significant rewrite needed |
| 40-54 | D | Fundamental structure problems |
| 0-39 | F | Start over with research |

---

## Phase 7: A/B Testing Protocol

### 7.1 What to Test (Impact Order)

Test the highest-impact element first:

| Priority | Element | Typical Lift |
|----------|---------|-------------|
| 1 | Headline | 20-100%+ |
| 2 | CTA text + placement | 10-40% |
| 3 | Social proof type/placement | 10-30% |
| 4 | Price anchoring | 10-50% |
| 5 | Page length (long vs short) | 5-30% |
| 6 | Image/video | 5-20% |
| 7 | Color/design | 2-10% |

### 7.2 Test Design

```yaml
ab_test:
  element: "Headline"
  hypothesis: "Pain-focused headline will convert better than benefit-focused"
  control: "Automate Your Client Reporting in Minutes"
  variant: "Tired of Spending 10 Hours on Reports Nobody Reads?"
  metric: "click-through rate to pricing page"
  traffic_split: "50/50"
  minimum_sample: 500  # per variant for statistical significance
  duration: "2 weeks or until significance reached"
  confidence_threshold: "95%"
```

### 7.3 Statistical Significance Rules

- **Minimum 100 conversions** per variant before reading results
- **95% confidence** minimum to declare a winner
- **Don't peek** — set the duration and wait. Early stopping = false positives
- **Test one variable** at a time (headline A vs B, not headline A + CTA A vs headline B + CTA B)
- **Document everything** — what you tested, what won, by how much, what you learned

---

## Phase 8: Industry-Specific Copy Angles

### 8.1 B2B SaaS
- Lead with time saved or revenue gained (quantified)
- Speak to the buyer's BOSS (they need to justify the purchase)
- Integration and security are objections, not features (address them, don't lead with them)
- Free trial or freemium = expected. If no free tier, need stronger proof.

### 8.2 Professional Services (Consulting, Agencies)
- Lead with results from similar clients (specificity wins)
- Authority positioning > feature lists
- Case studies are your #1 asset
- Price = value-based, never hourly (frame accordingly)

### 8.3 E-commerce / DTC
- Lead with the transformation, not the product
- Social proof = user photos, reviews, influencer endorsements
- Urgency must be genuine (fake scarcity = brand damage)
- Mobile-first — above-the-fold must convert on a phone

### 8.4 Healthcare / Legal
- Compliance language is mandatory but doesn't have to be boring
- Trust and credentials > bold claims
- Education-first approach (content marketing → conversion)
- Risk reversal = critical (consequences of bad choice are high)

### 8.5 Financial Services
- Regulatory disclaimers are non-negotiable
- Lead with pain of current situation + cost of inaction
- Social proof from peers in similar situations
- Simplify complexity — if they need a glossary, you've lost them

---

## Phase 9: Swipe File — Ready-to-Use Copy Blocks

### 9.1 Guarantee Templates

```
30-Day Money-Back:
"Try [Product] for 30 days. If it doesn't [specific outcome], 
email us and we'll refund every penny. No questions, no hassle."

Results-Based:
"If you don't see [specific measurable result] within [timeframe], 
we'll work with you for free until you do — or refund in full."

Risk Reversal:
"You risk nothing. We risk everything. That's how confident we are 
that [Product] will [outcome]."
```

### 9.2 Urgency Templates (Genuine Only)

```
Scarcity (real):
"We onboard 5 new clients per month to maintain quality. 
[X] spots left for [Month]."

Deadline (real):
"This pricing expires [Date] when we launch v2.0. 
Lock in the current rate now."

Cost of Delay:
"Every week without [solution], you're losing roughly [$ amount]. 
That's [$X * weeks until decision] by the time you decide."
```

### 9.3 Transition Phrases

Use these to maintain momentum between sections:

```
Problem → Solution:  "Here's the thing..."  |  "But it doesn't have to be this way."
Proof → CTA:         "Ready to see the same results?"  |  "Your turn."
Feature → Benefit:   "Which means..."  |  "In plain English:"  |  "Translation:"
Section → Section:   "But that's not all."  |  "It gets better."  |  "Here's where it gets interesting."
```

### 9.4 Opening Lines That Hook

```
Stat hook:      "83% of proposals lose on price. Yours doesn't have to."
Question hook:  "What if your biggest competitor's weakness was your biggest opportunity?"
Story hook:     "Last Tuesday, a 3-person agency closed a $240K deal. Here's exactly how."
Contrarian:     "Most advice about [topic] is wrong. Here's what actually works."
Pain hook:      "You know that sinking feeling when [specific pain moment]?"
```

---

## Phase 10: Anti-Patterns (Copy Killers)

| Anti-Pattern | Why It Kills | Fix |
|-------------|-------------|-----|
| Starting with "We are..." | Nobody cares about you. They care about themselves. | Start with the reader's problem or desired outcome |
| Feature dumping | Features don't sell. Benefits sell. | Every feature → "which means [benefit for reader]" |
| Weak CTA ("Learn more") | Doesn't tell them what they GET | "[Verb] + [Specific value]" — "Get My Free Playbook" |
| Wall of text | Nobody reads dense paragraphs on screens | Max 3 lines per paragraph. Use bullets, bold, whitespace |
| Fake urgency | Erodes trust when they see the "deadline" pass | Only use genuine scarcity/deadlines. Preferably cost-of-delay instead |
| No social proof | Claims without evidence = marketing fluff | Add proof or lower the claim to what you can prove |
| Multiple CTAs | Confused readers don't convert | One CTA per page (can repeat, but always the SAME action) |
| AI-speak | "Leverage", "streamline", "empower", "I'd be happy to" | Sound like a human. Read it aloud. Would a person say this? |
| Being clever over clear | Puns and wordplay sacrifice clarity | If they have to think about your headline, you lost |
| Ignoring mobile | 60%+ of readers are on phones | Short sentences, ample whitespace, thumb-friendly CTA buttons |

---

## Natural Language Commands

| Command | What It Does |
|---------|-------------|
| "Write a landing page for [product]" | Full landing page copy using Phase 4.1 structure |
| "Write a cold email to [person/company]" | Cold email using Phase 4.2 template |
| "Score this copy" | Run Phases 1 health check + Phase 6.2 rubric |
| "Write headlines for [offer]" | Generate 10+ headlines using Phase 2.1 formulas |
| "Write a sales page for [product]" | Long-form sales page using Phase 4.4 |
| "Write ad copy for [platform]" | Platform-specific ad using Phase 4.3 templates |
| "Write a product description for [product]" | Phase 4.5 template |
| "Write an email sequence for [goal]" | Multi-email sequence with Phase 4.2 templates |
| "Rewrite this copy to convert better" | Edit using Phase 6.1 checklist + fix anti-patterns |
| "Run VoC research for [product/market]" | Phase 1.1 research using web search |
| "Write a video script for [product]" | Phase 4.6 VSL template |
| "A/B test plan for [page/email]" | Phase 7 test design |

---

## 中文说明

# 转化型文案引擎

> 文案是印在纸上的推销术。这不是关于写作——而是关于销售。每一个词都要赢得它的位置，否则就被删掉。

## 快速健康检查

对文案的每个维度按 1-5 打分。得分 < 24 = 需要重写：

| # | 维度 | 问题 |
|---|-----------|----------|
| 1 | 清晰度 | 一个 12 岁的孩子能在 5 秒内看懂这个 offer 吗？ |
| 2 | 具体性 | 有没有数字、时间框架和具体结果？ |
| 3 | 渴望 | 读者真的想要文中所描述的结果吗？ |
| 4 | 证据 | 是否有证据（客户证言、数据、logo、案例研究）？ |
| 5 | 紧迫感 | 有没有理由现在就行动而非以后？ |
| 6 | 阻力 | 异议是否在出现之前就被化解？ |
| 7 | 语调 | 听起来像个人，而不像一家公司吗？ |
| 8 | CTA | 下一步是否清晰且低风险？ |

**得分：/40** —— 低于 32 = 有显著提升空间。低于 24 = 文案正在主动地烧钱。

---

## 阶段 1：动笔前的调研

在完成这一步之前，绝不要写下任何一个字。糟糕的调研 = 糟糕的文案，无论你多么巧妙。

### 1.1 客户心声（VoC）挖掘

目标：偷取你客户的原话，再原样回敬给他们。

**来源（按价值排序）：**

| 来源 | 提取什么 | 在哪里找 |
|--------|----------------|---------------|
| 支持工单 | 痛点语言、挫败词汇 | Helpdesk、Intercom、Zendesk |
| 销售通话录音 | 异议、“我希望……”、购买触发点 | Gong、通话记录 |
| 评论站点 | 好评模式、差评模式 | G2、Capterra、Trustpilot、Amazon |
| Reddit/论坛 | 未经过滤的问题、俚语、情绪化语言 | r/[industry]、Quora、垂直论坛 |
| 竞品评论 | 竞品做得不好的地方（你的机会） | G2、App Store、Amazon |
| 问卷回复 | 对“你为什么买/不买？”的直接回答 | Typeform、购后问卷 |
| 社交评论 | 反应语言、转发触发点 | Twitter 回复、LinkedIn 评论 |

**VoC 提取模板：**

```yaml
voC_research:
  product: "[Product name]"
  date: "YYYY-MM-DD"
  
  pain_statements:  # Exact quotes about the problem
    - quote: "I spend 3 hours every morning just reconciling invoices"
      source: "G2 review - AccountingSoft competitor"
      frequency: "high"  # How often this sentiment appears
    - quote: ""
      source: ""
      frequency: ""
  
  desire_statements:  # What they WANT (outcome language)
    - quote: "I just want to click one button and have it done"
      source: "Reddit r/smallbusiness"
      frequency: "medium"
    - quote: ""
      source: ""
      frequency: ""
  
  objection_statements:  # Why they hesitate
    - quote: "Every tool like this requires a PhD to set up"
      source: "Support ticket"
      frequency: "high"
    - quote: ""
      source: ""
      frequency: ""
  
  trigger_events:  # What made them start looking
    - "Hired 5th employee and spreadsheets broke"
    - "Missed a tax deadline"
    - ""
  
  words_they_use:  # Industry/audience vocabulary
    - "reconciliation" not "financial harmonization"
    - "setup" not "onboarding flow"
    - ""
  
  competitors_they_mention: []
  
  buying_criteria:  # What matters most (ranked)
    - "Easy to set up (< 1 hour)"
    - "Integrates with QuickBooks"
    - ""
```

### 1.2 认知层级（Eugene Schwartz）

每一段文案都必须匹配读者的认知层级。对一个还不知道自己有问题的人写“立即购买！”= 浪费文字。

| 层级 | 他们知道…… | 你的任务 | 用什么开头 |
|-------|-------------|----------|-----------|
| **无意识** | 对问题一无所知 | 教育他们认识痛点 | 故事、震撼数据、提问 |
| **问题意识** | 知道自己有问题 | 激化痛点，引入解决方案品类 | “厌倦了 X？这是原因……” |
| **方案意识** | 知道存在解决方案 | 让你的方案脱颖而出 | “与其他工具不同，我们……” |
| **产品意识** | 知道你的产品存在 | 化解异议，证明价值 | 社会证明、对比、演示 |
| **完全意识** | 知道你的产品，准备购买 | 移除最后的阻力 | 优惠、保证、紧迫感 |

**规则：** 他们越不了解，文案就需要越长。无意识 = 长篇教育。完全意识 = 简短 CTA + offer。

### 1.3 一个读者，一个 offer，一个行动

动笔前，先填好这个：

```yaml
copy_brief:
  surface: ""  # Landing page, email, ad, sales page, etc.
  one_reader: ""  # Specific person (not "small businesses" — "Sarah, ops manager at 50-person agency")
  awareness_level: ""  # Unaware / Problem / Solution / Product / Most Aware
  one_offer: ""  # What exactly are you offering?
  one_action: ""  # What exactly should they DO?
  primary_emotion: ""  # Fear, desire, curiosity, frustration, hope
  proof_available: []  # Testimonials, case studies, data points you can use
  objections_to_address: []  # Top 3 reasons they'd say no
  word_count_target: ""  # Constraint forces clarity
```

---

## 阶段 2：标题撰写

标题承担了 80% 的工作。如果标题失败，其余一切都无关紧要。

### 2.1 标题公式（12 个经过验证的模式）

| # | 公式 | 示例 |
|---|---------|---------|
| 1 | **[Number] Ways to [Desired Outcome] Without [Pain]** | "7 Ways to Cut Hiring Time Without Lowering Standards" |
| 2 | **How [Specific Person] [Achieved Result] in [Timeframe]** | "How a 3-Person Agency Landed $240K in Clients in 90 Days" |
| 3 | **Stop [Bad Thing]. Start [Good Thing].** | "Stop Guessing at Pricing. Start Charging What You're Worth." |
| 4 | **The [Adjective] Way to [Outcome]** | "The Lazy Way to Write Emails That Get Replies" |
| 5 | **[Outcome] in [Timeframe] — or [Bold Guarantee]** | "Double Your Pipeline in 30 Days — or We Work Free Until You Do" |
| 6 | **Why [Counterintuitive Claim]** | "Why Your Best Salesperson Is Costing You Revenue" |
| 7 | **[Pain Statement] → [Outcome Statement]** | "From 60-Hour Weeks → Automated Operations in 14 Days" |
| 8 | **What [Respected Group] Knows About [Topic] That You Don't** | "What Top 1% of SaaS Founders Know About Pricing" |
| 9 | **Are You Making These [Number] [Mistake Type] Mistakes?** | "Are You Making These 5 Cold Email Mistakes?" |
| 10 | **[Big Number/Stat] + Implication** | "83% of Proposals Lose on Price. Here's How to Win on Value." |
| 11 | **The [Framework/Secret/Method] Behind [Impressive Result]** | "The 3-Step Method Behind $50M in Closed Deals" |
| 12 | **[Direct Command] + [Specific Benefit]** | "Cut Your Client Reporting Time by 80% This Week" |

### 2.2 标题质量测试

对每个候选标题按每项标准打 0-2 分：

| 标准 | 0 | 1 | 2 |
|-----------|---|---|---|
| **具体** | 模糊/泛泛 | 有点具体 | 有数字、时间框架或具体名词 |
| **利益驱动** | 聚焦功能 | 暗含利益 | 明确给出读者想要的结果 |
| **好奇缺口** | 没有读下去的理由 | 略有兴趣 | “我必须了解更多” |
| **可信** | 听起来像吹嘘 | 合理可信 | 有具体细节或证据支撑 |
| **情绪** | 平淡/官腔 | 略有吸引 | 击中恐惧、渴望、好奇或挫败 |

**得分：/10** —— 7 分以上可发布。低于 5 = 重写。

### 2.3 副标题规则

副标题在标题承诺的基础上展开。它应当：
- 补充标题塞不下的具体信息
- 直接称呼读者（“你”）
- 降低被感知到的付出/风险
- 制造“点头”效应（读者心想“对，这说的就是我”）

**模式：** `[Expand on headline promise] + [For whom] + [Without the main objection]`

示例：标题："Double Your Pipeline in 30 Days"  
副标题："The AI-powered outreach system that books qualified calls for B2B founders — without cold calling or hiring SDRs."

---

## 阶段 3：文案框架（你的武器库）

### 3.1 核心框架

**AIDA —— Attention, Interest, Desire, Action**
最适合：落地页、销售页、长篇邮件

```
ATTENTION: Hook with the biggest pain or boldest promise
INTEREST: "Here's why this matters to YOU specifically..."
DESIRE: Paint the after-state. Make them feel the transformation.
ACTION: Single, clear, low-risk next step.
```

**PAS —— Problem, Agitate, Solution**
最适合：短邮件、广告、社交帖、痛点驱动的产品

```
PROBLEM: State the problem in their words (from VoC research)
AGITATE: What happens if they don't solve it? Cost of inaction.
SOLUTION: Your product/offer as the bridge from pain to relief.
```

**BAB —— Before, After, Bridge**
最适合：案例研究、客户证言、转变故事

```
BEFORE: Paint their current painful reality (specific details)
AFTER: Paint the future they want (specific results)
BRIDGE: Your product is the bridge between the two.
```

**PASTOR —— Problem, Amplify, Story, Transformation, Offer, Response**
最适合：长篇销售页、网络研讨会脚本

```
PROBLEM: Identify the core pain
AMPLIFY: Consequences of not solving (emotional + financial)
STORY: Tell a relevant story (yours, a customer's, or a parable)
TRANSFORMATION: Show before → after with proof
OFFER: Present the solution with everything included
RESPONSE: Clear CTA with urgency
```

**4Ps —— Promise, Picture, Proof, Push**
最适合：广告、产品页、短落地页

```
PROMISE: What will the reader get? (Specific outcome)
PICTURE: Help them visualize having it (sensory language)
PROOF: Evidence it works (testimonials, data, case studies)
PUSH: CTA with urgency or scarcity
```

**Star-Story-Solution**
最适合：邮件序列、个性鲜明的品牌

```
STAR: Introduce the character (your customer or you)
STORY: The struggle and the journey
SOLUTION: How the product solved the problem
```

### 3.2 框架选用指南

| 情境 | 最佳框架 | 原因 |
|-----------|---------------|-----|
| 冷受众，长页面 | PASTOR | 需要完整的教育弧线 |
| 暖受众，快速行动 | PAS | 他们已知痛点，快速推进 |
| 案例研究 / 客户证言 | BAB | 转变本身就是证据 |
| 产品发布 | AIDA | 经典结构，处处适用 |
| 广告文案（< 100 词） | 4Ps | 紧凑但完整 |
| 邮件培育序列 | Star-Story-Solution | 通过叙事建立关系 |
| 再营销 / 重定向 | PAS（短） | 他们已认识你，激化以促回流 |

---

## 阶段 4：载体专属模板

### 4.1 落地页结构

```
[HERO SECTION]
├── Headline (formula from Phase 2)
├── Subheadline (expand + specify + de-risk)
├── Hero image or demo GIF
├── Primary CTA button
└── Social proof bar (logos, "Trusted by X companies", star rating)

[PROBLEM SECTION]
├── "Sound familiar?" or "You're here because..."
├── 3-4 pain bullets (from VoC, in their words)
└── Cost of inaction statement

[SOLUTION SECTION]
├── "Here's how [Product] fixes this"
├── 3 key benefits (NOT features) with icons
├── Each benefit: [Benefit headline] + [1-2 sentence expansion] + [Proof point]
└── Screenshot or visual

[SOCIAL PROOF SECTION]
├── 2-3 testimonials (name, company, result, photo)
├── OR case study snippet (Before → After with numbers)
└── Trust badges (security, integrations, awards)

[OBJECTION HANDLING SECTION]
├── FAQ or "Common questions" (address top 3-5 objections)
└── Each answer is a mini-sale (reframe objection → benefit)

[FINAL CTA SECTION]
├── Restate the core promise
├── Risk reversal (guarantee, free trial, no CC required)
├── CTA button (same as hero)
└── Urgency element if genuine (limited spots, price going up, deadline)
```

### 4.2 邮件文案模板

**冷启动邮件（首次触达）：**
```
Subject: [Specific observation about their business]

[First name],

[Observation about their company — proves you did research, 1 sentence]

[Problem you solve — framed as "companies like yours" + specific pain, 1-2 sentences]

[Result you've delivered — specific number/outcome, 1 sentence]

[Soft CTA — question or offer, not "let me know if you want to chat"]

[Name]

P.S. [Proof point or curiosity hook]
```

**欢迎邮件（注册后）：**
```
Subject: You're in — here's your [thing] + what to do first

[First name],

Welcome to [Product]. You just made a smart move.

Here's your [thing they signed up for]:
→ [Link or attachment]

**Your next step (takes 2 minutes):**
[Single specific action that gets them to first value]

If you hit any snags, reply to this email — I read every one.

[Name]
[Title] at [Company]
```

**弃购 / 试用到期：**
```
Subject: Still thinking it over?

[First name],

You [started a trial / added X to cart] [timeframe] ago but didn't [complete / continue].

Totally fine — here's what you might be wondering:

**"Is it worth the price?"**
[1-2 sentences with proof point / ROI calculation]

**"What if it doesn't work for me?"**
[Risk reversal — guarantee, refund policy, support]

**"I don't have time right now"**
[Time-to-value statement — "takes 10 minutes to set up"]

[CTA — "Pick up where you left off →"]

[Name]
```

### 4.3 广告文案模板

**Facebook/Instagram 广告：**
```
[Hook — first line must stop the scroll, max 125 chars]
↓
[Problem — 1-2 lines, relatable pain]
↓
[Solution — what your product does differently, 1-2 lines]
↓
[Proof — number, testimonial snippet, or social proof]
↓
[CTA — "Click [Link] to [specific outcome]"]
```

**Google 搜索广告：**
```
Headline 1: [Primary keyword + benefit] (30 chars)
Headline 2: [Proof/number + differentiator] (30 chars)
Headline 3: [CTA or offer] (30 chars)
Description: [Expand on benefit] + [Address objection] + [CTA] (90 chars)
```

**LinkedIn 广告：**
```
[Pattern interrupt — stat, question, or contrarian take]

[2-3 lines expanding on the problem — professional tone, specific to role]

[What we built / discovered / proved — 1-2 lines]

[CTA with specific value exchange — "Download the playbook" not "Learn more"]
```

### 4.4 销售页（长篇）

```
1. HEADLINE — Biggest promise or transformation
2. SUBHEADLINE — For whom + timeframe + de-risk
3. OPENING STORY — Paint the painful "before" state (2-3 paragraphs)
4. AGITATION — Cost of staying stuck (emotional + financial)
5. INTRODUCTION — "There's a better way" (introduce your solution concept)
6. WHAT'S INCLUDED — Bullet list of everything, each bullet = mini benefit
7. BONUSES — Additional value stacked on top
8. SOCIAL PROOF — 3-5 testimonials with results
9. PRICE REVEAL — Anchor high first, then show actual price
10. GUARANTEE — Risk reversal (money-back, satisfaction, results-based)
11. FAQ — Overcome remaining objections
12. FINAL CTA — Urgency + restate the transformation
13. P.S. — Restate the best benefit + guarantee (many people skip to P.S.)
```

### 4.5 产品描述

```
[One-line benefit headline — what it DOES for the buyer]

[2-3 sentences: who it's for, what problem it solves, key differentiator]

Key features:
• [Feature] — [Why it matters to the buyer]
• [Feature] — [Why it matters to the buyer]
• [Feature] — [Why it matters to the buyer]

[Social proof snippet — "Used by X", review quote, or stat]

[CTA]
```

### 4.6 视频脚本（VSL / 演示）

```
[0:00-0:10] HOOK — Bold claim or question that creates curiosity gap
[0:10-0:45] PROBLEM — Paint the pain (specific, relatable scenario)
[0:45-1:30] AGITATE — What happens if they don't solve it (costs, risks)
[1:30-3:00] SOLUTION — Introduce your product, show it working
[3:00-4:00] PROOF — Results, testimonials, before/after
[4:00-4:30] OFFER — What they get, what it costs, guarantee
[4:30-5:00] CTA — Tell them exactly what to do next
```

---

## 阶段 5：说服技巧

### 5.1 按情绪分类的力量词

| 情绪 | 能触发它的词 |
|---------|----------------------|
| **紧迫感** | Now, today, deadline, before, expires, limited, last chance, final |
| **好奇** | Secret, hidden, little-known, discover, revealed, behind-the-scenes |
| **恐惧** | Mistake, avoid, warning, risk, lose, miss, fail, never |
| **渴望** | Imagine, transform, unlock, achieve, breakthrough, freedom |
| **信任** | Proven, guaranteed, tested, backed, certified, research-backed |
| **独享** | Exclusive, invitation-only, limited, handpicked, insider |
| **简单** | Easy, simple, quick, effortless, done-for-you, turnkey, one-click |

### 5.2 文案中的异议处理

每一段文案都必须预先化解异议。最常见的 5 个普遍异议：

| 异议 | 在文案中如何应对 |
|-----------|-------------------------|
| **“太贵了”** | 先锚定到更高价格，展示 ROI、不买的代价、分期付款 |
| **“我没时间”** | 说明见效时间（“10 分钟即可搭好”），展示自动化 |
| **“我不信任你”** | 社会证明、保证、“随时取消”、透明定价 |
| **“我现在不需要”** | 拖延的代价、（真实的）紧迫感、“每等一天 = 损失 $X” |
| **“它对我没用”** | 来自他们所在行业/角色的案例、保证、个性化 |

### 5.3 社会证明层级

并非所有证据都同等有力。使用你能拿出的最高级别证据：

| 等级 | 类型 | 示例 | 力度 |
|------|------|---------|-------|
| 1 | 具名结果 + 照片 | "Sarah at Acme grew revenue 40% in 90 days" [photo] | ★★★★★ |
| 2 | 具体指标 | "Clients average 3.2x ROI in the first quarter" | ★★★★ |
| 3 | 数量证明 | "Used by 2,400+ companies" | ★★★ |
| 4 | logo 墙 | [Company logos] | ★★★ |
| 5 | 星级评分 | "4.8/5 on G2 (200+ reviews)" | ★★ |
| 6 | 泛泛的证言 | "Great product, highly recommend!" | ★ |

**规则：** 始终力争第 1-2 级。如果你只有第 5-6 级，先去拿到更好的证据，再写更多文案。

### 5.4 CTA 撰写规则

| 规则 | 差 | 好 |
|------|-----|------|
| 明确会发生什么 | "Submit" | "Get My Free Report" |
| 用第一人称 | "Start your trial" | "Start my free trial" |
| 降低被感知到的风险 | "Buy now" | "Try it free for 14 days" |
| 展示价值，而非动作 | "Sign up" | "Start saving 10 hours/week" |
| 真实时加入紧迫感 | "Learn more" | "Claim your spot (12 left)" |
| 每个版块一个 CTA | 3 个不同按钮 | 重复同一个 CTA |

### 5.5 价格锚定

揭示价格前务必先锚定：

```
Pattern 1 — Value Stack:
"You'd normally pay $500/hr for a consultant to do this.
 You could hire a full-time person for $80K/year.
 Or you can get [Product] for $47/month."

Pattern 2 — Cost of Problem:
"The average company loses $23K/year to [problem].
 [Product] costs $97/month. That's a 19x return."

Pattern 3 — Competitor Anchor:
"[Competitor] charges $299/month for half the features.
 [Product] gives you everything for $97/month."
```

---

## 阶段 6：编辑与评分

### 6.1 编辑检查清单（对每一篇都执行）

**清晰度一遍：**
- [ ] 删除每一个未赢得位置的词
- [ ] 用通俗语言替换行话
- [ ] 一句一意。一段一点。
- [ ] 大声读出来。若有磕绊，就重写。

**具体性一遍：**
- [ ] 用真实数字替换“许多”
- [ ] 用真实时间框架替换“快速”
- [ ] 用真实结果替换“改善”
- [ ] 用真实排名或证据替换“领先”

**吸引力一遍：**
- [ ] 第一句要勾人（换作是你，会继续读吗？）
- [ ] 变化句长。短句。然后一个层层递进的长句。然后再来个短句。
- [ ] “你”用得比“我们”多（至少 3:1 的比例）
- [ ] 打散大段文字（手机上每段不超过 3 行）

**转化一遍：**
- [ ] CTA 在首屏内出现且有重复
- [ ] 每个版块都以“继续读下去的理由”或一个 CTA 收尾
- [ ] 异议在 CTA 之前就被化解
- [ ] 保证或风险逆转放在显眼处

**信任一遍：**
- [ ] 没有缺乏证据支撑的吹嘘词
- [ ] 客户证言带有姓名、公司和具体结果
- [ ] 主张可信（非凡的主张需要非凡的证据）
- [ ] 没有 AI 腔：删掉 "leverage"、"streamline"、"seamlessly"、"I'd be happy to"

### 6.2 文案评分量表（0-100）

| 维度 | 权重 | 0-2（弱） | 3-4（一般） | 5（强） |
|-----------|--------|------------|----------------|------------|
| **标题** | x4 | 泛泛，无钩子 | 有利益，略具体 | 具体、有情绪、有好奇缺口 |
| **清晰度** | x3 | 令人困惑，满是行话 | 总体清晰，有些废话 | 极其清晰、简练、易扫读 |
| **说服力** | x3 | 只罗列功能 | 提到一些利益 | 完整的渴望弧线并附证据 |
| **证据** | x3 | 无社会证明 | 泛泛的证言 | 具名结果、具体指标 |
| **CTA** | x3 | 缺失或薄弱 | 有但泛泛 | 具体、低风险、有紧迫感 |
| **语调** | x2 | 官腔/机械 | 可接受 | 听起来像一个用心的人 |
| **异议处理** | x2 | 无 | 有 FAQ 版块 | 贯穿整篇文案 |

**得分 = ∑（评分 × 权重）。** 满分 = 100。

| 得分 | 等级 | 行动 |
|-------|-------|--------|
| 85-100 | A | 直接发布 |
| 70-84 | B | 小幅调整后发布 |
| 55-69 | C | 需要大幅重写 |
| 40-54 | D | 根本性结构问题 |
| 0-39 | F | 从调研重新开始 |

---

## 阶段 7：A/B 测试规范

### 7.1 测什么（按影响排序）

先测影响最大的元素：

| 优先级 | 元素 | 典型提升 |
|----------|---------|-------------|
| 1 | 标题 | 20-100%+ |
| 2 | CTA 文案 + 位置 | 10-40% |
| 3 | 社会证明类型/位置 | 10-30% |
| 4 | 价格锚定 | 10-50% |
| 5 | 页面长度（长 vs 短） | 5-30% |
| 6 | 图片/视频 | 5-20% |
| 7 | 颜色/设计 | 2-10% |

### 7.2 测试设计

```yaml
ab_test:
  element: "Headline"
  hypothesis: "Pain-focused headline will convert better than benefit-focused"
  control: "Automate Your Client Reporting in Minutes"
  variant: "Tired of Spending 10 Hours on Reports Nobody Reads?"
  metric: "click-through rate to pricing page"
  traffic_split: "50/50"
  minimum_sample: 500  # per variant for statistical significance
  duration: "2 weeks or until significance reached"
  confidence_threshold: "95%"
```

### 7.3 统计显著性规则

- **每个版本至少 100 次转化** 后才读结果
- 宣布胜者至少需 **95% 置信度**
- **不要偷看** —— 设定好时长并等待。提前停止 = 假阳性
- **一次只测一个变量**（标题 A vs B，而不是 标题 A + CTA A vs 标题 B + CTA B）
- **记录一切** —— 测了什么、谁赢了、赢多少、学到了什么

---

## 阶段 8：行业专属文案切入角度

### 8.1 B2B SaaS
- 以节省的时间或带来的营收开篇（量化）
- 说给买家的老板听（他们需要为采购正名）
- 集成与安全是异议，而非卖点（要应对它们，而非以它们开篇）
- 免费试用或免费增值 = 标配。若无免费档，则需更强的证据。

### 8.2 专业服务（咨询、代理机构）
- 以同类客户的成果开篇（具体性致胜）
- 权威定位 > 功能罗列
- 案例研究是你的头号资产
- 价格 = 基于价值，绝不按小时（相应地表述）

### 8.3 电商 / DTC
- 以转变开篇，而非产品本身
- 社会证明 = 用户照片、评论、网红背书
- 紧迫感必须真实（虚假稀缺 = 损害品牌）
- 移动优先 —— 首屏必须能在手机上完成转化

### 8.4 医疗健康 / 法律
- 合规语言是必须，但不必枯燥
- 信任与资质 > 大胆主张
- 教育先行（内容营销 → 转化）
- 风险逆转 = 关键（错误选择的后果很严重）

### 8.5 金融服务
- 监管免责声明不容商量
- 以当前处境的痛点 + 不行动的代价开篇
- 来自相似处境同行的社会证明
- 化繁为简 —— 如果他们需要一本术语表，你就已经失去他们了

---

## 阶段 9：滑动文件——开箱即用的文案块

### 9.1 保证模板

```
30-Day Money-Back:
"Try [Product] for 30 days. If it doesn't [specific outcome], 
email us and we'll refund every penny. No questions, no hassle."

Results-Based:
"If you don't see [specific measurable result] within [timeframe], 
we'll work with you for free until you do — or refund in full."

Risk Reversal:
"You risk nothing. We risk everything. That's how confident we are 
that [Product] will [outcome]."
```

### 9.2 紧迫感模板（仅限真实）

```
Scarcity (real):
"We onboard 5 new clients per month to maintain quality. 
[X] spots left for [Month]."

Deadline (real):
"This pricing expires [Date] when we launch v2.0. 
Lock in the current rate now."

Cost of Delay:
"Every week without [solution], you're losing roughly [$ amount]. 
That's [$X * weeks until decision] by the time you decide."
```

### 9.3 过渡短语

用这些来保持版块之间的势头：

```
Problem → Solution:  "Here's the thing..."  |  "But it doesn't have to be this way."
Proof → CTA:         "Ready to see the same results?"  |  "Your turn."
Feature → Benefit:   "Which means..."  |  "In plain English:"  |  "Translation:"
Section → Section:   "But that's not all."  |  "It gets better."  |  "Here's where it gets interesting."
```

### 9.4 勾人的开场白

```
Stat hook:      "83% of proposals lose on price. Yours doesn't have to."
Question hook:  "What if your biggest competitor's weakness was your biggest opportunity?"
Story hook:     "Last Tuesday, a 3-person agency closed a $240K deal. Here's exactly how."
Contrarian:     "Most advice about [topic] is wrong. Here's what actually works."
Pain hook:      "You know that sinking feeling when [specific pain moment]?"
```

---

## 阶段 10：反模式（文案杀手）

| 反模式 | 为什么致命 | 修复 |
|-------------|-------------|-----|
| 以“We are……”开头 | 没人在乎你。他们只在乎自己。 | 以读者的问题或想要的结果开头 |
| 堆砌功能 | 功能不卖货。利益才卖货。 | 每个功能 → “这意味着[对读者的利益]” |
| 薄弱的 CTA（"Learn more"） | 没告诉他们能“得到”什么 | "[动词] + [具体价值]" —— "Get My Free Playbook" |
| 大段文字墙 | 没人在屏幕上读密集段落 | 每段最多 3 行。用项目符号、加粗、留白 |
| 虚假紧迫感 | 当“截止日期”过去仍在时，信任崩塌 | 只用真实的稀缺/截止。最好改用拖延的代价 |
| 没有社会证明 | 无证据的主张 = 营销空话 | 加上证据，或把主张降到你能证明的程度 |
| 多个 CTA | 困惑的读者不会转化 | 每页一个 CTA（可重复，但始终是同一个动作） |
| AI 腔 | "Leverage"、"streamline"、"empower"、"I'd be happy to" | 像个真人。大声读出来。真人会这么说吗？ |
| 重巧妙而轻清晰 | 双关和文字游戏牺牲了清晰度 | 如果他们得琢磨你的标题，你就输了 |
| 忽略移动端 | 60%+ 的读者在用手机 | 短句、充足留白、便于拇指点按的 CTA 按钮 |

---

## 自然语言命令

| 命令 | 它会做什么 |
|---------|-------------|
| "Write a landing page for [product]" | 用阶段 4.1 结构生成完整落地页文案 |
| "Write a cold email to [person/company]" | 用阶段 4.2 模板撰写冷启动邮件 |
| "Score this copy" | 运行阶段 1 健康检查 + 阶段 6.2 量表 |
| "Write headlines for [offer]" | 用阶段 2.1 公式生成 10+ 个标题 |
| "Write a sales page for [product]" | 用阶段 4.4 撰写长篇销售页 |
| "Write ad copy for [platform]" | 用阶段 4.3 模板撰写平台专属广告 |
| "Write a product description for [product]" | 阶段 4.5 模板 |
| "Write an email sequence for [goal]" | 用阶段 4.2 模板撰写多封邮件序列 |
| "Rewrite this copy to convert better" | 用阶段 6.1 清单编辑 + 修复反模式 |
| "Run VoC research for [product/market]" | 用网络搜索做阶段 1.1 调研 |
| "Write a video script for [product]" | 阶段 4.6 VSL 模板 |
| "A/B test plan for [page/email]" | 阶段 7 测试设计 |
