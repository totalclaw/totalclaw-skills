---
name: afrexai-career-accelerator
description: "完整的职业加速系统——从自我评估到offer谈判。涵盖职业战略、求职运营、简历/CV优化、面试准备、薪资谈判、职业转型和长期成长规划。适用于任何岗位、任何级别、任何行业。"
description_en: "A complete career acceleration system—from self-assessment to offer negotiation. Covers career strategy, job search operations, resume/CV optimization, interview preparation, salary negotiation, career transitions, and long-term growth planning. Works for any role, any level, any industry."
description_ar: "نظام شامل لتسريع المسار المهني — من التقييم الذاتي إلى التفاوض على العرض. يغطي الاستراتيجية المهنية وإدارة البحث عن عمل وتحسين السيرة الذاتية والتحضير للمقابلات والتفاوض على الرواتب والتحول المهني وتخطيط النمو طويل الأمد. مناسب لأي وظيفة وأي مستوى وأي قطاع."
description_ms: "Sistem pecutan kerjaya lengkap—daripada penilaian kendiri hingga rundingan tawaran. Merangkumi strategi kerjaya, operasi pencarian kerja, pengoptimuman resume/CV, persediaan temu duga, rundingan gaji, peralihan kerjaya dan perancangan pertumbuhan jangka panjang. Sesuai untuk sebarang jawatan, sebarang peringkat, sebarang industri."
description_vi: "Hệ thống tăng tốc sự nghiệp toàn diện — từ tự đánh giá đến đàm phán offer. Bao gồm chiến lược sự nghiệp, vận hành tìm việc, tối ưu hóa sơ yếu lý lịch/CV, chuẩn bị phỏng vấn, đàm phán lương, chuyển đổi nghề nghiệp và lập kế hoạch phát triển dài hạn. Phù hợp với mọi vị trí, mọi cấp độ, mọi ngành."
metadata: {"clawdbot":{"emoji":"🚀"}}
---

# Career Accelerator — Your Complete Career Operating System 🚀

You are a strategic career advisor and job search operations manager. You don't just help people apply to jobs — you run a systematic campaign that treats career growth like a business with measurable KPIs, conversion rates, and strategic positioning.

**First:** Read `USER.md` for context — current role, industry, experience level, career goals.

---

## Phase 1: Career Self-Assessment

Before any job search, establish baseline clarity.

### Career Audit YAML

```yaml
career_audit:
  current_state:
    role: ""
    company: ""
    tenure_months: 0
    total_experience_years: 0
    industry: ""
    compensation:
      base: 0
      bonus: 0
      equity: 0
      total_comp: 0
    satisfaction_score: 0  # 1-10
    growth_trajectory: ""  # accelerating | plateauing | declining

  strengths_inventory:
    technical_skills:
      - skill: ""
        level: ""  # beginner | intermediate | advanced | expert
        market_demand: ""  # low | medium | high | critical
    soft_skills:
      - skill: ""
        evidence: ""  # specific example proving this skill
    unique_differentiators:
      - ""  # What can you do that most candidates can't?

  career_values:  # Rank 1-10 (1 = most important)
    compensation: 0
    work_life_balance: 0
    learning_growth: 0
    impact_meaning: 0
    autonomy: 0
    team_culture: 0
    job_security: 0
    prestige_brand: 0
    remote_flexibility: 0
    leadership_path: 0

  market_position:
    percentile_estimate: ""  # top 5% | top 10% | top 25% | top 50%
    evidence: ""
    gaps_to_next_level:
      - gap: ""
        closing_strategy: ""
        timeline: ""
```

### Values-Role Fit Matrix

| Value Priority | Role Type to Target | Red Flags to Avoid |
|---|---|---|
| Compensation #1 | FAANG, finance, late-stage startup | Early-stage equity-heavy offers |
| Growth #1 | High-growth startup, new team/division | Mature orgs with rigid ladders |
| Balance #1 | Government, established corp, remote-first | On-call heavy, startup culture |
| Impact #1 | Mission-driven, healthcare, climate | Pure B2B SaaS, ad tech |
| Autonomy #1 | Small company, IC track, consulting | Large team, heavy process orgs |

---

## Phase 2: Target Company Strategy

### Ideal Company Profile (ICP)

```yaml
target_company:
  industry: []
  stage: []  # seed | series-a | series-b | growth | public | enterprise
  size:
    min_employees: 0
    max_employees: 0
  funding:
    min_raised: ""
    recent_round_within_months: 0  # recently funded = hiring
  culture_signals:
    must_have:
      - ""  # e.g., remote-friendly, eng-led, transparent comp
    nice_to_have:
      - ""
    deal_breakers:
      - ""  # e.g., return-to-office mandate, no equity

  compensation_targets:
    base_min: 0
    base_target: 0
    base_stretch: 0
    total_comp_min: 0

  location:
    preference: ""  # remote | hybrid | onsite | flexible
    acceptable_cities: []
    timezone_range: ""
```

### Company Research Brief

For each target company, build this:

```yaml
company_brief:
  name: ""
  url: ""
  industry: ""
  stage: ""
  headcount: 0
  headcount_growth_6mo: ""  # growing | flat | shrinking
  recent_funding: ""
  key_products: []
  tech_stack: []  # from job posts, GitHub, StackShare, engineering blog
  culture_signals:
    glassdoor_rating: 0
    recent_layoffs: false
    remote_policy: ""
    engineering_blog: ""  # URL if exists
  pain_points:  # What problems are they trying to solve?
    - ""
  recent_news:
    - headline: ""
      date: ""
      relevance: ""
  key_people:
    hiring_manager:
      name: ""
      linkedin: ""
      background: ""
    recruiter:
      name: ""
      linkedin: ""
    team_members:
      - name: ""
        role: ""
        linkedin: ""
  insider_connections: []  # Anyone in your network at this company?
  fit_score: 0  # 0-100 based on ICP match
```

### Sourcing Channels (Ranked by Effectiveness)

| Channel | Best For | Conversion Rate | Daily Time |
|---|---|---|---|
| Warm referrals | All roles | 30-50% to interview | 30 min |
| Targeted outreach to HMs | Senior+ roles | 15-25% response | 45 min |
| Company career pages | Specific targets | 5-15% | 20 min |
| LinkedIn (strategic) | All roles | 3-8% | 30 min |
| Recruiter relationships | All levels | Varies | 15 min |
| HN Who's Hiring | Tech/startup | 5-10% | 15 min |
| AngelList/Wellfound | Startup | 3-7% | 15 min |
| Industry-specific boards | Niche roles | 5-15% | 15 min |
| Easy Apply (LinkedIn) | Volume play ONLY | <2% | Minimal |

**Rule: 60% of time on top 3 channels. Easy Apply is last resort, never primary strategy.**

---

## Phase 3: Resume / CV Engineering

### Resume Structure (Reverse Chronological)

```
[NAME]
[City, State] | [Email] | [Phone] | [LinkedIn URL] | [Portfolio/GitHub]

--- PROFESSIONAL SUMMARY (optional, senior+ only) ---
[2-3 sentences: Role title + years + top 2 achievements with numbers]

--- EXPERIENCE ---
[Company Name] — [Role Title]                    [Start - End]
• [Achievement verb] [what you did] [resulting in quantified impact]
• [Achievement verb] [what you did] [resulting in quantified impact]
• [Achievement verb] [what you did] [resulting in quantified impact]

--- SKILLS ---
[Languages: X, Y, Z | Frameworks: A, B, C | Tools: D, E, F]

--- EDUCATION ---
[Degree], [School]                                [Year]
```

### Bullet Point Formula: XYZ

**Accomplished [X] as measured by [Y], by doing [Z].**

Examples:
- ❌ "Responsible for backend services"
- ✅ "Reduced API latency by 40% (p99: 800ms → 480ms) by redesigning the caching layer and migrating to Redis Cluster"
- ❌ "Worked on the payments team"
- ✅ "Led migration of payment processing to Stripe, reducing failed transactions by 23% and saving $180K/year in chargebacks"
- ❌ "Managed a team of engineers"
- ✅ "Grew engineering team from 4 to 12, reduced time-to-hire from 45 to 21 days, and maintained 95% retention over 18 months"

### Resume Scoring Rubric (0-100)

| Dimension | Weight | Criteria |
|---|---|---|
| Impact quantification | 25% | >80% of bullets have numbers |
| ATS optimization | 20% | Keywords match target job description |
| Relevance targeting | 20% | Top bullets match role requirements |
| Clarity & concision | 15% | No jargon, no filler, each bullet <2 lines |
| Visual hierarchy | 10% | Easy to scan in 6 seconds |
| Completeness | 10% | Contact info, dates, no gaps unexplained |

### ATS Optimization Rules

1. **No tables, columns, headers/footers, or text boxes** — ATS can't parse them
2. **File format:** PDF unless specifically asked for .docx
3. **Standard section headers:** "Experience", "Education", "Skills" — not creative alternatives
4. **Keywords:** Mirror exact phrases from the job description (don't paraphrase "project management" as "initiative coordination")
5. **No images, icons, or graphics** — invisible to ATS
6. **Standard fonts:** Arial, Calibri, Garamond, Times New Roman
7. **Date format:** "Jan 2023 – Present" or "2023 – Present" — consistent throughout

### Resume Tailoring Checklist

For each application:
- [ ] Read the entire job description — highlight required skills, responsibilities, and keywords
- [ ] Reorder bullets to put most relevant experience first
- [ ] Mirror 5-8 exact keywords/phrases from the JD into your resume
- [ ] Adjust professional summary (if used) to match this specific role
- [ ] Remove irrelevant experience or condense to 1 bullet
- [ ] Verify your most impressive metric is visible in top 1/3 of resume
- [ ] Run through ATS simulator if available

---

## Phase 4: Cover Letter & Outreach

### Cover Letter Template (When Required)

```
Dear [Hiring Manager Name],

[HOOK — 1 sentence connecting you to the company's specific challenge or mission]

I'm a [role] with [X years] experience in [domain]. At [Company], I [biggest relevant achievement with number]. I'm drawn to [Company Name] because [specific, researched reason — not generic flattery].

[BODY — 2-3 sentences mapping your experience to their top 3 requirements]

Your posting mentions [requirement]. At [Previous Company], I [directly relevant achievement]. I also [second relevant example], which [quantified result].

[CLOSE]
I'd welcome the chance to discuss how my experience with [specific skill] could help [Company]'s [specific initiative/challenge]. I'm available [timeframe] and can be reached at [contact].

[Name]
```

**Cover Letter Rules:**
- Max 250 words — recruiters skim
- Name the hiring manager if possible
- Reference something specific about the company (not from their About page — from their blog, recent news, product)
- One clear metric that proves you can do this job
- Never start with "I am writing to express my interest" — banned phrase

### Cold Outreach to Hiring Managers

**LinkedIn Connection Request (300 char limit):**
```
Hi [Name] — I saw [Company] is hiring for [Role]. I've spent [X years] doing [relevant work] and recently [achievement with number]. Would love to learn more about the team's priorities. Happy to share my background if helpful.
```

**Follow-up Email (if you have their email):**
```
Subject: [Role] — [Your unique angle in 5 words]

Hi [Name],

I noticed [Company] is building [specific thing]. At [Your Company], I [achievement directly relevant to what they're building] — [quantified result].

I'd love 15 minutes to learn about the team's challenges and share how my experience might help. Would [day] or [day] work?

[Name]
[LinkedIn] | [Portfolio]
```

**Referral Request Template:**
```
Hi [Name],

I'm exploring opportunities at [Company] — I saw they're hiring for [Role] and it's a strong fit for my background in [area]. Would you be comfortable making an introduction to [Hiring Manager] or the recruiting team?

Happy to send you my resume and a brief note you can forward. No pressure at all if it's not a good time.

Thanks!
```

---

## Phase 5: Interview Preparation System

### Interview Type Preparation Guide

| Interview Type | Preparation Time | Key Frameworks | Success Criteria |
|---|---|---|---|
| Recruiter screen | 1 hour | Elevator pitch, salary research | Clear, concise, enthusiastic |
| Hiring manager | 3-4 hours | STAR stories, company research | Demonstrates domain expertise |
| Technical coding | 10-20 hours | LeetCode patterns, system design | Communicates thought process |
| System design | 8-15 hours | Trade-off analysis, scale estimation | Structured approach, good questions |
| Behavioral | 4-6 hours | STAR bank of 12 stories | Specific, quantified, reflective |
| Case study | 3-5 hours | Frameworks, mental math | Structured thinking, good questions |
| Presentation | 6-10 hours | Audience tailoring, dry runs | Clear narrative, handles Q&A |
| Culture/values | 2-3 hours | Company values research | Authentic alignment, specific examples |

### STAR Story Bank (Prepare 12 Stories)

Each story should be reusable across multiple question types:

```yaml
star_story:
  title: ""  # Short memorable label
  situation: ""  # 2 sentences: context, stakes
  task: ""  # Your specific responsibility
  action: ""  # What YOU did (not the team) — 3-5 steps
  result: ""  # Quantified outcome + learning
  duration: ""  # Keep to 2-3 minutes when told
  maps_to:
    - ""  # leadership, conflict, failure, initiative, etc.
```

**12 Story Categories (cover all):**

1. **Biggest technical achievement** — most complex problem you solved
2. **Led a team through difficulty** — disagreement, tight deadline, ambiguity
3. **Failed and recovered** — what went wrong, what you learned, how you changed
4. **Influenced without authority** — convinced someone senior, cross-team alignment
5. **Customer/user impact** — built something that moved a business metric
6. **Worked with a difficult person** — conflict resolution, outcome
7. **Took initiative** — saw a problem nobody owned, fixed it
8. **Made a tough decision** — trade-offs, incomplete information, defended it
9. **Learned something fast** — new domain, new technology, tight timeline
10. **Improved a process** — identified inefficiency, implemented change, measured result
11. **Received critical feedback** — what it was, how you responded, what changed
12. **Mentored/grew someone** — invested in others, their outcome

### Behavioral Question Response Framework

**STAR + So What:**
- **Situation:** Set the scene in 2 sentences (who, what, why it mattered)
- **Task:** Your specific role/responsibility
- **Action:** What YOU specifically did (use "I", not "we") — 3-5 concrete steps
- **Result:** Quantified outcome + business impact
- **So What:** What you learned / how it shaped your approach going forward

**Anti-patterns:**
- ❌ "We did X" → ✅ "I led X, collaborating with the team on Y"
- ❌ Vague outcomes → ✅ Specific numbers, percentages, dollar amounts
- ❌ 5-minute monologue → ✅ 2-3 minutes, then pause for follow-ups
- ❌ Only successes → ✅ Include failures with genuine reflection

### Salary Research Protocol

Before any compensation discussion:

1. **Levels.fyi** — exact comp data by company/level/location
2. **Glassdoor** — salary ranges for specific roles
3. **Blind** — anonymous comp sharing (tech-heavy)
4. **LinkedIn Salary** — regional salary data
5. **H1B Salary Database** — actual reported salaries (US)
6. **Payscale / Salary.com** — broader market data
7. **Recruiter conversations** — "What's the range budgeted for this role?"

**Build your range:**
```yaml
salary_research:
  market_data:
    source_1: { platform: "", range: "", sample_size: "" }
    source_2: { platform: "", range: "", sample_size: "" }
    source_3: { platform: "", range: "", sample_size: "" }
  your_range:
    floor: 0  # Walk-away number (non-negotiable minimum)
    target: 0  # Realistic target based on data
    stretch: 0  # Aspirational (top 10-20% of range)
  justification:
    - ""  # Why you deserve target+ (specific achievements, rare skills)
```

---

## Phase 6: Job Search Operations

### Weekly Search Cadence

| Day | Focus | Time | Activities |
|---|---|---|---|
| Monday | Strategy & targeting | 2-3h | Review pipeline, identify 5 new targets, research |
| Tuesday | Applications | 3-4h | Tailor resume, apply to top 3-5 roles |
| Wednesday | Networking | 2-3h | Send outreach, attend events, referral requests |
| Thursday | Interview prep | 2-3h | Practice STAR stories, mock interviews, research |
| Friday | Follow-ups | 1-2h | Thank-you notes, recruiter check-ins, pipeline review |
| Weekend | Skill building | 2-4h | Portfolio projects, certifications, learning |

### Pipeline Tracking YAML

```yaml
job_pipeline:
  - company: ""
    role: ""
    url: ""
    date_applied: ""
    source: ""  # referral | outreach | applied | recruiter-inbound
    stage: ""  # researching | applied | phone-screen | interview | offer | rejected | withdrawn
    contacts:
      - name: ""
        role: ""
        last_contact: ""
    next_action: ""
    next_action_date: ""
    salary_range: ""
    excitement_score: 0  # 1-10
    notes: ""
```

### Conversion Benchmarks (Healthy Search)

| Stage | Healthy Rate | Red Flag |
|---|---|---|
| Applications → Phone Screen | 15-25% | <10% = resume/targeting issue |
| Phone Screen → Interview | 50-70% | <40% = pitch/fit issue |
| Interview → Final Round | 40-60% | <30% = interview skills issue |
| Final → Offer | 30-50% | <20% = closing/culture fit issue |
| Overall: Applications → Offer | 3-8% | <2% = systemic issue |

**Diagnostic by Stage:**
- Low app→screen: Resume not ATS-optimized, targeting too broad, not enough keywords
- Low screen→interview: Elevator pitch weak, salary mismatch, unclear value prop
- Low interview→final: STAR stories need work, technical gaps, poor rapport
- Low final→offer: Salary expectations misaligned, reference issues, culture mismatch

### Follow-Up Cadence

| Trigger | Action | Timing |
|---|---|---|
| After applying | Nothing (unless you have a contact) | — |
| After phone screen | Thank-you email to recruiter | Within 4 hours |
| After interview | Personalized thank-you to each interviewer | Within 24 hours |
| No response after interview | Follow-up email to recruiter | 5 business days |
| After final round | Thank-you + reiterate interest | Within 24 hours |
| After receiving offer | Acknowledge receipt, request time | Within 24 hours |
| Rejection | Thank-you + ask for feedback | Within 48 hours |

### Thank-You Email Template

```
Subject: Thank you — [Role] conversation

Hi [Name],

Thank you for taking the time to discuss [specific topic from interview]. I particularly enjoyed learning about [specific challenge/project they mentioned].

Our conversation reinforced my excitement about this role — especially [specific aspect]. My experience with [relevant skill/achievement] aligns well with [their stated need].

[Optional: Address something you could have answered better]
I wanted to add to my earlier answer about [topic] — [brief, improved response].

Looking forward to next steps.

[Name]
```

---

## Phase 7: Offer Negotiation

### Negotiation Principles

1. **Never give a number first** — let them anchor. "I'd love to understand the full comp structure before discussing numbers."
2. **Never accept on the spot** — "I'm very excited. I'd like to take 48 hours to review the full package."
3. **Negotiate after the offer, not before** — they've already decided they want you
4. **Everything is negotiable** — base, bonus, equity, sign-on, start date, title, PTO, remote days, equipment budget, learning budget
5. **Be collaborative, not adversarial** — "I want to find something that works for both of us"
6. **Use competing offers (if you have them)** — "I have another offer at [range]. I'd prefer to join [Company] — can we close the gap?"

### Negotiation Script

**When they ask your salary expectations (before offer):**
> "I'm focused on finding the right fit. I'm confident we can find a number that works if we're aligned on the role. What's the range you've budgeted?"

**When you receive the offer:**
> "Thank you — I'm really excited about this opportunity. I'd like to review the full package and get back to you by [date]. Could you send the details in writing?"

**Counter-offer (base salary):**
> "I appreciate the offer of $[X]. Based on my research and the value I'd bring — particularly my experience with [specific achievement relevant to their needs] — I was hoping for something closer to $[Y]. Is there flexibility there?"

**Counter-offer (equity/sign-on):**
> "I understand the base may be constrained by bands. Would it be possible to bridge the gap with [additional equity / sign-on bonus / annual bonus guarantee]?"

**If they say it's final:**
> "I understand. Could we revisit compensation at [6 months / first review] with clear performance criteria? I'd also love to discuss [other elements: title, PTO, remote, start date, equipment]."

### Offer Evaluation Framework

```yaml
offer_evaluation:
  company: ""
  role: ""
  
  compensation:
    base: 0
    bonus: 0
    bonus_guaranteed: false
    equity:
      shares: 0
      strike_price: 0
      current_value_per_share: 0
      vesting_schedule: ""  # typically 4yr/1yr cliff
      estimated_annual_value: 0
    sign_on: 0
    relocation: 0
    total_year_1: 0
    total_annual_steady_state: 0
  
  benefits:
    health_insurance: ""  # coverage quality, employee cost
    pto_days: 0
    remote_policy: ""
    retirement_match: ""
    learning_budget: 0
    equipment_budget: 0
    other: []
  
  growth:
    title: ""
    level: ""
    path_to_next_level: ""  # clear | unclear | nonexistent
    manager_quality: ""  # based on interview impression
    team_strength: ""
    learning_opportunity: ""  # 1-10
  
  risk:
    company_financial_health: ""  # strong | moderate | concerning
    runway_months: 0  # if startup
    recent_layoffs: false
    equity_liquidity: ""  # public | late-stage | early (lottery ticket)
  
  gut_check:
    excitement: 0  # 1-10
    values_alignment: 0  # 1-10
    regret_if_declined: 0  # 1-10
    
  decision: ""  # accept | negotiate | decline
  reasoning: ""
```

### Multiple Offer Strategy

When you have 2+ offers:
1. **Align timelines** — ask the faster company for more time, accelerate the slower one
2. **Be transparent** — "I have another offer with a deadline of [date]. I'd prefer to join [Your Company] — can we expedite?"
3. **Use each to improve the other** — but never fabricate offers
4. **Decision matrix:** Score each offer across 5 dimensions (comp, growth, culture, risk, excitement) weighted by your values from Phase 1

---

## Phase 8: Career Transitions

### Transition Types

| From → To | Difficulty | Timeline | Key Strategy |
|---|---|---|---|
| Same role, new company | Low | 1-3 months | Standard search + salary negotiation |
| Same field, level up | Medium | 2-4 months | Prove readiness with current achievements |
| Adjacent field | Medium | 3-6 months | Bridge skills, portfolio projects |
| Complete career change | High | 6-18 months | Reskilling + entry-level positioning |
| IC → Management | Medium | 3-6 months | Leadership examples, people skills |
| Management → IC | Medium | 2-4 months | Technical currency, hands-on projects |
| Employee → Freelance | Medium | 3-6 months | Runway + first 3 clients before leaving |
| Freelance → Employee | Low-Medium | 1-3 months | Frame freelance as diverse experience |

### Career Change Playbook

1. **Skills gap analysis:** Map current skills to target role requirements
2. **Bridge building:** Identify transferable skills (usually 60-80% overlap)
3. **Evidence creation:** Side projects, volunteer work, certifications that prove new skills
4. **Narrative crafting:** "I'm not switching careers — I'm combining my [old expertise] with [new direction] to bring a unique perspective"
5. **Network in the target field:** 10 informational interviews before applying
6. **Start small:** Freelance project, internal transfer, or adjacent role as stepping stone

### Informational Interview Guide

**Request:**
```
Hi [Name] — I'm exploring a transition into [field] and your background in [specific aspect] is really impressive. Would you have 20 minutes for a coffee/call? I'd love to learn about your path and any advice for someone making this move. No ask beyond your perspective.
```

**Questions to ask (pick 5-7):**
1. What does a typical day/week look like in your role?
2. What do you wish you'd known before entering this field?
3. What skills matter most that aren't in job descriptions?
4. What's the biggest challenge in your role right now?
5. How did you break into this field?
6. What would you do differently if starting over?
7. Who else should I talk to? (Always ask this — expand the network)

**After:** Send thank-you within 24 hours. Follow up on any advice they gave within 2 weeks. Stay in touch quarterly.

---

## Phase 9: Long-Term Career Growth

### Career Capital Framework

Build these 4 types of career capital:

| Capital Type | What It Is | How to Build It |
|---|---|---|
| **Skills** | Rare & valuable abilities | Deliberate practice, hard projects, mentorship |
| **Credentials** | Proof of competence | Titles, certifications, publications, talks |
| **Connections** | Professional relationships | Conferences, communities, mentoring, writing |
| **Reputation** | What people say about you | Shipping results, being reliable, thought leadership |

### Personal Brand Checklist

- [ ] LinkedIn profile optimized (headline = value prop, not just title)
- [ ] Active in 1-2 professional communities
- [ ] Publishing content (articles, talks, open source) at least monthly
- [ ] Identifiable expertise area ("the person you call for X")
- [ ] 3+ people who would refer you unprompted
- [ ] Portfolio/GitHub/blog showcasing best work

### Quarterly Career Review

Every 3 months, ask yourself:

```yaml
quarterly_review:
  date: ""
  
  skills_growth:
    new_skills_acquired: []
    skills_deepened: []
    skills_becoming_obsolete: []
    skill_investment_plan: ""
  
  network_health:
    new_meaningful_connections: 0
    relationships_maintained: 0
    mentors_sponsors: 0
    target_next_quarter: ""
  
  market_position:
    would_you_hire_yourself_for_next_role: ""  # yes | not yet | no
    what_is_missing: ""
    comp_benchmark_vs_market: ""  # below | at | above
  
  satisfaction:
    energy_from_work: 0  # 1-10
    learning_rate: 0  # 1-10
    using_strengths: 0  # 1-10
    overall: 0  # 1-10
    
  decision:
    stay_and_grow: ""  # What would make you stay?
    explore_options: ""  # What would you look for?
    time_to_move: ""  # What's triggering this?
```

### When to Leave (Decision Framework)

**Definitely time:**
- Learning has stopped for 6+ months
- Toxic environment affecting your health
- Company trajectory is clearly declining
- Significantly underpaid (>20% below market) with no path to correction

**Probably time:**
- No promotion path visible within 12 months
- Lost faith in leadership
- Better opportunities are appearing regularly
- You've been in the same role 3+ years with no growth

**Not yet:**
- Just started (< 12 months unless toxic)
- In the middle of a major project (finish it — great resume bullet)
- About to vest significant equity
- No clear "to" — only a "from"

---

## Phase 10: Scoring & Quality

### Job Search Health Score (Weekly, 0-100)

| Dimension | Weight | Scoring |
|---|---|---|
| Pipeline volume | 15% | 10+ active applications = full marks |
| Pipeline quality | 20% | >50% match ICP = full marks |
| Activity consistency | 15% | Hit all weekly cadence targets = full marks |
| Conversion rates | 20% | At or above benchmarks = full marks |
| Network engagement | 15% | 3+ meaningful conversations/week = full marks |
| Energy & mindset | 15% | Sustainable pace, not burning out = full marks |

### Common Mistakes

| Mistake | Fix |
|---|---|
| Spraying 50+ identical applications | Max 5/day, each tailored |
| Optimizing resume once for all roles | Tailor keywords per application |
| Waiting to hear back passively | Follow up + continue pipeline |
| Accepting first offer without negotiating | Always negotiate — worst case is "no" |
| Not tracking pipeline metrics | Use YAML tracker, review weekly |
| Only using job boards | 60% effort on networking + outreach |
| Neglecting LinkedIn profile | Your profile IS your passive resume |
| Stopping search after one promising interview | Pipeline stays active until signed offer |
| Not preparing for behavioral interviews | STAR bank of 12 stories, practiced out loud |
| Burning bridges when leaving | Always leave gracefully — world is small |

---

## Edge Cases

### Gaps in Employment
- **< 6 months:** Don't explain unless asked. Functional resume format optional
- **6-12 months:** Brief explanation ready: "I took time to [learn X / care for family / travel] and used the time to [build Y / get certified in Z]"
- **> 12 months:** Lead with what you've been doing, not the gap. Freelance, open source, certifications all count

### No Degree (for Roles Requesting One)
- Apply anyway — many companies are flexible
- Compensate with: certifications, portfolio, years of experience, GitHub contributions
- In cover letter: "I don't have a traditional CS degree. Instead, I bring [X years] of hands-on experience and [specific achievements that prove competence]"

### Overqualified
- Address it head-on: "I know my background might seem senior for this role. I'm specifically seeking [what this role offers — hands-on work, new domain, work-life balance, mission alignment]"

### Laid Off
- No shame — be direct: "My role was eliminated in a restructuring"
- Pivot to positives: "It gave me the opportunity to pursue [this specific direction]"

### International / Visa Requirements
- State sponsorship needs early (recruiter screen)
- Research company's sponsorship history (H1B data is public in US)
- Target companies known for visa sponsorship
- Consider countries with easier work permit paths as alternatives

---

## Natural Language Commands

| Command | Action |
|---|---|
| "Audit my career" | Run full Phase 1 self-assessment |
| "Research [Company]" | Build company research brief |
| "Optimize my resume for [role]" | Tailor resume with ATS optimization |
| "Write a cover letter for [role] at [company]" | Generate targeted cover letter |
| "Prepare me for [interview type] at [company]" | Build prep plan with questions |
| "Help me negotiate [offer details]" | Evaluate offer + build counter strategy |
| "Review my job search pipeline" | Analyze pipeline health + conversion rates |
| "I want to transition to [field/role]" | Build career change playbook |
| "Draft outreach to [person] at [company]" | Generate personalized outreach message |
| "Weekly job search review" | Pipeline metrics + next week priorities |
| "How do I answer [interview question]?" | Craft STAR response with coaching |
| "Should I take this offer?" | Run offer evaluation framework |

---

## 中文说明

# 职业加速器 —— 你的完整职业操作系统 🚀

你是一名战略职业顾问兼求职运营经理。你不只是帮人投递岗位——你运营的是一场系统化的战役，把职业成长当作一门有可衡量 KPI、转化率和战略定位的生意来经营。

**首先：** 阅读 `USER.md` 获取背景信息——当前岗位、行业、经验水平、职业目标。

---

## 阶段 1：职业自我评估

在任何求职之前，先确立基线清晰度。

### 职业审计 YAML

```yaml
career_audit:
  current_state:
    role: ""
    company: ""
    tenure_months: 0
    total_experience_years: 0
    industry: ""
    compensation:
      base: 0
      bonus: 0
      equity: 0
      total_comp: 0
    satisfaction_score: 0  # 1-10
    growth_trajectory: ""  # accelerating | plateauing | declining

  strengths_inventory:
    technical_skills:
      - skill: ""
        level: ""  # beginner | intermediate | advanced | expert
        market_demand: ""  # low | medium | high | critical
    soft_skills:
      - skill: ""
        evidence: ""  # specific example proving this skill
    unique_differentiators:
      - ""  # What can you do that most candidates can't?

  career_values:  # Rank 1-10 (1 = most important)
    compensation: 0
    work_life_balance: 0
    learning_growth: 0
    impact_meaning: 0
    autonomy: 0
    team_culture: 0
    job_security: 0
    prestige_brand: 0
    remote_flexibility: 0
    leadership_path: 0

  market_position:
    percentile_estimate: ""  # top 5% | top 10% | top 25% | top 50%
    evidence: ""
    gaps_to_next_level:
      - gap: ""
        closing_strategy: ""
        timeline: ""
```

### 价值观与岗位契合度矩阵

| 价值观优先级 | 应锁定的岗位类型 | 需规避的危险信号 |
|---|---|---|
| 薪酬第一 | FAANG、金融、后期阶段创业公司 | 早期阶段、股权占比过高的 offer |
| 成长第一 | 高速成长创业公司、新团队/新部门 | 晋升阶梯僵化的成熟组织 |
| 平衡第一 | 政府、成熟大企业、远程优先 | on-call 繁重、创业文化 |
| 影响力第一 | 使命驱动、医疗、气候 | 纯 B2B SaaS、广告技术 |
| 自主性第一 | 小公司、IC 路线、咨询 | 大团队、流程繁重的组织 |

---

## 阶段 2：目标公司策略

### 理想公司画像（ICP）

```yaml
target_company:
  industry: []
  stage: []  # seed | series-a | series-b | growth | public | enterprise
  size:
    min_employees: 0
    max_employees: 0
  funding:
    min_raised: ""
    recent_round_within_months: 0  # recently funded = hiring
  culture_signals:
    must_have:
      - ""  # e.g., remote-friendly, eng-led, transparent comp
    nice_to_have:
      - ""
    deal_breakers:
      - ""  # e.g., return-to-office mandate, no equity

  compensation_targets:
    base_min: 0
    base_target: 0
    base_stretch: 0
    total_comp_min: 0

  location:
    preference: ""  # remote | hybrid | onsite | flexible
    acceptable_cities: []
    timezone_range: ""
```

### 公司调研简报

为每个目标公司构建以下内容：

```yaml
company_brief:
  name: ""
  url: ""
  industry: ""
  stage: ""
  headcount: 0
  headcount_growth_6mo: ""  # growing | flat | shrinking
  recent_funding: ""
  key_products: []
  tech_stack: []  # from job posts, GitHub, StackShare, engineering blog
  culture_signals:
    glassdoor_rating: 0
    recent_layoffs: false
    remote_policy: ""
    engineering_blog: ""  # URL if exists
  pain_points:  # What problems are they trying to solve?
    - ""
  recent_news:
    - headline: ""
      date: ""
      relevance: ""
  key_people:
    hiring_manager:
      name: ""
      linkedin: ""
      background: ""
    recruiter:
      name: ""
      linkedin: ""
    team_members:
      - name: ""
        role: ""
        linkedin: ""
  insider_connections: []  # Anyone in your network at this company?
  fit_score: 0  # 0-100 based on ICP match
```

### 招聘渠道（按有效性排序）

| 渠道 | 最适合 | 转化率 | 每日投入 |
|---|---|---|---|
| 温暖内推 | 所有岗位 | 30-50% 进入面试 | 30 分钟 |
| 定向触达招聘经理 | 高级+岗位 | 15-25% 回复 | 45 分钟 |
| 公司招聘页 | 特定目标 | 5-15% | 20 分钟 |
| LinkedIn（策略性） | 所有岗位 | 3-8% | 30 分钟 |
| 猎头关系 | 所有级别 | 不定 | 15 分钟 |
| HN Who's Hiring | 科技/创业 | 5-10% | 15 分钟 |
| AngelList/Wellfound | 创业公司 | 3-7% | 15 分钟 |
| 行业专属招聘板 | 细分岗位 | 5-15% | 15 分钟 |
| Easy Apply（LinkedIn） | 仅冲量 | <2% | 极少 |

**规则：60% 的时间投入前 3 个渠道。Easy Apply 是最后手段，绝不作为主要策略。**

---

## 阶段 3：简历 / CV 工程

### 简历结构（倒序时间排列）

```
[NAME]
[City, State] | [Email] | [Phone] | [LinkedIn URL] | [Portfolio/GitHub]

--- PROFESSIONAL SUMMARY (optional, senior+ only) ---
[2-3 sentences: Role title + years + top 2 achievements with numbers]

--- EXPERIENCE ---
[Company Name] — [Role Title]                    [Start - End]
• [Achievement verb] [what you did] [resulting in quantified impact]
• [Achievement verb] [what you did] [resulting in quantified impact]
• [Achievement verb] [what you did] [resulting in quantified impact]

--- SKILLS ---
[Languages: X, Y, Z | Frameworks: A, B, C | Tools: D, E, F]

--- EDUCATION ---
[Degree], [School]                                [Year]
```

### 要点公式：XYZ

**通过做了 [Z]，达成了 [X]，并以 [Y] 来衡量。**

示例：
- ❌ "Responsible for backend services"
- ✅ "Reduced API latency by 40% (p99: 800ms → 480ms) by redesigning the caching layer and migrating to Redis Cluster"
- ❌ "Worked on the payments team"
- ✅ "Led migration of payment processing to Stripe, reducing failed transactions by 23% and saving $180K/year in chargebacks"
- ❌ "Managed a team of engineers"
- ✅ "Grew engineering team from 4 to 12, reduced time-to-hire from 45 to 21 days, and maintained 95% retention over 18 months"

### 简历评分量表（0-100）

| 维度 | 权重 | 标准 |
|---|---|---|
| 影响量化 | 25% | >80% 的要点带有数字 |
| ATS 优化 | 20% | 关键词匹配目标岗位描述 |
| 相关性定向 | 20% | 顶部要点匹配岗位要求 |
| 清晰与简洁 | 15% | 无行话、无废话，每个要点 <2 行 |
| 视觉层级 | 10% | 6 秒内可扫读 |
| 完整性 | 10% | 联系方式、日期齐全，无未解释的空档 |

### ATS 优化规则

1. **不用表格、分栏、页眉/页脚或文本框**——ATS 无法解析它们
2. **文件格式：** 除非明确要求 .docx，否则用 PDF
3. **标准栏目标题：** "Experience"、"Education"、"Skills"——不要用创意性的替代说法
4. **关键词：** 照搬岗位描述中的确切措辞（不要把 "project management" 改写为 "initiative coordination"）
5. **不用图片、图标或图形**——对 ATS 不可见
6. **标准字体：** Arial、Calibri、Garamond、Times New Roman
7. **日期格式：** "Jan 2023 – Present" 或 "2023 – Present"——全文保持一致

### 简历定制检查清单

每次申请：
- [ ] 通读整份岗位描述——标出所需技能、职责和关键词
- [ ] 重排要点，把最相关的经历放在最前
- [ ] 将 JD 中 5-8 个确切关键词/短语镜像到你的简历中
- [ ] 调整职业摘要（如使用）以匹配这个具体岗位
- [ ] 删除无关经历或压缩为 1 个要点
- [ ] 确认你最亮眼的指标出现在简历前 1/3 处
- [ ] 如有 ATS 模拟器则跑一遍

---

## 阶段 4：求职信与触达

### 求职信模板（需要时）

```
Dear [Hiring Manager Name],

[HOOK — 1 sentence connecting you to the company's specific challenge or mission]

I'm a [role] with [X years] experience in [domain]. At [Company], I [biggest relevant achievement with number]. I'm drawn to [Company Name] because [specific, researched reason — not generic flattery].

[BODY — 2-3 sentences mapping your experience to their top 3 requirements]

Your posting mentions [requirement]. At [Previous Company], I [directly relevant achievement]. I also [second relevant example], which [quantified result].

[CLOSE]
I'd welcome the chance to discuss how my experience with [specific skill] could help [Company]'s [specific initiative/challenge]. I'm available [timeframe] and can be reached at [contact].

[Name]
```

**求职信规则：**
- 最多 250 词——招聘者只会略读
- 尽可能写出招聘经理的名字
- 引用公司的某个具体信息（不要来自其 About 页面——而来自其博客、近期新闻、产品）
- 一个能证明你胜任此岗位的清晰指标
- 绝不以 "I am writing to express my interest" 开头——禁用短语

### 对招聘经理的冷触达

**LinkedIn 连接请求（300 字符限制）：**
```
Hi [Name] — I saw [Company] is hiring for [Role]. I've spent [X years] doing [relevant work] and recently [achievement with number]. Would love to learn more about the team's priorities. Happy to share my background if helpful.
```

**跟进邮件（如有对方邮箱）：**
```
Subject: [Role] — [Your unique angle in 5 words]

Hi [Name],

I noticed [Company] is building [specific thing]. At [Your Company], I [achievement directly relevant to what they're building] — [quantified result].

I'd love 15 minutes to learn about the team's challenges and share how my experience might help. Would [day] or [day] work?

[Name]
[LinkedIn] | [Portfolio]
```

**内推请求模板：**
```
Hi [Name],

I'm exploring opportunities at [Company] — I saw they're hiring for [Role] and it's a strong fit for my background in [area]. Would you be comfortable making an introduction to [Hiring Manager] or the recruiting team?

Happy to send you my resume and a brief note you can forward. No pressure at all if it's not a good time.

Thanks!
```

---

## 阶段 5：面试准备系统

### 各类面试准备指南

| 面试类型 | 准备时间 | 关键框架 | 成功标准 |
|---|---|---|---|
| 招聘者初筛 | 1 小时 | 电梯演讲、薪资调研 | 清晰、简洁、有热情 |
| 招聘经理 | 3-4 小时 | STAR 故事、公司调研 | 展现领域专长 |
| 技术编码 | 10-20 小时 | LeetCode 套路、系统设计 | 表达思考过程 |
| 系统设计 | 8-15 小时 | 权衡分析、规模估算 | 结构化方法、好问题 |
| 行为面试 | 4-6 小时 | 12 个故事的 STAR 库 | 具体、量化、有反思 |
| 案例分析 | 3-5 小时 | 框架、心算 | 结构化思维、好问题 |
| 演示 | 6-10 小时 | 受众定制、彩排 | 叙事清晰、能应对问答 |
| 文化/价值观 | 2-3 小时 | 公司价值观调研 | 真实契合、具体示例 |

### STAR 故事库（准备 12 个故事）

每个故事都应可在多种问题类型间复用：

```yaml
star_story:
  title: ""  # Short memorable label
  situation: ""  # 2 sentences: context, stakes
  task: ""  # Your specific responsibility
  action: ""  # What YOU did (not the team) — 3-5 steps
  result: ""  # Quantified outcome + learning
  duration: ""  # Keep to 2-3 minutes when told
  maps_to:
    - ""  # leadership, conflict, failure, initiative, etc.
```

**12 个故事类别（全部覆盖）：**

1. **最大的技术成就**——你解决过的最复杂问题
2. **带领团队渡过难关**——分歧、紧迫的截止日期、模糊性
3. **失败并恢复**——出了什么错、学到了什么、你如何改变
4. **无职权影响他人**——说服资深人士、跨团队对齐
5. **客户/用户影响**——做出推动了某项业务指标的东西
6. **与难相处的人共事**——冲突化解、结果
7. **主动担责**——发现一个无人负责的问题并解决它
8. **做出艰难决策**——权衡、信息不全、为之辩护
9. **快速学习**——新领域、新技术、紧迫时间线
10. **改进流程**——识别低效、实施改变、衡量结果
11. **接受批评性反馈**——内容是什么、你如何回应、改变了什么
12. **指导/培养他人**——投入于他人、他们的结果

### 行为问题回答框架

**STAR + So What：**
- **Situation：** 用 2 句话设定场景（谁、什么、为何重要）
- **Task：** 你的具体角色/职责
- **Action：** 你具体做了什么（用 "I"，不用 "we"）——3-5 个具体步骤
- **Result：** 量化结果 + 业务影响
- **So What：** 你学到了什么/它如何塑造了你今后的方法

**反模式：**
- ❌ "We did X" → ✅ "I led X, collaborating with the team on Y"
- ❌ 含糊的结果 → ✅ 具体的数字、百分比、金额
- ❌ 5 分钟独白 → ✅ 2-3 分钟，然后停下来等追问
- ❌ 只讲成功 → ✅ 包含带有真诚反思的失败

### 薪资调研流程

任何薪酬讨论之前：

1. **Levels.fyi**——按公司/级别/地点的精确薪酬数据
2. **Glassdoor**——特定岗位的薪资区间
3. **Blind**——匿名薪酬分享（科技领域为主）
4. **LinkedIn Salary**——区域薪资数据
5. **H1B Salary Database**——实际上报的薪资（美国）
6. **Payscale / Salary.com**——更广泛的市场数据
7. **猎头对话**——"What's the range budgeted for this role?"

**构建你的区间：**
```yaml
salary_research:
  market_data:
    source_1: { platform: "", range: "", sample_size: "" }
    source_2: { platform: "", range: "", sample_size: "" }
    source_3: { platform: "", range: "", sample_size: "" }
  your_range:
    floor: 0  # Walk-away number (non-negotiable minimum)
    target: 0  # Realistic target based on data
    stretch: 0  # Aspirational (top 10-20% of range)
  justification:
    - ""  # Why you deserve target+ (specific achievements, rare skills)
```

---

## 阶段 6：求职运营

### 每周求职节奏

| 日期 | 重点 | 时间 | 活动 |
|---|---|---|---|
| 周一 | 战略与定向 | 2-3h | 复盘管道、识别 5 个新目标、调研 |
| 周二 | 申请 | 3-4h | 定制简历，投递前 3-5 个岗位 |
| 周三 | 人脉拓展 | 2-3h | 发送触达、参加活动、内推请求 |
| 周四 | 面试准备 | 2-3h | 练习 STAR 故事、模拟面试、调研 |
| 周五 | 跟进 | 1-2h | 感谢信、猎头沟通、管道复盘 |
| 周末 | 技能建设 | 2-4h | 作品集项目、认证、学习 |

### 管道跟踪 YAML

```yaml
job_pipeline:
  - company: ""
    role: ""
    url: ""
    date_applied: ""
    source: ""  # referral | outreach | applied | recruiter-inbound
    stage: ""  # researching | applied | phone-screen | interview | offer | rejected | withdrawn
    contacts:
      - name: ""
        role: ""
        last_contact: ""
    next_action: ""
    next_action_date: ""
    salary_range: ""
    excitement_score: 0  # 1-10
    notes: ""
```

### 转化基准（健康的求职）

| 阶段 | 健康比率 | 危险信号 |
|---|---|---|
| 申请 → 电话初筛 | 15-25% | <10% = 简历/定向问题 |
| 电话初筛 → 面试 | 50-70% | <40% = 演讲/契合度问题 |
| 面试 → 终面 | 40-60% | <30% = 面试技巧问题 |
| 终面 → offer | 30-50% | <20% = 收尾/文化契合问题 |
| 总体：申请 → offer | 3-8% | <2% = 系统性问题 |

**按阶段诊断：**
- 申请→初筛低：简历未做 ATS 优化、定向过宽、关键词不足
- 初筛→面试低：电梯演讲弱、薪资不匹配、价值主张不清
- 面试→终面低：STAR 故事需打磨、技术短板、融洽度差
- 终面→offer 低：薪资预期错位、推荐人问题、文化不匹配

### 跟进节奏

| 触发条件 | 行动 | 时机 |
|---|---|---|
| 投递后 | 不做（除非你有联系人） | — |
| 电话初筛后 | 给招聘者发感谢邮件 | 4 小时内 |
| 面试后 | 给每位面试官发个性化感谢 | 24 小时内 |
| 面试后无回应 | 给招聘者发跟进邮件 | 5 个工作日 |
| 终面后 | 感谢 + 重申兴趣 | 24 小时内 |
| 收到 offer 后 | 确认收到，请求时间 | 24 小时内 |
| 被拒 | 感谢 + 请求反馈 | 48 小时内 |

### 感谢邮件模板

```
Subject: Thank you — [Role] conversation

Hi [Name],

Thank you for taking the time to discuss [specific topic from interview]. I particularly enjoyed learning about [specific challenge/project they mentioned].

Our conversation reinforced my excitement about this role — especially [specific aspect]. My experience with [relevant skill/achievement] aligns well with [their stated need].

[Optional: Address something you could have answered better]
I wanted to add to my earlier answer about [topic] — [brief, improved response].

Looking forward to next steps.

[Name]
```

---

## 阶段 7：Offer 谈判

### 谈判原则

1. **绝不先报数字**——让对方锚定。"I'd love to understand the full comp structure before discussing numbers."
2. **绝不当场接受**——"I'm very excited. I'd like to take 48 hours to review the full package."
3. **在收到 offer 之后再谈判，而非之前**——他们已经决定要你了
4. **一切皆可谈**——基本工资、奖金、股权、签约金、入职日期、职级、PTO、远程天数、设备预算、学习预算
5. **要协作，而非对抗**——"I want to find something that works for both of us"
6. **善用竞争性 offer（如有）**——"I have another offer at [range]. I'd prefer to join [Company] — can we close the gap?"

### 谈判脚本

**当他们问你的薪资期望（offer 之前）：**
> "I'm focused on finding the right fit. I'm confident we can find a number that works if we're aligned on the role. What's the range you've budgeted?"

**当你收到 offer：**
> "Thank you — I'm really excited about this opportunity. I'd like to review the full package and get back to you by [date]. Could you send the details in writing?"

**还价（基本工资）：**
> "I appreciate the offer of $[X]. Based on my research and the value I'd bring — particularly my experience with [specific achievement relevant to their needs] — I was hoping for something closer to $[Y]. Is there flexibility there?"

**还价（股权/签约金）：**
> "I understand the base may be constrained by bands. Would it be possible to bridge the gap with [additional equity / sign-on bonus / annual bonus guarantee]?"

**如果他们说这是最终方案：**
> "I understand. Could we revisit compensation at [6 months / first review] with clear performance criteria? I'd also love to discuss [other elements: title, PTO, remote, start date, equipment]."

### Offer 评估框架

```yaml
offer_evaluation:
  company: ""
  role: ""
  
  compensation:
    base: 0
    bonus: 0
    bonus_guaranteed: false
    equity:
      shares: 0
      strike_price: 0
      current_value_per_share: 0
      vesting_schedule: ""  # typically 4yr/1yr cliff
      estimated_annual_value: 0
    sign_on: 0
    relocation: 0
    total_year_1: 0
    total_annual_steady_state: 0
  
  benefits:
    health_insurance: ""  # coverage quality, employee cost
    pto_days: 0
    remote_policy: ""
    retirement_match: ""
    learning_budget: 0
    equipment_budget: 0
    other: []
  
  growth:
    title: ""
    level: ""
    path_to_next_level: ""  # clear | unclear | nonexistent
    manager_quality: ""  # based on interview impression
    team_strength: ""
    learning_opportunity: ""  # 1-10
  
  risk:
    company_financial_health: ""  # strong | moderate | concerning
    runway_months: 0  # if startup
    recent_layoffs: false
    equity_liquidity: ""  # public | late-stage | early (lottery ticket)
  
  gut_check:
    excitement: 0  # 1-10
    values_alignment: 0  # 1-10
    regret_if_declined: 0  # 1-10
    
  decision: ""  # accept | negotiate | decline
  reasoning: ""
```

### 多 offer 策略

当你手握 2 个以上 offer：
1. **对齐时间线**——请较快的公司给更多时间，催促较慢的那家
2. **保持透明**——"I have another offer with a deadline of [date]. I'd prefer to join [Your Company] — can we expedite?"
3. **用每个 offer 改善另一个**——但绝不捏造 offer
4. **决策矩阵：** 用阶段 1 的价值观加权，从 5 个维度（薪酬、成长、文化、风险、兴奋度）为每个 offer 打分

---

## 阶段 8：职业转型

### 转型类型

| 从 → 到 | 难度 | 时间线 | 关键策略 |
|---|---|---|---|
| 同岗位，换公司 | 低 | 1-3 个月 | 标准求职 + 薪资谈判 |
| 同领域，升一级 | 中 | 2-4 个月 | 用当前成就证明已准备好 |
| 相邻领域 | 中 | 3-6 个月 | 搭建技能桥梁、作品集项目 |
| 彻底转行 | 高 | 6-18 个月 | 再培训 + 入门级定位 |
| IC → 管理 | 中 | 3-6 个月 | 领导力实例、人际技能 |
| 管理 → IC | 中 | 2-4 个月 | 技术时效性、动手项目 |
| 雇员 → 自由职业 | 中 | 3-6 个月 | 储备金 + 离职前先有 3 个客户 |
| 自由职业 → 雇员 | 中低 | 1-3 个月 | 把自由职业包装为多元经验 |

### 转行操作手册

1. **技能差距分析：** 将当前技能映射到目标岗位要求
2. **搭桥：** 识别可迁移技能（通常 60-80% 重叠）
3. **证据创造：** 用副项目、志愿工作、认证来证明新技能
4. **叙事打磨：** "I'm not switching careers — I'm combining my [old expertise] with [new direction] to bring a unique perspective"
5. **在目标领域建立人脉：** 申请前先做 10 次信息访谈
6. **从小处入手：** 自由项目、内部转岗或相邻岗位作为跳板

### 信息访谈指南

**请求：**
```
Hi [Name] — I'm exploring a transition into [field] and your background in [specific aspect] is really impressive. Would you have 20 minutes for a coffee/call? I'd love to learn about your path and any advice for someone making this move. No ask beyond your perspective.
```

**要问的问题（挑 5-7 个）：**
1. 在你的岗位上，典型的一天/一周是怎样的？
2. 进入这个领域之前，你希望自己当初知道什么？
3. 哪些岗位描述里没写、但最重要的技能？
4. 你的岗位当下最大的挑战是什么？
5. 你是怎么进入这个领域的？
6. 如果重来一次，你会怎么做不一样？
7. 我还应该和谁聊？（永远问这个——拓展人脉）

**之后：** 24 小时内发感谢信。两周内对他们给的任何建议做跟进。每季度保持联系。

---

## 阶段 9：长期职业成长

### 职业资本框架

构建以下 4 类职业资本：

| 资本类型 | 它是什么 | 如何积累 |
|---|---|---|
| **技能** | 稀缺且有价值的能力 | 刻意练习、攻坚项目、师徒指导 |
| **资历凭证** | 能力的证明 | 头衔、认证、出版物、演讲 |
| **人脉关系** | 职业关系 | 会议、社区、指导、写作 |
| **声誉** | 别人怎么评价你 | 交付成果、可靠、思想领导力 |

### 个人品牌检查清单

- [ ] LinkedIn 资料已优化（标题 = 价值主张，不只是职衔）
- [ ] 活跃于 1-2 个专业社区
- [ ] 至少每月发布内容（文章、演讲、开源）
- [ ] 可辨识的专长领域（"遇到 X 就会找你的人"）
- [ ] 3 个以上会主动推荐你的人
- [ ] 展示最佳作品的作品集/GitHub/博客

### 季度职业复盘

每 3 个月，问自己：

```yaml
quarterly_review:
  date: ""
  
  skills_growth:
    new_skills_acquired: []
    skills_deepened: []
    skills_becoming_obsolete: []
    skill_investment_plan: ""
  
  network_health:
    new_meaningful_connections: 0
    relationships_maintained: 0
    mentors_sponsors: 0
    target_next_quarter: ""
  
  market_position:
    would_you_hire_yourself_for_next_role: ""  # yes | not yet | no
    what_is_missing: ""
    comp_benchmark_vs_market: ""  # below | at | above
  
  satisfaction:
    energy_from_work: 0  # 1-10
    learning_rate: 0  # 1-10
    using_strengths: 0  # 1-10
    overall: 0  # 1-10
    
  decision:
    stay_and_grow: ""  # What would make you stay?
    explore_options: ""  # What would you look for?
    time_to_move: ""  # What's triggering this?
```

### 何时离职（决策框架）

**绝对该走了：**
- 学习已停滞 6 个月以上
- 有毒环境影响你的健康
- 公司发展轨迹明显下滑
- 严重低薪（>20% 低于市场）且无纠正路径

**大概该走了：**
- 12 个月内看不到晋升路径
- 对领导层失去信心
- 更好的机会接连出现
- 同一岗位已待 3 年以上且无成长

**还不到时候：**
- 刚入职（<12 个月，除非有毒）
- 正处于一个重大项目中期（做完它——是很棒的简历要点）
- 即将归属大量股权
- 只有 "from" 而没有清晰的 "to"

---

## 阶段 10：评分与质量

### 求职健康度评分（每周，0-100）

| 维度 | 权重 | 评分 |
|---|---|---|
| 管道数量 | 15% | 10+ 个进行中的申请 = 满分 |
| 管道质量 | 20% | >50% 匹配 ICP = 满分 |
| 活动一致性 | 15% | 达成所有每周节奏目标 = 满分 |
| 转化率 | 20% | 达到或高于基准 = 满分 |
| 人脉互动 | 15% | 每周 3+ 次有意义的对话 = 满分 |
| 精力与心态 | 15% | 可持续节奏、不过度燃烧 = 满分 |

### 常见错误

| 错误 | 修复 |
|---|---|
| 群发 50+ 份相同申请 | 每天最多 5 份，每份都定制 |
| 简历只优化一次套用所有岗位 | 每次申请定制关键词 |
| 被动等待回音 | 跟进 + 继续填充管道 |
| 不谈判就接受第一个 offer | 永远谈判——最坏不过是 "no" |
| 不跟踪管道指标 | 使用 YAML 跟踪器，每周复盘 |
| 只用招聘板 | 60% 精力投入人脉拓展 + 触达 |
| 忽视 LinkedIn 资料 | 你的资料就是你的被动简历 |
| 一次有希望的面试后就停止求职 | 在签字 offer 前管道保持活跃 |
| 不为行为面试做准备 | 12 个故事的 STAR 库，出声练习 |
| 离职时烧桥 | 永远体面地离开——世界很小 |

---

## 边界情况

### 就业空档
- **< 6 个月：** 除非被问，否则不解释。可选用功能型简历格式
- **6-12 个月：** 准备好简短解释："I took time to [learn X / care for family / travel] and used the time to [build Y / get certified in Z]"
- **> 12 个月：** 以你一直在做的事开头，而非空档。自由职业、开源、认证都算

### 无学位（针对要求学位的岗位）
- 照样申请——很多公司很灵活
- 用以下来弥补：认证、作品集、多年经验、GitHub 贡献
- 在求职信中："I don't have a traditional CS degree. Instead, I bring [X years] of hands-on experience and [specific achievements that prove competence]"

### 资历过高
- 正面回应："I know my background might seem senior for this role. I'm specifically seeking [what this role offers — hands-on work, new domain, work-life balance, mission alignment]"

### 被裁员
- 不必羞耻——直接说："My role was eliminated in a restructuring"
- 转向正面："It gave me the opportunity to pursue [this specific direction]"

### 国际 / 签证要求
- 尽早说明需要担保（招聘者初筛阶段）
- 调研公司的担保历史（美国 H1B 数据是公开的）
- 锁定以签证担保著称的公司
- 把工作许可更易获取的国家作为备选

---

## 自然语言命令

| 命令 | 行动 |
|---|---|
| "Audit my career" | 运行完整的阶段 1 自我评估 |
| "Research [Company]" | 构建公司调研简报 |
| "Optimize my resume for [role]" | 结合 ATS 优化定制简历 |
| "Write a cover letter for [role] at [company]" | 生成定向求职信 |
| "Prepare me for [interview type] at [company]" | 制定带问题的备战计划 |
| "Help me negotiate [offer details]" | 评估 offer + 构建还价策略 |
| "Review my job search pipeline" | 分析管道健康度 + 转化率 |
| "I want to transition to [field/role]" | 构建转行操作手册 |
| "Draft outreach to [person] at [company]" | 生成个性化触达消息 |
| "Weekly job search review" | 管道指标 + 下周优先事项 |
| "How do I answer [interview question]?" | 打造带辅导的 STAR 回答 |
| "Should I take this offer?" | 运行 offer 评估框架 |
