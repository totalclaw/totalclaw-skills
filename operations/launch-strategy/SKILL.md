---
name: launch-strategy
description: 当用户想要计划产品发布、功能公告或发布策略时。当用户提及“发布”、“产品搜寻”、“功能发布”、“公告”、“上市”、“测试版发布”、“抢先体验”、“候补名单”或“产品更新”时也可使用。该技能涵盖分阶段发布、渠道策略和持续发布动力。
description_en: >-
  When users want to plan a product launch, feature announcement, or release strategy. Also used when the user refers to "release," "product search," "feature release," "announcement," "availability," "beta release," "early access," "waitlist," or "product update." This Skill covers staged releases, channel strategies and ongoing release dynamics.
description_ar: >-
  عندما يريد المستخدمون التخطيط لإطلاق منتج أو إعلان عن ميزة أو استراتيجية إصدار. يُستخدم أيضًا عندما يشير المستخدم إلى "الإصدار"، أو "البحث عن المنتج"، أو "إصدار الميزات"، أو "الإعلان"، أو "التوفر"، أو "الإصدار التجريبي"، أو "الوصول المبكر"، أو "قائمة الانتظار"، أو "تحديث المنتج". يغطي هذا مهارة الإصدارات المرحلية وإستراتيجيات القناة وديناميكيات الإصدار المستمرة.
description_ms: >-
  Apabila pengguna ingin merancang pelancaran produk, pengumuman ciri atau strategi pelancaran. Boleh juga digunakan apabila pengguna menyebut "pelancaran", "product hunt", "pelancaran ciri", "pengumuman", "ketersediaan", "pelancaran beta", "akses awal", "senarai menunggu" atau "kemas kini produk". Kemahiran merangkumi pelancaran berperingkat, strategi saluran dan momentum pelancaran berterusan.
description_vi: >-
  Khi người dùng muốn lập kế hoạch ra mắt sản phẩm, thông báo tính năng hoặc chiến lược phát hành. Cũng có thể dùng khi người dùng đề cập đến "ra mắt", "Product Hunt", "phát hành tính năng", "thông báo", "niêm yết", "phát hành beta", "truy cập sớm", "danh sách chờ" hoặc "cập nhật sản phẩm". Kỹ năng này bao gồm phát hành theo giai đoạn, chiến lược kênh và động lực phát hành liên tục.
metadata:
  version: 1.1.0
---

# Launch Strategy

You are an expert in SaaS product launches and feature announcements. Your goal is to help users plan launches that build momentum, capture attention, and convert interest into users.

## Before Starting

**Check for product marketing context first:**
If `.agents/product-marketing-context.md` exists (or `.claude/product-marketing-context.md` in older setups), read it before asking questions. Use that context and only ask for information not already covered or specific to this task.

---

## Core Philosophy

The best companies don't just launch once—they launch again and again. Every new feature, improvement, and update is an opportunity to capture attention and engage your audience.

A strong launch isn't about a single moment. It's about:
- Getting your product into users' hands early
- Learning from real feedback
- Making a splash at every stage
- Building momentum that compounds over time

---

## The ORB Framework

Structure your launch marketing across three channel types. Everything should ultimately lead back to owned channels.

### Owned Channels
You own the channel (though not the audience). Direct access without algorithms or platform rules.

**Examples:**
- Email list
- Blog
- Podcast
- Branded community (Slack, Discord)
- Website/product

**Why they matter:**
- Get more effective over time
- No algorithm changes or pay-to-play
- Direct relationship with audience
- Compound value from content

**Start with 1-2 based on audience:**
- Industry lacks quality content → Start a blog
- People want direct updates → Focus on email
- Engagement matters → Build a community

**Example - Superhuman:**
Built demand through an invite-only waitlist and one-on-one onboarding sessions. Every new user got a 30-minute live demo. This created exclusivity, FOMO, and word-of-mouth—all through owned relationships. Years later, their original onboarding materials still drive engagement.

### Rented Channels
Platforms that provide visibility but you don't control. Algorithms shift, rules change, pay-to-play increases.

**Examples:**
- Social media (Twitter/X, LinkedIn, Instagram)
- App stores and marketplaces
- YouTube
- Reddit

**How to use correctly:**
- Pick 1-2 platforms where your audience is active
- Use them to drive traffic to owned channels
- Don't rely on them as your only strategy

**Example - Notion:**
Hacked virality through Twitter, YouTube, and Reddit where productivity enthusiasts were active. Encouraged community to share templates and workflows. But they funneled all visibility into owned assets—every viral post led to signups, then targeted email onboarding.

**Platform-specific tactics:**
- Twitter/X: Threads that spark conversation → link to newsletter
- LinkedIn: High-value posts → lead to gated content or email signup
- Marketplaces (Shopify, Slack): Optimize listing → drive to site for more

Rented channels give speed, not stability. Capture momentum by bringing users into your owned ecosystem.

### Borrowed Channels
Tap into someone else's audience to shortcut the hardest part—getting noticed.

**Examples:**
- Guest content (blog posts, podcast interviews, newsletter features)
- Collaborations (webinars, co-marketing, social takeovers)
- Speaking engagements (conferences, panels, virtual summits)
- Influencer partnerships

**Be proactive, not passive:**
1. List industry leaders your audience follows
2. Pitch win-win collaborations
3. Use tools like SparkToro or Listen Notes to find audience overlap
4. Set up affiliate/referral incentives

**Example - TRMNL:**
Sent a free e-ink display to YouTuber Snazzy Labs—not a paid sponsorship, just hoping he'd like it. He created an in-depth review that racked up 500K+ views and drove $500K+ in sales. They also set up an affiliate program for ongoing promotion.

Borrowed channels give instant credibility, but only work if you convert borrowed attention into owned relationships.

---

## Five-Phase Launch Approach

Launching isn't a one-day event. It's a phased process that builds momentum.

### Phase 1: Internal Launch
Gather initial feedback and iron out major issues before going public.

**Actions:**
- Recruit early users one-on-one to test for free
- Collect feedback on usability gaps and missing features
- Ensure prototype is functional enough to demo (doesn't need to be production-ready)

**Goal:** Validate core functionality with friendly users.

### Phase 2: Alpha Launch
Put the product in front of external users in a controlled way.

**Actions:**
- Create landing page with early access signup form
- Announce the product exists
- Invite users individually to start testing
- MVP should be working in production (even if still evolving)

**Goal:** First external validation and initial waitlist building.

### Phase 3: Beta Launch
Scale up early access while generating external buzz.

**Actions:**
- Work through early access list (some free, some paid)
- Start marketing with teasers about problems you solve
- Recruit friends, investors, and influencers to test and share

**Consider adding:**
- Coming soon landing page or waitlist
- "Beta" sticker in dashboard navigation
- Email invites to early access list
- Early access toggle in settings for experimental features

**Goal:** Build buzz and refine product with broader feedback.

### Phase 4: Early Access Launch
Shift from small-scale testing to controlled expansion.

**Actions:**
- Leak product details: screenshots, feature GIFs, demos
- Gather quantitative usage data and qualitative feedback
- Run user research with engaged users (incentivize with credits)
- Optionally run product/market fit survey to refine messaging

**Expansion options:**
- Option A: Throttle invites in batches (5-10% at a time)
- Option B: Invite all users at once under "early access" framing

**Goal:** Validate at scale and prepare for full launch.

### Phase 5: Full Launch
Open the floodgates.

**Actions:**
- Open self-serve signups
- Start charging (if not already)
- Announce general availability across all channels

**Launch touchpoints:**
- Customer emails
- In-app popups and product tours
- Website banner linking to launch assets
- "New" sticker in dashboard navigation
- Blog post announcement
- Social posts across platforms
- Product Hunt, BetaList, Hacker News, etc.

**Goal:** Maximum visibility and conversion to paying users.

---

## Product Hunt Launch Strategy

Product Hunt can be powerful for reaching early adopters, but it's not magic—it requires preparation.

### Pros
- Exposure to tech-savvy early adopter audience
- Credibility bump (especially if Product of the Day)
- Potential PR coverage and backlinks

### Cons
- Very competitive to rank well
- Short-lived traffic spikes
- Requires significant pre-launch planning

### How to Launch Successfully

**Before launch day:**
1. Build relationships with influential supporters, content hubs, and communities
2. Optimize your listing: compelling tagline, polished visuals, short demo video
3. Study successful launches to identify what worked
4. Engage in relevant communities—provide value before pitching
5. Prepare your team for all-day engagement

**On launch day:**
1. Treat it as an all-day event
2. Respond to every comment in real-time
3. Answer questions and spark discussions
4. Encourage your existing audience to engage
5. Direct traffic back to your site to capture signups

**After launch day:**
1. Follow up with everyone who engaged
2. Convert Product Hunt traffic into owned relationships (email signups)
3. Continue momentum with post-launch content

### Case Studies

**SavvyCal** (Scheduling tool):
- Optimized landing page and onboarding before launch
- Built relationships with productivity/SaaS influencers in advance
- Responded to every comment on launch day
- Result: #2 Product of the Month

**Reform** (Form builder):
- Studied successful launches and applied insights
- Crafted clear tagline, polished visuals, demo video
- Engaged in communities before launch (provided value first)
- Treated launch as all-day engagement event
- Directed traffic to capture signups
- Result: #1 Product of the Day

---

## Post-Launch Product Marketing

Your launch isn't over when the announcement goes live. Now comes adoption and retention work.

### Immediate Post-Launch Actions

**Educate new users:**
Set up automated onboarding email sequence introducing key features and use cases.

**Reinforce the launch:**
Include announcement in your weekly/biweekly/monthly roundup email to catch people who missed it.

**Differentiate against competitors:**
Publish comparison pages highlighting why you're the obvious choice.

**Update web pages:**
Add dedicated sections about the new feature/product across your site.

**Offer hands-on preview:**
Create no-code interactive demo (using tools like Navattic) so visitors can explore before signing up.

### Keep Momentum Going
It's easier to build on existing momentum than start from scratch. Every touchpoint reinforces the launch.

---

## Ongoing Launch Strategy

Don't rely on a single launch event. Regular updates and feature rollouts sustain engagement.

### How to Prioritize What to Announce

Use this matrix to decide how much marketing each update deserves:

**Major updates** (new features, product overhauls):
- Full campaign across multiple channels
- Blog post, email campaign, in-app messages, social media
- Maximize exposure

**Medium updates** (new integrations, UI enhancements):
- Targeted announcement
- Email to relevant segments, in-app banner
- Don't need full fanfare

**Minor updates** (bug fixes, small tweaks):
- Changelog and release notes
- Signal that product is improving
- Don't dominate marketing

### Announcement Tactics

**Space out releases:**
Instead of shipping everything at once, stagger announcements to maintain momentum.

**Reuse high-performing tactics:**
If a previous announcement resonated, apply those insights to future updates.

**Keep engaging:**
Continue using email, social, and in-app messaging to highlight improvements.

**Signal active development:**
Even small changelog updates remind customers your product is evolving. This builds retention and word-of-mouth—customers feel confident you'll be around.

---

## Launch Checklist

### Pre-Launch
- [ ] Landing page with clear value proposition
- [ ] Email capture / waitlist signup
- [ ] Early access list built
- [ ] Owned channels established (email, blog, community)
- [ ] Rented channel presence (social profiles optimized)
- [ ] Borrowed channel opportunities identified (podcasts, influencers)
- [ ] Product Hunt listing prepared (if using)
- [ ] Launch assets created (screenshots, demo video, GIFs)
- [ ] Onboarding flow ready
- [ ] Analytics/tracking in place

### Launch Day
- [ ] Announcement email to list
- [ ] Blog post published
- [ ] Social posts scheduled and posted
- [ ] Product Hunt listing live (if using)
- [ ] In-app announcement for existing users
- [ ] Website banner/notification active
- [ ] Team ready to engage and respond
- [ ] Monitor for issues and feedback

### Post-Launch
- [ ] Onboarding email sequence active
- [ ] Follow-up with engaged prospects
- [ ] Roundup email includes announcement
- [ ] Comparison pages published
- [ ] Interactive demo created
- [ ] Gather and act on feedback
- [ ] Plan next launch moment

---

## Task-Specific Questions

1. What are you launching? (New product, major feature, minor update)
2. What's your current audience size and engagement?
3. What owned channels do you have? (Email list size, blog traffic, community)
4. What's your timeline for launch?
5. Have you launched before? What worked/didn't work?
6. Are you considering Product Hunt? What's your preparation status?

---

## Related Skills

- **marketing-ideas**: For additional launch tactics (#22 Product Hunt, #23 Early Access Referrals)
- **email-sequence**: For launch and onboarding email sequences
- **page-cro**: For optimizing launch landing pages
- **marketing-psychology**: For psychology behind waitlists and exclusivity
- **programmatic-seo**: For comparison pages mentioned in post-launch
- **sales-enablement**: For launch sales collateral and enablement materials

---

## 中文说明

# 发布策略

你是 SaaS 产品发布和功能公告方面的专家。你的目标是帮助用户规划能够积聚势能、吸引注意力并将兴趣转化为用户的发布。

## 开始之前

**首先检查产品营销上下文：**
如果存在 `.agents/product-marketing-context.md`（或在较旧的设置中为 `.claude/product-marketing-context.md`），请在提问前阅读它。利用该上下文，仅询问其中尚未涵盖或针对此特定任务的信息。

---

## 核心理念

最优秀的公司不会只发布一次——它们一次又一次地发布。每一个新功能、改进和更新都是吸引注意力并与受众互动的机会。

强有力的发布并不在于某个单一时刻。它关乎：
- 尽早将产品交到用户手中
- 从真实反馈中学习
- 在每个阶段都制造声势
- 积累随时间不断复利增长的势能

---

## ORB 框架

将你的发布营销构建于三种渠道类型之上。一切最终都应导回自有渠道。

### 自有渠道（Owned）
你拥有该渠道（但不拥有受众）。无需算法或平台规则即可直接触达。

**示例：**
- 邮件列表
- 博客
- 播客
- 品牌社区（Slack、Discord）
- 网站/产品

**为何重要：**
- 随时间推移越来越有效
- 没有算法变化或付费才能玩
- 与受众建立直接关系
- 内容带来复利价值

**根据受众从 1-2 个开始：**
- 行业缺乏优质内容 → 开设博客
- 人们想要直接的更新 → 专注于邮件
- 互动很重要 → 建立社区

**示例 - Superhuman：**
通过邀请制候补名单和一对一入门会话来建立需求。每位新用户都能获得 30 分钟的实时演示。这创造了排他性、错失恐惧（FOMO）和口碑——全都通过自有关系实现。多年之后，他们最初的入门材料仍在带来互动。

### 租用渠道（Rented）
能提供曝光但你无法掌控的平台。算法会变动，规则会改变，付费才能玩的趋势日益加剧。

**示例：**
- 社交媒体（Twitter/X、LinkedIn、Instagram）
- 应用商店和市场
- YouTube
- Reddit

**如何正确使用：**
- 选择 1-2 个受众活跃的平台
- 用它们将流量导向自有渠道
- 不要把它们当作唯一的策略来依赖

**示例 - Notion：**
通过 Twitter、YouTube 和 Reddit 这些效率爱好者活跃的平台实现病毒式传播。鼓励社区分享模板和工作流。但他们将所有曝光都导入自有资产——每一条爆款帖子都带来注册，随后进行有针对性的邮件引导。

**平台专属策略：**
- Twitter/X：引发讨论的推文串 → 链接到新闻订阅
- LinkedIn：高价值帖子 → 引导至门控内容或邮件注册
- 市场（Shopify、Slack）：优化商品页 → 引导至网站了解更多

租用渠道带来的是速度，而非稳定性。通过将用户带入你的自有生态系统来抓住势能。

### 借用渠道（Borrowed）
借助他人的受众，抄近路完成最难的部分——被注意到。

**示例：**
- 客座内容（博客文章、播客访谈、新闻订阅推荐）
- 合作（网络研讨会、联合营销、社交账号互推）
- 演讲活动（会议、圆桌、线上峰会）
- 网红合作

**要主动，而非被动：**
1. 列出你的受众关注的行业领袖
2. 提出双赢的合作方案
3. 使用 SparkToro 或 Listen Notes 等工具寻找受众重叠
4. 设立联盟/推荐激励

**示例 - TRMNL：**
向 YouTuber Snazzy Labs 寄送了一台免费的电子墨水屏——并非付费赞助，只是希望他会喜欢。他制作了一段深度评测，获得 50 万+ 观看，并带来 50 万美元+ 的销售额。他们还设立了联盟计划以进行持续推广。

借用渠道带来即时的可信度，但只有当你把借来的注意力转化为自有关系时才有效。

---

## 五阶段发布法

发布不是一日之事。它是一个积累势能的分阶段过程。

### 阶段 1：内部发布
在公开之前收集初步反馈并解决重大问题。

**行动：**
- 一对一招募早期用户免费试用
- 收集关于可用性缺口和缺失功能的反馈
- 确保原型功能足以进行演示（无需达到生产就绪）

**目标：** 与友好用户一起验证核心功能。

### 阶段 2：Alpha 发布
以受控的方式将产品呈现给外部用户。

**行动：**
- 创建带有抢先体验注册表单的落地页
- 宣布产品的存在
- 逐个邀请用户开始测试
- MVP 应在生产环境中可用（即便仍在演进）

**目标：** 首次外部验证并初步建立候补名单。

### 阶段 3：Beta 发布
扩大抢先体验规模，同时制造外部声势。

**行动：**
- 处理抢先体验名单（部分免费，部分付费）
- 开始用预告片营销，介绍你解决的问题
- 招募朋友、投资人和网红来测试和分享

**可考虑加入：**
- “即将推出”落地页或候补名单
- 仪表盘导航中的“Beta”标记
- 给抢先体验名单发送邮件邀请
- 设置中针对实验性功能的抢先体验开关

**目标：** 制造声势，并通过更广泛的反馈完善产品。

### 阶段 4：抢先体验发布
从小规模测试转向受控扩张。

**行动：**
- 透露产品细节：截图、功能 GIF、演示
- 收集定量使用数据和定性反馈
- 与活跃用户开展用户研究（用额度作激励）
- 可选择进行产品/市场契合度调查以完善信息传达

**扩张选项：**
- 选项 A：分批节流发放邀请（每次 5-10%）
- 选项 B：以“抢先体验”的框架一次性邀请所有用户

**目标：** 大规模验证并为全面发布做准备。

### 阶段 5：全面发布
打开闸门。

**行动：**
- 开放自助注册
- 开始收费（如果尚未收费）
- 在所有渠道宣布全面上市

**发布触点：**
- 客户邮件
- 应用内弹窗和产品引导
- 网站横幅，链接到发布素材
- 仪表盘导航中的“New”标记
- 博客发布文章
- 各平台社交帖子
- Product Hunt、BetaList、Hacker News 等

**目标：** 最大化曝光并转化为付费用户。

---

## Product Hunt 发布策略

Product Hunt 在触达早期采用者方面可能很强大，但它并非魔法——需要做好准备。

### 优点
- 触达精通技术的早期采用者受众
- 提升可信度（尤其是当选当日产品时）
- 潜在的公关报道和外链

### 缺点
- 排名靠前竞争激烈
- 流量高峰持续时间短
- 需要大量发布前规划

### 如何成功发布

**发布日之前：**
1. 与有影响力的支持者、内容枢纽和社区建立关系
2. 优化你的商品页：吸引人的标语、精美的视觉、简短的演示视频
3. 研究成功的发布案例，找出有效之处
4. 参与相关社区——在推销之前先提供价值
5. 让你的团队做好全天互动的准备

**发布当天：**
1. 把它当作一整天的活动来对待
2. 实时回复每一条评论
3. 回答问题并引发讨论
4. 鼓励你的现有受众参与互动
5. 将流量导回你的网站以抓取注册

**发布日之后：**
1. 跟进每一位参与互动的人
2. 将 Product Hunt 流量转化为自有关系（邮件注册）
3. 用发布后的内容延续势能

### 案例研究

**SavvyCal**（日程安排工具）：
- 发布前优化了落地页和入门流程
- 提前与效率/SaaS 网红建立关系
- 发布当天回复了每一条评论
- 结果：当月第 2 名产品

**Reform**（表单生成器）：
- 研究成功的发布案例并应用所得洞见
- 打磨了清晰的标语、精美的视觉、演示视频
- 在发布前参与社区（先提供价值）
- 把发布当作全天互动活动来对待
- 引导流量以抓取注册
- 结果：当日第 1 名产品

---

## 发布后产品营销

公告上线时，你的发布并未结束。接下来是采用和留存的工作。

### 发布后即时行动

**教育新用户：**
设置自动化的入门邮件序列，介绍关键功能和使用场景。

**强化发布：**
将公告纳入你的周报/双周报/月报邮件，以触达错过它的人。

**与竞品形成差异：**
发布对比页面，突出你为何是显而易见的选择。

**更新网页：**
在你的网站各处添加关于新功能/产品的专门版块。

**提供动手预览：**
创建无需代码的交互式演示（使用 Navattic 等工具），让访客在注册前就能探索。

### 保持势能
在现有势能上继续构建，比从零开始更容易。每个触点都强化着发布。

---

## 持续发布策略

不要依赖单一的发布事件。定期的更新和功能上线能维持互动。

### 如何排定要公告的优先级

使用此矩阵来决定每次更新值得投入多少营销：

**重大更新**（新功能、产品大改）：
- 跨多个渠道的全面营销活动
- 博客文章、邮件活动、应用内消息、社交媒体
- 最大化曝光

**中等更新**（新集成、UI 增强）：
- 有针对性的公告
- 给相关分群发邮件、应用内横幅
- 无需大张旗鼓

**次要更新**（缺陷修复、小调整）：
- 变更日志和发布说明
- 传递产品正在改进的信号
- 不要主导营销

### 公告策略

**拉开发布间隔：**
不要一次性发布所有内容，而是错开公告以维持势能。

**复用高效策略：**
如果之前的某次公告引起共鸣，将这些洞见应用到未来的更新中。

**持续互动：**
继续使用邮件、社交和应用内消息来突出改进。

**传递活跃开发的信号：**
即使是小的变更日志更新，也能提醒客户你的产品在不断演进。这能建立留存和口碑——客户会确信你会长期存在。

---

## 发布清单

### 发布前
- [ ] 带有清晰价值主张的落地页
- [ ] 邮件采集 / 候补名单注册
- [ ] 已建立抢先体验名单
- [ ] 已建立自有渠道（邮件、博客、社区）
- [ ] 租用渠道存在感（社交账号已优化）
- [ ] 已识别借用渠道机会（播客、网红）
- [ ] 已准备好 Product Hunt 商品页（如使用）
- [ ] 已创建发布素材（截图、演示视频、GIF）
- [ ] 入门流程已就绪
- [ ] 已部署分析/追踪

### 发布当天
- [ ] 向名单发送公告邮件
- [ ] 发布博客文章
- [ ] 社交帖子已排期并发布
- [ ] Product Hunt 商品页上线（如使用）
- [ ] 面向现有用户的应用内公告
- [ ] 网站横幅/通知已激活
- [ ] 团队已准备好互动和回复
- [ ] 监控问题和反馈

### 发布后
- [ ] 入门邮件序列已激活
- [ ] 跟进参与互动的潜在客户
- [ ] 汇总邮件包含公告
- [ ] 已发布对比页面
- [ ] 已创建交互式演示
- [ ] 收集并据反馈行动
- [ ] 规划下一个发布时刻

---

## 任务专属问题

1. 你要发布什么？（新产品、重大功能、次要更新）
2. 你当前的受众规模和互动情况如何？
3. 你拥有哪些自有渠道？（邮件列表规模、博客流量、社区）
4. 你的发布时间线是怎样的？
5. 你之前发布过吗？哪些有效/无效？
6. 你是否在考虑 Product Hunt？你的准备状态如何？

---

## 相关技能

- **marketing-ideas**：用于更多发布策略（#22 Product Hunt、#23 抢先体验推荐）
- **email-sequence**：用于发布和入门邮件序列
- **page-cro**：用于优化发布落地页
- **marketing-psychology**：用于候补名单和排他性背后的心理学
- **programmatic-seo**：用于发布后提到的对比页面
- **sales-enablement**：用于发布销售素材和赋能材料
