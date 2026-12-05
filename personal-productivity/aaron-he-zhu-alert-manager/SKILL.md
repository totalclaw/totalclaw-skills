---
name: alert-manager
version: "3.0.0"
description: |
  当用户要求“设置 SEO 警报”、“监控排名”、“排名下降时通知我”、“流量警报”、“观察竞争对手的变化”、“如果排名下降时提醒我”、“通知我流量变化”或“观察我的关键字变化”时，应该使用此技能。设置和管理关键 SEO 和 GEO 指标的警报，包括排名下降、流量变化、技术问题和竞争对手动向。实现主动监控和快速响应问题。有关详细的排名分析，请参阅排名跟踪器。有关综合报告，请参阅绩效报告者。
description_en: >-
  Use this skill when the user asks to "set up SEO alerts," "monitor rankings," "notify me when rankings drop," "traffic alerts," "watch competitor changes," "alert me if rankings drop," "notify me of traffic changes," or "watch my keyword changes." Set up and manage alerts for key SEO and GEO metrics, including ranking drops, traffic changes, technical issues, and competitor movements. Enable proactive monitoring and rapid response to issues. For detailed ranking analysis, see rank-tracker. For comprehensive reporting, see performance-reporter.
description_ar: >-
  يجب استخدام هذه المهارة عندما يطلب المستخدم "إعداد تنبيهات SEO" أو "مراقبة الترتيب" أو "أبلغني عند تراجع الترتيب" أو "تنبيهات حركة المرور" أو "راقب تغييرات المنافسين" أو "نبّهني إذا تراجع الترتيب" أو "أبلغني بتغيرات حركة المرور" أو "راقب تغيرات كلماتي المفتاحية". إعداد وإدارة تنبيهات لمقاييس SEO وGEO الرئيسية، بما في ذلك تراجع الترتيب وتغيرات حركة المرور والمشكلات التقنية وتححركات المنافسين. تحقيق مراقبة استباقية واستجابة سريعة للمشكلات. لتحليل الترتيب المفصل، راجع متتبع الترتيب. للتقارير الشاملة، راجع مُعدّ تقارير الأداء.
description_ms: >-
  Apabila pengguna meminta "Tetapan amaran SEO", "pantau kedudukan", "beritahu saya apabila kedudukan menurun", "amaran trafik", "perhatikan perubahan pesaing", "ingatkan saya jika kedudukan menurun", "beritahu saya perubahan trafik" atau "perhatikan perubahan kata kunci saya", gunakan Kemahiran ini. Tetapan dan urus amaran untuk metrik SEO dan GEO utama termasuk penurunan kedudukan, perubahan trafik, isu teknikal dan pergerakan pesaing. Laksanakan pemantauan proaktif dan respons pantas terhadap isu. Untuk analisis kedudukan terperinci, rujuk penjejak kedudukan. Untuk laporan menyeluruh, rujuk pelapor prestasi.
description_vi: >-
  Khi người dùng yêu cầu "Cài đặt cảnh báo SEO", "giám sát thứ hạng", "thông báo cho tôi khi thứ hạng giảm", "cảnh báo lưu lượng truy cập", "theo dõi thay đổi của đối thủ", "nhắc tôi nếu thứ hạng giảm", "thông báo cho tôi về thay đổi lưu lượng truy cập" hoặc "theo dõi thay đổi từ khóa của tôi", hãy sử dụng Kỹ năng này. Cài đặt và quản lý cảnh báo cho các chỉ số SEO và GEO quan trọng, bao gồm giảm thứ hạng, thay đổi lưu lượng truy cập, vấn đề kỹ thuật và động thái của đối thủ. Thực hiện giám sát chủ động và phản hồi nhanh vấn đề. Về phân tích thứ hạng chi tiết, hãy xem trình theo dõi thứ hạng. Về báo cáo toàn diện, hãy xem trình báo cáo hiệu suất.
license: Apache-2.0
compatibility: "Claude Code ≥1.0, skills.sh marketplace, ClawHub marketplace, Vercel Labs skills ecosystem. No system packages required. Optional: MCP network access for SEO tool integrations."
metadata:
  openclaw:
    requires:
      env: []
      bins: []
    primaryEnv: AMPLITUDE_API_KEY
  author: aaron-he-zhu
  version: "3.0.0"
  geo-relevance: "low"
  tags:
    - seo
    - geo
    - alerts
    - monitoring
    - ranking alerts
    - traffic monitoring
    - competitor alerts
    - seo notifications
    - proactive monitoring
    - seo-monitoring
    - ranking-drop-alert
    - traffic-drop-alert
    - technical-monitoring
    - seo-alerts
    - automated-monitoring
    - threshold-alerts
    - anomaly-detection
  triggers:
    - "set up SEO alerts"
    - "monitor rankings"
    - "notify me when rankings drop"
    - "traffic alerts"
    - "watch competitor changes"
    - "alert me"
    - "ranking notifications"
    - "alert me if rankings drop"
    - "notify me of traffic changes"
    - "watch my keywords for changes"
---

# Alert Manager


> **[SEO & GEO Skills Library](https://skills.sh/aaron-he-zhu/seo-geo-claude-skills)** · 20 skills for SEO + GEO · Install all: `npx skills add aaron-he-zhu/seo-geo-claude-skills`

<details>
<summary>Browse all 20 skills</summary>

**Research** · [keyword-research](../../research/keyword-research/) · [competitor-analysis](../../research/competitor-analysis/) · [serp-analysis](../../research/serp-analysis/) · [content-gap-analysis](../../research/content-gap-analysis/)

**Build** · [seo-content-writer](../../build/seo-content-writer/) · [geo-content-optimizer](../../build/geo-content-optimizer/) · [meta-tags-optimizer](../../build/meta-tags-optimizer/) · [schema-markup-generator](../../build/schema-markup-generator/)

**Optimize** · [on-page-seo-auditor](../../optimize/on-page-seo-auditor/) · [technical-seo-checker](../../optimize/technical-seo-checker/) · [internal-linking-optimizer](../../optimize/internal-linking-optimizer/) · [content-refresher](../../optimize/content-refresher/)

**Monitor** · [rank-tracker](../rank-tracker/) · [backlink-analyzer](../backlink-analyzer/) · [performance-reporter](../performance-reporter/) · **alert-manager**

**Cross-cutting** · [content-quality-auditor](../../cross-cutting/content-quality-auditor/) · [domain-authority-auditor](../../cross-cutting/domain-authority-auditor/) · [entity-optimizer](../../cross-cutting/entity-optimizer/) · [memory-management](../../cross-cutting/memory-management/)

</details>

Sets up proactive monitoring alerts for critical SEO and GEO metrics. Triggers notifications when rankings drop, traffic changes significantly, technical issues occur, or competitors make moves.

## When to Use This Skill

- Setting up SEO monitoring systems
- Creating ranking drop alerts
- Monitoring technical SEO health
- Tracking competitor movements
- Alerting on content performance changes
- Monitoring GEO/AI visibility changes
- Setting up brand mention alerts

## What This Skill Does

1. **Alert Configuration**: Sets up custom alert thresholds
2. **Multi-Metric Monitoring**: Tracks rankings, traffic, technical issues
3. **Threshold Management**: Defines when alerts trigger
4. **Priority Classification**: Categorizes alerts by severity
5. **Notification Setup**: Configures how alerts are delivered
6. **Alert Response Plans**: Creates action plans for each alert type
7. **Alert History**: Tracks alert patterns over time

## How to Use

### Set Up Alerts

```
Set up SEO monitoring alerts for [domain]
```

```
Create ranking drop alerts for my top 20 keywords
```

### Configure Specific Alerts

```
Alert me when [specific condition]
```

```
Set up competitor monitoring for [competitor domains]
```

### Review Alert System

```
Review and optimize my current SEO alerts
```

## Data Sources

> See [CONNECTORS.md](../../CONNECTORS.md) for tool category placeholders.

**With ~~SEO tool + ~~search console + ~~web crawler connected:**
Automatically monitor real-time metric feeds for ranking changes via ~~SEO tool API, indexing and coverage alerts from ~~search console, and technical health alerts from ~~web crawler. Set up automated threshold-based alerts with notification delivery.

**With manual data only:**
Ask the user to provide:
1. Current baseline metrics for alert thresholds (rankings, traffic, backlinks)
2. Critical keywords or pages to monitor
3. Alert priority levels and notification preferences
4. Historical data to understand normal fluctuation ranges
5. Manual reporting on metric changes when they check their tools

Proceed with the alert configuration using provided parameters. User will need to manually check metrics and report changes for alert triggers.

## Instructions

When a user requests alert setup:

1. **Define Alert Categories**

   ```markdown
   ## SEO Alert System Configuration
   
   **Domain**: [domain]
   **Configured Date**: [date]
   
   ### Alert Categories
   
   | Category | Description | Typical Urgency |
   |----------|-------------|-----------------|
   | Ranking Alerts | Keyword position changes | Medium-High |
   | Traffic Alerts | Organic traffic fluctuations | High |
   | Technical Alerts | Site health issues | Critical |
   | Backlink Alerts | Link profile changes | Medium |
   | Competitor Alerts | Competitor movements | Low-Medium |
   | GEO Alerts | AI visibility changes | Medium |
   | Brand Alerts | Brand mentions and reputation | Medium |
   ```

2. **Configure Alert Rules by Category**

   For each relevant category (Rankings, Traffic, Technical, Backlinks, Competitors, GEO/AI, Brand), define alert name, trigger condition, threshold, and priority level.

   > **Reference**: See [references/alert-configuration-templates.md](./references/alert-configuration-templates.md) for complete alert tables, threshold examples, and response plan templates for all 7 categories.

3. **Define Alert Response Plans**

   Map each priority level (Critical, High, Medium, Low) to a response time and immediate action steps.

4. **Set Up Alert Delivery**

   Configure notification channels (Email, SMS, Slack), recipient routing by role, suppression rules (duplicate cooldown, maintenance windows), and escalation paths.

5. **Create Alert Summary**

    ```markdown
    # SEO Alert System Summary
    
    **Domain**: [domain]
    **Configured**: [date]
    **Total Active Alerts**: [X]
    
    ## Alert Count by Category
    
    | Category | Critical | High | Medium | Low | Total |
    |----------|----------|------|--------|-----|-------|
    | Rankings | [X] | [X] | [X] | [X] | [X] |
    | Traffic | [X] | [X] | [X] | [X] | [X] |
    | Technical | [X] | [X] | [X] | [X] | [X] |
    | Backlinks | [X] | [X] | [X] | [X] | [X] |
    | Competitors | [X] | [X] | [X] | [X] | [X] |
    | GEO | [X] | [X] | [X] | [X] | [X] |
    | **Total** | **[X]** | **[X]** | **[X]** | **[X]** | **[X]** |
    
    ## Quick Reference
    
    ### If You Get a Critical Alert
    
    1. Don't panic
    2. Check alert details
    3. Follow response plan
    4. Document actions taken
    5. Update stakeholders
    
    ### Weekly Alert Review Checklist
    
    - [ ] Review all alerts triggered
    - [ ] Identify patterns
    - [ ] Adjust thresholds if needed
    - [ ] Update response plans
    - [ ] Clean up false positives
    ```

## Validation Checkpoints

### Input Validation
- [ ] Alert thresholds are based on realistic baseline data
- [ ] Critical keywords and pages clearly identified
- [ ] Response plans defined for each alert priority level
- [ ] Notification channels configured with appropriate recipients

### Output Validation
- [ ] Every metric cites its data source and collection date
- [ ] Alert thresholds account for normal metric fluctuations
- [ ] Response plans are specific and time-bound
- [ ] Source of each alert trigger clearly stated (~~SEO tool API alert, ~~search console notification, ~~web crawler alert, or manual user check)

## Example

**User**: "Set up ranking drop alerts for my top keywords"

**Output**:

```markdown
## Ranking Alert Configuration

### Critical Keywords (Immediate Alert)

| Keyword | Current | Alert If | Priority |
|---------|---------|----------|----------|
| best project management software | 2 | Drops to 5+ | 🔴 Critical |
| project management tools | 4 | Drops to 8+ | 🔴 Critical |
| team collaboration software | 1 | Any drop | 🔴 Critical |

### Important Keywords (Same-Day Alert)

| Keyword | Current | Alert If | Priority |
|---------|---------|----------|----------|
| agile project management | 7 | Drops out of top 10 | 🔴 High |
| kanban software | 9 | Drops out of top 10 | 🔴 High |

### Alert Response Plan

**If Critical Keyword Drops**:
1. Check if page is still indexed (site:url)
2. Look for algorithm update announcements
3. Analyze what changed in SERP
4. Review competitor ranking changes
5. Check for technical issues on page
6. Create recovery action plan within 24 hours

**Notification**: Email + Slack to SEO team immediately
```

## Tips for Success

1. **Start simple** - Don't create too many alerts initially
2. **Tune thresholds** - Adjust based on normal fluctuations
3. **Avoid alert fatigue** - Too many alerts = ignored alerts
4. **Document response plans** - Know what to do when alerts fire
5. **Review regularly** - Alerts need maintenance as your SEO matures
6. **Include positive alerts** - Track wins, not just problems

## Alert Threshold Quick Reference

| Metric | Warning | Critical | Frequency |
|--------|---------|----------|-----------|
| Organic traffic | -15% WoW | -30% WoW | Daily |
| Keyword positions | >3 position drop | >5 position drop | Daily |
| Pages indexed | -5% change | -20% change | Weekly |
| Crawl errors | >10 new/day | >50 new/day | Daily |
| Core Web Vitals | "Needs Improvement" | "Poor" | Weekly |
| Backlinks lost | >5% in 1 week | >15% in 1 week | Weekly |
| AI citation loss | Any key query | >20% queries | Weekly |
| Security issues | Any detected | Any detected | Daily |

> **Reference**: See [references/alert-threshold-guide.md](./references/alert-threshold-guide.md) for baseline establishment, threshold setting methodology, fatigue prevention, escalation paths, and response playbooks.

## Reference Materials

- [Alert Threshold Guide](./references/alert-threshold-guide.md) — Recommended thresholds by metric, fatigue prevention strategies, and escalation path templates

## Related Skills

- [rank-tracker](../rank-tracker/) — Ranking data for alerts
- [backlink-analyzer](../backlink-analyzer/) — Backlink monitoring
- [technical-seo-checker](../../optimize/technical-seo-checker/) — Technical monitoring
- [performance-reporter](../performance-reporter/) — Alert summaries in reports
- [memory-management](../../cross-cutting/memory-management/) — Store alert history and thresholds in project memory
- [content-refresher](../../optimize/content-refresher/) — Content decay alerts trigger refresh workflows

---

## 中文说明

# 警报管理器


> **[SEO & GEO 技能库](https://skills.sh/aaron-he-zhu/seo-geo-claude-skills)** · 20 个 SEO + GEO 技能 · 全部安装：`npx skills add aaron-he-zhu/seo-geo-claude-skills`

<details>
<summary>浏览全部 20 个技能</summary>

**研究** · [keyword-research](../../research/keyword-research/) · [competitor-analysis](../../research/competitor-analysis/) · [serp-analysis](../../research/serp-analysis/) · [content-gap-analysis](../../research/content-gap-analysis/)

**构建** · [seo-content-writer](../../build/seo-content-writer/) · [geo-content-optimizer](../../build/geo-content-optimizer/) · [meta-tags-optimizer](../../build/meta-tags-optimizer/) · [schema-markup-generator](../../build/schema-markup-generator/)

**优化** · [on-page-seo-auditor](../../optimize/on-page-seo-auditor/) · [technical-seo-checker](../../optimize/technical-seo-checker/) · [internal-linking-optimizer](../../optimize/internal-linking-optimizer/) · [content-refresher](../../optimize/content-refresher/)

**监控** · [rank-tracker](../rank-tracker/) · [backlink-analyzer](../backlink-analyzer/) · [performance-reporter](../performance-reporter/) · **alert-manager**

**横切关注点** · [content-quality-auditor](../../cross-cutting/content-quality-auditor/) · [domain-authority-auditor](../../cross-cutting/domain-authority-auditor/) · [entity-optimizer](../../cross-cutting/entity-optimizer/) · [memory-management](../../cross-cutting/memory-management/)

</details>

为关键的 SEO 和 GEO 指标设置主动监控警报。当排名下降、流量发生显著变化、出现技术问题或竞争对手有所动作时触发通知。

## 何时使用此技能

- 设置 SEO 监控系统
- 创建排名下降警报
- 监控技术性 SEO 健康状况
- 跟踪竞争对手动向
- 对内容表现变化发出警报
- 监控 GEO/AI 可见性变化
- 设置品牌提及警报

## 此技能的功能

1. **警报配置**：设置自定义警报阈值
2. **多指标监控**：跟踪排名、流量、技术问题
3. **阈值管理**：定义警报触发的条件
4. **优先级分类**：按严重程度对警报进行分类
5. **通知设置**：配置警报的投递方式
6. **警报响应计划**：为每种警报类型创建行动计划
7. **警报历史**：跟踪一段时间内的警报模式

## 如何使用

### 设置警报

```
Set up SEO monitoring alerts for [domain]
```

```
Create ranking drop alerts for my top 20 keywords
```

### 配置特定警报

```
Alert me when [specific condition]
```

```
Set up competitor monitoring for [competitor domains]
```

### 审查警报系统

```
Review and optimize my current SEO alerts
```

## 数据源

> 工具类别占位符参见 [CONNECTORS.md](../../CONNECTORS.md)。

**连接了 ~~SEO 工具 + ~~搜索控制台 + ~~网络爬虫时：**
通过 ~~SEO 工具 API 自动监控实时指标数据流以发现排名变化，从 ~~搜索控制台获取索引和覆盖警报，并从 ~~网络爬虫获取技术健康警报。设置基于阈值的自动化警报并配置通知投递。

**仅有手动数据时：**
请用户提供：
1. 用于警报阈值的当前基线指标（排名、流量、反向链接）
2. 需要监控的关键关键词或页面
3. 警报优先级别和通知偏好
4. 用于理解正常波动范围的历史数据
5. 用户检查其工具时手动报告的指标变化

使用提供的参数继续进行警报配置。用户需要手动检查指标并报告变化以触发警报。

## 操作说明

当用户请求设置警报时：

1. **定义警报类别**

   ```markdown
   ## SEO Alert System Configuration
   
   **Domain**: [domain]
   **Configured Date**: [date]
   
   ### Alert Categories
   
   | Category | Description | Typical Urgency |
   |----------|-------------|-----------------|
   | Ranking Alerts | Keyword position changes | Medium-High |
   | Traffic Alerts | Organic traffic fluctuations | High |
   | Technical Alerts | Site health issues | Critical |
   | Backlink Alerts | Link profile changes | Medium |
   | Competitor Alerts | Competitor movements | Low-Medium |
   | GEO Alerts | AI visibility changes | Medium |
   | Brand Alerts | Brand mentions and reputation | Medium |
   ```

2. **按类别配置警报规则**

   对每个相关类别（排名、流量、技术、反向链接、竞争对手、GEO/AI、品牌），定义警报名称、触发条件、阈值和优先级别。

   > **参考**：完整的警报表、阈值示例及全部 7 个类别的响应计划模板，参见 [references/alert-configuration-templates.md](./references/alert-configuration-templates.md)。

3. **定义警报响应计划**

   将每个优先级别（关键、高、中、低）映射到响应时间和即时行动步骤。

4. **设置警报投递**

   配置通知渠道（邮件、短信、Slack）、按角色路由收件人、抑制规则（重复冷却、维护窗口）以及升级路径。

5. **创建警报摘要**

    ```markdown
    # SEO Alert System Summary
    
    **Domain**: [domain]
    **Configured**: [date]
    **Total Active Alerts**: [X]
    
    ## Alert Count by Category
    
    | Category | Critical | High | Medium | Low | Total |
    |----------|----------|------|--------|-----|-------|
    | Rankings | [X] | [X] | [X] | [X] | [X] |
    | Traffic | [X] | [X] | [X] | [X] | [X] |
    | Technical | [X] | [X] | [X] | [X] | [X] |
    | Backlinks | [X] | [X] | [X] | [X] | [X] |
    | Competitors | [X] | [X] | [X] | [X] | [X] |
    | GEO | [X] | [X] | [X] | [X] | [X] |
    | **Total** | **[X]** | **[X]** | **[X]** | **[X]** | **[X]** |
    
    ## Quick Reference
    
    ### If You Get a Critical Alert
    
    1. Don't panic
    2. Check alert details
    3. Follow response plan
    4. Document actions taken
    5. Update stakeholders
    
    ### Weekly Alert Review Checklist
    
    - [ ] Review all alerts triggered
    - [ ] Identify patterns
    - [ ] Adjust thresholds if needed
    - [ ] Update response plans
    - [ ] Clean up false positives
    ```

## 验证检查点

### 输入验证
- [ ] 警报阈值基于真实的基线数据
- [ ] 明确识别关键关键词和页面
- [ ] 为每个警报优先级别定义了响应计划
- [ ] 通知渠道已配置并设置了适当的收件人

### 输出验证
- [ ] 每个指标都注明其数据源和采集日期
- [ ] 警报阈值考虑了指标的正常波动
- [ ] 响应计划具体且有时限
- [ ] 明确说明每个警报触发的来源（~~SEO 工具 API 警报、~~搜索控制台通知、~~网络爬虫警报，或用户手动检查）

## 示例

**用户**："为我的核心关键词设置排名下降警报"

**输出**：

```markdown
## Ranking Alert Configuration

### Critical Keywords (Immediate Alert)

| Keyword | Current | Alert If | Priority |
|---------|---------|----------|----------|
| best project management software | 2 | Drops to 5+ | 🔴 Critical |
| project management tools | 4 | Drops to 8+ | 🔴 Critical |
| team collaboration software | 1 | Any drop | 🔴 Critical |

### Important Keywords (Same-Day Alert)

| Keyword | Current | Alert If | Priority |
|---------|---------|----------|----------|
| agile project management | 7 | Drops out of top 10 | 🔴 High |
| kanban software | 9 | Drops out of top 10 | 🔴 High |

### Alert Response Plan

**If Critical Keyword Drops**:
1. Check if page is still indexed (site:url)
2. Look for algorithm update announcements
3. Analyze what changed in SERP
4. Review competitor ranking changes
5. Check for technical issues on page
6. Create recovery action plan within 24 hours

**Notification**: Email + Slack to SEO team immediately
```

## 成功提示

1. **从简单开始** —— 初期不要创建过多警报
2. **调整阈值** —— 根据正常波动进行调整
3. **避免警报疲劳** —— 警报过多 = 警报被忽视
4. **记录响应计划** —— 知道警报触发时该做什么
5. **定期审查** —— 随着 SEO 的成熟，警报需要维护
6. **包含正面警报** —— 跟踪成果，而不仅仅是问题

## 警报阈值快速参考

| 指标 | 警告 | 关键 | 频率 |
|--------|---------|----------|-----------|
| 自然流量 | 周环比 -15% | 周环比 -30% | 每日 |
| 关键词排名 | 下降 >3 位 | 下降 >5 位 | 每日 |
| 已索引页面 | 变化 -5% | 变化 -20% | 每周 |
| 抓取错误 | 每天新增 >10 | 每天新增 >50 | 每日 |
| 核心 Web 指标 | "Needs Improvement" | "Poor" | 每周 |
| 损失的反向链接 | 1 周内 >5% | 1 周内 >15% | 每周 |
| AI 引用流失 | 任意关键查询 | >20% 查询 | 每周 |
| 安全问题 | 任意检测到的 | 任意检测到的 | 每日 |

> **参考**：基线建立、阈值设定方法、疲劳预防、升级路径及响应手册，参见 [references/alert-threshold-guide.md](./references/alert-threshold-guide.md)。

## 参考资料

- [Alert Threshold Guide](./references/alert-threshold-guide.md) —— 按指标推荐的阈值、疲劳预防策略及升级路径模板

## 相关技能

- [rank-tracker](../rank-tracker/) —— 用于警报的排名数据
- [backlink-analyzer](../backlink-analyzer/) —— 反向链接监控
- [technical-seo-checker](../../optimize/technical-seo-checker/) —— 技术监控
- [performance-reporter](../performance-reporter/) —— 报告中的警报摘要
- [memory-management](../../cross-cutting/memory-management/) —— 在项目记忆中存储警报历史和阈值
- [content-refresher](../../optimize/content-refresher/) —— 内容衰减警报触发刷新工作流

