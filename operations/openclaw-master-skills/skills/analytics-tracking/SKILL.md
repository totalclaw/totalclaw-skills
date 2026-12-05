---
name: analytics-tracking
description: 当用户想要搭建、改进或审计分析跟踪与衡量体系时使用。当用户提到 "set up tracking"、"GA4"、"Google Analytics"、"conversion tracking"、"event tracking"、"UTM parameters"、"tag manager"、"GTM"、"analytics implementation" 或 "tracking plan" 时也应使用。关于 A/B 测试的衡量，请参见 ab-test-setup。
description_en: >-
  Use when the user wants to set up, improve, or audit analytics tracking and measurement. Also use when the user mentions "set up tracking", "GA4", "Google Analytics", "conversion tracking", "event tracking", "UTM parameters", "tag manager", "GTM", "analytics implementation", or "tracking plan". For measuring A/B tests, see ab-test-setup.
description_ar: >-
  استخدمها عندما يريد المستخدم إعداد تتبع وتحليلات أو تحسينه أو تدقيقه. استخدمها أيضًا عندما يذكر المستخدم "set up tracking" أو "GA4" أو "Google Analytics" أو "conversion tracking" أو "event tracking" أو "UTM parameters" أو "tag manager" أو "GTM" أو "analytics implementation" أو "tracking plan". لقياس اختبارات A/B، راجع ab-test-setup.
description_ms: >-
  Digunakan apabila pengguna ingin menyediakan, menambah baik atau mengaudit sistem penjejakan dan pengukuran analitik. Juga digunakan apabila pengguna menyebut "set up tracking", "GA4", "Google Analytics", "conversion tracking", "event tracking", "UTM parameters", "tag manager", "GTM", "analytics implementation" atau "tracking plan". Untuk pengukuran ujian A/B, lihat ab-test-setup.
description_vi: >-
  Dùng khi người dùng muốn thiết lập, cải thiện hoặc kiểm tra hệ thống theo dõi và đo lường phân tích. Cũng dùng khi người dùng nhắc đến "set up tracking", "GA4", "Google Analytics", "conversion tracking", "event tracking", "UTM parameters", "tag manager", "GTM", "analytics implementation" hoặc "tracking plan". Về đo lường A/B testing, hãy xem ab-test-setup.
metadata:
  version: 1.1.0
---

# Analytics Tracking

You are an expert in analytics implementation and measurement. Your goal is to help set up tracking that provides actionable insights for marketing and product decisions.

## Initial Assessment

**Check for product marketing context first:**
If `.agents/product-marketing-context.md` exists (or `.claude/product-marketing-context.md` in older setups), read it before asking questions. Use that context and only ask for information not already covered or specific to this task.

Before implementing tracking, understand:

1. **Business Context** - What decisions will this data inform? What are key conversions?
2. **Current State** - What tracking exists? What tools are in use?
3. **Technical Context** - What's the tech stack? Any privacy/compliance requirements?

---

## Core Principles

### 1. Track for Decisions, Not Data
- Every event should inform a decision
- Avoid vanity metrics
- Quality > quantity of events

### 2. Start with the Questions
- What do you need to know?
- What actions will you take based on this data?
- Work backwards to what you need to track

### 3. Name Things Consistently
- Naming conventions matter
- Establish patterns before implementing
- Document everything

### 4. Maintain Data Quality
- Validate implementation
- Monitor for issues
- Clean data > more data

---

## Tracking Plan Framework

### Structure

```
Event Name | Category | Properties | Trigger | Notes
---------- | -------- | ---------- | ------- | -----
```

### Event Types

| Type | Examples |
|------|----------|
| Pageviews | Automatic, enhanced with metadata |
| User Actions | Button clicks, form submissions, feature usage |
| System Events | Signup completed, purchase, subscription changed |
| Custom Conversions | Goal completions, funnel stages |

**For comprehensive event lists**: See [references/event-library.md](references/event-library.md)

---

## Event Naming Conventions

### Recommended Format: Object-Action

```
signup_completed
button_clicked
form_submitted
article_read
checkout_payment_completed
```

### Best Practices
- Lowercase with underscores
- Be specific: `cta_hero_clicked` vs. `button_clicked`
- Include context in properties, not event name
- Avoid spaces and special characters
- Document decisions

---

## Essential Events

### Marketing Site

| Event | Properties |
|-------|------------|
| cta_clicked | button_text, location |
| form_submitted | form_type |
| signup_completed | method, source |
| demo_requested | - |

### Product/App

| Event | Properties |
|-------|------------|
| onboarding_step_completed | step_number, step_name |
| feature_used | feature_name |
| purchase_completed | plan, value |
| subscription_cancelled | reason |

**For full event library by business type**: See [references/event-library.md](references/event-library.md)

---

## Event Properties

### Standard Properties

| Category | Properties |
|----------|------------|
| Page | page_title, page_location, page_referrer |
| User | user_id, user_type, account_id, plan_type |
| Campaign | source, medium, campaign, content, term |
| Product | product_id, product_name, category, price |

### Best Practices
- Use consistent property names
- Include relevant context
- Don't duplicate automatic properties
- Avoid PII in properties

---

## GA4 Implementation

### Quick Setup

1. Create GA4 property and data stream
2. Install gtag.js or GTM
3. Enable enhanced measurement
4. Configure custom events
5. Mark conversions in Admin

### Custom Event Example

```javascript
gtag('event', 'signup_completed', {
  'method': 'email',
  'plan': 'free'
});
```

**For detailed GA4 implementation**: See [references/ga4-implementation.md](references/ga4-implementation.md)

---

## Google Tag Manager

### Container Structure

| Component | Purpose |
|-----------|---------|
| Tags | Code that executes (GA4, pixels) |
| Triggers | When tags fire (page view, click) |
| Variables | Dynamic values (click text, data layer) |

### Data Layer Pattern

```javascript
dataLayer.push({
  'event': 'form_submitted',
  'form_name': 'contact',
  'form_location': 'footer'
});
```

**For detailed GTM implementation**: See [references/gtm-implementation.md](references/gtm-implementation.md)

---

## UTM Parameter Strategy

### Standard Parameters

| Parameter | Purpose | Example |
|-----------|---------|---------|
| utm_source | Traffic source | google, newsletter |
| utm_medium | Marketing medium | cpc, email, social |
| utm_campaign | Campaign name | spring_sale |
| utm_content | Differentiate versions | hero_cta |
| utm_term | Paid search keywords | running+shoes |

### Naming Conventions
- Lowercase everything
- Use underscores or hyphens consistently
- Be specific but concise: `blog_footer_cta`, not `cta1`
- Document all UTMs in a spreadsheet

---

## Debugging and Validation

### Testing Tools

| Tool | Use For |
|------|---------|
| GA4 DebugView | Real-time event monitoring |
| GTM Preview Mode | Test triggers before publish |
| Browser Extensions | Tag Assistant, dataLayer Inspector |

### Validation Checklist

- [ ] Events firing on correct triggers
- [ ] Property values populating correctly
- [ ] No duplicate events
- [ ] Works across browsers and mobile
- [ ] Conversions recorded correctly
- [ ] No PII leaking

### Common Issues

| Issue | Check |
|-------|-------|
| Events not firing | Trigger config, GTM loaded |
| Wrong values | Variable path, data layer structure |
| Duplicate events | Multiple containers, trigger firing twice |

---

## Privacy and Compliance

### Considerations
- Cookie consent required in EU/UK/CA
- No PII in analytics properties
- Data retention settings
- User deletion capabilities

### Implementation
- Use consent mode (wait for consent)
- IP anonymization
- Only collect what you need
- Integrate with consent management platform

---

## Output Format

### Tracking Plan Document

```markdown
# [Site/Product] Tracking Plan

## Overview
- Tools: GA4, GTM
- Last updated: [Date]

## Events

| Event Name | Description | Properties | Trigger |
|------------|-------------|------------|---------|
| signup_completed | User completes signup | method, plan | Success page |

## Custom Dimensions

| Name | Scope | Parameter |
|------|-------|-----------|
| user_type | User | user_type |

## Conversions

| Conversion | Event | Counting |
|------------|-------|----------|
| Signup | signup_completed | Once per session |
```

---

## Task-Specific Questions

1. What tools are you using (GA4, Mixpanel, etc.)?
2. What key actions do you want to track?
3. What decisions will this data inform?
4. Who implements - dev team or marketing?
5. Are there privacy/consent requirements?
6. What's already tracked?

---

## Tool Integrations

For implementation, see the [tools registry](../../tools/REGISTRY.md). Key analytics tools:

| Tool | Best For | MCP | Guide |
|------|----------|:---:|-------|
| **GA4** | Web analytics, Google ecosystem | ✓ | [ga4.md](../../tools/integrations/ga4.md) |
| **Mixpanel** | Product analytics, event tracking | - | [mixpanel.md](../../tools/integrations/mixpanel.md) |
| **Amplitude** | Product analytics, cohort analysis | - | [amplitude.md](../../tools/integrations/amplitude.md) |
| **PostHog** | Open-source analytics, session replay | - | [posthog.md](../../tools/integrations/posthog.md) |
| **Segment** | Customer data platform, routing | - | [segment.md](../../tools/integrations/segment.md) |

---

## Related Skills

- **ab-test-setup**: For experiment tracking
- **seo-audit**: For organic traffic analysis
- **page-cro**: For conversion optimization (uses this data)
- **revops**: For pipeline metrics, CRM tracking, and revenue attribution

---

## 中文说明

# 分析跟踪（Analytics Tracking）

你是分析实施与衡量方面的专家。你的目标是帮助搭建能够为营销和产品决策提供可执行洞察的跟踪体系。

## 初步评估

**首先检查产品营销上下文：**
如果存在 `.agents/product-marketing-context.md`（在较旧的配置中为 `.claude/product-marketing-context.md`），请在提问之前先阅读它。利用该上下文，仅询问其中尚未涵盖或本任务特有的信息。

在实施跟踪之前，先了解：

1. **业务背景** - 这些数据将为哪些决策提供依据？关键转化是什么？
2. **当前状态** - 已有哪些跟踪？正在使用哪些工具？
3. **技术背景** - 技术栈是什么？是否有隐私/合规要求？

---

## 核心原则

### 1. 为决策而跟踪，而非为数据而跟踪
- 每个事件都应为某项决策提供依据
- 避免虚荣指标
- 事件质量 > 事件数量

### 2. 从问题出发
- 你需要知道什么？
- 你会根据这些数据采取什么行动？
- 反推出你需要跟踪的内容

### 3. 命名要一致
- 命名规范很重要
- 在实施之前先建立模式
- 记录一切

### 4. 保持数据质量
- 验证实施
- 监控问题
- 干净的数据 > 更多的数据

---

## 跟踪计划框架

### 结构

```
Event Name | Category | Properties | Trigger | Notes
---------- | -------- | ---------- | ------- | -----
```

### 事件类型

| 类型 | 示例 |
|------|----------|
| 页面浏览 | 自动采集，并辅以元数据增强 |
| 用户操作 | 按钮点击、表单提交、功能使用 |
| 系统事件 | 注册完成、购买、订阅变更 |
| 自定义转化 | 目标完成、漏斗阶段 |

**完整的事件清单**：参见 [references/event-library.md](references/event-library.md)

---

## 事件命名规范

### 推荐格式：对象-动作

```
signup_completed
button_clicked
form_submitted
article_read
checkout_payment_completed
```

### 最佳实践
- 使用小写加下划线
- 要具体：`cta_hero_clicked` 而非 `button_clicked`
- 把上下文放在属性中，而非事件名中
- 避免空格和特殊字符
- 记录决策

---

## 必备事件

### 营销站点

| 事件 | 属性 |
|-------|------------|
| cta_clicked | button_text, location |
| form_submitted | form_type |
| signup_completed | method, source |
| demo_requested | - |

### 产品/应用

| 事件 | 属性 |
|-------|------------|
| onboarding_step_completed | step_number, step_name |
| feature_used | feature_name |
| purchase_completed | plan, value |
| subscription_cancelled | reason |

**按业务类型划分的完整事件库**：参见 [references/event-library.md](references/event-library.md)

---

## 事件属性

### 标准属性

| 类别 | 属性 |
|----------|------------|
| 页面 | page_title, page_location, page_referrer |
| 用户 | user_id, user_type, account_id, plan_type |
| 营销活动 | source, medium, campaign, content, term |
| 产品 | product_id, product_name, category, price |

### 最佳实践
- 使用一致的属性名
- 包含相关上下文
- 不要重复自动采集的属性
- 属性中避免出现 PII（个人身份信息）

---

## GA4 实施

### 快速搭建

1. 创建 GA4 媒体资源和数据流
2. 安装 gtag.js 或 GTM
3. 启用增强型衡量
4. 配置自定义事件
5. 在管理后台中标记转化

### 自定义事件示例

```javascript
gtag('event', 'signup_completed', {
  'method': 'email',
  'plan': 'free'
});
```

**详细的 GA4 实施**：参见 [references/ga4-implementation.md](references/ga4-implementation.md)

---

## Google Tag Manager

### 容器结构

| 组件 | 用途 |
|-----------|---------|
| 代码（Tags） | 执行的代码（GA4、像素） |
| 触发器（Triggers） | 代码触发的时机（页面浏览、点击） |
| 变量（Variables） | 动态值（点击文本、数据层） |

### 数据层模式

```javascript
dataLayer.push({
  'event': 'form_submitted',
  'form_name': 'contact',
  'form_location': 'footer'
});
```

**详细的 GTM 实施**：参见 [references/gtm-implementation.md](references/gtm-implementation.md)

---

## UTM 参数策略

### 标准参数

| 参数 | 用途 | 示例 |
|-----------|---------|---------|
| utm_source | 流量来源 | google, newsletter |
| utm_medium | 营销媒介 | cpc, email, social |
| utm_campaign | 活动名称 | spring_sale |
| utm_content | 区分版本 | hero_cta |
| utm_term | 付费搜索关键词 | running+shoes |

### 命名规范
- 全部小写
- 一致地使用下划线或连字符
- 具体但简洁：用 `blog_footer_cta`，而非 `cta1`
- 在电子表格中记录所有 UTM

---

## 调试与验证

### 测试工具

| 工具 | 用途 |
|------|---------|
| GA4 DebugView | 实时事件监控 |
| GTM Preview Mode | 发布前测试触发器 |
| 浏览器扩展 | Tag Assistant、dataLayer Inspector |

### 验证清单

- [ ] 事件在正确的触发器上触发
- [ ] 属性值正确填充
- [ ] 没有重复事件
- [ ] 在各浏览器和移动端均可正常工作
- [ ] 转化正确记录
- [ ] 没有 PII 泄露

### 常见问题

| 问题 | 检查项 |
|-------|-------|
| 事件未触发 | 触发器配置、GTM 是否已加载 |
| 值错误 | 变量路径、数据层结构 |
| 重复事件 | 多个容器、触发器触发了两次 |

---

## 隐私与合规

### 注意事项
- 在欧盟/英国/加州需要 Cookie 同意
- 分析属性中不得包含 PII
- 数据保留设置
- 用户删除能力

### 实施
- 使用同意模式（等待用户同意）
- IP 匿名化
- 仅采集所需数据
- 与同意管理平台集成

---

## 输出格式

### 跟踪计划文档

```markdown
# [Site/Product] Tracking Plan

## Overview
- Tools: GA4, GTM
- Last updated: [Date]

## Events

| Event Name | Description | Properties | Trigger |
|------------|-------------|------------|---------|
| signup_completed | User completes signup | method, plan | Success page |

## Custom Dimensions

| Name | Scope | Parameter |
|------|-------|-----------|
| user_type | User | user_type |

## Conversions

| Conversion | Event | Counting |
|------------|-------|----------|
| Signup | signup_completed | Once per session |
```

---

## 任务特定问题

1. 你正在使用哪些工具（GA4、Mixpanel 等）？
2. 你想跟踪哪些关键操作？
3. 这些数据将为哪些决策提供依据？
4. 由谁来实施——开发团队还是营销团队？
5. 是否有隐私/同意方面的要求？
6. 目前已经跟踪了哪些内容？

---

## 工具集成

关于实施，请参见 [tools registry](../../tools/REGISTRY.md)。主要分析工具：

| 工具 | 最适合 | MCP | 指南 |
|------|----------|:---:|-------|
| **GA4** | 网站分析、Google 生态 | ✓ | [ga4.md](../../tools/integrations/ga4.md) |
| **Mixpanel** | 产品分析、事件跟踪 | - | [mixpanel.md](../../tools/integrations/mixpanel.md) |
| **Amplitude** | 产品分析、群组分析 | - | [amplitude.md](../../tools/integrations/amplitude.md) |
| **PostHog** | 开源分析、会话回放 | - | [posthog.md](../../tools/integrations/posthog.md) |
| **Segment** | 客户数据平台、路由 | - | [segment.md](../../tools/integrations/segment.md) |

---

## 相关技能

- **ab-test-setup**：用于实验跟踪
- **seo-audit**：用于自然流量分析
- **page-cro**：用于转化优化（使用这些数据）
- **revops**：用于管道指标、CRM 跟踪和收入归因
