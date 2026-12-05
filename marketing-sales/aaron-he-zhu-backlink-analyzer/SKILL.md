---
name: backlink-analyzer
version: "3.0.0"
description: |
  当用户要求“分析反向链接”、“检查链接配置文件”、“查找有毒链接”、“链接构建机会”、“页外 SEO”、“谁链接到我”、“我有垃圾链接”、“如何获得更多反向链接”或“拒绝链接”时，应使用此技能。分析反向链接配置文件以了解链接权限、识别有毒链接、发现链接构建机会并监控竞争对手链接获取。对于页外 SEO 策略至关重要。有关内部链接分析，请参阅内部链接优化器。有关竞争对手链接配置文件，请参阅竞争对手分析。
description_en: >-
  Use this skill when the user asks to "analyze backlinks," "check link profile," "find toxic links," "link building opportunities," "off-page SEO," "who links to me," "I have spammy links," "how to get more backlinks," or "disavow links." Analyze backlink profiles to understand link authority, identify toxic links, discover link building opportunities, and monitor competitor link acquisition. Essential for off-page SEO strategy. For internal link analysis, see internal-link-optimizer. For competitor link profiles, see competitor-analysis.
description_ar: >-
  يجب استخدام هذه المهارة عندما يطلب المستخدم "تحليل الروابط الخلفية" أو "فحص ملف الروابط" أو "العثور على روابط سامة" أو "فرص بناء الروابط" أو "SEO خارج الصفحة" أو "من يرتبط بي" أو "لدي روابط غير مرغوب فيها" أو "كيف أحصل على المزيد من الروابط الخلفية" أو "رفض الروابط". تحليل ملف الروابط الخلفية لفهم سلطة الروابط وتحديد الروابط السامة واكتشاف فرص بناء الروابط ومراقبة اكتساب الروابط لدى المنافسين. أمر بالغ الأهمية لاستراتيجية SEO خارج الصفحة. لتحليل الروابط الداخلية، راجع محسّن الروابط الداخلية. لملفات روابط المنافسين، راجع تحليل المنافسين.
description_ms: >-
  Apabila pengguna meminta "analisis backlink", "semak profil pautan", "cari pautan toksik", "peluang pembinaan pautan", "SEO luar halaman", "siapa memaut kepada saya", "saya ada pautan spam", "cara dapat lebih banyak backlink" atau "tolak pautan", gunakan Kemahiran ini. Analisis profil backlink untuk memahami kuasa pautan, kenal pasti pautan toksik, temui peluang pembinaan pautan dan pantau pemerolehan pautan pesaing. Penting untuk strategi SEO luar halaman. Untuk analisis pautan dalaman, rujuk pengoptimum pautan dalaman. Untuk profil pautan pesaing, rujuk analisis pesaing.
description_vi: >-
  Khi người dùng yêu cầu "phân tích backlink", "kiểm tra hồ sơ liên kết", "tìm liên kết độc hại", "cơ hội xây dựng liên kết", "SEO off-page", "ai liên kết đến tôi", "tôi có liên kết rác", "cách có thêm backlink" hoặc "từ chối liên kết", hãy sử dụng Kỹ năng này. Phân tích hồ sơ backlink để hiểu quyền liên kết, xác định liên kết độc hại, phát hiện cơ hội xây dựng liên kết và theo dõi việc thu thập liên kết của đối thủ. Rất quan trọng cho chiến lược SEO off-page. Để phân tích liên kết nội bộ, hãy xem trình tối ưu liên kết nội bộ. Để xem hồ sơ liên kết của đối thủ, hãy xem phân tích đối thủ.
license: Apache-2.0
compatibility: "Claude Code ≥1.0, skills.sh marketplace, ClawHub marketplace, Vercel Labs skills ecosystem. No system packages required. Optional: MCP network access for SEO tool integrations."
metadata:
  openclaw:
    requires:
      env: []
      bins: []
    primaryEnv: AHREFS_API_KEY
  author: aaron-he-zhu
  version: "3.0.0"
  geo-relevance: "low"
  tags:
    - seo
    - backlinks
    - link building
    - link profile
    - toxic links
    - off-page seo
    - link authority
    - domain authority
    - link acquisition
    - link-building
    - backlink-profile
    - toxic-links
    - link-audit
    - referring-domains
    - domain-rating
    - link-outreach
    - disavow
    - dr-score
    - link-quality
    - lost-backlinks
  triggers:
    - "analyze backlinks"
    - "check link profile"
    - "find toxic links"
    - "link building opportunities"
    - "off-page SEO"
    - "backlink audit"
    - "link quality"
    - "who links to me"
    - "I have spammy links"
    - "how do I get more backlinks"
    - "disavow links"
---

# Backlink Analyzer


> **[SEO & GEO Skills Library](https://skills.sh/aaron-he-zhu/seo-geo-claude-skills)** · 20 skills for SEO + GEO · Install all: `npx skills add aaron-he-zhu/seo-geo-claude-skills`

<details>
<summary>Browse all 20 skills</summary>

**Research** · [keyword-research](../../research/keyword-research/) · [competitor-analysis](../../research/competitor-analysis/) · [serp-analysis](../../research/serp-analysis/) · [content-gap-analysis](../../research/content-gap-analysis/)

**Build** · [seo-content-writer](../../build/seo-content-writer/) · [geo-content-optimizer](../../build/geo-content-optimizer/) · [meta-tags-optimizer](../../build/meta-tags-optimizer/) · [schema-markup-generator](../../build/schema-markup-generator/)

**Optimize** · [on-page-seo-auditor](../../optimize/on-page-seo-auditor/) · [technical-seo-checker](../../optimize/technical-seo-checker/) · [internal-linking-optimizer](../../optimize/internal-linking-optimizer/) · [content-refresher](../../optimize/content-refresher/)

**Monitor** · [rank-tracker](../rank-tracker/) · **backlink-analyzer** · [performance-reporter](../performance-reporter/) · [alert-manager](../alert-manager/)

**Cross-cutting** · [content-quality-auditor](../../cross-cutting/content-quality-auditor/) · [domain-authority-auditor](../../cross-cutting/domain-authority-auditor/) · [entity-optimizer](../../cross-cutting/entity-optimizer/) · [memory-management](../../cross-cutting/memory-management/)

</details>

Analyzes, monitors, and optimizes backlink profiles. Identifies link quality, discovers opportunities, and tracks competitor link building activities.

## When to Use This Skill

- Auditing your current backlink profile
- Identifying toxic or harmful links
- Discovering link building opportunities
- Analyzing competitor backlink strategies
- Monitoring new and lost links
- Evaluating link quality for outreach
- Preparing for link disavow

## What This Skill Does

1. **Profile Analysis**: Comprehensive backlink profile overview
2. **Quality Assessment**: Evaluates link authority and relevance
3. **Toxic Link Detection**: Identifies harmful links
4. **Competitor Analysis**: Compares link profiles across competitors
5. **Opportunity Discovery**: Finds link building prospects
6. **Trend Monitoring**: Tracks link acquisition over time
7. **Disavow Guidance**: Helps create disavow files

## How to Use

### Analyze Your Profile

```
Analyze backlink profile for [domain]
```

### Find Opportunities

```
Find link building opportunities by analyzing [competitor domains]
```

### Detect Issues

```
Check for toxic backlinks on [domain]
```

### Compare Profiles

```
Compare backlink profiles: [your domain] vs [competitor domains]
```

## Data Sources

> See [CONNECTORS.md](../../CONNECTORS.md) for tool category placeholders.

**With ~~link database + ~~SEO tool connected:**
Automatically pull comprehensive backlink profiles including referring domains, anchor text distribution, link quality metrics (DA/DR), link velocity, and toxic link detection from ~~link database. Competitor backlink data from ~~SEO tool for gap analysis.

**With manual data only:**
Ask the user to provide:
1. Backlink export CSV (with source domains, anchor text, link type)
2. Referring domains list with authority metrics
3. Competitor domains for comparison
4. Recent link gains/losses if tracking changes
5. Any known toxic or spammy links

Proceed with the full analysis using provided data. Note in the output which metrics are from automated collection vs. user-provided data.

## Instructions

When a user requests backlink analysis:

1. **Generate Profile Overview** -- Key metrics (total backlinks, referring domains, DA/DR, dofollow ratio), link velocity (30d/90d/year), authority distribution chart, profile health score.

2. **Analyze Link Quality** -- Top quality backlinks table, link type distribution, anchor text analysis (brand/exact/partial/URL/generic), geographic distribution.

3. **Identify Toxic Links** -- Toxic score, risk indicators by type (spam, PBN, link farms, irrelevant), high-risk links to review, disavow recommendations (domain-level and URL-level).

4. **Compare Against Competitors** -- Profile comparison table (referring domains, DA/DR, velocity, avg link DA), unique referring domains, link intersection analysis, competitor content attracting most links.

5. **Find Link Building Opportunities** -- Link intersection prospects, broken link opportunities, unlinked mentions, resource page opportunities, guest post prospects, priority matrix (effort vs impact).

6. **Track Link Changes** -- New and lost links for last 30 days with DA, type, anchor, dates. Net change and links to recover.

7. **Generate Backlink Report** -- Executive summary, strengths, concerns, opportunities, competitive position, recommended actions (immediate/short-term/long-term), KPIs to track.

   > **Reference**: See [references/analysis-templates.md](./references/analysis-templates.md) for complete output templates for all 7 steps above.

### CITE Item Mapping

When running `domain-authority-auditor` after this analysis, the following data feeds directly into CITE scoring:

| Backlink Metric | CITE Item | Dimension |
|----------------|-----------|-----------|
| Referring domains count | C01 (Referring Domain Volume) | Citation |
| Authority distribution (DA breakdown) | C02 (Referring Domains Quality) | Citation |
| Link velocity | C04 (Link Velocity) | Citation |
| Geographic distribution | C10 (Link Source Diversity) | Citation |
| Dofollow/Nofollow ratio | T02 (Dofollow Ratio Normality) | Trust |
| Toxic link analysis | T01 (Link Profile Naturalness), T03 (Link-Traffic Coherence) | Trust |
| Competitive link intersection | T05 (Profile Uniqueness) | Trust |

## Validation Checkpoints

### Input Validation
- [ ] Target domain backlink data is complete and current
- [ ] Competitor domains specified for comparison analysis
- [ ] Backlink data includes necessary fields (source domain, anchor text, link type)
- [ ] Authority metrics available (DA/DR or equivalent)

### Output Validation
- [ ] Every metric cites its data source and collection date
- [ ] Toxic link assessments include risk justification
- [ ] Link opportunity recommendations are specific and actionable
- [ ] Source of each data point clearly stated (~~link database data, ~~SEO tool data, user-provided, or estimated)

## Example

**User**: "Find link building opportunities by analyzing HubSpot, Salesforce, and Mailchimp"

**Output**:

```markdown
## Link Intersection Analysis

### Sites linking to 2+ competitors (not you)

| Domain | DA | HubSpot | Salesforce | Mailchimp | Opportunity |
|--------|-----|---------|------------|-----------|-------------|
| g2.com | 91 | ✅ | ✅ | ✅ | Get listed/reviewed |
| capterra.com | 89 | ✅ | ✅ | ✅ | Submit for review |
| entrepreneur.com | 92 | ✅ | ✅ | ❌ | Pitch guest post |
| techcrunch.com | 94 | ✅ | ❌ | ✅ | PR/news pitch |

### Top 5 Immediate Opportunities

1. **G2.com** (DA 91) - All competitors listed
   - Action: Create detailed G2 profile
   - Effort: Low
   - Impact: High authority + referral traffic

2. **Entrepreneur.com** (DA 92) - 2 competitors have links
   - Action: Pitch contributed article
   - Effort: High
   - Impact: High authority + brand exposure

3. **MarketingProfs** (DA 75) - All competitors featured
   - Action: Apply for expert contribution
   - Effort: Medium
   - Impact: Relevant audience + quality link

### Estimated Impact

If you acquire links from top 10 opportunities:
- New referring domains: +10
- Average DA of new links: 82
- Estimated ranking impact: +2-5 positions for competitive keywords
```

## Tips for Success

1. **Quality over quantity** - One DA 80 link beats ten DA 20 links
2. **Monitor regularly** - Catch lost links and toxic links early
3. **Study competitors** - Learn from their link building success
4. **Diversify your profile** - Mix of link types and anchors
5. **Disavow carefully** - Only disavow clearly toxic links

## Link Quality and Strategy Reference

> **Reference**: See [references/link-quality-rubric.md](./references/link-quality-rubric.md) for the complete link quality scoring matrix (6 weighted factors), toxic link identification criteria, link profile health benchmarks, and disavow file guidance.

> **Reference**: See [references/outreach-templates.md](./references/outreach-templates.md) for email outreach frameworks, subject line formulas, response rate benchmarks, follow-up sequences, and templates for each link building strategy.

## Reference Materials

- [Link Quality Rubric](./references/link-quality-rubric.md) — Quality scoring matrix with weighted factors and toxic link identification criteria
- [Outreach Templates](./references/outreach-templates.md) — Email frameworks, subject line formulas, and response rate benchmarks

## Related Skills

- [domain-authority-auditor](../../cross-cutting/domain-authority-auditor/) — Backlink data feeds directly into CITE C dimension; run after this analysis for full domain scoring
- [competitor-analysis](../../research/competitor-analysis/) — Full competitor analysis
- [content-gap-analysis](../../research/content-gap-analysis/) — Create linkable content
- [alert-manager](../alert-manager/) — Set up link alerts
- [performance-reporter](../performance-reporter/) — Include in reports
- [entity-optimizer](../../cross-cutting/entity-optimizer/) — Branded backlinks strengthen entity signals

---

## 中文说明

# Backlink Analyzer


> **[SEO & GEO Skills Library](https://skills.sh/aaron-he-zhu/seo-geo-claude-skills)** · 20 个 SEO + GEO 技能 · 全部安装：`npx skills add aaron-he-zhu/seo-geo-claude-skills`

<details>
<summary>浏览全部 20 个技能</summary>

**Research** · [keyword-research](../../research/keyword-research/) · [competitor-analysis](../../research/competitor-analysis/) · [serp-analysis](../../research/serp-analysis/) · [content-gap-analysis](../../research/content-gap-analysis/)

**Build** · [seo-content-writer](../../build/seo-content-writer/) · [geo-content-optimizer](../../build/geo-content-optimizer/) · [meta-tags-optimizer](../../build/meta-tags-optimizer/) · [schema-markup-generator](../../build/schema-markup-generator/)

**Optimize** · [on-page-seo-auditor](../../optimize/on-page-seo-auditor/) · [technical-seo-checker](../../optimize/technical-seo-checker/) · [internal-linking-optimizer](../../optimize/internal-linking-optimizer/) · [content-refresher](../../optimize/content-refresher/)

**Monitor** · [rank-tracker](../rank-tracker/) · **backlink-analyzer** · [performance-reporter](../performance-reporter/) · [alert-manager](../alert-manager/)

**Cross-cutting** · [content-quality-auditor](../../cross-cutting/content-quality-auditor/) · [domain-authority-auditor](../../cross-cutting/domain-authority-auditor/) · [entity-optimizer](../../cross-cutting/entity-optimizer/) · [memory-management](../../cross-cutting/memory-management/)

</details>

分析、监控并优化反向链接配置文件。识别链接质量、发现机会并跟踪竞争对手的链接构建活动。

## 何时使用此技能

- 审计你当前的反向链接配置文件
- 识别有毒或有害的链接
- 发现链接构建机会
- 分析竞争对手的反向链接策略
- 监控新增和丢失的链接
- 评估用于外联的链接质量
- 为链接拒绝（disavow）做准备

## 此技能的功能

1. **配置文件分析**：全面的反向链接配置文件概览
2. **质量评估**：评估链接权限和相关性
3. **有毒链接检测**：识别有害链接
4. **竞争对手分析**：跨竞争对手比较链接配置文件
5. **机会发现**：寻找链接构建的潜在对象
6. **趋势监控**：跟踪一段时间内的链接获取情况
7. **拒绝指引**：帮助创建拒绝（disavow）文件

## 如何使用

### 分析你的配置文件

```
Analyze backlink profile for [domain]
```

### 寻找机会

```
Find link building opportunities by analyzing [competitor domains]
```

### 检测问题

```
Check for toxic backlinks on [domain]
```

### 比较配置文件

```
Compare backlink profiles: [your domain] vs [competitor domains]
```

## 数据源

> 工具类别占位符请参阅 [CONNECTORS.md](../../CONNECTORS.md)。

**连接 ~~link database + ~~SEO tool 时：**
自动从 ~~link database 拉取全面的反向链接配置文件，包括引荐域名、锚文本分布、链接质量指标（DA/DR）、链接速度以及有毒链接检测。从 ~~SEO tool 获取竞争对手反向链接数据以进行差距分析。

**仅有手动数据时：**
请用户提供：
1. 反向链接导出 CSV（包含来源域名、锚文本、链接类型）
2. 带有权限指标的引荐域名列表
3. 用于比较的竞争对手域名
4. 如需跟踪变化，提供近期的链接增减情况
5. 任何已知的有毒或垃圾链接

使用所提供的数据进行完整分析。在输出中标注哪些指标来自自动采集，哪些来自用户提供的数据。

## 操作指引

当用户请求反向链接分析时：

1. **生成配置文件概览** —— 关键指标（总反向链接数、引荐域名、DA/DR、dofollow 比例）、链接速度（30 天/90 天/年）、权限分布图、配置文件健康评分。

2. **分析链接质量** —— 顶级质量反向链接表、链接类型分布、锚文本分析（品牌/精确/部分/URL/通用）、地理分布。

3. **识别有毒链接** —— 毒性评分、按类型划分的风险指标（垃圾、PBN、链接农场、不相关）、待审查的高风险链接、拒绝建议（域名级别和 URL 级别）。

4. **与竞争对手比较** —— 配置文件比较表（引荐域名、DA/DR、速度、平均链接 DA）、独有引荐域名、链接交集分析、吸引最多链接的竞争对手内容。

5. **寻找链接构建机会** —— 链接交集潜在对象、失效链接机会、未链接提及、资源页机会、客座文章潜在对象、优先级矩阵（投入 vs 影响）。

6. **跟踪链接变化** —— 最近 30 天新增和丢失的链接，包含 DA、类型、锚文本、日期。净变化以及需要恢复的链接。

7. **生成反向链接报告** —— 执行摘要、优势、隐患、机会、竞争地位、建议措施（立即/短期/长期）、需跟踪的 KPI。

   > **参考**：以上 7 个步骤的完整输出模板请参阅 [references/analysis-templates.md](./references/analysis-templates.md)。

### CITE 项目映射

在本分析之后运行 `domain-authority-auditor` 时，以下数据直接馈入 CITE 评分：

| Backlink Metric | CITE Item | Dimension |
|----------------|-----------|-----------|
| Referring domains count | C01 (Referring Domain Volume) | Citation |
| Authority distribution (DA breakdown) | C02 (Referring Domains Quality) | Citation |
| Link velocity | C04 (Link Velocity) | Citation |
| Geographic distribution | C10 (Link Source Diversity) | Citation |
| Dofollow/Nofollow ratio | T02 (Dofollow Ratio Normality) | Trust |
| Toxic link analysis | T01 (Link Profile Naturalness), T03 (Link-Traffic Coherence) | Trust |
| Competitive link intersection | T05 (Profile Uniqueness) | Trust |

## 验证检查点

### 输入验证
- [ ] 目标域名的反向链接数据完整且最新
- [ ] 已为比较分析指定竞争对手域名
- [ ] 反向链接数据包含必要字段（来源域名、锚文本、链接类型）
- [ ] 权限指标可用（DA/DR 或等效指标）

### 输出验证
- [ ] 每个指标都标注其数据源和采集日期
- [ ] 有毒链接评估包含风险理由
- [ ] 链接机会建议具体且可执行
- [ ] 清晰说明每个数据点的来源（~~link database 数据、~~SEO tool 数据、用户提供或估算）

## 示例

**用户**："Find link building opportunities by analyzing HubSpot, Salesforce, and Mailchimp"

**输出**：

```markdown
## Link Intersection Analysis

### Sites linking to 2+ competitors (not you)

| Domain | DA | HubSpot | Salesforce | Mailchimp | Opportunity |
|--------|-----|---------|------------|-----------|-------------|
| g2.com | 91 | ✅ | ✅ | ✅ | Get listed/reviewed |
| capterra.com | 89 | ✅ | ✅ | ✅ | Submit for review |
| entrepreneur.com | 92 | ✅ | ✅ | ❌ | Pitch guest post |
| techcrunch.com | 94 | ✅ | ❌ | ✅ | PR/news pitch |

### Top 5 Immediate Opportunities

1. **G2.com** (DA 91) - All competitors listed
   - Action: Create detailed G2 profile
   - Effort: Low
   - Impact: High authority + referral traffic

2. **Entrepreneur.com** (DA 92) - 2 competitors have links
   - Action: Pitch contributed article
   - Effort: High
   - Impact: High authority + brand exposure

3. **MarketingProfs** (DA 75) - All competitors featured
   - Action: Apply for expert contribution
   - Effort: Medium
   - Impact: Relevant audience + quality link

### Estimated Impact

If you acquire links from top 10 opportunities:
- New referring domains: +10
- Average DA of new links: 82
- Estimated ranking impact: +2-5 positions for competitive keywords
```

## 成功秘诀

1. **质量重于数量** —— 一个 DA 80 的链接胜过十个 DA 20 的链接
2. **定期监控** —— 及早捕捉丢失链接和有毒链接
3. **研究竞争对手** —— 从他们的链接构建成功中学习
4. **使配置文件多样化** —— 混合多种链接类型和锚文本
5. **谨慎拒绝** —— 仅拒绝明确有毒的链接

## 链接质量与策略参考

> **参考**：完整的链接质量评分矩阵（6 个加权因素）、有毒链接识别标准、链接配置文件健康基准以及拒绝文件指引，请参阅 [references/link-quality-rubric.md](./references/link-quality-rubric.md)。

> **参考**：邮件外联框架、主题行公式、回复率基准、跟进序列以及各链接构建策略的模板，请参阅 [references/outreach-templates.md](./references/outreach-templates.md)。

## 参考资料

- [Link Quality Rubric](./references/link-quality-rubric.md) —— 带加权因素的质量评分矩阵及有毒链接识别标准
- [Outreach Templates](./references/outreach-templates.md) —— 邮件框架、主题行公式及回复率基准

## 相关技能

- [domain-authority-auditor](../../cross-cutting/domain-authority-auditor/) —— 反向链接数据直接馈入 CITE C 维度；在本分析之后运行以获得完整的域名评分
- [competitor-analysis](../../research/competitor-analysis/) —— 完整的竞争对手分析
- [content-gap-analysis](../../research/content-gap-analysis/) —— 创建可链接的内容
- [alert-manager](../alert-manager/) —— 设置链接提醒
- [performance-reporter](../performance-reporter/) —— 纳入报告
- [entity-optimizer](../../cross-cutting/entity-optimizer/) —— 品牌反向链接增强实体信号

