---
name: content-gap-analysis
version: "3.0.0"
description: |
  当用户要求“查找内容差距”、“我错过了什么”、“要涵盖的主题”、“内容机会”、“竞争对手写了哪些我没有写的内容”、“我错过了哪些主题”、“我的竞争对手涵盖了我缺乏的主题”或“我的内容盲点在哪里”时，应该使用此技能。通过查找竞争对手涵盖而您没有涵盖的主题和关键字来识别内容机会。揭示内容策略中未开发的内容潜力和战略差距。有关更广泛的竞争情报，请参阅竞争对手分析。对于一般关键字发现，请参阅关键字研究。
description_en: >-
  Use this skill when the user asks to "find content gaps," "what am I missing," "topics to cover," "content opportunities," "what have competitors written that I haven't," "what topics am I missing," "my competitors cover topics I lack," or "where are my content blind spots." Identify content opportunities by finding topics and keywords that competitors cover but you don't. Reveal untapped content potential and strategic gaps in your content strategy. For broader competitive intelligence, see competitor-analysis. For general keyword discovery, see keyword-research.
description_ar: >-
  يجب استخدام هذه المهارة عندما يطلب المستخدم "العثور على فجوات المحتوى" أو "ماذا فاتني" أو "المواضيع التي يجب تغطيتها" أو "فرص المحتوى" أو "ما الذي كتبه المنافسون ولم أكتبه" أو "ما المواضيع التي فاتتني" أو "منافسيّ يغطون مواضيع أفتقر إليها" أو "أين نقاط عمياء المحتوى لدي". تحديد فرص المحتوى من خلال إيجاد المواضيع والكلمات المفتاحية التي يغطيها المنافسون ولا تغطيها أنت. كشف الإمكانات غير المستغلة في استراتيجية المحتوى والفجوات الاستراتيجية. لاستخبارات تنافسية أوسع، راجع تحليل المنافسين. لاكتشاف الكلمات المفتاحية العام، راجع بحث الكلمات المفتاحية.
description_ms: >-
  Apabila pengguna meminta "cari jurang kandungan", "apa yang saya terlepas", "topik untuk diliputi", "peluang kandungan", "apa yang pesaing tulis tetapi saya tidak", "topik mana yang saya terlepas", "pesaing saya meliputi topik yang saya kurang" atau "di mana titik buta kandungan saya", gunakan Kemahiran ini. Kenal pasti peluang kandungan dengan mencari topik dan kata kunci yang diliputi pesaing tetapi tidak oleh anda. Dedahkan potensi kandungan belum diterokai dan jurang strategik dalam strategi kandungan anda. Untuk risikan persaingan lebih luas, rujuk analisis pesaing. Untuk penemuan kata kunci umum, rujuk penyelidikan kata kunci.
description_vi: >-
  Khi người dùng yêu cầu "tìm khoảng trống nội dung", "tôi đang thiếu gì", "chủ đề cần bao phủ", "cơ hội nội dung", "đối thủ đã viết những gì tôi chưa viết", "tôi đã bỏ lỡ những chủ đề nào", "đối thủ của tôi bao phủ những chủ đề tôi thiếu" hoặc "điểm mù nội dung của tôi ở đâu", hãy sử dụng Kỹ năng này. Xác định cơ hội nội dung bằng cách tìm các chủ đề và từ khóa mà đối thủ bao phủ còn bạn chưa bao phủ. Tiết lộ tiềm năng nội dung chưa khai thác và khoảng trống chiến lược trong chiến lược nội dung. Về thông tin cạnh tranh rộng hơn, hãy xem phân tích đối thủ. Đối với khám phá từ khóa tổng quát, hãy xem nghiên cứu từ khóa.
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
    - content gaps
    - content opportunities
    - topic analysis
    - content strategy
    - competitive content
    - content-gaps
    - topic-gaps
    - missing-content
    - content-opportunities
    - competitive-gap
    - topic-coverage
    - editorial-calendar
    - content-strategy
  triggers:
    - "find content gaps"
    - "what am I missing"
    - "topics to cover"
    - "content opportunities"
    - "what do competitors write about"
    - "untapped topics"
    - "content strategy gaps"
    - "what topics am I missing"
    - "they cover this but I don't"
    - "where are my content blind spots"
---

# Content Gap Analysis


> **[SEO & GEO Skills Library](https://skills.sh/aaron-he-zhu/seo-geo-claude-skills)** · 20 skills for SEO + GEO · Install all: `npx skills add aaron-he-zhu/seo-geo-claude-skills`

<details>
<summary>Browse all 20 skills</summary>

**Research** · [keyword-research](../keyword-research/) · [competitor-analysis](../competitor-analysis/) · [serp-analysis](../serp-analysis/) · **content-gap-analysis**

**Build** · [seo-content-writer](../../build/seo-content-writer/) · [geo-content-optimizer](../../build/geo-content-optimizer/) · [meta-tags-optimizer](../../build/meta-tags-optimizer/) · [schema-markup-generator](../../build/schema-markup-generator/)

**Optimize** · [on-page-seo-auditor](../../optimize/on-page-seo-auditor/) · [technical-seo-checker](../../optimize/technical-seo-checker/) · [internal-linking-optimizer](../../optimize/internal-linking-optimizer/) · [content-refresher](../../optimize/content-refresher/)

**Monitor** · [rank-tracker](../../monitor/rank-tracker/) · [backlink-analyzer](../../monitor/backlink-analyzer/) · [performance-reporter](../../monitor/performance-reporter/) · [alert-manager](../../monitor/alert-manager/)

**Cross-cutting** · [content-quality-auditor](../../cross-cutting/content-quality-auditor/) · [domain-authority-auditor](../../cross-cutting/domain-authority-auditor/) · [entity-optimizer](../../cross-cutting/entity-optimizer/) · [memory-management](../../cross-cutting/memory-management/)

</details>

Identifies content opportunities by analyzing gaps between a site's content and competitors'. Surfaces missing topics, untapped keywords, and content formats worth creating.

## When to Use This Skill

- Planning content strategy and editorial calendar
- Finding quick-win content opportunities
- Understanding where competitors outperform you
- Identifying underserved topics in your niche
- Expanding into adjacent topic areas
- Prioritizing content creation efforts
- Finding GEO opportunities competitors miss

## What This Skill Does

1. **Keyword Gap Analysis**: Finds keywords competitors rank for that you don't
2. **Topic Coverage Mapping**: Identifies topic areas needing more content
3. **Content Format Gaps**: Reveals missing content types (videos, tools, guides)
4. **Audience Need Mapping**: Matches gaps to audience journey stages
5. **GEO Opportunity Detection**: Finds AI-answerable topics you're missing
6. **Priority Scoring**: Ranks gaps by impact and effort
7. **Content Calendar Creation**: Plans gap-filling content schedule

## How to Use

### Basic Gap Analysis

```
Find content gaps between my site [URL] and [competitor URLs]
```

```
What content am I missing compared to my top 3 competitors?
```

### Topic-Specific Analysis

```
Find content gaps in [topic area] compared to industry leaders
```

```
What [content type] do competitors have that I don't?
```

### Audience-Focused

```
What content gaps exist for [audience segment] in my niche?
```

## Data Sources

> See [CONNECTORS.md](../../CONNECTORS.md) for tool category placeholders.

**With ~~SEO tool + ~~search console + ~~analytics + ~~AI monitor connected:**
Automatically pull your site's content inventory from ~~search console and ~~analytics (indexed pages, traffic per page, keywords ranking), competitor content data from ~~SEO tool (ranking keywords, top pages, backlink counts), and AI citation patterns from ~~AI monitor. Keyword overlap analysis and gap identification can be automated.

**With manual data only:**
Ask the user to provide:
1. Your site URL and content inventory (list of published content with topics)
2. Competitor URLs (3-5 sites)
3. Your current traffic and keyword performance (if available)
4. Known content strengths and weaknesses
5. Industry context and business goals

Proceed with the full analysis using provided data. Note in the output which metrics are from automated collection vs. user-provided data.

## Instructions

When a user requests content gap analysis:

1. **Define Analysis Scope**

   Clarify parameters:
   
   ```markdown
   ### Analysis Parameters
   
   **Your Site**: [URL]
   **Competitors to Analyze**: [URLs or "identify for me"]
   **Topic Focus**: [specific area or "all"]
   **Content Types**: [blogs, guides, tools, videos, or "all"]
   **Audience**: [target audience]
   **Business Goals**: [traffic, leads, authority, etc.]
   ```

2. **Audit Your Existing Content**

   Document total indexed pages, content by type and topic cluster, top performing content, and content strengths/weaknesses.

3. **Analyze Competitor Content**

   For each competitor: document content volume, monthly traffic, content distribution by type, topic coverage vs. yours, and unique content they have.

4. **Identify Keyword Gaps**

   Find keywords competitors rank for that you do not. Categorize into High Priority (high volume, achievable difficulty), Quick Wins (lower volume, low difficulty), and Long-term (high volume, high difficulty). Include keyword overlap analysis.

5. **Map Topic Gaps**

   Create a topic coverage comparison matrix across all competitors. For each missing topic cluster, document business relevance, competitor coverage, opportunity size, sub-topics, and recommended pillar/cluster approach.

6. **Identify Content Format Gaps**

   Compare format distribution (guides, tutorials, comparisons, case studies, tools, templates, video, infographics, research) against competitors and industry averages. For each gap, assess effort and expected impact.

7. **Analyze GEO/AI Gaps**

   Identify topics where competitors get AI citations but you do not. Document missing Q&A content, definition/explanation content, and comparison content. Score each by traditional SEO value and GEO value.

8. **Map to Audience Journey**

   Compare funnel stage coverage (Awareness, Consideration, Decision, Retention) against competitor averages. Detail specific gaps at each stage.

9. **Prioritize and Create Action Plan**

   Produce a final report with: Executive Summary, Prioritized Gap List (Tier 1 Quick Wins, Tier 2 Strategic Builds, Tier 3 Long-term), Content Calendar, and Success Metrics.

   > **Reference**: See [references/analysis-templates.md](./references/analysis-templates.md) for detailed templates for each step.

## Validation Checkpoints

### Input Validation
- [ ] Your content inventory is complete or representative sample provided
- [ ] Competitor URLs identified (minimum 2-3 competitors)
- [ ] Analysis scope defined (specific topics or comprehensive)
- [ ] Business goals and priorities clarified

### Output Validation
- [ ] Every recommendation cites specific data points (not generic advice)
- [ ] Gap analysis compares like-to-like content (topic clusters to topic clusters)
- [ ] Priority scoring based on measurable criteria (volume, difficulty, business fit)
- [ ] Content calendar maps gaps to realistic timeframes
- [ ] Source of each data point clearly stated (~~SEO tool data, ~~analytics data, ~~AI monitor data, user-provided, or estimated)

## Example

> **Reference**: See [references/example-report.md](./references/example-report.md) for a complete example analyzing SaaS marketing blog gaps vs. HubSpot and Drift.

## Advanced Analysis

### Competitive Cluster Comparison

```
Compare our topic cluster coverage for [topic] vs top 5 competitors
```

### Temporal Gap Analysis

```
What content have competitors published in the last 6 months that we haven't covered?
```

### Intent-Based Gaps

```
Find gaps in our [commercial/informational] intent content
```

## Tips for Success

1. **Focus on actionable gaps** - Not all gaps are worth filling
2. **Consider your resources** - Prioritize based on ability to execute
3. **Quality over quantity** - Better to fill 5 gaps well than 20 poorly
4. **Track what works** - Measure gap-filling success
5. **Update regularly** - Gaps change as competitors publish
6. **Include GEO opportunities** - Don't just optimize for traditional search


## Reference Materials

- [Analysis Templates](./references/analysis-templates.md) — Detailed templates for each analysis step (inventory, competitor content, keyword gaps, topic gaps, format gaps, GEO gaps, journey, prioritized report)
- [Gap Analysis Frameworks](./references/gap-analysis-frameworks.md) — Content audit matrices, funnel mapping, and gap prioritization scoring methodologies
- [Example Report](./references/example-report.md) — Complete example analyzing SaaS marketing blog gaps vs. HubSpot and Drift

## Related Skills

- [keyword-research](../keyword-research/) — Deep-dive on gap keywords
- [competitor-analysis](../competitor-analysis/) — Understand competitor strategies
- [seo-content-writer](../../build/seo-content-writer/) — Create gap-filling content
- [content-refresher](../../optimize/content-refresher/) — Refresh existing content to fill identified gaps
- [internal-linking-optimizer](../../optimize/internal-linking-optimizer/) — Identify and fix internal linking gaps
- [backlink-analyzer](../../monitor/backlink-analyzer/) — Analyze link gap opportunities
- [memory-management](../../cross-cutting/memory-management/) — Track content gaps over time

