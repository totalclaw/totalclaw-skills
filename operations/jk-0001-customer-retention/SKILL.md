---
name: customer-retention
description: |
  为个体企业家制定并执行客户保留策略。在减少客户流失、提高客户终身价值、建立忠诚度计划、重新吸引不活跃用户或创建以保留为中心的产品和沟通策略时使用。涵盖客户流失分析、保留群体、生命周期营销、赢回活动和忠诚度机制。触发“客户保留”、“减少客户流失”、“留住客户”、“提高客户保留”、“客户流失率”、“客户忠诚度”、“赢回活动”。
description_en: >-
  Develop and execute customer retention strategies for solopreneurs. Use when reducing churn, increasing customer lifetime value, building loyalty programs, re-engaging inactive users, or creating retention-focused product and communication strategies. Covers churn analysis, retention cohorts, lifecycle marketing, win-back campaigns, and loyalty mechanisms. Triggers: "customer retention", "reduce churn", "keep customers", "improve customer retention", "churn rate", "customer loyalty", "win-back campaign".
description_ar: >-
  تطوير وتنفيذ استراتيجية الاحتفاظ بالعملاء لأعمال رائد الأعمال الفردي. يُستخدم عند تقليل التسرّب، أو زيادة القيمة الدائمة للعميل، أو بناء برامج ولاء، أو إعادة جذب المستخدمين غير النشطين، أو إنشاء استراتيجيات منتج وتواصل تركز على الاحتفاظ. يغطي تحليل التسرّب وأفواج الاحتفاظ والتسويق عبر دورة الحياة وحملات الاستعادة وآليات الولاء. التفعيل: "الاحتفاظ بالعملاء"، "تقليل التسرّب"، "الحفاظ على العملاء"، "تحسين الاحتفاظ بالعملاء"، "معدل تسرّب العملاء"، "ولاء العملاء"، "حملة استعادة".
description_ms: >-
  Rangka dan laksanakan strategi pengekalan pelanggan untuk usahawan individu. Gunakan semasa mengurangkan churn pelanggan, meningkatkan nilai seumur hidup pelanggan, membina program kesetiaan, menarik semula pengguna tidak aktif atau mencipta produk dan strategi komunikasi berfokuskan pengekalan. Merangkumi analisis churn, kohort pengekalan, pemasaran kitaran hayat, kempen menang semula dan mekanisme kesetiaan. Cetusan "pengekalan pelanggan", "kurangkan churn", "kekalkan pelanggan", "tingkatkan pengekalan pelanggan", "kadar churn pelanggan", "kesetiaan pelanggan", "kempen menang semula".
description_vi: >-
  Xây dựng và thực hiện chiến lược giữ chân khách hàng cho doanh nhân cá nhân. Sử dụng khi giảm tỷ lệ rời bỏ, tăng giá trị trọn đời của khách hàng, xây dựng chương trình trung thành, thu hút lại người dùng không hoạt động hoặc tạo chiến lược sản phẩm và giao tiếp tập trung vào giữ chân. Bao gồm phân tích rời bỏ, nhóm giữ chân, tiếp thị vòng đời, chiến dịch giành lại và cơ chế trung thành. Kích hoạt "giữ chân khách hàng", "giảm rời bỏ", "giữ khách hàng", "tăng giữ chân khách hàng", "tỷ lệ rời bỏ", "trung thành khách hàng", "chiến dịch giành lại".

---

# Customer Retention

## Overview
Retention is the foundation of sustainable growth. It costs 5-7x more to acquire a new customer than to keep an existing one. For solopreneurs, improving retention by even 5% can dramatically increase lifetime value and profitability. This playbook shows you how to measure, understand, and improve retention systematically.

---

## Step 1: Measure Your Retention

You can't improve what you don't measure. Start by calculating your retention and churn rates.

**Key metrics:**

**Churn Rate (monthly):**
```
Churn Rate = (Customers Lost in Month / Customers at Start of Month) × 100
```
Example: Started month with 100 customers, lost 5 → 5% churn rate

**Retention Rate (monthly):**
```
Retention Rate = 100% - Churn Rate
```
Example: 5% churn = 95% retention

**Cohort Retention:**
Track what % of customers stick around after 1 month, 3 months, 6 months, 12 months.

Example:
```
Jan Cohort (100 customers signed up in Jan):
  Month 1: 90 still active (90% retention)
  Month 3: 75 still active (75% retention)
  Month 6: 65 still active (65% retention)
  Month 12: 55 still active (55% retention)
```

**Benchmarks (SaaS):**
- **Healthy:** Monthly churn < 5%, 12-month retention > 70%
- **Needs work:** Monthly churn 5-10%, 12-month retention 50-70%
- **Critical:** Monthly churn > 10%, 12-month retention < 50%

**Where to track:** Your payment processor (Stripe, Paddle), CRM, or manual spreadsheet for small customer counts.

---

## Step 2: Understand WHY Customers Churn

Churn has patterns. Identify the top reasons so you can address them systematically.

**How to find out why:**

### Method 1: Cancellation survey
When someone cancels, ask them why (1-2 questions max):
```
"We're sorry to see you go. What's the main reason you're canceling?"
  - Not using it enough
  - Too expensive
  - Missing a feature I need
  - Found a better alternative
  - Product didn't deliver expected value
  - Other: [text field]
```

### Method 2: Exit interviews (for high-value customers)
If a customer paying $100+/month cancels, reach out personally:
```
"Hey [Name], saw you canceled. Totally understand if the timing isn't right.
Would you be open to a 10-min call? I'd love to understand what wasn't working
so we can improve for future customers."
```

### Method 3: Churn cohort analysis
Look at customers who churned vs. those who stayed. What's different?
- Did churned customers have lower usage in their first 30 days?
- Did they skip onboarding steps?
- Did they have a specific profile (industry, company size, use case)?

**Common churn reasons and what they tell you:**
- "Not using it enough" → Onboarding problem or product didn't fit their workflow
- "Too expensive" → Pricing/value mismatch or they didn't see ROI
- "Missing a feature" → Product gap (track which features are requested most)
- "Found a better alternative" → Competitive positioning issue
- "Didn't deliver expected value" → Product-market fit problem or messaging mismatch

---

## Step 3: Retention Strategy by Customer Lifecycle Stage

Different stages require different retention tactics.

### Stage 1: First 7 Days (Onboarding)
**Goal:** Get them to activation (see customer-onboarding skill)

**Tactics:**
- Welcome email sequence (see email-marketing skill)
- In-app onboarding flow (tooltips, checklists)
- Quick win template or tutorial
- Proactive check-in (automated or manual): "How's it going? Need help?"

**Why this matters:** Most churn happens in the first 30 days. Fix onboarding, fix half your churn.

### Stage 2: Days 8-90 (Habit Formation)
**Goal:** Turn them into regular users

**Tactics:**
- Usage-triggered emails: "You haven't logged in in 7 days — here's what you're missing"
- Feature discovery emails: "Did you know you can [do X]?"
- Weekly/monthly usage reports: "Here's what you accomplished this month"
- Engagement loops: In-app notifications for new content, features, or milestones

**Metric to track:** Weekly Active Users (WAU) or Monthly Active Users (MAU). Engaged users don't churn.

### Stage 3: Month 4+ (Ongoing Value)
**Goal:** Keep delivering value, prevent complacency

**Tactics:**
- Product updates and new features (show you're actively improving)
- Customer success check-ins: Quarterly email or call for high-value customers
- Exclusive content or community access (make them feel special)
- Cross-sell or upsell: "Based on how you're using X, you might benefit from Y"

**Metric to track:** NPS (Net Promoter Score) — are they likely to recommend you?

### Stage 4: At-Risk (Low engagement or cancellation intent)
**Goal:** Win them back before they churn

**Tactics:**
- Re-engagement email campaign (see Step 4)
- Personal outreach (if high-value): "Noticed you haven't been active — everything okay?"
- Special offer or discount (last resort): "We'd love to keep you — here's 30% off next month"

**Trigger:** User hasn't logged in for 30 days, or usage dropped 50%+ from baseline.

---

## Step 4: Build a Re-Engagement Campaign

For users who've gone inactive but haven't canceled yet, a re-engagement campaign can bring them back.

**Re-engagement email sequence (3-5 emails over 14 days):**

```
EMAIL 1 (Day 0): "We miss you!"
  Subject: "Still getting value from [Product]?"
  Body: Acknowledge they've been away. Ask if something's blocking them. Offer help.

EMAIL 2 (Day 3): "Here's what you're missing"
  Subject: "3 things you can do with [Product] this week"
  Body: Share quick wins or new features. Reframe the value.

EMAIL 3 (Day 7): "One-click back in"
  Subject: "Your account is ready — pick up where you left off"
  Body: Direct link to their account or a specific feature. Remove friction to re-engage.

EMAIL 4 (Day 10): "Can we help?"
  Subject: "What's one thing we could do better?"
  Body: Ask for feedback. Make them feel heard. Offer a call or direct message.

EMAIL 5 (Day 14): "Last call"
  Subject: "We don't want to see you go"
  Body: Mention upcoming cancellation (if auto-renewing). Offer a discount or pause option.
```

**Response rate:** 5-15% of inactive users will re-engage from a well-designed campaign.

---

## Step 5: Build Customer Loyalty

Loyal customers stay longer, spend more, and refer others. Build loyalty proactively.

**Loyalty tactics:**

| Tactic | How | When to Use |
|---|---|---|
| **Loyalty program** | Points or rewards for usage, referrals, or tenure | B2C or high-volume B2B |
| **VIP tier** | Exclusive access to features, content, or community | When you have 100+ customers |
| **Annual discounts** | 20-30% off for committing to annual vs monthly | SaaS, subscriptions |
| **Customer advisory board** | Invite top customers to give feedback and shape the roadmap | B2B, high-touch |
| **Surprise and delight** | Send unexpected value (free month, gift, handwritten note) | High-value customers |

**What builds loyalty most:** Delivering consistent value + listening to feedback + treating them like partners, not transactions.

---

## Step 6: Retention Experiments to Run

Test these to see what moves the retention needle for your business:

**Experiment 1: Onboarding call for new customers**
- Hypothesis: Personal touch in first week increases activation and retention
- Test: Offer 15-min onboarding call to 50% of new signups
- Measure: 30-day retention rate (call group vs no-call group)

**Experiment 2: Usage milestone celebrations**
- Hypothesis: Celebrating progress builds emotional investment
- Test: Send automated email when user hits milestones ("You've completed 10 projects!")
- Measure: Do users with milestone emails have higher 90-day retention?

**Experiment 3: Pause option instead of cancel**
- Hypothesis: Offering a pause (1-3 months) instead of cancel reduces churn
- Test: Add "Pause my account" button on cancellation page
- Measure: How many choose pause vs cancel? Do paused users return?

**Experiment 4: Quarterly check-in for high-value customers**
- Hypothesis: Proactive check-ins catch issues before churn
- Test: Email or call top 20% of customers quarterly to ask how it's going
- Measure: Churn rate of check-in group vs no-check-in group

---

## Step 7: Track Retention Over Time

Monthly retention review (15 min):
- [ ] Churn rate this month vs last month (trending up or down?)
- [ ] Cohort retention (are recent cohorts retaining better or worse?)
- [ ] Top 3 churn reasons this month
- [ ] Which retention experiments are running? Any results yet?
- [ ] One action to improve retention this month

**Leading indicators (predict future churn):**
- Declining usage (logins, actions per session)
- Support tickets with frustrated tone
- Not opening emails (disengaging from communication)
- Failed payment attempts (passive churn)

If you see these signals, intervene before they cancel.

---

## Customer Retention Mistakes to Avoid
- **Only focusing on acquisition.** New customers don't matter if they all churn in 3 months. Retention > acquisition for sustainable growth.
- **Not measuring churn by cohort.** Overall churn rate hides patterns. Cohort analysis reveals whether you're getting better or worse over time.
- **Waiting until they cancel to act.** By then it's too late. Catch at-risk users while they're still customers.
- **Ignoring low-engagement users.** Low engagement = future churn. Re-engage them proactively.
- **Not asking why people churn.** If you don't know why, you can't fix it. Always run exit surveys or interviews.
- **Treating all customers the same.** High-value customers deserve more attention (personal check-ins, dedicated support). Don't over-automate at the high end.

---

## 中文说明

# 客户保留

## 概述
保留是可持续增长的基石。获取一个新客户的成本是留住一个现有客户的 5-7 倍。对个体企业家而言，哪怕只把保留率提高 5%，也能极大地提升客户终身价值和盈利能力。本手册将向你展示如何系统地衡量、理解并改善保留。

---

## 第 1 步：衡量你的保留

你无法改善你没有衡量的东西。先从计算你的保留率和流失率开始。

**关键指标：**

**流失率（月度）：**
```
Churn Rate = (Customers Lost in Month / Customers at Start of Month) × 100
```
示例：月初有 100 个客户，流失了 5 个 → 5% 流失率

**保留率（月度）：**
```
Retention Rate = 100% - Churn Rate
```
示例：5% 流失 = 95% 保留

**群体（Cohort）保留：**
跟踪有多少百分比的客户在 1 个月、3 个月、6 个月、12 个月后仍然留存。

示例：
```
Jan Cohort (100 customers signed up in Jan):
  Month 1: 90 still active (90% retention)
  Month 3: 75 still active (75% retention)
  Month 6: 65 still active (65% retention)
  Month 12: 55 still active (55% retention)
```

**基准（SaaS）：**
- **健康：** 月度流失 < 5%，12 个月保留 > 70%
- **需要改进：** 月度流失 5-10%，12 个月保留 50-70%
- **危急：** 月度流失 > 10%，12 个月保留 < 50%

**在哪里跟踪：** 你的支付处理商（Stripe、Paddle）、CRM，或在客户数量较少时用手动电子表格。

---

## 第 2 步：理解客户为什么会流失

流失是有规律的。找出最主要的原因，这样你才能系统地解决它们。

**如何找出原因：**

### 方法 1：取消调查
当有人取消时，问他们为什么（最多 1-2 个问题）：
```
"We're sorry to see you go. What's the main reason you're canceling?"
  - Not using it enough
  - Too expensive
  - Missing a feature I need
  - Found a better alternative
  - Product didn't deliver expected value
  - Other: [text field]
```

### 方法 2：离开访谈（针对高价值客户）
如果一个每月付费 $100 以上的客户取消了，亲自联系他：
```
"Hey [Name], saw you canceled. Totally understand if the timing isn't right.
Would you be open to a 10-min call? I'd love to understand what wasn't working
so we can improve for future customers."
```

### 方法 3：流失群体分析
对比流失的客户与留下的客户。有什么不同？
- 流失的客户在前 30 天里使用量是否更低？
- 他们是否跳过了入职步骤？
- 他们是否具有某种特定画像（行业、公司规模、使用场景）？

**常见流失原因及其含义：**
- “使用得不够多” → 入职问题，或产品不契合他们的工作流程
- “太贵了” → 定价/价值不匹配，或他们没有看到 ROI
- “缺少某项功能” → 产品空缺（跟踪哪些功能被请求最多）
- “找到了更好的替代品” → 竞争定位问题
- “没有交付预期价值” → 产品市场契合问题或信息传达不匹配

---

## 第 3 步：按客户生命周期阶段制定保留策略

不同的阶段需要不同的保留策略。

### 阶段 1：前 7 天（入职）
**目标：** 让他们完成激活（见 customer-onboarding 技能）

**策略：**
- 欢迎邮件序列（见 email-marketing 技能）
- 应用内入职流程（提示气泡、清单）
- 快速见效的模板或教程
- 主动回访（自动或手动）：“进展如何？需要帮助吗？”

**为什么这很重要：** 大多数流失发生在前 30 天。修好入职，就修好了一半的流失。

### 阶段 2：第 8-90 天（习惯养成）
**目标：** 把他们变成常规用户

**策略：**
- 基于使用情况触发的邮件：“你已经 7 天没登录了——你正在错过这些”
- 功能发现邮件：“你知道你可以 [做 X] 吗？”
- 每周/每月使用报告：“这是你本月完成的成果”
- 互动循环：针对新内容、新功能或里程碑的应用内通知

**要跟踪的指标：** 周活跃用户（WAU）或月活跃用户（MAU）。活跃的用户不会流失。

### 阶段 3：第 4 个月及以后（持续价值）
**目标：** 持续交付价值，防止自满

**策略：**
- 产品更新和新功能（展示你在积极改进）
- 客户成功回访：对高价值客户进行季度邮件或电话
- 独家内容或社区访问权限（让他们感到特别）
- 交叉销售或追加销售：“根据你使用 X 的方式，你可能会受益于 Y”

**要跟踪的指标：** NPS（净推荐值）——他们有多大可能推荐你？

### 阶段 4：有流失风险（低互动或有取消意向）
**目标：** 在他们流失之前赢回他们

**策略：**
- 重新吸引邮件活动（见第 4 步）
- 亲自联系（如果是高价值客户）：“注意到你最近不太活跃——一切都好吗？”
- 特别优惠或折扣（最后手段）：“我们很想留住你——这是下个月 7 折优惠”

**触发条件：** 用户 30 天未登录，或使用量从基线下降了 50% 以上。

---

## 第 4 步：构建一个重新吸引活动

对于已变得不活跃但尚未取消的用户，一个重新吸引活动可以把他们带回来。

**重新吸引邮件序列（14 天内 3-5 封邮件）：**

```
EMAIL 1 (Day 0): "We miss you!"
  Subject: "Still getting value from [Product]?"
  Body: Acknowledge they've been away. Ask if something's blocking them. Offer help.

EMAIL 2 (Day 3): "Here's what you're missing"
  Subject: "3 things you can do with [Product] this week"
  Body: Share quick wins or new features. Reframe the value.

EMAIL 3 (Day 7): "One-click back in"
  Subject: "Your account is ready — pick up where you left off"
  Body: Direct link to their account or a specific feature. Remove friction to re-engage.

EMAIL 4 (Day 10): "Can we help?"
  Subject: "What's one thing we could do better?"
  Body: Ask for feedback. Make them feel heard. Offer a call or direct message.

EMAIL 5 (Day 14): "Last call"
  Subject: "We don't want to see you go"
  Body: Mention upcoming cancellation (if auto-renewing). Offer a discount or pause option.
```

**响应率：** 一个精心设计的活动，会有 5-15% 的不活跃用户重新参与进来。

---

## 第 5 步：建立客户忠诚度

忠诚的客户留得更久、花得更多，还会推荐别人。主动地建立忠诚度。

**忠诚度策略：**

| 策略 | 如何做 | 何时使用 |
|---|---|---|
| **忠诚度计划** | 针对使用、推荐或在使时长给予积分或奖励 | B2C 或大批量 B2B |
| **VIP 等级** | 独家访问功能、内容或社区 | 当你有 100 个以上客户时 |
| **年度折扣** | 承诺年付而非月付可享 20-30% 折扣 | SaaS、订阅 |
| **客户顾问委员会** | 邀请顶级客户提供反馈并影响路线图 | B2B、高接触 |
| **惊喜与喜悦** | 送出意料之外的价值（免费一个月、礼物、手写便条） | 高价值客户 |

**最能建立忠诚度的因素：** 持续交付价值 + 倾听反馈 + 把他们当作伙伴而非交易对象。

---

## 第 6 步：可运行的保留实验

测试这些，看看什么能真正撬动你业务的保留指标：

**实验 1：为新客户提供入职电话**
- 假设：第一周的人性化接触能提高激活率和保留率
- 测试：向 50% 的新注册用户提供 15 分钟的入职电话
- 衡量：30 天保留率（有电话组 vs 无电话组）

**实验 2：使用里程碑庆祝**
- 假设：庆祝进展能建立情感投入
- 测试：当用户达到里程碑时发送自动邮件（“你已完成 10 个项目！”）
- 衡量：收到里程碑邮件的用户是否有更高的 90 天保留率？

**实验 3：用暂停选项代替取消**
- 假设：提供暂停（1-3 个月）而非取消能减少流失
- 测试：在取消页面添加“暂停我的账户”按钮
- 衡量：有多少人选择暂停而非取消？暂停的用户会回来吗？

**实验 4：对高价值客户进行季度回访**
- 假设：主动回访能在流失之前发现问题
- 测试：每季度对前 20% 的客户发邮件或打电话，询问进展如何
- 衡量：回访组 vs 无回访组的流失率

---

## 第 7 步：随时间跟踪保留

每月保留回顾（15 分钟）：
- [ ] 本月流失率 vs 上月（趋势上升还是下降？）
- [ ] 群体保留（最近的群体保留得更好还是更差？）
- [ ] 本月前 3 大流失原因
- [ ] 哪些保留实验正在进行？有结果了吗？
- [ ] 本月一项改善保留的行动

**先行指标（预测未来流失）：**
- 使用量下降（登录、每次会话操作数）
- 语气沮丧的支持工单
- 不打开邮件（与沟通脱离）
- 付款尝试失败（被动流失）

如果你看到这些信号，要在他们取消之前介入。

---

## 应避免的客户保留错误
- **只关注获客。** 如果新客户都在 3 个月内流失，那他们就没有意义。对可持续增长而言，保留 > 获客。
- **不按群体衡量流失。** 整体流失率会掩盖规律。群体分析能揭示你随时间是越来越好还是越来越差。
- **等到他们取消才行动。** 那时已经太晚了。要在有风险的用户还是客户时就抓住他们。
- **忽视低互动用户。** 低互动 = 未来流失。主动地重新吸引他们。
- **不询问人们为什么流失。** 如果你不知道原因，就无法修复它。一定要做离开调查或访谈。
- **对所有客户一视同仁。** 高价值客户值得更多关注（亲自回访、专属支持）。不要在高端过度自动化。
