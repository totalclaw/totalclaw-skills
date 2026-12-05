---
name: Event Planner Pro
description: 策划、执行并衡量商业活动——会议、网络研讨会、工作坊、产品发布、社交活动、展会及企业聚会。覆盖从概念到活动后 ROI 分析的完整活动生命周期。
description_en: "Plan, execute, and measure business events—conferences, webinars, workshops, product launches, networking events, trade shows, and corporate gatherings. Covers the complete event lifecycle from concept to post-event ROI analysis."
description_ar: "تخطيط الفعاليات التجارية وتنفيذها وقياسها — المؤتمرات والندوات عبر الإنترنت وورش العمل وإطلاق المنتجات والفعاليات التواصلية والمعارض واللقاءات المؤسسية. يغطي دورة حياة الفعالية الكاملة من الفكرة إلى تحليل العائد على الاستثمار بعد الفعالية."
description_ms: "Rancang, laksana dan ukur acara perniagaan—persidangan, webinar, bengkel, pelancaran produk, acara rangkaian, pameran dagang dan perhimpunan korporat. Merangkumi kitaran hayat acara lengkap daripada konsep hingga analisis ROI selepas acara."
description_vi: "Lập kế hoạch, thực thi và đo lường sự kiện kinh doanh — hội nghị, hội thảo trực tuyến, workshop, ra mắt sản phẩm, sự kiện giao lưu, hội chợ và tụ họp doanh nghiệp. Bao gồm toàn bộ vòng đời sự kiện từ ý tưởng đến phân tích ROI sau sự kiện."
metadata: {"clawdbot":{"emoji":"🎪","os":["linux","darwin","win32"]}}
---

# Event Planner Pro 🎪

Complete event planning and execution system. Covers every event type from intimate workshops to 5,000+ person conferences. Business-grade methodology with templates, budgets, timelines, and ROI measurement.

---

## Phase 1: Event Strategy & Concept

### Quick Event Assessment

When asked to plan an event, gather:

```yaml
event_brief:
  name: ""
  type: ""  # conference | webinar | workshop | networking | trade_show | product_launch | corporate | fundraiser | retreat
  purpose: ""  # lead_gen | brand_awareness | education | community | sales | internal_alignment | celebration
  target_audience: ""
  expected_attendees: 0
  date_range: ""  # preferred dates or flexibility
  budget_range: ""  # total budget or per-attendee target
  format: ""  # in_person | virtual | hybrid
  success_metrics: []  # what does success look like?
  constraints: []  # venue locked, date fixed, sponsor requirements, etc.
```

### Event Type Decision Matrix

| Type | Best For | Typical Size | Lead Time | Budget/Person |
|------|----------|-------------|-----------|--------------|
| Webinar | Lead gen, thought leadership | 50-500 | 2-4 weeks | $5-20 |
| Workshop | Deep skill transfer, premium positioning | 10-50 | 4-8 weeks | $100-500 |
| Networking | Relationship building, community | 30-200 | 3-6 weeks | $30-100 |
| Conference | Brand authority, multi-track content | 200-5000+ | 3-12 months | $200-800 |
| Product Launch | Buzz, press, sales pipeline | 50-500 | 6-12 weeks | $150-1000 |
| Trade Show (booth) | Industry visibility, leads | N/A | 8-16 weeks | $5K-50K total |
| Corporate/Internal | Alignment, culture, training | 20-500 | 4-8 weeks | $100-400 |
| Fundraiser | Donations, donor cultivation | 50-500 | 8-16 weeks | $150-500 |
| Retreat | Team bonding, strategy | 10-50 | 6-12 weeks | $500-2000 |

### Purpose → Format Mapping

- **Lead generation** → Webinar (top funnel) + Workshop (bottom funnel)
- **Brand authority** → Conference or speaking at others' events
- **Sales acceleration** → Intimate dinner/roundtable for 10-20 prospects
- **Community building** → Monthly meetup series + annual summit
- **Education** → Workshop series with certification
- **Internal alignment** → Offsite retreat + quarterly town halls

---

## Phase 2: Budget Planning

### Budget Template

```yaml
event_budget:
  name: ""
  total_budget: 0
  contingency_pct: 15  # always include 15% buffer
  
  venue:
    rental: 0
    insurance: 0
    security: 0
    permits: 0
    subtotal: 0
  
  food_beverage:
    catering: 0
    beverages: 0
    special_dietary: 0
    service_staff: 0
    subtotal: 0
  
  technology:
    av_equipment: 0
    streaming_platform: 0  # for virtual/hybrid
    event_app: 0
    wifi_upgrade: 0
    recording: 0
    subtotal: 0
  
  marketing:
    design_branding: 0
    paid_ads: 0
    email_platform: 0
    printed_materials: 0
    signage: 0
    photography_video: 0
    subtotal: 0
  
  speakers:
    fees: 0
    travel: 0
    accommodation: 0
    gifts: 0
    subtotal: 0
  
  logistics:
    staff_travel: 0
    shipping: 0
    swag_gifts: 0
    badges_lanyards: 0
    decorations: 0
    transportation: 0
    subtotal: 0
  
  contingency: 0  # 15% of total
  grand_total: 0

  revenue:
    ticket_sales: 0
    sponsorships: 0
    exhibitor_fees: 0
    merchandise: 0
    total_revenue: 0
  
  net_cost: 0  # grand_total - total_revenue
  cost_per_attendee: 0
```

### Budget Allocation Rules by Event Type

| Type | Venue | F&B | Tech | Marketing | Speakers | Logistics |
|------|-------|-----|------|-----------|----------|-----------|
| Conference | 25% | 20% | 15% | 20% | 10% | 10% |
| Webinar | 0% | 0% | 40% | 35% | 15% | 10% |
| Workshop | 20% | 15% | 10% | 25% | 20% | 10% |
| Networking | 30% | 30% | 5% | 20% | 5% | 10% |
| Product Launch | 20% | 15% | 20% | 25% | 5% | 15% |
| Trade Show | 40% | 10% | 15% | 20% | 0% | 15% |

### Cost-Cutting Strategies (When Budget is Tight)

1. **Venue** → Use co-working spaces, university halls, partner offices
2. **Speakers** → Offer exposure/content swap instead of fees for smaller events
3. **F&B** → Breakfast/lunch only (no dinner), drink tickets instead of open bar
4. **Marketing** → Leverage speakers' audiences, partner cross-promotion
5. **Tech** → Use free tiers (StreamYard, Zoom, Luma) for <100 attendees
6. **Swag** → Digital swag bags (ebooks, templates, discount codes) instead of physical

---

## Phase 3: Timeline & Project Plan

### Master Timeline Template

Adapt lead time to event type. Conference = 6-12 months. Webinar = 2-4 weeks.

```yaml
timeline:
  t_minus_6_months:
    - Define event concept, goals, success metrics
    - Set budget and get approval
    - Book venue (in-person) or select platform (virtual)
    - Identify keynote speakers, begin outreach
    - Create event brand (name, logo, color scheme, tagline)
    
  t_minus_4_months:
    - Confirm speakers and session topics
    - Launch event website/landing page
    - Open early-bird registration
    - Begin sponsor outreach (sponsorship deck ready)
    - Book AV, catering, photographer
    
  t_minus_2_months:
    - Finalize agenda and schedule
    - Launch marketing campaign (email, social, ads)
    - Send speaker prep kits (guidelines, templates, deadlines)
    - Confirm all vendor contracts
    - Set up registration/ticketing system
    - Plan networking activities
    
  t_minus_1_month:
    - Close early-bird pricing
    - Send attendee pre-event survey
    - Finalize run-of-show document
    - Brief all staff on roles and responsibilities
    - Test all technology (streaming, mics, slides)
    - Prepare attendee welcome materials
    
  t_minus_1_week:
    - Final headcount to caterer
    - Print badges, signage, materials
    - Load all presentations into master deck
    - Run full tech rehearsal
    - Send attendee reminder with logistics
    - Prepare emergency kit (adapters, tape, markers, batteries, meds)
    
  t_minus_1_day:
    - Venue walkthrough with team
    - Set up registration desk, signage, AV
    - Test wifi under load
    - Charge all devices
    - Pre-position water, snacks in speaker rooms
    - Team dinner / final briefing
    
  event_day:
    - Arrive 2 hours early
    - Registration desk open 1 hour before
    - Run-of-show doc in every staff member's hands
    - Photographer capturing key moments
    - Live social media coverage
    - Monitor and fix issues in real time
    - Collect feedback (paper cards or app)
    
  post_event:
    - day_1: Thank you emails to attendees, speakers, sponsors
    - day_2: Share photos and recording links
    - day_3: Send feedback survey
    - week_1: Analyze survey results, calculate ROI
    - week_2: Debrief with team, document lessons learned
    - week_3: Follow up on leads generated
    - month_1: Publish recap content (blog, video, social)
```

### Webinar-Specific Fast Timeline (2-4 Weeks)

```yaml
webinar_timeline:
  week_1:
    - Define topic, title, speaker(s)
    - Create landing page with registration form
    - Write 3-email invite sequence
    - Schedule social posts (5-8 posts)
    - Set up streaming platform (test audio/video)
    
  week_2:
    - Send invite email #1 (announcement)
    - Speaker prep call (align on content, Q&A format)
    - Create slide deck template
    - Send invite email #2 (value hook)
    - Partner cross-promotion (ask speakers to share)
    
  week_3:
    - Slides finalized
    - Full dry run with speaker(s)
    - Send invite email #3 (urgency/last chance)
    - Prepare follow-up email sequence (recording, CTA)
    - Set up polls/Q&A in platform
    
  webinar_day:
    - Test 30 min before go-live
    - Start recording
    - Moderator manages Q&A
    - Drop CTA in chat at midpoint and end
    - Thank everyone, announce next event
    
  post_webinar:
    - Send recording within 24 hours
    - Send follow-up #1 (recording + resource) — day 1
    - Send follow-up #2 (CTA/offer) — day 3
    - Send follow-up #3 (case study/social proof) — day 7
    - Add registrants to nurture sequence
```

---

## Phase 4: Venue & Vendor Management

### Venue Selection Scorecard (In-Person)

Rate each venue 1-5:

| Criterion | Weight | Score | Weighted |
|-----------|--------|-------|----------|
| Capacity fits (with 20% buffer) | 5 | /5 | /25 |
| Location accessibility (transit, parking, airport) | 4 | /5 | /20 |
| AV capabilities built-in | 4 | /5 | /20 |
| Wifi capacity (ask: max concurrent devices) | 4 | /5 | /20 |
| Catering options (in-house or flexible) | 3 | /5 | /15 |
| Breakout rooms available | 3 | /5 | /15 |
| Natural lighting | 2 | /5 | /10 |
| Brand alignment (vibe matches event) | 2 | /5 | /10 |
| Cancellation/rescheduling policy | 3 | /5 | /15 |
| **Total** | | | **/150** |

**Threshold:** 110+ = book it. 80-109 = negotiate improvements. <80 = keep looking.

### Venue Contract Checklist

- [ ] Confirm capacity (seated vs standing vs classroom)
- [ ] Wifi specs: bandwidth, max devices, password distribution
- [ ] AV: projector, screens, mics (how many wireless?), sound system
- [ ] Power: outlet locations, extension cord policy, generator backup
- [ ] Setup/teardown time included (typically need 2-4 hours each)
- [ ] Cancellation terms and force majeure clause
- [ ] Catering exclusivity or BYO allowed
- [ ] Parking: how many spots, validation, shuttle
- [ ] Insurance requirements (usually need event liability)
- [ ] Noise restrictions and time curfews
- [ ] Accessibility: wheelchair, elevators, restrooms

### Vendor Management Template

```yaml
vendors:
  - name: ""
    type: ""  # catering | av | photography | streaming | decor | transport | security
    contact: ""
    phone: ""
    email: ""
    contract_signed: false
    deposit_paid: false
    deposit_amount: 0
    total_cost: 0
    payment_schedule: ""
    cancellation_policy: ""
    insurance_verified: false
    delivery_date: ""
    setup_time_needed: ""
    notes: ""
```

---

## Phase 5: Speaker & Content Management

### Speaker Outreach Template

```
Subject: Speaking at [Event Name] — [Date]

Hi [Name],

We're organizing [Event Name], a [type] event for [audience] on [date] in [location/virtual].

Your work on [specific topic/achievement] is exactly what our attendees need. We'd love you to deliver a [length]-minute [keynote/talk/workshop/panel] on [proposed topic].

What we offer:
- [Fee / travel + accommodation / exposure to X audience]
- Professional recording of your session
- Promotion to our [X]-person audience across [channels]

[X] attendees from companies like [notable names].

Interested? Happy to jump on a quick call this week.

Best,
[Name]
```

### Speaker Prep Kit

Send 4 weeks before event:

```yaml
speaker_kit:
  event_overview:
    name: ""
    date: ""
    venue: ""
    audience_profile: ""
    expected_attendance: 0
    
  session_details:
    title: ""
    format: ""  # keynote | breakout | workshop | panel | fireside
    duration_minutes: 0
    q_and_a_minutes: 0
    time_slot: ""
    room: ""
    
  content_guidelines:
    slide_template_url: ""  # branded template
    slide_deadline: ""  # 1 week before event
    max_slides: 0
    no_sales_pitch: true
    actionable_takeaways: 3  # minimum
    audience_level: ""  # beginner | intermediate | advanced | mixed
    
  logistics:
    arrival_time: ""
    tech_check_time: ""
    green_room_location: ""
    av_setup: ""  # what's provided (clicker, mic type, monitor)
    laptop_compatibility: ""  # HDMI, USB-C, bring own adapter
    recording_consent: true
    
  promotion:
    headshot_needed: true
    bio_word_limit: 100
    social_handles: ""
    promotional_posts_requested: 2  # minimum shares
```

### Agenda Design Principles

1. **Energy management** — high-energy sessions after breaks, reflective sessions after lunch
2. **The 18-minute rule** — no single talk >18 min without interaction (TED model)
3. **Breakout ratio** — for conferences, 60% main stage / 40% breakouts
4. **Networking slots** — schedule 3 structured networking moments (not just "breaks")
5. **Start strong, end strong** — best speakers open and close the day
6. **Buffer time** — add 10 min between sessions (transitions always take longer)
7. **No back-to-back panels** — audience fatigue kills engagement

### Agenda Template (Full-Day Conference)

```
08:00 - 08:45  Registration & Coffee ☕
08:45 - 09:00  Welcome & Housekeeping
09:00 - 09:30  Opening Keynote: [Big Name / Big Idea]
09:30 - 09:45  Transition + Networking Activity #1
09:45 - 10:15  Talk: [Topic A]
10:15 - 10:45  Talk: [Topic B]
10:45 - 11:15  Break + Expo / Sponsor Booths ☕
11:15 - 12:00  Workshop Track A | Workshop Track B | Workshop Track C
12:00 - 13:00  Lunch + Networking Activity #2 🍽️
13:00 - 13:30  Fireside Chat: [Industry Leader]
13:30 - 14:00  Talk: [Topic C]
14:00 - 14:30  Talk: [Topic D]
14:30 - 15:00  Break + Expo ☕
15:00 - 15:45  Panel: [Hot Topic]
15:45 - 16:15  Lightning Talks (5 min x 5 speakers)
16:15 - 16:45  Closing Keynote
16:45 - 17:00  Wrap-up & Announcements
17:00 - 19:00  Happy Hour / After-Party 🎉
```

---

## Phase 6: Registration & Marketing

### Registration Pricing Strategy

```yaml
pricing_tiers:
  super_early_bird:
    discount: 40%
    deadline: "T-3 months"
    purpose: "Validate demand, seed initial registrations"
    
  early_bird:
    discount: 20%
    deadline: "T-6 weeks"
    purpose: "Build momentum, create urgency"
    
  regular:
    discount: 0%
    deadline: "T-1 week"
    purpose: "Standard pricing"
    
  last_minute:
    premium: 10%  # optional
    deadline: "Day of"
    purpose: "Captures procrastinators"
    
  group_discount:
    threshold: 3  # tickets
    discount: 15%
    purpose: "Encourage team attendance"
    
  student_nonprofit:
    discount: 50%
    verification: "edu email or org verification"
```

### Marketing Campaign Timeline

```yaml
marketing_phases:
  awareness:  # T-8 to T-6 weeks
    - Launch event website/landing page
    - Announce on social media (3-5 posts)
    - Email blast to existing list
    - Speaker announcements (1 per week)
    - Partner cross-promotion begins
    
  consideration:  # T-6 to T-3 weeks
    - Share agenda/session details
    - Speaker spotlight posts (interviews, quotes)
    - Early testimonials from past events
    - Retargeting ads on registrants who didn't complete
    - Blog post: "X Reasons to Attend [Event]"
    
  urgency:  # T-3 weeks to T-1 week
    - "Early bird ending" campaign
    - Countdown posts
    - "Only X spots left" (if true)
    - Direct outreach to high-value prospects
    - Reminder email to registered (build excitement)
    
  final_push:  # T-1 week
    - "Last chance" email
    - Social proof: "X people already registered"
    - DM outreach to key targets
    - Logistics email to confirmed attendees
```

### Email Sequence (6 Emails)

1. **Announcement** (T-8 weeks): What, when, why. Early-bird CTA
2. **Speaker reveal** (T-6 weeks): Highlight 2-3 speakers. Social proof
3. **Agenda drop** (T-4 weeks): Full schedule. "Which sessions excite you?"
4. **Early bird ending** (T-3 weeks): Price goes up in X days. Urgency
5. **Final details** (T-1 week): Logistics, what to bring, excitement builder
6. **Day-before** (T-1 day): Reminder, schedule link, parking/wifi info

### Landing Page Must-Haves

- [ ] Clear event name, date, location above the fold
- [ ] 1-sentence value prop: "What you'll walk away with"
- [ ] Speaker headshots + 1-line bios
- [ ] Agenda overview (expandable)
- [ ] Social proof (past attendee quotes, logos of companies attending)
- [ ] Pricing tiers with clear CTA
- [ ] FAQ section (parking, refunds, dress code, recording)
- [ ] Mobile-responsive
- [ ] Countdown timer
- [ ] Video from past event (if applicable)

---

## Phase 7: Sponsorship

### Sponsorship Tier Structure

```yaml
sponsorship_tiers:
  title_sponsor:
    price: ""  # typically 40-60% of total sponsorship goal
    benefits:
      - Logo on all materials (event name: "Powered by [Sponsor]")
      - Keynote slot or fireside chat (10-15 min)
      - Premium booth location
      - Full attendee list (with consent)
      - 10 complimentary tickets
      - Logo on recording/replay
      - Social media mentions (10+)
      - Email feature
    limit: 1
    
  gold:
    price: ""
    benefits:
      - Logo on website and printed materials
      - Breakout session or workshop slot
      - Booth in expo area
      - 5 complimentary tickets
      - Social media mentions (5)
      - Logo on attendee email
    limit: 3
    
  silver:
    price: ""
    benefits:
      - Logo on website
      - Table in expo area
      - 3 complimentary tickets
      - Social media mention (2)
    limit: 5
    
  community:
    price: ""  # or in-kind
    benefits:
      - Logo on website
      - 2 complimentary tickets
      - Social mention (1)
    limit: 10
```

### Sponsor Outreach Email

```
Subject: Sponsorship Opportunity — [Event Name] ([Date])

Hi [Name],

[Event Name] brings together [X] [audience type] on [date] in [location].

Last year: [X attendees], [X% decision-makers], [notable companies].

We have [tier] sponsorship packages from $[low] to $[high], including:
- [Top 3 benefits of relevant tier]

Our attendees match your ICP: [specific overlap].

Happy to send the full sponsorship deck. Quick 15 min this week?

Best,
[Name]
```

### Sponsor ROI Package (Post-Event)

Send within 2 weeks:
- Total attendee count and demographics
- Booth traffic / session attendance numbers
- Social media impressions and mentions
- Photos featuring sponsor branding
- Lead list (with consent) or scan data
- Attendee satisfaction scores
- "Thank you" and early-bird offer for next event

---

## Phase 8: Day-Of Execution

### Run of Show Document

The single most important document. Every staff member gets a copy.

```yaml
run_of_show:
  event: ""
  date: ""
  venue: ""
  
  team_contacts:
    event_lead: {name: "", phone: ""}
    av_tech: {name: "", phone: ""}
    registration: {name: "", phone: ""}
    catering: {name: "", phone: ""}
    venue_contact: {name: "", phone: ""}
    
  schedule:
    - time: "06:00"
      activity: "Team arrives, begin setup"
      owner: ""
      notes: ""
    - time: "07:00"
      activity: "AV check, mic test all rooms"
      owner: ""
      notes: ""
    # ... full schedule with owner and notes for every slot
    
  contingency:
    speaker_no_show: "Backup: [name] on standby. Extend Q&A. Panel becomes fireside."
    av_failure: "Backup laptop loaded. Mobile hotspot ready. Portable speaker in kit."
    low_attendance: "Close off sections. Rearrange to fill front. More interactive format."
    wifi_down: "Mobile hotspots x3. Offline slide copies. Apologize + offer recording."
    medical_emergency: "First aid kit at [location]. Nearest hospital: [name, address]. Call [emergency#]."
    weather_disruption: "Indoor backup plan. Communication plan for attendees."
```

### Emergency Kit Checklist

- [ ] Power strips and extension cords (5+)
- [ ] HDMI, USB-C, DisplayPort adapters (all types)
- [ ] Backup laptop with all presentations
- [ ] Mobile wifi hotspots (2-3)
- [ ] Gaffer tape, duct tape, double-sided tape
- [ ] Markers (whiteboard + permanent)
- [ ] Scissors, box cutter
- [ ] Batteries (AA, AAA)
- [ ] Phone chargers (Lightning, USB-C)
- [ ] First aid kit
- [ ] Breath mints, pain relievers, hand sanitizer
- [ ] Printed attendee list (backup for registration)
- [ ] Cash for tips/emergencies
- [ ] Spare badges and lanyards
- [ ] Bluetooth speaker (backup audio)

### Networking Facilitation Activities

Don't just say "network" — structure it:

1. **Speed networking** — 3 min rounds with prompt cards ("What's your biggest challenge this quarter?")
2. **Birds of a feather** — tables labeled by topic, self-select
3. **Buddy match** — pre-match 2 attendees with complementary profiles, email intro before event
4. **Ask the expert** — speakers available at labeled tables during breaks
5. **Scavenger hunt** — find people matching descriptions on a bingo card (icebreaker)

---

## Phase 9: Virtual & Hybrid Events

### Platform Selection Guide

| Platform | Best For | Max Attendees | Price Range |
|----------|----------|---------------|-------------|
| Zoom Webinar | Simple webinars | 10,000 | $79-6,490/yr |
| StreamYard | Multi-speaker, branded | 1,000 | Free-$99/mo |
| Hopin | Full conferences | 100,000 | Custom |
| Luma | Community events, ticketing | Unlimited | Free-$59/mo |
| Airmeet | Networking-focused | 10,000 | $167+/mo |
| Riverside | High-quality recording | 8 speakers | $24/mo |
| YouTube Live | Broadcast, no interaction | Unlimited | Free |

### Hybrid Event Rules

1. **Virtual is NOT second-class** — dedicated camera angles, chat moderator, virtual MC
2. **Separate virtual agenda** — don't just stream the in-person event; add virtual-only Q&A, breakouts
3. **Tech check doubles** — test in-room AND streaming simultaneously
4. **Chat moderator mandatory** — someone monitoring virtual chat and surfacing questions
5. **On-demand within 24 hours** — virtual attendees expect recordings fast
6. **Pricing** — virtual tickets = 30-50% of in-person (lower, but not free)

### Virtual Engagement Techniques

- **Polls every 10 minutes** — keep attention
- **Chat prompts** — "Drop your city in chat!" at the start
- **Breakout rooms** — 4-6 people, 10 min, specific prompt
- **Live Q&A** — dedicate last 1/3 of session
- **Gamification** — points for participation, prize at end
- **Camera-on culture** — encourage (don't mandate) cameras for workshops

---

## Phase 10: Post-Event Analysis & ROI

### Feedback Survey (Send Within 24 Hours)

Keep it short (5 min max):

1. Overall satisfaction (1-10)
2. Which session was most valuable? (dropdown)
3. Which session was least valuable? (dropdown)
4. How likely to recommend to a colleague? (1-10 NPS)
5. What one thing would you improve?
6. What topics do you want next time?
7. Would you attend again? (Yes / Maybe / No)

### ROI Calculation Framework

```yaml
event_roi:
  costs:
    total_spend: 0
    staff_time_hours: 0
    staff_time_cost: 0  # hours × blended rate
    total_cost: 0  # spend + staff time
    
  direct_revenue:
    ticket_sales: 0
    sponsorship_revenue: 0
    merchandise: 0
    total_direct: 0
    
  pipeline_value:
    leads_generated: 0
    qualified_leads: 0
    average_deal_size: 0
    expected_close_rate: 0
    pipeline_value: 0  # qualified × deal_size
    expected_revenue: 0  # pipeline × close_rate
    
  brand_value:
    social_impressions: 0
    media_mentions: 0
    new_email_subscribers: 0
    content_assets_created: 0  # recordings, blogs, clips
    estimated_content_value: 0  # cost to create equivalent
    
  calculations:
    direct_roi_pct: 0  # (direct_revenue - total_cost) / total_cost × 100
    pipeline_roi_pct: 0  # (expected_revenue - total_cost) / total_cost × 100
    cost_per_lead: 0  # total_cost / leads_generated
    cost_per_attendee: 0  # total_cost / attendees
    nps_score: 0
    
  verdict: ""  # repeat | modify | kill
  # Repeat: ROI > 200% or NPS > 50
  # Modify: ROI 50-200% or NPS 20-50
  # Kill: ROI < 50% AND NPS < 20
```

### Post-Event Content Strategy

Maximize the long tail value of your event:

1. **Day 1-2**: Thank you email + survey + photos
2. **Day 3-5**: Recording links (gated = lead gen)
3. **Week 1**: Blog recap ("Top 5 Takeaways from [Event]")
4. **Week 2**: Speaker highlight clips (30-60 sec for social)
5. **Week 3**: Full session recordings released (drip, not all at once)
6. **Month 1**: Ebook/report compiled from session content
7. **Month 2**: Case study from attendee success story
8. **Ongoing**: Repurpose quotes, stats, clips for 3-6 months

### Lessons Learned Template

```yaml
post_mortem:
  event: ""
  date: ""
  attendees: 0
  nps: 0
  
  what_worked:
    - ""
    
  what_didnt:
    - ""
    
  surprises:
    - ""
    
  vendor_feedback:
    - vendor: ""
      rating: "/5"
      rebook: true  # would use again?
      notes: ""
      
  budget_vs_actual:
    budgeted: 0
    actual: 0
    variance_pct: 0
    biggest_overruns: []
    biggest_savings: []
    
  next_time:
    keep: []
    change: []
    add: []
    remove: []
```

---

## Phase 11: Event Series & Scaling

### Building a Recurring Event Brand

1. **Consistent naming** — "[Brand] Summit 2026", "[Brand] Meetup #14"
2. **Monthly cadence for meetups** — same day/time (e.g., "First Thursday")
3. **Annual flagship** — one big event per year, smaller events feed into it
4. **Content flywheel** — each event produces content that markets the next
5. **Community** — create a year-round community (Slack/Discord) between events
6. **Alumni pricing** — past attendees get early access and discounts

### Scaling Checklist

- [ ] Documented SOPs for every role
- [ ] Vendor relationships established (repeat = discounts)
- [ ] Registration system handles volume
- [ ] Volunteer/staff training program
- [ ] Sponsor renewal process (12 months ahead)
- [ ] Content library from past events
- [ ] Budget template refined from actuals
- [ ] NPS trending upward event over event

---

## Phase 12: Industry-Specific Guides

### Tech/SaaS Events
- Focus: Product demos, developer workshops, API hackathons
- Unique: Offer wifi and power at every seat. Developer swag (stickers, tees). Live coding demos.
- Sponsorship angle: "Reach X developers building with [technology]"

### Professional Services (Legal, Consulting, Finance)
- Focus: CLE/CPE credits, roundtable discussions, case study presentations
- Unique: Formal networking (no icebreaker games). Name badges with titles. Printed agendas.
- Sponsorship angle: "Position your firm in front of X decision-makers"

### Healthcare
- Focus: CME credits, compliance workshops, patient outcome data
- Unique: Strict pharma sponsorship rules (Sunshine Act). No gifts >$100. Disclosure requirements.
- Sponsorship angle: Work through compliance-approved channels only

### Construction / Manufacturing
- Focus: Site visits, equipment demos, safety workshops, trade certifications
- Unique: PPE requirements for site visits. Outdoor contingency plans. Hands-on format preferred.
- Sponsorship angle: "Demo your equipment to X contractors/engineers"

### Real Estate
- Focus: Market outlook panels, deal-making networking, property tours
- Unique: Evening cocktail format works best. Bring listings/deal sheets. Intimate roundtables (20-30).
- Sponsorship angle: "Connect with X active investors/developers"

---

## Scoring & Quality Check

### Event Readiness Score (Pre-Event)

Rate 1-5 before proceeding:

| Dimension | Score |
|-----------|-------|
| Venue/platform confirmed and tested | /5 |
| Speakers confirmed with content submitted | /5 |
| Registration open with marketing active | /5 |
| Budget tracked with <10% unknowns | /5 |
| Run-of-show document complete | /5 |
| Team briefed on roles | /5 |
| Contingency plans documented | /5 |
| Tech rehearsal completed | /5 |
| **Total** | **/40** |

**35+** = Go. **25-34** = Fix gaps this week. **<25** = Postpone or simplify.

---

## Natural Language Commands

- "Plan a [type] event for [audience] on [date]"
- "Create a budget for a [size]-person [type] event"
- "Build an event timeline for [date]"
- "Design the agenda for a [duration] [type] event"
- "Write a speaker outreach email for [name] about [topic]"
- "Create a sponsorship deck for [event]"
- "Build a marketing campaign for [event]"
- "Calculate ROI for [event] — [costs] spent, [results] achieved"
- "Create a run-of-show for [event]"
- "Write a post-event survey for [event]"
- "Compare venues: [venue A] vs [venue B]"
- "Plan a webinar on [topic] in [timeframe]"

---

## 中文说明

# Event Planner Pro 🎪

完整的活动策划与执行系统。涵盖从小型工作坊到 5,000+ 人会议的各类活动类型。商业级方法论，配有模板、预算、时间线与 ROI 衡量。

---

## 阶段 1：活动策略与概念

### 快速活动评估

当被要求策划活动时，收集以下信息：

```yaml
event_brief:
  name: ""
  type: ""  # conference | webinar | workshop | networking | trade_show | product_launch | corporate | fundraiser | retreat
  purpose: ""  # lead_gen | brand_awareness | education | community | sales | internal_alignment | celebration
  target_audience: ""
  expected_attendees: 0
  date_range: ""  # preferred dates or flexibility
  budget_range: ""  # total budget or per-attendee target
  format: ""  # in_person | virtual | hybrid
  success_metrics: []  # what does success look like?
  constraints: []  # venue locked, date fixed, sponsor requirements, etc.
```

### 活动类型决策矩阵

| 类型 | 最适合 | 典型规模 | 筹备周期 | 人均预算 |
|------|----------|-------------|-----------|--------------|
| 网络研讨会 | 获客、思想领导力 | 50-500 | 2-4 周 | $5-20 |
| 工作坊 | 深度技能传递、高端定位 | 10-50 | 4-8 周 | $100-500 |
| 社交活动 | 关系建立、社区 | 30-200 | 3-6 周 | $30-100 |
| 会议 | 品牌权威、多主题内容 | 200-5000+ | 3-12 个月 | $200-800 |
| 产品发布 | 造势、媒体、销售管道 | 50-500 | 6-12 周 | $150-1000 |
| 展会（展位） | 行业曝光、线索 | 不适用 | 8-16 周 | 总计 $5K-50K |
| 企业/内部 | 协同、文化、培训 | 20-500 | 4-8 周 | $100-400 |
| 募捐活动 | 捐款、捐赠者培育 | 50-500 | 8-16 周 | $150-500 |
| 团建静修 | 团队凝聚、战略 | 10-50 | 6-12 周 | $500-2000 |

### 目的 → 形式 映射

- **获客** → 网络研讨会（漏斗顶端）+ 工作坊（漏斗底端）
- **品牌权威** → 会议或在他人活动上演讲
- **加速销售** → 为 10-20 位潜客举办小型晚宴/圆桌
- **社区建设** → 每月聚会系列 + 年度峰会
- **教育** → 带认证的工作坊系列
- **内部协同** → 异地静修 + 季度全员大会

---

## 阶段 2：预算规划

### 预算模板

```yaml
event_budget:
  name: ""
  total_budget: 0
  contingency_pct: 15  # always include 15% buffer
  
  venue:
    rental: 0
    insurance: 0
    security: 0
    permits: 0
    subtotal: 0
  
  food_beverage:
    catering: 0
    beverages: 0
    special_dietary: 0
    service_staff: 0
    subtotal: 0
  
  technology:
    av_equipment: 0
    streaming_platform: 0  # for virtual/hybrid
    event_app: 0
    wifi_upgrade: 0
    recording: 0
    subtotal: 0
  
  marketing:
    design_branding: 0
    paid_ads: 0
    email_platform: 0
    printed_materials: 0
    signage: 0
    photography_video: 0
    subtotal: 0
  
  speakers:
    fees: 0
    travel: 0
    accommodation: 0
    gifts: 0
    subtotal: 0
  
  logistics:
    staff_travel: 0
    shipping: 0
    swag_gifts: 0
    badges_lanyards: 0
    decorations: 0
    transportation: 0
    subtotal: 0
  
  contingency: 0  # 15% of total
  grand_total: 0

  revenue:
    ticket_sales: 0
    sponsorships: 0
    exhibitor_fees: 0
    merchandise: 0
    total_revenue: 0
  
  net_cost: 0  # grand_total - total_revenue
  cost_per_attendee: 0
```

### 按活动类型划分的预算分配规则

| 类型 | 场地 | 餐饮 | 技术 | 营销 | 演讲者 | 后勤 |
|------|-------|-----|------|-----------|----------|-----------|
| 会议 | 25% | 20% | 15% | 20% | 10% | 10% |
| 网络研讨会 | 0% | 0% | 40% | 35% | 15% | 10% |
| 工作坊 | 20% | 15% | 10% | 25% | 20% | 10% |
| 社交活动 | 30% | 30% | 5% | 20% | 5% | 10% |
| 产品发布 | 20% | 15% | 20% | 25% | 5% | 15% |
| 展会 | 40% | 10% | 15% | 20% | 0% | 15% |

### 削减成本策略（预算紧张时）

1. **场地** → 使用联合办公空间、大学礼堂、合作伙伴办公室
2. **演讲者** → 小型活动中以曝光/内容互换代替付费
3. **餐饮** → 仅早餐/午餐（无晚餐）、饮品券代替无限畅饮
4. **营销** → 借助演讲者的受众、合作伙伴交叉推广
5. **技术** → 100 人以下使用免费档（StreamYard、Zoom、Luma）
6. **周边赠品** → 数字周边礼包（电子书、模板、折扣码）代替实物

---

## 阶段 3：时间线与项目计划

### 主时间线模板

根据活动类型调整筹备周期。会议 = 6-12 个月。网络研讨会 = 2-4 周。

```yaml
timeline:
  t_minus_6_months:
    - Define event concept, goals, success metrics
    - Set budget and get approval
    - Book venue (in-person) or select platform (virtual)
    - Identify keynote speakers, begin outreach
    - Create event brand (name, logo, color scheme, tagline)
    
  t_minus_4_months:
    - Confirm speakers and session topics
    - Launch event website/landing page
    - Open early-bird registration
    - Begin sponsor outreach (sponsorship deck ready)
    - Book AV, catering, photographer
    
  t_minus_2_months:
    - Finalize agenda and schedule
    - Launch marketing campaign (email, social, ads)
    - Send speaker prep kits (guidelines, templates, deadlines)
    - Confirm all vendor contracts
    - Set up registration/ticketing system
    - Plan networking activities
    
  t_minus_1_month:
    - Close early-bird pricing
    - Send attendee pre-event survey
    - Finalize run-of-show document
    - Brief all staff on roles and responsibilities
    - Test all technology (streaming, mics, slides)
    - Prepare attendee welcome materials
    
  t_minus_1_week:
    - Final headcount to caterer
    - Print badges, signage, materials
    - Load all presentations into master deck
    - Run full tech rehearsal
    - Send attendee reminder with logistics
    - Prepare emergency kit (adapters, tape, markers, batteries, meds)
    
  t_minus_1_day:
    - Venue walkthrough with team
    - Set up registration desk, signage, AV
    - Test wifi under load
    - Charge all devices
    - Pre-position water, snacks in speaker rooms
    - Team dinner / final briefing
    
  event_day:
    - Arrive 2 hours early
    - Registration desk open 1 hour before
    - Run-of-show doc in every staff member's hands
    - Photographer capturing key moments
    - Live social media coverage
    - Monitor and fix issues in real time
    - Collect feedback (paper cards or app)
    
  post_event:
    - day_1: Thank you emails to attendees, speakers, sponsors
    - day_2: Share photos and recording links
    - day_3: Send feedback survey
    - week_1: Analyze survey results, calculate ROI
    - week_2: Debrief with team, document lessons learned
    - week_3: Follow up on leads generated
    - month_1: Publish recap content (blog, video, social)
```

### 网络研讨会专用快速时间线（2-4 周）

```yaml
webinar_timeline:
  week_1:
    - Define topic, title, speaker(s)
    - Create landing page with registration form
    - Write 3-email invite sequence
    - Schedule social posts (5-8 posts)
    - Set up streaming platform (test audio/video)
    
  week_2:
    - Send invite email #1 (announcement)
    - Speaker prep call (align on content, Q&A format)
    - Create slide deck template
    - Send invite email #2 (value hook)
    - Partner cross-promotion (ask speakers to share)
    
  week_3:
    - Slides finalized
    - Full dry run with speaker(s)
    - Send invite email #3 (urgency/last chance)
    - Prepare follow-up email sequence (recording, CTA)
    - Set up polls/Q&A in platform
    
  webinar_day:
    - Test 30 min before go-live
    - Start recording
    - Moderator manages Q&A
    - Drop CTA in chat at midpoint and end
    - Thank everyone, announce next event
    
  post_webinar:
    - Send recording within 24 hours
    - Send follow-up #1 (recording + resource) — day 1
    - Send follow-up #2 (CTA/offer) — day 3
    - Send follow-up #3 (case study/social proof) — day 7
    - Add registrants to nurture sequence
```

---

## 阶段 4：场地与供应商管理

### 场地选择评分表（线下）

为每个场地打 1-5 分：

| 标准 | 权重 | 得分 | 加权 |
|-----------|--------|-------|----------|
| 容量匹配（含 20% 缓冲） | 5 | /5 | /25 |
| 位置可达性（公共交通、停车、机场） | 4 | /5 | /20 |
| 内置 AV 能力 | 4 | /5 | /20 |
| WiFi 容量（询问：最大并发设备数） | 4 | /5 | /20 |
| 餐饮选项（内部或灵活） | 3 | /5 | /15 |
| 可用分会场 | 3 | /5 | /15 |
| 自然采光 | 2 | /5 | /10 |
| 品牌契合度（氛围与活动相符） | 2 | /5 | /10 |
| 取消/改期政策 | 3 | /5 | /15 |
| **总计** | | | **/150** |

**阈值：** 110+ = 预订。80-109 = 协商改进。<80 = 继续寻找。

### 场地合同清单

- [ ] 确认容量（落座 vs 站立 vs 课堂式）
- [ ] WiFi 规格：带宽、最大设备数、密码分发
- [ ] AV：投影仪、屏幕、麦克风（几个无线？）、音响系统
- [ ] 电源：插座位置、延长线政策、发电机备份
- [ ] 包含布置/撤场时间（通常各需 2-4 小时）
- [ ] 取消条款与不可抗力条款
- [ ] 餐饮独家或允许自带
- [ ] 停车：车位数量、验证、班车
- [ ] 保险要求（通常需要活动责任险）
- [ ] 噪音限制与时间宵禁
- [ ] 无障碍设施：轮椅、电梯、卫生间

### 供应商管理模板

```yaml
vendors:
  - name: ""
    type: ""  # catering | av | photography | streaming | decor | transport | security
    contact: ""
    phone: ""
    email: ""
    contract_signed: false
    deposit_paid: false
    deposit_amount: 0
    total_cost: 0
    payment_schedule: ""
    cancellation_policy: ""
    insurance_verified: false
    delivery_date: ""
    setup_time_needed: ""
    notes: ""
```

---

## 阶段 5：演讲者与内容管理

### 演讲者外联模板

```
Subject: Speaking at [Event Name] — [Date]

Hi [Name],

We're organizing [Event Name], a [type] event for [audience] on [date] in [location/virtual].

Your work on [specific topic/achievement] is exactly what our attendees need. We'd love you to deliver a [length]-minute [keynote/talk/workshop/panel] on [proposed topic].

What we offer:
- [Fee / travel + accommodation / exposure to X audience]
- Professional recording of your session
- Promotion to our [X]-person audience across [channels]

[X] attendees from companies like [notable names].

Interested? Happy to jump on a quick call this week.

Best,
[Name]
```

### 演讲者准备包

活动前 4 周发送：

```yaml
speaker_kit:
  event_overview:
    name: ""
    date: ""
    venue: ""
    audience_profile: ""
    expected_attendance: 0
    
  session_details:
    title: ""
    format: ""  # keynote | breakout | workshop | panel | fireside
    duration_minutes: 0
    q_and_a_minutes: 0
    time_slot: ""
    room: ""
    
  content_guidelines:
    slide_template_url: ""  # branded template
    slide_deadline: ""  # 1 week before event
    max_slides: 0
    no_sales_pitch: true
    actionable_takeaways: 3  # minimum
    audience_level: ""  # beginner | intermediate | advanced | mixed
    
  logistics:
    arrival_time: ""
    tech_check_time: ""
    green_room_location: ""
    av_setup: ""  # what's provided (clicker, mic type, monitor)
    laptop_compatibility: ""  # HDMI, USB-C, bring own adapter
    recording_consent: true
    
  promotion:
    headshot_needed: true
    bio_word_limit: 100
    social_handles: ""
    promotional_posts_requested: 2  # minimum shares
```

### 议程设计原则

1. **精力管理** —— 高能量环节安排在休息后，反思性环节安排在午餐后
2. **18 分钟法则** —— 单场演讲不超过 18 分钟而无互动（TED 模式）
3. **分会场比例** —— 会议中，60% 主舞台 / 40% 分会场
4. **社交时段** —— 安排 3 个结构化社交时刻（不只是"休息"）
5. **强开强收** —— 最好的演讲者开场和收尾全天活动
6. **缓冲时间** —— 环节之间增加 10 分钟（过渡总是比预期更久）
7. **避免连续小组讨论** —— 受众疲劳会扼杀参与度

### 议程模板（全天会议）

```
08:00 - 08:45  Registration & Coffee ☕
08:45 - 09:00  Welcome & Housekeeping
09:00 - 09:30  Opening Keynote: [Big Name / Big Idea]
09:30 - 09:45  Transition + Networking Activity #1
09:45 - 10:15  Talk: [Topic A]
10:15 - 10:45  Talk: [Topic B]
10:45 - 11:15  Break + Expo / Sponsor Booths ☕
11:15 - 12:00  Workshop Track A | Workshop Track B | Workshop Track C
12:00 - 13:00  Lunch + Networking Activity #2 🍽️
13:00 - 13:30  Fireside Chat: [Industry Leader]
13:30 - 14:00  Talk: [Topic C]
14:00 - 14:30  Talk: [Topic D]
14:30 - 15:00  Break + Expo ☕
15:00 - 15:45  Panel: [Hot Topic]
15:45 - 16:15  Lightning Talks (5 min x 5 speakers)
16:15 - 16:45  Closing Keynote
16:45 - 17:00  Wrap-up & Announcements
17:00 - 19:00  Happy Hour / After-Party 🎉
```

---

## 阶段 6：报名与营销

### 报名定价策略

```yaml
pricing_tiers:
  super_early_bird:
    discount: 40%
    deadline: "T-3 months"
    purpose: "Validate demand, seed initial registrations"
    
  early_bird:
    discount: 20%
    deadline: "T-6 weeks"
    purpose: "Build momentum, create urgency"
    
  regular:
    discount: 0%
    deadline: "T-1 week"
    purpose: "Standard pricing"
    
  last_minute:
    premium: 10%  # optional
    deadline: "Day of"
    purpose: "Captures procrastinators"
    
  group_discount:
    threshold: 3  # tickets
    discount: 15%
    purpose: "Encourage team attendance"
    
  student_nonprofit:
    discount: 50%
    verification: "edu email or org verification"
```

### 营销活动时间线

```yaml
marketing_phases:
  awareness:  # T-8 to T-6 weeks
    - Launch event website/landing page
    - Announce on social media (3-5 posts)
    - Email blast to existing list
    - Speaker announcements (1 per week)
    - Partner cross-promotion begins
    
  consideration:  # T-6 to T-3 weeks
    - Share agenda/session details
    - Speaker spotlight posts (interviews, quotes)
    - Early testimonials from past events
    - Retargeting ads on registrants who didn't complete
    - Blog post: "X Reasons to Attend [Event]"
    
  urgency:  # T-3 weeks to T-1 week
    - "Early bird ending" campaign
    - Countdown posts
    - "Only X spots left" (if true)
    - Direct outreach to high-value prospects
    - Reminder email to registered (build excitement)
    
  final_push:  # T-1 week
    - "Last chance" email
    - Social proof: "X people already registered"
    - DM outreach to key targets
    - Logistics email to confirmed attendees
```

### 邮件序列（6 封邮件）

1. **公告**（T-8 周）：是什么、何时、为何。早鸟 CTA
2. **演讲者揭晓**（T-6 周）：重点介绍 2-3 位演讲者。社会证明
3. **议程发布**（T-4 周）：完整日程。"哪些环节让你兴奋？"
4. **早鸟即将结束**（T-3 周）：价格将在 X 天后上调。紧迫感
5. **最终细节**（T-1 周）：后勤、需携带物品、调动兴奋感
6. **前一天**（T-1 天）：提醒、日程链接、停车/WiFi 信息

### 落地页必备要素

- [ ] 首屏清晰展示活动名称、日期、地点
- [ ] 一句话价值主张："你将带走什么"
- [ ] 演讲者头像 + 一行简介
- [ ] 议程概览（可展开）
- [ ] 社会证明（往届参会者评价、参会公司 logo）
- [ ] 带清晰 CTA 的价格档位
- [ ] FAQ 部分（停车、退款、着装要求、录像）
- [ ] 移动端自适应
- [ ] 倒计时器
- [ ] 往届活动视频（如适用）

---

## 阶段 7：赞助

### 赞助档位结构

```yaml
sponsorship_tiers:
  title_sponsor:
    price: ""  # typically 40-60% of total sponsorship goal
    benefits:
      - Logo on all materials (event name: "Powered by [Sponsor]")
      - Keynote slot or fireside chat (10-15 min)
      - Premium booth location
      - Full attendee list (with consent)
      - 10 complimentary tickets
      - Logo on recording/replay
      - Social media mentions (10+)
      - Email feature
    limit: 1
    
  gold:
    price: ""
    benefits:
      - Logo on website and printed materials
      - Breakout session or workshop slot
      - Booth in expo area
      - 5 complimentary tickets
      - Social media mentions (5)
      - Logo on attendee email
    limit: 3
    
  silver:
    price: ""
    benefits:
      - Logo on website
      - Table in expo area
      - 3 complimentary tickets
      - Social media mention (2)
    limit: 5
    
  community:
    price: ""  # or in-kind
    benefits:
      - Logo on website
      - 2 complimentary tickets
      - Social mention (1)
    limit: 10
```

### 赞助商外联邮件

```
Subject: Sponsorship Opportunity — [Event Name] ([Date])

Hi [Name],

[Event Name] brings together [X] [audience type] on [date] in [location].

Last year: [X attendees], [X% decision-makers], [notable companies].

We have [tier] sponsorship packages from $[low] to $[high], including:
- [Top 3 benefits of relevant tier]

Our attendees match your ICP: [specific overlap].

Happy to send the full sponsorship deck. Quick 15 min this week?

Best,
[Name]
```

### 赞助商 ROI 包（活动后）

2 周内发送：
- 参会总人数与人口画像
- 展位流量 / 环节出席人数
- 社交媒体曝光量与提及量
- 含赞助商品牌的照片
- 线索名单（已获同意）或扫码数据
- 参会者满意度评分
- "感谢"以及下届活动的早鸟优惠

---

## 阶段 8：当天执行

### 流程脚本（Run of Show）文档

最重要的一份文档。每位工作人员都拿到一份副本。

```yaml
run_of_show:
  event: ""
  date: ""
  venue: ""
  
  team_contacts:
    event_lead: {name: "", phone: ""}
    av_tech: {name: "", phone: ""}
    registration: {name: "", phone: ""}
    catering: {name: "", phone: ""}
    venue_contact: {name: "", phone: ""}
    
  schedule:
    - time: "06:00"
      activity: "Team arrives, begin setup"
      owner: ""
      notes: ""
    - time: "07:00"
      activity: "AV check, mic test all rooms"
      owner: ""
      notes: ""
    # ... full schedule with owner and notes for every slot
    
  contingency:
    speaker_no_show: "Backup: [name] on standby. Extend Q&A. Panel becomes fireside."
    av_failure: "Backup laptop loaded. Mobile hotspot ready. Portable speaker in kit."
    low_attendance: "Close off sections. Rearrange to fill front. More interactive format."
    wifi_down: "Mobile hotspots x3. Offline slide copies. Apologize + offer recording."
    medical_emergency: "First aid kit at [location]. Nearest hospital: [name, address]. Call [emergency#]."
    weather_disruption: "Indoor backup plan. Communication plan for attendees."
```

### 应急包清单

- [ ] 插线板与延长线（5 个以上）
- [ ] HDMI、USB-C、DisplayPort 转接头（各种类型）
- [ ] 装有所有演示文稿的备用笔记本
- [ ] 移动 WiFi 热点（2-3 个）
- [ ] 布基胶带、强力胶带、双面胶
- [ ] 马克笔（白板笔 + 永久笔）
- [ ] 剪刀、美工刀
- [ ] 电池（AA、AAA）
- [ ] 手机充电器（Lightning、USB-C）
- [ ] 急救包
- [ ] 口气清新糖、止痛药、免洗洗手液
- [ ] 打印的参会者名单（报名的备份）
- [ ] 用于小费/应急的现金
- [ ] 备用胸牌和挂绳
- [ ] 蓝牙音箱（备用音频）

### 社交破冰活动

不要只说"去社交"——把它结构化：

1. **快速社交** —— 3 分钟一轮，配提示卡（"本季度你最大的挑战是什么？"）
2. **同好分组** —— 桌子按主题标注，自由选择
3. **伙伴配对** —— 提前为画像互补的两位参会者配对，活动前发邮件引荐
4. **请教专家** —— 休息时演讲者在标注的桌子旁待命
5. **寻宝游戏** —— 在宾果卡上找到符合描述的人（破冰）

---

## 阶段 9：线上与混合活动

### 平台选择指南

| 平台 | 最适合 | 最大参会人数 | 价格区间 |
|----------|----------|---------------|-------------|
| Zoom Webinar | 简单网络研讨会 | 10,000 | $79-6,490/yr |
| StreamYard | 多演讲者、品牌化 | 1,000 | Free-$99/mo |
| Hopin | 完整会议 | 100,000 | Custom |
| Luma | 社区活动、票务 | Unlimited | Free-$59/mo |
| Airmeet | 偏重社交 | 10,000 | $167+/mo |
| Riverside | 高质量录制 | 8 speakers | $24/mo |
| YouTube Live | 直播、无互动 | Unlimited | Free |

### 混合活动规则

1. **线上参会者绝非二等** —— 专属机位、聊天主持人、虚拟主持人
2. **独立的线上议程** —— 不要只是直播线下活动；增加仅线上的问答、分会场
3. **技术检查翻倍** —— 同时测试现场与直播
4. **聊天主持人必备** —— 安排人监控线上聊天并呈现问题
5. **24 小时内提供点播** —— 线上参会者期待快速拿到录像
6. **定价** —— 线上门票 = 线下的 30-50%（更低，但并非免费）

### 线上互动技巧

- **每 10 分钟一次投票** —— 保持注意力
- **聊天提示** —— 开场时"把你所在的城市打在聊天框！"
- **分组讨论室** —— 4-6 人，10 分钟，特定提示
- **现场问答** —— 留出环节最后三分之一
- **游戏化** —— 参与积分，结束时发奖
- **开摄像头文化** —— 工作坊鼓励（不强制）开摄像头

---

## 阶段 10：活动后分析与 ROI

### 反馈问卷（24 小时内发送）

保持简短（最多 5 分钟）：

1. 整体满意度（1-10）
2. 哪个环节最有价值？（下拉选择）
3. 哪个环节最没价值？（下拉选择）
4. 向同事推荐的可能性有多大？（1-10 NPS）
5. 你最想改进的一件事是什么？
6. 下次你想要哪些主题？
7. 你会再次参加吗？（会 / 也许 / 不会）

### ROI 计算框架

```yaml
event_roi:
  costs:
    total_spend: 0
    staff_time_hours: 0
    staff_time_cost: 0  # hours × blended rate
    total_cost: 0  # spend + staff time
    
  direct_revenue:
    ticket_sales: 0
    sponsorship_revenue: 0
    merchandise: 0
    total_direct: 0
    
  pipeline_value:
    leads_generated: 0
    qualified_leads: 0
    average_deal_size: 0
    expected_close_rate: 0
    pipeline_value: 0  # qualified × deal_size
    expected_revenue: 0  # pipeline × close_rate
    
  brand_value:
    social_impressions: 0
    media_mentions: 0
    new_email_subscribers: 0
    content_assets_created: 0  # recordings, blogs, clips
    estimated_content_value: 0  # cost to create equivalent
    
  calculations:
    direct_roi_pct: 0  # (direct_revenue - total_cost) / total_cost × 100
    pipeline_roi_pct: 0  # (expected_revenue - total_cost) / total_cost × 100
    cost_per_lead: 0  # total_cost / leads_generated
    cost_per_attendee: 0  # total_cost / attendees
    nps_score: 0
    
  verdict: ""  # repeat | modify | kill
  # Repeat: ROI > 200% or NPS > 50
  # Modify: ROI 50-200% or NPS 20-50
  # Kill: ROI < 50% AND NPS < 20
```

### 活动后内容策略

最大化活动的长尾价值：

1. **第 1-2 天**：感谢邮件 + 问卷 + 照片
2. **第 3-5 天**：录像链接（设门槛 = 获客）
3. **第 1 周**：博客回顾（"[活动] 五大要点"）
4. **第 2 周**：演讲者精彩片段（30-60 秒用于社交）
5. **第 3 周**：发布完整环节录像（滴灌式，而非一次性）
6. **第 1 个月**：从环节内容编纂电子书/报告
7. **第 2 个月**：基于参会者成功故事的案例研究
8. **持续**：把金句、数据、片段在 3-6 个月内反复利用

### 经验教训模板

```yaml
post_mortem:
  event: ""
  date: ""
  attendees: 0
  nps: 0
  
  what_worked:
    - ""
    
  what_didnt:
    - ""
    
  surprises:
    - ""
    
  vendor_feedback:
    - vendor: ""
      rating: "/5"
      rebook: true  # would use again?
      notes: ""
      
  budget_vs_actual:
    budgeted: 0
    actual: 0
    variance_pct: 0
    biggest_overruns: []
    biggest_savings: []
    
  next_time:
    keep: []
    change: []
    add: []
    remove: []
```

---

## 阶段 11：活动系列与规模化

### 打造可复现的活动品牌

1. **统一命名** —— "[Brand] Summit 2026"、"[Brand] Meetup #14"
2. **聚会保持每月节奏** —— 同一天/同一时间（如"每月第一个周四"）
3. **年度旗舰** —— 每年一次大型活动，小型活动为其引流
4. **内容飞轮** —— 每场活动产出的内容用于推广下一场
5. **社区** —— 在活动之间建立全年社区（Slack/Discord）
6. **老用户定价** —— 往届参会者享有抢先权与折扣

### 规模化清单

- [ ] 每个角色都有文档化的 SOP
- [ ] 已建立供应商关系（复用 = 折扣）
- [ ] 报名系统能应对流量
- [ ] 志愿者/员工培训计划
- [ ] 赞助商续约流程（提前 12 个月）
- [ ] 往届活动的内容库
- [ ] 预算模板已根据实际数据完善
- [ ] NPS 一届比一届上升

---

## 阶段 12：特定行业指南

### 科技/SaaS 活动
- 重点：产品演示、开发者工作坊、API 黑客松
- 独特之处：每个座位都提供 WiFi 和电源。开发者周边（贴纸、T 恤）。现场编程演示。
- 赞助切入点："触达 X 名基于 [technology] 开发的开发者"

### 专业服务（法律、咨询、金融）
- 重点：CLE/CPE 学分、圆桌讨论、案例研究演示
- 独特之处：正式社交（无破冰游戏）。带职称的胸牌。打印的议程。
- 赞助切入点："让你的公司出现在 X 名决策者面前"

### 医疗健康
- 重点：CME 学分、合规工作坊、患者结局数据
- 独特之处：严格的药企赞助规则（阳光法案）。礼品不得超过 $100。披露要求。
- 赞助切入点：仅通过合规批准的渠道开展

### 建筑 / 制造
- 重点：现场参观、设备演示、安全工作坊、行业认证
- 独特之处：现场参观需配备 PPE。室外应急方案。偏好动手实操形式。
- 赞助切入点："向 X 名承包商/工程师演示你的设备"

### 房地产
- 重点：市场展望小组、达成交易的社交、物业参观
- 独特之处：晚间鸡尾酒会形式效果最佳。带上房源/交易清单。小型圆桌（20-30 人）。
- 赞助切入点："与 X 名活跃投资者/开发商建立联系"

---

## 评分与质量检查

### 活动就绪度评分（活动前）

在推进之前打 1-5 分：

| 维度 | 得分 |
|-----------|-------|
| 场地/平台已确认并测试 | /5 |
| 演讲者已确认并提交内容 | /5 |
| 报名已开放且营销在进行 | /5 |
| 预算已追踪，未知项 <10% | /5 |
| 流程脚本文档已完成 | /5 |
| 团队已就角色完成简报 | /5 |
| 应急方案已文档化 | /5 |
| 技术彩排已完成 | /5 |
| **总计** | **/40** |

**35+** = 推进。**25-34** = 本周补齐缺口。**<25** = 推迟或简化。

---

## 自然语言指令

- "Plan a [type] event for [audience] on [date]"
- "Create a budget for a [size]-person [type] event"
- "Build an event timeline for [date]"
- "Design the agenda for a [duration] [type] event"
- "Write a speaker outreach email for [name] about [topic]"
- "Create a sponsorship deck for [event]"
- "Build a marketing campaign for [event]"
- "Calculate ROI for [event] — [costs] spent, [results] achieved"
- "Create a run-of-show for [event]"
- "Write a post-event survey for [event]"
- "Compare venues: [venue A] vs [venue B]"
- "Plan a webinar on [topic] in [timeframe]"
