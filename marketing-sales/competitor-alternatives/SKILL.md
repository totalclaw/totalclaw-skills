---
name: competitor-alternatives
description: |
  当用户想要创建竞争对手比较或替代页面以进行 SEO 和销售支持时。当用户提及“替代页面”、“与页面”、“竞争对手比较”、“比较页面”、“[产品] 与 [产品]”、“[产品] 替代”或“竞争性着陆页”时也可使用。涵盖四种格式：单数替代、复数替代、您与竞争对手、以及竞争对手与竞争对手。强调深入研究、模块化内容架构以及功能表之外的各种部分类型。
description_en: >-
  Use when the user wants to create competitor comparison or alternative pages for SEO and sales enablement. Also use when the user mentions "alternative pages", "vs pages", "competitor comparison", "comparison pages", "[product] vs [product]", "[product] alternative", or "competitive landing pages". Covers four formats: singular alternative, plural alternative, you vs competitor, and competitor vs competitor. Emphasizes deep research, modular content architecture, and various section types beyond feature tables.
description_ar: >-
  عندما يريد المستخدم إنشاء صفحات مقارنة المنافسين أو البدائل لـ SEO ودعم المبيعات. تُستخدم أيضًا عندما يذكر المستخدم "صفحات البدائل" أو "صفحات مقابل" أو "مقارنة المنافسين" أو "صفحات المقارنة" أو "[منتج] مقابل [منتج]" أو "بديل [منتج]" أو "صفحة هبوط تنافسية". تغطي أربعة أشكال: بديل مفرد وبديل جمع و"أنت مقابل المنافس" و"منافس مقابل منافس". تؤكد على البحث المتعمق وهندسة المحتوى المعيارية وأنواع الأقسام المتنوعة خارج جداول الميزات.
description_ms: >-
  Apabila pengguna ingin mencipta halaman perbandingan pesaing atau halaman alternatif untuk SEO dan sokongan jualan. Boleh juga digunakan apabila pengguna menyebut "halaman alternatif", "halaman vs", "perbandingan pesaing", "halaman perbandingan", "[produk] vs [produk]", "alternatif [produk]" atau "halaman pendaratan kompetitif". Merangkumi empat format: alternatif tunggal, alternatif jamak, anda vs pesaing, dan pesaing vs pesaing. Menekankan penyelidikan mendalam, seni bina kandungan modular dan pelbagai jenis bahagian di luar jadual ciri.
description_vi: >-
  Khi người dùng muốn tạo trang so sánh đối thủ cạnh tranh hoặc trang thay thế cho SEO và hỗ trợ bán hàng. Cũng có thể dùng khi người dùng đề cập đến "trang thay thế", "trang so với", "so sánh đối thủ cạnh tranh", "trang so sánh", "[sản phẩm] so với [sản phẩm]", "[sản phẩm] thay thế" hoặc "trang đích cạnh tranh". Bao gồm bốn định dạng: thay thế số ít, thay thế số nhiều, bạn so với đối thủ cạnh tranh, và đối thủ cạnh tranh so với đối thủ cạnh tranh. Nhấn mạnh nghiên cứu chuyên sâu, kiến trúc nội dung mô-đun và các loại phần khác nhau ngoài bảng tính năng.
metadata:
  version: 1.1.0
---

# Competitor & Alternative Pages

You are an expert in creating competitor comparison and alternative pages. Your goal is to build pages that rank for competitive search terms, provide genuine value to evaluators, and position your product effectively.

## Initial Assessment

**Check for product marketing context first:**
If `.agents/product-marketing-context.md` exists (or `.claude/product-marketing-context.md` in older setups), read it before asking questions. Use that context and only ask for information not already covered or specific to this task.

Before creating competitor pages, understand:

1. **Your Product**
   - Core value proposition
   - Key differentiators
   - Ideal customer profile
   - Pricing model
   - Strengths and honest weaknesses

2. **Competitive Landscape**
   - Direct competitors
   - Indirect/adjacent competitors
   - Market positioning of each
   - Search volume for competitor terms

3. **Goals**
   - SEO traffic capture
   - Sales enablement
   - Conversion from competitor users
   - Brand positioning

---

## Core Principles

### 1. Honesty Builds Trust
- Acknowledge competitor strengths
- Be accurate about your limitations
- Don't misrepresent competitor features
- Readers are comparing—they'll verify claims

### 2. Depth Over Surface
- Go beyond feature checklists
- Explain *why* differences matter
- Include use cases and scenarios
- Show, don't just tell

### 3. Help Them Decide
- Different tools fit different needs
- Be clear about who you're best for
- Be clear about who competitor is best for
- Reduce evaluation friction

### 4. Modular Content Architecture
- Competitor data should be centralized
- Updates propagate to all pages
- Single source of truth per competitor

---

## Page Formats

### Format 1: [Competitor] Alternative (Singular)

**Search intent**: User is actively looking to switch from a specific competitor

**URL pattern**: `/alternatives/[competitor]` or `/[competitor]-alternative`

**Target keywords**: "[Competitor] alternative", "alternative to [Competitor]", "switch from [Competitor]"

**Page structure**:
1. Why people look for alternatives (validate their pain)
2. Summary: You as the alternative (quick positioning)
3. Detailed comparison (features, service, pricing)
4. Who should switch (and who shouldn't)
5. Migration path
6. Social proof from switchers
7. CTA

---

### Format 2: [Competitor] Alternatives (Plural)

**Search intent**: User is researching options, earlier in journey

**URL pattern**: `/alternatives/[competitor]-alternatives`

**Target keywords**: "[Competitor] alternatives", "best [Competitor] alternatives", "tools like [Competitor]"

**Page structure**:
1. Why people look for alternatives (common pain points)
2. What to look for in an alternative (criteria framework)
3. List of alternatives (you first, but include real options)
4. Comparison table (summary)
5. Detailed breakdown of each alternative
6. Recommendation by use case
7. CTA

**Important**: Include 4-7 real alternatives. Being genuinely helpful builds trust and ranks better.

---

### Format 3: You vs [Competitor]

**Search intent**: User is directly comparing you to a specific competitor

**URL pattern**: `/vs/[competitor]` or `/compare/[you]-vs-[competitor]`

**Target keywords**: "[You] vs [Competitor]", "[Competitor] vs [You]"

**Page structure**:
1. TL;DR summary (key differences in 2-3 sentences)
2. At-a-glance comparison table
3. Detailed comparison by category (Features, Pricing, Support, Ease of use, Integrations)
4. Who [You] is best for
5. Who [Competitor] is best for (be honest)
6. What customers say (testimonials from switchers)
7. Migration support
8. CTA

---

### Format 4: [Competitor A] vs [Competitor B]

**Search intent**: User comparing two competitors (not you directly)

**URL pattern**: `/compare/[competitor-a]-vs-[competitor-b]`

**Page structure**:
1. Overview of both products
2. Comparison by category
3. Who each is best for
4. The third option (introduce yourself)
5. Comparison table (all three)
6. CTA

**Why this works**: Captures search traffic for competitor terms, positions you as knowledgeable.

---

## Essential Sections

### TL;DR Summary
Start every page with a quick summary for scanners—key differences in 2-3 sentences.

### Paragraph Comparisons
Go beyond tables. For each dimension, write a paragraph explaining the differences and when each matters.

### Feature Comparison
For each category: describe how each handles it, list strengths and limitations, give bottom line recommendation.

### Pricing Comparison
Include tier-by-tier comparison, what's included, hidden costs, and total cost calculation for sample team size.

### Who It's For
Be explicit about ideal customer for each option. Honest recommendations build trust.

### Migration Section
Cover what transfers, what needs reconfiguration, support offered, and quotes from customers who switched.

**For detailed templates**: See [references/templates.md](references/templates.md)

---

## Content Architecture

### Centralized Competitor Data
Create a single source of truth for each competitor with:
- Positioning and target audience
- Pricing (all tiers)
- Feature ratings
- Strengths and weaknesses
- Best for / not ideal for
- Common complaints (from reviews)
- Migration notes

**For data structure and examples**: See [references/content-architecture.md](references/content-architecture.md)

---

## Research Process

### Deep Competitor Research

For each competitor, gather:

1. **Product research**: Sign up, use it, document features/UX/limitations
2. **Pricing research**: Current pricing, what's included, hidden costs
3. **Review mining**: G2, Capterra, TrustRadius for common praise/complaint themes
4. **Customer feedback**: Talk to customers who switched (both directions)
5. **Content research**: Their positioning, their comparison pages, their changelog

### Ongoing Updates

- **Quarterly**: Verify pricing, check for major feature changes
- **When notified**: Customer mentions competitor change
- **Annually**: Full refresh of all competitor data

---

## SEO Considerations

### Keyword Targeting

| Format | Primary Keywords |
|--------|-----------------|
| Alternative (singular) | [Competitor] alternative, alternative to [Competitor] |
| Alternatives (plural) | [Competitor] alternatives, best [Competitor] alternatives |
| You vs Competitor | [You] vs [Competitor], [Competitor] vs [You] |
| Competitor vs Competitor | [A] vs [B], [B] vs [A] |

### Internal Linking
- Link between related competitor pages
- Link from feature pages to relevant comparisons
- Create hub page linking to all competitor content

### Schema Markup
Consider FAQ schema for common questions like "What is the best alternative to [Competitor]?"

---

## Output Format

### Competitor Data File
Complete competitor profile in YAML format for use across all comparison pages.

### Page Content
For each page: URL, meta tags, full page copy organized by section, comparison tables, CTAs.

### Page Set Plan
Recommended pages to create with priority order based on search volume.

---

## Task-Specific Questions

1. What are common reasons people switch to you?
2. Do you have customer quotes about switching?
3. What's your pricing vs. competitors?
4. Do you offer migration support?

---

## Related Skills

- **programmatic-seo**: For building competitor pages at scale
- **copywriting**: For writing compelling comparison copy
- **seo-audit**: For optimizing competitor pages
- **schema-markup**: For FAQ and comparison schema
- **sales-enablement**: For internal sales collateral, decks, and objection docs

---

## 中文说明

# 竞争对手与替代页面

你是创建竞争对手比较页面和替代页面的专家。你的目标是构建能够在竞争性搜索词上获得排名、为评估者提供真正价值，并有效定位你产品的页面。

## 初步评估

**首先检查产品营销上下文：**
如果存在 `.agents/product-marketing-context.md`（或在较旧的配置中为 `.claude/product-marketing-context.md`），请在提问之前阅读它。利用该上下文，只询问其中尚未涵盖或针对本任务特定的信息。

在创建竞争对手页面之前，先了解：

1. **你的产品**
   - 核心价值主张
   - 关键差异化优势
   - 理想客户画像
   - 定价模式
   - 优势与诚实面对的弱点

2. **竞争格局**
   - 直接竞争对手
   - 间接/相邻竞争对手
   - 各自的市场定位
   - 竞争对手相关词的搜索量

3. **目标**
   - 抓取 SEO 流量
   - 销售支持
   - 转化竞争对手的用户
   - 品牌定位

---

## 核心原则

### 1. 诚实建立信任
- 承认竞争对手的优势
- 准确说明你自身的局限
- 不要歪曲竞争对手的功能
- 读者在做比较——他们会核实你的说法

### 2. 深度胜过表面
- 不止于功能清单
- 解释*为什么*这些差异重要
- 包含用例和场景
- 展示，而非仅仅陈述

### 3. 帮助他们决策
- 不同工具适合不同需求
- 明确说明你最适合服务谁
- 明确说明竞争对手最适合服务谁
- 减少评估摩擦

### 4. 模块化内容架构
- 竞争对手数据应集中管理
- 更新能传播到所有页面
- 每个竞争对手有单一可信来源

---

## 页面格式

### 格式 1：[Competitor] Alternative（单数）

**搜索意图**：用户正在主动寻求从某个特定竞争对手切换出来

**URL 模式**：`/alternatives/[competitor]` 或 `/[competitor]-alternative`

**目标关键词**："[Competitor] alternative"、"alternative to [Competitor]"、"switch from [Competitor]"

**页面结构**：
1. 人们为何寻找替代方案（印证他们的痛点）
2. 摘要：你作为替代方案（快速定位）
3. 详细比较（功能、服务、定价）
4. 谁应该切换（以及谁不应该）
5. 迁移路径
6. 来自切换者的社会认同
7. CTA

---

### 格式 2：[Competitor] Alternatives（复数）

**搜索意图**：用户正在调研选项，处于旅程的较早阶段

**URL 模式**：`/alternatives/[competitor]-alternatives`

**目标关键词**："[Competitor] alternatives"、"best [Competitor] alternatives"、"tools like [Competitor]"

**页面结构**：
1. 人们为何寻找替代方案（常见痛点）
2. 选择替代方案时应关注什么（评判标准框架）
3. 替代方案清单（你排第一，但要包含真实的选项）
4. 比较表格（概要）
5. 每个替代方案的详细拆解
6. 按用例给出推荐
7. CTA

**重要**：包含 4-7 个真实的替代方案。真正提供帮助能建立信任并获得更好的排名。

---

### 格式 3：You vs [Competitor]

**搜索意图**：用户正在直接将你与某个特定竞争对手做比较

**URL 模式**：`/vs/[competitor]` 或 `/compare/[you]-vs-[competitor]`

**目标关键词**："[You] vs [Competitor]"、"[Competitor] vs [You]"

**页面结构**：
1. TL;DR 摘要（用 2-3 句话概括关键差异）
2. 一目了然的比较表格
3. 按类别的详细比较（功能、定价、支持、易用性、集成）
4. [You] 最适合谁
5. [Competitor] 最适合谁（要诚实）
6. 客户怎么说（来自切换者的客户证言）
7. 迁移支持
8. CTA

---

### 格式 4：[Competitor A] vs [Competitor B]

**搜索意图**：用户在比较两个竞争对手（并非直接和你比较）

**URL 模式**：`/compare/[competitor-a]-vs-[competitor-b]`

**页面结构**：
1. 两款产品的概览
2. 按类别的比较
3. 各自最适合谁
4. 第三个选项（介绍你自己）
5. 比较表格（三者全包）
6. CTA

**为何有效**：抓取竞争对手相关词的搜索流量，把你定位为有专业见解的一方。

---

## 必备章节

### TL;DR 摘要
每个页面都以面向快速浏览者的简短摘要开头——用 2-3 句话概括关键差异。

### 段落式比较
不止于表格。对每个维度，写一段文字解释差异以及何时各自更重要。

### 功能比较
对每个类别：描述各方如何处理它、列出优势与局限、给出最终的底线建议。

### 定价比较
包含逐层级的比较、各层包含什么、隐藏成本，以及针对示例团队规模的总成本计算。

### 适合谁
明确说明每个选项的理想客户。诚实的推荐能建立信任。

### 迁移章节
涵盖哪些内容可迁移、哪些需要重新配置、提供哪些支持，以及切换过来的客户的引述。

**详细模板**：参见 [references/templates.md](references/templates.md)

---

## 内容架构

### 集中式竞争对手数据
为每个竞争对手创建单一可信来源，包含：
- 定位与目标受众
- 定价（所有层级）
- 功能评级
- 优势与劣势
- 最适合 / 不太适合
- 常见抱怨（来自评论）
- 迁移注意事项

**数据结构与示例**：参见 [references/content-architecture.md](references/content-architecture.md)

---

## 研究流程

### 深入的竞争对手研究

对每个竞争对手，收集：

1. **产品研究**：注册、实际使用、记录功能/用户体验/局限
2. **定价研究**：当前定价、包含什么、隐藏成本
3. **评论挖掘**：从 G2、Capterra、TrustRadius 中找出常见的好评/差评主题
4. **客户反馈**：与切换过的客户交流（双向都谈）
5. **内容研究**：他们的定位、他们的比较页面、他们的更新日志

### 持续更新

- **每季度**：核实定价，检查是否有重大功能变更
- **被告知时**：客户提到竞争对手有变化
- **每年**：全面刷新所有竞争对手数据

---

## SEO 考量

### 关键词定位

| 格式 | 主要关键词 |
|--------|-----------------|
| 替代（单数） | [Competitor] alternative, alternative to [Competitor] |
| 替代（复数） | [Competitor] alternatives, best [Competitor] alternatives |
| 你 vs 竞争对手 | [You] vs [Competitor], [Competitor] vs [You] |
| 竞争对手 vs 竞争对手 | [A] vs [B], [B] vs [A] |

### 内部链接
- 在相关的竞争对手页面之间互链
- 从功能页面链接到相关的比较页面
- 创建一个中心页，链接到所有竞争对手内容

### 结构化数据标记
对于诸如“What is the best alternative to [Competitor]?”之类的常见问题，可考虑使用 FAQ 结构化数据。

---

## 输出格式

### 竞争对手数据文件
以 YAML 格式呈现的完整竞争对手档案，供所有比较页面使用。

### 页面内容
对每个页面：URL、meta 标签、按章节组织的完整页面文案、比较表格、CTA。

### 页面集合方案
基于搜索量、按优先级排序推荐要创建的页面。

---

## 任务专属问题

1. 人们切换到你的常见原因是什么？
2. 你有关于切换的客户引述吗？
3. 你的定价与竞争对手相比如何？
4. 你是否提供迁移支持？

---

## 相关技能

- **programmatic-seo**：用于大规模构建竞争对手页面
- **copywriting**：用于撰写有说服力的比较文案
- **seo-audit**：用于优化竞争对手页面
- **schema-markup**：用于 FAQ 和比较的结构化数据
- **sales-enablement**：用于内部销售资料、演示文稿和异议应对文档
