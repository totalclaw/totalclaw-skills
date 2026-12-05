---
name: rank-tracker
version: "3.0.0"
description: |
  当用户要求“跟踪排名”、“检查关键字位置”、“排名变化”、“监控 SERP 位置”、“我的排名如何”、“我对该关键字的排名在哪里”、“我的排名是否发生变化”或“关键字位置跟踪”时，应该使用此技能。跟踪和分析传统搜索结果和人工智能生成的响应随时间的关键字排名位置。监控排名变化、识别趋势并对重大变动发出警报。对于自动警报，请参阅警报管理器。有关综合报告，请参阅绩效报告者。
description_en: >-
  Use this skill when the user asks to "track rankings," "check keyword positions," "ranking changes," "monitor SERP positions," "how are my rankings," "where do I rank for this keyword," "have my rankings changed," or "keyword position tracking." Track and analyze keyword ranking positions over time in traditional search results and AI-generated responses. Monitor ranking changes, identify trends, and alert on significant movements. For automated alerts, see alert-manager. For comprehensive reporting, see performance-reporter.
description_ar: >-
  يجب استخدام هذه المهارة عندما يطلب المستخدم "تتبع الترتيب" أو "فحص مواضع الكلمات المفتاحية" أو "تغيرات الترتيب" أو "مراقبة مواضع SERP" أو "كيف ترتيبي" أو "أين أترتب لهذه الكلمة المفتاحية" أو "هل تغير ترتيبي" أو "تتبع موضع الكلمة المفتاحية". تتبع وتحليل مواضع ترتيب الكلمات المفتاحية في نتائج البحث التقليدية والردود المولدة بالذكاء الاصطناعي بمرور الوقت. مراقبة تغيرات الترتيب وتحديد الاتجاهات والتنبيه للتحركات الكبيرة. للتنبيهات التلقائية، راجع مدير التنبيهات. للتقارير الشاملة، راجع مُعدّ تقارير الأداء.
description_ms: >-
  Apabila pengguna meminta "jejak kedudukan", "semak kedudukan kata kunci", "perubahan kedudukan", "pantau kedudukan SERP", "bagaimana kedudukan saya", "di mana kedudukan saya untuk kata kunci itu", "adakah kedudukan saya berubah" atau "penjejakan kedudukan kata kunci", gunakan Kemahiran ini. Jejak dan analisis kedudukan kata kunci dalam hasil carian tradisional dan respons janaan AI dari semasa ke semasa. Pantau perubahan kedudukan, kenal pasti trend dan beri amaran tentang perubahan besar. Untuk amaran automatik, rujuk pengurus amaran. Untuk laporan menyeluruh, rujuk pelapor prestasi.
description_vi: >-
  Khi người dùng yêu cầu "theo dõi thứ hạng", "kiểm tra vị trí từ khóa", "thay đổi thứ hạng", "giám sát vị trí SERP", "thứ hạng của tôi thế nào", "tôi xếp hạng ở đâu cho từ khóa đó", "thứ hạng của tôi có thay đổi không" hoặc "theo dõi vị trí từ khóa", hãy sử dụng Kỹ năng này. Theo dõi và phân tích vị trí xếp hạng từ khóa theo thời gian trên kết quả tìm kiếm truyền thống và phản hồi do AI tạo. Giám sát thay đổi thứ hạng, nhận diện xu hướng và cảnh báo khi có biến động lớn. Để cảnh báo tự động, hãy xem trình quản lý cảnh báo. Để có báo cáo tổng hợp, hãy xem trình báo cáo hiệu suất.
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
  geo-relevance: "medium"
  tags:
    - seo
    - geo
    - rank tracking
    - keyword positions
    - serp monitoring
    - ranking trends
    - position tracking
    - ai ranking
    - keyword-rankings
    - position-tracking
    - ranking-changes
    - serp-positions
    - search-visibility
    - ranking-drops
    - ranking-improvements
    - rank-monitoring
  triggers:
    - "track rankings"
    - "check keyword positions"
    - "ranking changes"
    - "monitor SERP positions"
    - "how am I ranking"
    - "keyword tracking"
    - "position monitoring"
    - "where do I rank for this keyword"
    - "did my rankings change"
    - "keyword position tracking"
---

# Rank Tracker


> **[SEO & GEO Skills Library](https://skills.sh/aaron-he-zhu/seo-geo-claude-skills)** · 20 skills for SEO + GEO · Install all: `npx skills add aaron-he-zhu/seo-geo-claude-skills`

<details>
<summary>Browse all 20 skills</summary>

**Research** · [keyword-research](../../research/keyword-research/) · [competitor-analysis](../../research/competitor-analysis/) · [serp-analysis](../../research/serp-analysis/) · [content-gap-analysis](../../research/content-gap-analysis/)

**Build** · [seo-content-writer](../../build/seo-content-writer/) · [geo-content-optimizer](../../build/geo-content-optimizer/) · [meta-tags-optimizer](../../build/meta-tags-optimizer/) · [schema-markup-generator](../../build/schema-markup-generator/)

**Optimize** · [on-page-seo-auditor](../../optimize/on-page-seo-auditor/) · [technical-seo-checker](../../optimize/technical-seo-checker/) · [internal-linking-optimizer](../../optimize/internal-linking-optimizer/) · [content-refresher](../../optimize/content-refresher/)

**Monitor** · **rank-tracker** · [backlink-analyzer](../backlink-analyzer/) · [performance-reporter](../performance-reporter/) · [alert-manager](../alert-manager/)

**Cross-cutting** · [content-quality-auditor](../../cross-cutting/content-quality-auditor/) · [domain-authority-auditor](../../cross-cutting/domain-authority-auditor/) · [entity-optimizer](../../cross-cutting/entity-optimizer/) · [memory-management](../../cross-cutting/memory-management/)

</details>

Tracks, analyzes, and reports on keyword ranking positions over time. Monitors both traditional SERP rankings and AI/GEO visibility to provide comprehensive search performance insights.

## When to Use This Skill

- Setting up ranking tracking for new campaigns
- Monitoring keyword position changes
- Analyzing ranking trends over time
- Comparing rankings against competitors
- Tracking SERP feature appearances
- Monitoring AI Overview inclusions
- Creating ranking reports for stakeholders

## What This Skill Does

1. **Position Tracking**: Records and tracks keyword rankings
2. **Trend Analysis**: Identifies ranking patterns over time
3. **Movement Detection**: Flags significant position changes
4. **Competitor Comparison**: Benchmarks against competitors
5. **SERP Feature Tracking**: Monitors featured snippets, PAA
6. **GEO Visibility Tracking**: Tracks AI citation appearances
7. **Report Generation**: Creates ranking performance reports

## How to Use

### Set Up Tracking

```
Set up rank tracking for [domain] targeting these keywords: [keyword list]
```

### Analyze Rankings

```
Analyze ranking changes for [domain] over the past [time period]
```

### Compare to Competitors

```
Compare my rankings to [competitor] for [keywords]
```

### Generate Reports

```
Create a ranking report for [domain/campaign]
```

## Data Sources

> See [CONNECTORS.md](../../CONNECTORS.md) for tool category placeholders.

**With ~~SEO tool + ~~search console + ~~analytics + ~~AI monitor connected:**
Automatically pull ranking positions from ~~SEO tool, search impressions/clicks from ~~search console, traffic data from ~~analytics, and AI Overview citation tracking from ~~AI monitor. Daily automated rank checks with historical trend data.

**With manual data only:**
Ask the user to provide:
1. Keyword ranking positions (current and historical if available)
2. Target keyword list with search volumes
3. Competitor domains and their ranking positions for key terms
4. SERP feature status (featured snippets, PAA appearances)
5. AI Overview citation data (if tracking GEO metrics)

Proceed with the full analysis using provided data. Note in the output which metrics are from automated collection vs. user-provided data.

## Instructions

When a user requests rank tracking or analysis:

1. **Set Up Keyword Tracking** -- Configure domain, location, device, language, update frequency. Add keywords with volume, current rank, type, and priority. Set up competitor tracking and keyword categories (brand/product/informational/commercial).

2. **Record Current Rankings** -- Ranking overview by position range (#1, #2-3, #4-10, #11-20, etc.), position distribution visualization, detailed rankings with URL, SERP features, and change.

3. **Analyze Ranking Changes** -- Overall movement metrics, biggest improvements and declines with hypothesized causes, recommended recovery actions, stable keywords, new rankings, lost rankings.

4. **Track SERP Features** -- Feature ownership comparison vs competitors (snippets, PAA, image/video pack, local pack), featured snippet status, PAA appearances.

5. **Track GEO/AI Visibility** -- AI Overview presence per keyword, citation rate and position, GEO performance trend over time, improvement opportunities.

6. **Compare Against Competitors** -- Share of voice table, head-to-head comparison per keyword, competitor movement alerts with threat level.

7. **Generate Ranking Report** -- Executive summary with overall trend, position distribution, key highlights (wins/concerns/opportunities), detailed analysis, SERP feature report, GEO visibility, competitive position, recommendations.

   > **Reference**: See [references/ranking-analysis-templates.md](./references/ranking-analysis-templates.md) for complete output templates for all 7 steps.

## Validation Checkpoints

### Input Validation
- [ ] Keywords list is complete with search volumes
- [ ] Target domain and tracking location are specified
- [ ] Competitor domains identified for comparison
- [ ] Historical baseline data available or initial tracking period set

### Output Validation
- [ ] Every metric cites its data source and collection date
- [ ] Ranking changes include context (vs. previous period)
- [ ] Significant movements have explanations or investigation notes
- [ ] Source of each data point clearly stated (~~SEO tool data, ~~search console data, user-provided, or estimated)

## Example

**User**: "Analyze my ranking changes for the past month"

**Output**:

```markdown
# Ranking Analysis: [current month, year]

## Summary

Your average position improved from 15.3 to 12.8 (-2.5 positions = better)
Keywords in top 10 increased from 12 to 17 (+5)

## Biggest Wins

| Keyword | Old | New | Change | Possible Cause |
|---------|-----|-----|--------|----------------|
| email marketing tips | 18 | 5 | +13 | Likely driven by content refresh |
| best crm software | 24 | 11 | +13 | Correlates with new backlinks acquired |
| sales automation | 15 | 7 | +8 | Correlates with schema markup addition |

## Needs Attention

| Keyword | Old | New | Change | Action |
|---------|-----|-----|--------|--------|
| marketing automation | 4 | 12 | -8 | Likely displaced by new HubSpot guide |

**Recommended**: Update your marketing automation guide with [current year] statistics and examples.
```

## Tips for Success

1. **Track consistently** - Same time, same device, same location
2. **Include enough keywords** - 50-200 for meaningful data
3. **Segment by intent** - Track brand, commercial, informational separately
4. **Monitor competitors** - Context makes your data meaningful
5. **Track SERP features** - Position 1 without snippet may lose to position 4 with snippet
6. **Include GEO metrics** - AI visibility increasingly important

## Rank Change Quick Reference

### Response Protocol

| Change | Timeframe | Action |
|--------|-----------|--------|
| Drop 1-3 positions | Wait 1-2 weeks | Monitor -- may be normal fluctuation |
| Drop 3-5 positions | Investigate within 1 week | Check for technical issues, competitor changes |
| Drop 5-10 positions | Investigate immediately | Full diagnostic: technical, content, links |
| Drop off page 1 | Emergency response | Comprehensive audit + recovery plan |
| Position gained | Document and learn | What worked? Can you replicate? |

> **Reference**: See [references/tracking-setup-guide.md](./references/tracking-setup-guide.md) for root cause taxonomy, CTR benchmarks by position, SERP feature CTR impact, algorithm update assessment, tracking configuration best practices, keyword selection and grouping strategies, and data interpretation guidelines.

## Reference Materials

- [Tracking Setup Guide](./references/tracking-setup-guide.md) — Configuration best practices, device/location settings, and SERP feature tracking setup

## Related Skills

- [keyword-research](../../research/keyword-research/) — Find keywords to track
- [serp-analysis](../../research/serp-analysis/) — Understand SERP composition
- [alert-manager](../alert-manager/) — Set up ranking alerts
- [performance-reporter](../performance-reporter/) — Comprehensive reporting
- [memory-management](../../cross-cutting/memory-management/) — Store ranking history in project memory

---

## 中文说明

# 排名跟踪器（Rank Tracker）


> **[SEO & GEO Skills Library](https://skills.sh/aaron-he-zhu/seo-geo-claude-skills)** · 20 个 SEO + GEO 技能 · 全部安装：`npx skills add aaron-he-zhu/seo-geo-claude-skills`

<details>
<summary>浏览全部 20 个技能</summary>

**研究** · [keyword-research](../../research/keyword-research/) · [competitor-analysis](../../research/competitor-analysis/) · [serp-analysis](../../research/serp-analysis/) · [content-gap-analysis](../../research/content-gap-analysis/)

**构建** · [seo-content-writer](../../build/seo-content-writer/) · [geo-content-optimizer](../../build/geo-content-optimizer/) · [meta-tags-optimizer](../../build/meta-tags-optimizer/) · [schema-markup-generator](../../build/schema-markup-generator/)

**优化** · [on-page-seo-auditor](../../optimize/on-page-seo-auditor/) · [technical-seo-checker](../../optimize/technical-seo-checker/) · [internal-linking-optimizer](../../optimize/internal-linking-optimizer/) · [content-refresher](../../optimize/content-refresher/)

**监控** · **rank-tracker** · [backlink-analyzer](../backlink-analyzer/) · [performance-reporter](../performance-reporter/) · [alert-manager](../alert-manager/)

**横向能力** · [content-quality-auditor](../../cross-cutting/content-quality-auditor/) · [domain-authority-auditor](../../cross-cutting/domain-authority-auditor/) · [entity-optimizer](../../cross-cutting/entity-optimizer/) · [memory-management](../../cross-cutting/memory-management/)

</details>

跟踪、分析并报告关键字排名位置随时间的变化。同时监控传统 SERP 排名和 AI/GEO 可见性，提供全面的搜索表现洞察。

## 何时使用此技能

- 为新营销活动设置排名跟踪
- 监控关键字位置变化
- 分析排名随时间的趋势
- 将排名与竞争对手进行比较
- 跟踪 SERP 功能出现情况
- 监控 AI Overview 收录情况
- 为利益相关方创建排名报告

## 此技能的作用

1. **位置跟踪**：记录并跟踪关键字排名
2. **趋势分析**：识别排名随时间的模式
3. **变动检测**：标记重大位置变化
4. **竞争对手比较**：与竞争对手进行基准对比
5. **SERP 功能跟踪**：监控精选摘要、PAA
6. **GEO 可见性跟踪**：跟踪 AI 引用出现情况
7. **报告生成**：创建排名表现报告

## 如何使用

### 设置跟踪

```
Set up rank tracking for [domain] targeting these keywords: [keyword list]
```

### 分析排名

```
Analyze ranking changes for [domain] over the past [time period]
```

### 与竞争对手比较

```
Compare my rankings to [competitor] for [keywords]
```

### 生成报告

```
Create a ranking report for [domain/campaign]
```

## 数据来源

> 工具类别占位符请参见 [CONNECTORS.md](../../CONNECTORS.md)。

**当连接了 ~~SEO tool + ~~search console + ~~analytics + ~~AI monitor 时：**
自动从 ~~SEO tool 拉取排名位置，从 ~~search console 拉取搜索展示/点击量，从 ~~analytics 拉取流量数据，并从 ~~AI monitor 跟踪 AI Overview 引用情况。每日自动排名检查并提供历史趋势数据。

**仅使用手动数据时：**
请用户提供：
1. 关键字排名位置（当前以及历史数据（如有））
2. 带搜索量的目标关键字列表
3. 竞争对手域名及其在关键词上的排名位置
4. SERP 功能状态（精选摘要、PAA 出现情况）
5. AI Overview 引用数据（如果跟踪 GEO 指标）

使用提供的数据继续完成完整分析。在输出中注明哪些指标来自自动采集，哪些来自用户提供。

## 操作说明

当用户请求排名跟踪或分析时：

1. **设置关键字跟踪** —— 配置域名、地点、设备、语言、更新频率。添加带搜索量、当前排名、类型和优先级的关键字。设置竞争对手跟踪和关键字类别（品牌/产品/信息型/商业型）。

2. **记录当前排名** —— 按位置区间（#1、#2-3、#4-10、#11-20 等）提供排名概览、位置分布可视化、含 URL、SERP 功能和变化的详细排名。

3. **分析排名变化** —— 整体变动指标、最大的上升和下降及其假设原因、推荐的恢复措施、稳定关键字、新增排名、丢失排名。

4. **跟踪 SERP 功能** —— 与竞争对手的功能占有对比（摘要、PAA、图片/视频包、本地包）、精选摘要状态、PAA 出现情况。

5. **跟踪 GEO/AI 可见性** —— 每个关键字的 AI Overview 出现情况、引用率和位置、GEO 表现随时间的趋势、改进机会。

6. **与竞争对手比较** —— 声量份额表、每个关键字的正面对比、带威胁等级的竞争对手变动警报。

7. **生成排名报告** —— 含整体趋势的执行摘要、位置分布、关键亮点（成果/隐忧/机会）、详细分析、SERP 功能报告、GEO 可见性、竞争地位、建议。

   > **参考**：全部 7 个步骤的完整输出模板请参见 [references/ranking-analysis-templates.md](./references/ranking-analysis-templates.md)。

## 验证检查点

### 输入验证
- [ ] 关键字列表完整且带搜索量
- [ ] 已指定目标域名和跟踪地点
- [ ] 已确定用于比较的竞争对手域名
- [ ] 有历史基线数据或已设定初始跟踪周期

### 输出验证
- [ ] 每个指标都注明其数据来源和采集日期
- [ ] 排名变化包含上下文（与上一周期对比）
- [ ] 重大变动有解释或调查说明
- [ ] 清楚说明每个数据点的来源（~~SEO tool 数据、~~search console 数据、用户提供或估算）

## 示例

**用户**："分析我过去一个月的排名变化"

**输出**：

```markdown
# Ranking Analysis: [current month, year]

## Summary

Your average position improved from 15.3 to 12.8 (-2.5 positions = better)
Keywords in top 10 increased from 12 to 17 (+5)

## Biggest Wins

| Keyword | Old | New | Change | Possible Cause |
|---------|-----|-----|--------|----------------|
| email marketing tips | 18 | 5 | +13 | Likely driven by content refresh |
| best crm software | 24 | 11 | +13 | Correlates with new backlinks acquired |
| sales automation | 15 | 7 | +8 | Correlates with schema markup addition |

## Needs Attention

| Keyword | Old | New | Change | Action |
|---------|-----|-----|--------|--------|
| marketing automation | 4 | 12 | -8 | Likely displaced by new HubSpot guide |

**Recommended**: Update your marketing automation guide with [current year] statistics and examples.
```

## 成功技巧

1. **持续一致地跟踪** - 相同时间、相同设备、相同地点
2. **包含足够多的关键字** - 50-200 个才有意义
3. **按意图分段** - 分别跟踪品牌型、商业型、信息型
4. **监控竞争对手** - 上下文让你的数据更有意义
5. **跟踪 SERP 功能** - 没有摘要的第 1 位可能输给带摘要的第 4 位
6. **包含 GEO 指标** - AI 可见性日益重要

## 排名变化快速参考

### 响应协议

| 变化 | 时间范围 | 行动 |
|--------|-----------|--------|
| 下降 1-3 位 | 等待 1-2 周 | 监控 —— 可能是正常波动 |
| 下降 3-5 位 | 1 周内调查 | 检查技术问题、竞争对手变化 |
| 下降 5-10 位 | 立即调查 | 全面诊断：技术、内容、链接 |
| 跌出第一页 | 紧急响应 | 全面审计 + 恢复计划 |
| 排名上升 | 记录并学习 | 哪些起了作用？能否复制？ |

> **参考**：有关根本原因分类、按位置的 CTR 基准、SERP 功能对 CTR 的影响、算法更新评估、跟踪配置最佳实践、关键字选择和分组策略以及数据解读指南，请参见 [references/tracking-setup-guide.md](./references/tracking-setup-guide.md)。

## 参考资料

- [Tracking Setup Guide](./references/tracking-setup-guide.md) — 配置最佳实践、设备/地点设置以及 SERP 功能跟踪设置

## 相关技能

- [keyword-research](../../research/keyword-research/) — 找到要跟踪的关键字
- [serp-analysis](../../research/serp-analysis/) — 理解 SERP 构成
- [alert-manager](../alert-manager/) — 设置排名警报
- [performance-reporter](../performance-reporter/) — 全面报告
- [memory-management](../../cross-cutting/memory-management/) — 在项目记忆中存储排名历史
