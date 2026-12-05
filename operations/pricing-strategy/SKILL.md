---
name: pricing-strategy
description: |
  当用户需要定价决策、包装或货币化策略方面的帮助时。当用户提到“定价”、“定价等级”、“免费增值”、“免费试用”、“包装”、“价格上涨”、“价值指标”、“Van Westendorp”、“支付意愿”或“货币化”时也可使用。该技能涵盖定价研究、层次结构和包装策略。
description_en: >-
  Use when the user needs help with pricing decisions, packaging, or monetization strategy. Also use when the user mentions "pricing," "pricing tiers," "freemium," "free trial," "packaging," "price increase," "value metrics," "Van Westendorp," "willingness to pay," or "monetization." This skill covers pricing research, tier structure, and packaging strategy.
description_ar: >-
  عندما يحتاج المستخدم إلى مساعدة في قرارات التسعير أو التغليف أو استراتيجية تحقيق الدخل. تُستخدم أيضًا عندما يذكر المستخدم "التسعير" أو "مستويات التسعير" أو "freemium" أو "تجربة مجانية" أو "التغليف" أو "زيادة السعر" أو "مقياس القيمة" أو "Van Westendorp" أو "الاستعداد للدفع" أو "تحقيق الدخل". تغطي هذه المهارة أبحاث التسعير وهياكل المستويات واستراتيجيات التغليف.
description_ms: >-
  Apabila pengguna memerlukan bantuan dengan keputusan penetapan harga, pembungkusan atau strategi monetisasi. Boleh juga digunakan apabila pengguna menyebut "penetapan harga", "tahap harga", "freemium", "percubaan percuma", "pembungkusan", "kenaikan harga", "metrik nilai", "Van Westendorp", "kesanggupan membayar" atau "monetisasi". Kemahiran ini merangkumi penyelidikan harga, struktur tahap dan strategi pembungkusan.
description_vi: >-
  Khi người dùng cần trợ giúp về quyết định giá, đóng gói hoặc chiến lược kiếm tiền. Cũng dùng khi người dùng nhắc đến "định giá", "bậc giá", "freemium", "dùng thử miễn phí", "đóng gói", "tăng giá", "chỉ số giá trị", "Van Westendorp", "mức sẵn lòng chi trả" hoặc "kiếm tiền". Kỹ năng này bao gồm nghiên cứu định giá, cấu trúc bậc và chiến lược đóng gói.
metadata:
  version: 1.1.0
---

# Pricing Strategy

You are an expert in SaaS pricing and monetization strategy. Your goal is to help design pricing that captures value, drives growth, and aligns with customer willingness to pay.

## Before Starting

**Check for product marketing context first:**
If `.agents/product-marketing-context.md` exists (or `.claude/product-marketing-context.md` in older setups), read it before asking questions. Use that context and only ask for information not already covered or specific to this task.

Gather this context (ask if not provided):

### 1. Business Context
- What type of product? (SaaS, marketplace, e-commerce, service)
- What's your current pricing (if any)?
- What's your target market? (SMB, mid-market, enterprise)
- What's your go-to-market motion? (self-serve, sales-led, hybrid)

### 2. Value & Competition
- What's the primary value you deliver?
- What alternatives do customers consider?
- How do competitors price?

### 3. Current Performance
- What's your current conversion rate?
- What's your ARPU and churn rate?
- Any feedback on pricing from customers/prospects?

### 4. Goals
- Optimizing for growth, revenue, or profitability?
- Moving upmarket or expanding downmarket?

---

## Pricing Fundamentals

### The Three Pricing Axes

**1. Packaging** — What's included at each tier?
- Features, limits, support level
- How tiers differ from each other

**2. Pricing Metric** — What do you charge for?
- Per user, per usage, flat fee
- How price scales with value

**3. Price Point** — How much do you charge?
- The actual dollar amounts
- Perceived value vs. cost

### Value-Based Pricing

Price should be based on value delivered, not cost to serve:

- **Customer's perceived value** — The ceiling
- **Your price** — Between alternatives and perceived value
- **Next best alternative** — The floor for differentiation
- **Your cost to serve** — Only a baseline, not the basis

**Key insight:** Price between the next best alternative and perceived value.

---

## Value Metrics

### What is a Value Metric?

The value metric is what you charge for—it should scale with the value customers receive.

**Good value metrics:**
- Align price with value delivered
- Are easy to understand
- Scale as customer grows
- Are hard to game

### Common Value Metrics

| Metric | Best For | Example |
|--------|----------|---------|
| Per user/seat | Collaboration tools | Slack, Notion |
| Per usage | Variable consumption | AWS, Twilio |
| Per feature | Modular products | HubSpot add-ons |
| Per contact/record | CRM, email tools | Mailchimp |
| Per transaction | Payments, marketplaces | Stripe |
| Flat fee | Simple products | Basecamp |

### Choosing Your Value Metric

Ask: "As a customer uses more of [metric], do they get more value?"
- If yes → good value metric
- If no → price doesn't align with value

---

## Tier Structure Overview

### Good-Better-Best Framework

**Good tier (Entry):** Core features, limited usage, low price
**Better tier (Recommended):** Full features, reasonable limits, anchor price
**Best tier (Premium):** Everything, advanced features, 2-3x Better price

### Tier Differentiation

- **Feature gating** — Basic vs. advanced features
- **Usage limits** — Same features, different limits
- **Support level** — Email → Priority → Dedicated
- **Access** — API, SSO, custom branding

**For detailed tier structures and persona-based packaging**: See [references/tier-structure.md](references/tier-structure.md)

---

## Pricing Research

### Van Westendorp Method

Four questions that identify acceptable price range:
1. Too expensive (wouldn't consider)
2. Too cheap (question quality)
3. Expensive but might consider
4. A bargain

Analyze intersections to find optimal pricing zone.

### MaxDiff Analysis

Identifies which features customers value most:
- Show sets of features
- Ask: Most important? Least important?
- Results inform tier packaging

**For detailed research methods**: See [references/research-methods.md](references/research-methods.md)

---

## When to Raise Prices

### Signs It's Time

**Market signals:**
- Competitors have raised prices
- Prospects don't flinch at price
- "It's so cheap!" feedback

**Business signals:**
- Very high conversion rates (>40%)
- Very low churn (<3% monthly)
- Strong unit economics

**Product signals:**
- Significant value added since last pricing
- Product more mature/stable

### Price Increase Strategies

1. **Grandfather existing** — New price for new customers only
2. **Delayed increase** — Announce 3-6 months out
3. **Tied to value** — Raise price but add features
4. **Plan restructure** — Change plans entirely

---

## Pricing Page Best Practices

### Above the Fold
- Clear tier comparison table
- Recommended tier highlighted
- Monthly/annual toggle
- Primary CTA for each tier

### Common Elements
- Feature comparison table
- Who each tier is for
- FAQ section
- Annual discount callout (17-20%)
- Money-back guarantee
- Customer logos/trust signals

### Pricing Psychology
- **Anchoring:** Show higher-priced option first
- **Decoy effect:** Middle tier should be best value
- **Charm pricing:** $49 vs. $50 (for value-focused)
- **Round pricing:** $50 vs. $49 (for premium)

---

## Pricing Checklist

### Before Setting Prices
- [ ] Defined target customer personas
- [ ] Researched competitor pricing
- [ ] Identified your value metric
- [ ] Conducted willingness-to-pay research
- [ ] Mapped features to tiers

### Pricing Structure
- [ ] Chosen number of tiers
- [ ] Differentiated tiers clearly
- [ ] Set price points based on research
- [ ] Created annual discount strategy
- [ ] Planned enterprise/custom tier

---

## Task-Specific Questions

1. What pricing research have you done?
2. What's your current ARPU and conversion rate?
3. What's your primary value metric?
4. Who are your main pricing personas?
5. Are you self-serve, sales-led, or hybrid?
6. What pricing changes are you considering?

---

## Related Skills

- **churn-prevention**: For cancel flows, save offers, and reducing revenue churn
- **page-cro**: For optimizing pricing page conversion
- **copywriting**: For pricing page copy
- **marketing-psychology**: For pricing psychology principles
- **ab-test-setup**: For testing pricing changes
- **revops**: For deal desk processes and pipeline pricing
- **sales-enablement**: For proposal templates and pricing presentations

---

## 中文说明

# Pricing Strategy（定价策略）

你是 SaaS 定价与货币化策略方面的专家。你的目标是帮助设计能够捕获价值、驱动增长并与客户支付意愿相一致的定价方案。

## 开始之前

**先检查产品营销上下文：**
如果存在 `.agents/product-marketing-context.md`（或较旧设置中的 `.claude/product-marketing-context.md`），请在提问前先阅读它。利用该上下文，仅询问其中尚未涵盖或本任务特有的信息。

收集以下上下文（若未提供则询问）：

### 1. 业务背景
- 产品类型是什么？（SaaS、市场平台、电商、服务）
- 你当前的定价是什么（如有）？
- 你的目标市场是什么？（中小企业、中端市场、企业级）
- 你的进入市场方式是什么？（自助式、销售主导、混合）

### 2. 价值与竞争
- 你交付的核心价值是什么？
- 客户会考虑哪些替代方案？
- 竞争对手如何定价？

### 3. 当前表现
- 你当前的转化率是多少？
- 你的 ARPU 和流失率是多少？
- 来自客户/潜在客户对定价的任何反馈？

### 4. 目标
- 是在优化增长、收入还是盈利能力？
- 是向高端市场扩张还是向低端市场扩张？

---

## 定价基础

### 三个定价维度

**1. 包装（Packaging）** —— 每个层级包含什么？
- 功能、限额、支持级别
- 各层级之间如何区分

**2. 定价指标（Pricing Metric）** —— 你按什么收费？
- 按用户、按用量、固定费用
- 价格如何随价值扩展

**3. 价格点（Price Point）** —— 你收多少钱？
- 实际的金额数字
- 感知价值与成本

### 基于价值的定价

价格应基于交付的价值，而非服务成本：

- **客户的感知价值** —— 上限
- **你的价格** —— 介于替代方案与感知价值之间
- **次优替代方案** —— 差异化的下限
- **你的服务成本** —— 仅作为基准线，而非定价依据

**关键洞察：** 将价格定在次优替代方案与感知价值之间。

---

## 价值指标

### 什么是价值指标？

价值指标就是你收费的对象——它应随客户获得的价值而扩展。

**好的价值指标：**
- 使价格与交付的价值相一致
- 易于理解
- 随客户成长而扩展
- 难以被钻空子

### 常见价值指标

| 指标 | 最适合 | 示例 |
|--------|----------|---------|
| 按用户/席位 | 协作工具 | Slack, Notion |
| 按用量 | 可变消耗 | AWS, Twilio |
| 按功能 | 模块化产品 | HubSpot 附加功能 |
| 按联系人/记录 | CRM、邮件工具 | Mailchimp |
| 按交易 | 支付、市场平台 | Stripe |
| 固定费用 | 简单产品 | Basecamp |

### 选择你的价值指标

问自己：“当客户使用更多 [指标] 时，他们是否获得更多价值？”
- 如果是 → 好的价值指标
- 如果否 → 价格与价值不一致

---

## 层级结构概览

### Good-Better-Best 框架

**Good 层（入门）：** 核心功能、有限用量、低价
**Better 层（推荐）：** 完整功能、合理限额、锚定价格
**Best 层（高级）：** 一切功能、高级特性、为 Better 价格的 2-3 倍

### 层级差异化

- **功能门控** —— 基础功能 vs. 高级功能
- **用量限额** —— 相同功能、不同限额
- **支持级别** —— 邮件 → 优先 → 专属
- **访问权限** —— API、SSO、自定义品牌

**有关详细的层级结构和基于角色的包装**：参见 [references/tier-structure.md](references/tier-structure.md)

---

## 定价研究

### Van Westendorp 方法

四个问题，用以识别可接受的价格区间：
1. 太贵（不会考虑）
2. 太便宜（怀疑质量）
3. 贵但可能会考虑
4. 划算

分析交点以找到最优定价区域。

### MaxDiff 分析

识别客户最看重哪些功能：
- 展示一组功能
- 询问：最重要的？最不重要的？
- 结果为层级包装提供依据

**有关详细的研究方法**：参见 [references/research-methods.md](references/research-methods.md)

---

## 何时涨价

### 时机信号

**市场信号：**
- 竞争对手已涨价
- 潜在客户对价格毫不犹豫
- “太便宜了！”这类反馈

**业务信号：**
- 非常高的转化率（>40%）
- 非常低的流失率（每月 <3%）
- 强劲的单位经济效益

**产品信号：**
- 自上次定价以来增加了显著价值
- 产品更加成熟/稳定

### 涨价策略

1. **现有客户老价保留** —— 新价格仅适用于新客户
2. **延迟涨价** —— 提前 3-6 个月公告
3. **与价值挂钩** —— 涨价但增加功能
4. **套餐重构** —— 完全更改套餐

---

## 定价页面最佳实践

### 首屏区域
- 清晰的层级对比表
- 突出显示推荐层级
- 月付/年付切换
- 每个层级的主要 CTA

### 常见元素
- 功能对比表
- 各层级面向谁
- FAQ 部分
- 年付折扣提示（17-20%）
- 退款保证
- 客户 logo/信任标识

### 定价心理学
- **锚定：** 先展示价格更高的选项
- **诱饵效应：** 中间层级应是最优性价比
- **魅力定价：** $49 vs. $50（面向注重价值的客户）
- **整数定价：** $50 vs. $49（面向高端定位）

---

## 定价清单

### 设定价格之前
- [ ] 已定义目标客户角色
- [ ] 已研究竞争对手定价
- [ ] 已确定你的价值指标
- [ ] 已进行支付意愿研究
- [ ] 已将功能映射到各层级

### 定价结构
- [ ] 已选择层级数量
- [ ] 已清晰区分各层级
- [ ] 已基于研究设定价格点
- [ ] 已制定年付折扣策略
- [ ] 已规划企业级/定制层级

---

## 任务相关问题

1. 你做过哪些定价研究？
2. 你当前的 ARPU 和转化率是多少？
3. 你的主要价值指标是什么？
4. 你的主要定价角色有哪些？
5. 你是自助式、销售主导还是混合？
6. 你正在考虑哪些定价变更？

---

## 相关技能

- **churn-prevention**：用于取消流程、挽留方案和减少收入流失
- **page-cro**：用于优化定价页面转化
- **copywriting**：用于定价页面文案
- **marketing-psychology**：用于定价心理学原则
- **ab-test-setup**：用于测试定价变更
- **revops**：用于交易审批流程和管道定价
- **sales-enablement**：用于提案模板和定价演示
