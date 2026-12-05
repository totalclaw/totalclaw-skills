---
name: client-intake-bot
description: |
  自动化的客户资格和接收系统。通过对话形式捕获潜在客户，根据适合度标准对其进行评分，发送个性化自动回复，并将热门潜在客户引向您的注意。当您需要在无需手动筛选的情况下确定自由职业者/咨询潜在客户的资格时、为服务企业设置自动入职培训时，或者当您想要在安排通话之前筛选潜在客户时，请使用此方法。
description_en: "Automated client qualification and intake system. Capture leads through conversational forms, score them against fit criteria, send personalized auto-replies, and route hot leads to your attention. Use when you need to qualify freelancer/consulting leads without manual screening, set up automated intake for a service business, or when you want to filter prospects before scheduling calls."
description_ar: "نظام تلقائي لتأهيل العملاء واستقبالهم. التقط العملاء المحتملين عبر نموذج محادثة، قيّمهم وفق معايير الملاءمة، أرسل ردودًا تلقائية مخصصة، ولفت انتباهك إلى العملاء المحتملين المميزين. استخدمه عندما تحتاج إلى تأهيل عملاء محتملين للمستقلين/الاستشارات دون فرز يدوي، أو إعداد إدماج تلقائي لشركات الخدمات، أو عندما تريد تصفية العملاء المحتملين قبل جدولة مكالمة."
description_ms: "Sistem kelayakan dan penerimaan pelanggan automatik. Tangkap prospek melalui borang Sembang, nilai mereka berdasarkan kriteria kesesuaian, hantar balasan automatik yang diperibadikan dan tarik prospek hangat kepada perhatian anda. Gunakan ini apabila anda perlu menentukan kelayakan prospek bebas/perunding tanpa penyaringan manual, mengautomasikan onboarding untuk perniagaan perkhidmatan, atau apabila anda ingin menyaring prospek sebelum menjadualkan panggilan."
description_vi: "Hệ thống tiếp nhận và đánh giá khách hàng tiềm năng tự động. Ghi nhận khách hàng tiềm năng qua biểu mẫu Trò chuyện, chấm điểm theo tiêu chí phù hợp, gửi phản hồi tự động được cá nhân hóa và đưa khách hàng tiềm năng nóng vào sự chú ý của bạn. Sử dụng khi bạn cần đánh giá khách hàng tiềm năng tự do/tư vấn mà không cần sàng lọc thủ công, khi Cài đặt quy trình tiếp nhận tự động cho doanh nghiệp dịch vụ, hoặc khi bạn muốn sàng lọc khách hàng tiềm năng trước khi lên lịch gọi."

---

# Client Intake Bot

Qualify leads while you sleep. This skill creates conversational intake workflows that capture prospect information, score their fit, and route the best opportunities to you — automatically.

## What It Does

- **Conversational Intake**: Natural Q&A flow instead of boring forms
- **Lead Scoring**: Score prospects on budget, timeline, fit, and authority
- **Auto-Responses**: Instant personalized replies based on score
- **Smart Routing**: Hot leads → immediate notification; cold leads → nurture sequence
- **Qualification Logic**: Branching questions based on previous answers
- **Follow-Up Sequences**: Automated nurture for not-yet-ready prospects

## Quick Start

### 1. Basic Intake Setup

```
"Create a client intake bot for my [web design] business.

Qualifying questions:
1. What type of project? (Website redesign, New website, E-commerce)
2. What's your budget range? (<$5k, $5k-$15k, $15k+)
3. What's your timeline? (ASAP, 1-3 months, 3+ months)
4. Do you have content ready? (Yes, No, Partially)

Hot lead criteria: Budget $5k+, Timeline 1-3 months
"
```

### 2. Service-Specific Intake

```
"Create an intake workflow for consulting inquiries:

My services: Strategy consulting, Implementation, Training
Qualification factors:
- Company size (startup, SMB, enterprise)
- Problem urgency (critical, important, exploratory)
- Decision timeline (immediate, this quarter, future)
- Budget authority (decision maker, influencer, researcher)

Scoring: Assign 1-10 points per factor, route 30+ to me immediately"
```

### 3. Multi-Step Nurture

```
"Design a nurture sequence for leads who aren't ready yet:

Trigger: Score 15-29 (warm but not hot)
Sequence:
- Day 0: "Thanks + helpful resource"
- Day 3: "Case study relevant to their industry"
- Day 7: "Educational content about their problem"
- Day 14: "Check-in + soft pitch"
- Day 30: "Monthly newsletter opt-in"

Personalize based on their specific answers"
```

## The Intake Workflow

### Phase 1: Initial Capture

**Entry Points**:
- Website contact form
- Social media DM auto-responder
- Email autoresponder
- Calendar booking pre-qualification
- Landing page chatbot

**First Message Template**:
```
"Hi [Name]! Thanks for reaching out about [service].

To make sure I'm the right fit for your project, I'd love to learn a bit more. This takes about 2 minutes.

What's the main goal you're trying to achieve?"
```

### Phase 2: Qualification Questions

Design your question flow:

**Question Types**:
- **Multiple choice**: Easy to answer, easy to score
- **Open text**: Richer context, harder to auto-score
- **Yes/No**: Quick decision points
- **Scale (1-5)**: Quantifiable fit metrics
- **File upload**: RFPs, briefs, existing materials

**Question Sequence** (example for web design):

1. "What type of project?" (Multi-choice)
   - Website redesign → "What's your current website URL?"
   - New website → "Do you have a domain registered?"
   - E-commerce → "How many products?" + "Platform preference?"

2. "What's your budget?" (Multi-choice with ranges)
   - <$5k → "I may not be the best fit, but here are some resources..."
   - $5k-$15k → Continue
   - $15k+ → High-value track

3. "What's your timeline?" (Multi-choice)
   - ASAP → Urgency flag
   - 1-3 months → Standard track
   - 3+ months → Nurture track

4. "Tell me about your business..." (Open text)
   - Capture context for personalized response

### Phase 3: Lead Scoring

**Scoring Matrix Example**:

| Factor | Cold (1-3) | Warm (4-7) | Hot (8-10) |
|--------|-----------|-----------|-----------|
| Budget | <$5k | $5k-$15k | $15k+ |
| Timeline | 6+ months | 1-3 months | <1 month |
| Fit | Outside expertise | Partial match | Ideal client |
| Authority | Researcher | Influencer | Decision maker |

**Score Ranges**:
- **0-15**: Cold → Automated nurture sequence
- **16-29**: Warm → Personalized email + add to newsletter
- **30-40**: Hot → Immediate notification + priority follow-up

### Phase 4: Auto-Response

**Hot Lead Response**:
```
"Hi [Name],

Thanks for sharing those details about your [project type]. Based on what you've told me, this sounds like a great fit!

[Personalized paragraph referencing their specific situation]

I'd love to schedule a 20-minute call to discuss further. Here are some times that work for me:
[Calendar link]

Talk soon,
[Your name]"
```

**Warm Lead Response**:
```
"Hi [Name],

Thanks for reaching out! I've reviewed your project details and think there could be a good fit here.

[Specific feedback on their project]

While you're considering next steps, here are a few resources that might help:
- [Relevant case study]
- [Helpful blog post]
- [Free tool/template]

I'll follow up in a few days, but feel free to reply if you have questions.

Best,
[Your name]"
```

**Cold Lead Response**:
```
"Hi [Name],

Thanks for getting in touch! I appreciate you considering me for your project.

Based on what you've shared, I don't think I'm the best fit for this particular scope. However, I'd recommend:
- [Alternative solution]
- [Resource to help DIY]
- [Referral to someone who is a better fit]

Best of luck with your project!

[Your name]"
```

### Phase 5: Routing & Notification

**Notification Rules**:

```yaml
Hot Leads (30-40):
  - Immediate: Email + SMS to you
  - Action: Schedule within 24 hours
  - SLA: Respond within 2 hours

Warm Leads (16-29):
  - Immediate: Email to you (batch digest OK)
  - Action: Add to nurture sequence
  - SLA: Respond within 48 hours

Cold Leads (0-15):
  - Immediate: Polite decline auto-sent
  - Action: Add to general newsletter (if opted in)
  - SLA: None (automated)
```

## Advanced Features

### Conditional Logic

Branch based on answers:

```
IF project_type = "E-commerce" AND budget < $10k:
  → "For e-commerce projects under $10k, I recommend [platform]..."
  → Route to DIY resources
  → Offer paid consultation instead of full service

IF timeline = "ASAP" AND budget = "$15k+":
  → "Rush projects are possible with 25% premium..."
  → Priority notification to you
  → Expedited scheduling link
```

### Industry-Specific Customization

**For Agencies**:
- Capture: Current agency relationship, reason for switching
- Score: Budget, timeline, decision process
- Route: By service line (SEO, PPC, creative)

**For Consultants**:
- Capture: Problem urgency, internal capabilities, past attempts
- Score: Complexity, budget, commitment level
- Route: By expertise area

**For Freelancers**:
- Capture: Project scope, ongoing vs one-time, communication preference
- Score: Rate fit, project interest, client personality fit
- Route: By project type

### Integration Points

**CRM Integration**:
- Create contact in HubSpot/Salesforce/Pipedrive
- Tag with lead score and source
- Add to appropriate pipeline stage

**Calendar Integration**:
- Hot leads → Priority booking link (shorter notice)
- Warm leads → Standard booking link
- Auto-add context to calendar description

**Email Integration**:
- Add to segmented lists based on score
- Trigger nurture sequences
- Track engagement for re-scoring

## The Follow-Up Sequence

### Not-Ready-Yet Nurture (30-day)

**Day 0**: Thank you + relevant resource
**Day 3**: Case study from their industry
**Day 7**: Educational content (blog post, video)
**Day 14**: Soft check-in + offer free consultation
**Day 21**: Social proof (testimonials, results)
**Day 30**: "Still interested?" re-engagement

### Stale Lead Revival (90-day)

**Day 90**: "What changed?" survey
**Day 120**: New service announcement
**Day 180**: "Last chance" breakup email

## Metrics to Track

- **Conversion Rate**: Intake starts → qualified leads
- **Response Rate**: Your replies to hot leads
- **Win Rate**: Qualified leads → closed deals
- **Average Deal Size**: By lead source and score
- **Time to Close**: By lead temperature
- **Nurture Engagement**: Email opens/clicks from cold leads

## Best Practices

1. **Keep it short** — 3-5 questions max for initial qualification
2. **Ask budget early** — filter price shoppers quickly
3. **Make it conversational** — not a form, a dialogue
4. **Respond fast** — 5 minutes is the new standard for hot leads
5. **Personalize everything** — reference their specific answers
6. **Set expectations** — tell them what happens next
7. **Always provide value** — even "no" responses get something helpful

## Common Mistakes

1. **Too many questions** — abandonment rates skyrocket after 5 questions
2. **No scoring** — treating all leads equally wastes time
3. **Slow response** — hot leads go cold in hours, not days
4. **Generic responses** — obvious automation kills trust
5. **No nurture** — warm leads become hot with time and education
6. **Ignoring data** — not iterating based on conversion patterns

## Integration Ideas

- Connect to **proposal-generator** to auto-create proposals for hot leads
- Use with **invoice-tracker** to manage client payments post-close
- Pair with **content-repurposer** to create lead magnets for nurture sequences

## Monetization Note

This skill is part of the **Freelancer Revenue Engine**. For maximum value, use alongside:
- `proposal-generator` — convert qualified leads to proposals
- `invoice-tracker` — manage client payments

Bundle available: Freelancer Revenue Engine ($89)

---

## 中文说明

# Client Intake Bot

在你睡觉时筛选潜在客户。此技能创建对话式接收工作流，捕获潜在客户信息、评估其契合度，并自动将最佳机会引导给你。

## 功能

- **对话式接收**：自然的问答流程，而非枯燥的表单
- **潜在客户评分**：从预算、时间线、契合度和决策权对潜在客户评分
- **自动回复**：基于得分的即时个性化回复
- **智能路由**：热门线索 → 立即通知；冷门线索 → 培育序列
- **资格判定逻辑**：基于先前回答的分支问题
- **跟进序列**：针对尚未准备好的潜在客户的自动化培育

## 快速开始

### 1. 基础接收设置

```
"Create a client intake bot for my [web design] business.

Qualifying questions:
1. What type of project? (Website redesign, New website, E-commerce)
2. What's your budget range? (<$5k, $5k-$15k, $15k+)
3. What's your timeline? (ASAP, 1-3 months, 3+ months)
4. Do you have content ready? (Yes, No, Partially)

Hot lead criteria: Budget $5k+, Timeline 1-3 months
"
```

### 2. 特定服务的接收

```
"Create an intake workflow for consulting inquiries:

My services: Strategy consulting, Implementation, Training
Qualification factors:
- Company size (startup, SMB, enterprise)
- Problem urgency (critical, important, exploratory)
- Decision timeline (immediate, this quarter, future)
- Budget authority (decision maker, influencer, researcher)

Scoring: Assign 1-10 points per factor, route 30+ to me immediately"
```

### 3. 多步骤培育

```
"Design a nurture sequence for leads who aren't ready yet:

Trigger: Score 15-29 (warm but not hot)
Sequence:
- Day 0: "Thanks + helpful resource"
- Day 3: "Case study relevant to their industry"
- Day 7: "Educational content about their problem"
- Day 14: "Check-in + soft pitch"
- Day 30: "Monthly newsletter opt-in"

Personalize based on their specific answers"
```

## 接收工作流

### 阶段 1：初始捕获

**入口点**：
- 网站联系表单
- 社交媒体私信自动回复
- 邮件自动回复
- 日历预约预筛选
- 落地页聊天机器人

**首条消息模板**：
```
"Hi [Name]! Thanks for reaching out about [service].

To make sure I'm the right fit for your project, I'd love to learn a bit more. This takes about 2 minutes.

What's the main goal you're trying to achieve?"
```

### 阶段 2：资格判定问题

设计你的问题流程：

**问题类型**：
- **多项选择**：易于回答，易于评分
- **开放文本**：上下文更丰富，但更难自动评分
- **是/否**：快速决策点
- **量表（1-5）**：可量化的契合度指标
- **文件上传**：RFP、简报、现有资料

**问题序列**（以网页设计为例）：

1. "What type of project?"（多项选择）
   - Website redesign → "What's your current website URL?"
   - New website → "Do you have a domain registered?"
   - E-commerce → "How many products?" + "Platform preference?"

2. "What's your budget?"（带区间的多项选择）
   - <$5k → "I may not be the best fit, but here are some resources..."
   - $5k-$15k → 继续
   - $15k+ → 高价值通道

3. "What's your timeline?"（多项选择）
   - ASAP → 紧急标记
   - 1-3 months → 标准通道
   - 3+ months → 培育通道

4. "Tell me about your business..."（开放文本）
   - 捕获上下文以便个性化回复

### 阶段 3：潜在客户评分

**评分矩阵示例**：

| Factor | Cold (1-3) | Warm (4-7) | Hot (8-10) |
|--------|-----------|-----------|-----------|
| Budget | <$5k | $5k-$15k | $15k+ |
| Timeline | 6+ months | 1-3 months | <1 month |
| Fit | Outside expertise | Partial match | Ideal client |
| Authority | Researcher | Influencer | Decision maker |

**分数区间**：
- **0-15**：冷 → 自动化培育序列
- **16-29**：温 → 个性化邮件 + 加入时事通讯
- **30-40**：热 → 立即通知 + 优先跟进

### 阶段 4：自动回复

**热门线索回复**：
```
"Hi [Name],

Thanks for sharing those details about your [project type]. Based on what you've told me, this sounds like a great fit!

[Personalized paragraph referencing their specific situation]

I'd love to schedule a 20-minute call to discuss further. Here are some times that work for me:
[Calendar link]

Talk soon,
[Your name]"
```

**温热线索回复**：
```
"Hi [Name],

Thanks for reaching out! I've reviewed your project details and think there could be a good fit here.

[Specific feedback on their project]

While you're considering next steps, here are a few resources that might help:
- [Relevant case study]
- [Helpful blog post]
- [Free tool/template]

I'll follow up in a few days, but feel free to reply if you have questions.

Best,
[Your name]"
```

**冷门线索回复**：
```
"Hi [Name],

Thanks for getting in touch! I appreciate you considering me for your project.

Based on what you've shared, I don't think I'm the best fit for this particular scope. However, I'd recommend:
- [Alternative solution]
- [Resource to help DIY]
- [Referral to someone who is a better fit]

Best of luck with your project!

[Your name]"
```

### 阶段 5：路由与通知

**通知规则**：

```yaml
Hot Leads (30-40):
  - Immediate: Email + SMS to you
  - Action: Schedule within 24 hours
  - SLA: Respond within 2 hours

Warm Leads (16-29):
  - Immediate: Email to you (batch digest OK)
  - Action: Add to nurture sequence
  - SLA: Respond within 48 hours

Cold Leads (0-15):
  - Immediate: Polite decline auto-sent
  - Action: Add to general newsletter (if opted in)
  - SLA: None (automated)
```

## 高级功能

### 条件逻辑

基于回答进行分支：

```
IF project_type = "E-commerce" AND budget < $10k:
  → "For e-commerce projects under $10k, I recommend [platform]..."
  → Route to DIY resources
  → Offer paid consultation instead of full service

IF timeline = "ASAP" AND budget = "$15k+":
  → "Rush projects are possible with 25% premium..."
  → Priority notification to you
  → Expedited scheduling link
```

### 特定行业定制

**面向代理机构**：
- 捕获：当前代理关系、更换原因
- 评分：预算、时间线、决策流程
- 路由：按服务线（SEO、PPC、创意）

**面向顾问**：
- 捕获：问题紧迫性、内部能力、过往尝试
- 评分：复杂度、预算、投入程度
- 路由：按专长领域

**面向自由职业者**：
- 捕获：项目范围、长期合作还是一次性、沟通偏好
- 评分：费率契合度、项目兴趣、客户性格契合度
- 路由：按项目类型

### 集成点

**CRM 集成**：
- 在 HubSpot/Salesforce/Pipedrive 中创建联系人
- 用潜在客户得分和来源打标签
- 添加到合适的管道阶段

**日历集成**：
- 热门线索 → 优先预约链接（更短的预约提前期）
- 温热线索 → 标准预约链接
- 自动将上下文添加到日历描述中

**邮件集成**：
- 根据得分添加到细分列表
- 触发培育序列
- 跟踪互动以便重新评分

## 跟进序列

### 尚未准备好的培育（30 天）

**第 0 天**：感谢 + 相关资源
**第 3 天**：来自其行业的案例研究
**第 7 天**：教育性内容（博客文章、视频）
**第 14 天**：温和的回访 + 提供免费咨询
**第 21 天**：社会证明（推荐语、成果）
**第 30 天**："Still interested?" 重新激活

### 沉睡线索唤醒（90 天）

**第 90 天**："What changed?" 调研
**第 120 天**：新服务公告
**第 180 天**："Last chance" 告别邮件

## 需跟踪的指标

- **转化率**：接收启动 → 合格潜在客户
- **响应率**：你对热门线索的回复
- **成交率**：合格潜在客户 → 成交
- **平均成交金额**：按线索来源和得分
- **成交时长**：按线索温度
- **培育互动**：冷门线索的邮件打开/点击

## 最佳实践

1. **保持简短** —— 初始资格判定最多 3-5 个问题
2. **尽早询问预算** —— 快速过滤比价者
3. **保持对话感** —— 不是表单，而是对话
4. **快速响应** —— 5 分钟是热门线索的新标准
5. **全面个性化** —— 引用他们的具体回答
6. **设定预期** —— 告诉他们接下来会发生什么
7. **始终提供价值** —— 即使是"否"的回复也要给点有用的东西

## 常见错误

1. **问题过多** —— 超过 5 个问题后放弃率激增
2. **没有评分** —— 平等对待所有线索浪费时间
3. **响应迟缓** —— 热门线索在数小时内（而非数天）变冷
4. **千篇一律的回复** —— 明显的自动化会破坏信任
5. **没有培育** —— 温热线索经过时间与教育会变热
6. **忽视数据** —— 不根据转化模式进行迭代

## 集成思路

- 连接到 **proposal-generator** 为热门线索自动创建提案
- 与 **invoice-tracker** 搭配，在成交后管理客户付款
- 与 **content-repurposer** 配对，为培育序列创建引流磁铁

## 变现说明

此技能是 **Freelancer Revenue Engine** 的一部分。为获得最大价值，请搭配使用：
- `proposal-generator` —— 将合格潜在客户转化为提案
- `invoice-tracker` —— 管理客户付款

可用套装：Freelancer Revenue Engine ($89)
