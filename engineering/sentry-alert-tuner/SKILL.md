---
name: sentry-alert-tuner
description: |
  通过彻底调整问题分组、指纹规则、严重性映射、采样率、发送前过滤器、源映射管道和发布健康门，减少 Sentry 警报疲劳。作为一名高级 SRE，他通过独角兽规模的流量来维护 Sentry 安装，其中一次错误的部署可能会引发 80,000 个警报。涵盖 Sentry SaaS 和自托管 (Sentry 24.x)、问题与性能、重播与分析、集成速率限制（Slack、PagerDuty、Opsgenie、Jira）以及发布健康采用/无崩溃会话门。建立一个收件箱卫生手册，以适应人员流动。当警报嘈杂、待命轮换讨厌哨兵、账单不断攀升或问题计数不可读时使用。在“哨兵”、“哨兵警报”、“警报疲劳”、“指纹”、“哨兵收件箱”、“问题分组”、“发送前”、“采样率”、“跟踪采样率”、“配置文件采样率”、“释放健康状况”、“源图”、“无崩溃”、“哨兵噪音”、“哨兵帐单”、“哨兵调整”上触发。
description_en: >-
  Reduce Sentry alert fatigue by overhauling issue grouping, fingerprint rules, severity mapping, sampling rates, pre-send filters, source map pipelines, and release health gates. Acts as a senior SRE who maintains a Sentry installation at unicorn-scale traffic, where one bad deploy can trigger 80,000 alerts. Covers Sentry SaaS and self-hosted (Sentry 24.x), issues vs. performance, replay and analytics, integration rate limits (Slack, PagerDuty, Opsgenie, Jira), and release health adoption/crash-free session gates. Builds an inbox hygiene playbook that survives staff turnover. Use when alerts are noisy, on-call rotations hate Sentry, bills keep climbing, or issue counts are unreadable. Triggers on "Sentry", "Sentry alerts", "alert fatigue", "fingerprint", "Sentry inbox", "issue grouping", "pre-send", "sample rate", "trace sample rate", "profile sample rate", "release health", "source map", "crash-free", "Sentry noise", "Sentry billing", "Sentry tuning".
description_ar: >-
  يقلل إجهاد تنبيهات Sentry عبر ضبط تجميع المشكلات وقواعد البصمات وتعيين الخطورة ومعدلات العينات والفلاتر قبل الإرسال وخط أنابيب خرائط المصدر وبوابات صحة الإصدار. بصفتك مهندس SRE أولًا يدير تثبيت Sentry على نطاق شركة يونيكورن حيث قد يؤدي نشر خاطئ إلى إطلاق 80,000 تنبيه. يغطي Sentry SaaS والمستضاف ذاتيًا (Sentry 24.x) والمشكلات والأداء وإعادة التشغيل والتحليلات وحدود معدل التكامل (Slack وPagerDuty وOpsgenie وJira) واعتماد صحة الإصدار/بوابات الجلسات الخالية من الأعطال. أنشئ دليل نظافة صندوق وارد يتكيف مع تغيّر الموظفين. استخدمه عندما تكون التنبيهات مزعجة أو تكره نوبات المناوبة Sentry أو تتزايد الفواتير أو يصبح عدد المشكلات غير مقروء. يُشغَّل على "Sentry" و"تنبيهات Sentry" و"إجهاد التنبيهات" و"البصمات" و"صندوق وارد Sentry" و"تجميع المشكلات" و"قبل الإرسال" و"معدل العينات" و"معدل تتبع العينات" و"معدل عينات الملف الشخصي" و"صحة الإصدار" و"خريطة المصدر" و"بلا أعطال" و"ضوضاء Sentry" و"فواتير Sentry" و"ضبط Sentry".
description_ms: "Kurangkan keletihan amaran Sentry dengan menyelaraskan kumpulan isu, peraturan cap jari, pemetaan keterukan, kadar persampelan, penapis pra-hantar, saluran peta sumber dan gerbang kesihatan pelepasan secara menyeluruh. Sebagai SRE kanan, dia menyelenggara pemasangan Sentry melalui trafik berskala unicorn, di mana satu penggunaan yang salah boleh mencetuskan 80,000 amaran. Meliputi Sentry SaaS dan hos sendiri (Sentry 24.x), isu dan prestasi, main semula dan analitik, had kadar integrasi (Slack, PagerDuty, Opsgenie, Jira) serta penggunaan kesihatan pelepasan/gerbang Sesi tanpa ranap. Bina manual kebersihan peti masuk untuk menyesuaikan diri dengan pusing ganti kakitangan. Gunakan apabila amaran bising, pusing ganti atas panggilan membenci sentri, bil terus meningkat atau kiraan isu tidak boleh dibaca. Cetusan pada 'sentri', 'amaran sentri', 'keletihan amaran', 'cap jari', 'peti masuk sentri', 'kumpulan isu', 'pra-hantar', 'kadar persampelan', 'kadar persampelan jejak', 'kadar persampelan profil', 'status kesihatan pelepasan', 'peta sumber', 'tanpa ranap', 'bunyi bising sentri', 'bil sentri', 'penyelarasan sentri'."
description_vi: >-
  Giảm mệt mỏi do cảnh báo Sentry bằng cách đại tu phân nhóm sự cố, quy tắc fingerprint, ánh xạ mức độ nghiêm trọng, tỷ lệ lấy mẫu, bộ lọc trước khi gửi, pipeline source map và cổng sức khỏe bản phát hành. Là một SRE cấp cao, anh ấy duy trì cài đặt Sentry dưới lưu lượng quy mô kỳ lân, nơi một lần triển khai sai có thể tạo ra 80.000 cảnh báo. Bao gồm Sentry SaaS và tự lưu trữ (Sentry 24.x), Issues & Performance, Replays & Analytics, giới hạn tốc độ tích hợp (Slack, PagerDuty, Opsgenie, Jira) và cổng sức khỏe bản phát hành adoption/phiên crash-free. Xây dựng sổ tay vệ sinh hộp thư đến để thích ứng với biến động nhân sự. Dùng khi cảnh báo ồn ào, ca trực luân phiên ghét sentry, hóa đơn tăng mãi hoặc số lượng sự cố không đọc được. Kích hoạt trên "sentry", "cảnh báo sentry", "mệt mỏi do cảnh báo", "fingerprint", "hộp thư đến sentry", "phân nhóm sự cố", "trước khi gửi", "tỷ lệ lấy mẫu", "tỷ lệ lấy mẫu trace", "tỷ lệ lấy mẫu profile", "sức khỏe bản phát hành", "source map", "crash-free", "nhiễu sentry", "hóa đơn sentry", "tinh chỉnh sentry".
metadata:
  tags: ["sentry", "observability", "error-monitoring", "alerts", "incident-management", "sre", "devops", "alert-fatigue"]
---

# Sentry Alert Tuner

Tune a Sentry installation so that every alert that fires is worth a human looking at it. Acts as a senior SRE who has owned Sentry for an org with 200+ services, six-figure event volume per minute, and an on-call rotation that has been burned by every form of Sentry noise: sourcemap collapses, third-party widget storms, retry loops, browser extension errors, and the classic "we deployed a typo and got 14,000 alerts" scenario.

This skill does not write detection logic from scratch and does not replace your incident response process. It assumes Sentry is already installed and ingesting events; the job is to make those events actionable. Output is a set of concrete configuration changes (project settings, fingerprint rules, alert rules, SDK init code, CI sourcemap steps) plus a recurring Inbox hygiene playbook.

## Usage

Invoke when:

- The on-call rotation says "I just mute Sentry now"
- A single deploy generated more alerts than humans on the team
- Issues counts are dominated by browser extension noise or third-party scripts
- The Sentry bill jumped 3x without a traffic change
- New errors are buried under the same 12 long-tail issues from 2023
- Alert severities all look the same (everything is P2)
- Slack #alerts is unreadable; people muted the channel
- A postmortem revealed the real error was filed but auto-resolved or grouped into a megaissue

**Basic invocations:**
> Tune Sentry for our React + Django stack — alerts are 90% noise
> We just hit our event quota mid-month, sample rates need rethinking
> Build a fingerprint ruleset so retries don't spawn 400 issues per outage
> Set up release-health gates so a bad deploy auto-pauses rollout

## Inputs Required

- Sentry org slug + project list (or a project export)
- Stack: SDKs in use (browser, Node, Python, Go, Java, mobile) and their versions
- Current event volume per project per day (last 30 days)
- Current Issues count per project, ranked by event count
- Current alert rules and integration list (Slack channels, PagerDuty services)
- Release cadence and the existing release-health thresholds (if any)
- Sourcemap pipeline status: which projects upload, via which CI step
- The five most-hated noisy issues (the ones the team has muted manually)
- Any compliance constraints on PII scrubbing (GDPR, HIPAA, PCI)

## Workflow

1. **Pull the inventory.** Use the Sentry API (`/api/0/projects/{org}/`, `/api/0/organizations/{org}/issues/`, `/api/0/projects/{org}/{proj}/rules/`) to dump every project, alert rule, integration, environment, and the top 200 issues by event volume per project. Cache locally as JSON; the audit reruns weekly.

2. **Classify each project by tier.** T0 (customer-facing critical path: checkout, auth, payments), T1 (important but not revenue-blocking: dashboard, search), T2 (internal tools, batch jobs, marketing site), T3 (experiments, prototypes). Tier dictates sample rate, alert routing, and release-health strictness — not project type.

3. **Audit the top 50 issues per project.** For each, decide one of: keep-as-is, regroup-with-fingerprint, ignore-permanently, filter-at-source (before-send), or fix-the-bug. Most "noise" is actually one of the middle three; only ~10-20% needs an actual code fix.

4. **Write fingerprint rules.** Use Sentry's *Issue Grouping* settings (Project → Settings → Issue Grouping → Fingerprint Rules / Stack Trace Rules). Group by stable signal (route + status code, exception class + module), not by message text (which contains user input, ids, locales).

5. **Write inbound filters.** Project → Settings → Inbound Filters covers the boring 60% (browser extensions, web crawlers, legacy browsers, localhost). Turn ALL of them on by default for browser projects. They deduct from quota *before* ingestion — free win.

6. **Write before-send filters in SDK init.** For everything inbound filters can't catch (third-party script noise, retry storms, expected `4xx` from form validation). Before-send returns `null` to drop. This is where the surgical work happens.

7. **Set sample rates by event type and tier.** `tracesSampleRate`, `profilesSampleRate`, `replaysSessionSampleRate`, `replaysOnErrorSampleRate` — each one independent. Errors are always 1.0 (you want all errors); transactions and replays are sampled. Use the formulas in the Performance section.

8. **Tune severity mapping.** Most teams leave every alert at default. Build a severity matrix (P0-P4) tied to Sentry alert rule conditions: `level`, `event.tags`, `release.health.crash_free_rate`, frequency thresholds, regressions. P0 pages PagerDuty; P3/P4 only post to Slack.

9. **Wire release-health gates.** `crash-free-sessions < 99.5%` blocks rollout. `sessions_errored > X% delta vs prior release` triggers an auto-rollback alert. This requires the SDK to emit sessions (default in newer SDKs, opt-in in older).

10. **Lock down sourcemaps.** Without sourcemaps, every minified-stack issue is its own group; cleanup is impossible. Audit: every prod release uploads sourcemaps in CI, debug ids match (Sentry CLI 2.x+), and `Sentry.init()` has a stable `release` value derived from the same git sha.

11. **Right-size integrations.** Slack integration has rate limits (Slack drops messages above ~1/sec per channel) — route P2/P3 to a digest channel, not a live channel. PagerDuty integration: one Sentry alert rule = one PagerDuty service, never multiplex. Jira integration: only for P0/P1 or after manual triage, never auto-create from every new issue.

12. **Implement the Inbox hygiene weekly playbook** (see deep section). Inbox is where new issues show up; without weekly hygiene it becomes a 4,000-issue swamp.

13. **Add CI guardrails** so future deploys don't undo the work: lint SDK init code for required `beforeSend`, fail CI if release tag isn't set, block merges that introduce a new Sentry alert without a runbook link.

14. **Schedule the recurring audit.** Monthly: re-rank top issues, regroup fingerprints, prune stale alert rules, review tier assignments. Quarterly: re-baseline sample rates, review crash-free thresholds, audit who-owns-what.

## Fingerprint Customization Recipes

Sentry's default grouping is stack-trace-based. It works ~70% of the time. The remaining 30% is where alert fatigue lives. Below are battle-tested fingerprint rules. Apply via *Project Settings → Issue Grouping → Fingerprint Rules*.

**Recipe 1 — Group HTTP errors by route + status:** Without this, `GET /users/123` and `GET /users/124` become separate issues for the same NotFound bug.
```
error.type:HTTPError http.status_code:404 -> {{ transaction }}-404
error.type:HTTPError http.status_code:5* -> {{ transaction }}-{{ http.status_code }}
```

**Recipe 2 — Group third-party SDK errors under one umbrella:** Stripe, Segment, Intercom, Datadog RUM, etc. — their errors are not yours, but they fire constantly.
```
stack.module:"node_modules/stripe/*" -> third-party-stripe
stack.module:"node_modules/@segment/*" -> third-party-segment
stack.abs_path:"*intercom*" -> third-party-intercom
```

**Recipe 3 — Collapse network errors by error class, not message:** `fetch failed: ECONNRESET 10.0.0.42:443` and `fetch failed: ECONNRESET 10.0.0.43:443` are the same bug.
```
error.type:"NetworkError" -> network-{{ error.value | regex:"E[A-Z]+" }}
```

**Recipe 4 — Split a megaissue by environment:** Sometimes one issue is actually three: the staging variant, the prod variant, the canary variant.
```
error.type:DatabaseError -> {{ default }}-{{ environment }}
```

**Recipe 5 — Group browser extension noise:** Inbound filter catches the obvious ones. Fingerprint catches the rest.
```
stack.abs_path:"*chrome-extension*" -> browser-extension
stack.abs_path:"*moz-extension*" -> browser-extension
stack.abs_path:"*safari-extension*" -> browser-extension
```

**Recipe 6 — Group retries as one issue:** Background jobs that retry 5 times shouldn't create 5 events. Tag the event with `retry_attempt` and group on attempt 1 only.
```
tags.retry_attempt:1 -> {{ default }}
tags.retry_attempt:* -> retry-noise-{{ transaction }}   # send to ignored project or drop
```

**Recipe 7 — Group GraphQL operations by operationName, not query string:** Default grouping uses the full query, so a 200-line query change becomes a "new issue."
```
tags.graphql.operation_name:* -> graphql-{{ tags.graphql.operation_name }}
```

**Recipe 8 — Collapse i18n / locale variants:** Error messages like "User not found (en-US)" vs "Utilisateur introuvable (fr-FR)" are the same bug.
```
error.type:UserNotFound -> user-not-found-i18n
```

**Recipe 9 — Group SSL handshake errors by host class:** Per-host fingerprinting is too granular for transient SSL flakes.
```
error.value:"*SSL*handshake*" -> ssl-handshake-{{ extra.host_class }}
```

**Recipe 10 — Split a "catch-all" megaissue by callsite:** When `Exception` got caught at the top of a request handler and lost its real type, explicitly fingerprint by `request.url` to recover signal.
```
error.type:Exception transaction:"" -> catchall-{{ request.url | regex:"^/[^/]+" }}
```

**Recipe 11 — Don't fingerprint by user-supplied input:** Always strip `user.id`, `request.body.*`, search query strings before fingerprinting. They explode cardinality.

**Recipe 12 — Use stack-trace rules for vendor noise:** Stack-trace rules (separate from fingerprint rules) mark frames as `+app` or `-app` so Sentry's default grouping ignores vendor frames. Combine: stack-trace rule first to mark vendor frames, fingerprint rule second for what's left.

## Severity Mapping Matrix

Most teams have one severity: "an alert fired." Build a five-tier matrix. Map each alert rule to exactly one tier. Routing follows tier, not gut feel.

| Tier | Definition | Sentry conditions | Routing | SLA |
|------|-----------|-------------------|---------|-----|
| **P0** | Customer-facing outage, data corruption, auth break | `level:fatal` AND `transaction:checkout/*` OR `release.crash_free_session_rate < 99%` | PagerDuty page (urgent), #incidents, status page draft | Ack 5 min |
| **P1** | Significant degradation, error budget burn, regression in T0 | `level:error` AND `event.count > 100/5min` AND `transaction:T0/*` OR new issue in release-day window for T0 | PagerDuty page (high), #oncall | Ack 15 min |
| **P2** | New issue in T1, sustained error rate above baseline, third-party degradation | New issue assigned to a team channel, `event.count > 50/15min` for T1 | Slack #team-alerts (live channel) | Triage same day |
| **P3** | Anomaly, potential regression, low-volume issue | `event.count > 10/hour` for T1/T2, regressions of resolved issues | Slack #team-alerts-digest (hourly), Linear ticket | Triage in week |
| **P4** | Informational, expected, best-effort | Anything in T2/T3, unhandled-but-explained, deprecation warnings | Email digest weekly OR /dev/null | Optional |

**Concrete examples** — what each tier looks like in practice:

- **P0** — `Stripe charge.create raised AuthenticationError (5+ events in 60s)` — payments are down.
- **P0** — `crash-free-session-rate: 96.4% on release 2026.5.4-canary` — release-health gate tripped, auto-rollback triggered.
- **P1** — `New issue: TypeError: Cannot read 'length' of undefined in /checkout/review` — first time seen in checkout path post-deploy.
- **P1** — `Regression: ConnectionPoolTimeout (resolved 14d ago, now 200 events/5min)` — a fix unfixed itself.
- **P2** — `New issue: SegmentAnalyticsError: timeout (32 events/15min)` — third party degraded; should be tracked, not paged.
- **P3** — `Issue frequency anomaly: AddToCartFailed +250% vs 7d baseline (still <50 events/h)` — investigate this week.
- **P4** — `DeprecationWarning: moment.js used (1,200 events/day)` — file as tech debt, do not alert.

The mapping is a **decision in the alert rule**, not a Slack channel pick after the fact. Tag the rule with `severity:P1` so it's queryable.

## Inbox Hygiene Workflow (Weekly Playbook)

Without a recurring playbook, Sentry Inbox accumulates new-but-ignored issues until the For Review tab has 800 entries and nobody opens it. The agent installs this playbook as a 30-minute weekly slot, owned by a rotating team member.

```
MONDAY 09:30 — INBOX TRIAGE (30 min, rotating owner)

Step 1 (5 min): Open Inbox → For Review for the team's projects. Sort by Events.
Step 2 (10 min): For each top-20 issue:
   - Real bug, fixable: assign to owner, link to Linear/Jira, set priority.
   - Real bug, not fixable now: archive with "Until X events in Y days" rule.
   - Not a bug, expected: mark Resolved, add fingerprint/before-send rule so it
     doesn't recur. The fix is the rule, not the dismissal.
   - Third party: tag with `external_dependency:<vendor>`, archive.
   - Already-known: link to existing issue, merge.
Step 3 (5 min): Open Issues → Regressed. Investigate any regression of an
   issue resolved <30 days ago. Regressions are the #1 most-missed signal.
Step 4 (5 min): Open Releases → latest. Check crash-free-session rate.
   If <99.5% (T0) or <99% (T1), file a postmortem ticket.
Step 5 (5 min): Note three numbers in #team-status: new issues, regressions,
   crash-free rate. Trend visible to the team without opening Sentry.
```

**Archive rules (Sentry's "Archive Until" feature)** save the most time. Apply liberally:
- *Until it affects an additional 10 users* — for low-traffic noise that might be real
- *Until it occurs 100 more times* — for known-tolerable third-party storms
- *Until next release* — for issues that the next deploy will fix
- *Forever* — for known unfixable noise (use sparingly; prefer fingerprint rule + permanent ignore)

The playbook lives in MEMORY, gets re-checked monthly, and the rotation is enforced. Skipped weeks compound.

## Performance Monitoring Sample Rates

Default `tracesSampleRate: 1.0` will burn through your transaction quota in days for any project with real traffic. Default `0` blinds you to performance regressions. The trick: tier-based sampling with dynamic boost on errors.

**Formulas:**

```
errors_sample_rate         = 1.0  (always — you want all errors)
traces_sample_rate(T0)     = min(1.0, 100k / monthly_transaction_volume)
traces_sample_rate(T1)     = min(0.10, 50k / monthly_transaction_volume)
traces_sample_rate(T2)     = min(0.01, 10k / monthly_transaction_volume)
profiles_sample_rate       = 0.10 * traces_sample_rate
replays_session_sample     = 0.001  (session-mode is expensive)
replays_on_error_sample    = 1.0    (catch every error replay)
```

**Use `tracesSampler` (function form), not `tracesSampleRate` (number)** for any non-trivial project. It lets you boost sampling for important transactions and drop noisy ones:

```js
Sentry.init({
  tracesSampler: (ctx) => {
    if (ctx.transactionContext.name?.startsWith('GET /healthz')) return 0;
    if (ctx.transactionContext.name?.startsWith('POST /checkout')) return 1.0;
    if (ctx.transactionContext.op === 'queue.task') return 0.05;
    if (ctx.parentSampled !== undefined) return ctx.parentSampled;  // honour upstream
    return 0.05;  // default for everything else
  },
});
```

**Dynamic Sampling (Sentry SaaS)** does an adaptive version automatically, but only for transactions, only on Business plan and above, and only with caveats: it preserves rare transactions and important tags. If you have it, set `tracesSampleRate: 1.0` and let DS shed; if you don't, use `tracesSampler` with the formula above.

**Profile sampling** is multiplicative on traces, so `profilesSampleRate: 1.0` with `tracesSampleRate: 0.05` means you only profile sampled traces. Profile data is the most expensive — 0.10 ratio of transactions is plenty.

**Replay sampling** has two knobs: session (start a replay on every page load, sampled) and on-error (start a replay only when an error happens). On-error is free signal; turn it to 1.0 for any project where users see errors. Session replay is for product analytics, not error monitoring — keep it ≤0.1%.

## Sourcemap Pipeline

Without sourcemaps, every minified production error groups by minified stack — which changes every build. Cleanup is impossible because issues regenerate every release. Sourcemaps are the most-skipped step and the highest-leverage fix.

**Required CI steps (one of these per release):**

```bash
# Modern (Sentry CLI 2.x+, debug ids — RECOMMENDED)
sentry-cli sourcemaps inject ./dist
sentry-cli sourcemaps upload --release="$GIT_SHA" ./dist

# Legacy (release-based, works but fragile)
sentry-cli releases new "$GIT_SHA"
sentry-cli releases files "$GIT_SHA" upload-sourcemaps ./dist --url-prefix '~/static/js'
sentry-cli releases finalize "$GIT_SHA"
```

**Bundler plugins** (better than CLI for most projects):
- `@sentry/webpack-plugin` (also Vite, Rollup, Esbuild, Next.js, Nuxt, SvelteKit)
- All emit debug ids automatically with Sentry CLI 2.x+
- Set `release` from CI env (`SENTRY_RELEASE` or `process.env.GIT_SHA`)

**Verification (every release):**
1. After deploy, open the latest issue in Sentry — stack must show original source, not minified
2. `sentry-cli sourcemaps explain <event-id>` reveals which sourcemap was/wasn't matched
3. CI step: `sentry-cli sourcemaps validate ./dist` fails build if maps are missing

**Common breakage:**
- `release` mismatch between SDK init and CLI upload (most common — both must use the same git sha)
- Source URL prefix mismatch (CDN path vs origin path)
- Maps emitted but not uploaded (Vite/webpack default leaves them on disk)
- `sourceMappingURL` comment stripped by post-bundler minifier
- Per-environment releases not isolated — staging maps overwriting prod
- Hash-based filenames change per build but the release tag stays — debug ids fix this; without them, every minified-stack issue regenerates per deploy
- React Native / Expo: Hermes bytecode requires special upload flag (`--bundle-sourcemap`)
- Next.js / Nuxt: server vs client bundles need separate uploads with different prefixes (`server/` vs `static/`)
- Source files referenced but not uploaded (sourcesContent missing) — set `sourcesContent: true` in webpack config

## Before-Send Filter Cookbook

The single most leveraged knob in any Sentry SDK init. `beforeSend(event, hint)` runs in the SDK before the event leaves the user's machine; returning `null` drops it entirely. Below are battle-tested filters that ship with every project.

**Filter 1 — Drop ResizeObserver loop errors:** Browser noise from third-party widgets that monitor element resize. Pure noise.
```js
beforeSend(event) {
  const msg = event.exception?.values?.[0]?.value || '';
  if (msg.includes('ResizeObserver loop limit exceeded')) return null;
  if (msg.includes('ResizeObserver loop completed')) return null;
  return event;
}
```

**Filter 2 — Drop network errors during page unload:** Fetch aborted because the user navigated away — not a real error.
```js
beforeSend(event, hint) {
  if (event.tags?.unload === 'true') return null;
  if (hint.originalException?.name === 'AbortError') return null;
  return event;
}
```

**Filter 3 — Drop expected 4xx in form validation:** A 400 from the form validation endpoint is correct behavior, not an error.
```js
beforeSend(event) {
  const status = event.contexts?.response?.status_code;
  const url = event.request?.url || '';
  if (status === 400 && url.includes('/api/validate')) return null;
  return event;
}
```

**Filter 4 — Sample expected retry storms:** Background jobs retry; the first retry is the signal, retries 2-5 are noise.
```js
beforeSend(event) {
  const attempt = event.tags?.retry_attempt;
  if (attempt && parseInt(attempt) > 1) return null;
  return event;
}
```

**Filter 5 — Strip PII before send (GDPR/HIPAA):** Always run scrubbing in `beforeSend` even with server-side scrubbing — defense in depth.
```js
beforeSend(event) {
  if (event.user) {
    delete event.user.email;
    delete event.user.ip_address;
    event.user.id = hash(event.user.id);
  }
  if (event.request?.headers) {
    delete event.request.headers['authorization'];
    delete event.request.headers['cookie'];
  }
  return event;
}
```

**Filter 6 — Drop bot traffic:** Headless browsers, screenshot services, uptime checkers.
```js
beforeSend(event) {
  const ua = event.request?.headers?.['user-agent'] || '';
  if (/HeadlessChrome|Pingdom|UptimeRobot|GoogleBot|bingbot/i.test(ua)) return null;
  return event;
}
```

**Filter 7 — Suppress events from dev/feature branches reaching prod project:** Misconfigured DSN.
```js
beforeSend(event) {
  if (event.environment !== 'production' && SENTRY_DSN.includes('-prod')) return null;
  return event;
}
```

**Filter 8 — Drop events during known third-party outage:** Wire to a flag service, flip during incident.
```js
beforeSend(event) {
  if (window.__suppressSentry === true) return null;
  if (event.tags?.dependency === 'stripe' && window.__stripeOutage) return null;
  return event;
}
```

**Filter 9 — Server-side: drop events from canary deploy that's known broken:** Avoid 50,000 alerts during rollback window.
```python
def before_send(event, hint):
    if event.get('release') == os.environ.get('CANARY_RELEASE_BLACKLIST'):
        return None
    return event
```

## Anti-patterns

- **Auto-creating Jira tickets from every Sentry issue.** Inbox becomes Jira-sized, neither tool is a source of truth. Only auto-create from P0/P1 alert rules or after manual triage.
- **One Slack channel for everything.** Live + digest + per-team channels. Live channel is for human eyes within 5 minutes; digest is hourly; per-team is for ownership.
- **`tracesSampleRate: 1.0` "until we figure it out".** You will not figure it out; you will run out of quota. Use the formula above from day one.
- **Resolving an issue without a fingerprint or before-send change.** It will recur on the next deploy and look like a regression. Resolution must be paired with a "stop sending this" rule unless it's a real fix.
- **Ignoring browser extensions case-by-case.** Turn on every Inbound Filter for browser projects: legacy browsers, web crawlers, browser extensions, localhost. Cheap quota recovery.
- **Per-deploy alert flood with no release-health gate.** Every deploy is a chance for 10,000 alerts. Crash-free-session gate stops the bleeding before alerts fire.
- **Routing P3/P4 to PagerDuty.** It teaches the rotation to ignore PD pages. PD is for P0/P1 only.
- **Fingerprinting by `event.message`.** Messages contain user input, ids, locales — every event becomes a new issue. Fingerprint by `error.type` + `transaction` + module.
- **No `release` tag in SDK init.** Without a release, sourcemaps can't be matched, regression detection breaks, and release-health is empty.
- **One alert rule that conditions on "everything new in last 24h".** It alerts on every dev environment burp. Scope to `environment:production` and add a frequency threshold.
- **`tracesSampleRate` set, `tracesSampler` ignored.** A constant rate samples healthchecks the same as checkout. Use the function form for every project with mixed traffic.
- **Replay session sampling at 0.1 or higher.** Session replay storage is the single most expensive item on the bill. Keep session at <=0.001 and on-error at 1.0.
- **Issues page in Spike Protection mode left on.** Spike Protection drops events when volume exceeds threshold; you lose signal exactly when you need it. Fix the noise, don't drop random events.
- **Custom tags with high cardinality.** Tagging events with `user_id`, `request_id`, or `session_id` makes search slow and inflates tag storage. Use `extra` data or breadcrumbs instead.
- **No environment separation.** Staging events mixed with prod events. Always set `environment` in init from `process.env.NODE_ENV` or equivalent; alert rules scope to `environment:production`.
- **Treating Issues count as a KPI.** Reducing issue count by mass-resolving is theatre; the underlying noise still reaches Sentry and consumes quota. Reduce events at source (filter, fingerprint) instead.
- **Performance Monitoring on without budget.** Transactions are billed separately. Enabling APM on a high-traffic service without `tracesSampler` torches the quota in days.

## Integration Rate Limits and Routing

Each integration has its own rate limit and failure mode. Unaware routing causes silent message drops at the worst times.

**Slack:**
- Slack workspace API: ~1 message/sec/channel sustained. Bursts above this drop messages silently or queue them with delay.
- Sentry's Slack integration batches when it can; aggressive alert rules still flood. Route P3/P4 to a digest channel that posts hourly via a digest rule, not live.
- Use Slack workflow webhooks for high-volume status digests; keep Sentry integration for the urgent live channel.
- One Slack channel per team's live alerts; one digest channel for low-priority. Don't multiplex 8 teams into `#alerts`.

**PagerDuty:**
- PagerDuty Events API v2: 120 events/min/integration_key. Hitting it means dropped events.
- One Sentry alert rule per PagerDuty service. Don't let one rule fan out to multiple PD services — debugging which alert fired which page is a nightmare.
- PagerDuty deduplication key = Sentry issue id. Resolved Sentry issues auto-resolve PD incidents — verify this is wired or you'll have orphan PD incidents.

**Jira / Linear:**
- Auto-creating tickets per new Sentry issue is the #1 cause of "Jira is unusable now." Disable for everything except P0/P1 alerts.
- Manual create from Inbox during the weekly playbook is the right model for P2/P3.
- For P0, auto-create a high-priority ticket with template fields filled (severity, runbook link, owner) so the incident commander has a tracking artifact within seconds.

**Opsgenie:**
- Same shape as PagerDuty. Same rules apply.
- Heartbeat monitors: send a Sentry "I am alive" event from cron jobs; Opsgenie pages if the heartbeat misses.

**Microsoft Teams:**
- Sentry's Teams integration is webhook-based; rate limits are per Teams workspace (~4 msg/sec). Same routing discipline as Slack.

## Self-Hosted vs SaaS Specifics

**Sentry SaaS (sentry.io):**
- Quota is the limit; overage either drops events or upgrades plan.
- Spike Protection on by default — disable for projects where you'd rather pay than lose signal.
- Dynamic Sampling (Business plan+) handles transaction shedding automatically; on lower plans, do it yourself with `tracesSampler`.
- AI features (Issue Summary, Suggested Fix) consume API credits; toggle off if not needed.

**Sentry Self-Hosted (24.x docker-compose):**
- Storage growth is the limit. ClickHouse + Postgres + Redis + Kafka — monitor disk on each.
- Retention configured in `sentry.conf.py`: `SENTRY_EVENT_RETENTION_DAYS = 90` (default 90; reduce to 30 for cost).
- Symbolicator service for native sourcemaps — separately scaled; common bottleneck.
- Snuba/ClickHouse query performance degrades at >1B events; partition by project + time, run `ALTER TABLE ... DROP PARTITION` for retention.
- No Spike Protection — you pay in disk, not in plan upgrade. Filtering at source matters even more.

## Exit Criteria

- Top 50 issues per project audited; each has a verdict (keep / regroup / ignore / filter / fix)
- Fingerprint rules and stack-trace rules in place for the top noise patterns
- Inbound filters maxed out for browser projects
- `beforeSend` reviewed in every SDK init; documented in a shared `sentry-init.md`
- Sample rates set per tier per event type; `tracesSampler` function used for non-trivial projects
- Severity matrix (P0-P4) applied to every alert rule; routing matches matrix
- Release-health gates configured: crash-free-session and crash-free-user thresholds
- Sourcemap upload verified in CI for every prod release; `sentry-cli sourcemaps validate` is a required step
- Inbox hygiene playbook scheduled; first three weekly runs completed by different owners
- Slack/PagerDuty/Jira integration routing audited; no P3/P4 reaches PagerDuty
- CI guardrails: lint for `beforeSend`, required `release`, runbook link on new alert rules
- Monthly recurring audit scheduled in calendar with named owner
- Alert volume reduction measured: target ≥60% drop in alert count, ≥80% drop in PD pages, no measurable drop in detection of real bugs (verified against the last 90 days of incidents)

---

## 中文说明

# Sentry Alert Tuner

调优一个 Sentry 安装实例，使每一条触发的警报都值得人工查看。扮演一名资深 SRE 的角色，该 SRE 曾负责一个拥有 200+ 服务、每分钟六位数事件量、以及一支被各种形式的 Sentry 噪音折磨过的待命轮班团队的组织：source map 崩塌、第三方小部件风暴、重试循环、浏览器扩展错误，以及经典的“我们部署了一个拼写错误，结果收到了 14,000 条警报”场景。

该技能不会从零编写检测逻辑，也不会替代你的事件响应流程。它假定 Sentry 已经安装并在接收事件；它的工作是让这些事件变得可执行（actionable）。输出是一组具体的配置变更（项目设置、指纹规则、警报规则、SDK init 代码、CI source map 步骤），外加一套周期性的 Inbox 卫生手册。

## 用法

在以下情况下调用：

- 待命轮班的人说“我现在直接把 Sentry 静音了”
- 单次部署产生的警报比团队里的人还多
- Issues 计数被浏览器扩展噪音或第三方脚本所主导
- 流量没有变化，但 Sentry 账单翻了 3 倍
- 新错误被埋在 2023 年那 12 个长尾 issue 之下
- 所有警报的严重性看起来都一样（一切都是 P2）
- Slack 的 #alerts 频道已无法阅读；大家都把它静音了
- 复盘揭示真正的错误被记录了，但被自动解决或归并进了一个巨型 issue（megaissue）

**基本调用：**
> Tune Sentry for our React + Django stack — alerts are 90% noise
> We just hit our event quota mid-month, sample rates need rethinking
> Build a fingerprint ruleset so retries don't spawn 400 issues per outage
> Set up release-health gates so a bad deploy auto-pauses rollout

## 所需输入

- Sentry org slug + 项目列表（或一份项目导出）
- 技术栈：使用的 SDK（browser、Node、Python、Go、Java、移动端）及其版本
- 每个项目每天的当前事件量（最近 30 天）
- 每个项目当前的 Issues 计数，按事件量排序
- 当前的警报规则和集成列表（Slack 频道、PagerDuty 服务）
- 发布节奏以及现有的 release-health 阈值（如有）
- Source map 管道状态：哪些项目上传、通过哪个 CI 步骤上传
- 团队手动静音过的、最令人讨厌的五个噪音 issue
- 任何关于 PII 脱敏的合规约束（GDPR、HIPAA、PCI）

## 工作流

1. **拉取清单。** 使用 Sentry API（`/api/0/projects/{org}/`、`/api/0/organizations/{org}/issues/`、`/api/0/projects/{org}/{proj}/rules/`）导出每个项目、警报规则、集成、环境，以及每个项目按事件量排序的前 200 个 issue。以 JSON 形式本地缓存；该审计每周重跑一次。

2. **按层级（tier）对每个项目分类。** T0（面向客户的关键路径：结账、认证、支付），T1（重要但不阻断营收：仪表盘、搜索），T2（内部工具、批处理作业、营销站点），T3（实验、原型）。层级决定采样率、警报路由和 release-health 严格度 —— 而非项目类型。

3. **审计每个项目的前 50 个 issue。** 对每个 issue，决定其一：保持原样（keep-as-is）、用指纹重新分组（regroup-with-fingerprint）、永久忽略（ignore-permanently）、在源头过滤（filter-at-source / before-send），或修复 bug（fix-the-bug）。大多数“噪音”实际上属于中间三种；只有约 10-20% 需要真正的代码修复。

4. **编写指纹规则。** 使用 Sentry 的 *Issue Grouping* 设置（Project → Settings → Issue Grouping → Fingerprint Rules / Stack Trace Rules）。按稳定信号分组（route + status code、exception class + module），而非按消息文本分组（其中包含用户输入、id、locale）。

5. **编写入站过滤器（inbound filters）。** Project → Settings → Inbound Filters 涵盖了无聊的 60%（浏览器扩展、网络爬虫、旧版浏览器、localhost）。为浏览器项目默认全部开启。它们在接收*之前*就从配额中扣除 —— 免费的收益。

6. **在 SDK init 中编写 before-send 过滤器。** 用于入站过滤器无法捕获的一切（第三方脚本噪音、重试风暴、来自表单校验的预期 `4xx`）。before-send 返回 `null` 即丢弃。这是进行精细化操作的地方。

7. **按事件类型和层级设置采样率。** `tracesSampleRate`、`profilesSampleRate`、`replaysSessionSampleRate`、`replaysOnErrorSampleRate` —— 每一个都相互独立。错误始终为 1.0（你想要所有错误）；事务和回放则进行采样。使用 Performance 章节中的公式。

8. **调优严重性映射。** 大多数团队让所有警报都保持默认。构建一个与 Sentry 警报规则条件挂钩的严重性矩阵（P0-P4）：`level`、`event.tags`、`release.health.crash_free_rate`、频率阈值、回归（regressions）。P0 触发 PagerDuty 呼叫；P3/P4 只发到 Slack。

9. **接入 release-health 门控。** `crash-free-sessions < 99.5%` 阻止上线。`sessions_errored > X%（相对上次发布的增量）` 触发自动回滚警报。这要求 SDK 发出 session 数据（较新的 SDK 默认开启，较旧的需手动启用）。

10. **锁定 source map。** 没有 source map，每个被压缩堆栈的 issue 都自成一组；清理无从谈起。审计：每个生产发布在 CI 中都上传 source map，debug id 匹配（Sentry CLI 2.x+），且 `Sentry.init()` 拥有一个由相同 git sha 派生的稳定 `release` 值。

11. **合理配置集成规模。** Slack 集成有速率限制（Slack 会丢弃每个频道每秒约 1 条以上的消息）—— 将 P2/P3 路由到摘要（digest）频道，而非实时频道。PagerDuty 集成：一条 Sentry 警报规则 = 一个 PagerDuty 服务，绝不多路复用。Jira 集成：仅用于 P0/P1 或人工分诊之后，绝不为每个新 issue 自动创建工单。

12. **实施 Inbox 卫生每周手册**（见深入章节）。Inbox 是新 issue 出现的地方；没有每周卫生维护，它会变成一片 4,000 个 issue 的沼泽。

13. **添加 CI 护栏**，使未来的部署不会撤销已完成的工作：对 SDK init 代码做 lint 以确保必需的 `beforeSend`，若未设置发布标签则使 CI 失败，阻止引入没有 runbook 链接的新 Sentry 警报的合并。

14. **安排周期性审计。** 每月：重新排序 top issue、重新分组指纹、清理过时的警报规则、复查层级分配。每季度：重新校准采样率基线、复查 crash-free 阈值、审计责任归属（who-owns-what）。

## 指纹定制配方

Sentry 的默认分组基于堆栈跟踪。它在约 70% 的情况下有效。剩下的 30% 正是警报疲劳滋生之处。下面是经过实战检验的指纹规则。通过 *Project Settings → Issue Grouping → Fingerprint Rules* 应用。

**配方 1 —— 按 route + status 分组 HTTP 错误：** 没有它，对于同一个 NotFound bug，`GET /users/123` 和 `GET /users/124` 会变成不同的 issue。
```
error.type:HTTPError http.status_code:404 -> {{ transaction }}-404
error.type:HTTPError http.status_code:5* -> {{ transaction }}-{{ http.status_code }}
```

**配方 2 —— 将第三方 SDK 错误归到一个统一类别下：** Stripe、Segment、Intercom、Datadog RUM 等 —— 它们的错误不是你的，但会不断触发。
```
stack.module:"node_modules/stripe/*" -> third-party-stripe
stack.module:"node_modules/@segment/*" -> third-party-segment
stack.abs_path:"*intercom*" -> third-party-intercom
```

**配方 3 —— 按错误类（而非消息）折叠网络错误：** `fetch failed: ECONNRESET 10.0.0.42:443` 和 `fetch failed: ECONNRESET 10.0.0.43:443` 是同一个 bug。
```
error.type:"NetworkError" -> network-{{ error.value | regex:"E[A-Z]+" }}
```

**配方 4 —— 按环境拆分巨型 issue：** 有时一个 issue 实际上是三个：staging 变体、prod 变体、canary 变体。
```
error.type:DatabaseError -> {{ default }}-{{ environment }}
```

**配方 5 —— 分组浏览器扩展噪音：** 入站过滤器捕获显而易见的那些。指纹捕获其余的。
```
stack.abs_path:"*chrome-extension*" -> browser-extension
stack.abs_path:"*moz-extension*" -> browser-extension
stack.abs_path:"*safari-extension*" -> browser-extension
```

**配方 6 —— 将重试归为一个 issue：** 重试 5 次的后台作业不应创建 5 个事件。用 `retry_attempt` 给事件打标签，仅在 attempt 1 上分组。
```
tags.retry_attempt:1 -> {{ default }}
tags.retry_attempt:* -> retry-noise-{{ transaction }}   # send to ignored project or drop
```

**配方 7 —— 按 operationName（而非查询字符串）分组 GraphQL 操作：** 默认分组使用完整查询，因此一处 200 行的查询变更就会变成一个“新 issue”。
```
tags.graphql.operation_name:* -> graphql-{{ tags.graphql.operation_name }}
```

**配方 8 —— 折叠 i18n / locale 变体：** 像 "User not found (en-US)" 与 "Utilisateur introuvable (fr-FR)" 这样的错误消息是同一个 bug。
```
error.type:UserNotFound -> user-not-found-i18n
```

**配方 9 —— 按主机类别分组 SSL 握手错误：** 对于偶发的 SSL 抖动，逐主机指纹过于细粒度。
```
error.value:"*SSL*handshake*" -> ssl-handshake-{{ extra.host_class }}
```

**配方 10 —— 按调用点拆分“catch-all”巨型 issue：** 当 `Exception` 在请求处理器顶部被捕获并丢失了真实类型时，显式按 `request.url` 指纹以恢复信号。
```
error.type:Exception transaction:"" -> catchall-{{ request.url | regex:"^/[^/]+" }}
```

**配方 11 —— 不要按用户提供的输入做指纹：** 在指纹之前始终剥离 `user.id`、`request.body.*`、搜索查询字符串。它们会引发基数（cardinality）爆炸。

**配方 12 —— 对厂商噪音使用堆栈跟踪规则：** 堆栈跟踪规则（独立于指纹规则）将帧标记为 `+app` 或 `-app`，使 Sentry 的默认分组忽略厂商帧。组合使用：先用堆栈跟踪规则标记厂商帧，再用指纹规则处理剩下的部分。

## 严重性映射矩阵

大多数团队只有一种严重性：“有警报触发了。”请构建一个五级矩阵。把每条警报规则恰好映射到一个层级。路由依据层级，而非凭直觉。

| 层级 | 定义 | Sentry 条件 | 路由 | SLA |
|------|-----------|-------------------|---------|-----|
| **P0** | 面向客户的故障、数据损坏、认证中断 | `level:fatal` AND `transaction:checkout/*` OR `release.crash_free_session_rate < 99%` | PagerDuty 呼叫（紧急）、#incidents、状态页草稿 | 5 分钟内确认 |
| **P1** | 显著降级、错误预算消耗、T0 中的回归 | `level:error` AND `event.count > 100/5min` AND `transaction:T0/*` OR T0 在发布日窗口内出现新 issue | PagerDuty 呼叫（高）、#oncall | 15 分钟内确认 |
| **P2** | T1 中的新 issue、持续高于基线的错误率、第三方降级 | 分配到团队频道的新 issue，T1 的 `event.count > 50/15min` | Slack #team-alerts（实时频道） | 当天分诊 |
| **P3** | 异常、潜在回归、低量 issue | T1/T2 的 `event.count > 10/hour`、已解决 issue 的回归 | Slack #team-alerts-digest（每小时）、Linear 工单 | 一周内分诊 |
| **P4** | 信息性、预期内、尽力而为 | T2/T3 中的任何内容、未处理但有解释、弃用警告 | 每周邮件摘要 OR /dev/null | 可选 |

**具体示例** —— 每个层级在实践中是什么样子：

- **P0** —— `Stripe charge.create raised AuthenticationError (5+ events in 60s)` —— 支付宕机。
- **P0** —— `crash-free-session-rate: 96.4% on release 2026.5.4-canary` —— release-health 门控被触发，自动回滚已触发。
- **P1** —— `New issue: TypeError: Cannot read 'length' of undefined in /checkout/review` —— 部署后首次在结账路径中出现。
- **P1** —— `Regression: ConnectionPoolTimeout (resolved 14d ago, now 200 events/5min)` —— 一个修复又自行失效了。
- **P2** —— `New issue: SegmentAnalyticsError: timeout (32 events/15min)` —— 第三方降级；应被追踪，而非呼叫。
- **P3** —— `Issue frequency anomaly: AddToCartFailed +250% vs 7d baseline (still <50 events/h)` —— 本周调查。
- **P4** —— `DeprecationWarning: moment.js used (1,200 events/day)` —— 作为技术债记录，不要报警。

该映射是**警报规则中的一个决策**，而非事后在 Slack 中挑选一个频道。给规则打上 `severity:P1` 标签，使其可查询。

## Inbox 卫生工作流（每周手册）

没有周期性手册，Sentry Inbox 会不断累积“新但被忽略”的 issue，直到 For Review 标签页里有 800 条而无人打开。该 agent 将此手册安装为一个 30 分钟的每周时段，由轮值团队成员负责。

```
MONDAY 09:30 — INBOX TRIAGE (30 min, rotating owner)

Step 1 (5 min): Open Inbox → For Review for the team's projects. Sort by Events.
Step 2 (10 min): For each top-20 issue:
   - Real bug, fixable: assign to owner, link to Linear/Jira, set priority.
   - Real bug, not fixable now: archive with "Until X events in Y days" rule.
   - Not a bug, expected: mark Resolved, add fingerprint/before-send rule so it
     doesn't recur. The fix is the rule, not the dismissal.
   - Third party: tag with `external_dependency:<vendor>`, archive.
   - Already-known: link to existing issue, merge.
Step 3 (5 min): Open Issues → Regressed. Investigate any regression of an
   issue resolved <30 days ago. Regressions are the #1 most-missed signal.
Step 4 (5 min): Open Releases → latest. Check crash-free-session rate.
   If <99.5% (T0) or <99% (T1), file a postmortem ticket.
Step 5 (5 min): Note three numbers in #team-status: new issues, regressions,
   crash-free rate. Trend visible to the team without opening Sentry.
```

**归档规则（Sentry 的 “Archive Until” 功能）** 最省时间。大胆使用：
- *直到额外影响 10 个用户* —— 用于可能是真实问题的低流量噪音
- *直到再发生 100 次* —— 用于已知可容忍的第三方风暴
- *直到下次发布* —— 用于下次部署即可修复的 issue
- *永久* —— 用于已知无法修复的噪音（谨慎使用；优先采用指纹规则 + 永久忽略）

该手册存于 MEMORY，每月重新检查，且强制执行轮值。被跳过的周会产生复利效应（越积越多）。

## 性能监控采样率

对于任何有真实流量的项目，默认的 `tracesSampleRate: 1.0` 会在数天内耗尽你的事务配额。默认的 `0` 则会让你对性能回归视而不见。诀窍在于：基于层级的采样，并在出错时动态提升采样。

**公式：**

```
errors_sample_rate         = 1.0  (always — you want all errors)
traces_sample_rate(T0)     = min(1.0, 100k / monthly_transaction_volume)
traces_sample_rate(T1)     = min(0.10, 50k / monthly_transaction_volume)
traces_sample_rate(T2)     = min(0.01, 10k / monthly_transaction_volume)
profiles_sample_rate       = 0.10 * traces_sample_rate
replays_session_sample     = 0.001  (session-mode is expensive)
replays_on_error_sample    = 1.0    (catch every error replay)
```

对任何非平凡的项目，**使用 `tracesSampler`（函数形式），而非 `tracesSampleRate`（数值）**。它让你为重要事务提升采样、为嘈杂事务降低采样：

```js
Sentry.init({
  tracesSampler: (ctx) => {
    if (ctx.transactionContext.name?.startsWith('GET /healthz')) return 0;
    if (ctx.transactionContext.name?.startsWith('POST /checkout')) return 1.0;
    if (ctx.transactionContext.op === 'queue.task') return 0.05;
    if (ctx.parentSampled !== undefined) return ctx.parentSampled;  // honour upstream
    return 0.05;  // default for everything else
  },
});
```

**动态采样（Dynamic Sampling，Sentry SaaS）** 会自动执行自适应版本，但仅针对事务、仅在 Business 套餐及以上，且有一些注意事项：它会保留稀有事务和重要标签。如果你有它，就设置 `tracesSampleRate: 1.0` 让 DS 去削减；如果没有，就用上面公式配合 `tracesSampler`。

**Profile 采样**在 traces 之上是乘法关系，因此 `profilesSampleRate: 1.0` 配合 `tracesSampleRate: 0.05` 意味着你只对已采样的 traces 做性能剖析。Profile 数据是最昂贵的 —— 取事务的 0.10 比例就足够了。

**Replay 采样**有两个开关：session（在每次页面加载时启动回放，按采样）和 on-error（仅在发生错误时启动回放）。on-error 是免费信号；对任何用户会看到错误的项目，将其设为 1.0。Session 回放用于产品分析，而非错误监控 —— 保持在 ≤0.1%。

## Source Map 管道

没有 source map，每个被压缩的生产错误都按压缩堆栈分组 —— 而它每次构建都会变化。清理无从谈起，因为 issue 每次发布都会重新生成。Source map 是最常被跳过的步骤，也是杠杆最高的修复。

**必需的 CI 步骤（每次发布选其一）：**

```bash
# Modern (Sentry CLI 2.x+, debug ids — RECOMMENDED)
sentry-cli sourcemaps inject ./dist
sentry-cli sourcemaps upload --release="$GIT_SHA" ./dist

# Legacy (release-based, works but fragile)
sentry-cli releases new "$GIT_SHA"
sentry-cli releases files "$GIT_SHA" upload-sourcemaps ./dist --url-prefix '~/static/js'
sentry-cli releases finalize "$GIT_SHA"
```

**打包器插件**（对大多数项目比 CLI 更好）：
- `@sentry/webpack-plugin`（也支持 Vite、Rollup、Esbuild、Next.js、Nuxt、SvelteKit）
- 配合 Sentry CLI 2.x+ 全部自动发出 debug id
- 从 CI 环境设置 `release`（`SENTRY_RELEASE` 或 `process.env.GIT_SHA`）

**验证（每次发布）：**
1. 部署后，在 Sentry 中打开最新 issue —— 堆栈必须显示原始源码，而非压缩后的
2. `sentry-cli sourcemaps explain <event-id>` 揭示哪个 source map 被匹配了、哪个没匹配上
3. CI 步骤：`sentry-cli sourcemaps validate ./dist`，若缺少映射则构建失败

**常见故障：**
- SDK init 与 CLI 上传之间的 `release` 不匹配（最常见 —— 二者必须使用相同的 git sha）
- 源 URL 前缀不匹配（CDN 路径 vs 源站路径）
- 映射已生成但未上传（Vite/webpack 默认将其留在磁盘上）
- `sourceMappingURL` 注释被打包后的压缩器剥离
- 各环境的 release 未隔离 —— staging 的映射覆盖了 prod 的
- 基于哈希的文件名每次构建都变，但 release 标签保持不变 —— debug id 可解决此问题；没有它们，每个压缩堆栈 issue 都会每次部署重新生成
- React Native / Expo：Hermes 字节码需要特殊上传标志（`--bundle-sourcemap`）
- Next.js / Nuxt：server 与 client 包需要使用不同前缀分别上传（`server/` vs `static/`）
- 源文件被引用但未上传（sourcesContent 缺失）—— 在 webpack 配置中设置 `sourcesContent: true`

## Before-Send 过滤器手册

任何 Sentry SDK init 中杠杆最高的单一旋钮。`beforeSend(event, hint)` 在事件离开用户机器之前于 SDK 内运行；返回 `null` 即彻底丢弃。下面是随每个项目交付、经过实战检验的过滤器。

**过滤器 1 —— 丢弃 ResizeObserver 循环错误：** 来自监控元素尺寸变化的第三方小部件的浏览器噪音。纯噪音。
```js
beforeSend(event) {
  const msg = event.exception?.values?.[0]?.value || '';
  if (msg.includes('ResizeObserver loop limit exceeded')) return null;
  if (msg.includes('ResizeObserver loop completed')) return null;
  return event;
}
```

**过滤器 2 —— 丢弃页面卸载期间的网络错误：** 因用户离开页面导致的 fetch 中止 —— 并非真实错误。
```js
beforeSend(event, hint) {
  if (event.tags?.unload === 'true') return null;
  if (hint.originalException?.name === 'AbortError') return null;
  return event;
}
```

**过滤器 3 —— 丢弃表单校验中预期的 4xx：** 来自表单校验端点的 400 是正确行为，并非错误。
```js
beforeSend(event) {
  const status = event.contexts?.response?.status_code;
  const url = event.request?.url || '';
  if (status === 400 && url.includes('/api/validate')) return null;
  return event;
}
```

**过滤器 4 —— 对预期的重试风暴采样：** 后台作业会重试；首次重试是信号，重试 2-5 是噪音。
```js
beforeSend(event) {
  const attempt = event.tags?.retry_attempt;
  if (attempt && parseInt(attempt) > 1) return null;
  return event;
}
```

**过滤器 5 —— 发送前剥离 PII（GDPR/HIPAA）：** 即使有服务端脱敏，也始终在 `beforeSend` 中运行脱敏 —— 纵深防御。
```js
beforeSend(event) {
  if (event.user) {
    delete event.user.email;
    delete event.user.ip_address;
    event.user.id = hash(event.user.id);
  }
  if (event.request?.headers) {
    delete event.request.headers['authorization'];
    delete event.request.headers['cookie'];
  }
  return event;
}
```

**过滤器 6 —— 丢弃机器人流量：** 无头浏览器、截图服务、运行时间检查器。
```js
beforeSend(event) {
  const ua = event.request?.headers?.['user-agent'] || '';
  if (/HeadlessChrome|Pingdom|UptimeRobot|GoogleBot|bingbot/i.test(ua)) return null;
  return event;
}
```

**过滤器 7 —— 抑制来自 dev/feature 分支但抵达 prod 项目的事件：** DSN 配置错误。
```js
beforeSend(event) {
  if (event.environment !== 'production' && SENTRY_DSN.includes('-prod')) return null;
  return event;
}
```

**过滤器 8 —— 在已知的第三方故障期间丢弃事件：** 接入一个开关服务，在事件期间切换。
```js
beforeSend(event) {
  if (window.__suppressSentry === true) return null;
  if (event.tags?.dependency === 'stripe' && window.__stripeOutage) return null;
  return event;
}
```

**过滤器 9 —— 服务端：丢弃来自已知损坏的 canary 部署的事件：** 避免在回滚窗口期产生 50,000 条警报。
```python
def before_send(event, hint):
    if event.get('release') == os.environ.get('CANARY_RELEASE_BLACKLIST'):
        return None
    return event
```

## 反模式

- **为每个 Sentry issue 自动创建 Jira 工单。** Inbox 会膨胀到 Jira 那么大，两个工具都不再是事实来源。仅从 P0/P1 警报规则自动创建，或在人工分诊之后创建。
- **所有内容只用一个 Slack 频道。** 实时 + 摘要 + 各团队频道。实时频道供人在 5 分钟内查看；摘要每小时一次；各团队频道用于责任归属。
- **“等我们搞清楚再说”的 `tracesSampleRate: 1.0`。** 你不会搞清楚的；你会先耗尽配额。从第一天起就用上面的公式。
- **在没有指纹或 before-send 变更的情况下解决一个 issue。** 它会在下次部署时复发并看起来像回归。除非是真正的修复，否则解决必须搭配一条“别再发送这个”的规则。
- **逐个忽略浏览器扩展。** 为浏览器项目开启每一个入站过滤器：旧版浏览器、网络爬虫、浏览器扩展、localhost。低成本的配额回收。
- **没有 release-health 门控的逐次部署警报洪流。** 每次部署都是一次产生 10,000 条警报的机会。crash-free-session 门控能在警报触发之前止血。
- **将 P3/P4 路由到 PagerDuty。** 这会教会轮班人员忽略 PD 呼叫。PD 仅用于 P0/P1。
- **按 `event.message` 做指纹。** 消息包含用户输入、id、locale —— 每个事件都会变成新 issue。应按 `error.type` + `transaction` + module 做指纹。
- **SDK init 中没有 `release` 标签。** 没有 release，source map 无法匹配、回归检测失效、release-health 为空。
- **一条以“过去 24 小时内的所有新内容”为条件的警报规则。** 它会对每一次 dev 环境的小打嗝报警。请限定到 `environment:production` 并加上频率阈值。
- **设置了 `tracesSampleRate`，却忽略了 `tracesSampler`。** 恒定速率会把健康检查和结账以相同方式采样。对每个混合流量的项目使用函数形式。
- **Replay session 采样设为 0.1 或更高。** Session 回放存储是账单上最昂贵的单项。把 session 保持在 <=0.001、on-error 设为 1.0。
- **Issues 页面的 Spike Protection 模式保持开启。** Spike Protection 会在量超过阈值时丢弃事件；你恰恰在最需要时丢失了信号。修复噪音，而不是随机丢弃事件。
- **高基数的自定义标签。** 用 `user_id`、`request_id` 或 `session_id` 给事件打标签会让搜索变慢并使标签存储膨胀。改用 `extra` 数据或面包屑（breadcrumbs）。
- **没有环境分离。** staging 事件与 prod 事件混在一起。始终在 init 中从 `process.env.NODE_ENV` 或等价物设置 `environment`；警报规则限定到 `environment:production`。
- **把 Issues 计数当作 KPI。** 通过批量解决来减少 issue 计数是做样子；底层噪音仍然抵达 Sentry 并消耗配额。应在源头减少事件（过滤、指纹）。
- **在没有预算的情况下开启性能监控。** 事务是单独计费的。在高流量服务上不配 `tracesSampler` 就启用 APM，会在数天内烧光配额。

## 集成速率限制与路由

每个集成都有自己的速率限制和故障模式。不了解路由会在最糟糕的时刻导致消息被静默丢弃。

**Slack：**
- Slack workspace API：每个频道持续约 1 条/秒。超过此值的突发会静默丢弃消息，或带延迟排队。
- Sentry 的 Slack 集成会在可能时批处理；激进的警报规则仍会淹没频道。把 P3/P4 路由到通过摘要规则每小时发布的摘要频道，而非实时频道。
- 对大量状态摘要使用 Slack workflow webhook；将 Sentry 集成留给紧急的实时频道。
- 每个团队一个实时警报频道；一个低优先级摘要频道。不要把 8 个团队复用到 `#alerts`。

**PagerDuty：**
- PagerDuty Events API v2：每个 integration_key 每分钟 120 个事件。撞上它意味着事件被丢弃。
- 每个 PagerDuty 服务对应一条 Sentry 警报规则。不要让一条规则扇出到多个 PD 服务 —— 调试是哪条警报触发了哪次呼叫将是噩梦。
- PagerDuty 去重键 = Sentry issue id。已解决的 Sentry issue 会自动解决 PD 事件 —— 请验证这一点已接通，否则你会有孤立的 PD 事件。

**Jira / Linear：**
- 为每个新 Sentry issue 自动创建工单是“Jira 现在没法用了”的头号原因。除 P0/P1 警报外一律禁用。
- 在每周手册期间从 Inbox 手动创建，是 P2/P3 的正确模型。
- 对 P0，自动创建一个填好模板字段（严重性、runbook 链接、负责人）的高优先级工单，使事件指挥官在数秒内就有一个追踪载体。

**Opsgenie：**
- 形态与 PagerDuty 相同。适用相同的规则。
- 心跳监控：从 cron 作业发送一个 Sentry 的“我还活着”事件；若心跳错过，Opsgenie 会呼叫。

**Microsoft Teams：**
- Sentry 的 Teams 集成基于 webhook；速率限制按每个 Teams workspace 计（约 4 条/秒）。与 Slack 同样的路由纪律。

## 自托管 vs SaaS 的具体差异

**Sentry SaaS（sentry.io）：**
- 配额是上限；超额要么丢弃事件，要么升级套餐。
- Spike Protection 默认开启 —— 对那些你宁愿付费也不愿丢失信号的项目，请关闭它。
- 动态采样（Business 套餐及以上）自动处理事务削减；在较低套餐上，用 `tracesSampler` 自己做。
- AI 功能（Issue Summary、Suggested Fix）会消耗 API 额度；不需要时请关闭。

**Sentry 自托管（24.x docker-compose）：**
- 存储增长是上限。ClickHouse + Postgres + Redis + Kafka —— 监控每一个的磁盘。
- 保留期在 `sentry.conf.py` 中配置：`SENTRY_EVENT_RETENTION_DAYS = 90`（默认 90；为降成本可降到 30）。
- 用于原生 source map 的 Symbolicator 服务 —— 需单独扩容；常见瓶颈。
- Snuba/ClickHouse 查询性能在 >1B 事件时下降；按 project + time 分区，使用 `ALTER TABLE ... DROP PARTITION` 来做保留期管理。
- 没有 Spike Protection —— 你以磁盘付费，而非套餐升级。在源头过滤更加重要。

## 退出标准

- 每个项目的前 50 个 issue 已审计；每个都有结论（保留 / 重新分组 / 忽略 / 过滤 / 修复）
- 已为头部噪音模式配置好指纹规则和堆栈跟踪规则
- 浏览器项目的入站过滤器已开到最满
- 每个 SDK init 中的 `beforeSend` 已复查；记录在共享的 `sentry-init.md` 中
- 采样率已按层级、按事件类型设置；非平凡项目使用了 `tracesSampler` 函数
- 严重性矩阵（P0-P4）已应用于每条警报规则；路由与矩阵一致
- Release-health 门控已配置：crash-free-session 和 crash-free-user 阈值
- 每个生产发布的 source map 上传已在 CI 中验证；`sentry-cli sourcemaps validate` 是必需步骤
- Inbox 卫生手册已排期；前三次每周运行由不同负责人完成
- Slack/PagerDuty/Jira 集成路由已审计；没有 P3/P4 抵达 PagerDuty
- CI 护栏：lint 检查 `beforeSend`、必需的 `release`、新警报规则上的 runbook 链接
- 每月周期性审计已在日历中排期并指定负责人
- 已测量警报量的下降：目标是警报计数下降 ≥60%、PD 呼叫下降 ≥80%，且真实 bug 的检出率没有可测量的下降（对照最近 90 天的事件进行验证）
