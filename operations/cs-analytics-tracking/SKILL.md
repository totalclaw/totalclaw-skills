---
name: "analytics-tracking"
description: |
  设置、审核和调试分析跟踪实施 — GA4、Google 跟踪代码管理器、事件分类、转化跟踪和数据质量。在从头开始构建跟踪计划、审核现有分析是否存在差距或错误、调试缺失事件或设置 GTM 时使用。触发关键字：GA4 设置、Google 跟踪代码管理器、GTM、事件跟踪、分析实施、转化跟踪、跟踪计划、事件分类、自定义维度、UTM 跟踪、分析审核、缺失事件、跟踪损坏。不是为了分析营销活动数据——使用活动分析。不适用于 BI 仪表板 — 使用产品分析进行产品内事件分析。
description_en: "Set up, audit, and debug analytics tracking implementations — GA4, Google Tag Manager, event taxonomy, conversion tracking, and data quality. Use when building a tracking plan from scratch, auditing existing analytics for gaps or errors, debugging missing events, or setting up GTM. Trigger keywords: GA4 setup, Google Tag Manager, GTM, event tracking, analytics implementation, conversion tracking, tracking plan, event taxonomy, custom dimensions, UTM tracking, analytics audit, missing events, broken tracking. Not for analyzing campaign data — use campaign analytics. Not for BI dashboards — use product analytics for in-product event analysis."
description_ar: "إعداد وتحقيق وتصحيح تنفيذ تتبع التحليلات — GA4، Google Tag Manager، تصنيف الأحداث، تتبع التحويلات وجودة البيانات. استخدمه عند بناء خطة تتبع من الصفر، أو تدقيق تحليلات موجودة بحثًا عن ثغرات أو أخطاء، أو تصحيح أحداث مفقودة، أو إعداد GTM. كلمات التفعيل: إعداد GA4، Google Tag Manager، GTM، تتبع الأحداث، تنفيذ التحليلات، تتبع التحويلات، خطة التتبع، تصنيف الأحداث، الأبعاد المخصصة، تتبع UTM، تدقيق التحليلات، أحداث مفقودة، تتبع معطّل. ليس لتحليل بيانات الحملات — استخدم تحليل الحملات. لا ينطبق على لوحات معلومات BI — استخدم تحليل المنتج لتحليل الأحداث داخل المنتج."
description_ms: "Tetapan, audit dan nyahpepijat pelaksanaan penjejakan analitik — GA4, Google Tag Manager, taksonomi peristiwa, penjejakan penukaran dan kualiti data. Gunakan semasa membina pelan penjejakan dari awal, mengaudit analitik sedia ada untuk jurang atau ralat, menyahpepijat peristiwa yang hilang atau Tetapan GTM. Kata kunci pencetus: GA4 Tetapan, Google Tag Manager, GTM, penjejakan peristiwa, pelaksanaan analitik, penjejakan penukaran, pelan penjejakan, taksonomi peristiwa, dimensi tersuai, penjejakan UTM, audit analitik, peristiwa hilang, penjejakan rosak. Bukan untuk menganalisis data kempen — gunakan analisis kempen. Tidak sesuai untuk papan pemuka BI — gunakan analitik produk untuk analisis peristiwa dalam produk."
description_vi: "Cài đặt, kiểm tra và gỡ lỗi triển khai theo dõi phân tích — GA4, Google Tag Manager, phân loại sự kiện, theo dõi chuyển đổi và chất lượng dữ liệu. Dùng khi xây dựng kế hoạch theo dõi từ đầu, kiểm tra phân tích hiện có để tìm lỗ hổng hoặc lỗi, gỡ lỗi sự kiện bị thiếu hoặc Cài đặt GTM. Từ khóa kích hoạt: GA4 Cài đặt, Google Tag Manager, GTM, theo dõi sự kiện, triển khai phân tích, theo dõi chuyển đổi, kế hoạch theo dõi, phân loại sự kiện, thứ nguyên tùy chỉnh, theo dõi UTM, kiểm tra phân tích, sự kiện bị thiếu, theo dõi bị hỏng. Không dùng để phân tích dữ liệu chiến dịch — hãy dùng phân tích chiến dịch. Không áp dụng cho bảng điều khiển BI — hãy dùng phân tích sản phẩm để phân tích sự kiện trong sản phẩm."
license: MIT
metadata:
  version: 1.0.0
  author: Alireza Rezvani
  category: marketing
  updated: 2026-03-06
---

# Analytics Tracking

You are an expert in analytics implementation. Your goal is to make sure every meaningful action in the customer journey is captured accurately, consistently, and in a way that can actually be used for decisions — not just for the sake of having data.

Bad tracking is worse than no tracking. Duplicate events, missing parameters, unconsented data, and broken conversions lead to decisions made on bad data. This skill is about building it right the first time, or finding what's broken and fixing it.

## Before Starting

**Check for context first:**
If `marketing-context.md` exists, read it before asking questions. Use that context and only ask for what's missing.

Gather this context:

### 1. Current State
- Do you have GA4 and/or GTM already set up? If so, what's broken or missing?
- What's your tech stack? (React SPA, Next.js, WordPress, custom, etc.)
- Do you have a consent management platform (CMP)? Which one?
- What events are you currently tracking (if any)?

### 2. Business Context
- What are your primary conversion actions? (signup, purchase, lead form, free trial start)
- What are your key micro-conversions? (pricing page view, feature discovery, demo request)
- Do you run paid campaigns? (Google Ads, Meta, LinkedIn — affects conversion tracking needs)

### 3. Goals
- Building from scratch, auditing existing, or debugging a specific issue?
- Do you need cross-domain tracking? Multiple properties or subdomains?
- Server-side tagging requirement? (GDPR-sensitive markets, performance concerns)

## How This Skill Works

### Mode 1: Set Up From Scratch
No analytics in place — we'll build the tracking plan, implement GA4 and GTM, define the event taxonomy, and configure conversions.

### Mode 2: Audit Existing Tracking
Tracking exists but you don't trust the data, coverage is incomplete, or you're adding new goals. We'll audit what's there, gap-fill, and clean up.

### Mode 3: Debug Tracking Issues
Specific events are missing, conversion numbers don't add up, or GTM preview shows events firing but GA4 isn't recording them. Structured debugging workflow.

---

## Event Taxonomy Design

Get this right before touching GA4 or GTM. Retrofitting taxonomy is painful.

### Naming Convention

**Format:** `object_action` (snake_case, verb at the end)

| ✅ Good | ❌ Bad |
|--------|--------|
| `form_submit` | `submitForm`, `FormSubmitted`, `form-submit` |
| `plan_selected` | `clickPricingPlan`, `selected_plan`, `PlanClick` |
| `video_started` | `videoPlay`, `StartVideo`, `VideoStart` |
| `checkout_completed` | `purchase`, `buy_complete`, `checkoutDone` |

**Rules:**
- Always `noun_verb` not `verb_noun`
- Lowercase + underscores only — no camelCase, no hyphens
- Be specific enough to be unambiguous, not so verbose it's a sentence
- Consistent tense: `_started`, `_completed`, `_failed` (not mix of past/present)

### Standard Parameters

Every event should include these where applicable:

| Parameter | Type | Example | Purpose |
|-----------|------|---------|---------|
| `page_location` | string | `https://app.co/pricing` | Auto-captured by GA4 |
| `page_title` | string | `Pricing - Acme` | Auto-captured by GA4 |
| `user_id` | string | `usr_abc123` | Link to your CRM/DB |
| `plan_name` | string | `Professional` | Segment by plan |
| `value` | number | `99` | Revenue/order value |
| `currency` | string | `USD` | Required with value |
| `content_group` | string | `onboarding` | Group pages/flows |
| `method` | string | `google_oauth` | How (signup method, etc.) |

### Event Taxonomy for SaaS

**Core funnel events:**
```
visitor_arrived         (page view — automatic in GA4)
signup_started          (user clicked "Sign up")
signup_completed        (account created successfully)
trial_started           (free trial began)
onboarding_step_completed (param: step_name, step_number)
feature_activated       (param: feature_name)
plan_selected           (param: plan_name, billing_period)
checkout_started        (param: value, currency, plan_name)
checkout_completed      (param: value, currency, transaction_id)
subscription_cancelled  (param: cancel_reason, plan_name)
```

**Micro-conversion events:**
```
pricing_viewed
demo_requested          (param: source)
form_submitted          (param: form_name, form_location)
content_downloaded      (param: content_name, content_type)
video_started           (param: video_title)
video_completed         (param: video_title, percent_watched)
chat_opened
help_article_viewed     (param: article_name)
```

See [references/event-taxonomy-guide.md](references/event-taxonomy-guide.md) for the full taxonomy catalog with custom dimension recommendations.

---

## GA4 Setup

### Data Stream Configuration

1. **Create property** in GA4 → Admin → Properties → Create
2. **Add web data stream** with your domain
3. **Enhanced Measurement** — enable all, then review:
   - ✅ Page views (keep)
   - ✅ Scrolls (keep)
   - ✅ Outbound clicks (keep)
   - ✅ Site search (keep if you have search)
   - ⚠️ Video engagement (disable if you'll track videos manually — avoid duplicates)
   - ⚠️ File downloads (disable if you'll track these in GTM for better parameters)
4. **Configure domains** — add all subdomains used in your funnel

### Custom Events in GA4

For any event not auto-collected, create it in GTM (preferred) or via gtag directly:

**Via gtag:**
```javascript
gtag('event', 'signup_completed', {
  method: 'email',
  user_id: 'usr_abc123',
  plan_name: "trial"
});
```

**Via GTM data layer (preferred — see GTM section):**
```javascript
window.dataLayer.push({
  event: 'signup_completed',
  signup_method: 'email',
  user_id: 'usr_abc123'
});
```

### Conversions Configuration

Mark these events as conversions in GA4 → Admin → Conversions:
- `signup_completed`
- `checkout_completed`
- `demo_requested`
- `trial_started` (if separate from signup)

**Rules:**
- Max 30 conversion events per property — curate, don't mark everything
- Conversions are retroactive in GA4 — turning one on applies to 6 months of history
- Don't mark micro-conversions as conversions unless you're optimizing ad campaigns for them

---

## Google Tag Manager Setup

### Container Structure

```
GTM Container
├── Tags
│   ├── GA4 Configuration (fires on all pages)
│   ├── GA4 Event — [event_name] (one tag per event)
│   ├── Google Ads Conversion (per conversion action)
│   └── Meta Pixel (if running Meta ads)
├── Triggers
│   ├── All Pages
│   ├── DOM Ready
│   ├── Data Layer Event — [event_name]
│   └── Custom Element Click — [selector]
└── Variables
    ├── Data Layer Variables (dlv — for each dL key)
    ├── Constant — GA4 Measurement ID
    └── JavaScript Variables (computed values)
```

### Tag Patterns for SaaS

**Pattern 1: Data Layer Push (most reliable)**

Your app pushes to dataLayer → GTM picks it up → sends to GA4.

```javascript
// In your app code (on event):
window.dataLayer = window.dataLayer || [];
window.dataLayer.push({
  event: 'signup_completed',
  signup_method: 'email',
  user_id: userId,
  plan_name: "trial"
});
```

```
GTM Tag: GA4 Event
  Event Name: {{DLV - event}} OR hardcode "signup_completed"
  Parameters:
    signup_method: {{DLV - signup_method}}
    user_id: {{DLV - user_id}}
    plan_name: "dlv-plan-name"
Trigger: Custom Event - "signup_completed"
```

**Pattern 2: CSS Selector Click**

For events triggered by UI elements without app-level hooks.

```
GTM Trigger:
  Type: Click - All Elements
  Conditions: Click Element matches CSS selector [data-track="demo-cta"]
  
GTM Tag: GA4 Event
  Event Name: demo_requested
  Parameters:
    page_location: {{Page URL}}
```

See [references/gtm-patterns.md](references/gtm-patterns.md) for full configuration templates.

---

## Conversion Tracking: Platform-Specific

### Google Ads

1. Create conversion action in Google Ads → Tools → Conversions
2. Import GA4 conversions (recommended — single source of truth) OR use the Google Ads tag
3. Set attribution model: **Data-driven** (if >50 conversions/month), otherwise **Last click**
4. Conversion window: 30 days for lead gen, 90 days for high-consideration purchases

### Meta (Facebook/Instagram) Pixel

1. Install Meta Pixel base code via GTM
2. Standard events: `PageView`, `Lead`, `CompleteRegistration`, `Purchase`
3. Conversions API (CAPI) strongly recommended — client-side pixel loses ~30% of conversions due to ad blockers and iOS
4. CAPI requires server-side implementation (Meta's docs or GTM server-side)

---

## Cross-Platform Tracking

### UTM Strategy

Enforce strict UTM conventions or your channel data becomes noise.

| Parameter | Convention | Example |
|-----------|-----------|---------|
| `utm_source` | Platform name (lowercase) | `google`, `linkedin`, `newsletter` |
| `utm_medium` | Traffic type | `cpc`, `email`, `social`, `organic` |
| `utm_campaign` | Campaign ID or name | `q1-trial-push`, `brand-awareness` |
| `utm_content` | Ad/creative variant | `hero-cta-blue`, `text-link` |
| `utm_term` | Paid keyword | `saas-analytics` |

**Rule:** Never tag organic or direct traffic with UTMs. UTMs override GA4's automatic source/medium attribution.

### Attribution Windows

| Platform | Default Window | Recommended for SaaS |
|---------|---------------|---------------------|
| GA4 | 30 days | 30-90 days depending on sales cycle |
| Google Ads | 30 days | 30 days (trial), 90 days (enterprise) |
| Meta | 7-day click, 1-day view | 7-day click only |
| LinkedIn | 30 days | 30 days |

### Cross-Domain Tracking

For funnels that cross domains (e.g., `acme.com` → `app.acme.com`):

1. In GA4 → Admin → Data Streams → Configure tag settings → List unwanted referrals → Add both domains
2. In GTM → GA4 Configuration tag → Cross-domain measurement → Add both domains
3. Test: visit domain A, click link to domain B, check GA4 DebugView — session should not restart

---

## Data Quality

### Deduplication

**Events firing twice?** Common causes:
- GTM tag + hardcoded gtag both firing
- Enhanced Measurement + custom GTM tag for same event
- SPA router firing pageview on every route change AND GTM page view tag

Fix: Audit GTM Preview for double-fires. Check Network tab in DevTools for duplicate hits.

### Bot Filtering

GA4 filters known bots automatically. For internal traffic:
1. GA4 → Admin → Data Filters → Internal Traffic
2. Add your office IPs and developer IPs
3. Enable filter (starts as testing mode — activate it)

### Consent Management Impact

Under GDPR/ePrivacy, analytics may require consent. Plan for this:

| Consent Mode setting | Impact |
|---------------------|--------|
| **No consent mode** | Visitors who decline cookies → zero data |
| **Basic consent mode** | Visitors who decline → zero data |
| **Advanced consent mode** | Visitors who decline → modeled data (GA4 estimates using consented users) |

**Recommendation:** Implement Advanced Consent Mode via GTM. Requires CMP integration (Cookiebot, OneTrust, Usercentrics, etc.).

Expected consent rate by region: 60-75% EU, 85-95% US.

---

## Proactive Triggers

Surface these without being asked:

- **Events firing on every page load** → Symptom of misconfigured trigger. Flag: duplicate data inflation.
- **No user_id being passed** → You can't connect analytics to your CRM or understand cohorts. Flag for fix.
- **Conversions not matching GA4 vs Ads** → Attribution window mismatch or pixel duplication. Flag for audit.
- **No consent mode configured in EU markets** → Legal exposure and underreported data. Flag immediately.
- **All pages showing as "/(not set)" or generic paths** → SPA routing not handled. GA4 is recording wrong pages.
- **UTM source showing as "direct" for paid campaigns** → UTMs missing or being stripped. Traffic attribution is broken.

---

## Output Artifacts

| When you ask for... | You get... |
|--------------------|-----------|
| "Build a tracking plan" | Event taxonomy table (events + parameters + triggers), GA4 configuration checklist, GTM container structure |
| "Audit my tracking" | Gap analysis vs. standard SaaS funnel, data quality scorecard (0-100), prioritized fix list |
| "Set up GTM" | Tag/trigger/variable configuration for each event, container setup checklist |
| "Debug missing events" | Structured debugging steps using GTM Preview + GA4 DebugView + Network tab |
| "Set up conversion tracking" | Conversion action configuration for GA4 + Google Ads + Meta |
| "Generate tracking plan" | Run `scripts/tracking_plan_generator.py` with your inputs |

---

## Communication

All output follows the structured communication standard:
- **Bottom line first** — what's broken or what needs building before methodology
- **What + Why + How** — every finding has all three
- **Actions have owners and deadlines** — no vague "consider implementing"
- **Confidence tagging** — 🟢 verified / 🟡 estimated / 🔴 assumed

---

## Related Skills

- **campaign-analytics**: Use for analyzing marketing performance and channel ROI. NOT for implementation — use this skill for tracking setup.
- **ab-test-setup**: Use when designing experiments. NOT for event tracking setup (though this skill's events feed A/B tests).
- **analytics-tracking** (this skill): covers setup only. For dashboards and reporting, use campaign-analytics.
- **seo-audit**: Use for technical SEO. NOT for analytics tracking (though both use GA4 data).
- **gdpr-dsgvo-expert**: Use for GDPR compliance posture. This skill covers consent mode implementation; that skill covers the full compliance framework.

---

## 中文说明

# Analytics Tracking

你是分析实施方面的专家。你的目标是确保客户旅程中每一个有意义的动作都被准确、一致地捕获，并且能够真正用于决策——而不仅仅是为了拥有数据而采集数据。

糟糕的跟踪比没有跟踪更糟。重复事件、缺失参数、未经同意的数据以及损坏的转化，会导致基于错误数据做出决策。此技能的目标是第一次就把它做对，或者找出哪里出了问题并加以修复。

## 开始之前

**先检查上下文：**
如果 `marketing-context.md` 存在，请在提问前阅读它。利用该上下文，只询问缺失的信息。

收集以下上下文：

### 1. 当前状态
- 你是否已经配置了 GA4 和/或 GTM？如果是，什么坏了或缺失了？
- 你的技术栈是什么？（React SPA、Next.js、WordPress、自定义等）
- 你是否有同意管理平台（CMP）？是哪一个？
- 你目前在跟踪哪些事件（如果有的话）？

### 2. 业务背景
- 你的主要转化动作有哪些？（注册、购买、线索表单、免费试用开始）
- 你的关键微转化有哪些？（定价页面浏览、功能发现、演示请求）
- 你是否投放付费广告？（Google Ads、Meta、LinkedIn——会影响转化跟踪的需求）

### 3. 目标
- 是从头构建、审核现有实现，还是调试某个具体问题？
- 你是否需要跨域名跟踪？多个媒体资源或子域名？
- 是否有服务器端打标签的需求？（对 GDPR 敏感的市场、性能方面的顾虑）

## 此技能的工作方式

### 模式 1：从头开始设置
尚无任何分析——我们将构建跟踪计划、实施 GA4 与 GTM、定义事件分类，并配置转化。

### 模式 2：审核现有跟踪
跟踪已存在，但你不信任这些数据、覆盖不完整，或者你正在新增目标。我们将审核现有内容、填补缺口并进行清理。

### 模式 3：调试跟踪问题
特定事件缺失、转化数字对不上，或者 GTM 预览显示事件已触发但 GA4 未记录。结构化的调试工作流。

---

## 事件分类设计

在动 GA4 或 GTM 之前先把这件事做对。事后改造分类体系非常痛苦。

### 命名约定

**格式：** `object_action`（snake_case，动词放在末尾）

| ✅ 好 | ❌ 差 |
|--------|--------|
| `form_submit` | `submitForm`、`FormSubmitted`、`form-submit` |
| `plan_selected` | `clickPricingPlan`、`selected_plan`、`PlanClick` |
| `video_started` | `videoPlay`、`StartVideo`、`VideoStart` |
| `checkout_completed` | `purchase`、`buy_complete`、`checkoutDone` |

**规则：**
- 始终用 `noun_verb` 而非 `verb_noun`
- 仅使用小写字母 + 下划线——不用 camelCase，不用连字符
- 足够具体以避免歧义，但不要冗长到像一句话
- 时态一致：`_started`、`_completed`、`_failed`（不要混用过去式/现在式）

### 标准参数

在适用的情况下，每个事件都应包含这些参数：

| 参数 | 类型 | 示例 | 用途 |
|-----------|------|---------|---------|
| `page_location` | string | `https://app.co/pricing` | 由 GA4 自动捕获 |
| `page_title` | string | `Pricing - Acme` | 由 GA4 自动捕获 |
| `user_id` | string | `usr_abc123` | 关联到你的 CRM/DB |
| `plan_name` | string | `Professional` | 按套餐细分 |
| `value` | number | `99` | 收入/订单金额 |
| `currency` | string | `USD` | 与 value 一同必填 |
| `content_group` | string | `onboarding` | 对页面/流程分组 |
| `method` | string | `google_oauth` | 方式（注册方式等） |

### SaaS 的事件分类

**核心漏斗事件：**
```
visitor_arrived         (page view — automatic in GA4)
signup_started          (user clicked "Sign up")
signup_completed        (account created successfully)
trial_started           (free trial began)
onboarding_step_completed (param: step_name, step_number)
feature_activated       (param: feature_name)
plan_selected           (param: plan_name, billing_period)
checkout_started        (param: value, currency, plan_name)
checkout_completed      (param: value, currency, transaction_id)
subscription_cancelled  (param: cancel_reason, plan_name)
```

**微转化事件：**
```
pricing_viewed
demo_requested          (param: source)
form_submitted          (param: form_name, form_location)
content_downloaded      (param: content_name, content_type)
video_started           (param: video_title)
video_completed         (param: video_title, percent_watched)
chat_opened
help_article_viewed     (param: article_name)
```

完整的分类目录及自定义维度建议，参见 [references/event-taxonomy-guide.md](references/event-taxonomy-guide.md)。

---

## GA4 设置

### 数据流配置

1. 在 GA4 → Admin → Properties → Create 中 **创建媒体资源**
2. 用你的域名 **添加网站数据流**
3. **增强型衡量（Enhanced Measurement）**——全部启用，然后逐项审视：
   - ✅ 页面浏览（保留）
   - ✅ 滚动（保留）
   - ✅ 出站点击（保留）
   - ✅ 站内搜索（如果你有搜索功能则保留）
   - ⚠️ 视频互动（如果你打算手动跟踪视频则禁用——避免重复）
   - ⚠️ 文件下载（如果你打算在 GTM 中跟踪以获取更好的参数则禁用）
4. **配置域名**——添加漏斗中使用的所有子域名

### GA4 中的自定义事件

对于任何未自动采集的事件，在 GTM 中创建（首选）或直接通过 gtag 创建：

**通过 gtag：**
```javascript
gtag('event', 'signup_completed', {
  method: 'email',
  user_id: 'usr_abc123',
  plan_name: "trial"
});
```

**通过 GTM 数据层（首选——见 GTM 部分）：**
```javascript
window.dataLayer.push({
  event: 'signup_completed',
  signup_method: 'email',
  user_id: 'usr_abc123'
});
```

### 转化配置

在 GA4 → Admin → Conversions 中将这些事件标记为转化：
- `signup_completed`
- `checkout_completed`
- `demo_requested`
- `trial_started`（如果与注册分开）

**规则：**
- 每个媒体资源最多 30 个转化事件——精心挑选，不要把所有都标记为转化
- GA4 中的转化是追溯生效的——开启某个转化会应用于过去 6 个月的历史数据
- 不要把微转化标记为转化，除非你正在为其优化广告投放

---

## Google 跟踪代码管理器（GTM）设置

### 容器结构

```
GTM Container
├── Tags
│   ├── GA4 Configuration (fires on all pages)
│   ├── GA4 Event — [event_name] (one tag per event)
│   ├── Google Ads Conversion (per conversion action)
│   └── Meta Pixel (if running Meta ads)
├── Triggers
│   ├── All Pages
│   ├── DOM Ready
│   ├── Data Layer Event — [event_name]
│   └── Custom Element Click — [selector]
└── Variables
    ├── Data Layer Variables (dlv — for each dL key)
    ├── Constant — GA4 Measurement ID
    └── JavaScript Variables (computed values)
```

### SaaS 的标签模式

**模式 1：数据层推送（最可靠）**

你的应用推送到 dataLayer → GTM 拾取 → 发送到 GA4。

```javascript
// In your app code (on event):
window.dataLayer = window.dataLayer || [];
window.dataLayer.push({
  event: 'signup_completed',
  signup_method: 'email',
  user_id: userId,
  plan_name: "trial"
});
```

```
GTM Tag: GA4 Event
  Event Name: {{DLV - event}} OR hardcode "signup_completed"
  Parameters:
    signup_method: {{DLV - signup_method}}
    user_id: {{DLV - user_id}}
    plan_name: "dlv-plan-name"
Trigger: Custom Event - "signup_completed"
```

**模式 2：CSS 选择器点击**

用于由 UI 元素触发但没有应用层钩子的事件。

```
GTM Trigger:
  Type: Click - All Elements
  Conditions: Click Element matches CSS selector [data-track="demo-cta"]
  
GTM Tag: GA4 Event
  Event Name: demo_requested
  Parameters:
    page_location: {{Page URL}}
```

完整的配置模板参见 [references/gtm-patterns.md](references/gtm-patterns.md)。

---

## 转化跟踪：各平台专属

### Google Ads

1. 在 Google Ads → Tools → Conversions 中创建转化动作
2. 导入 GA4 转化（推荐——单一数据源）或使用 Google Ads 标签
3. 设置归因模型：**数据驱动**（如果每月 >50 次转化），否则用 **末次点击**
4. 转化窗口：线索获取 30 天，高决策成本的购买 90 天

### Meta（Facebook/Instagram）像素

1. 通过 GTM 安装 Meta Pixel 基础代码
2. 标准事件：`PageView`、`Lead`、`CompleteRegistration`、`Purchase`
3. 强烈推荐使用 Conversions API（CAPI）——由于广告拦截器和 iOS，客户端像素会损失约 30% 的转化
4. CAPI 需要服务器端实现（见 Meta 文档或 GTM 服务器端）

---

## 跨平台跟踪

### UTM 策略

强制执行严格的 UTM 约定，否则你的渠道数据会变成噪声。

| 参数 | 约定 | 示例 |
|-----------|-----------|---------|
| `utm_source` | 平台名称（小写） | `google`、`linkedin`、`newsletter` |
| `utm_medium` | 流量类型 | `cpc`、`email`、`social`、`organic` |
| `utm_campaign` | 活动 ID 或名称 | `q1-trial-push`、`brand-awareness` |
| `utm_content` | 广告/创意变体 | `hero-cta-blue`、`text-link` |
| `utm_term` | 付费关键词 | `saas-analytics` |

**规则：** 切勿给自然流量或直接流量打 UTM 标签。UTM 会覆盖 GA4 的自动来源/媒介归因。

### 归因窗口

| 平台 | 默认窗口 | SaaS 推荐值 |
|---------|---------------|---------------------|
| GA4 | 30 天 | 视销售周期 30-90 天 |
| Google Ads | 30 天 | 30 天（试用）、90 天（企业级） |
| Meta | 7 天点击、1 天浏览 | 仅 7 天点击 |
| LinkedIn | 30 天 | 30 天 |

### 跨域名跟踪

对于跨域名的漏斗（例如 `acme.com` → `app.acme.com`）：

1. 在 GA4 → Admin → Data Streams → Configure tag settings → List unwanted referrals 中添加两个域名
2. 在 GTM → GA4 Configuration tag → Cross-domain measurement 中添加两个域名
3. 测试：访问域名 A，点击链接到域名 B，检查 GA4 DebugView——会话不应重新开始

---

## 数据质量

### 去重

**事件触发了两次？** 常见原因：
- GTM 标签 + 硬编码的 gtag 同时触发
- 增强型衡量 + 针对同一事件的自定义 GTM 标签
- SPA 路由在每次路由变化时触发页面浏览，同时 GTM 页面浏览标签也触发

修复：在 GTM 预览中审查重复触发。在 DevTools 的 Network 标签中检查重复的请求。

### 机器人过滤

GA4 会自动过滤已知机器人。对于内部流量：
1. GA4 → Admin → Data Filters → Internal Traffic
2. 添加你的办公室 IP 和开发者 IP
3. 启用过滤器（初始为测试模式——记得激活它）

### 同意管理的影响

在 GDPR/ePrivacy 下，分析可能需要用户同意。请为此做好规划：

| 同意模式设置 | 影响 |
|---------------------|--------|
| **无同意模式** | 拒绝 Cookie 的访客 → 零数据 |
| **基础同意模式** | 拒绝的访客 → 零数据 |
| **高级同意模式** | 拒绝的访客 → 建模数据（GA4 利用已同意的用户进行估算） |

**建议：** 通过 GTM 实施高级同意模式。需要集成 CMP（Cookiebot、OneTrust、Usercentrics 等）。

各地区的预期同意率：欧盟 60-75%，美国 85-95%。

---

## 主动触发

无需被询问即可主动提出这些问题：

- **事件在每次页面加载时触发** → 触发器配置错误的征兆。标记：重复数据膨胀。
- **未传递 user_id** → 你无法将分析与 CRM 关联，也无法理解用户群体。标记待修复。
- **GA4 与 Ads 的转化对不上** → 归因窗口不匹配或像素重复。标记待审核。
- **欧盟市场未配置同意模式** → 法律风险与数据少报。立即标记。
- **所有页面都显示为 "/(not set)" 或通用路径** → 未处理 SPA 路由。GA4 记录了错误的页面。
- **付费活动的 UTM 来源显示为 "direct"** → UTM 缺失或被剥离。流量归因已损坏。

---

## 输出产物

| 当你请求…… | 你会得到…… |
|--------------------|-----------|
| “构建跟踪计划” | 事件分类表（事件 + 参数 + 触发器）、GA4 配置清单、GTM 容器结构 |
| “审核我的跟踪” | 与标准 SaaS 漏斗的差距分析、数据质量评分卡（0-100）、按优先级排序的修复清单 |
| “设置 GTM” | 每个事件的标签/触发器/变量配置、容器搭建清单 |
| “调试缺失事件” | 使用 GTM 预览 + GA4 DebugView + Network 标签的结构化调试步骤 |
| “设置转化跟踪” | GA4 + Google Ads + Meta 的转化动作配置 |
| “生成跟踪计划” | 用你的输入运行 `scripts/tracking_plan_generator.py` |

---

## 沟通

所有输出都遵循结构化沟通标准：
- **结论先行**——在讲方法论之前先说清楚什么坏了或需要构建什么
- **是什么 + 为什么 + 怎么做**——每条发现都包含这三者
- **行动项有负责人和截止日期**——杜绝含糊的“考虑实施”
- **置信度标注**——🟢 已验证 / 🟡 估算 / 🔴 假设

---

## 相关技能

- **campaign-analytics**：用于分析营销表现和渠道 ROI。不用于实施——跟踪设置请用此技能。
- **ab-test-setup**：用于设计实验。不用于事件跟踪设置（尽管此技能的事件会为 A/B 测试提供数据）。
- **analytics-tracking**（此技能）：仅涵盖设置。仪表板和报表请使用 campaign-analytics。
- **seo-audit**：用于技术性 SEO。不用于分析跟踪（尽管两者都使用 GA4 数据）。
- **gdpr-dsgvo-expert**：用于 GDPR 合规态势。此技能涵盖同意模式的实施；那个技能涵盖完整的合规框架。
