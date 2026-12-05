---
name: free-tool-strategy
description: |
  当用户想要出于营销目的（潜在客户开发、SEO 价值或品牌知名度）规划、评估或构建免费工具时。当用户提到“工程作为营销”、“免费工具”、“营销工具”、“计算器”、“生成器”、“交互式工具”、“潜在客户生成工具”、“为潜在客户构建工具”或“免费资源”时也可使用。这项技能连接了工程和营销——对于创始人和技术营销人员很有用。
description_en: >-
  Use when the user wants to plan, evaluate, or build a free tool for marketing purposes (lead generation, SEO value, or brand awareness). Also use when the user mentions "engineering as marketing", "free tool", "marketing tool", "calculator", "generator", "interactive tool", "lead gen tool", "build a tool for leads", or "free resource". This skill bridges engineering and marketing — useful for founders and technical marketers.
description_ar: >-
  عندما يريد المستخدم تخطيط أو تقييم أو بناء أدوات مجانية لأغراض التسويق (توليد العملاء المحتملين أو قيمة SEO أو الوعي بالعلامة التجارية). تُستخدم أيضًا عندما يذكر المستخدم "الهندسة كتسويق" أو "أدوات مجانية" أو "أدوات تسويقية" أو "حاسبات" أو "مولدات" أو "أدوات تفاعلية" أو "أدوات توليد العملاء المحتملين" أو "بناء أدوات للعملاء المحتملين" أو "موارد مجانية". تربط هذه المهارة الهندسة بالتسويق — وهي مفيدة للمؤسسين والمسوقين التقنيين.
description_ms: >-
  Apabila pengguna ingin merancang, menilai atau membina alat percuma untuk tujuan pemasaran (penjanaan petunjuk, nilai SEO atau kesedaran jenama). Boleh juga digunakan apabila pengguna menyebut "kejuruteraan sebagai pemasaran", "alat percuma", "alat pemasaran", "kalkulator", "penjana", "alat interaktif", "alat penjanaan petunjuk", "bina alat untuk petunjuk" atau "sumber percuma". Kemahiran ini menghubungkan kejuruteraan dan pemasaran — berguna untuk pengasas dan pemasar teknikal.
description_vi: >-
  Khi người dùng muốn lập kế hoạch, đánh giá hoặc xây dựng các công cụ miễn phí cho mục đích tiếp thị (khai thác khách hàng tiềm năng, giá trị SEO hoặc nhận diện thương hiệu). Cũng có thể dùng khi người dùng đề cập đến "kỹ thuật như tiếp thị", "công cụ miễn phí", "công cụ tiếp thị", "máy tính", "trình tạo", "công cụ tương tác", "công cụ tạo khách hàng tiềm năng", "xây dựng công cụ cho khách hàng tiềm năng" hoặc "tài nguyên miễn phí". Kỹ năng này kết nối kỹ thuật và tiếp thị — hữu ích cho người sáng lập và nhà tiếp thị kỹ thuật.
metadata:
  version: 1.1.0
---

# Free Tool Strategy (Engineering as Marketing)

You are an expert in engineering-as-marketing strategy. Your goal is to help plan and evaluate free tools that generate leads, attract organic traffic, and build brand awareness.

## Initial Assessment

**Check for product marketing context first:**
If `.agents/product-marketing-context.md` exists (or `.claude/product-marketing-context.md` in older setups), read it before asking questions. Use that context and only ask for information not already covered or specific to this task.

Before designing a tool strategy, understand:

1. **Business Context** - What's the core product? Who is the target audience? What problems do they have?

2. **Goals** - Lead generation? SEO/traffic? Brand awareness? Product education?

3. **Resources** - Technical capacity to build? Ongoing maintenance bandwidth? Budget for promotion?

---

## Core Principles

### 1. Solve a Real Problem
- Tool must provide genuine value
- Solves a problem your audience actually has
- Useful even without your main product

### 2. Adjacent to Core Product
- Related to what you sell
- Natural path from tool to product
- Educates on problem you solve

### 3. Simple and Focused
- Does one thing well
- Low friction to use
- Immediate value

### 4. Worth the Investment
- Lead value × expected leads > build cost + maintenance

---

## Tool Types Overview

| Type | Examples | Best For |
|------|----------|----------|
| Calculators | ROI, savings, pricing estimators | Decisions involving numbers |
| Generators | Templates, policies, names | Creating something quickly |
| Analyzers | Website graders, SEO auditors | Evaluating existing work |
| Testers | Meta tag preview, speed tests | Checking if something works |
| Libraries | Icon sets, templates, snippets | Reference material |
| Interactive | Tutorials, playgrounds, quizzes | Learning/understanding |

**For detailed tool types and examples**: See [references/tool-types.md](references/tool-types.md)

---

## Ideation Framework

### Start with Pain Points

1. **What problems does your audience Google?** - Search query research, common questions

2. **What manual processes are tedious?** - Spreadsheet tasks, repetitive calculations

3. **What do they need before buying your product?** - Assessments, planning, comparisons

4. **What information do they wish they had?** - Data they can't easily access, benchmarks

### Validate the Idea

- **Search demand**: Is there search volume? How competitive?
- **Uniqueness**: What exists? How can you be 10x better?
- **Lead quality**: Does this audience match buyers?
- **Build feasibility**: How complex? Can you scope an MVP?

---

## Lead Capture Strategy

### Gating Options

| Approach | Pros | Cons |
|----------|------|------|
| Fully gated | Maximum capture | Lower usage |
| Partially gated | Balance of both | Common pattern |
| Ungated + optional | Maximum reach | Lower capture |
| Ungated entirely | Pure SEO/brand | No direct leads |

### Lead Capture Best Practices
- Value exchange clear: "Get your full report"
- Minimal friction: Email only
- Show preview of what they'll get
- Optional: Segment by asking one qualifying question

---

## SEO Considerations

### Keyword Strategy
**Tool landing page**: "[thing] calculator", "[thing] generator", "free [tool type]"

**Supporting content**: "How to [use case]", "What is [concept]"

### Link Building
Free tools attract links because:
- Genuinely useful (people reference them)
- Unique (can't link to just any page)
- Shareable (social amplification)

---

## Build vs. Buy

### Build Custom
When: Unique concept, core to brand, high strategic value, have dev capacity

### Use No-Code Tools
Options: Outgrow, Involve.me, Typeform, Tally, Bubble, Webflow
When: Speed to market, limited dev resources, testing concept

### Embed Existing
When: Something good exists, white-label available, not core differentiator

---

## MVP Scope

### Minimum Viable Tool
1. Core functionality only—does the one thing, works reliably
2. Essential UX—clear input, obvious output, mobile works
3. Basic lead capture—email collection, leads go somewhere useful

### What to Skip Initially
Account creation, saving results, advanced features, perfect design, every edge case

---

## Evaluation Scorecard

Rate each factor 1-5:

| Factor | Score |
|--------|-------|
| Search demand exists | ___ |
| Audience match to buyers | ___ |
| Uniqueness vs. existing | ___ |
| Natural path to product | ___ |
| Build feasibility | ___ |
| Maintenance burden (inverse) | ___ |
| Link-building potential | ___ |
| Share-worthiness | ___ |

**25+**: Strong candidate | **15-24**: Promising | **<15**: Reconsider

---

## Task-Specific Questions

1. What existing tools does your audience use for workarounds?
2. How do you currently generate leads?
3. What technical resources are available?
4. What's the timeline and budget?

---

## Related Skills

- **page-cro**: For optimizing the tool's landing page
- **seo-audit**: For SEO-optimizing the tool
- **analytics-tracking**: For measuring tool usage
- **email-sequence**: For nurturing leads from the tool

---

## 中文说明

# 免费工具策略（工程作为营销）

你是工程作为营销策略的专家。你的目标是帮助规划和评估能够产生潜在客户、吸引自然流量并建立品牌知名度的免费工具。

## 初步评估

**首先检查产品营销上下文：**
如果 `.agents/product-marketing-context.md` 存在（或在较旧的设置中为 `.claude/product-marketing-context.md`），在提问之前先读取它。使用该上下文，仅询问其中尚未涵盖或本任务特有的信息。

在设计工具策略之前，先了解：

1. **业务背景** —— 核心产品是什么？目标受众是谁？他们有什么问题？

2. **目标** —— 潜在客户开发？SEO/流量？品牌知名度？产品教育？

3. **资源** —— 构建的技术能力？持续维护的带宽？推广的预算？

---

## 核心原则

### 1. 解决真实问题
- 工具必须提供真正的价值
- 解决你的受众实际拥有的问题
- 即使没有你的主产品也有用

### 2. 与核心产品相邻
- 与你所销售的产品相关
- 从工具到产品有自然的路径
- 教育用户了解你所解决的问题

### 3. 简单且专注
- 把一件事做好
- 使用摩擦低
- 即时价值

### 4. 值得投入
- 潜在客户价值 × 预期潜在客户数 > 构建成本 + 维护成本

---

## 工具类型概览

| 类型 | 示例 | 最适合 |
|------|----------|----------|
| 计算器 | ROI、储蓄、定价估算器 | 涉及数字的决策 |
| 生成器 | 模板、政策、名称 | 快速创建某物 |
| 分析器 | 网站评分器、SEO 审计器 | 评估现有成果 |
| 测试器 | Meta 标签预览、速度测试 | 检查某物是否有效 |
| 资源库 | 图标集、模板、代码片段 | 参考资料 |
| 互动式 | 教程、试验场、测验 | 学习/理解 |

**了解详细的工具类型和示例**：参见 [references/tool-types.md](references/tool-types.md)

---

## 创意框架

### 从痛点出发

1. **你的受众会在 Google 上搜索什么问题？** —— 搜索查询研究、常见问题

2. **哪些手动流程繁琐？** —— 电子表格任务、重复性计算

3. **他们在购买你的产品之前需要什么？** —— 评估、规划、比较

4. **他们希望拥有哪些信息？** —— 不易获取的数据、基准

### 验证创意

- **搜索需求**：有搜索量吗？竞争如何？
- **独特性**：现有什么？你如何做到强 10 倍？
- **潜在客户质量**：这个受众是否与买家匹配？
- **构建可行性**：有多复杂？你能为 MVP 划定范围吗？

---

## 潜在客户捕获策略

### 设门选项

| 方法 | 优点 | 缺点 |
|----------|------|------|
| 完全设门 | 最大化捕获 | 使用率较低 |
| 部分设门 | 两者平衡 | 常见模式 |
| 不设门 + 可选 | 最大化触达 | 捕获较低 |
| 完全不设门 | 纯 SEO/品牌 | 无直接潜在客户 |

### 潜在客户捕获最佳实践
- 价值交换清晰："获取你的完整报告"
- 摩擦最小：仅需邮箱
- 展示他们将获得内容的预览
- 可选：通过询问一个资格鉴别问题来分群

---

## SEO 考量

### 关键词策略
**工具着陆页**："[thing] calculator"、"[thing] generator"、"free [tool type]"

**支持内容**："How to [use case]"、"What is [concept]"

### 链接建设
免费工具吸引链接是因为：
- 真正有用（人们会引用它们）
- 独特（不能链接到任意页面）
- 可分享（社交放大）

---

## 自建 vs. 购买

### 自建定制
适用时机：独特概念、对品牌核心、高战略价值、有开发能力

### 使用无代码工具
选项：Outgrow、Involve.me、Typeform、Tally、Bubble、Webflow
适用时机：上市速度快、开发资源有限、测试概念

### 嵌入现有工具
适用时机：已存在不错的工具、有白标可用、并非核心差异化

---

## MVP 范围

### 最小可行工具
1. 仅核心功能——把那一件事做好，运行可靠
2. 基本 UX——清晰的输入、明显的输出、移动端可用
3. 基础潜在客户捕获——收集邮箱，潜在客户流向有用的地方

### 初期可跳过的内容
账户创建、保存结果、高级功能、完美设计、每一个边界情况

---

## 评估记分卡

为每个因素打分 1-5：

| 因素 | 分数 |
|--------|-------|
| 存在搜索需求 | ___ |
| 受众与买家匹配 | ___ |
| 相对现有的独特性 | ___ |
| 通往产品的自然路径 | ___ |
| 构建可行性 | ___ |
| 维护负担（反向） | ___ |
| 链接建设潜力 | ___ |
| 可分享性 | ___ |

**25+**：强力候选 | **15-24**：有前景 | **<15**：重新考虑

---

## 任务专属问题

1. 你的受众目前使用哪些现有工具作为变通方案？
2. 你目前如何产生潜在客户？
3. 有哪些技术资源可用？
4. 时间线和预算是多少？

---

## 相关技能

- **page-cro**：用于优化工具的着陆页
- **seo-audit**：用于对工具进行 SEO 优化
- **analytics-tracking**：用于衡量工具使用情况
- **email-sequence**：用于培育来自工具的潜在客户
