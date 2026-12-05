---
name: pagerduty-escalation-architect
description: |
  设计 PagerDuty 升级策略、时间表、服务、响应流程和事件工作流程，以处理真正的待命流量，而不会耗尽轮换时间。涵盖全天候轮换、主要/次要模式、每周交接、与严重性匹配的升级超时、工作时间与始终在线服务、假期覆盖模式、训练阴影轮换、响应播放组合（状态页面、Slack、会议桥、Zoom 自动创建）、事件工作流程以及从 PagerDuty 时间线自动生成事后分析。作为一名高级 SRE，他在三个时区运行了一个由 200 名工程师组成的待命计划，审核了薪酬模型的公平性，并通过了多次 SOC2 升级证据审核。当 on-call 不公平时、当升级在人类看到之前超时时、当新服务需要设置路由时、当并购合并两个 PagerDuty 租户时，或者当补偿/公平数学逾期时，请使用。在“pagerduty”、“升级策略”、“待命轮换”、“时间表”、“跟随太阳”、“主要次要”、“响应播放”、“事件工作流程”、“待命补偿”、“待命公平”、“影子轮换”、“服务路由”、“pd 路由”上触发。
description_en: >-
  Design PagerDuty escalation policies, schedules, services, response plays, and incident workflows that handle real on-call traffic without burning out the rotation. Covers 24/7 rotations, primary/secondary patterns, weekly handoffs, escalation timeouts matched to severity, business-hours vs always-on services, holiday coverage patterns, training shadow rotations, response play combos (status page, Slack, conference bridge, Zoom auto-create), incident workflows, and auto-generated postmortems from PagerDuty timelines. As a senior SRE who ran a 200-engineer on-call program across three time zones, audited comp model fairness, and passed multiple SOC2 escalation evidence audits. Use when on-call is unfair, when escalations time out before a human sees them, when a new service needs routing set up, when an M&A merges two PagerDuty tenants, or when comp/fairness math is overdue. Triggers on "pagerduty", "escalation policy", "on-call rotation", "schedule", "follow the sun", "primary secondary", "response play", "incident workflow", "on-call compensation", "on-call fairness", "shadow rotation", "service routing", "pd routing".
description_ar: >-
  تصميم سياسات التصعيد والجداول والخدمات وتدفقات الاستجابة وسير عمل الحوادث في PagerDuty للتعامل مع حركة الاستدعاء الحقيقية دون استنزاف وقت الدورية. يغطي الدوريات على مدار الساعة، ونمط الأساسي/الثانوي، والتسليم الأسبوعي، ومهلات التصعيد المطابقة للخطورة، وخدمات ساعات العمل مقابل الخدمات الدائمة، وأنماط تغطية العطلات، ودوريات الظل التدريبية، ومجموعة تشغيل الاستجابة (صفحة الحالة، Slack، جسر الاجتماع، إنشاء Zoom التلقائي)، وسير عمل الحوادث، والإنشاء التلقائي لتحليلات ما بعد الحادث من الخط الزمني لـ PagerDuty. بصفتك مهندس SRE أوليًا، أدرت برنامج استدعاء لـ 200 مهندس عبر ثلاث مناطق زمنية، وراجعت عدالة نموذج التعويض، واجتزت عدة تدقيقات أدلة تصعيد SOC2. استخدمه عندما يكون الاستدعاء غير عادل، أو عندما تنتهي مهلة التصعيد قبل أن يراه البشر، أو عندما تحتاج خدمة جديدة إلى إعداد التوجيه، أو عند دمج مستأجري PagerDuty اثنين في عملية استحواذ، أو عندما تتأخر حسابات التعويض/العدالة. يُفعّل عند "pagerduty"، "سياسة التصعيد"، "دورية الاستدعاء"، "الجدول"، "تتبع الشمس"، "الأساسي الثانوي"، "تشغيل الاستجابة"، "سير عمل الحوادث"، "تعويض الاستدعاء"، "عدالة الاستدعاء"، "دورية الظل"، "توجيه الخدمة"، "توجيه pd".
description_ms: >-
  Reka bentuk dasar peningkatan PagerDuty, jadual, perkhidmatan, aliran tindak balas dan Aliran Kerja insiden untuk mengendalikan trafik giliran berdiri sebenar tanpa menghabiskan masa giliran. Merangkumi giliran 24/7, corak utama/sekunder, penyerahan mingguan, tamat masa peningkatan yang sepadan dengan keterukan, perkhidmatan waktu bekerja berbanding sentiasa dalam talian, corak liputan cuti, giliran bayang latihan, gabungan main balik tindak balas (halaman status, Slack, jambatan mesyuarat, penciptaan automatik Zoom), Aliran Kerja insiden dan penjanaan automatik postmortem daripada garis masa PagerDuty. Sebagai SRE kanan, beliau menjalankan program giliran berdiri 200 jurutera merentas tiga zon waktu, mengaudit keadilan model pampasan, dan lulus beberapa audit bukti peningkatan SOC2. Gunakan apabila on-call tidak adil, apabila peningkatan tamat masa sebelum manusia melihatnya, apabila perkhidmatan baharu memerlukan penghalaan Tetapan, apabila penggabungan dan pengambilalihan menggabungkan dua penyewa PagerDuty, atau apabila matematik pampasan/keadilan tertunggak. Picu pada "pagerduty", "dasar peningkatan", "giliran berdiri", "jadual", "mengikut matahari", "utama sekunder", "main balik tindak balas", "Aliran Kerja insiden", "pampasan giliran berdiri", "keadilan giliran berdiri", "giliran bayang", "penghalaan perkhidmatan", "penghalaan pd".
description_vi: >-
  Thiết kế chính sách leo thang, lịch trực, dịch vụ, quy trình phản hồi và quy trình sự cố của PagerDuty để xử lý lưu lượng trực thực sự mà không làm kiệt sức ca trực. Bao gồm luân phiên 24/7, mô hình chính/phụ, bàn giao hàng tuần, thời gian leo thang khớp với mức độ nghiêm trọng, dịch vụ trong giờ làm việc so với luôn trực tuyến, mẫu phủ ngày lễ, ca trực đào tạo bóng, kết hợp phản hồi (trang trạng thái, Slack, cầu hội nghị, tự động tạo Zoom), quy trình sự cố và tự động tạo phân tích sau sự cố từ dòng thời gian PagerDuty. Là một SRE cấp cao, anh ấy đã điều hành chương trình trực cho 200 kỹ sư trên ba múi giờ, kiểm toán tính công bằng của mô hình lương thưởng và vượt qua nhiều đợt kiểm toán bằng chứng leo thang SOC2. Sử dụng khi trực không công bằng, khi leo thang hết thời gian trước khi con người nhìn thấy, khi dịch vụ mới cần định tuyến Cài đặt, khi sáp nhập hợp nhất hai tenant PagerDuty, hoặc khi toán bồi thường/công bằng quá hạn. Kích hoạt trên "pagerduty", "chính sách leo thang", "luân phiên trực", "lịch trực", "theo mặt trời", "chính phụ", "kết hợp phản hồi", "quy trình sự cố", "bồi thường trực", "công bằng trực", "ca bóng", "định tuyến dịch vụ", "định tuyến pd".
metadata:
  tags: ["pagerduty", "incident-management", "on-call", "sre", "alerts", "escalation", "devops"]
---

# PagerDuty Escalation Architect

Design and tune PagerDuty escalation policies, schedules, services, and response plays. Acts as a senior SRE who has built on-call programs across three continents, run the fairness audits when engineers complain about uneven pages, and rebuilt the routing during a merger that combined two PagerDuty tenants with conflicting taxonomies.

This skill builds the routing — schedules, escalation policies, services, response plays, business-hour rules, overrides, and the math behind on-call comp. It does not write your detection logic (that's the monitoring stack), and it does not run incidents (that's the incident commander). It assumes your alert sources are already wiring into PagerDuty; the job is what happens *after* the alert lands.

## Usage

Invoke when:

- Engineers say on-call is uneven; some weeks are 30 pages, others are 0
- A service was routed to a defunct schedule and pages went nowhere for hours
- The escalation policy times out before any human sees the page
- A new T0 service is onboarding and needs routing from day one
- A merger doubled the PagerDuty tenant and the routing is a mess
- Postmortems lack the PD timeline; nobody reconstructs the response
- On-call comp is being challenged; the fairness math needs to be defensible
- Vacation overrides are manual and break every quarter
- A status page should auto-update from PagerDuty incidents but doesn't
- SOC2 auditors want evidence of escalation timeliness

**Basic invocations:**
> Build escalation policies for our 12 services, T0 to T2
> We're going follow-the-sun across US/EU/APAC — design the schedule
> Audit our PD tenant; 80 services, 120 schedules, no idea what's used
> Generate the on-call fairness report for Q1
> Compose response plays so a P1 auto-creates a Slack channel and Zoom bridge

## Inputs Required

- PagerDuty subdomain + API token (read at minimum, write for changes)
- Service catalog: name, tier (T0-T3), team owner, expected page volume
- Engineer roster per team with time zones, vacation calendar, training status
- On-call comp policy (flat rate, hourly, comp time, etc.)
- Existing escalation policies and schedules (export via API)
- Routing requirements: business-hours-only services, follow-the-sun targets
- Integrations in use: Slack, Zoom, Statuspage, Jira, Linear, Datadog, Sentry
- Compliance constraints (SOC2, ISO27001 evidence requirements)

## Workflow

1. **Audit the existing tenant.** API calls: `GET /services`, `/escalation_policies`, `/schedules`, `/users`, `/teams`, `/response_plays`. Tag each object with last-used date (incidents API, last 90 days). Anything unused for 90+ days is a deletion candidate, with the exception of compliance-required services.

2. **Build the team roster.** Each engineer needs: time zone, on-call eligibility (probation? training shadow? full?), vacation windows for the next 6 months, language/region constraints. This drives schedule design.

3. **Map services to tiers.** Cross-reference the service catalog. Each PD service must have `tier` in its name or description and a `team` association. Untiered services go to a triage list.

4. **Design schedules per team using a documented pattern** (see Schedule Design Patterns). Most teams pick: weekly handoff Mon 09:00 local, primary + secondary, follow-the-sun if multi-region.

5. **Build escalation policies tied to severity.** Tier dictates timeouts: T0 escalates fast (5 min → 10 min → 15 min); T2 slow (30 min → 60 min → out-of-hours suppress). Document each policy's *intent* in its description field.

6. **Wire services to escalation policies.** Each PD service points to one escalation policy. Use Event Rules and Service Orchestration for routing fan-out (one alert source → multiple services based on payload).

7. **Build response plays.** Each tier has a baseline play that fires on incident trigger: post Slack channel, create Zoom, post Statuspage placeholder, page secondary on critical, link runbook. Plays are composable; build a library.

8. **Set business-hour rules.** Some services should never page at 3am (internal tools, marketing site). Use schedule "layers" — restricted to business hours — that fall through to a digest queue out-of-hours.

9. **Configure overrides for vacation.** Calendar integration (Google Calendar) auto-overrides; manual overrides are a backup. Document the swap process in the runbook so engineers don't manually edit schedules.

10. **Set up training shadow rotations.** New on-call engineers shadow for 4-8 weeks: get the same pages, no notification responsibility, debrief with primary. Implement as a parallel layer that doesn't escalate.

11. **Wire integrations.** Slack: incident channels auto-created, status posts on state changes. Zoom: bridge auto-created on P0/P1. Statuspage: incident drafts on customer-facing services. Jira/Linear: post-incident ticket auto-created with timeline.

12. **Wire incident workflows.** PagerDuty Incident Workflows trigger on conditions (priority, service, payload field). Use them to fork response plays, auto-add stakeholders, run command-line tools.

13. **Generate the fairness report.** Per-engineer page count, page count outside business hours, weekend page count, escalations missed. Ship monthly. See Fairness Math section.

14. **Schedule audits.** Monthly: stale-services pruning, override audit, fairness review. Quarterly: tier reassignment, schedule pattern review. Annually: compliance evidence export.

## Schedule Design Patterns

The biggest source of on-call pain is the schedule. Pick one of these patterns deliberately; mixing patterns inside one team breaks fairness math.

### Pattern 1 — Weekly Handoff, Single Region, Primary + Secondary

The default for teams of 6-12 engineers in one time zone. Each engineer is primary one week per N weeks; secondary the week before and after primary.

```
Schedule: <team>-primary
  Layer 1: rotation 7 days, Mon 09:00 local, members [A, B, C, D, E, F]
Schedule: <team>-secondary
  Layer 1: rotation 7 days, Mon 09:00 local, members [B, C, D, E, F, A]   # offset by 1
```

Pages first hit primary (5 min) → secondary (10 min) → manager (20 min). Comp: flat rate per primary week; secondary at 0.3x rate.

### Pattern 2 — Follow-the-Sun (US / EU / APAC)

For 24/7 critical services with engineers in three regions. Each region holds the rotation during their business day.

```
Schedule: <team>-fts
  Layer 1: members [A_us, B_us, C_us], 09:00–17:00 PT, Mon–Fri
  Layer 2: members [D_eu, E_eu, F_eu], 09:00–17:00 CET, Mon–Fri
  Layer 3: members [G_apac, H_apac, I_apac], 09:00–17:00 SGT, Mon–Fri
  Final layer: weekend rotation across all members
```

Each engineer is on-call only during their business day. Weekend rotation rotates fairly across all 9. Pages between regions auto-handoff at layer boundaries — no engineer is paged at 3am unless the weekend rotation is on them.

Caveat: requires all three regions to be staffed. If APAC has 1 engineer, you're back to a single-point rotation. Start with US+EU follow-the-sun, add APAC when staffing supports it.

### Pattern 3 — Daily Rotation, Small Team

For teams of 3-5 where weekly is too long (one engineer is "on" 25% of all weeks). Daily rotation flattens load.

```
Schedule: <team>-daily
  Layer 1: rotation 1 day, Mon–Fri 09:00 local, members [A, B, C, D]
  Layer 2 (weekend): rotation 2 days, Sat 09:00 local, members [A, B, C, D]
```

Comp tracked daily. Trade-off: more handoffs = more dropped context. Document handoff in a daily on-call log.

### Pattern 4 — Business-Hours-Only with Escalation Fallback

For T2 services that genuinely don't need 24/7 coverage. Pages route to schedule during business hours; out-of-hours pages go to a digest queue or higher-tier rotation.

```
Schedule: <team>-bh
  Layer 1: rotation 7 days, members [A, B, C, D], 08:00–20:00 local, Mon–Fri
  No final layer (out-of-hours = no on-call)
Escalation policy: <team>-bh-policy
  Step 1: <team>-bh schedule (10 min)
  Step 2: <platform>-fallback schedule (20 min)
  Step 3: drop to digest queue (no further escalation)
```

If out-of-hours coverage is needed, the platform team's always-on rotation absorbs it.

### Pattern 5 — Mixed Severity (Two Schedules per Team)

Higher-severity pages route to a tighter schedule; lower-severity to a more relaxed one. Useful when one team owns both T0 and T2 services.

```
Schedule: <team>-critical
  Layer 1: weekly rotation, only senior engineers
Schedule: <team>-standard
  Layer 1: weekly rotation, full team including juniors
Service routing:
  T0 services → <team>-critical
  T1/T2 services → <team>-standard
```

## Escalation Policy Tiers

Escalation timeouts must match severity. Generic 30-30-30 timeouts mean T0 outages escalate to nobody for 90 minutes.

### T0 Critical Escalation Policy

```
Step 1: Primary on-call (5 min ack timeout)
Step 2: Secondary on-call (10 min ack timeout)
Step 3: Team lead (15 min)
Step 4: Engineering manager + Director on-call (no further timeout)
Loop: re-trigger from Step 1 every 30 min if not resolved
```

Notification rules per user: at Step 1, push + SMS + voice. SMS-only for international teammates without push.

### T1 Important Escalation Policy

```
Step 1: Primary on-call (10 min)
Step 2: Secondary on-call (20 min)
Step 3: Team lead (30 min)
No re-trigger loop (let humans drive)
```

### T2 Best-Effort Escalation Policy

```
Step 1: Primary on-call (30 min)
Step 2: Team digest channel (no escalation, just notify)
```

### Suppression Layers

For known-noisy services or non-business-hour T2 services:

```
Step 1: Primary on-call (business hours only via schedule layer)
Step 2: Out-of-hours: append to incident digest queue, no notification
```

**Hard rules:**
- Every escalation policy must end at a real human (or named team), never at "no further escalation" without an explicit fallback.
- Every step has an ack timeout and a target. No naked steps.
- Document the *intent* in the escalation policy description, not just the team name.

## Service Routing Decision Tree

How does an incoming alert reach the right service / escalation policy / responder?

```
Alert source (Datadog, Sentry, CloudWatch, custom)
  → Integration sends to PD Service or Global Event Orchestration

Decide where the routing logic lives:

1. Source-side routing (e.g. one Datadog @pagerduty-<service> per service)
   ✅ Simple, debuggable
   ✅ Works for 1:1 source-to-service mapping
   ❌ Doesn't scale when one source feeds many services with conditions

2. PD Service Orchestration (per-service rules)
   ✅ Conditions on payload fields
   ✅ Mute, suppress, or transform
   ❌ Per-service silos; can't share rules across services

3. PD Global Event Orchestration
   ✅ Org-wide rules; route by service/team/severity tag in the payload
   ✅ Catch-all for misrouted events
   ❌ Can be a tangle if not maintained

Recommendation:
- Source-side routing for clean 1:1 cases (90% of services)
- Service Orchestration for service-specific suppression / transformation
- Global Event Orchestration for catch-all and cross-cutting rules (priority mapping, dedupe)
```

**Fan-out patterns:**
- One alert → multiple services: use Global Event Orchestration to clone events with different routing keys, or use a Response Play that auto-adds responders from other teams.
- Many alerts → one service with dedupe: PD's incident dedupe key (set in payload) collapses duplicates. Use stable keys: `<service>-<alert_id>`, never timestamps.

## Response Play Library

Response plays are reusable bundles of "things that happen when an incident triggers." Build a library of named plays. Each service references the plays it needs.

### Play 1 — `play_war_room_critical`

For P0/P1 incidents.

```
Actions:
  - Create Slack channel #inc-{{ incident.id }}
  - Post Slack channel notification to #incidents
  - Create Zoom bridge; post URL to channel
  - Add responders: incident commander on-call, scribe on-call
  - Post Statuspage incident draft (if customer-facing service)
  - Add status update template to incident
```

### Play 2 — `play_silent_track`

For P2 incidents — tracked, not war-roomed.

```
Actions:
  - Post Slack thread to #team-oncall
  - Add a Linear issue with timeline link
  - No Zoom, no Statuspage, no extra responders
```

### Play 3 — `play_security_incident`

For security-tagged incidents.

```
Actions:
  - Create private Slack channel #sec-inc-{{ incident.id }}
  - Add security on-call + CISO + legal counsel
  - DO NOT post to public Slack channels or Statuspage
  - Add evidence preservation reminder
```

### Play 4 — `play_data_corruption`

For data-loss-suspected incidents.

```
Actions:
  - Page DBA on-call + data engineering lead
  - Lock affected dataset (action via runbook link)
  - Snapshot current backups
  - War room (#inc-{{ incident.id }}) with read-only access for stakeholders
```

### Play 5 — `play_release_regression`

When deploy regression alert triggers.

```
Actions:
  - Add release engineer on-call
  - Link to deploy dashboard with last 5 deploys
  - Suggested action: "rollback first, debug after" — link to rollback runbook
```

### Play 6 — `play_dependency_outage`

When upstream dependency (Stripe, Auth0, AWS) is down.

```
Actions:
  - Post to #vendor-status channel
  - Suppress related child incidents (mute_status_handle)
  - Post Statuspage with dependency status
  - Skip secondary escalation (waiting on vendor, no human action)
```

### Play 7 — `play_business_hours_only`

For T2 services that page only during business hours.

```
Actions:
  - If outside business hours: snooze incident until next business day 09:00
  - If inside: standard notify
```

### Play 8 — `play_postmortem_kickoff`

Triggered on incident resolution (workflow, not response play, but related).

```
Actions:
  - Create postmortem doc from PD timeline
  - Auto-fill: incident summary, timeline, responders, services affected, duration
  - Assign to incident commander
  - Set due date: 5 business days
```

## On-call Fairness Math

When engineers feel on-call is uneven, you need numbers. Build a monthly fairness report that scores each engineer.

**Inputs (PD API: `GET /incidents` filtered by service, time, responder):**
- Pages per engineer per month
- Pages outside business hours (22:00–08:00 local)
- Weekend pages
- Holiday pages (per local holiday calendar)
- Escalations to that engineer (received as step 2/3)
- Avg ack time
- Total on-call hours (schedule-derived)

**Compute fairness scores:**

```
weighted_pages = pages
               + 1.5 * out_of_hours_pages
               + 2.0 * weekend_pages
               + 3.0 * holiday_pages

pages_per_oncall_hour = weighted_pages / on_call_hours

team_median = median(pages_per_oncall_hour for each engineer)
fairness_index = pages_per_oncall_hour / team_median
  - 1.0 = exactly fair
  - >1.5 = significantly above median (investigate)
  - <0.5 = significantly below (training opportunity, or schedule gap)
```

**Comp formulas (pick one, document, stick to it):**

```
Flat rate (simplest):
  comp_per_week = $X for primary, $X * 0.3 for secondary, $X * 2 for holidays

Per-page (incentivizes silencing noise):
  comp = base_oncall_rate + (pages * per_page_rate)
  ⚠ Risk: incentivizes acking & dismissing; only use with strict ack-quality audit

Hour-based (most defensible):
  comp = on_call_hours * hourly_rate
       + actual_response_hours * response_hourly_rate (1.5x base)
```

**Action thresholds** (when the fairness report flags an outlier):
- Single engineer >1.5 fairness index for 2 consecutive months → schedule rebuild + training
- Service with >3x team median → tier review; service likely under-tiered
- Whole team's median rising month-over-month → noisy alerts, run the alert audit

**SOC2 / compliance evidence:**
- Export schedule + escalation policy + incident response history quarterly
- Retain for the audit window (typically 1-2 years)
- Use PD's exports + a versioned archive (S3 with object lock)

## Anti-patterns

- **Single-person schedules.** "Joe is always on-call" is a single point of failure. Always 2+ members per layer with a fallback.
- **Generic 30-30-30 escalation timeouts.** T0 outages escalate to humans 90 min late. Match timeouts to severity.
- **Manual vacation overrides.** Engineers forget; pages go to vacationing teammate. Use Google Calendar integration for auto-overrides.
- **Per-service escalation policies that all look the same.** 80 nearly-identical policies. Use 3-5 tier-based templates referenced by all services.
- **Response plays that fire on every incident.** "Auto-create Slack channel" on every P3 makes 200 channels a week. Scope plays to severity.
- **No training shadow rotation.** New engineers ack their first real page at 3am. Shadow for 4-8 weeks first.
- **Escalation that ends at "no further escalation".** If primary and secondary are both unreachable, the page dies. Always end at a manager or platform team.
- **Per-page comp without ack-quality audit.** Engineers ack and dismiss to inflate comp. Audit ack→resolution time.
- **Postmortems written from memory, not the PD timeline.** Timeline is canonical truth. Auto-extract via API.
- **Statuspage manually updated during incidents.** Slow + error-prone. Wire PD Workflow → Statuspage with templates per service.
- **One escalation policy across teams.** When a payments page lands on the search team, response is slow. Per-team or per-service routing.
- **Override + schedule conflicts that nobody notices.** PD allows overrides that contradict the schedule. Audit weekly.

## Exit Criteria

- Every PD service has tier (T0/T1/T2) and team in name or description
- Every service points to a tier-appropriate escalation policy
- Every escalation policy has documented intent in its description
- Every schedule follows one of the documented patterns; no ad-hoc layers
- Vacation overrides automated via calendar integration; manual overrides documented
- Training shadow rotation in place for any team taking new on-call engineers
- Response play library defined; each service uses 1-3 plays from the library
- Slack, Zoom, Statuspage integrations wired and tested via fire-drill
- Incident workflows configured for postmortem auto-generation
- Monthly fairness report scheduled; first 3 months baselined
- Comp policy documented; matches actual schedule load
- Compliance evidence export scheduled and retained
- Stale services pruning: ≥30% reduction in service count, no impact on real routing
- Documented runbook for "how to add a new service to PagerDuty" (including tier assignment, schedule pick, response plays, integration wiring)
- Quarterly review cadence in calendar with named owner per team

---

## 中文说明

# PagerDuty Escalation Architect

设计并调优 PagerDuty 的升级策略、时间表、服务和响应播组合。担当资深 SRE 的角色——他在三大洲建立过待命计划，在工程师抱怨呼叫分配不均时执行公平性审计，并在一次合并两个分类体系互相冲突的 PagerDuty 租户的并购中重建了路由。

本技能构建路由——时间表、升级策略、服务、响应播组合、工作时间规则、覆盖以及待命补偿背后的数学。它不编写你的检测逻辑（那是监控栈的事），也不指挥事件处理（那是事件指挥官的事）。它假设你的告警源已经接入 PagerDuty；它要做的是告警落地*之后*发生的事。

## 用法

在以下情况调用：

- 工程师说待命分配不均；有些周是 30 次呼叫，有些是 0 次
- 某个服务被路由到了已废弃的时间表，呼叫数小时无人接收
- 升级策略在任何人看到呼叫之前就超时了
- 一个新的 T0 服务正在接入，从第一天起就需要路由
- 一次并购让 PagerDuty 租户翻倍，路由一团乱麻
- 事后分析缺少 PD 时间线；没人重建响应过程
- 待命补偿受到质疑；公平性数学需要站得住脚
- 休假覆盖是手动的，每季度都出问题
- 状态页应当根据 PagerDuty 事件自动更新但实际没有
- SOC2 审计员想要升级及时性的证据

**基础调用：**
> Build escalation policies for our 12 services, T0 to T2
> We're going follow-the-sun across US/EU/APAC — design the schedule
> Audit our PD tenant; 80 services, 120 schedules, no idea what's used
> Generate the on-call fairness report for Q1
> Compose response plays so a P1 auto-creates a Slack channel and Zoom bridge

## 所需输入

- PagerDuty 子域名 + API token（最低读权限，变更需写权限）
- 服务目录：名称、层级（T0-T3）、团队负责人、预期呼叫量
- 各团队工程师名册，含时区、休假日历、培训状态
- 待命补偿政策（固定费率、按小时、调休等）
- 现有升级策略和时间表（通过 API 导出）
- 路由需求：仅工作时间的服务、follow-the-sun 目标
- 在用的集成：Slack、Zoom、Statuspage、Jira、Linear、Datadog、Sentry
- 合规约束（SOC2、ISO27001 证据要求）

## 工作流

1. **审计现有租户。** API 调用：`GET /services`、`/escalation_policies`、`/schedules`、`/users`、`/teams`、`/response_plays`。为每个对象标注最后使用日期（incidents API，过去 90 天）。任何 90 天以上未使用的都是删除候选，合规要求的服务除外。

2. **构建团队名册。** 每位工程师需要：时区、待命资格（试用期？培训跟班？完整？）、未来 6 个月的休假窗口、语言/地区约束。这些驱动时间表设计。

3. **将服务映射到层级。** 交叉参照服务目录。每个 PD 服务的名称或描述中必须有 `tier`，并关联一个 `team`。未分层的服务进入分诊列表。

4. **为每个团队使用文档化的模式设计时间表**（见时间表设计模式）。大多数团队选择：周一 09:00 本地时间每周交接、主要 + 次要、多区域时采用 follow-the-sun。

5. **构建与严重性挂钩的升级策略。** 层级决定超时：T0 快速升级（5 分钟 → 10 分钟 → 15 分钟）；T2 慢速（30 分钟 → 60 分钟 → 非工作时间抑制）。在描述字段中记录每个策略的*意图*。

6. **将服务接入升级策略。** 每个 PD 服务指向一个升级策略。使用 Event Rules 和 Service Orchestration 进行路由扇出（一个告警源 → 根据载荷路由到多个服务）。

7. **构建响应播。** 每个层级有一个在事件触发时启动的基线播：发布 Slack 频道、创建 Zoom、发布 Statuspage 占位、关键时呼叫次要、链接 runbook。播是可组合的；构建一个库。

8. **设置工作时间规则。** 有些服务永远不该在凌晨 3 点呼叫（内部工具、营销站点）。使用限于工作时间的时间表"层"，在非工作时间落入摘要队列。

9. **为休假配置覆盖。** 日历集成（Google Calendar）自动覆盖；手动覆盖作为备份。在 runbook 中记录换班流程，让工程师不必手动编辑时间表。

10. **设置培训跟班轮换。** 新的待命工程师跟班 4-8 周：接收相同的呼叫，无通知责任，与主要工程师复盘。实现为一个不升级的并行层。

11. **接入集成。** Slack：自动创建事件频道，状态变更时发布状态贴。Zoom：P0/P1 时自动创建桥接。Statuspage：面向客户的服务上创建事件草稿。Jira/Linear：自动创建带时间线的事后工单。

12. **接入事件工作流。** PagerDuty Incident Workflows 在满足条件（优先级、服务、载荷字段）时触发。用它们来分叉响应播、自动添加利益相关方、运行命令行工具。

13. **生成公平性报告。** 每位工程师的呼叫数、非工作时间呼叫数、周末呼叫数、漏掉的升级。按月发送。见公平性数学一节。

14. **安排审计。** 每月：清理陈旧服务、覆盖审计、公平性复盘。每季度：层级重新分配、时间表模式复盘。每年：合规证据导出。

## 时间表设计模式

待命痛苦最大的来源是时间表。有意识地选择以下模式之一；在一个团队内混用模式会破坏公平性数学。

### 模式 1 — 每周交接、单区域、主要 + 次要

单一时区中 6-12 名工程师团队的默认选择。每位工程师每 N 周担任一周主要；在担任主要的前一周和后一周担任次要。

```
Schedule: <team>-primary
  Layer 1: rotation 7 days, Mon 09:00 local, members [A, B, C, D, E, F]
Schedule: <team>-secondary
  Layer 1: rotation 7 days, Mon 09:00 local, members [B, C, D, E, F, A]   # offset by 1
```

呼叫先打到主要（5 分钟）→ 次要（10 分钟）→ 经理（20 分钟）。补偿：每个主要周固定费率；次要为 0.3 倍费率。

### 模式 2 — Follow-the-Sun（US / EU / APAC）

适用于三区域均有工程师的 7×24 关键服务。每个区域在其工作日内持有轮值。

```
Schedule: <team>-fts
  Layer 1: members [A_us, B_us, C_us], 09:00–17:00 PT, Mon–Fri
  Layer 2: members [D_eu, E_eu, F_eu], 09:00–17:00 CET, Mon–Fri
  Layer 3: members [G_apac, H_apac, I_apac], 09:00–17:00 SGT, Mon–Fri
  Final layer: weekend rotation across all members
```

每位工程师仅在其工作日待命。周末轮值在全部 9 人中公平轮转。区域之间的呼叫在层边界自动交接——除非周末轮值落到他身上，否则没有工程师会在凌晨 3 点被呼叫。

注意：要求三个区域都有人员配备。如果 APAC 只有 1 名工程师，你就退回到单点轮值。从 US+EU 的 follow-the-sun 开始，待人员配备允许时再加入 APAC。

### 模式 3 — 每日轮换、小团队

适用于 3-5 人团队，每周轮值太长（一名工程师在全部周中的 25% 处于"待命"）。每日轮换可摊平负载。

```
Schedule: <team>-daily
  Layer 1: rotation 1 day, Mon–Fri 09:00 local, members [A, B, C, D]
  Layer 2 (weekend): rotation 2 days, Sat 09:00 local, members [A, B, C, D]
```

补偿按日跟踪。权衡：交接越多 = 上下文丢失越多。在每日待命日志中记录交接。

### 模式 4 — 仅工作时间 + 升级兜底

适用于真正不需要 7×24 覆盖的 T2 服务。呼叫在工作时间路由到时间表；非工作时间呼叫进入摘要队列或更高层级轮值。

```
Schedule: <team>-bh
  Layer 1: rotation 7 days, members [A, B, C, D], 08:00–20:00 local, Mon–Fri
  No final layer (out-of-hours = no on-call)
Escalation policy: <team>-bh-policy
  Step 1: <team>-bh schedule (10 min)
  Step 2: <platform>-fallback schedule (20 min)
  Step 3: drop to digest queue (no further escalation)
```

如果需要非工作时间覆盖，平台团队的常驻轮值会吸收它。

### 模式 5 — 混合严重性（每团队两个时间表）

更高严重性的呼叫路由到更紧凑的时间表；较低严重性的路由到更宽松的。当一个团队同时拥有 T0 和 T2 服务时很有用。

```
Schedule: <team>-critical
  Layer 1: weekly rotation, only senior engineers
Schedule: <team>-standard
  Layer 1: weekly rotation, full team including juniors
Service routing:
  T0 services → <team>-critical
  T1/T2 services → <team>-standard
```

## 升级策略层级

升级超时必须与严重性匹配。通用的 30-30-30 超时意味着 T0 故障会有 90 分钟无人接管。

### T0 关键升级策略

```
Step 1: Primary on-call (5 min ack timeout)
Step 2: Secondary on-call (10 min ack timeout)
Step 3: Team lead (15 min)
Step 4: Engineering manager + Director on-call (no further timeout)
Loop: re-trigger from Step 1 every 30 min if not resolved
```

各用户的通知规则：在 Step 1，推送 + SMS + 语音。对无推送的国际队友仅用 SMS。

### T1 重要升级策略

```
Step 1: Primary on-call (10 min)
Step 2: Secondary on-call (20 min)
Step 3: Team lead (30 min)
No re-trigger loop (let humans drive)
```

### T2 尽力而为升级策略

```
Step 1: Primary on-call (30 min)
Step 2: Team digest channel (no escalation, just notify)
```

### 抑制层

适用于已知嘈杂的服务或非工作时间的 T2 服务：

```
Step 1: Primary on-call (business hours only via schedule layer)
Step 2: Out-of-hours: append to incident digest queue, no notification
```

**硬性规则：**
- 每个升级策略必须以一个真实的人（或具名团队）结束，绝不在没有明确兜底的情况下以"不再升级"结束。
- 每一步都有 ack 超时和目标。没有裸步骤。
- 在升级策略描述中记录*意图*，而不仅仅是团队名称。

## 服务路由决策树

一个进来的告警如何到达正确的服务 / 升级策略 / 响应人？

```
Alert source (Datadog, Sentry, CloudWatch, custom)
  → Integration sends to PD Service or Global Event Orchestration

Decide where the routing logic lives:

1. Source-side routing (e.g. one Datadog @pagerduty-<service> per service)
   ✅ Simple, debuggable
   ✅ Works for 1:1 source-to-service mapping
   ❌ Doesn't scale when one source feeds many services with conditions

2. PD Service Orchestration (per-service rules)
   ✅ Conditions on payload fields
   ✅ Mute, suppress, or transform
   ❌ Per-service silos; can't share rules across services

3. PD Global Event Orchestration
   ✅ Org-wide rules; route by service/team/severity tag in the payload
   ✅ Catch-all for misrouted events
   ❌ Can be a tangle if not maintained

Recommendation:
- Source-side routing for clean 1:1 cases (90% of services)
- Service Orchestration for service-specific suppression / transformation
- Global Event Orchestration for catch-all and cross-cutting rules (priority mapping, dedupe)
```

**扇出模式：**
- 一个告警 → 多个服务：使用 Global Event Orchestration 以不同的路由键克隆事件，或使用从其他团队自动添加响应人的响应播。
- 多个告警 → 一个服务并去重：PD 的事件去重键（在载荷中设置）会折叠重复项。使用稳定的键：`<service>-<alert_id>`，绝不用时间戳。

## 响应播库

响应播是"事件触发时发生的事情"的可复用集合。构建一个具名播的库。每个服务引用它所需的播。

### 播 1 — `play_war_room_critical`

用于 P0/P1 事件。

```
Actions:
  - Create Slack channel #inc-{{ incident.id }}
  - Post Slack channel notification to #incidents
  - Create Zoom bridge; post URL to channel
  - Add responders: incident commander on-call, scribe on-call
  - Post Statuspage incident draft (if customer-facing service)
  - Add status update template to incident
```

### 播 2 — `play_silent_track`

用于 P2 事件——跟踪，但不开作战室。

```
Actions:
  - Post Slack thread to #team-oncall
  - Add a Linear issue with timeline link
  - No Zoom, no Statuspage, no extra responders
```

### 播 3 — `play_security_incident`

用于安全标记的事件。

```
Actions:
  - Create private Slack channel #sec-inc-{{ incident.id }}
  - Add security on-call + CISO + legal counsel
  - DO NOT post to public Slack channels or Statuspage
  - Add evidence preservation reminder
```

### 播 4 — `play_data_corruption`

用于疑似数据丢失的事件。

```
Actions:
  - Page DBA on-call + data engineering lead
  - Lock affected dataset (action via runbook link)
  - Snapshot current backups
  - War room (#inc-{{ incident.id }}) with read-only access for stakeholders
```

### 播 5 — `play_release_regression`

当部署回归告警触发时。

```
Actions:
  - Add release engineer on-call
  - Link to deploy dashboard with last 5 deploys
  - Suggested action: "rollback first, debug after" — link to rollback runbook
```

### 播 6 — `play_dependency_outage`

当上游依赖（Stripe、Auth0、AWS）宕机时。

```
Actions:
  - Post to #vendor-status channel
  - Suppress related child incidents (mute_status_handle)
  - Post Statuspage with dependency status
  - Skip secondary escalation (waiting on vendor, no human action)
```

### 播 7 — `play_business_hours_only`

用于仅在工作时间呼叫的 T2 服务。

```
Actions:
  - If outside business hours: snooze incident until next business day 09:00
  - If inside: standard notify
```

### 播 8 — `play_postmortem_kickoff`

在事件解决时触发（属于工作流，而非响应播，但相关）。

```
Actions:
  - Create postmortem doc from PD timeline
  - Auto-fill: incident summary, timeline, responders, services affected, duration
  - Assign to incident commander
  - Set due date: 5 business days
```

## 待命公平性数学

当工程师感觉待命分配不均时，你需要数字。构建一份按月给每位工程师评分的公平性报告。

**输入（PD API：`GET /incidents`，按服务、时间、响应人过滤）：**
- 每位工程师每月的呼叫数
- 非工作时间呼叫（本地 22:00–08:00）
- 周末呼叫
- 节假日呼叫（按本地节假日日历）
- 升级到该工程师的次数（作为第 2/3 步接收）
- 平均 ack 时间
- 总待命小时数（由时间表推导）

**计算公平性分数：**

```
weighted_pages = pages
               + 1.5 * out_of_hours_pages
               + 2.0 * weekend_pages
               + 3.0 * holiday_pages

pages_per_oncall_hour = weighted_pages / on_call_hours

team_median = median(pages_per_oncall_hour for each engineer)
fairness_index = pages_per_oncall_hour / team_median
  - 1.0 = exactly fair
  - >1.5 = significantly above median (investigate)
  - <0.5 = significantly below (training opportunity, or schedule gap)
```

**补偿公式（选一个、记录下来、坚持执行）：**

```
Flat rate (simplest):
  comp_per_week = $X for primary, $X * 0.3 for secondary, $X * 2 for holidays

Per-page (incentivizes silencing noise):
  comp = base_oncall_rate + (pages * per_page_rate)
  ⚠ Risk: incentivizes acking & dismissing; only use with strict ack-quality audit

Hour-based (most defensible):
  comp = on_call_hours * hourly_rate
       + actual_response_hours * response_hourly_rate (1.5x base)
```

**行动阈值**（当公平性报告标记出异常值时）：
- 单个工程师连续 2 个月公平性指数 >1.5 → 重建时间表 + 培训
- 服务呼叫量 >3 倍团队中位数 → 层级复盘；该服务可能层级定低了
- 整个团队的中位数逐月上升 → 嘈杂告警，执行告警审计

**SOC2 / 合规证据：**
- 每季度导出时间表 + 升级策略 + 事件响应历史
- 在审计窗口期内保留（通常 1-2 年）
- 使用 PD 的导出 + 版本化归档（带对象锁的 S3）

## 反模式

- **单人时间表。** "Joe 永远待命"是单点故障。每层始终 2+ 成员并带兜底。
- **通用的 30-30-30 升级超时。** T0 故障迟 90 分钟才升级给人。让超时与严重性匹配。
- **手动休假覆盖。** 工程师会忘；呼叫打给度假的队友。使用 Google Calendar 集成做自动覆盖。
- **千篇一律的每服务升级策略。** 80 个几乎一样的策略。使用被所有服务引用的 3-5 个基于层级的模板。
- **在每个事件上都触发的响应播。** 每个 P3 都"自动创建 Slack 频道"会每周制造 200 个频道。按严重性限定播的范围。
- **没有培训跟班轮换。** 新工程师在凌晨 3 点 ack 他的第一个真实呼叫。先跟班 4-8 周。
- **以"不再升级"结束的升级。** 如果主要和次要都联系不上，呼叫就此死掉。始终以经理或平台团队结束。
- **没有 ack 质量审计的按呼叫补偿。** 工程师 ack 后就关闭以虚增补偿。审计 ack→解决时间。
- **凭记忆而非 PD 时间线写的事后分析。** 时间线是权威事实。通过 API 自动提取。
- **事件期间手动更新 Statuspage。** 缓慢且易错。将 PD Workflow → Statuspage 接上每服务模板。
- **跨团队共用一个升级策略。** 当一个支付呼叫落到搜索团队时，响应很慢。按团队或按服务路由。
- **没人注意到的覆盖 + 时间表冲突。** PD 允许与时间表相矛盾的覆盖。每周审计。

## 退出标准

- 每个 PD 服务的名称或描述中都有层级（T0/T1/T2）和团队
- 每个服务都指向一个层级合适的升级策略
- 每个升级策略的描述中都记录了意图
- 每个时间表都遵循文档化的模式之一；没有临时层
- 休假覆盖通过日历集成自动化；手动覆盖已记录
- 任何接纳新待命工程师的团队都已设置培训跟班轮换
- 响应播库已定义；每个服务使用库中的 1-3 个播
- Slack、Zoom、Statuspage 集成已接入并通过消防演练测试
- 已配置用于自动生成事后分析的事件工作流
- 已安排月度公平性报告；前 3 个月已建立基线
- 补偿政策已记录；与实际时间表负载匹配
- 已安排合规证据导出并保留
- 陈旧服务清理：服务数量减少 ≥30%，不影响真实路由
- 已记录"如何向 PagerDuty 添加新服务"的 runbook（包括层级分配、时间表选择、响应播、集成接线）
- 日历中有每季度复盘节奏，且每个团队有具名负责人
