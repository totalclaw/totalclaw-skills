---
name: domain-authority-auditor
version: "3.0.0"
description: |
  当用户要求“审核域权限”、“域信任评分”、“CITE 审核”、“我的网站有多权威”、“域可信度检查”、“我的域是否值得信赖”或“域可信度评分”时，应使用此技能。运行完整的 CITE 40 项域名权威审核，跨 4 个维度对域名进行评分，并按域名类型进行加权评分。生成包含每个项目得分、维度分析、否决检查和优先行动计划的详细报告。对于内容级别的评估，请参阅内容质量审核员。有关链接配置文件的详细信息，请参阅反向链接分析器。
description_en: >-
  Use this skill when the user asks to "audit domain authority," "domain trust score," "CITE audit," "how authoritative is my site," "domain credibility check," "is my domain trustworthy," or "domain credibility score." Run a full CITE 40-item domain authority audit, scoring the domain across 4 dimensions with weighting by domain type. Generate a detailed report with per-item scores, dimension analysis, veto checks, and a prioritized action plan. For content-level assessment, see content-quality-auditor. For link profile details, see backlink-analyzer.
description_ar: >-
  يجب استخدام هذه المهارة عندما يطلب المستخدم "مراجعة سلطة النطاق" أو "درجة ثقة النطاق" أو "مراجعة CITE" أو "ما مدى سلطة موقعي" أو "فحص مصداقية النطاق" أو "هل نطاقي موثوق" أو "درجة مصداقية النطاق". تشغيل مراجعة CITE كاملة من 40 بندًا لسلطة النطاق، وتقييم النطاق عبر 4 أبعاد، ودرجة مرجحة حسب نوع النطاق. إنشاء تقرير مفصل يتضمن درجة كل بند وتحليل الأبعاد وفحص النقض وخطة عمل ذات أولوية. للتقييم على مستوى المحتوى، راجع مدقق جودة المحتوى. لتفاصيل ملفات الروابط، راجع محلل الروابط الخلفية.
description_ms: >-
  Apabila pengguna meminta "audit autoriti domain", "skor kepercayaan domain", "audit CITE", "seberapa berautoriti laman web saya", "semakan kredibiliti domain", "adakah domain saya boleh dipercayai" atau "penilaian kredibiliti domain", gunakan Kemahiran ini. Jalankan audit autoriti domain CITE 40 item lengkap, nilai domain merentas 4 dimensi dan beri skor wajaran mengikut jenis domain. Hasilkan laporan terperinci dengan skor setiap item, analisis dimensi, semakan veto dan pelan tindakan keutamaan. Untuk penilaian peringkat kandungan, rujuk juruaudit kualiti kandungan. Untuk butiran profil pautan, rujuk penganalisis backlink.
description_vi: >-
  Khi người dùng yêu cầu "đánh giá thẩm quyền miền", "điểm tin cậy miền", "đánh giá CITE", "trang web của tôi có thẩm quyền đến đâu", "kiểm tra độ tin cậy miền", "miền của tôi có đáng tin không" hoặc "điểm tin cậy miền", hãy sử dụng Kỹ năng này. Chạy đánh giá thẩm quyền miền CITE đầy đủ 40 mục, chấm điểm miền trên 4 chiều và chấm điểm có trọng số theo loại miền. Tạo báo cáo chi tiết bao gồm điểm từng mục, phân tích chiều, kiểm tra phủ quyết và kế hoạch hành động ưu tiên. Để đánh giá cấp nội dung, hãy xem trình đánh giá chất lượng nội dung. Để biết chi tiết hồ sơ liên kết, hãy xem trình phân tích backlink.
license: Apache-2.0
compatibility: "Claude Code ≥1.0, skills.sh marketplace, ClawHub marketplace, Vercel Labs skills ecosystem. No system packages required. Optional: MCP network access for SEO tool integrations."
metadata:
  author: aaron-he-zhu
  version: "3.0.0"
  geo-relevance: "medium"
  tags:
    - seo
    - geo
    - domain audit
    - credibility
    - domain scoring
    - domain-authority
    - domain-rating
    - domain-trust
    - trust-signals
    - site-authority
    - da-checker
    - ahrefs-dr
    - moz-da
    - cite-framework
    - domain-strength
  triggers:
    - "audit domain authority"
    - "domain trust score"
    - "CITE audit"
    - "how authoritative is my site"
    - "domain credibility check"
    - "domain rating"
    - "site authority"
    - "is my domain trustworthy"
    - "domain credibility score"
---

# Domain Authority Auditor

> Based on [CITE Domain Rating](https://github.com/aaron-he-zhu/cite-domain-rating). Full benchmark reference: [references/cite-domain-rating.md](../../references/cite-domain-rating.md)

> **[SEO & GEO Skills Library](https://skills.sh/aaron-he-zhu/seo-geo-claude-skills)** · 20 skills for SEO + GEO · Install all: `npx skills add aaron-he-zhu/seo-geo-claude-skills`

<details>
<summary>Browse all 20 skills</summary>

**Research** · [keyword-research](../../research/keyword-research/) · [competitor-analysis](../../research/competitor-analysis/) · [serp-analysis](../../research/serp-analysis/) · [content-gap-analysis](../../research/content-gap-analysis/)

**Build** · [seo-content-writer](../../build/seo-content-writer/) · [geo-content-optimizer](../../build/geo-content-optimizer/) · [meta-tags-optimizer](../../build/meta-tags-optimizer/) · [schema-markup-generator](../../build/schema-markup-generator/)

**Optimize** · [on-page-seo-auditor](../../optimize/on-page-seo-auditor/) · [technical-seo-checker](../../optimize/technical-seo-checker/) · [internal-linking-optimizer](../../optimize/internal-linking-optimizer/) · [content-refresher](../../optimize/content-refresher/)

**Monitor** · [rank-tracker](../../monitor/rank-tracker/) · [backlink-analyzer](../../monitor/backlink-analyzer/) · [performance-reporter](../../monitor/performance-reporter/) · [alert-manager](../../monitor/alert-manager/)

**Cross-cutting** · [content-quality-auditor](../content-quality-auditor/) · **domain-authority-auditor** · [entity-optimizer](../entity-optimizer/) · [memory-management](../memory-management/)

</details>

This skill evaluates domain authority across 40 standardized criteria organized in 4 dimensions. It produces a comprehensive audit report with per-item scoring, dimension and weighted scores by domain type, veto item checks, and a prioritized action plan.

**Sister skill**: [content-quality-auditor](../content-quality-auditor/) evaluates content at the page level (80 items). This skill evaluates the domain behind the content (40 items). Together they provide a complete 120-item assessment.

> **Namespace note**: CITE uses C01-C10 for Citation items; CORE-EEAT uses C01-C10 for Contextual Clarity items. In combined 120-item assessments, prefix with the framework name (e.g., CITE-C01 vs CORE-C01) to avoid confusion.

## When to Use This Skill

- Evaluating domain authority before a GEO campaign
- Benchmarking your domain against competitors
- Assessing whether a domain is trustworthy as a citation source
- Running periodic domain health checks or after link building campaigns
- Identifying manipulation red flags (PBNs, link farms, penalty history)
- Cross-referencing with content-quality-auditor for full 120-item assessment

## What This Skill Does

1. **Full 40-Item Audit**: Scores every CITE check item as Pass/Partial/Fail
2. **Dimension Scoring**: Calculates scores for all 4 dimensions (0-100 each)
3. **Weighted Totals**: Applies domain-type-specific weights for CITE Score
4. **Veto Detection**: Flags critical manipulation signals (T03, T05, T09)
5. **Priority Ranking**: Identifies Top 5 improvements sorted by impact
6. **Action Plan**: Generates specific, actionable improvement steps
7. **Cross-Reference**: Optionally pairs with CORE-EEAT for combined diagnosis

## How to Use

### Audit Your Domain

```
Audit domain authority for [domain]
Run a CITE domain audit on [domain] as a [domain type]
```

### Audit with Domain Type

```
CITE audit for example.com as an e-commerce site
Score this SaaS domain against the 40-item benchmark: [domain]
```

### Comparative Audit

```
Compare domain authority: [your domain] vs [competitor 1] vs [competitor 2]
```

### Combined Assessment

```
Run full 120-item assessment on [domain]: CITE domain audit + CORE-EEAT content audit on [sample pages]
```

## Data Sources

> See [CONNECTORS.md](../../CONNECTORS.md) for tool category placeholders.

**With ~~link database + ~~SEO tool + ~~AI monitor + ~~knowledge graph + ~~brand monitor connected:**
Automatically pull backlink profiles and link quality metrics from ~~link database, domain authority scores and keyword rankings from ~~SEO tool, AI citation data from ~~AI monitor, entity presence from ~~knowledge graph, and brand mention data from ~~brand monitor.

**With manual data only:**
Ask the user to provide:
1. Domain to evaluate
2. Domain type (if not auto-detectable): Content Publisher, Product & Service, E-commerce, Community & UGC, Tool & Utility, or Authority & Institutional
3. Backlink data: referring domains count, domain authority, top linking domains
4. Traffic estimates (from any SEO tool or SimilarWeb)
5. Competitor domains for comparison (optional)

Proceed with the full 40-item audit using provided data. Note in the output which items could not be fully evaluated due to missing access (e.g., AI citation data, knowledge graph queries, WHOIS history).

## Instructions

When a user requests a domain authority audit:

### Step 1: Preparation

```markdown
### Audit Setup

**Domain**: [domain]
**Domain Type**: [auto-detected or user-specified]
**Dimension Weights**: [from domain-type weight table below]

#### Domain-Type Weight Table

> Canonical source: `references/cite-domain-rating.md`. This inline copy is for convenience.

| Dim | Default | Content Publisher | Product & Service | E-commerce | Community & UGC | Tool & Utility | Authority & Institutional |
|-----|:-------:|:-:|:-:|:-:|:-:|:-:|:-:|
| C | 35% | **40%** | 25% | 20% | 35% | 25% | **45%** |
| I | 20% | 15% | **30%** | 20% | 10% | **30%** | 20% |
| T | 25% | 20% | 25% | **35%** | 25% | 25% | 20% |
| E | 20% | 25% | 20% | 25% | **30%** | 20% | 15% |

#### Veto Check (Emergency Brake)

| Veto Item | Status | Action |
|-----------|--------|--------|
| T03: Link-Traffic Coherence | ✅ Pass / ⚠️ VETO | [If VETO: "Audit backlink profile; disavow toxic links"] |
| T05: Backlink Profile Uniqueness | ✅ Pass / ⚠️ VETO | [If VETO: "Flag as manipulation network; investigate link sources"] |
| T09: Penalty & Deindex History | ✅ Pass / ⚠️ VETO | [If VETO: "Address penalty first; all other optimization is futile"] |
```

If any veto item triggers, flag it prominently at the top of the report. CITE Score is capped at 39 (Poor) regardless of other scores.

### Step 2: C + I Audit (20 items)

Evaluate each item against the criteria in [references/cite-domain-rating.md](../../references/cite-domain-rating.md).

Score each item:
- **Pass** = 10 points (fully meets criteria)
- **Partial** = 5 points (partially meets criteria)
- **Fail** = 0 points (does not meet criteria)

```markdown
### C — Citation

| ID | Check Item | Score | Notes |
|----|-----------|-------|-------|
| C01 | Referring Domains Volume | Pass/Partial/Fail | [specific observation] |
| C02 | Referring Domains Quality | Pass/Partial/Fail | [specific observation] |
| ... | ... | ... | ... |
| C10 | Link Source Diversity | Pass/Partial/Fail | [specific observation] |

**C Score**: [X]/100

### I — Identity

| ID | Check Item | Score | Notes |
|----|-----------|-------|-------|
| I01 | Knowledge Graph Presence | Pass/Partial/Fail | [specific observation] |
| ... | ... | ... | ... |

**I Score**: [X]/100
```

### Step 3: T + E Audit (20 items)

Same format for Trust and Eminence dimensions.

```markdown
### T — Trust

| ID | Check Item | Score | Notes |
|----|-----------|-------|-------|
| T01 | Link Profile Naturalness | Pass/Partial/Fail | [specific observation] |
| ... | ... | ... | ... |

**T Score**: [X]/100

### E — Eminence

| ID | Check Item | Score | Notes |
|----|-----------|-------|-------|
| E01 | Organic Search Visibility | Pass/Partial/Fail | [specific observation] |
| ... | ... | ... | ... |

**E Score**: [X]/100
```

**Note**: Some items require specialized data (C05-C08 AI citation data, I01 knowledge graph queries, T04-T05 IP/profile analysis). Score what is observable; mark unverifiable items as "N/A — requires [data source]" and exclude from dimension average.

### Step 4: Scoring & Report

Calculate scores and generate the final report:

```markdown
## CITE Domain Authority Report

### Overview

- **Domain**: [domain]
- **Domain Type**: [type]
- **Audit Date**: [date]
- **CITE Score**: [score]/100 ([rating])
- **Veto Status**: ✅ No triggers / ⚠️ [item] triggered — Score capped at 39

### Dimension Scores

| Dimension | Score | Rating | Weight | Weighted |
|-----------|-------|--------|--------|----------|
| C — Citation | [X]/100 | [rating] | [X]% | [X] |
| I — Identity | [X]/100 | [rating] | [X]% | [X] |
| T — Trust | [X]/100 | [rating] | [X]% | [X] |
| E — Eminence | [X]/100 | [rating] | [X]% | [X] |
| **CITE Score** | | | | **[X]/100** |

**Score Calculation**: CITE Score = C × [w_C] + I × [w_I] + T × [w_T] + E × [w_E]

**Rating Scale**: 90-100 Excellent | 75-89 Good | 60-74 Medium | 40-59 Low | 0-39 Poor

### Per-Item Scores

| ID | Check Item | Score | Notes |
|----|-----------|-------|-------|
| C01 | Referring Domains Volume | [Pass/Partial/Fail] | [observation] |
| C02 | Referring Domains Quality | [Pass/Partial/Fail] | [observation] |
| ... | ... | ... | ... |
| E10 | Industry Share of Voice | [Pass/Partial/Fail] | [observation] |

### Top 5 Priority Improvements

Sorted by: weight × points lost (highest impact first)

1. **[ID] [Name]** — [specific modification suggestion]
   - Current: [Fail/Partial] | Potential gain: [X] weighted points
   - Action: [concrete step]
2. **[ID] [Name]** — [specific modification suggestion]
   - Current: [Fail/Partial] | Potential gain: [X] weighted points
   - Action: [concrete step]
3–5. [Same format]

### Action Plan

#### Quick Wins (< 1 week)
- [ ] [Action 1]
- [ ] [Action 2]
#### Medium Effort (1-4 weeks)
- [ ] [Action 3]
- [ ] [Action 4]
#### Strategic (1-3 months)
- [ ] [Action 5]
- [ ] [Action 6]

### Cross-Reference with CORE-EEAT

For a complete assessment, pair this CITE audit with a CORE-EEAT content audit:

| Assessment | Score | Rating |
|-----------|-------|--------|
| CITE (Domain) | [X]/100 | [rating] |
| CORE-EEAT (Content) | [Run content-quality-auditor on sample pages] | — |

**Diagnosis Matrix**:
- High CITE + High CORE-EEAT → Maintain and expand
- High CITE + Low CORE-EEAT → Prioritize content quality
- Low CITE + High CORE-EEAT → Build domain authority
- Low CITE + Low CORE-EEAT → Start with content, then domain

### Recommended Next Steps

- For domain authority building: focus on top 5 priorities above
- For content improvement: use [content-quality-auditor](../content-quality-auditor/) on key pages
- For backlink strategy: use [backlink-analyzer](../../monitor/backlink-analyzer/) for detailed link analysis
- For competitor benchmarking: use [competitor-analysis](../../research/competitor-analysis/) with CITE scores
- For tracking progress: run `/seo:report` with CITE score trends
```

## Validation Checkpoints

### Input Validation
- [ ] Domain identified and accessible
- [ ] Domain type confirmed (auto-detected or user-specified)
- [ ] Backlink data available (at minimum: referring domains count, DA/DR)
- [ ] If comparative audit, competitor domains also specified

### Output Validation
- [ ] All 40 items scored (or marked N/A with reason)
- [ ] All 4 dimension scores calculated correctly
- [ ] Weighted CITE Score matches domain-type weight configuration
- [ ] All 3 veto items checked first and flagged if triggered
- [ ] Top 5 improvements sorted by weighted impact, not arbitrary
- [ ] Every recommendation is specific and actionable (not generic advice)
- [ ] Action plan includes concrete steps with effort estimates

## Example

See [references/example-report.md](./references/example-report.md) for a complete CITE audit of cloudhosting.com showing veto check, dimension scores, top 5 improvements, action plan, and cross-reference with CORE-EEAT.

## Tips for Success

1. **Start with veto items** — T03, T05, T09 can invalidate the entire score
2. **Identify domain type first** — Different types have very different weight profiles
3. **AI citation items (C05-C08) matter most for GEO** — Test by querying AI engines with niche-relevant questions
4. **Some items need specialized tools** — Knowledge graph queries, AI citation monitoring, and IP diversity analysis may require manual research if tools aren't connected
5. **Pair with CORE-EEAT for full picture** — Domain authority without content quality (or vice versa) tells only half the story

## Reference Materials

- [CITE Domain Rating](../../references/cite-domain-rating.md) — Full 40-item benchmark with dimension definitions, scoring criteria, domain-type weight tables, and veto items
- [references/example-report.md](./references/example-report.md) — Complete CITE audit example with scored dimensions, top 5 improvements, action plan, and CORE-EEAT cross-reference

## Related Skills

- [content-quality-auditor](../content-quality-auditor/) — Page-level content audit (CORE-EEAT 80 items) — the sister skill
- [backlink-analyzer](../../monitor/backlink-analyzer/) — Deep-dive into backlink profile (feeds C dimension data)
- [competitor-analysis](../../research/competitor-analysis/) — Compare CITE scores across competitors
- [performance-reporter](../../monitor/performance-reporter/) — Track CITE score trends over time
- [entity-optimizer](../entity-optimizer/) — Entity presence audit; complements CITE I dimension

---

## 中文说明

# Domain Authority Auditor（域名权威审核器）

> 基于 [CITE Domain Rating](https://github.com/aaron-he-zhu/cite-domain-rating)。完整基准参考：[references/cite-domain-rating.md](../../references/cite-domain-rating.md)

> **[SEO & GEO Skills Library](https://skills.sh/aaron-he-zhu/seo-geo-claude-skills)** · 20 项 SEO + GEO 技能 · 全部安装：`npx skills add aaron-he-zhu/seo-geo-claude-skills`

<details>
<summary>浏览全部 20 项技能</summary>

**研究（Research）** · [keyword-research](../../research/keyword-research/) · [competitor-analysis](../../research/competitor-analysis/) · [serp-analysis](../../research/serp-analysis/) · [content-gap-analysis](../../research/content-gap-analysis/)

**构建（Build）** · [seo-content-writer](../../build/seo-content-writer/) · [geo-content-optimizer](../../build/geo-content-optimizer/) · [meta-tags-optimizer](../../build/meta-tags-optimizer/) · [schema-markup-generator](../../build/schema-markup-generator/)

**优化（Optimize）** · [on-page-seo-auditor](../../optimize/on-page-seo-auditor/) · [technical-seo-checker](../../optimize/technical-seo-checker/) · [internal-linking-optimizer](../../optimize/internal-linking-optimizer/) · [content-refresher](../../optimize/content-refresher/)

**监控（Monitor）** · [rank-tracker](../../monitor/rank-tracker/) · [backlink-analyzer](../../monitor/backlink-analyzer/) · [performance-reporter](../../monitor/performance-reporter/) · [alert-manager](../../monitor/alert-manager/)

**横向（Cross-cutting）** · [content-quality-auditor](../content-quality-auditor/) · **domain-authority-auditor** · [entity-optimizer](../entity-optimizer/) · [memory-management](../memory-management/)

</details>

此技能依据组织为 4 个维度的 40 项标准化标准来评估域名权威。它生成一份全面的审核报告，包含每个项目的评分、按域名类型计算的维度得分与加权得分、否决项检查以及优先级行动计划。

**姊妹技能**：[content-quality-auditor](../content-quality-auditor/) 在页面级别评估内容（80 项）。此技能评估内容背后的域名（40 项）。两者结合可提供完整的 120 项评估。

> **命名空间说明**：CITE 使用 C01-C10 表示 Citation（引用）项；CORE-EEAT 使用 C01-C10 表示 Contextual Clarity（上下文清晰度）项。在组合的 120 项评估中，请用框架名作为前缀（例如 CITE-C01 与 CORE-C01）以避免混淆。

## 何时使用此技能

- 在 GEO 活动之前评估域名权威
- 将你的域名与竞争对手进行基准对比
- 评估某个域名作为引用来源是否值得信赖
- 运行周期性的域名健康检查，或在外链建设活动之后进行检查
- 识别操纵性危险信号（PBN、链接农场、惩罚历史）
- 与 content-quality-auditor 交叉参照以完成完整的 120 项评估

## 此技能的作用

1. **完整 40 项审核**：将每个 CITE 检查项评为 Pass/Partial/Fail
2. **维度评分**：计算全部 4 个维度的得分（各 0-100）
3. **加权汇总**：为 CITE Score 应用特定于域名类型的权重
4. **否决检测**：标记关键的操纵信号（T03、T05、T09）
5. **优先级排序**：识别按影响排序的前 5 项改进
6. **行动计划**：生成具体、可执行的改进步骤
7. **交叉参照**：可选择与 CORE-EEAT 配对进行组合诊断

## 如何使用

### 审核你的域名

```
Audit domain authority for [domain]
Run a CITE domain audit on [domain] as a [domain type]
```

### 带域名类型的审核

```
CITE audit for example.com as an e-commerce site
Score this SaaS domain against the 40-item benchmark: [domain]
```

### 对比审核

```
Compare domain authority: [your domain] vs [competitor 1] vs [competitor 2]
```

### 组合评估

```
Run full 120-item assessment on [domain]: CITE domain audit + CORE-EEAT content audit on [sample pages]
```

## 数据来源

> 工具类别占位符请参阅 [CONNECTORS.md](../../CONNECTORS.md)。

**当连接了 ~~link database + ~~SEO tool + ~~AI monitor + ~~knowledge graph + ~~brand monitor 时：**
自动从 ~~link database 拉取外链概况和链接质量指标，从 ~~SEO tool 拉取域名权威得分和关键词排名，从 ~~AI monitor 拉取 AI 引用数据，从 ~~knowledge graph 拉取实体存在情况，并从 ~~brand monitor 拉取品牌提及数据。

**仅有手动数据时：**
请用户提供：
1. 要评估的域名
2. 域名类型（如果无法自动检测）：Content Publisher、Product & Service、E-commerce、Community & UGC、Tool & Utility 或 Authority & Institutional
3. 外链数据：引用域名数量、域名权威、主要链接来源域名
4. 流量估计（来自任意 SEO 工具或 SimilarWeb）
5. 用于对比的竞争对手域名（可选）

使用所提供的数据继续完成完整的 40 项审核。在输出中注明哪些项目因缺乏访问权限而无法充分评估（例如 AI 引用数据、知识图谱查询、WHOIS 历史）。

## 操作说明

当用户请求域名权威审核时：

### 第 1 步：准备

```markdown
### Audit Setup

**Domain**: [domain]
**Domain Type**: [auto-detected or user-specified]
**Dimension Weights**: [from domain-type weight table below]

#### Domain-Type Weight Table

> Canonical source: `references/cite-domain-rating.md`. This inline copy is for convenience.

| Dim | Default | Content Publisher | Product & Service | E-commerce | Community & UGC | Tool & Utility | Authority & Institutional |
|-----|:-------:|:-:|:-:|:-:|:-:|:-:|:-:|
| C | 35% | **40%** | 25% | 20% | 35% | 25% | **45%** |
| I | 20% | 15% | **30%** | 20% | 10% | **30%** | 20% |
| T | 25% | 20% | 25% | **35%** | 25% | 25% | 20% |
| E | 20% | 25% | 20% | 25% | **30%** | 20% | 15% |

#### Veto Check (Emergency Brake)

| Veto Item | Status | Action |
|-----------|--------|--------|
| T03: Link-Traffic Coherence | ✅ Pass / ⚠️ VETO | [If VETO: "Audit backlink profile; disavow toxic links"] |
| T05: Backlink Profile Uniqueness | ✅ Pass / ⚠️ VETO | [If VETO: "Flag as manipulation network; investigate link sources"] |
| T09: Penalty & Deindex History | ✅ Pass / ⚠️ VETO | [If VETO: "Address penalty first; all other optimization is futile"] |
```

如果任何否决项被触发，请在报告顶部醒目标注。无论其他得分如何，CITE Score 都封顶为 39（Poor）。

### 第 2 步：C + I 审核（20 项）

根据 [references/cite-domain-rating.md](../../references/cite-domain-rating.md) 中的标准评估每个项目。

为每个项目评分：
- **Pass** = 10 分（完全符合标准）
- **Partial** = 5 分（部分符合标准）
- **Fail** = 0 分（不符合标准）

```markdown
### C — Citation

| ID | Check Item | Score | Notes |
|----|-----------|-------|-------|
| C01 | Referring Domains Volume | Pass/Partial/Fail | [specific observation] |
| C02 | Referring Domains Quality | Pass/Partial/Fail | [specific observation] |
| ... | ... | ... | ... |
| C10 | Link Source Diversity | Pass/Partial/Fail | [specific observation] |

**C Score**: [X]/100

### I — Identity

| ID | Check Item | Score | Notes |
|----|-----------|-------|-------|
| I01 | Knowledge Graph Presence | Pass/Partial/Fail | [specific observation] |
| ... | ... | ... | ... |

**I Score**: [X]/100
```

### 第 3 步：T + E 审核（20 项）

Trust 和 Eminence 维度采用相同格式。

```markdown
### T — Trust

| ID | Check Item | Score | Notes |
|----|-----------|-------|-------|
| T01 | Link Profile Naturalness | Pass/Partial/Fail | [specific observation] |
| ... | ... | ... | ... |

**T Score**: [X]/100

### E — Eminence

| ID | Check Item | Score | Notes |
|----|-----------|-------|-------|
| E01 | Organic Search Visibility | Pass/Partial/Fail | [specific observation] |
| ... | ... | ... | ... |

**E Score**: [X]/100
```

**注意**：某些项目需要专门数据（C05-C08 AI 引用数据、I01 知识图谱查询、T04-T05 IP/概况分析）。对可观测的内容进行评分；将无法核实的项目标记为 "N/A — requires [data source]" 并从维度平均值中排除。

### 第 4 步：评分与报告

计算得分并生成最终报告：

```markdown
## CITE Domain Authority Report

### Overview

- **Domain**: [domain]
- **Domain Type**: [type]
- **Audit Date**: [date]
- **CITE Score**: [score]/100 ([rating])
- **Veto Status**: ✅ No triggers / ⚠️ [item] triggered — Score capped at 39

### Dimension Scores

| Dimension | Score | Rating | Weight | Weighted |
|-----------|-------|--------|--------|----------|
| C — Citation | [X]/100 | [rating] | [X]% | [X] |
| I — Identity | [X]/100 | [rating] | [X]% | [X] |
| T — Trust | [X]/100 | [rating] | [X]% | [X] |
| E — Eminence | [X]/100 | [rating] | [X]% | [X] |
| **CITE Score** | | | | **[X]/100** |

**Score Calculation**: CITE Score = C × [w_C] + I × [w_I] + T × [w_T] + E × [w_E]

**Rating Scale**: 90-100 Excellent | 75-89 Good | 60-74 Medium | 40-59 Low | 0-39 Poor

### Per-Item Scores

| ID | Check Item | Score | Notes |
|----|-----------|-------|-------|
| C01 | Referring Domains Volume | [Pass/Partial/Fail] | [observation] |
| C02 | Referring Domains Quality | [Pass/Partial/Fail] | [observation] |
| ... | ... | ... | ... |
| E10 | Industry Share of Voice | [Pass/Partial/Fail] | [observation] |

### Top 5 Priority Improvements

Sorted by: weight × points lost (highest impact first)

1. **[ID] [Name]** — [specific modification suggestion]
   - Current: [Fail/Partial] | Potential gain: [X] weighted points
   - Action: [concrete step]
2. **[ID] [Name]** — [specific modification suggestion]
   - Current: [Fail/Partial] | Potential gain: [X] weighted points
   - Action: [concrete step]
3–5. [Same format]

### Action Plan

#### Quick Wins (< 1 week)
- [ ] [Action 1]
- [ ] [Action 2]
#### Medium Effort (1-4 weeks)
- [ ] [Action 3]
- [ ] [Action 4]
#### Strategic (1-3 months)
- [ ] [Action 5]
- [ ] [Action 6]

### Cross-Reference with CORE-EEAT

For a complete assessment, pair this CITE audit with a CORE-EEAT content audit:

| Assessment | Score | Rating |
|-----------|-------|--------|
| CITE (Domain) | [X]/100 | [rating] |
| CORE-EEAT (Content) | [Run content-quality-auditor on sample pages] | — |

**Diagnosis Matrix**:
- High CITE + High CORE-EEAT → Maintain and expand
- High CITE + Low CORE-EEAT → Prioritize content quality
- Low CITE + High CORE-EEAT → Build domain authority
- Low CITE + Low CORE-EEAT → Start with content, then domain

### Recommended Next Steps

- For domain authority building: focus on top 5 priorities above
- For content improvement: use [content-quality-auditor](../content-quality-auditor/) on key pages
- For backlink strategy: use [backlink-analyzer](../../monitor/backlink-analyzer/) for detailed link analysis
- For competitor benchmarking: use [competitor-analysis](../../research/competitor-analysis/) with CITE scores
- For tracking progress: run `/seo:report` with CITE score trends
```

## 验证检查点

### 输入验证
- [ ] 已识别域名且可访问
- [ ] 已确认域名类型（自动检测或用户指定）
- [ ] 外链数据可用（至少：引用域名数量、DA/DR）
- [ ] 如果是对比审核，也已指定竞争对手域名

### 输出验证
- [ ] 全部 40 项已评分（或带原因标记为 N/A）
- [ ] 全部 4 个维度得分计算正确
- [ ] 加权 CITE Score 与域名类型权重配置一致
- [ ] 已首先检查全部 3 个否决项，并在触发时标注
- [ ] 前 5 项改进按加权影响排序，而非随意排序
- [ ] 每条建议都具体且可执行（而非泛泛之谈）
- [ ] 行动计划包含带工作量估计的具体步骤

## 示例

参见 [references/example-report.md](./references/example-report.md)，其中是对 cloudhosting.com 的完整 CITE 审核，展示了否决检查、维度得分、前 5 项改进、行动计划以及与 CORE-EEAT 的交叉参照。

## 成功提示

1. **从否决项开始** —— T03、T05、T09 可使整个得分作废
2. **先确定域名类型** —— 不同类型的权重配置差异很大
3. **AI 引用项（C05-C08）对 GEO 最为重要** —— 通过用利基相关的问题查询 AI 引擎来测试
4. **某些项目需要专门工具** —— 知识图谱查询、AI 引用监控和 IP 多样性分析在工具未连接时可能需要人工研究
5. **与 CORE-EEAT 配对以看清全貌** —— 只有域名权威而无内容质量（或反之）只讲了一半故事

## 参考资料

- [CITE Domain Rating](../../references/cite-domain-rating.md) —— 完整的 40 项基准，包含维度定义、评分标准、域名类型权重表和否决项
- [references/example-report.md](./references/example-report.md) —— 完整的 CITE 审核示例，含评分维度、前 5 项改进、行动计划和 CORE-EEAT 交叉参照

## 相关技能

- [content-quality-auditor](../content-quality-auditor/) —— 页面级内容审核（CORE-EEAT 80 项）—— 姊妹技能
- [backlink-analyzer](../../monitor/backlink-analyzer/) —— 深入分析外链概况（为 C 维度提供数据）
- [competitor-analysis](../../research/competitor-analysis/) —— 跨竞争对手对比 CITE 得分
- [performance-reporter](../../monitor/performance-reporter/) —— 跟踪 CITE 得分随时间的趋势
- [entity-optimizer](../entity-optimizer/) —— 实体存在审核；补充 CITE I 维度
