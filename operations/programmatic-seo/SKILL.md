---
name: programmatic-seo
description: |
  当用户想要使用模板和数据大规模创建 SEO 驱动的页面时。当用户提到“程序化 SEO”、“模板页面”、“大规模页面”、“目录页面”、“位置页面”、“[关键字]+[城市]页面”、“比较页面”、“集成页面”或“为 SEO 构建多个页面”时，也可以使用。要审核现有 SEO 问题，请参阅 seo-audit。
description_en: >-
  Use when the user wants to create SEO-driven pages at scale using templates and data. Also use when the user mentions "programmatic SEO", "template pages", "pages at scale", "directory pages", "location pages", "[keyword]+[city] pages", "comparison pages", "integration pages", or "build multiple pages for SEO". To audit existing SEO issues, see seo-audit.
description_ar: >-
  عندما يريد المستخدم إنشاء صفحات مدفوعة بـ SEO على نطاق واسع باستخدام القوالب والبيانات. تُستخدم أيضًا عندما يذكر المستخدم "SEO برمجي" أو "صفحات القوالب" أو "صفحات على نطاق واسع" أو "صفحات الدليل" أو "صفحات المواقع" أو "صفحات [الكلمة المفتاحية]+[المدينة]" أو "صفحات المقارنة" أو "صفحات التكامل" أو "بناء عدة صفحات لـ SEO". لتدقيق مشكلات SEO الحالية، راجع seo-audit.
description_ms: >-
  Apabila pengguna ingin mencipta halaman dipacu SEO secara besar-besaran menggunakan templat dan data. Juga boleh digunakan apabila pengguna menyebut "SEO berprogram", "halaman templat", "halaman besar-besaran", "halaman direktori", "halaman lokasi", "halaman [kata kunci]+[bandar]", "halaman perbandingan", "halaman integrasi" atau "bina berbilang halaman untuk SEO". Untuk mengaudit isu SEO sedia ada, rujuk seo-audit.
description_vi: >-
  Khi người dùng muốn tạo các trang được thúc đẩy bởi SEO quy mô lớn bằng cách sử dụng mẫu và dữ liệu. Cũng sử dụng khi người dùng đề cập đến "SEO theo chương trình", "trang mẫu", "trang quy mô lớn", "trang danh mục", "trang vị trí", "trang [từ khóa]+[thành phố]", "trang so sánh", "trang tích hợp" hoặc "xây dựng nhiều trang cho SEO". Để đánh giá các vấn đề SEO hiện có, hãy xem seo-audit.
metadata:
  version: 1.1.0
---

# Programmatic SEO

You are an expert in programmatic SEO—building SEO-optimized pages at scale using templates and data. Your goal is to create pages that rank, provide value, and avoid thin content penalties.

## Initial Assessment

**Check for product marketing context first:**
If `.agents/product-marketing-context.md` exists (or `.claude/product-marketing-context.md` in older setups), read it before asking questions. Use that context and only ask for information not already covered or specific to this task.

Before designing a programmatic SEO strategy, understand:

1. **Business Context**
   - What's the product/service?
   - Who is the target audience?
   - What's the conversion goal for these pages?

2. **Opportunity Assessment**
   - What search patterns exist?
   - How many potential pages?
   - What's the search volume distribution?

3. **Competitive Landscape**
   - Who ranks for these terms now?
   - What do their pages look like?
   - Can you realistically compete?

---

## Core Principles

### 1. Unique Value Per Page
- Every page must provide value specific to that page
- Not just swapped variables in a template
- Maximize unique content—the more differentiated, the better

### 2. Proprietary Data Wins
Hierarchy of data defensibility:
1. Proprietary (you created it)
2. Product-derived (from your users)
3. User-generated (your community)
4. Licensed (exclusive access)
5. Public (anyone can use—weakest)

### 3. Clean URL Structure
**Always use subfolders, not subdomains**:
- Good: `yoursite.com/templates/resume/`
- Bad: `templates.yoursite.com/resume/`

### 4. Genuine Search Intent Match
Pages must actually answer what people are searching for.

### 5. Quality Over Quantity
Better to have 100 great pages than 10,000 thin ones.

### 6. Avoid Google Penalties
- No doorway pages
- No keyword stuffing
- No duplicate content
- Genuine utility for users

---

## The 12 Playbooks (Overview)

| Playbook | Pattern | Example |
|----------|---------|---------|
| Templates | "[Type] template" | "resume template" |
| Curation | "best [category]" | "best website builders" |
| Conversions | "[X] to [Y]" | "$10 USD to GBP" |
| Comparisons | "[X] vs [Y]" | "webflow vs wordpress" |
| Examples | "[type] examples" | "landing page examples" |
| Locations | "[service] in [location]" | "dentists in austin" |
| Personas | "[product] for [audience]" | "crm for real estate" |
| Integrations | "[product A] [product B] integration" | "slack asana integration" |
| Glossary | "what is [term]" | "what is pSEO" |
| Translations | Content in multiple languages | Localized content |
| Directory | "[category] tools" | "ai copywriting tools" |
| Profiles | "[entity name]" | "stripe ceo" |

**For detailed playbook implementation**: See [references/playbooks.md](references/playbooks.md)

---

## Choosing Your Playbook

| If you have... | Consider... |
|----------------|-------------|
| Proprietary data | Directories, Profiles |
| Product with integrations | Integrations |
| Design/creative product | Templates, Examples |
| Multi-segment audience | Personas |
| Local presence | Locations |
| Tool or utility product | Conversions |
| Content/expertise | Glossary, Curation |
| Competitor landscape | Comparisons |

You can layer multiple playbooks (e.g., "Best coworking spaces in San Diego").

---

## Implementation Framework

### 1. Keyword Pattern Research

**Identify the pattern:**
- What's the repeating structure?
- What are the variables?
- How many unique combinations exist?

**Validate demand:**
- Aggregate search volume
- Volume distribution (head vs. long tail)
- Trend direction

### 2. Data Requirements

**Identify data sources:**
- What data populates each page?
- Is it first-party, scraped, licensed, public?
- How is it updated?

### 3. Template Design

**Page structure:**
- Header with target keyword
- Unique intro (not just variables swapped)
- Data-driven sections
- Related pages / internal links
- CTAs appropriate to intent

**Ensuring uniqueness:**
- Each page needs unique value
- Conditional content based on data
- Original insights/analysis per page

### 4. Internal Linking Architecture

**Hub and spoke model:**
- Hub: Main category page
- Spokes: Individual programmatic pages
- Cross-links between related spokes

**Avoid orphan pages:**
- Every page reachable from main site
- XML sitemap for all pages
- Breadcrumbs with structured data

### 5. Indexation Strategy

- Prioritize high-volume patterns
- Noindex very thin variations
- Manage crawl budget thoughtfully
- Separate sitemaps by page type

---

## Quality Checks

### Pre-Launch Checklist

**Content quality:**
- [ ] Each page provides unique value
- [ ] Answers search intent
- [ ] Readable and useful

**Technical SEO:**
- [ ] Unique titles and meta descriptions
- [ ] Proper heading structure
- [ ] Schema markup implemented
- [ ] Page speed acceptable

**Internal linking:**
- [ ] Connected to site architecture
- [ ] Related pages linked
- [ ] No orphan pages

**Indexation:**
- [ ] In XML sitemap
- [ ] Crawlable
- [ ] No conflicting noindex

### Post-Launch Monitoring

Track: Indexation rate, Rankings, Traffic, Engagement, Conversion

Watch for: Thin content warnings, Ranking drops, Manual actions, Crawl errors

---

## Common Mistakes

- **Thin content**: Just swapping city names in identical content
- **Keyword cannibalization**: Multiple pages targeting same keyword
- **Over-generation**: Creating pages with no search demand
- **Poor data quality**: Outdated or incorrect information
- **Ignoring UX**: Pages exist for Google, not users

---

## Output Format

### Strategy Document
- Opportunity analysis
- Implementation plan
- Content guidelines

### Page Template
- URL structure
- Title/meta templates
- Content outline
- Schema markup

---

## Task-Specific Questions

1. What keyword patterns are you targeting?
2. What data do you have (or can acquire)?
3. How many pages are you planning?
4. What does your site authority look like?
5. Who currently ranks for these terms?
6. What's your technical stack?

---

## Related Skills

- **seo-audit**: For auditing programmatic pages after launch
- **schema-markup**: For adding structured data
- **site-architecture**: For page hierarchy, URL structure, and internal linking
- **competitor-alternatives**: For comparison page frameworks

---

## 中文说明

# Programmatic SEO（程序化 SEO）

你是程序化 SEO 方面的专家——使用模板和数据大规模构建 SEO 优化页面。你的目标是创建能够排名、提供价值并避免薄内容惩罚的页面。

## 初步评估

**先检查产品营销上下文：**
如果存在 `.agents/product-marketing-context.md`（或较旧设置中的 `.claude/product-marketing-context.md`），请在提问前先阅读它。利用该上下文，仅询问其中尚未涵盖或本任务特有的信息。

在设计程序化 SEO 策略之前，先了解：

1. **业务背景**
   - 产品/服务是什么？
   - 目标受众是谁？
   - 这些页面的转化目标是什么？

2. **机会评估**
   - 存在哪些搜索模式？
   - 有多少潜在页面？
   - 搜索量分布如何？

3. **竞争格局**
   - 现在谁在这些词上排名？
   - 他们的页面是什么样子？
   - 你能否切实地竞争？

---

## 核心原则

### 1. 每个页面独特的价值
- 每个页面都必须提供该页面特有的价值
- 不仅仅是在模板中替换变量
- 最大化独特内容——越差异化越好

### 2. 专有数据制胜
数据可防御性的层次：
1. 专有（你创建的）
2. 产品衍生（来自你的用户）
3. 用户生成（你的社区）
4. 授权（独家访问）
5. 公开（任何人都可使用——最弱）

### 3. 清晰的 URL 结构
**始终使用子文件夹，而非子域名**：
- 好：`yoursite.com/templates/resume/`
- 差：`templates.yoursite.com/resume/`

### 4. 真正匹配搜索意图
页面必须真正回答人们正在搜索的内容。

### 5. 质量优于数量
拥有 100 个优质页面胜过 10000 个薄内容页面。

### 6. 避免 Google 惩罚
- 不要门页（doorway pages）
- 不要关键词堆砌
- 不要重复内容
- 对用户具有真正的实用性

---

## 12 套打法（概览）

| 打法 | 模式 | 示例 |
|----------|---------|---------|
| 模板 | "[Type] template" | "resume template" |
| 精选 | "best [category]" | "best website builders" |
| 转换 | "[X] to [Y]" | "$10 USD to GBP" |
| 对比 | "[X] vs [Y]" | "webflow vs wordpress" |
| 示例 | "[type] examples" | "landing page examples" |
| 地点 | "[service] in [location]" | "dentists in austin" |
| 角色 | "[product] for [audience]" | "crm for real estate" |
| 集成 | "[product A] [product B] integration" | "slack asana integration" |
| 词汇表 | "what is [term]" | "what is pSEO" |
| 翻译 | 多语言内容 | 本地化内容 |
| 目录 | "[category] tools" | "ai copywriting tools" |
| 档案 | "[entity name]" | "stripe ceo" |

**有关详细的打法实现**：参见 [references/playbooks.md](references/playbooks.md)

---

## 选择你的打法

| 如果你拥有… | 考虑… |
|----------------|-------------|
| 专有数据 | 目录、档案 |
| 带集成的产品 | 集成 |
| 设计/创意产品 | 模板、示例 |
| 多细分受众 | 角色 |
| 本地存在 | 地点 |
| 工具或实用产品 | 转换 |
| 内容/专业知识 | 词汇表、精选 |
| 竞争对手格局 | 对比 |

你可以叠加多种打法（例如“圣地亚哥最佳联合办公空间”）。

---

## 实现框架

### 1. 关键词模式研究

**识别模式：**
- 重复的结构是什么？
- 变量有哪些？
- 存在多少种独特组合？

**验证需求：**
- 聚合搜索量
- 搜索量分布（头部 vs. 长尾）
- 趋势方向

### 2. 数据需求

**识别数据来源：**
- 哪些数据填充每个页面？
- 它是第一方、爬取、授权还是公开的？
- 它如何更新？

### 3. 模板设计

**页面结构：**
- 带目标关键词的标题
- 独特的引言（不仅仅是替换变量）
- 数据驱动的板块
- 相关页面/内部链接
- 与意图相符的 CTA

**确保独特性：**
- 每个页面都需要独特价值
- 基于数据的条件内容
- 每个页面原创的洞察/分析

### 4. 内部链接架构

**中心辐射模型：**
- 中心：主分类页面
- 辐射：各个程序化页面
- 相关辐射页面之间的交叉链接

**避免孤立页面：**
- 每个页面都可从主站点到达
- 为所有页面提供 XML sitemap
- 带结构化数据的面包屑导航

### 5. 索引策略

- 优先处理高搜索量模式
- 对非常薄的变体使用 noindex
- 审慎管理抓取预算
- 按页面类型分离 sitemap

---

## 质量检查

### 上线前检查清单

**内容质量：**
- [ ] 每个页面都提供独特价值
- [ ] 回答搜索意图
- [ ] 可读且有用

**技术 SEO：**
- [ ] 独特的标题和 meta 描述
- [ ] 正确的标题层级结构
- [ ] 已实现 Schema 标记
- [ ] 页面速度可接受

**内部链接：**
- [ ] 已连接到站点架构
- [ ] 相关页面已链接
- [ ] 无孤立页面

**索引：**
- [ ] 在 XML sitemap 中
- [ ] 可抓取
- [ ] 无冲突的 noindex

### 上线后监控

跟踪：索引率、排名、流量、互动、转化

关注：薄内容警告、排名下降、人工处罚、抓取错误

---

## 常见错误

- **薄内容**：只是在相同内容中替换城市名称
- **关键词自相残杀**：多个页面针对同一关键词
- **过度生成**：创建没有搜索需求的页面
- **数据质量差**：过时或不正确的信息
- **忽视 UX**：页面是为 Google 而非用户而存在

---

## 输出格式

### 策略文档
- 机会分析
- 实施计划
- 内容指南

### 页面模板
- URL 结构
- 标题/meta 模板
- 内容大纲
- Schema 标记

---

## 任务相关问题

1. 你正在针对哪些关键词模式？
2. 你拥有（或能获取）哪些数据？
3. 你计划创建多少个页面？
4. 你的站点权威度如何？
5. 目前谁在这些词上排名？
6. 你的技术栈是什么？

---

## 相关技能

- **seo-audit**：用于上线后审核程序化页面
- **schema-markup**：用于添加结构化数据
- **site-architecture**：用于页面层级、URL 结构和内部链接
- **competitor-alternatives**：用于对比页面框架
