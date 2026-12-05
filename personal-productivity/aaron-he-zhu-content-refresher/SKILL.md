---
name: content-refresher
version: "3.0.0"
description: |
  当用户要求“更新旧内容”、“刷新内容”、“内容已过时”、“改善下降的排名”、“恢复旧的博客文章”、“这篇文章已过时”、“此页面的流量正在下降”或“本文的排名下降”时，应该使用此技能。识别并更新过时的内容以恢复和提高搜索排名。分析内容新鲜度、添加新信息、更新统计数据并针对当前 SEO 和 GEO 最佳实践进行优化。要从头开始编写新内容，请参阅 seo-content-writer。对于无需重写的审核，请参阅 on-page-seo-auditor。
description_en: >-
  Use this skill when the user asks to "update old content," "refresh content," "content is outdated," "improve declining rankings," "revive an old blog post," "this article is stale," "traffic to this page is dropping," or "this article's rankings are falling." Identify and update outdated content to restore and improve search rankings. Analyze content freshness, add new information, update statistics, and optimize for current SEO and GEO best practices. To write new content from scratch, see seo-content-writer. For audits without rewriting, see on-page-seo-auditor.
description_ar: >-
  يجب استخدام هذه المهارة عندما يطلب المستخدم "تحديث المحتوى القديم" أو "تحديث المحتوى" أو "المحتوى قديم" أو "تحسين الترتيب المتراجع" أو "استعادة مقالة مدونة قديمة" أو "هذه المقالة قديمة" أو "حركة المرور لهذه الصفحة تتراجع" أو "ترتيب هذه المقالة يتراجع". تحديد وتحديث المحتوى القديم لاستعادة وتحسين ترتيب البحث. تحليل حداثة المحتوى وإضافة معلومات جديدة وتحديث الإحصاءات والتحسين وفق أفضل ممارسات SEO وGEO الحالية. لكتابة محتوى جديد من الصفر، راجع seo-content-writer. للمراجعة دون إعادة كتابة، راجع on-page-seo-auditor.
description_ms: >-
  Apabila pengguna meminta "kemas kini kandungan lama", "segarkan kandungan", "kandungan sudah lapuk", "tingkatkan kedudukan yang menurun", "pulihkan catatan blog lama", "artikel ini sudah lapuk", "trafik halaman ini menurun" atau "kedudukan artikel ini menurun", gunakan Kemahiran ini. Kenal pasti dan kemas kini kandungan lapuk untuk memulihkan dan meningkatkan kedudukan carian. Analisis kesegaran kandungan, tambah maklumat baharu, kemas kini statistik dan optimumkan mengikut amalan terbaik SEO dan GEO semasa. Untuk menulis kandungan baharu dari awal, rujuk seo-content-writer. Untuk semakan tanpa penulisan semula, rujuk on-page-seo-auditor.
description_vi: >-
  Khi người dùng yêu cầu "cập nhật nội dung cũ", "làm mới nội dung", "nội dung đã lỗi thời", "cải thiện thứ hạng đang giảm", "khôi phục bài blog cũ", "bài viết này đã lỗi thời", "lưu lượng truy cập của trang này đang giảm" hoặc "thứ hạng của bài viết này đang giảm", hãy sử dụng Kỹ năng này. Xác định và cập nhật nội dung lỗi thời để khôi phục và cải thiện thứ hạng tìm kiếm. Phân tích độ mới của nội dung, thêm thông tin mới, cập nhật số liệu thống kê và tối ưu hóa theo thực tiễn tốt nhất hiện tại về SEO và GEO. Để viết nội dung mới từ đầu, hãy xem seo-content-writer. Đối với đánh giá không cần viết lại, hãy xem on-page-seo-auditor.
license: Apache-2.0
compatibility: "Claude Code ≥1.0, skills.sh marketplace, ClawHub marketplace, Vercel Labs skills ecosystem. No system packages required. Optional: MCP network access for SEO tool integrations."
metadata:
  author: aaron-he-zhu
  version: "3.0.0"
  geo-relevance: "medium"
  tags:
    - seo
    - geo
    - content refresh
    - content update
    - outdated content
    - content decay
    - ranking recovery
    - content optimization
    - content-update
    - content-decay
    - evergreen-content
    - content-freshness
    - content-revival
    - refresh-content
    - update-statistics
    - republishing
    - content-lifecycle
  triggers:
    - "update old content"
    - "refresh content"
    - "content is outdated"
    - "improve declining rankings"
    - "revive old blog posts"
    - "content decay"
    - "ranking dropped"
    - "this post is outdated"
    - "traffic is declining on this page"
    - "rankings dropped for this article"
---

# Content Refresher


> **[SEO & GEO Skills Library](https://skills.sh/aaron-he-zhu/seo-geo-claude-skills)** · 20 skills for SEO + GEO · Install all: `npx skills add aaron-he-zhu/seo-geo-claude-skills`

<details>
<summary>Browse all 20 skills</summary>

**Research** · [keyword-research](../../research/keyword-research/) · [competitor-analysis](../../research/competitor-analysis/) · [serp-analysis](../../research/serp-analysis/) · [content-gap-analysis](../../research/content-gap-analysis/)

**Build** · [seo-content-writer](../../build/seo-content-writer/) · [geo-content-optimizer](../../build/geo-content-optimizer/) · [meta-tags-optimizer](../../build/meta-tags-optimizer/) · [schema-markup-generator](../../build/schema-markup-generator/)

**Optimize** · [on-page-seo-auditor](../on-page-seo-auditor/) · [technical-seo-checker](../technical-seo-checker/) · [internal-linking-optimizer](../internal-linking-optimizer/) · **content-refresher**

**Monitor** · [rank-tracker](../../monitor/rank-tracker/) · [backlink-analyzer](../../monitor/backlink-analyzer/) · [performance-reporter](../../monitor/performance-reporter/) · [alert-manager](../../monitor/alert-manager/)

**Cross-cutting** · [content-quality-auditor](../../cross-cutting/content-quality-auditor/) · [domain-authority-auditor](../../cross-cutting/domain-authority-auditor/) · [entity-optimizer](../../cross-cutting/entity-optimizer/) · [memory-management](../../cross-cutting/memory-management/)

</details>

This skill helps identify and revitalize outdated content to reclaim lost rankings and traffic. It analyzes content freshness, identifies update opportunities, and guides the refresh process for maximum SEO and GEO impact.

## When to Use This Skill

- Content has lost rankings or traffic over time
- Statistics and information are outdated
- Competitors have published better content
- Content needs updating for a new year
- Industry changes require content updates
- Adding new sections to existing content
- Converting old content for GEO optimization

## What This Skill Does

1. **Freshness Analysis**: Identifies outdated content needing updates
2. **Performance Tracking**: Finds content with declining traffic
3. **Gap Identification**: Spots missing information competitors have
4. **Update Prioritization**: Ranks content by refresh potential
5. **Refresh Recommendations**: Provides specific update guidance
6. **GEO Enhancement**: Updates content for AI citation potential
7. **Republishing Strategy**: Advises on date and promotion tactics

## How to Use

### Identify Content to Refresh

```
Find content on [domain] that needs refreshing
```

```
Which of my blog posts have lost the most traffic?
```

### Refresh Specific Content

```
Refresh this article for [current year]: [URL/content]
```

```
Update this content to outrank [competitor URL]: [your URL]
```

### Content Refresh Strategy

```
Create a content refresh strategy for [domain/topic]
```

## Data Sources

> See [CONNECTORS.md](../../CONNECTORS.md) for tool category placeholders.

**With ~~analytics + ~~search console + ~~SEO tool connected:**
Claude can automatically pull historical traffic trends from ~~analytics, fetch impression and ranking data from ~~search console, retrieve keyword position history from ~~SEO tool, and identify content with declining performance. This enables data-driven refresh prioritization.

**With manual data only:**
Ask the user to provide:
1. Traffic data or screenshots showing performance trends
2. Ranking screenshots or history for key pages
3. Content publish dates and last update dates
4. List of pages the user suspects need refreshing

Proceed with the analysis using provided data. Note in the output which findings are from automated data vs. manual review.

## Instructions

When a user requests content refresh help:

1. **CORE-EEAT Quick Score — Identify Weak Dimensions**

   Before refreshing, run a quick CORE-EEAT assessment to focus effort on the weakest areas. Reference: [CORE-EEAT Benchmark](../../references/core-eeat-benchmark.md)

   ```markdown
   ### CORE-EEAT Quick Assessment

   **Content**: [title or URL]
   **Content Type**: [type]

   Rapidly score each dimension (estimate 0-100):

   | Dimension | Quick Score | Key Weakness | Refresh Priority |
   |-----------|-----------|--------------|-----------------|
   | C — Contextual Clarity | [X]/100 | [main issue] | 🔴/🟡/🟢 |
   | O — Organization | [X]/100 | [main issue] | 🔴/🟡/🟢 |
   | R — Referenceability | [X]/100 | [main issue] | 🔴/🟡/🟢 |
   | E — Exclusivity | [X]/100 | [main issue] | 🔴/🟡/🟢 |
   | Exp — Experience | [X]/100 | [main issue] | 🔴/🟡/🟢 |
   | Ept — Expertise | [X]/100 | [main issue] | 🔴/🟡/🟢 |
   | A — Authority | [X]/100 | [main issue] | 🔴/🟡/🟢 |
   | T — Trust | [X]/100 | [main issue] | 🔴/🟡/🟢 |

   **Weakest Dimensions** (focus refresh here):
   1. [Dimension] — [what needs fixing]
   2. [Dimension] — [what needs fixing]

   **Refresh Strategy**: Focus on 🔴 dimensions first, then 🟡.

   _For full 80-item audit, use [content-quality-auditor](../../cross-cutting/content-quality-auditor/)_
   ```

2. **Identify Content Refresh Candidates**

   ```markdown
   ## Content Refresh Analysis
   
   ### Refresh Candidate Identification
   
   **Criteria for Content Refresh**:
   - Published more than 6 months ago
   - Contains dated information (years, statistics)
   - Declining traffic trend
   - Lost keyword rankings
   - Outdated references or broken links
   - Missing topics competitors now cover
   - No GEO optimization
   
   ### Content Audit Results
   
   | Content | Published | Last Updated | Traffic Trend | Priority |
   |---------|-----------|--------------|---------------|----------|
   | [Title 1] | [date] | [date] | ↓ -45% | 🔴 High |
   | [Title 2] | [date] | Never | ↓ -30% | 🔴 High |
   | [Title 3] | [date] | [date] | ↓ -20% | 🟡 Medium |
   | [Title 4] | [date] | [date] | → 0% | 🟡 Medium |
   
   ### Refresh Prioritization Matrix
   
   ```
   High Traffic + High Decline = 🔴 Refresh Immediately
   High Traffic + Low Decline = 🟡 Schedule Refresh
   Low Traffic + High Decline = 🟡 Evaluate & Decide
   Low Traffic + Low Decline = 🟢 Low Priority
   ```
   ```

3. **Analyze Individual Content for Refresh**

   ```markdown
   ## Content Refresh Analysis: [Title]
   
   **URL**: [URL]
   **Published**: [date]
   **Last Updated**: [date]
   **Word Count**: [X]
   
   ### Performance Metrics
   
   | Metric | 6 Mo Ago | Current | Change |
   |--------|----------|---------|--------|
   | Organic Traffic | [X]/mo | [X]/mo | [+/-X]% |
   | Avg Position | [X] | [X] | [+/-X] |
   | Impressions | [X] | [X] | [+/-X]% |
   | CTR | [X]% | [X]% | [+/-X]% |
   
   ### Keywords Analysis
   
   | Keyword | Old Position | Current Position | Change |
   |---------|--------------|------------------|--------|
   | [kw 1] | [X] | [X] | ↓ [X] |
   | [kw 2] | [X] | [X] | ↓ [X] |
   | [kw 3] | [X] | [X] | ↓ [X] |
   
   ### Why This Content Needs Refresh
   
   1. **Outdated information**: [specific examples]
   2. **Competitive gap**: [what competitors added]
   3. **Missing topics**: [new subtopics to cover]
   4. **SEO issues**: [current optimization problems]
   5. **GEO potential**: [AI citation opportunities]
   ```

4. **Identify Specific Updates Needed**

   ```markdown
   ## Refresh Requirements
   
   ### Outdated Elements
   
   | Element | Current | Update Needed |
   |---------|---------|---------------|
   | Year references | "[old year]" | Update to [current year] |
   | Statistics | "[old stat]" | Find current data |
   | Tool mentions | "[old tool]" | Add newer tools |
   | Links | [X] broken | Fix or replace |
   | Screenshots | Outdated UI | Recapture |
   
   ### Missing Information
   
   **Topics competitors now cover that you don't**:
   
   | Topic | Competitor Coverage | Words Needed | Priority |
   |-------|---------------------|--------------|----------|
   | [Topic 1] | 3/5 competitors | ~300 words | High |
   | [Topic 2] | 2/5 competitors | ~200 words | Medium |
   | [Topic 3] | 4/5 competitors | ~400 words | High |
   
   ### SEO Updates Needed
   
   - [ ] Update title tag with current year
   - [ ] Refresh meta description
   - [ ] Add new H2 sections for [topics]
   - [ ] Update internal links to newer content
   - [ ] Add FAQ section for featured snippets
   - [ ] Refresh images and add new alt text
   
   ### GEO Updates Needed
   
   - [ ] Add clear definition at start
   - [ ] Include quotable statistics with sources
   - [ ] Add Q&A formatted sections
   - [ ] Update sources with current citations
   - [ ] Create standalone factual statements
   ```

5. **Create Refresh Plan** — Structural changes, content additions, statistics/links/images to update

   > **Reference**: See [references/refresh-templates.md](./references/refresh-templates.md) for the full refresh plan template (Step 5).

6. **Write Refresh Content** — Updated introduction, new sections, refreshed statistics, new FAQ section

   > **Reference**: See [references/refresh-templates.md](./references/refresh-templates.md) for the refresh content writing template (Step 6).

7. **Optimize for GEO During Refresh** — Clear definitions, quotable statements, Q&A sections, updated citations

   > **Reference**: See [references/refresh-templates.md](./references/refresh-templates.md) for the GEO enhancement template (Step 7).

8. **Generate Republishing Strategy** — Date strategy (update/add "last updated"/keep original), technical implementation, promotion plan

   > **Reference**: See [references/refresh-templates.md](./references/refresh-templates.md) for the republishing strategy template (Step 8).

9. **Create Refresh Report** — Summary of changes, updates completed, expected outcomes, next review date

   > **Reference**: See [references/refresh-templates.md](./references/refresh-templates.md) for the refresh report template (Step 9).

## Validation Checkpoints

### Input Validation
- [ ] Target content URL or title clearly identified
- [ ] Historical performance data available (traffic trends, rankings)
- [ ] Content publish/update dates known
- [ ] If comparing to competitors, competitor URLs provided

### Output Validation
- [ ] Every recommendation cites specific data points (not generic advice)
- [ ] Outdated elements identified with specific examples and replacement data
- [ ] All suggested additions include word counts and section locations
- [ ] Source of each data point clearly stated (~~analytics data, ~~search console, ~~SEO tool, user-provided, or estimated)

## Example

> **Reference**: See [references/refresh-example.md](./references/refresh-example.md) for a full worked example (cloud hosting refresh) and the comprehensive content refresh checklist.

## Tips for Success

1. **Prioritize by ROI** - Refresh high-potential content first
2. **Don't just add dates** - Make substantial improvements
3. **Beat competitors** - Add what they have and more
4. **Track results** - Monitor ranking changes post-refresh
5. **Schedule regular audits** - Check content health quarterly
6. **Optimize for GEO** - Every refresh is a GEO opportunity

> **Reference data**: For content decay signal taxonomy, lifecycle stages, refresh vs. rewrite decision framework, and update strategy by content type, see [references/content-decay-signals.md](./references/content-decay-signals.md).

## Reference Materials

- [Content Decay Signals](./references/content-decay-signals.md) — Decay indicators, lifecycle stages, and refresh triggers by content type
- [Refresh Templates](./references/refresh-templates.md) — Detailed output templates for steps 5-9 (refresh plan, content writing, GEO enhancement, republishing, report)
- [Refresh Example & Checklist](./references/refresh-example.md) — Full worked example and pre/post-refresh checklist

## Related Skills

- [content-gap-analysis](../../research/content-gap-analysis/) — Find what to add
- [seo-content-writer](../../build/seo-content-writer/) — Write new sections
- [geo-content-optimizer](../../build/geo-content-optimizer/) — Enhance for AI
- [on-page-seo-auditor](../on-page-seo-auditor/) — Audit refreshed content
- [content-quality-auditor](../../cross-cutting/content-quality-auditor/) — Full 80-item CORE-EEAT audit

---

## 中文说明

# 内容刷新器（Content Refresher）


> **[SEO 与 GEO 技能库](https://skills.sh/aaron-he-zhu/seo-geo-claude-skills)** · 20 个用于 SEO + GEO 的技能 · 全部安装：`npx skills add aaron-he-zhu/seo-geo-claude-skills`

<details>
<summary>浏览全部 20 个技能</summary>

**研究** · [keyword-research](../../research/keyword-research/) · [competitor-analysis](../../research/competitor-analysis/) · [serp-analysis](../../research/serp-analysis/) · [content-gap-analysis](../../research/content-gap-analysis/)

**构建** · [seo-content-writer](../../build/seo-content-writer/) · [geo-content-optimizer](../../build/geo-content-optimizer/) · [meta-tags-optimizer](../../build/meta-tags-optimizer/) · [schema-markup-generator](../../build/schema-markup-generator/)

**优化** · [on-page-seo-auditor](../on-page-seo-auditor/) · [technical-seo-checker](../technical-seo-checker/) · [internal-linking-optimizer](../internal-linking-optimizer/) · **content-refresher**

**监控** · [rank-tracker](../../monitor/rank-tracker/) · [backlink-analyzer](../../monitor/backlink-analyzer/) · [performance-reporter](../../monitor/performance-reporter/) · [alert-manager](../../monitor/alert-manager/)

**横切关注** · [content-quality-auditor](../../cross-cutting/content-quality-auditor/) · [domain-authority-auditor](../../cross-cutting/domain-authority-auditor/) · [entity-optimizer](../../cross-cutting/entity-optimizer/) · [memory-management](../../cross-cutting/memory-management/)

</details>

本技能帮助识别并重振过时内容，以夺回流失的排名与流量。它会分析内容新鲜度、识别更新机会，并指导刷新流程，以实现最大的 SEO 与 GEO 收益。

## 何时使用本技能

- 内容随时间推移失去了排名或流量
- 统计数据与信息已过时
- 竞争对手发布了更优质的内容
- 内容需要针对新的一年进行更新
- 行业变化要求更新内容
- 为现有内容新增章节
- 将旧内容改造为 GEO 优化版本

## 本技能的功能

1. **新鲜度分析**：识别需要更新的过时内容
2. **表现追踪**：找出流量下降的内容
3. **缺口识别**：发现竞争对手拥有而你缺失的信息
4. **更新优先级排序**：按刷新潜力对内容排序
5. **刷新建议**：提供具体的更新指导
6. **GEO 增强**：更新内容以提升被 AI 引用的潜力
7. **重新发布策略**：就日期与推广策略提供建议

## 如何使用

### 识别需刷新的内容

```
Find content on [domain] that needs refreshing
```

```
Which of my blog posts have lost the most traffic?
```

### 刷新特定内容

```
Refresh this article for [current year]: [URL/content]
```

```
Update this content to outrank [competitor URL]: [your URL]
```

### 内容刷新策略

```
Create a content refresh strategy for [domain/topic]
```

## 数据源

> 工具类别占位符请参见 [CONNECTORS.md](../../CONNECTORS.md)。

**连接了 ~~analytics + ~~search console + ~~SEO tool 时：**
Claude 可以自动从 ~~analytics 拉取历史流量趋势、从 ~~search console 获取展示量与排名数据、从 ~~SEO tool 检索关键词排名历史，并识别表现下滑的内容。这使得基于数据驱动的刷新优先级排序成为可能。

**仅有手动数据时：**
请用户提供：
1. 显示表现趋势的流量数据或截图
2. 关键页面的排名截图或历史记录
3. 内容的发布日期与最后更新日期
4. 用户怀疑需要刷新的页面列表

使用所提供的数据进行分析。在输出中注明哪些发现来自自动化数据、哪些来自手动审查。

## 操作说明

当用户请求内容刷新帮助时：

1. **CORE-EEAT 快速评分 — 识别薄弱维度**

   在刷新前，先运行一次快速的 CORE-EEAT 评估，将精力集中在最薄弱的领域。参考：[CORE-EEAT Benchmark](../../references/core-eeat-benchmark.md)

   ```markdown
   ### CORE-EEAT Quick Assessment

   **Content**: [title or URL]
   **Content Type**: [type]

   Rapidly score each dimension (estimate 0-100):

   | Dimension | Quick Score | Key Weakness | Refresh Priority |
   |-----------|-----------|--------------|-----------------|
   | C — Contextual Clarity | [X]/100 | [main issue] | 🔴/🟡/🟢 |
   | O — Organization | [X]/100 | [main issue] | 🔴/🟡/🟢 |
   | R — Referenceability | [X]/100 | [main issue] | 🔴/🟡/🟢 |
   | E — Exclusivity | [X]/100 | [main issue] | 🔴/🟡/🟢 |
   | Exp — Experience | [X]/100 | [main issue] | 🔴/🟡/🟢 |
   | Ept — Expertise | [X]/100 | [main issue] | 🔴/🟡/🟢 |
   | A — Authority | [X]/100 | [main issue] | 🔴/🟡/🟢 |
   | T — Trust | [X]/100 | [main issue] | 🔴/🟡/🟢 |

   **Weakest Dimensions** (focus refresh here):
   1. [Dimension] — [what needs fixing]
   2. [Dimension] — [what needs fixing]

   **Refresh Strategy**: Focus on 🔴 dimensions first, then 🟡.

   _For full 80-item audit, use [content-quality-auditor](../../cross-cutting/content-quality-auditor/)_
   ```

2. **识别内容刷新候选**

   ```markdown
   ## Content Refresh Analysis
   
   ### Refresh Candidate Identification
   
   **Criteria for Content Refresh**:
   - Published more than 6 months ago
   - Contains dated information (years, statistics)
   - Declining traffic trend
   - Lost keyword rankings
   - Outdated references or broken links
   - Missing topics competitors now cover
   - No GEO optimization
   
   ### Content Audit Results
   
   | Content | Published | Last Updated | Traffic Trend | Priority |
   |---------|-----------|--------------|---------------|----------|
   | [Title 1] | [date] | [date] | ↓ -45% | 🔴 High |
   | [Title 2] | [date] | Never | ↓ -30% | 🔴 High |
   | [Title 3] | [date] | [date] | ↓ -20% | 🟡 Medium |
   | [Title 4] | [date] | [date] | → 0% | 🟡 Medium |
   
   ### Refresh Prioritization Matrix
   
   ```
   High Traffic + High Decline = 🔴 Refresh Immediately
   High Traffic + Low Decline = 🟡 Schedule Refresh
   Low Traffic + High Decline = 🟡 Evaluate & Decide
   Low Traffic + Low Decline = 🟢 Low Priority
   ```
   ```

3. **分析单篇内容以进行刷新**

   ```markdown
   ## Content Refresh Analysis: [Title]
   
   **URL**: [URL]
   **Published**: [date]
   **Last Updated**: [date]
   **Word Count**: [X]
   
   ### Performance Metrics
   
   | Metric | 6 Mo Ago | Current | Change |
   |--------|----------|---------|--------|
   | Organic Traffic | [X]/mo | [X]/mo | [+/-X]% |
   | Avg Position | [X] | [X] | [+/-X] |
   | Impressions | [X] | [X] | [+/-X]% |
   | CTR | [X]% | [X]% | [+/-X]% |
   
   ### Keywords Analysis
   
   | Keyword | Old Position | Current Position | Change |
   |---------|--------------|------------------|--------|
   | [kw 1] | [X] | [X] | ↓ [X] |
   | [kw 2] | [X] | [X] | ↓ [X] |
   | [kw 3] | [X] | [X] | ↓ [X] |
   
   ### Why This Content Needs Refresh
   
   1. **Outdated information**: [specific examples]
   2. **Competitive gap**: [what competitors added]
   3. **Missing topics**: [new subtopics to cover]
   4. **SEO issues**: [current optimization problems]
   5. **GEO potential**: [AI citation opportunities]
   ```

4. **识别所需的具体更新**

   ```markdown
   ## Refresh Requirements
   
   ### Outdated Elements
   
   | Element | Current | Update Needed |
   |---------|---------|---------------|
   | Year references | "[old year]" | Update to [current year] |
   | Statistics | "[old stat]" | Find current data |
   | Tool mentions | "[old tool]" | Add newer tools |
   | Links | [X] broken | Fix or replace |
   | Screenshots | Outdated UI | Recapture |
   
   ### Missing Information
   
   **Topics competitors now cover that you don't**:
   
   | Topic | Competitor Coverage | Words Needed | Priority |
   |-------|---------------------|--------------|----------|
   | [Topic 1] | 3/5 competitors | ~300 words | High |
   | [Topic 2] | 2/5 competitors | ~200 words | Medium |
   | [Topic 3] | 4/5 competitors | ~400 words | High |
   
   ### SEO Updates Needed
   
   - [ ] Update title tag with current year
   - [ ] Refresh meta description
   - [ ] Add new H2 sections for [topics]
   - [ ] Update internal links to newer content
   - [ ] Add FAQ section for featured snippets
   - [ ] Refresh images and add new alt text
   
   ### GEO Updates Needed
   
   - [ ] Add clear definition at start
   - [ ] Include quotable statistics with sources
   - [ ] Add Q&A formatted sections
   - [ ] Update sources with current citations
   - [ ] Create standalone factual statements
   ```

5. **制定刷新计划** — 结构调整、内容补充、需更新的统计数据/链接/图片

   > **参考**：完整的刷新计划模板（步骤 5）参见 [references/refresh-templates.md](./references/refresh-templates.md)。

6. **撰写刷新内容** — 更新后的引言、新章节、刷新后的统计数据、新的 FAQ 章节

   > **参考**：刷新内容撰写模板（步骤 6）参见 [references/refresh-templates.md](./references/refresh-templates.md)。

7. **刷新过程中针对 GEO 优化** — 清晰定义、可引用陈述、Q&A 章节、更新引用来源

   > **参考**：GEO 增强模板（步骤 7）参见 [references/refresh-templates.md](./references/refresh-templates.md)。

8. **生成重新发布策略** — 日期策略（更新/添加"最后更新"/保留原始日期）、技术实现、推广计划

   > **参考**：重新发布策略模板（步骤 8）参见 [references/refresh-templates.md](./references/refresh-templates.md)。

9. **创建刷新报告** — 变更摘要、已完成的更新、预期成果、下次审查日期

   > **参考**：刷新报告模板（步骤 9）参见 [references/refresh-templates.md](./references/refresh-templates.md)。

## 验证检查点

### 输入验证
- [ ] 明确识别目标内容的 URL 或标题
- [ ] 拥有历史表现数据（流量趋势、排名）
- [ ] 已知内容的发布/更新日期
- [ ] 若与竞争对手对比，已提供竞争对手 URL

### 输出验证
- [ ] 每条建议都引用具体数据点（而非泛泛之谈）
- [ ] 过时元素均有具体示例与替换数据
- [ ] 所有建议补充内容均包含字数与章节位置
- [ ] 明确说明每个数据点的来源（~~analytics 数据、~~search console、~~SEO tool、用户提供或估算）

## 示例

> **参考**：完整的实操示例（云托管刷新）以及全面的内容刷新清单参见 [references/refresh-example.md](./references/refresh-example.md)。

## 成功要诀

1. **按 ROI 排序优先级** - 优先刷新高潜力内容
2. **不要只是更新日期** - 做出实质性改进
3. **超越竞争对手** - 补齐他们拥有的内容并更进一步
4. **追踪结果** - 监控刷新后的排名变化
5. **安排定期审查** - 每季度检查内容健康状况
6. **针对 GEO 优化** - 每次刷新都是一次 GEO 机会

> **参考数据**：关于内容衰退信号分类、生命周期阶段、刷新与重写的决策框架，以及按内容类型划分的更新策略，参见 [references/content-decay-signals.md](./references/content-decay-signals.md)。

## 参考资料

- [Content Decay Signals](./references/content-decay-signals.md) — 衰退指标、生命周期阶段，以及按内容类型划分的刷新触发条件
- [Refresh Templates](./references/refresh-templates.md) — 步骤 5-9 的详细输出模板（刷新计划、内容撰写、GEO 增强、重新发布、报告）
- [Refresh Example & Checklist](./references/refresh-example.md) — 完整实操示例及刷新前/后清单

## 相关技能

- [content-gap-analysis](../../research/content-gap-analysis/) — 找出需要补充的内容
- [seo-content-writer](../../build/seo-content-writer/) — 撰写新章节
- [geo-content-optimizer](../../build/geo-content-optimizer/) — 为 AI 增强内容
- [on-page-seo-auditor](../on-page-seo-auditor/) — 审核刷新后的内容
- [content-quality-auditor](../../cross-cutting/content-quality-auditor/) — 完整的 80 项 CORE-EEAT 审核

