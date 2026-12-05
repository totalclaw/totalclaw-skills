---
name: mvp-planning
description: |
  为个体企业家规划和确定最低可行产品的范围。在决定首先构建什么、削减什么、如何确定功能的优先级、如何定义首次启动的“完成”以及如何构建 MVP 构建流程时使用。涵盖 MVP 定义、功能无情切割框架、构建与购买决策、发布标准和发布后学习循环。触发“规划我的 MVP”、“最小可行产品”、“我应该首先构建什么”、“确定我的产品范围”、“MVP 路线图”、“要包含哪些功能”、“第一个版本”、“发布某些内容”。
description_en: >-
  Plan and scope a minimum viable product for solopreneurs. Use when deciding what to build first, what to cut, how to prioritize features, how to define "done" for a first launch, and how to structure an MVP build process. Covers MVP definition, ruthless feature-cutting frameworks, build-vs-buy decisions, launch criteria, and post-launch learning loops. Triggers: "plan my MVP", "minimum viable product", "what should I build first", "scope my product", "MVP roadmap", "what features to include", "first version", "ship something".
description_ar: >-
  تخطيط الحد الأدنى من المنتج القابل للتطبيق وتحديد نطاقه لأعمال رائد الأعمال الفردي. يُستخدم عند تحديد ما يُبنى أولًا، وما يُحذف، وكيف تُرتّب الميزات بالأولوية، وكيف يُعرّف "الإنجاز" للإطلاق الأول، وكيف تُبنى عملية بناء MVP. يغطي تعريف MVP وأطر الحذف الحازم للميزات وقرارات البناء مقابل الشراء ومعايير الإطلاق وحلقة التعلّم بعد الإطلاق. التفعيل: "تخطيط MVP"، "الحد الأدنى من المنتج القابل للتطبيق"، "ما الذي أبني أولًا"، "تحديد نطاق منتجي"، "خارطة طريق MVP"، "ما الميزات التي أضمّنها"، "الإصدار الأول"، "إطلاق شيء ما".
description_ms: >-
  Rancang dan tentukan skop produk minimum yang berdaya maju untuk usahawan individu. Gunakan apabila memutuskan apa yang perlu dibina dahulu, apa yang perlu dipotong, cara mengutamakan ciri, cara mentakrifkan "selesai" untuk pelancaran pertama dan cara membina proses pembinaan MVP. Merangkumi definisi MVP, rangka kerja pemotongan ciri tanpa belas kasihan, keputusan bina berbanding beli, kriteria pelancaran dan gelung pembelajaran selepas pelancaran. Picu "rancang MVP saya", "produk minimum berdaya maju", "apa yang patut saya bina dahulu", "tentukan skop produk saya", "peta jalan MVP", "ciri yang perlu disertakan", "versi pertama", "lancarkan sesuatu".
description_vi: >-
  Lập kế hoạch và xác định phạm vi sản phẩm khả thi tối thiểu cho doanh nhân cá nhân. Sử dụng khi quyết định xây dựng gì trước, cắt bỏ gì, cách ưu tiên các tính năng, cách định nghĩa "hoàn thành" cho lần ra mắt đầu tiên và cách xây dựng quy trình xây dựng MVP. Bao gồm định nghĩa MVP, khung cắt giảm tính năng không thương tiếc, quyết định xây dựng hay mua, tiêu chí phát hành và vòng học hỏi sau phát hành. Kích hoạt "lập kế hoạch MVP của tôi", "sản phẩm khả thi tối thiểu", "tôi nên xây dựng gì trước", "xác định phạm vi sản phẩm của tôi", "lộ trình MVP", "tính năng nào cần đưa vào", "phiên bản đầu tiên", "phát hành một cái gì đó".

---

# MVP Planning

## Overview
An MVP is not a product with every feature you can imagine stripped down. It is the smallest thing you can build that tests your core business hypothesis and delivers real value to real customers. If you build too much, you waste time on features nobody asked for. If you build too little, you launch something that doesn't actually solve the problem. This playbook defines the line precisely and gives you a repeatable process to find it.

---

## Step 1: Restate Your Core Hypothesis

Before scoping anything, write down the single hypothesis your MVP must test. Everything you include must serve this hypothesis. Everything that doesn't gets cut.

**Format:**
```
IF we build [specific product that does X for Y customers],
THEN [specific outcome we expect — e.g., Z% will pay, W% will return weekly].
```

**Example:**
"IF we build an automated client progress report tool for freelance developers, THEN at least 30% of beta users will use it weekly within the first month, and at least 10% will convert to a paid plan."

The hypothesis has two parts: a behavior signal (usage) and a revenue signal (payment). Both must be measurable. If you can't measure it, you can't learn from it.

---

## Step 2: Define What "Viable" Means for Your Specific Situation

"Viable" is not universal. It depends on your hypothesis. Map your hypothesis to the minimum experience needed to test it.

**Ask these questions:**
1. What is the absolute minimum a customer needs to experience to decide "this is valuable" or "this is not"?
2. What is the one core interaction that delivers the value proposition?
3. What can be manual, ugly, or missing and still test the hypothesis? (These things get cut or faked.)
4. What CANNOT be missing without the product feeling broken or useless? (These are non-negotiable.)

**Label every feature as:**
- 🔴 **Must-have:** Product is meaningless without this. Hypothesis cannot be tested without it.
- 🟡 **Nice-to-have:** Improves experience but hypothesis can still be tested without it.
- 🟢 **Cut:** Not needed for the hypothesis at all. Build later if validated.

---

## Step 3: Feature Ruthless-Cutting

Take your full feature wishlist and run every item through this filter. Be brutal. Solopreneurs have limited build time — every unnecessary feature is time stolen from the core value.

**The Four Cuts:**

### Cut 1: The Hypothesis Cut
Does this feature directly serve testing your core hypothesis?
- Yes → Keep (for now, pending further cuts)
- No → Cut. No exceptions.

### Cut 2: The "Fake It" Cut
Can this feature be faked or done manually for the first N customers without them knowing or caring?

Examples of things you can fake:
- A "dashboard" that's actually a shared Google Sheet for your first 10 customers
- "Real-time" updates that are actually sent on a 1-hour delay
- "AI-powered" recommendations that are actually you manually curating them for beta users
- An "API integration" that's actually a scheduled script running every few hours

If you can fake it convincingly for beta scale, fake it. Build the real version only after you've confirmed people actually want it.

### Cut 3: The Sequencing Cut
Is this feature something that MUST exist at launch, or can it be added in v1.1 (within 2 weeks of launch)?

If it can wait 2 weeks and the product is still usable and testable without it → cut it from MVP scope. Move it to "Week 2" backlog.

### Cut 4: The Delight Cut
Is this feature a "delight" — something nice but not expected?

Delights are great for retention but terrible for MVPs. Cut them all. Your MVP should be functional and clear, not delightful. Delight is a v2 luxury.

**After all four cuts, you should have a dramatically smaller feature list than you started with.** If it still feels like a lot, cut again. The most common MVP mistake is building too much.

---

## Step 4: Define Your MVP Scope Document

Write a single-page document that locks the scope. This prevents scope creep and gives you a clear "done" line.

```
MVP SCOPE DOCUMENT
==================

HYPOTHESIS: [from Step 1]

CORE VALUE DELIVERED: [one sentence — what the user gets]

MUST-HAVE FEATURES (🔴):
  1. [Feature] — because [why it's essential to the hypothesis]
  2. [Feature] — because [why]
  3. [Feature] — because [why]

FAKED / MANUAL FEATURES (🟡 deferred to real implementation):
  1. [Feature] — faked as [how] — real build in [when]
  2. [Feature] — faked as [how] — real build in [when]

CUT FROM MVP (🟢 — revisit after launch):
  1. [Feature]
  2. [Feature]
  ...

LAUNCH CRITERIA (all must be true before you call this "launched"):
  - [ ] [Criterion 1]
  - [ ] [Criterion 2]
  - [ ] [Criterion 3]

WHAT SUCCESS LOOKS LIKE (measured in the first 30 days):
  - [Metric 1]: target = [number]
  - [Metric 2]: target = [number]
```

---

## Step 5: Build vs. Buy Decisions

For every piece of technology your MVP needs, decide: build it yourself, buy/use an existing tool, or use a no-code/low-code solution.

**Decision framework:**

| If this is... | Then... |
|---|---|
| Your core differentiator | BUILD. This is what makes you unique. Outsourcing it = outsourcing your advantage. |
| Commodity infrastructure (hosting, payments, auth, email) | BUY. Use established tools (Stripe, Auth0, SendGrid, Vercel, etc.). Building these yourself wastes months. |
| A workflow you'll do 100+ times but isn't your core product | AUTOMATE with no-code (Zapier, Make, n8n). Build only if the automation tools can't handle it. |
| Something you need once or very rarely | BUY or use a freelancer. Don't build a tool you'll use once. |

**Solopreneur rule:** The fewer custom-built components, the faster your MVP ships. Ruthlessly use existing tools for everything except the one thing that is uniquely yours.

---

## Step 6: Estimate and Schedule the Build

For each must-have feature, estimate:
- **Build time** (hours — be honest, then add 50% buffer)
- **Dependencies** (does feature B require feature A to be done first?)
- **Complexity risk** (is there a part you're unsure about? Build that part FIRST to de-risk)

**Build order rules:**
1. Build the riskiest technical piece first. If it turns out to be impossible or takes 3x longer, you want to know now — before you've built everything around it.
2. Build the core value loop second. This is the single interaction that delivers your value proposition. Everything else connects to this.
3. Build supporting features last. Auth, onboarding copy, polish — these come after the core works.

**Timeline:**
- Set a hard launch date (create external pressure — tell someone, set up a waitlist).
- Work backward from launch date to today. Does the build time fit?
- If it doesn't fit, cut more features (back to Step 3) or extend the date. Do NOT compromise on the core value loop to hit an arbitrary deadline.

---

## Step 7: Launch Criteria Checklist

Do not launch until every item is checked:

- [ ] Core value loop works end-to-end (a real user can go from signup to experiencing the value)
- [ ] No data-losing bugs (you can lose polish, not data)
- [ ] Payment works (if monetized at launch — even if it's just a "pay later" promise)
- [ ] You can onboard a stranger in under 5 minutes without helping them (test with 3 real strangers)
- [ ] You have a way to collect feedback (in-app survey, email, or Slack channel)
- [ ] You have a way to monitor basic health (uptime, error rates, basic analytics)
- [ ] You have a plan for the first 48 hours post-launch (who you notify, how you monitor, how you respond to feedback)

---

## Step 8: Post-Launch Learning Loop

The MVP is not the end — it is the beginning of a learning loop.

**Week 1 post-launch:**
- Talk to every single early user. Not a survey — a real conversation. What confused them? What delighted them? What did they expect that wasn't there?
- Watch them use the product if possible (screen share, session recordings). Where do they hesitate? Where do they drop off?

**Week 2-4:**
- Measure your success metrics (from the scope document). Are you on track?
- Identify the single biggest gap between what you built and what users actually need.
- Decide: iterate on the current MVP, or pivot the hypothesis?

**Decision rules:**
- If usage metrics are strong but revenue is weak → pricing or conversion problem. Iterate on that.
- If usage metrics are weak → the core value isn't landing. Potentially a pivot situation.
- If both are strong → you have product-market fit signals. Scale up (more users, more marketing, more features).

---

## MVP Mistakes to Avoid
- Building features because they're fun to build, not because they test the hypothesis.
- Launching to your friends first. Friends are too polite to give useful feedback. Launch to strangers.
- Perfecting the UI before confirming the value. A ugly product that solves a real problem beats a beautiful product nobody needs.
- Treating the MVP as the final product. It isn't. It's a learning machine. Expect to rebuild 60-80% of it in v2.
- Not shipping. The best MVP is a shipped MVP. An unshipped MVP teaches you nothing.

---

## 中文说明

# MVP 规划

## 概述
MVP 不是把你能想到的每个功能都精简后的产品。它是你能构建的、用来测试核心商业假设并向真实客户交付真实价值的最小东西。如果你构建得太多，你就会把时间浪费在无人要求的功能上。如果你构建得太少，你发布的东西就实际上解决不了问题。本手册精确地界定了这条线，并给你一个可复用的流程去找到它。

---

## 第 1 步：重述你的核心假设

在确定任何范围之前，写下你的 MVP 必须测试的那一个假设。你纳入的一切都必须服务于这个假设。不服务于它的一切都要被砍掉。

**格式：**
```
IF we build [specific product that does X for Y customers],
THEN [specific outcome we expect — e.g., Z% will pay, W% will return weekly].
```

**示例：**
“如果我们为自由职业开发者构建一个自动化的客户进度报告工具，那么至少 30% 的 Beta 用户会在第一个月内每周使用它，并且至少 10% 会转化为付费方案。”

这个假设有两个部分：一个行为信号（使用）和一个收入信号（付费）。两者都必须可衡量。如果你无法衡量它，你就无法从中学习。

---

## 第 2 步：为你的具体情况定义“可行”的含义

“可行”不是放之四海皆准的。它取决于你的假设。把你的假设映射到测试它所需的最小体验。

**问这些问题：**
1. 一个客户要决定“这有价值”还是“这没价值”，需要体验到的绝对最低限度是什么？
2. 交付价值主张的那一个核心交互是什么？
3. 什么东西可以是手动的、丑陋的或缺失的，却仍能测试这个假设？（这些东西要被砍掉或伪装。）
4. 什么东西不能缺失，否则产品会显得坏掉或无用？（这些是没有商量余地的。）

**给每个功能贴上标签：**
- 🔴 **必备：** 没有它产品就毫无意义。没有它假设无法被测试。
- 🟡 **有了更好：** 改善体验，但没有它假设仍能被测试。
- 🟢 **砍掉：** 对假设完全不需要。如果验证通过，之后再构建。

---

## 第 3 步：无情地砍功能

拿出你完整的功能愿望清单，让每一项都通过这个过滤器。要狠。个体企业家的构建时间有限——每个不必要的功能都是从核心价值那里偷走的时间。

**四刀砍法：**

### 第 1 刀：假设刀
这个功能是否直接服务于测试你的核心假设？
- 是 → 保留（暂时保留，待进一步砍）
- 否 → 砍掉。没有例外。

### 第 2 刀：“伪装”刀
这个功能能否被伪装，或对前 N 个客户手动完成，而他们既不知道也不在乎？

可以伪装的东西的例子：
- 一个“仪表盘”，对你的前 10 个客户而言其实是一个共享的 Google Sheet
- “实时”更新，其实是延迟 1 小时发送的
- “AI 驱动”的推荐，其实是你为 Beta 用户手动整理的
- 一个“API 集成”，其实是每隔几小时运行一次的定时脚本

如果你能在 Beta 规模下令人信服地伪装它，那就伪装它。只有在你确认人们确实想要它之后，才构建真实版本。

### 第 3 刀：排序刀
这个功能是必须在发布时就存在，还是可以在 v1.1（发布后两周内）添加？

如果它能等两周，且没有它产品仍可用、可测试 → 把它从 MVP 范围中砍掉。把它移到“第 2 周”待办列表。

### 第 4 刀：惊喜刀
这个功能是一种“惊喜”吗——好但不被预期的东西？

惊喜对保留很好，但对 MVP 很糟。把它们全砍掉。你的 MVP 应该是功能性的、清晰的，而不是令人惊喜的。惊喜是 v2 的奢侈品。

**砍完这四刀后，你的功能清单应该比开始时大幅缩小。** 如果仍然觉得太多，再砍一遍。最常见的 MVP 错误就是构建得太多。

---

## 第 4 步：定义你的 MVP 范围文档

写一份单页文档来锁定范围。这能防止范围蔓延，并给你一条清晰的“完成”线。

```
MVP SCOPE DOCUMENT
==================

HYPOTHESIS: [from Step 1]

CORE VALUE DELIVERED: [one sentence — what the user gets]

MUST-HAVE FEATURES (🔴):
  1. [Feature] — because [why it's essential to the hypothesis]
  2. [Feature] — because [why]
  3. [Feature] — because [why]

FAKED / MANUAL FEATURES (🟡 deferred to real implementation):
  1. [Feature] — faked as [how] — real build in [when]
  2. [Feature] — faked as [how] — real build in [when]

CUT FROM MVP (🟢 — revisit after launch):
  1. [Feature]
  2. [Feature]
  ...

LAUNCH CRITERIA (all must be true before you call this "launched"):
  - [ ] [Criterion 1]
  - [ ] [Criterion 2]
  - [ ] [Criterion 3]

WHAT SUCCESS LOOKS LIKE (measured in the first 30 days):
  - [Metric 1]: target = [number]
  - [Metric 2]: target = [number]
```

---

## 第 5 步：自建 vs. 购买决策

对于你的 MVP 所需的每一项技术，决定：自己构建、购买/使用现成工具，还是使用无代码/低代码方案。

**决策框架：**

| 如果这是…… | 那么…… |
|---|---|
| 你的核心差异化优势 | 自建。这是让你与众不同的东西。把它外包 = 把你的优势外包出去。 |
| 通用基础设施（托管、支付、认证、邮件） | 购买。使用成熟的工具（Stripe、Auth0、SendGrid、Vercel 等）。自己构建这些会浪费数月。 |
| 一个你会做 100 次以上但不属于核心产品的工作流程 | 用无代码（Zapier、Make、n8n）自动化。只有当自动化工具搞不定时才自建。 |
| 你只需要用一次或极少使用的东西 | 购买或用自由职业者。不要去构建一个你只会用一次的工具。 |

**个体企业家规则：** 自定义构建的组件越少，你的 MVP 发布得越快。除了那一件独属于你的东西之外，对其他一切都无情地使用现成工具。

---

## 第 6 步：估算并安排构建

对每个必备功能，估算：
- **构建时间**（小时——要诚实，然后加 50% 的缓冲）
- **依赖关系**（功能 B 是否要求先完成功能 A？）
- **复杂度风险**（有没有你不确定的部分？先构建那部分以降低风险）

**构建顺序规则：**
1. 先构建风险最大的技术部分。如果它结果证明不可能或耗时多 3 倍，你会想现在就知道——而不是在你已经把周边一切都构建好之后。
2. 其次构建核心价值循环。这是交付你价值主张的那一个交互。其他一切都连接到它。
3. 最后构建支撑性功能。认证、入职文案、打磨——这些在核心跑通之后再做。

**时间线：**
- 设定一个硬性发布日期（制造外部压力——告诉某人、建立一个候补名单）。
- 从发布日期倒推到今天。构建时间装得下吗？
- 如果装不下，就砍掉更多功能（回到第 3 步）或延后日期。不要为了赶一个任意的截止日期而在核心价值循环上妥协。

---

## 第 7 步：发布标准清单

在每一项都被勾选之前，不要发布：

- [ ] 核心价值循环端到端运行（一个真实用户能从注册一路走到体验价值）
- [ ] 没有丢数据的 bug（你可以丢掉打磨，但不能丢数据）
- [ ] 支付可用（如果发布时就变现——哪怕只是一个“稍后付款”的承诺）
- [ ] 你能在 5 分钟内让一个陌生人完成入职而无需帮助他们（用 3 个真实陌生人测试）
- [ ] 你有收集反馈的方式（应用内调查、邮件或 Slack 频道）
- [ ] 你有监控基本健康度的方式（在线时长、错误率、基本分析）
- [ ] 你对发布后头 48 小时有计划（你通知谁、如何监控、如何响应反馈）

---

## 第 8 步：发布后学习循环

MVP 不是终点——它是一个学习循环的起点。

**发布后第 1 周：**
- 与每一个早期用户交谈。不是调查问卷——是真正的对话。什么让他们困惑？什么让他们惊喜？他们期待什么却没看到？
- 如有可能，观看他们使用产品（屏幕共享、会话录制）。他们在哪里犹豫？他们在哪里流失？

**第 2-4 周：**
- 衡量你的成功指标（来自范围文档）。你在正轨上吗？
- 找出你所构建的与用户实际需要的之间最大的那一个差距。
- 决定：在当前 MVP 上迭代，还是转向假设？

**决策规则：**
- 如果使用指标强但收入弱 → 定价或转化问题。在那上面迭代。
- 如果使用指标弱 → 核心价值没有落地。可能是转向的情形。
- 如果两者都强 → 你有了产品市场契合的信号。扩大规模（更多用户、更多营销、更多功能）。

---

## 应避免的 MVP 错误
- 因为某些功能构建起来好玩就去构建，而不是因为它们能测试假设。
- 先发布给你的朋友。朋友太客气，给不出有用的反馈。发布给陌生人。
- 在确认价值之前就把 UI 做到完美。一个解决真实问题的丑产品胜过一个无人需要的漂亮产品。
- 把 MVP 当作最终产品。它不是。它是一台学习机器。预计在 v2 中会重建它的 60-80%。
- 不发布。最好的 MVP 是一个已发布的 MVP。一个未发布的 MVP 什么都教不了你。
