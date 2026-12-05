---
name: serp-analysis
version: "3.0.0"
description: |
  当用户要求“分析搜索结果”、“SERP 分析”、“排名是什么”、“SERP 功能”、“为什么此页面排名”、“此查询的第一页是什么”、“谁对此关键字排名”或“Google 显示什么”时，应使用此技能。分析搜索引擎结果页面 (SERP)，以了解排名因素、SERP 功能、用户意图模式和 AI 概述触发器。对于理解排名所需的内容至关重要。要跟踪一段时间内的排名，请参阅排名跟踪器。有关关键字发现，请参阅关键字研究。
description_en: >-
  Use this skill when the user asks to "analyze search results," "SERP analysis," "what are the rankings," "SERP features," "why does this page rank," "what's on the first page for this query," "who ranks for this keyword," or "what does Google show." Analyze search engine results pages (SERPs) to understand ranking factors, SERP features, user intent patterns, and AI Overview triggers. Essential for understanding what content is needed to rank. To track rankings over time, see rank-tracker. For keyword discovery, see keyword-research.
description_ar: >-
  يجب استخدام هذه المهارة عندما يطلب المستخدم "تحليل نتائج البحث" أو "تحليل SERP" أو "ما هو الترتيب" أو "ميزات SERP" أو "لماذا تترتب هذه الصفحة" أو "ما هي الصفحة الأولى لهذا الاستعلام" أو "من يترتب لهذه الكلمة المفتاحية" أو "ماذا يعرض Google". تحليل صفحات نتائج محركات البحث (SERP) لفهم عوامل الترتيب وميزات SERP وأنماط نية المستخدم ومحفزات النظرة العامة بالذكاء الاصطناعي. أمر بالغ الأهمية لفهم المحتوى المطلوب للترتيب. لتتبع الترتيب بمرور الوقت، راجع متتبع الترتيب. لاكتشاف الكلمات المفتاحية، راجع بحث الكلمات المفتاحية.
description_ms: >-
  Apabila pengguna meminta "analisis hasil carian", "analisis SERP", "apakah kedudukan", "ciri SERP", "mengapa halaman ini menduduki tempat", "apakah halaman pertama untuk pertanyaan ini", "siapa menduduki tempat untuk kata kunci ini" atau "apa yang dipaparkan Google", gunakan Kemahiran ini. Analisis halaman hasil carian Enjin (SERP) untuk memahami faktor kedudukan, ciri SERP, corak niat pengguna dan pencetus gambaran keseluruhan AI. Penting untuk memahami kandungan yang diperlukan untuk kedudukan. Untuk menjejak kedudukan dari semasa ke semasa, rujuk penjejak kedudukan. Untuk penemuan kata kunci, rujuk penyelidikan kata kunci.
description_vi: >-
  Khi người dùng yêu cầu "phân tích kết quả tìm kiếm", "phân tích SERP", "thứ hạng là gì", "tính năng SERP", "tại sao trang này xếp hạng", "trang đầu tiên cho truy vấn này là gì", "ai xếp hạng cho từ khóa này" hoặc "Google hiển thị gì", hãy sử dụng Kỹ năng này. Phân tích trang kết quả tìm kiếm Công cụ (SERP) để hiểu các yếu tố xếp hạng, tính năng SERP, mẫu ý định người dùng và yếu tố kích hoạt AI Overview. Rất quan trọng để hiểu nội dung cần thiết cho xếp hạng. Để theo dõi thứ hạng theo thời gian, hãy xem trình theo dõi thứ hạng. Để khám phá từ khóa, hãy xem nghiên cứu từ khóa.
license: Apache-2.0
compatibility: "Claude Code ≥1.0, skills.sh marketplace, ClawHub marketplace, Vercel Labs skills ecosystem. No system packages required. Optional: MCP network access for SEO tool integrations."
allowed-tools: WebFetch
metadata:
  openclaw:
    requires:
      env: []
      bins: []
    primaryEnv: AHREFS_API_KEY
  author: aaron-he-zhu
  version: "3.0.0"
  geo-relevance: "high"
  tags:
    - seo
    - geo
    - serp
    - search results
    - ranking factors
    - serp features
    - ai overviews
    - featured snippets
    - search intent
    - serp-features
    - featured-snippet
    - google-ai-overview
    - ai-overview
    - people-also-ask
    - knowledge-panel
    - serp-composition
    - position-zero
    - serp-intent
  triggers:
    - "analyze search results"
    - "SERP analysis"
    - "what ranks for"
    - "SERP features"
    - "why does this page rank"
    - "featured snippets"
    - "AI overviews"
    - "what's on page one for this query"
    - "who ranks for this keyword"
    - "what does Google show for"
---

# SERP Analysis


> **[SEO & GEO Skills Library](https://skills.sh/aaron-he-zhu/seo-geo-claude-skills)** · 20 skills for SEO + GEO · Install all: `npx skills add aaron-he-zhu/seo-geo-claude-skills`

<details>
<summary>Browse all 20 skills</summary>

**Research** · [keyword-research](../keyword-research/) · [competitor-analysis](../competitor-analysis/) · **serp-analysis** · [content-gap-analysis](../content-gap-analysis/)

**Build** · [seo-content-writer](../../build/seo-content-writer/) · [geo-content-optimizer](../../build/geo-content-optimizer/) · [meta-tags-optimizer](../../build/meta-tags-optimizer/) · [schema-markup-generator](../../build/schema-markup-generator/)

**Optimize** · [on-page-seo-auditor](../../optimize/on-page-seo-auditor/) · [technical-seo-checker](../../optimize/technical-seo-checker/) · [internal-linking-optimizer](../../optimize/internal-linking-optimizer/) · [content-refresher](../../optimize/content-refresher/)

**Monitor** · [rank-tracker](../../monitor/rank-tracker/) · [backlink-analyzer](../../monitor/backlink-analyzer/) · [performance-reporter](../../monitor/performance-reporter/) · [alert-manager](../../monitor/alert-manager/)

**Cross-cutting** · [content-quality-auditor](../../cross-cutting/content-quality-auditor/) · [domain-authority-auditor](../../cross-cutting/domain-authority-auditor/) · [entity-optimizer](../../cross-cutting/entity-optimizer/) · [memory-management](../../cross-cutting/memory-management/)

</details>

This skill analyzes Search Engine Results Pages to reveal what's working for ranking content, which SERP features appear, and what triggers AI-generated answers. Understand the battlefield before creating content.

## When to Use This Skill

- Before creating content for a target keyword
- Understanding why certain pages rank #1
- Identifying SERP feature opportunities (featured snippets, PAA)
- Analyzing AI Overview/SGE patterns
- Evaluating keyword difficulty more accurately
- Planning content format based on what ranks
- Identifying ranking factors for specific queries

## What This Skill Does

1. **SERP Composition Analysis**: Maps what appears on the results page
2. **Ranking Factor Identification**: Reveals why top results rank
3. **SERP Feature Mapping**: Identifies featured snippets, PAA, knowledge panels
4. **AI Overview Analysis**: Examines when and how AI answers appear
5. **Intent Signal Detection**: Confirms user intent from SERP composition
6. **Content Format Recommendations**: Suggests optimal format based on SERP
7. **Difficulty Assessment**: Evaluates realistic ranking potential

## How to Use

### Basic SERP Analysis

```
Analyze the SERP for [keyword]
```

```
What does it take to rank for [keyword]?
```

### Feature-Specific Analysis

```
Analyze featured snippet opportunities for [keyword list]
```

```
Which of these keywords trigger AI Overviews? [keyword list]
```

### Competitive SERP Analysis

```
Why does [URL] rank #1 for [keyword]?
```

## Data Sources

> See [CONNECTORS.md](../../CONNECTORS.md) for tool category placeholders.

**With ~~SEO tool + ~~search console + ~~AI monitor connected:**
Automatically fetch SERP snapshots for target keywords, extract ranking page metrics (domain authority, backlinks, content length), pull SERP feature data, and check AI Overview presence using ~~AI monitor. Historical SERP change data and mobile vs. desktop variations can be retrieved automatically.

**With manual data only:**
Ask the user to provide:
1. Target keyword(s) to analyze
2. SERP screenshots or detailed descriptions of search results
3. URLs of top 10 ranking pages
4. Search location and device type (mobile/desktop)
5. Any observations about SERP features (featured snippets, PAA, AI Overviews)

Proceed with the full analysis using provided data. Note in the output which metrics are from automated collection vs. user-provided data.

## Instructions

When a user requests SERP analysis:

1. **Understand the Query**

   Clarify if needed:
   - Target keyword(s) to analyze
   - Search location/language
   - Device type (mobile/desktop)
   - Specific questions about the SERP

2. **Map SERP Composition**

   Document all elements appearing on the results page: AI Overview, ads, featured snippet, organic results, PAA, knowledge panel, image pack, video results, local pack, shopping results, news results, sitelinks, and related searches.

3. **Analyze Top Ranking Pages**

   For each of the top 10 results, document: URL, domain, domain authority, content type, word count, publish/update dates, on-page factors (title, meta description, H1, URL structure), content structure (headings, media, tables, FAQ), estimated metrics (backlinks, referring domains), and why it ranks.

4. **Identify Ranking Patterns**

   Analyze common characteristics across top 5 results: word count, domain authority, backlinks, content freshness, HTTPS, mobile optimization. Document content format distribution, domain type distribution, and key success factors.

5. **Analyze SERP Features**

   For each present SERP feature: analyze the current holder, content format, and strategy to win. Cover Featured Snippet (type, content, winning strategy), PAA (questions, current answers, optimization approach), and AI Overview (sources cited, content patterns, citation strategy).

6. **Determine Search Intent**

   Confirm primary intent from SERP composition. Document evidence, intent breakdown percentages, and content format implications (format, tone, CTA).

7. **Calculate True Difficulty**

   Score overall difficulty (1-100) based on: top 10 domain authority, page authority, backlinks required, content quality bar, and SERP stability. Provide realistic assessments for new, growing, and established sites, plus easier alternatives.

8. **Generate Recommendations**

   Produce a summary with: Key Findings, Content Requirements to Rank (minimum requirements + differentiators), SERP Feature Strategy, Recommended Content Outline, and Next Steps.

   > **Reference**: See [references/analysis-templates.md](./references/analysis-templates.md) for detailed templates for each step.

## Validation Checkpoints

### Input Validation
- [ ] Target keyword(s) clearly specified
- [ ] Search location and device type confirmed
- [ ] SERP data is current (date confirmed)
- [ ] Top 10 ranking URLs identified or provided

### Output Validation
- [ ] Every recommendation cites specific data points (not generic advice)
- [ ] SERP composition mapped with all features documented
- [ ] Ranking factors identified from actual top 10 analysis (not assumptions)
- [ ] Content requirements based on observed patterns in current SERP
- [ ] Source of each data point clearly stated (~~SEO tool data, ~~AI monitor data, user-provided, or manual observation)

## Example

> **Reference**: See [references/example-report.md](./references/example-report.md) for a complete example analyzing the SERP for "how to start a podcast".

## Advanced Analysis

### Multi-Keyword SERP Comparison

```
Compare SERPs for [keyword 1], [keyword 2], [keyword 3]
```

### Historical SERP Changes

```
How has the SERP for [keyword] changed over time?
```

### Local SERP Variations

```
Compare SERP for [keyword] in [location 1] vs [location 2]
```

### Mobile vs Desktop SERP

```
Analyze mobile vs desktop SERP differences for [keyword]
```

## Tips for Success

1. **Always check SERP before writing** - Don't assume, verify
2. **Match content format to SERP** - If lists rank, write lists
3. **Identify SERP feature opportunities** - Lower competition than #1
4. **Note SERP volatility** - Stable SERPs are harder to break into
5. **Study the outliers** - Why does a weaker site rank? Opportunity!
6. **Consider AI Overview optimization** - Growing importance


## Reference Materials

- [Analysis Templates](./references/analysis-templates.md) — Detailed templates for each analysis step (SERP composition, top results, ranking patterns, features, intent, difficulty, recommendations)
- [SERP Feature Taxonomy](./references/serp-feature-taxonomy.md) — Complete taxonomy of SERP features with trigger conditions, AI overview framework, intent signals, and volatility assessment
- [Example Report](./references/example-report.md) — Complete example analyzing the SERP for "how to start a podcast"

## Related Skills

- [keyword-research](../keyword-research/) — Find keywords to analyze
- [competitor-analysis](../competitor-analysis/) — Deep dive on ranking competitors
- [on-page-seo-auditor](../../optimize/on-page-seo-auditor/) — Optimize based on findings
- [geo-content-optimizer](../../build/geo-content-optimizer/) — Optimize for AI citations
- [meta-tags-optimizer](../../build/meta-tags-optimizer/) — Optimize SERP appearance with meta tags
- [rank-tracker](../../monitor/rank-tracker/) — Track keyword position changes in SERPs
- [performance-reporter](../../monitor/performance-reporter/) — Track SERP visibility metrics over time

---

## 中文说明

# SERP 分析


> **[SEO & GEO 技能库](https://skills.sh/aaron-he-zhu/seo-geo-claude-skills)** · 20 个用于 SEO + GEO 的技能 · 全部安装：`npx skills add aaron-he-zhu/seo-geo-claude-skills`

<details>
<summary>浏览全部 20 个技能</summary>

**研究** · [keyword-research](../keyword-research/) · [competitor-analysis](../competitor-analysis/) · **serp-analysis** · [content-gap-analysis](../content-gap-analysis/)

**构建** · [seo-content-writer](../../build/seo-content-writer/) · [geo-content-optimizer](../../build/geo-content-optimizer/) · [meta-tags-optimizer](../../build/meta-tags-optimizer/) · [schema-markup-generator](../../build/schema-markup-generator/)

**优化** · [on-page-seo-auditor](../../optimize/on-page-seo-auditor/) · [technical-seo-checker](../../optimize/technical-seo-checker/) · [internal-linking-optimizer](../../optimize/internal-linking-optimizer/) · [content-refresher](../../optimize/content-refresher/)

**监控** · [rank-tracker](../../monitor/rank-tracker/) · [backlink-analyzer](../../monitor/backlink-analyzer/) · [performance-reporter](../../monitor/performance-reporter/) · [alert-manager](../../monitor/alert-manager/)

**横向能力** · [content-quality-auditor](../../cross-cutting/content-quality-auditor/) · [domain-authority-auditor](../../cross-cutting/domain-authority-auditor/) · [entity-optimizer](../../cross-cutting/entity-optimizer/) · [memory-management](../../cross-cutting/memory-management/)

</details>

此技能分析搜索引擎结果页面（SERP），揭示哪些内容在排名中表现良好、出现了哪些 SERP 功能，以及什么会触发 AI 生成的回答。在创建内容之前先了解战场。

## 何时使用此技能

- 在为目标关键字创建内容之前
- 理解为什么某些页面排名第一
- 识别 SERP 功能机会（精选摘要、PAA）
- 分析 AI 概述 / SGE 模式
- 更准确地评估关键字难度
- 根据排名内容规划内容格式
- 识别特定查询的排名因素

## 此技能的功能

1. **SERP 构成分析**：映射结果页面上出现的内容
2. **排名因素识别**：揭示头部结果为何排名靠前
3. **SERP 功能映射**：识别精选摘要、PAA、知识面板
4. **AI 概述分析**：检查 AI 回答何时以及如何出现
5. **意图信号检测**：从 SERP 构成确认用户意图
6. **内容格式建议**：根据 SERP 推荐最佳格式
7. **难度评估**：评估实际排名潜力

## 如何使用

### 基础 SERP 分析

```
Analyze the SERP for [keyword]
```

```
What does it take to rank for [keyword]?
```

### 特定功能分析

```
Analyze featured snippet opportunities for [keyword list]
```

```
Which of these keywords trigger AI Overviews? [keyword list]
```

### 竞争性 SERP 分析

```
Why does [URL] rank #1 for [keyword]?
```

## 数据来源

> 关于工具类别占位符，请参阅 [CONNECTORS.md](../../CONNECTORS.md)。

**当连接了 ~~SEO 工具 + ~~搜索控制台 + ~~AI 监控时：**
自动获取目标关键字的 SERP 快照，提取排名页面指标（域名权威度、反向链接、内容长度），拉取 SERP 功能数据，并使用 ~~AI 监控检查 AI 概述的存在情况。历史 SERP 变化数据以及移动端与桌面端的差异可自动检索。

**仅使用手动数据时：**
请用户提供：
1. 要分析的目标关键字
2. SERP 截图或搜索结果的详细描述
3. 排名前 10 页面的 URL
4. 搜索位置和设备类型（移动端/桌面端）
5. 关于 SERP 功能的任何观察（精选摘要、PAA、AI 概述）

使用所提供的数据进行完整分析。在输出中注明哪些指标来自自动收集，哪些来自用户提供。

## 操作说明

当用户请求 SERP 分析时：

1. **理解查询**

   如有需要，请澄清：
   - 要分析的目标关键字
   - 搜索位置/语言
   - 设备类型（移动端/桌面端）
   - 关于该 SERP 的具体问题

2. **映射 SERP 构成**

   记录结果页面上出现的所有元素：AI 概述、广告、精选摘要、自然结果、PAA、知识面板、图片包、视频结果、本地包、购物结果、新闻结果、站内链接和相关搜索。

3. **分析头部排名页面**

   对前 10 个结果中的每一个，记录：URL、域名、域名权威度、内容类型、字数、发布/更新日期、页面内因素（标题、元描述、H1、URL 结构）、内容结构（标题、媒体、表格、FAQ）、估算指标（反向链接、引用域名）以及其排名的原因。

4. **识别排名模式**

   分析前 5 个结果的共同特征：字数、域名权威度、反向链接、内容新鲜度、HTTPS、移动端优化。记录内容格式分布、域名类型分布和关键成功因素。

5. **分析 SERP 功能**

   对每个出现的 SERP 功能：分析当前持有者、内容格式和获胜策略。涵盖精选摘要（类型、内容、获胜策略）、PAA（问题、当前回答、优化方法）和 AI 概述（引用的来源、内容模式、引用策略）。

6. **确定搜索意图**

   从 SERP 构成确认主要意图。记录证据、意图细分百分比以及内容格式含义（格式、语气、CTA）。

7. **计算真实难度**

   根据以下因素为整体难度评分（1-100）：前 10 名域名权威度、页面权威度、所需反向链接、内容质量门槛和 SERP 稳定性。为新站点、成长型站点和成熟站点提供现实评估，并给出更容易的替代方案。

8. **生成建议**

   产出一份摘要，包含：关键发现、排名所需的内容要求（最低要求 + 差异化点）、SERP 功能策略、推荐内容大纲和后续步骤。

   > **参考**：详见 [references/analysis-templates.md](./references/analysis-templates.md)，了解每个步骤的详细模板。

## 验证检查点

### 输入验证
- [ ] 明确指定了目标关键字
- [ ] 确认了搜索位置和设备类型
- [ ] SERP 数据为最新（已确认日期）
- [ ] 已识别或提供排名前 10 的 URL

### 输出验证
- [ ] 每条建议都引用具体数据点（而非泛泛之谈）
- [ ] 已映射 SERP 构成，并记录所有功能
- [ ] 排名因素来自对实际前 10 名的分析（而非假设）
- [ ] 内容要求基于当前 SERP 中观察到的模式
- [ ] 清楚说明每个数据点的来源（~~SEO 工具数据、~~AI 监控数据、用户提供或人工观察）

## 示例

> **参考**：详见 [references/example-report.md](./references/example-report.md)，了解分析 "how to start a podcast" 的 SERP 的完整示例。

## 高级分析

### 多关键字 SERP 对比

```
Compare SERPs for [keyword 1], [keyword 2], [keyword 3]
```

### 历史 SERP 变化

```
How has the SERP for [keyword] changed over time?
```

### 本地 SERP 差异

```
Compare SERP for [keyword] in [location 1] vs [location 2]
```

### 移动端与桌面端 SERP

```
Analyze mobile vs desktop SERP differences for [keyword]
```

## 成功技巧

1. **写作前务必查看 SERP** —— 不要假设，要核实
2. **使内容格式匹配 SERP** —— 如果列表排名靠前，就写列表
3. **识别 SERP 功能机会** —— 比争夺第一名竞争更小
4. **关注 SERP 波动性** —— 稳定的 SERP 更难打入
5. **研究异常值** —— 为什么一个较弱的站点能排名？这就是机会！
6. **考虑 AI 概述优化** —— 重要性日益提升


## 参考资料

- [Analysis Templates](./references/analysis-templates.md) —— 每个分析步骤的详细模板（SERP 构成、头部结果、排名模式、功能、意图、难度、建议）
- [SERP Feature Taxonomy](./references/serp-feature-taxonomy.md) —— SERP 功能的完整分类，含触发条件、AI 概述框架、意图信号和波动性评估
- [Example Report](./references/example-report.md) —— 分析 "how to start a podcast" 的 SERP 的完整示例

## 相关技能

- [keyword-research](../keyword-research/) —— 查找要分析的关键字
- [competitor-analysis](../competitor-analysis/) —— 深入分析排名竞争对手
- [on-page-seo-auditor](../../optimize/on-page-seo-auditor/) —— 根据发现进行优化
- [geo-content-optimizer](../../build/geo-content-optimizer/) —— 针对 AI 引用进行优化
- [meta-tags-optimizer](../../build/meta-tags-optimizer/) —— 用元标签优化 SERP 呈现
- [rank-tracker](../../monitor/rank-tracker/) —— 跟踪 SERP 中的关键字位置变化
- [performance-reporter](../../monitor/performance-reporter/) —— 跟踪一段时间内的 SERP 可见度指标

