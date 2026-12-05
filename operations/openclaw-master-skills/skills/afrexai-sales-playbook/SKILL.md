---
name: afrexai-sales-playbook
version: 1.0.0
description: "完整的 B2B 销售系统——从 ICP 到成交赢单。涵盖需求探索框架、异议处理、销售漏斗管理、预测与商机加速。适用于任何 B2B 公司。"
description_en: "The complete B2B sales system — from ICP to closed-won. Covers discovery frameworks, objection handling, pipeline management, forecasting, and deal acceleration. For any B2B company."
description_ar: "نظام كامل للمبيعات بين الشركات — من تحديد العميل المثالي إلى إتمام الصفقة. يغطي أطر استكشاف المتطلبات ومعالجة الاعتراضات وإدارة قمع المبيعات والتنبؤ وتسريع الفرص. يُستخدم في أي شركة B2B."
description_ms: "Sistem jualan B2B lengkap — daripada ICP hingga menutup jualan. Merangkumi rangka kerja penemuan keperluan, pengendalian bantahan, pengurusan saluran jualan, ramalan dan pecutan peluang. Sesuai untuk mana-mana syarikat B2B."
description_vi: "Hệ thống bán hàng B2B hoàn chỉnh — từ ICP đến chốt thương vụ. Bao gồm khung khám phá nhu cầu, xử lý phản đối, quản lý phễu bán hàng, dự báo và tăng tốc cơ hội. Dùng cho mọi công ty B2B."
author: afrexai
tags: sales, b2b, pipeline, crm, deals, closing, objections, forecasting, revenue
---

# B2B Sales Playbook ⚡

**The complete system for running a repeatable, scalable B2B sales operation.**

Not a CRM wrapper. Not a template collection. This is a full sales methodology — from identifying your ideal customer to closing the deal and expanding the account.

---

## Phase 1: Ideal Customer Profile (ICP) & Territory

### ICP Definition Template

```yaml
icp:
  company:
    industry: [SaaS, Fintech, Healthcare, etc.]
    size_employees: [50-500]
    size_revenue: [$5M-$50M ARR]
    geography: [US, UK, DACH, etc.]
    tech_stack: [signals they use tools you integrate with]
    growth_stage: [Series A-C, post-PMF, scaling]
    
  pain_indicators:  # Observable signals, not assumptions
    - hiring_for: [roles that signal the pain you solve]
    - tech_adoption: [recently adopted X tool = need for Y]
    - org_changes: [new VP of X = budget for initiatives]
    - regulatory: [upcoming compliance deadline]
    - public_statements: [earnings call mentions, press releases]
    
  buyer_personas:
    economic_buyer:  # Signs the check
      title_patterns: [VP Sales, CRO, CEO]
      cares_about: [revenue growth, cost reduction, competitive advantage]
      speaks_in: [ROI, board metrics, market share]
      
    champion:  # Fights for you internally
      title_patterns: [Director, Head of, Senior Manager]
      cares_about: [team productivity, career advancement, solving daily pain]
      speaks_in: [workflow, efficiency, team capacity]
      
    technical_evaluator:  # Validates feasibility
      title_patterns: [Engineering Manager, Architect, IT Director]
      cares_about: [integration, security, maintenance burden]
      speaks_in: [APIs, uptime, migration effort]
      
    end_user:  # Uses it daily
      title_patterns: [Individual contributors]
      cares_about: [ease of use, time saved, fewer context switches]
      
  anti-signals:  # DO NOT pursue
    - company_size_under: 20  # too small, long sales cycle for low ACV
    - no_budget_indicator: [startup pre-revenue, recent layoffs >30%]
    - tech_mismatch: [on-prem only, legacy stack incompatible]
    - cultural: [committee-driven decisions with 6+ stakeholders at low ACV]
```

### Territory Planning

**Account Tiering:**

| Tier | Criteria | Accounts | Time Allocation | Touch Frequency |
|------|----------|----------|-----------------|-----------------|
| **Tier 1** | Perfect ICP fit + active pain signals | 20-30 | 50% of time | 2-3x/week |
| **Tier 2** | Good ICP fit, no active signals yet | 50-80 | 30% of time | 1x/week |
| **Tier 3** | Partial fit, worth monitoring | 100-200 | 15% of time | 2x/month |
| **Inbound** | Any qualified inbound | Variable | 5% of time | Respond <1hr |

**Monthly Territory Review:**
1. Re-score all Tier 1 accounts — any demote to Tier 2?
2. Scan Tier 2 for new signals — any promote to Tier 1?
3. Remove dead accounts from Tier 3 (no engagement in 90 days)
4. Add new accounts from prospecting
5. Calculate territory coverage: (accounts with activity / total) — target >80% for Tier 1

---

## Phase 2: Prospecting & Outreach

### Multi-Channel Sequence Framework

**Principle:** No single channel works. Layer them.

**Standard Tier 1 Sequence (14 days):**

| Day | Channel | Action | Goal |
|-----|---------|--------|------|
| 1 | Email | Personalized cold email (see template below) | Open + reply |
| 1 | LinkedIn | View profile + connect (NO pitch in connect msg) | Warm the name |
| 3 | Email | Follow-up with value add (article, insight, data) | Demonstrate expertise |
| 5 | LinkedIn | Comment on their recent post (genuine, not salesy) | Build familiarity |
| 7 | Phone | Cold call (see script below) | Live conversation |
| 7 | Email | Voicemail follow-up email | Multi-touch reinforcement |
| 10 | LinkedIn | Send message referencing your email/call attempts | Channel switch |
| 12 | Email | Breakup email (creates urgency) | Force response |
| 14 | Phone | Final attempt | Last touch |

**Sequence Rules:**
- STOP the sequence the moment they reply (positive OR negative)
- Never send more than 1 email per day to the same person
- Personalization must reference something SPECIFIC (their company, role, recent news)
- If they open but don't reply 3x → they're reading, switch to phone
- If zero engagement after full sequence → move to Tier 3, retry in 90 days

### Cold Email Templates

**Template 1: The Trigger Event**
```
Subject: [Trigger event] → quick thought

[First name],

Saw [specific trigger — new hire, funding, product launch, earnings mention].

When [companies in their situation] hit this stage, [specific problem] usually becomes the bottleneck — [data point or example].

[One sentence on how you solve this, tied to the trigger.]

Worth a 15-min call to see if this applies to [company]?

[Your name]
```

**Template 2: The Peer Reference**
```
Subject: How [similar company] solved [problem]

[First name],

[Similar company in their industry] was dealing with [specific problem] — [quantify: X hours/week, $Y lost, Z% error rate].

They [brief result: cut X by 40%, saved $Y/month, shipped Z days faster].

Happy to share what they did differently — no pitch, just the playbook.

15 min this week?

[Your name]
```

**Template 3: The Breakup**
```
Subject: Closing the loop

[First name],

I've reached out a few times about [problem/topic] — I'll assume the timing isn't right.

If [problem] becomes a priority later, I'm here. 

Deleting your reminder from my CRM now.

[Your name]
```

**Why breakup emails work:** 30-40% reply rate. People respond to loss aversion. "Deleting your reminder" creates fear of losing access.

### Cold Call Script

**Opening (first 10 seconds decide everything):**
```
"Hi [Name], this is [You] from [Company]. 
Did I catch you at an okay time?"

[If yes:]
"I'll be brief. I noticed [trigger/signal] and wanted to ask —
are you currently dealing with [specific problem]?"

[If they confirm the problem:]
"Got it. What's that costing you right now — in time, money, or headaches?"

[Let them talk. Take notes. Ask follow-up questions.]

"That's exactly what we help with. [One sentence proof point.]
Would it make sense to set up 20 minutes this week to dig into this properly?"
```

**Common cold call responses + rebuttals:**

| They Say | You Say |
|----------|---------|
| "Not interested" | "Totally fair — can I ask, is it because [problem] isn't a priority, or you've already solved it?" |
| "Send me an email" | "Happy to — what specifically would be most useful to include? That way I don't waste your time." |
| "We already have a solution" | "Good — how's it working? Most companies I talk to have something in place but still have gaps in [specific area]." |
| "Bad timing" | "When would be better? I can put a reminder in for [suggested date]." |
| "How did you get my number?" | "LinkedIn / your website. I know cold calls aren't fun — I'll keep it under 2 minutes." |

---

## Phase 3: Discovery — The Most Important Meeting

### MEDDPICC Qualification Framework

Score each element 1-3 (1=unknown, 2=partially known, 3=fully confirmed):

```yaml
deal_qualification:
  metrics:  # Quantifiable impact they care about
    score: [1-3]
    detail: "[What numbers matter? Revenue increase, cost reduction, time saved?]"
    source: "[Who told you? Validated how?]"
    
  economic_buyer:  # Person with budget authority
    score: [1-3]
    name: "[Name and title]"
    access: "[Have you spoken to them directly?]"
    priority: "[Is this in their top 3 priorities?]"
    
  decision_criteria:  # How they'll evaluate options
    score: [1-3]
    technical: "[Integration, security, performance requirements]"
    business: "[ROI threshold, payback period, risk tolerance]"
    political: "[Internal politics, competing priorities]"
    
  decision_process:  # How they'll make the decision
    score: [1-3]
    steps: "[What happens between now and signed contract?]"
    timeline: "[When do they need to decide? Hard deadline?]"
    stakeholders: "[Who's involved? Who has veto power?]"
    
  paper_process:  # Legal/procurement steps
    score: [1-3]
    procurement: "[Standard terms or custom negotiation?]"
    legal_review: "[How long does legal take? Past precedent?]"
    security_review: "[Required? How long?]"
    
  identified_pain:  # The problem driving this
    score: [1-3]
    pain: "[What hurts? What breaks?]"
    impact: "[Cost of inaction — quantified]"
    urgency: "[Why now? What happens if they wait?]"
    
  champion:  # Your internal advocate
    score: [1-3]
    name: "[Who is it?]"
    motivation: "[Why do THEY personally care?]"
    power: "[Can they influence the economic buyer?]"
    coached: "[Have you prepped them for internal selling?]"
    
  competition:  # What you're up against
    score: [1-3]
    competitors: "[Named competitors in the evaluation]"
    status_quo: "[Doing nothing is always a competitor]"
    differentiation: "[Why you win against each]"
    
  total_score: "[X/24]"
  # 20-24 = Strong deal, forecast confidently
  # 15-19 = Gaps to fill, work the unknowns
  # 10-14 = At risk, needs significant work
  # <10 = Unqualified, don't invest time
```

### Discovery Questions by Category

**Situation (understand current state):**
1. Walk me through how [process] works today, start to finish.
2. What tools/systems are involved?
3. How many people touch this process?
4. How long has it been this way?

**Problem (surface the pain):**
5. Where does it break down?
6. What's the impact when it fails? (Get a NUMBER)
7. How often does that happen?
8. What have you tried to fix it?
9. Why didn't that work?

**Implication (expand the pain):**
10. If this doesn't get fixed in the next 6 months, what happens?
11. How does this affect [their boss / their team / the company]?
12. What's the cost of doing nothing? (Force them to quantify)
13. What other initiatives depend on solving this?

**Need-Payoff (let THEM sell the solution):**
14. If you could wave a magic wand, what would this look like?
15. What would it mean for your team if [pain] went away?
16. If you could get [specific metric improvement], what would that unlock?
17. How would [their boss] react to those results?

**Process (map the buying journey):**
18. Besides you, who else needs to weigh in on this?
19. What's happened before when you've bought software like this?
20. Is there a budget allocated, or would this need approval?
21. What's the ideal timeline for having this running?
22. What would kill this deal?

### Discovery Call Structure (30 min)

| Segment | Time | What You Do |
|---------|------|-------------|
| Opening | 2 min | Confirm agenda, set expectations, get permission to ask questions |
| Context | 5 min | Ask situation questions — understand their world |
| Pain | 10 min | Ask problem + implication questions — go DEEP on 1-2 pains |
| Vision | 5 min | Ask need-payoff questions — paint the future state |
| Process | 5 min | Map decision process, timeline, stakeholders |
| Next Steps | 3 min | Agree on SPECIFIC next action with date |

**Golden Rule:** Talk <30% of the time. If you're talking more, you're pitching, not discovering.

---

## Phase 4: Demo & Presentation

### The Problem-Solution-Proof Framework

Never demo features. Demo outcomes.

**Structure:**
1. **Mirror their pain** (2 min) — "You told me [specific pain from discovery]. Here's what that costs you: [quantified impact]."
2. **Show the solution** (15 min) — Walk through their USE CASE, not a generic tour. Use THEIR data, THEIR terminology, THEIR workflow.
3. **Prove it works** (5 min) — Case study of similar company. Before/after numbers. "Company X had the same problem. Here's what happened."
4. **Address risks** (3 min) — Proactively surface the top concern they haven't raised yet. "Most companies at your stage worry about [X]. Here's how we handle that."
5. **Next step** (2 min) — Never end without a committed next action.

### Demo Anti-Patterns

| ❌ Don't | ✅ Do Instead |
|----------|---------------|
| Show every feature | Show only what maps to their pain |
| Start with "let me share my screen" | Start with "let me recap what you told me" |
| Say "and we also do..." | Say "you mentioned [pain] — here's exactly how that works" |
| Demo to the whole committee at once | Demo to champion first, then do joint session |
| Let the demo run long | End 5 min early — scarcity signals confidence |
| Send a recording after | Send a 1-page summary with their specific ROI |

### Mutual Action Plan (MAP)

After demo, create a shared doc with the prospect:

```yaml
mutual_action_plan:
  deal: "[Company Name] + [Your Company]"
  target_go_live: "[Date]"
  
  steps:
    - step: "Technical deep-dive with engineering team"
      owner: "[Prospect technical contact]"
      date: "[Date]"
      status: pending
      
    - step: "Security review / questionnaire"
      owner: "[You — send completed questionnaire]"
      date: "[Date]"
      status: pending
      
    - step: "Business case presentation to [Economic Buyer]"
      owner: "[Champion + You]"
      date: "[Date]"
      status: pending
      
    - step: "Proposal / pricing review"
      owner: "[You]"
      date: "[Date]"
      status: pending
      
    - step: "Legal / contract review"
      owner: "[Prospect legal]"
      date: "[Date]"
      status: pending
      
    - step: "Signature"
      owner: "[Economic Buyer]"
      date: "[Date]"
      status: pending
      
    - step: "Kickoff call"
      owner: "[Your CS team]"
      date: "[Date]"
      status: pending
```

**Why MAPs work:** Shared accountability. Visible timeline. Champion can use it to drive internal momentum. You can reference specific dates when things stall.

---

## Phase 5: Objection Handling

### The LAER Framework

Every objection follows this pattern:

1. **Listen** — Let them finish. Don't interrupt. Nod.
2. **Acknowledge** — "That's a fair concern" / "I hear you" (NOT "I understand but...")
3. **Explore** — "Help me understand — is it [X] specifically, or more about [Y]?" (Diagnose the REAL objection)
4. **Respond** — Address the real concern, not the surface one.

### Objection Playbook

**Price Objections:**

| Objection | Real Meaning | Response |
|-----------|-------------|----------|
| "Too expensive" | They don't see the value yet | "Compared to what? Help me understand what you're measuring against." Then re-anchor to cost of doing nothing. |
| "Can you do a discount?" | Testing your confidence | "Our pricing reflects the value we deliver. [Company X] saw [Y result] — the ROI was [Z]x. What specifically feels misaligned?" |
| "We don't have budget" | Not a priority OR wrong buyer | "Is this a timing issue, or is [problem] not a priority this quarter?" If priority: "When budgets reset, can we plan for that?" |
| "Competitor is cheaper" | Using you for leverage OR genuinely price-sensitive | "They may be. The question is what [missing capability] costs you over 12 months. Would you like me to map that out?" |

**Timing Objections:**

| Objection | Real Meaning | Response |
|-----------|-------------|----------|
| "Not now, maybe next quarter" | No urgency | "What changes next quarter? If [problem] costs you [X/month], that's [3X] by next quarter. What would it take to move this up?" |
| "We're in the middle of [other project]" | Genuinely busy OR smokescreen | "Totally get it. When does [project] wrap? Let's lock in a date now so it doesn't slip." |
| "We need to think about it" | Unresolved concern they haven't voiced | "Of course. What specifically do you need to think through? I might be able to address it now." |

**Authority Objections:**

| Objection | Real Meaning | Response |
|-----------|-------------|----------|
| "I need to run this by my boss" | You're not talking to the decision-maker | "Absolutely. What's their biggest concern likely to be? Let's prep for that together." Then: "Would it help if I joined that conversation?" |
| "Our committee decides" | Multi-stakeholder deal | "Who's on the committee? What does each person care about most? Let's make sure the proposal speaks to all of them." |

**Status Quo Objections:**

| Objection | Real Meaning | Response |
|-----------|-------------|----------|
| "We're fine with what we have" | Fear of change > desire for improvement | "How long have you had it? What's changed in your business since then? Most companies I talk to outgrow [current solution] when they hit [their growth stage]." |
| "We built our own" | Pride in internal solution | "That's impressive. What's the maintenance cost? Most teams I talk to find their engineers are spending [X%] of time maintaining instead of building product." |

### The "Negative Reverse" Technique

When objections keep coming, flip the script:

> "It sounds like this might not be the right fit. Should we just call it?"

This does two things:
1. Takes pressure off — they stop defending
2. Forces them to either agree (you saved time) or sell THEMSELVES on why it IS a fit

---

## Phase 6: Closing & Negotiation

### Closing Signals (When to Ask)

**Verbal:**
- "What would implementation look like?"
- "How does pricing work?"
- "Can we do a pilot?"
- "What's the contract length?"
- "When could we start?"

**Behavioral:**
- They introduce you to additional stakeholders
- They ask for references
- They share internal documents/requirements
- Response time gets faster
- They start using "we" and "when" instead of "if"

### Closing Techniques

**1. The Summary Close**
```
"So to recap — [problem] is costing you [X/month], you need a solution 
by [date] for [reason], and [your product] addresses [their top 3 criteria]. 
Shall I send the agreement?"
```

**2. The Next Step Close**
```
"Based on everything we've discussed, the next step would be 
[specific action — contract review, pilot setup, intro to CS]. 
Should I kick that off?"
```

**3. The Assumptive Close**
```
"Great — I'll have the proposal over by end of day. 
Would you prefer monthly or annual billing?"
```

**4. The Puppy Dog Close (for hesitant buyers)**
```
"Tell you what — let's do a 14-day pilot with [specific use case]. 
You'll see [expected result] in the first week. 
If it doesn't deliver, no hard feelings. Fair?"
```

### Negotiation Rules

1. **Never negotiate against yourself.** If they ask for a discount, ask what they'd give in return (longer term, case study, referral, faster signature).
2. **Trade, don't cave.** Every concession must get something back.
3. **Anchor high.** Start with your full price. The first number sets the range.
4. **Silence is power.** After stating your price, STOP TALKING. Let them respond.
5. **Know your walk-away.** Before any negotiation, set your floor. Below that = no deal.
6. **Bundle value, don't discount price.** Add a month free, add training, add premium support — don't cut the sticker price.
7. **Create deadline.** "This pricing is valid through [date]" or "I have 2 onboarding slots left this quarter."

### Discount Decision Tree

```
Prospect asks for discount
├── Do they have budget? 
│   ├── YES → Don't discount. Anchor to value.
│   └── NO → Is the deal strategic (logo, case study, expansion potential)?
│       ├── YES → Offer trade: discount for [annual commit / case study / referral]
│       └── NO → Walk away or defer to next quarter
├── Is this a competitive situation?
│   ├── YES → Don't discount on price. Win on value + risk reduction.
│   └── NO → They're testing. Hold firm. "Our pricing reflects..."
└── Final rule: NEVER discount more than 20% on any deal. 
    Below that, you're training them to negotiate hard every renewal.
```

---

## Phase 7: Pipeline Management

### Pipeline Stages & Exit Criteria

| Stage | Definition | Exit Criteria | Probability |
|-------|-----------|---------------|-------------|
| **Prospecting** | Initial outreach, no meeting yet | Meeting booked | 5% |
| **Discovery** | First meeting held | Pain confirmed, ICP match validated | 15% |
| **Evaluation** | Active evaluation, demo delivered | Champion identified, decision criteria known | 30% |
| **Proposal** | Proposal/pricing sent | Budget confirmed, decision process mapped | 50% |
| **Negotiation** | Terms being discussed | Verbal commit, legal/procurement started | 75% |
| **Closed Won** | Contract signed | ✅ Revenue recognized | 100% |
| **Closed Lost** | Deal lost | Reason documented, next steps noted | 0% |

**Stage Hygiene Rules:**
- No deal stays in a stage for more than 2x the average time for that stage
- Every deal must have a next step with a date
- If a deal has no activity for 14 days → flag for review
- Update stages based on BUYER actions, not your actions (you sending a proposal ≠ Proposal stage; them REVIEWING it does)

### Weekly Pipeline Review Template

```yaml
pipeline_review:
  date: "[YYYY-MM-DD]"
  
  summary:
    total_pipeline: "$[X]"
    weighted_pipeline: "$[X]"
    new_this_week: [X deals, $Y]
    advanced_this_week: [X deals moved forward]
    closed_won: [X deals, $Y]
    closed_lost: [X deals, $Y — reasons]
    slipped: [X deals pushed from this month]
    
  deals_to_review:  # Top 10 by size
    - company: "[Name]"
      value: "$[X]"
      stage: "[Stage]"
      age_in_stage: "[X days]"
      next_step: "[Action]"
      risk: "[red/yellow/green]"
      risk_reason: "[Why]"
      
  actions:
    - "[Deal]: [Specific action to take this week]"
    
  pipeline_health:
    coverage_ratio: "[X]x"  # Pipeline / Quota — target 3-4x
    avg_deal_size: "$[X]"
    avg_sales_cycle: "[X days]"
    win_rate: "[X%]"
    stage_conversion:
      discovery_to_eval: "[X%]"
      eval_to_proposal: "[X%]"
      proposal_to_closed: "[X%]"
```

### Forecast Categories

| Category | Definition | Rules |
|----------|-----------|-------|
| **Commit** | WILL close this period | Verbal yes, contract in legal, no blockers |
| **Best Case** | High probability this period | Champion pushing, decision process active, some risk |
| **Pipeline** | Could close this period, needs work | In evaluation, not yet at proposal stage |
| **Upside** | Unlikely this period but possible | Early stage, right ICP, uncertain timeline |

**Forecast Accuracy Rule:** Your commit number should be within 10% of actual. If it's consistently off, your qualification is broken.

---

## Phase 8: Deal Acceleration Tactics

### When Deals Stall — Diagnostic Checklist

```
Deal is stalled. Ask yourself:

1. [ ] Do I have a champion? (If no → find one or walk away)
2. [ ] Have I talked to the economic buyer? (If no → get access)
3. [ ] Is there a compelling event / deadline? (If no → create urgency)
4. [ ] Do they understand the cost of doing nothing? (If no → quantify it)
5. [ ] Are there unresolved objections? (If yes → LAER them)
6. [ ] Is there a competitor blocking? (If yes → differentiate or reframe)
7. [ ] Is my champion still engaged? (If no → re-engage with new value)
8. [ ] Have I multi-threaded? (If no → engage other stakeholders)
```

### Multi-Threading Strategy

**Rule:** Never have just one contact in a deal. If your champion leaves, gets sick, or goes on vacation — your deal dies.

**Minimum contacts by deal size:**
- <$25K ACV → 2 contacts (champion + economic buyer)
- $25K-$100K → 3-4 contacts (champion, economic buyer, technical evaluator, end user)
- $100K+ → 5+ contacts (add: procurement, legal, executive sponsor)

### Urgency Creation (Ethical)

| Technique | How | When to Use |
|-----------|-----|-------------|
| **Cost of delay** | "Every month this isn't solved costs you $[X]. That's $[3X] by Q[next]." | When they have no timeline |
| **Capacity constraint** | "We're onboarding 3 clients this quarter. After that, next slot is [date]." | When true (never lie) |
| **Price timeline** | "Current pricing is locked through [date]." | When price changes are planned |
| **Competitive risk** | "Your competitor [name] just signed with us." | When true and relevant |
| **Regulatory deadline** | "[Regulation] takes effect [date]. You need [X weeks] to implement." | When compliance is a factor |

---

## Phase 9: Post-Sale & Expansion

### Handoff to Customer Success

```yaml
deal_handoff:
  company: "[Name]"
  closed_date: "[Date]"
  contract_value: "$[X] / [term]"
  
  key_contacts:
    - name: "[Champion]"
      role: "[Title]"
      communication_preference: "[email/slack/phone]"
      personality: "[detail-oriented/big picture/hands-on]"
      
    - name: "[Executive Sponsor]"
      role: "[Title]"
      engagement_level: "[high/medium/low]"
      success_metrics: "[What they told you success looks like]"
      
  context:
    pain_points_solved: "[List from discovery]"
    promised_outcomes: "[Specific commitments made during sales]"
    known_risks: "[Anything that could cause churn]"
    expansion_opportunity: "[What else they could buy]"
    competitor_considered: "[Who else they evaluated and why they chose you]"
    
  implementation:
    priority_use_cases: "[What to set up first]"
    technical_requirements: "[Integrations, SSO, data migration]"
    timeline_expectations: "[What you committed to]"
    
  DO_NOT:
    - "[Any sensitive topics to avoid]"
    - "[Things that were contentious during sales]"
```

### Expansion Revenue Playbook

**When to upsell (signals):**
- Usage hits >80% of their current tier/limit
- They ask about features in higher tiers
- New team/department asks to join
- They hit a milestone (growing headcount, new market)
- Renewal is 90 days away (bundle expansion with renewal)

**Expansion conversation:**
```
"I noticed [specific usage signal]. That usually means [outcome they care about] 
is going well. 

Other companies at your stage typically [expand to X / add Y] to [benefit].
Would it make sense to explore that?"
```

**Never upsell:**
- When they have unresolved support issues
- During the first 60 days
- When they're at risk of churning
- Without data showing they'll get value from the expansion

---

## Phase 10: Metrics & Self-Improvement

### Activity Metrics (Leading Indicators)

| Metric | Target | Why It Matters |
|--------|--------|---------------|
| Outbound emails/day | 30-50 | Pipeline generation |
| Calls/day | 15-25 | Pipeline generation |
| Meetings booked/week | 8-12 | Pipeline conversion |
| Discovery calls/week | 5-8 | Qualified pipeline |
| Demos/week | 3-5 | Active evaluation |
| Proposals sent/week | 2-3 | Close to money |

### Outcome Metrics (Lagging Indicators)

| Metric | Formula | Healthy Range |
|--------|---------|---------------|
| Win rate | Won / (Won + Lost) | 20-35% |
| Avg deal size | Total revenue / Deals closed | Trending up |
| Sales cycle | Avg days from first touch to close | Trending down |
| Pipeline coverage | Open pipeline / Quota | 3-4x |
| Activity-to-meeting ratio | Meetings / (Emails + Calls) | >5% |
| Meeting-to-opportunity ratio | Opportunities / Meetings | >50% |
| Forecast accuracy | Actual / Committed | >90% |

### Win/Loss Analysis Template

```yaml
deal_analysis:
  company: "[Name]"
  outcome: "[Won/Lost]"
  value: "$[X]"
  cycle_length: "[X days]"
  
  won_because:  # or lost_because
    - "[Primary reason]"
    - "[Secondary reason]"
    
  competitor: "[Who they went with / considered]"
  
  what_worked:
    - "[Specific thing that moved the deal forward]"
    
  what_didnt:
    - "[Specific mistake or gap]"
    
  lesson:
    - "[What to do differently next time]"
    
  process_score:  # Self-assessment
    prospecting: [1-5]
    discovery: [1-5]
    demo: [1-5]
    objection_handling: [1-5]
    closing: [1-5]
    relationship: [1-5]
```

### Monthly Self-Review Questions

1. What's my win rate trend? (Improving, flat, declining)
2. Where do deals die most? (Which stage has the biggest drop-off)
3. Am I talking to the right people? (Economic buyer access rate)
4. Are my deals getting bigger or smaller?
5. What objection am I weakest at handling?
6. Which outreach channel converts best for me?
7. Am I spending time on the right deals? (80/20 — are 80% of results from 20% of deals?)
8. What did I learn from my last 3 losses?

---

## Natural Language Commands

| Command | What It Does |
|---------|-------------|
| "Build my ICP" | Walk through ICP definition template |
| "Write outreach for [company]" | Generate personalized multi-channel sequence |
| "Prep me for discovery with [company]" | Build discovery question set based on what you know |
| "Qualify this deal" | Run MEDDPICC assessment with scoring |
| "Help me handle [objection]" | Pull relevant playbook + practice response |
| "Review my pipeline" | Generate weekly pipeline review |
| "Why am I losing deals?" | Run win/loss analysis on recent losses |
| "Forecast this quarter" | Categorize deals into commit/best case/pipeline/upside |
| "Prep a proposal for [company]" | Generate proposal based on discovery notes |
| "Write a follow-up after [meeting type]" | Generate appropriate follow-up email |
| "Coach me on [call recording/notes]" | Analyze a sales conversation and give feedback |
| "How do I close [company]?" | Assess deal state and recommend closing strategy |

---

## 中文说明

# B2B 销售手册 ⚡

**运行可复制、可扩展 B2B 销售业务的完整系统。**

这不是 CRM 的外壳，也不是模板合集。这是一套完整的销售方法论——从识别理想客户，到达成成交，再到扩展账户。

---

## 阶段 1：理想客户画像（ICP）与销售辖区

### ICP 定义模板

```yaml
icp:
  company:
    industry: [SaaS, Fintech, Healthcare, etc.]
    size_employees: [50-500]
    size_revenue: [$5M-$50M ARR]
    geography: [US, UK, DACH, etc.]
    tech_stack: [signals they use tools you integrate with]
    growth_stage: [Series A-C, post-PMF, scaling]
    
  pain_indicators:  # Observable signals, not assumptions
    - hiring_for: [roles that signal the pain you solve]
    - tech_adoption: [recently adopted X tool = need for Y]
    - org_changes: [new VP of X = budget for initiatives]
    - regulatory: [upcoming compliance deadline]
    - public_statements: [earnings call mentions, press releases]
    
  buyer_personas:
    economic_buyer:  # Signs the check
      title_patterns: [VP Sales, CRO, CEO]
      cares_about: [revenue growth, cost reduction, competitive advantage]
      speaks_in: [ROI, board metrics, market share]
      
    champion:  # Fights for you internally
      title_patterns: [Director, Head of, Senior Manager]
      cares_about: [team productivity, career advancement, solving daily pain]
      speaks_in: [workflow, efficiency, team capacity]
      
    technical_evaluator:  # Validates feasibility
      title_patterns: [Engineering Manager, Architect, IT Director]
      cares_about: [integration, security, maintenance burden]
      speaks_in: [APIs, uptime, migration effort]
      
    end_user:  # Uses it daily
      title_patterns: [Individual contributors]
      cares_about: [ease of use, time saved, fewer context switches]
      
  anti-signals:  # DO NOT pursue
    - company_size_under: 20  # too small, long sales cycle for low ACV
    - no_budget_indicator: [startup pre-revenue, recent layoffs >30%]
    - tech_mismatch: [on-prem only, legacy stack incompatible]
    - cultural: [committee-driven decisions with 6+ stakeholders at low ACV]
```

### 辖区规划

**账户分级：**

| 级别 | 标准 | 账户数 | 时间分配 | 触达频率 |
|------|----------|----------|-----------------|-----------------|
| **Tier 1** | 完美匹配 ICP + 活跃痛点信号 | 20-30 | 50% 时间 | 每周 2-3 次 |
| **Tier 2** | 良好匹配 ICP，尚无活跃信号 | 50-80 | 30% 时间 | 每周 1 次 |
| **Tier 3** | 部分匹配，值得持续关注 | 100-200 | 15% 时间 | 每月 2 次 |
| **Inbound** | 任何合格的入站线索 | 不定 | 5% 时间 | 1 小时内响应 |

**每月辖区复盘：**
1. 重新评分所有 Tier 1 账户——是否有需降级到 Tier 2 的？
2. 扫描 Tier 2 寻找新信号——是否有需升级到 Tier 1 的？
3. 从 Tier 3 移除沉寂账户（90 天无任何互动）
4. 从客户开发中加入新账户
5. 计算辖区覆盖率：（有活动的账户数 / 总数）——Tier 1 目标 >80%

---

## 阶段 2：客户开发与触达

### 多渠道序列框架

**原则：** 没有单一渠道有效。要叠加使用。

**标准 Tier 1 序列（14 天）：**

| 天 | 渠道 | 动作 | 目标 |
|-----|---------|--------|------|
| 1 | Email | 个性化冷邮件（见下方模板） | 打开 + 回复 |
| 1 | LinkedIn | 查看资料 + 发送连接请求（连接消息中不推销） | 让对方对你的名字有印象 |
| 3 | Email | 带价值的跟进（文章、洞察、数据） | 展示专业度 |
| 5 | LinkedIn | 评论对方近期帖子（真诚，不带销售味） | 建立熟悉感 |
| 7 | Phone | 冷电话（见下方脚本） | 实时对话 |
| 7 | Email | 语音留言跟进邮件 | 多触点强化 |
| 10 | LinkedIn | 发送消息提及你此前的邮件/通话尝试 | 切换渠道 |
| 12 | Email | 告别邮件（制造紧迫感） | 倒逼回复 |
| 14 | Phone | 最后一次尝试 | 末次触达 |

**序列规则：**
- 一旦对方回复（无论正面还是负面），立即停止序列
- 永远不要在同一天给同一人发送超过 1 封邮件
- 个性化必须引用某个**具体**内容（对方的公司、职位、近期新闻）
- 如果对方打开但 3 次都不回复 → 说明在看，切换到电话
- 如果整个序列结束后毫无互动 → 移至 Tier 3，90 天后再试

### 冷邮件模板

**模板 1：触发事件**
```
Subject: [Trigger event] → quick thought

[First name],

Saw [specific trigger — new hire, funding, product launch, earnings mention].

When [companies in their situation] hit this stage, [specific problem] usually becomes the bottleneck — [data point or example].

[One sentence on how you solve this, tied to the trigger.]

Worth a 15-min call to see if this applies to [company]?

[Your name]
```

**模板 2：同行引用**
```
Subject: How [similar company] solved [problem]

[First name],

[Similar company in their industry] was dealing with [specific problem] — [quantify: X hours/week, $Y lost, Z% error rate].

They [brief result: cut X by 40%, saved $Y/month, shipped Z days faster].

Happy to share what they did differently — no pitch, just the playbook.

15 min this week?

[Your name]
```

**模板 3：告别邮件**
```
Subject: Closing the loop

[First name],

I've reached out a few times about [problem/topic] — I'll assume the timing isn't right.

If [problem] becomes a priority later, I'm here. 

Deleting your reminder from my CRM now.

[Your name]
```

**告别邮件为何有效：** 30-40% 的回复率。人们会对损失厌恶做出反应。"删除你的提醒"会引发失去联系的担忧。

### 冷电话脚本

**开场（前 10 秒决定一切）：**
```
"Hi [Name], this is [You] from [Company]. 
Did I catch you at an okay time?"

[If yes:]
"I'll be brief. I noticed [trigger/signal] and wanted to ask —
are you currently dealing with [specific problem]?"

[If they confirm the problem:]
"Got it. What's that costing you right now — in time, money, or headaches?"

[Let them talk. Take notes. Ask follow-up questions.]

"That's exactly what we help with. [One sentence proof point.]
Would it make sense to set up 20 minutes this week to dig into this properly?"
```

**常见冷电话回应 + 反驳：**

| 对方说 | 你说 |
|----------|---------|
| "Not interested" | "Totally fair — can I ask, is it because [problem] isn't a priority, or you've already solved it?" |
| "Send me an email" | "Happy to — what specifically would be most useful to include? That way I don't waste your time." |
| "We already have a solution" | "Good — how's it working? Most companies I talk to have something in place but still have gaps in [specific area]." |
| "Bad timing" | "When would be better? I can put a reminder in for [suggested date]." |
| "How did you get my number?" | "LinkedIn / your website. I know cold calls aren't fun — I'll keep it under 2 minutes." |

---

## 阶段 3：需求探索——最重要的会议

### MEDDPICC 筛选框架

为每个要素打 1-3 分（1=未知，2=部分已知，3=完全确认）：

```yaml
deal_qualification:
  metrics:  # Quantifiable impact they care about
    score: [1-3]
    detail: "[What numbers matter? Revenue increase, cost reduction, time saved?]"
    source: "[Who told you? Validated how?]"
    
  economic_buyer:  # Person with budget authority
    score: [1-3]
    name: "[Name and title]"
    access: "[Have you spoken to them directly?]"
    priority: "[Is this in their top 3 priorities?]"
    
  decision_criteria:  # How they'll evaluate options
    score: [1-3]
    technical: "[Integration, security, performance requirements]"
    business: "[ROI threshold, payback period, risk tolerance]"
    political: "[Internal politics, competing priorities]"
    
  decision_process:  # How they'll make the decision
    score: [1-3]
    steps: "[What happens between now and signed contract?]"
    timeline: "[When do they need to decide? Hard deadline?]"
    stakeholders: "[Who's involved? Who has veto power?]"
    
  paper_process:  # Legal/procurement steps
    score: [1-3]
    procurement: "[Standard terms or custom negotiation?]"
    legal_review: "[How long does legal take? Past precedent?]"
    security_review: "[Required? How long?]"
    
  identified_pain:  # The problem driving this
    score: [1-3]
    pain: "[What hurts? What breaks?]"
    impact: "[Cost of inaction — quantified]"
    urgency: "[Why now? What happens if they wait?]"
    
  champion:  # Your internal advocate
    score: [1-3]
    name: "[Who is it?]"
    motivation: "[Why do THEY personally care?]"
    power: "[Can they influence the economic buyer?]"
    coached: "[Have you prepped them for internal selling?]"
    
  competition:  # What you're up against
    score: [1-3]
    competitors: "[Named competitors in the evaluation]"
    status_quo: "[Doing nothing is always a competitor]"
    differentiation: "[Why you win against each]"
    
  total_score: "[X/24]"
  # 20-24 = Strong deal, forecast confidently
  # 15-19 = Gaps to fill, work the unknowns
  # 10-14 = At risk, needs significant work
  # <10 = Unqualified, don't invest time
```

### 按类别划分的探索问题

**情境（了解现状）：**
1. 带我走一遍 [process] 今天是如何从头到尾运作的。
2. 涉及哪些工具/系统？
3. 有多少人接触这个流程？
4. 这种状况持续多久了？

**问题（揭示痛点）：**
5. 它在哪里出问题？
6. 出故障时影响是什么？（要一个**数字**）
7. 这种情况多久发生一次？
8. 你们尝试过怎样修复？
9. 为什么那没奏效？

**牵连（放大痛点）：**
10. 如果接下来 6 个月内这个问题得不到解决，会发生什么？
11. 这会如何影响 [their boss / their team / the company]？
12. 什么都不做的代价是多少？（迫使他们量化）
13. 还有哪些举措依赖于解决这个问题？

**需求—回报（让对方自己来推销解决方案）：**
14. 如果你能挥动魔法棒，这会是什么样子？
15. 如果 [pain] 消失了，对你的团队意味着什么？
16. 如果你能获得 [specific metric improvement]，那会释放什么价值？
17. [their boss] 对这些结果会作何反应？

**流程（梳理采购旅程）：**
18. 除了你，还有谁需要对这件事发表意见？
19. 你们以前购买这类软件时是怎样的流程？
20. 是否已分配预算，还是需要审批？
21. 让它跑起来的理想时间线是什么？
22. 什么会导致这笔交易黄掉？

### 探索通话结构（30 分钟）

| 环节 | 时间 | 你要做什么 |
|---------|------|-------------|
| 开场 | 2 分钟 | 确认议程、设定预期、获得提问许可 |
| 背景 | 5 分钟 | 提情境类问题——了解对方的世界 |
| 痛点 | 10 分钟 | 提问题 + 牵连类问题——就 1-2 个痛点**深挖** |
| 愿景 | 5 分钟 | 提需求—回报类问题——描绘未来状态 |
| 流程 | 5 分钟 | 梳理决策流程、时间线、干系人 |
| 下一步 | 3 分钟 | 商定带日期的**具体**下一步动作 |

**黄金法则：** 你说话的时间 <30%。如果你说得更多，那就是在推销，而非探索。

---

## 阶段 4：演示与展示

### 问题—方案—佐证框架

永远不要演示功能。演示成果。

**结构：**
1. **映照他们的痛点**（2 分钟）——"你告诉我 [specific pain from discovery]。这给你带来的代价是：[quantified impact]。"
2. **展示解决方案**（15 分钟）——围绕他们的**用例**演示，而非泛泛巡览。使用**他们的**数据、**他们的**术语、**他们的**工作流。
3. **证明它有效**（5 分钟）——类似公司的案例研究。前后对比数字。"X 公司有同样的问题。看看后来发生了什么。"
4. **应对风险**（3 分钟）——主动揭示他们尚未提出的首要顾虑。"处于你们这一阶段的多数公司会担心 [X]。这是我们的处理方式。"
5. **下一步**（2 分钟）——结束前务必确定一项承诺好的下一步动作。

### 演示反面模式

| ❌ 不要 | ✅ 改为 |
|----------|---------------|
| 展示每一个功能 | 只展示与他们痛点匹配的内容 |
| 以"我来共享屏幕"开场 | 以"我来回顾一下你告诉我的内容"开场 |
| 说"我们还能做……" | 说"你提到了 [pain]——它正是这样运作的" |
| 一次性向整个委员会演示 | 先向支持者演示，再做联合会议 |
| 让演示拖得太长 | 提前 5 分钟结束——稀缺性传递自信 |
| 事后发送录屏 | 发送一页纸总结，附他们的专属 ROI |

### 共同行动计划（MAP）

演示后，与潜在客户创建一份共享文档：

```yaml
mutual_action_plan:
  deal: "[Company Name] + [Your Company]"
  target_go_live: "[Date]"
  
  steps:
    - step: "Technical deep-dive with engineering team"
      owner: "[Prospect technical contact]"
      date: "[Date]"
      status: pending
      
    - step: "Security review / questionnaire"
      owner: "[You — send completed questionnaire]"
      date: "[Date]"
      status: pending
      
    - step: "Business case presentation to [Economic Buyer]"
      owner: "[Champion + You]"
      date: "[Date]"
      status: pending
      
    - step: "Proposal / pricing review"
      owner: "[You]"
      date: "[Date]"
      status: pending
      
    - step: "Legal / contract review"
      owner: "[Prospect legal]"
      date: "[Date]"
      status: pending
      
    - step: "Signature"
      owner: "[Economic Buyer]"
      date: "[Date]"
      status: pending
      
    - step: "Kickoff call"
      owner: "[Your CS team]"
      date: "[Date]"
      status: pending
```

**MAP 为何有效：** 共担责任。时间线可见。支持者可借助它推动内部进度。当事情停滞时，你可以引用具体日期。

---

## 阶段 5：异议处理

### LAER 框架

每一个异议都遵循这一模式：

1. **倾听（Listen）**——让对方说完。不要打断。点头。
2. **认同（Acknowledge）**——"这是个合理的顾虑" / "我明白你的意思"（不要说"我理解，但是……"）
3. **探究（Explore）**——"帮我理解一下——具体是 [X]，还是更多关于 [Y]？"（诊断**真正的**异议）
4. **回应（Respond）**——回应真正的顾虑，而非表面的那个。

### 异议处理手册

**价格异议：**

| 异议 | 真实含义 | 回应 |
|-----------|-------------|----------|
| "Too expensive" | 他们还没看到价值 | "Compared to what? Help me understand what you're measuring against." 然后重新锚定到无所作为的代价。 |
| "Can you do a discount?" | 在试探你的自信 | "Our pricing reflects the value we deliver. [Company X] saw [Y result] — the ROI was [Z]x. What specifically feels misaligned?" |
| "We don't have budget" | 不是优先项 或 找错了买家 | "Is this a timing issue, or is [problem] not a priority this quarter?" 若是优先项："When budgets reset, can we plan for that?" |
| "Competitor is cheaper" | 拿你当筹码 或 真的对价格敏感 | "They may be. The question is what [missing capability] costs you over 12 months. Would you like me to map that out?" |

**时机异议：**

| 异议 | 真实含义 | 回应 |
|-----------|-------------|----------|
| "Not now, maybe next quarter" | 没有紧迫感 | "What changes next quarter? If [problem] costs you [X/month], that's [3X] by next quarter. What would it take to move this up?" |
| "We're in the middle of [other project]" | 真的很忙 或 烟幕弹 | "Totally get it. When does [project] wrap? Let's lock in a date now so it doesn't slip." |
| "We need to think about it" | 有未说出口的顾虑 | "Of course. What specifically do you need to think through? I might be able to address it now." |

**权限异议：**

| 异议 | 真实含义 | 回应 |
|-----------|-------------|----------|
| "I need to run this by my boss" | 你没在和决策者对话 | "Absolutely. What's their biggest concern likely to be? Let's prep for that together." 然后："Would it help if I joined that conversation?" |
| "Our committee decides" | 多干系人交易 | "Who's on the committee? What does each person care about most? Let's make sure the proposal speaks to all of them." |

**现状异议：**

| 异议 | 真实含义 | 回应 |
|-----------|-------------|----------|
| "We're fine with what we have" | 对变化的恐惧 > 改进的渴望 | "How long have you had it? What's changed in your business since then? Most companies I talk to outgrow [current solution] when they hit [their growth stage]." |
| "We built our own" | 对自研方案的自豪 | "That's impressive. What's the maintenance cost? Most teams I talk to find their engineers are spending [X%] of time maintaining instead of building product." |

### "负向反转"技巧

当异议接连不断时，反转剧本：

> "It sounds like this might not be the right fit. Should we just call it?"

这能起到两个作用：
1. 卸下压力——他们停止防御
2. 迫使他们要么同意（你省下了时间），要么**自己**说服自己为什么这其实**合适**

---

## 阶段 6：成交与谈判

### 成交信号（何时该问）

**言语信号：**
- "What would implementation look like?"
- "How does pricing work?"
- "Can we do a pilot?"
- "What's the contract length?"
- "When could we start?"

**行为信号：**
- 他们把你引荐给更多干系人
- 他们索要客户推荐
- 他们分享内部文档/需求
- 响应速度变快
- 他们开始用"我们"和"什么时候"，而非"如果"

### 成交技巧

**1. 总结式成交**
```
"So to recap — [problem] is costing you [X/month], you need a solution 
by [date] for [reason], and [your product] addresses [their top 3 criteria]. 
Shall I send the agreement?"
```

**2. 下一步式成交**
```
"Based on everything we've discussed, the next step would be 
[specific action — contract review, pilot setup, intro to CS]. 
Should I kick that off?"
```

**3. 假定式成交**
```
"Great — I'll have the proposal over by end of day. 
Would you prefer monthly or annual billing?"
```

**4. 小狗试养式成交（针对犹豫的买家）**
```
"Tell you what — let's do a 14-day pilot with [specific use case]. 
You'll see [expected result] in the first week. 
If it doesn't deliver, no hard feelings. Fair?"
```

### 谈判规则

1. **永远不要自己跟自己谈判。** 如果他们要折扣，问他们愿意拿什么交换（更长期限、案例研究、引荐、更快签约）。
2. **要交换，不要让步。** 每一次让步都必须换回点什么。
3. **高位锚定。** 从你的全价开始。第一个数字设定了区间。
4. **沉默即力量。** 报价之后，**停止说话**。让对方回应。
5. **明确你的底线。** 任何谈判前，设定你的下限。低于此 = 不成交。
6. **打包价值，而非打折价格。** 多送一个月、加培训、加高级支持——不要砍标价。
7. **制造截止期限。** "This pricing is valid through [date]" 或 "I have 2 onboarding slots left this quarter."

### 折扣决策树

```
Prospect asks for discount
├── Do they have budget? 
│   ├── YES → Don't discount. Anchor to value.
│   └── NO → Is the deal strategic (logo, case study, expansion potential)?
│       ├── YES → Offer trade: discount for [annual commit / case study / referral]
│       └── NO → Walk away or defer to next quarter
├── Is this a competitive situation?
│   ├── YES → Don't discount on price. Win on value + risk reduction.
│   └── NO → They're testing. Hold firm. "Our pricing reflects..."
└── Final rule: NEVER discount more than 20% on any deal. 
    Below that, you're training them to negotiate hard every renewal.
```

---

## 阶段 7：销售漏斗管理

### 漏斗阶段与退出标准

| 阶段 | 定义 | 退出标准 | 概率 |
|-------|-----------|---------------|-------------|
| **Prospecting** | 初次触达，尚无会议 | 已约定会议 | 5% |
| **Discovery** | 已召开首次会议 | 痛点确认，ICP 匹配已验证 | 15% |
| **Evaluation** | 积极评估中，已完成演示 | 已识别支持者，已知决策标准 | 30% |
| **Proposal** | 已发送提案/报价 | 预算已确认，决策流程已梳理 | 50% |
| **Negotiation** | 正在讨论条款 | 口头承诺，法务/采购已启动 | 75% |
| **Closed Won** | 合同已签署 | ✅ 营收确认 | 100% |
| **Closed Lost** | 交易丢失 | 原因已记录，后续步骤已注明 | 0% |

**阶段卫生规则：**
- 任何交易在某阶段停留不得超过该阶段平均时长的 2 倍
- 每笔交易都必须有一个带日期的下一步
- 如果某交易 14 天无任何活动 → 标记复盘
- 依据**买家**动作更新阶段，而非你的动作（你发出提案 ≠ Proposal 阶段；他们**审阅**它才算）

### 每周漏斗复盘模板

```yaml
pipeline_review:
  date: "[YYYY-MM-DD]"
  
  summary:
    total_pipeline: "$[X]"
    weighted_pipeline: "$[X]"
    new_this_week: [X deals, $Y]
    advanced_this_week: [X deals moved forward]
    closed_won: [X deals, $Y]
    closed_lost: [X deals, $Y — reasons]
    slipped: [X deals pushed from this month]
    
  deals_to_review:  # Top 10 by size
    - company: "[Name]"
      value: "$[X]"
      stage: "[Stage]"
      age_in_stage: "[X days]"
      next_step: "[Action]"
      risk: "[red/yellow/green]"
      risk_reason: "[Why]"
      
  actions:
    - "[Deal]: [Specific action to take this week]"
    
  pipeline_health:
    coverage_ratio: "[X]x"  # Pipeline / Quota — target 3-4x
    avg_deal_size: "$[X]"
    avg_sales_cycle: "[X days]"
    win_rate: "[X%]"
    stage_conversion:
      discovery_to_eval: "[X%]"
      eval_to_proposal: "[X%]"
      proposal_to_closed: "[X%]"
```

### 预测分类

| 分类 | 定义 | 规则 |
|----------|-----------|-------|
| **Commit** | 本期**将会**成交 | 口头同意，合同在法务，无阻碍 |
| **Best Case** | 本期高概率 | 支持者在推进，决策流程活跃，存在一些风险 |
| **Pipeline** | 本期可能成交，需努力 | 评估中，尚未到提案阶段 |
| **Upside** | 本期不太可能但有可能 | 早期阶段，ICP 匹配，时间线不确定 |

**预测准确性规则：** 你的 commit 数字应与实际值相差不超过 10%。如果持续偏离，说明你的筛选环节坏了。

---

## 阶段 8：商机加速战术

### 当交易停滞时——诊断检查清单

```
Deal is stalled. Ask yourself:

1. [ ] Do I have a champion? (If no → find one or walk away)
2. [ ] Have I talked to the economic buyer? (If no → get access)
3. [ ] Is there a compelling event / deadline? (If no → create urgency)
4. [ ] Do they understand the cost of doing nothing? (If no → quantify it)
5. [ ] Are there unresolved objections? (If yes → LAER them)
6. [ ] Is there a competitor blocking? (If yes → differentiate or reframe)
7. [ ] Is my champion still engaged? (If no → re-engage with new value)
8. [ ] Have I multi-threaded? (If no → engage other stakeholders)
```

### 多线程策略

**规则：** 一笔交易里绝不能只有一个联系人。如果你的支持者离职、生病或休假——你的交易就死了。

**按交易规模划分的最少联系人数：**
- <$25K ACV → 2 个联系人（支持者 + 经济买家）
- $25K-$100K → 3-4 个联系人（支持者、经济买家、技术评估者、终端用户）
- $100K+ → 5+ 个联系人（增加：采购、法务、高管发起人）

### 紧迫感营造（合乎道德）

| 技巧 | 怎么做 | 何时使用 |
|-----------|-----|-------------|
| **延迟成本** | "Every month this isn't solved costs you $[X]. That's $[3X] by Q[next]." | 当他们没有时间线时 |
| **产能约束** | "We're onboarding 3 clients this quarter. After that, next slot is [date]." | 当属实时（绝不撒谎） |
| **价格时间线** | "Current pricing is locked through [date]." | 当已计划涨价时 |
| **竞争风险** | "Your competitor [name] just signed with us." | 当属实且相关时 |
| **监管截止期** | "[Regulation] takes effect [date]. You need [X weeks] to implement." | 当合规是一项因素时 |

---

## 阶段 9：售后与扩展

### 移交给客户成功团队

```yaml
deal_handoff:
  company: "[Name]"
  closed_date: "[Date]"
  contract_value: "$[X] / [term]"
  
  key_contacts:
    - name: "[Champion]"
      role: "[Title]"
      communication_preference: "[email/slack/phone]"
      personality: "[detail-oriented/big picture/hands-on]"
      
    - name: "[Executive Sponsor]"
      role: "[Title]"
      engagement_level: "[high/medium/low]"
      success_metrics: "[What they told you success looks like]"
      
  context:
    pain_points_solved: "[List from discovery]"
    promised_outcomes: "[Specific commitments made during sales]"
    known_risks: "[Anything that could cause churn]"
    expansion_opportunity: "[What else they could buy]"
    competitor_considered: "[Who else they evaluated and why they chose you]"
    
  implementation:
    priority_use_cases: "[What to set up first]"
    technical_requirements: "[Integrations, SSO, data migration]"
    timeline_expectations: "[What you committed to]"
    
  DO_NOT:
    - "[Any sensitive topics to avoid]"
    - "[Things that were contentious during sales]"
```

### 扩展营收手册

**何时追加销售（信号）：**
- 用量达到当前层级/上限的 >80%
- 他们询问更高层级的功能
- 新的团队/部门要求加入
- 他们达到了某个里程碑（人数增长、进入新市场）
- 续约还有 90 天（将扩展与续约打包）

**扩展对话：**
```
"I noticed [specific usage signal]. That usually means [outcome they care about] 
is going well. 

Other companies at your stage typically [expand to X / add Y] to [benefit].
Would it make sense to explore that?"
```

**绝不追加销售：**
- 当他们有未解决的支持问题时
- 在前 60 天内
- 当他们有流失风险时
- 在没有数据证明扩展能带来价值时

---

## 阶段 10：指标与自我提升

### 活动指标（先行指标）

| 指标 | 目标 | 为何重要 |
|--------|--------|---------------|
| 每日外发邮件 | 30-50 | 漏斗生成 |
| 每日通话 | 15-25 | 漏斗生成 |
| 每周约定会议 | 8-12 | 漏斗转化 |
| 每周探索通话 | 5-8 | 合格漏斗 |
| 每周演示 | 3-5 | 积极评估 |
| 每周发出提案 | 2-3 | 接近收款 |

### 结果指标（滞后指标）

| 指标 | 公式 | 健康区间 |
|--------|---------|---------------|
| 赢单率 | Won / (Won + Lost) | 20-35% |
| 平均交易额 | Total revenue / Deals closed | 趋势向上 |
| 销售周期 | 从首次触达到成交的平均天数 | 趋势向下 |
| 漏斗覆盖率 | Open pipeline / Quota | 3-4x |
| 活动—会议比 | Meetings / (Emails + Calls) | >5% |
| 会议—商机比 | Opportunities / Meetings | >50% |
| 预测准确性 | Actual / Committed | >90% |

### 赢单/失单分析模板

```yaml
deal_analysis:
  company: "[Name]"
  outcome: "[Won/Lost]"
  value: "$[X]"
  cycle_length: "[X days]"
  
  won_because:  # or lost_because
    - "[Primary reason]"
    - "[Secondary reason]"
    
  competitor: "[Who they went with / considered]"
  
  what_worked:
    - "[Specific thing that moved the deal forward]"
    
  what_didnt:
    - "[Specific mistake or gap]"
    
  lesson:
    - "[What to do differently next time]"
    
  process_score:  # Self-assessment
    prospecting: [1-5]
    discovery: [1-5]
    demo: [1-5]
    objection_handling: [1-5]
    closing: [1-5]
    relationship: [1-5]
```

### 每月自我复盘问题

1. 我的赢单率趋势如何？（上升、持平、下降）
2. 交易最常死在哪里？（哪个阶段流失最大）
3. 我是否在和对的人对话？（经济买家触达率）
4. 我的交易在变大还是变小？
5. 我最不擅长处理哪种异议？
6. 哪个触达渠道对我转化最好？
7. 我是否把时间花在了对的交易上？（80/20——是否 80% 的结果来自 20% 的交易？）
8. 我从最近 3 次失单中学到了什么？

---

## 自然语言命令

| 命令 | 它做什么 |
|---------|-------------|
| "Build my ICP" | 走一遍 ICP 定义模板 |
| "Write outreach for [company]" | 生成个性化多渠道序列 |
| "Prep me for discovery with [company]" | 基于你已知的信息构建探索问题集 |
| "Qualify this deal" | 带评分运行 MEDDPICC 评估 |
| "Help me handle [objection]" | 调取相关手册 + 演练应答 |
| "Review my pipeline" | 生成每周漏斗复盘 |
| "Why am I losing deals?" | 对近期失单运行赢单/失单分析 |
| "Forecast this quarter" | 将交易归入 commit/best case/pipeline/upside |
| "Prep a proposal for [company]" | 基于探索笔记生成提案 |
| "Write a follow-up after [meeting type]" | 生成合适的跟进邮件 |
| "Coach me on [call recording/notes]" | 分析一段销售对话并给出反馈 |
| "How do I close [company]?" | 评估交易状态并推荐成交策略 |
