---
name: "app-store-optimization"
description: |
  应用商店优化 (ASO) 工具包，用于研究关键字、分析竞争对手排名、生成元数据建议以及提高应用在 Apple App Store 和 Google Play Store 上的可见性。当用户询问 ASO、应用商店排名、应用元数据、应用标题和描述、应用商店列表、应用可见性或 iOS 或 Android 上的移动应用营销时使用。支持关键词研究和评分、竞争对手关键词分析、元数据优化、A/B 测试计划、启动清单以及跟踪排名变化。
description_en: "App Store Optimization (ASO) toolkit for researching keywords, analyzing competitor rankings, generating metadata recommendations, and improving app visibility on the Apple App Store and Google Play Store. Use when the user asks about ASO, app store rankings, app metadata, app titles and descriptions, app store listings, app visibility, or mobile app marketing on iOS or Android. Supports keyword research and scoring, competitor keyword analysis, metadata optimization, A/B test plans, launch checklists, and tracking ranking changes."
description_ar: "مجموعة أدوات تحسين متجر التطبيقات (ASO) لبحث الكلمات المفتاحية وتحليل ترتيب المنافسين وتوليد اقتراحات البيانات الوصفية وتحسين ظهور التطبيق في Apple App Store وGoogle Play Store. تُستخدم عندما يسأل المستخدم عن ASO أو ترتيب متجر التطبيقات أو البيانات الوصفية للتطبيق أو عناوين التطبيق وأوصافه أو قوائم متجر التطبيقات أو ظهور التطبيق أو تسويق تطبيقات الجوال على iOS أو Android. تدعم بحث الكلمات المفتاحية وتقييمها، وتحليل كلمات المنافسين المفتاحية، وتحسين البيانات الوصفية، وخطط اختبار A/B، وقوائم الإطلاق، وتتبّع تغيّرات الترتيب."
description_ms: "Kit alat Pengoptimuman Kedai Apl (ASO) untuk menyelidik kata kunci, menganalisis kedudukan pesaing, menjana cadangan metadata dan meningkatkan keterlihatan apl di Apple App Store dan Google Play Store. Gunakan apabila pengguna bertanya tentang ASO, kedudukan kedai apl, metadata apl, tajuk dan penerangan apl, penyenaraian kedai apl, keterlihatan apl atau pemasaran apl mudah alih pada iOS atau Android. Menyokong penyelidikan dan penilaian kata kunci, analisis kata kunci pesaing, pengoptimuman metadata, pelan ujian A/B, senarai semak pelancaran dan penjejakan perubahan kedudukan."
description_vi: "Bộ công cụ tối ưu hóa cửa hàng ứng dụng (ASO) để nghiên cứu từ khóa, phân tích xếp hạng đối thủ, tạo đề xuất siêu dữ liệu và tăng khả năng hiển thị ứng dụng trên Apple App Store và Google Play Store. Dùng khi người dùng hỏi về ASO, xếp hạng cửa hàng ứng dụng, siêu dữ liệu ứng dụng, tiêu đề và mô tả ứng dụng, danh sách cửa hàng ứng dụng, khả năng hiển thị ứng dụng hoặc tiếp thị ứng dụng di động trên iOS hoặc Android. Hỗ trợ nghiên cứu và chấm điểm từ khóa, phân tích từ khóa đối thủ, tối ưu hóa siêu dữ liệu, kế hoạch thử nghiệm A/B, danh sách khởi động và theo dõi thay đổi xếp hạng."
triggers:
  - ASO
  - app store optimization
  - app store ranking
  - app keywords
  - app metadata
  - play store optimization
  - app store listing
  - improve app rankings
  - app visibility
  - app store SEO
  - mobile app marketing
  - app conversion rate
---

# App Store Optimization (ASO)

---

## Keyword Research Workflow

Discover and evaluate keywords that drive app store visibility.

### Workflow: Conduct Keyword Research

1. Define target audience and core app functions:
   - Primary use case (what problem does the app solve)
   - Target user demographics
   - Competitive category
2. Generate seed keywords from:
   - App features and benefits
   - User language (not developer terminology)
   - App store autocomplete suggestions
3. Expand keyword list using:
   - Modifiers (free, best, simple)
   - Actions (create, track, organize)
   - Audiences (for students, for teams, for business)
4. Evaluate each keyword:
   - Search volume (estimated monthly searches)
   - Competition (number and quality of ranking apps)
   - Relevance (alignment with app function)
5. Score and prioritize keywords:
   - Primary: Title and keyword field (iOS)
   - Secondary: Subtitle and short description
   - Tertiary: Full description only
6. Map keywords to metadata locations
7. Document keyword strategy for tracking
8. **Validation:** Keywords scored; placement mapped; no competitor brand names included; no plurals in iOS keyword field

### Keyword Evaluation Criteria

| Factor | Weight | High Score Indicators |
|--------|--------|----------------------|
| Relevance | 35% | Describes core app function |
| Volume | 25% | 10,000+ monthly searches |
| Competition | 25% | Top 10 apps have <4.5 avg rating |
| Conversion | 15% | Transactional intent ("best X app") |

### Keyword Placement Priority

| Location | Search Weight |
|----------|---------------|
| App Title | Highest |
| Subtitle (iOS) | High |
| Keyword Field (iOS) | High |
| Short Description (Android) | High |
| Full Description | Medium |

See: [references/keyword-research-guide.md](references/keyword-research-guide.md)

---

## Metadata Optimization Workflow

Optimize app store listing elements for search ranking and conversion.

### Workflow: Optimize App Metadata

1. Audit current metadata against platform limits:
   - Title character count and keyword presence
   - Subtitle/short description usage
   - Keyword field efficiency (iOS)
   - Description keyword density
2. Optimize title following formula:
   ```
   [Brand Name] - [Primary Keyword] [Secondary Keyword]
   ```
3. Write subtitle (iOS) or short description (Android):
   - Focus on primary benefit
   - Include secondary keyword
   - Use action verbs
4. Optimize keyword field (iOS only):
   - Remove duplicates from title
   - Remove plurals (Apple indexes both forms)
   - No spaces after commas
   - Prioritize by score
5. Rewrite full description:
   - Hook paragraph with value proposition
   - Feature bullets with keywords
   - Social proof section
   - Call to action
6. Validate character counts for each field
7. Calculate keyword density (target 2-3% primary)
8. **Validation:** All fields within character limits; primary keyword in title; no keyword stuffing (>5%); natural language preserved

### Platform Character Limits

| Field | Apple App Store | Google Play Store |
|-------|-----------------|-------------------|
| Title | 30 characters | 50 characters |
| Subtitle | 30 characters | N/A |
| Short Description | N/A | 80 characters |
| Keywords | 100 characters | N/A |
| Promotional Text | 170 characters | N/A |
| Full Description | 4,000 characters | 4,000 characters |
| What's New | 4,000 characters | 500 characters |

### Description Structure

```
PARAGRAPH 1: Hook (50-100 words)
├── Address user pain point
├── State main value proposition
└── Include primary keyword

PARAGRAPH 2-3: Features (100-150 words)
├── Top 5 features with benefits
├── Bullet points for scanability
└── Secondary keywords naturally integrated

PARAGRAPH 4: Social Proof (50-75 words)
├── Download count or rating
├── Press mentions or awards
└── Summary of user testimonials

PARAGRAPH 5: Call to Action (25-50 words)
├── Clear next step
└── Reassurance (free trial, no signup)
```

See: [references/platform-requirements.md](references/platform-requirements.md)

---

## Competitor Analysis Workflow

Analyze top competitors to identify keyword gaps and positioning opportunities.

### Workflow: Analyze Competitor ASO Strategy

1. Identify top 10 competitors:
   - Direct competitors (same core function)
   - Indirect competitors (overlapping audience)
   - Category leaders (top downloads)
2. Extract competitor keywords from:
   - App titles and subtitles
   - First 100 words of descriptions
   - Visible metadata patterns
3. Build competitor keyword matrix:
   - Map which keywords each competitor targets
   - Calculate coverage percentage per keyword
4. Identify keyword gaps:
   - Keywords with <40% competitor coverage
   - High volume terms competitors miss
   - Long-tail opportunities
5. Analyze competitor visual assets:
   - Icon design patterns
   - Screenshot messaging and style
   - Video presence and quality
6. Compare ratings and review patterns:
   - Average rating by competitor
   - Common praise themes
   - Common complaint themes
7. Document positioning opportunities
8. **Validation:** 10+ competitors analyzed; keyword matrix complete; gaps identified with volume estimates; visual audit documented

### Competitor Analysis Matrix

| Analysis Area | Data Points |
|---------------|-------------|
| Keywords | Title keywords, description frequency |
| Metadata | Character utilization, keyword density |
| Visuals | Icon style, screenshot count/style |
| Ratings | Average rating, total count, velocity |
| Reviews | Top praise, top complaints |

### Gap Analysis Template

| Opportunity Type | Example | Action |
|------------------|---------|--------|
| Keyword gap | "habit tracker" (40% coverage) | Add to keyword field |
| Feature gap | Competitor lacks widget | Highlight in screenshots |
| Visual gap | No videos in top 5 | Create app preview |
| Messaging gap | None mention "free" | Test free positioning |

---

## App Launch Workflow

Execute a structured launch for maximum initial visibility.

### Workflow: Launch App to Stores

1. Complete pre-launch preparation (4 weeks before):
   - Finalize keywords and metadata
   - Prepare all visual assets
   - Set up analytics (Firebase, Mixpanel)
   - Build press kit and media list
2. Submit for review (2 weeks before):
   - Complete all store requirements
   - Verify compliance with guidelines
   - Prepare launch communications
3. Configure post-launch systems:
   - Set up review monitoring
   - Prepare response templates
   - Configure rating prompt timing
4. Execute launch day:
   - Verify app is live in both stores
   - Announce across all channels
   - Begin review response cycle
5. Monitor initial performance (days 1-7):
   - Track download velocity hourly
   - Monitor reviews and respond within 24 hours
   - Document any issues for quick fixes
6. Conduct 7-day retrospective:
   - Compare performance to projections
   - Identify quick optimization wins
   - Plan first metadata update
7. Schedule first update (2 weeks post-launch)
8. **Validation:** App live in stores; analytics tracking; review responses within 24h; download velocity documented; first update scheduled

### Pre-Launch Checklist

| Category | Items |
|----------|-------|
| Metadata | Title, subtitle, description, keywords |
| Visual Assets | Icon, screenshots (all sizes), video |
| Compliance | Age rating, privacy policy, content rights |
| Technical | App binary, signing certificates |
| Analytics | SDK integration, event tracking |
| Marketing | Press kit, social content, email ready |

### Launch Timing Considerations

| Factor | Recommendation |
|--------|----------------|
| Day of week | Tuesday-Wednesday (avoid weekends) |
| Time of day | Morning in target market timezone |
| Seasonal | Align with relevant category seasons |
| Competition | Avoid major competitor launch dates |

See: [references/aso-best-practices.md](references/aso-best-practices.md)

---

## A/B Testing Workflow

Test metadata and visual elements to improve conversion rates.

### Workflow: Run A/B Test

1. Select test element (prioritize by impact):
   - Icon (highest impact)
   - Screenshot 1 (high impact)
   - Title (high impact)
   - Short description (medium impact)
2. Form hypothesis:
   ```
   If we [change], then [metric] will [improve/increase] by [amount]
   because [rationale].
   ```
3. Create variants:
   - Control: Current version
   - Treatment: Single variable change
4. Calculate required sample size:
   - Baseline conversion rate
   - Minimum detectable effect (usually 5%)
   - Statistical significance (95%)
5. Launch test:
   - Apple: Use Product Page Optimization
   - Android: Use Store Listing Experiments
6. Run test for minimum duration:
   - At least 7 days
   - Until statistical significance reached
7. Analyze results:
   - Compare conversion rates
   - Check statistical significance
   - Document learnings
8. **Validation:** Single variable tested; sample size sufficient; significance reached (95%); results documented; winner implemented

### A/B Test Prioritization

| Element | Conversion Impact | Test Complexity |
|---------|-------------------|-----------------|
| App Icon | 10-25% lift possible | Medium (design needed) |
| Screenshot 1 | 15-35% lift possible | Medium |
| Title | 5-15% lift possible | Low |
| Short Description | 5-10% lift possible | Low |
| Video | 10-20% lift possible | High |

### Sample Size Quick Reference

| Baseline CVR | Impressions Needed (per variant) |
|--------------|----------------------------------|
| 1% | 31,000 |
| 2% | 15,500 |
| 5% | 6,200 |
| 10% | 3,100 |

### Test Documentation Template

```
TEST ID: ASO-2025-001
ELEMENT: App Icon
HYPOTHESIS: A bolder color icon will increase conversion by 10%
START DATE: [Date]
END DATE: [Date]

RESULTS:
├── Control CVR: 4.2%
├── Treatment CVR: 4.8%
├── Lift: +14.3%
├── Significance: 97%
└── Decision: Implement treatment

LEARNINGS:
- Bold colors outperform muted tones in this category
- Apply to screenshot backgrounds for next test
```

---

## Before/After Examples

### Title Optimization

**Productivity App:**

| Version | Title | Analysis |
|---------|-------|----------|
| Before | "MyTasks" | No keywords, brand only (8 chars) |
| After | "MyTasks - Todo List & Planner" | Primary + secondary keywords (29 chars) |

**Fitness App:**

| Version | Title | Analysis |
|---------|-------|----------|
| Before | "FitTrack Pro" | Generic modifier (12 chars) |
| After | "FitTrack: Workout Log & Gym" | Category keywords (27 chars) |

### Subtitle Optimization (iOS)

| Version | Subtitle | Analysis |
|---------|----------|----------|
| Before | "Get Things Done" | Vague, no keywords |
| After | "Daily Task Manager & Planner" | Two keywords, benefit clear |

### Keyword Field Optimization (iOS)

**Before (Inefficient - 89 chars, 8 keywords):**
```
task manager, todo list, productivity app, daily planner, reminder app
```

**After (Optimized - 97 chars, 14 keywords):**
```
task,todo,checklist,reminder,organize,daily,planner,schedule,deadline,goals,habit,widget,sync,team
```

**Improvements:**
- Removed spaces after commas (+8 chars)
- Removed duplicates (task manager → task)
- Removed plurals (reminders → reminder)
- Removed words in title
- Added more relevant keywords

### Description Opening

**Before:**
```
MyTasks is a comprehensive task management solution designed
to help busy professionals organize their daily activities
and boost productivity.
```

**After:**
```
Forget missed deadlines. MyTasks keeps every task, reminder,
and project in one place—so you focus on doing, not remembering.
Trusted by 500,000+ professionals.
```

**Improvements:**
- Leads with user pain point
- Specific benefit (not generic "boost productivity")
- Social proof included
- Keywords natural, not stuffed

### Screenshot Caption Evolution

| Version | Caption | Issue |
|---------|---------|-------|
| Before | "Task List Feature" | Feature-focused, passive |
| Better | "Create Task Lists" | Action verb, but still feature |
| Best | "Never Miss a Deadline" | Benefit-focused, emotional |

---

## Tools and References

### Scripts

| Script | Purpose | Usage |
|--------|---------|-------|
| [keyword_analyzer.py](scripts/keyword_analyzer.py) | Analyze keywords for volume and competition | `python keyword_analyzer.py --keywords "todo,task,planner"` |
| [metadata_optimizer.py](scripts/metadata_optimizer.py) | Validate metadata character limits and density | `python metadata_optimizer.py --platform ios --title "App Title"` |
| [competitor_analyzer.py](scripts/competitor_analyzer.py) | Extract and compare competitor keywords | `python competitor_analyzer.py --competitors "App1,App2,App3"` |
| [aso_scorer.py](scripts/aso_scorer.py) | Calculate overall ASO health score | `python aso_scorer.py --app-id com.example.app` |
| [ab_test_planner.py](scripts/ab_test_planner.py) | Plan tests and calculate sample sizes | `python ab_test_planner.py --cvr 0.05 --lift 0.10` |
| [review_analyzer.py](scripts/review_analyzer.py) | Analyze review sentiment and themes | `python review_analyzer.py --app-id com.example.app` |
| [launch_checklist.py](scripts/launch_checklist.py) | Generate platform-specific launch checklists | `python launch_checklist.py --platform ios` |
| [localization_helper.py](scripts/localization_helper.py) | Manage multi-language metadata | `python localization_helper.py --locales "en,es,de,ja"` |

### References

| Document | Content |
|----------|---------|
| [platform-requirements.md](references/platform-requirements.md) | iOS and Android metadata specs, visual asset requirements |
| [aso-best-practices.md](references/aso-best-practices.md) | Optimization strategies, rating management, launch tactics |
| [keyword-research-guide.md](references/keyword-research-guide.md) | Research methodology, evaluation framework, tracking |

### Assets

| Template | Purpose |
|----------|---------|
| [aso-audit-template.md](assets/aso-audit-template.md) | Structured audit checklist for app store listings |

---

## Platform Notes

| Platform / Constraint | Behavior / Impact |
|-----------------------|-------------------|
| iOS keyword changes | Require app submission |
| iOS promotional text | Editable without an app update |
| Android metadata changes | Index in 1-2 hours |
| Android keyword field | None — use description instead |
| Keyword volume data | Estimates only; no official source |
| Competitor data | Public listings only |

**When not to use this skill:** web apps (use web SEO), enterprise/internal apps, TestFlight-only betas, or paid advertising strategy.

---

## Related Skills

| Skill | Integration Point |
|-------|-------------------|
| [content-creator](../content-creator/) | App description copywriting |
| [marketing-demand-acquisition](../marketing-demand-acquisition/) | Launch promotion campaigns |
| [marketing-strategy-pmm](../marketing-strategy-pmm/) | Go-to-market planning |

## Proactive Triggers

- **No keyword optimization in title** → App title is the #1 ranking factor. Include top keyword.
- **Screenshots don't show value** → Screenshots should tell a story, not show UI.
- **No ratings strategy** → Below 4.0 stars kills conversion. Implement in-app rating prompts.
- **Description keyword-stuffed** → Natural language with keywords beats keyword stuffing.

## Output Artifacts

| When you ask for... | You get... |
|---------------------|------------|
| "ASO audit" | Full app store listing audit with prioritized fixes |
| "Keyword research" | Keyword list with search volume and difficulty scores |
| "Optimize my listing" | Rewritten title, subtitle, description, keyword field |

## Communication

All output passes quality verification:
- Self-verify: source attribution, assumption audit, confidence scoring
- Output format: Bottom Line → What (with confidence) → Why → How to Act
- Results only. Every finding tagged: 🟢 verified, 🟡 medium, 🔴 assumed.

---

## 中文说明

# 应用商店优化（ASO）

---

## 关键词研究工作流程

发现并评估能够提升应用商店可见性的关键词。

### 工作流程：开展关键词研究

1. 定义目标受众和核心应用功能：
   - 主要使用场景（应用解决什么问题）
   - 目标用户人群
   - 竞争类目
2. 从以下来源生成种子关键词：
   - 应用功能与收益
   - 用户用语（而非开发者术语）
   - 应用商店自动补全建议
3. 使用以下方式扩展关键词列表：
   - 修饰词（free、best、simple）
   - 动作词（create、track、organize）
   - 受众词（for students、for teams、for business）
4. 评估每个关键词：
   - 搜索量（估算的月搜索次数）
   - 竞争（排名应用的数量和质量）
   - 相关性（与应用功能的契合度）
5. 为关键词评分并排序：
   - 主要：标题和关键词字段（iOS）
   - 次要：副标题和简短描述
   - 第三级：仅完整描述
6. 将关键词映射到元数据位置
7. 记录关键词策略以便跟踪
8. **校验：** 关键词已评分；位置已映射；不含竞争对手品牌名；iOS 关键词字段中无复数形式

### 关键词评估标准

| 因素 | 权重 | 高分指标 |
|--------|--------|----------------------|
| 相关性 | 35% | 描述核心应用功能 |
| 搜索量 | 25% | 每月 10,000+ 次搜索 |
| 竞争 | 25% | 前 10 名应用平均评分 <4.5 |
| 转化 | 15% | 交易意图（"best X app"） |

### 关键词放置优先级

| 位置 | 搜索权重 |
|----------|---------------|
| 应用标题 | 最高 |
| 副标题（iOS） | 高 |
| 关键词字段（iOS） | 高 |
| 简短描述（Android） | 高 |
| 完整描述 | 中 |

参见：[references/keyword-research-guide.md](references/keyword-research-guide.md)

---

## 元数据优化工作流程

优化应用商店列表元素以提升搜索排名和转化率。

### 工作流程：优化应用元数据

1. 对照平台限制审计当前元数据：
   - 标题字符数和关键词存在情况
   - 副标题/简短描述的使用
   - 关键词字段效率（iOS）
   - 描述中的关键词密度
2. 按以下公式优化标题：
   ```
   [Brand Name] - [Primary Keyword] [Secondary Keyword]
   ```
3. 撰写副标题（iOS）或简短描述（Android）：
   - 聚焦主要收益
   - 包含次要关键词
   - 使用动作动词
4. 优化关键词字段（仅 iOS）：
   - 移除标题中已有的重复词
   - 移除复数形式（Apple 会同时索引两种形式）
   - 逗号后不加空格
   - 按评分排定优先级
5. 重写完整描述：
   - 含价值主张的开场段
   - 含关键词的功能要点
   - 社会认同部分
   - 行动号召
6. 校验每个字段的字符数
7. 计算关键词密度（主要关键词目标 2-3%）
8. **校验：** 所有字段在字符限制内；主要关键词出现在标题中；无关键词堆砌（>5%）；保持自然语言

### 平台字符限制

| 字段 | Apple App Store | Google Play Store |
|-------|-----------------|-------------------|
| 标题 | 30 字符 | 50 字符 |
| 副标题 | 30 字符 | 不适用 |
| 简短描述 | 不适用 | 80 字符 |
| 关键词 | 100 字符 | 不适用 |
| 推广文案 | 170 字符 | 不适用 |
| 完整描述 | 4,000 字符 | 4,000 字符 |
| 更新内容 | 4,000 字符 | 500 字符 |

### 描述结构

```
PARAGRAPH 1: Hook (50-100 words)
├── Address user pain point
├── State main value proposition
└── Include primary keyword

PARAGRAPH 2-3: Features (100-150 words)
├── Top 5 features with benefits
├── Bullet points for scanability
└── Secondary keywords naturally integrated

PARAGRAPH 4: Social Proof (50-75 words)
├── Download count or rating
├── Press mentions or awards
└── Summary of user testimonials

PARAGRAPH 5: Call to Action (25-50 words)
├── Clear next step
└── Reassurance (free trial, no signup)
```

参见：[references/platform-requirements.md](references/platform-requirements.md)

---

## 竞争对手分析工作流程

分析顶级竞争对手，找出关键词缺口和定位机会。

### 工作流程：分析竞争对手的 ASO 策略

1. 识别前 10 名竞争对手：
   - 直接竞争对手（相同核心功能）
   - 间接竞争对手（受众重叠）
   - 类目领导者（下载量最高）
2. 从以下来源提取竞争对手关键词：
   - 应用标题和副标题
   - 描述的前 100 词
   - 可见的元数据模式
3. 构建竞争对手关键词矩阵：
   - 映射每个竞争对手所瞄准的关键词
   - 计算每个关键词的覆盖百分比
4. 识别关键词缺口：
   - 竞争对手覆盖 <40% 的关键词
   - 竞争对手遗漏的高搜索量词
   - 长尾机会
5. 分析竞争对手的视觉素材：
   - 图标设计模式
   - 截图的信息传达和风格
   - 视频的有无与质量
6. 比较评分和评论模式：
   - 各竞争对手的平均评分
   - 常见的好评主题
   - 常见的抱怨主题
7. 记录定位机会
8. **校验：** 已分析 10+ 个竞争对手；关键词矩阵完整；缺口已识别并附搜索量估算；视觉审计已记录

### 竞争对手分析矩阵

| 分析领域 | 数据点 |
|---------------|-------------|
| 关键词 | 标题关键词、描述频率 |
| 元数据 | 字符利用率、关键词密度 |
| 视觉 | 图标风格、截图数量/风格 |
| 评分 | 平均评分、总数、增速 |
| 评论 | 主要好评、主要抱怨 |

### 缺口分析模板

| 机会类型 | 示例 | 行动 |
|------------------|---------|--------|
| 关键词缺口 | "habit tracker"（40% 覆盖） | 添加到关键词字段 |
| 功能缺口 | 竞争对手缺少小组件 | 在截图中突出展示 |
| 视觉缺口 | 前 5 名无视频 | 创建应用预览 |
| 信息缺口 | 无人提及 "free" | 测试免费定位 |

---

## 应用发布工作流程

执行结构化发布以获得最大的初始可见性。

### 工作流程：将应用发布到商店

1. 完成发布前准备（提前 4 周）：
   - 敲定关键词和元数据
   - 准备所有视觉素材
   - 设置分析（Firebase、Mixpanel）
   - 构建新闻资料包和媒体名单
2. 提交审核（提前 2 周）：
   - 完成所有商店要求
   - 验证符合准则
   - 准备发布沟通内容
3. 配置发布后系统：
   - 设置评论监控
   - 准备回复模板
   - 配置评分提示时机
4. 执行发布日：
   - 验证应用已在两个商店上线
   - 在所有渠道发布公告
   - 启动评论回复周期
5. 监控初期表现（第 1-7 天）：
   - 每小时跟踪下载增速
   - 监控评论并在 24 小时内回复
   - 记录任何问题以便快速修复
6. 进行 7 天回顾：
   - 将表现与预期对比
   - 识别快速优化机会
   - 规划首次元数据更新
7. 安排首次更新（发布后 2 周）
8. **校验：** 应用已在商店上线；分析已跟踪；评论在 24 小时内回复；下载增速已记录；首次更新已排期

### 发布前检查清单

| 类别 | 项目 |
|----------|-------|
| 元数据 | 标题、副标题、描述、关键词 |
| 视觉素材 | 图标、截图（所有尺寸）、视频 |
| 合规 | 年龄分级、隐私政策、内容权利 |
| 技术 | 应用二进制文件、签名证书 |
| 分析 | SDK 集成、事件跟踪 |
| 营销 | 新闻资料包、社交内容、邮件就绪 |

### 发布时机考量

| 因素 | 建议 |
|--------|----------------|
| 星期几 | 周二至周三（避开周末） |
| 时段 | 目标市场时区的上午 |
| 季节性 | 与相关类目的旺季对齐 |
| 竞争 | 避开主要竞争对手的发布日期 |

参见：[references/aso-best-practices.md](references/aso-best-practices.md)

---

## A/B 测试工作流程

测试元数据和视觉元素以提升转化率。

### 工作流程：运行 A/B 测试

1. 选择测试元素（按影响排序）：
   - 图标（影响最大）
   - 截图 1（影响高）
   - 标题（影响高）
   - 简短描述（影响中等）
2. 形成假设：
   ```
   If we [change], then [metric] will [improve/increase] by [amount]
   because [rationale].
   ```
3. 创建变体：
   - 对照组：当前版本
   - 实验组：单一变量更改
4. 计算所需样本量：
   - 基线转化率
   - 最小可检测效应（通常为 5%）
   - 统计显著性（95%）
5. 启动测试：
   - Apple：使用 Product Page Optimization
   - Android：使用 Store Listing Experiments
6. 运行测试至最短时长：
   - 至少 7 天
   - 直至达到统计显著性
7. 分析结果：
   - 比较转化率
   - 检查统计显著性
   - 记录经验教训
8. **校验：** 仅测试单一变量；样本量充足；达到显著性（95%）；结果已记录；优胜方案已实施

### A/B 测试优先级

| 元素 | 转化影响 | 测试复杂度 |
|---------|-------------------|-----------------|
| 应用图标 | 可能提升 10-25% | 中（需设计） |
| 截图 1 | 可能提升 15-35% | 中 |
| 标题 | 可能提升 5-15% | 低 |
| 简短描述 | 可能提升 5-10% | 低 |
| 视频 | 可能提升 10-20% | 高 |

### 样本量速查

| 基线转化率 | 所需曝光量（每个变体） |
|--------------|----------------------------------|
| 1% | 31,000 |
| 2% | 15,500 |
| 5% | 6,200 |
| 10% | 3,100 |

### 测试文档模板

```
TEST ID: ASO-2025-001
ELEMENT: App Icon
HYPOTHESIS: A bolder color icon will increase conversion by 10%
START DATE: [Date]
END DATE: [Date]

RESULTS:
├── Control CVR: 4.2%
├── Treatment CVR: 4.8%
├── Lift: +14.3%
├── Significance: 97%
└── Decision: Implement treatment

LEARNINGS:
- Bold colors outperform muted tones in this category
- Apply to screenshot backgrounds for next test
```

---

## 前后对比示例

### 标题优化

**生产力应用：**

| 版本 | 标题 | 分析 |
|---------|-------|----------|
| 优化前 | "MyTasks" | 无关键词，仅品牌名（8 字符） |
| 优化后 | "MyTasks - Todo List & Planner" | 主要 + 次要关键词（29 字符） |

**健身应用：**

| 版本 | 标题 | 分析 |
|---------|-------|----------|
| 优化前 | "FitTrack Pro" | 通用修饰词（12 字符） |
| 优化后 | "FitTrack: Workout Log & Gym" | 类目关键词（27 字符） |

### 副标题优化（iOS）

| 版本 | 副标题 | 分析 |
|---------|----------|----------|
| 优化前 | "Get Things Done" | 模糊，无关键词 |
| 优化后 | "Daily Task Manager & Planner" | 两个关键词，收益清晰 |

### 关键词字段优化（iOS）

**优化前（低效 - 89 字符，8 个关键词）：**
```
task manager, todo list, productivity app, daily planner, reminder app
```

**优化后（优化 - 97 字符，14 个关键词）：**
```
task,todo,checklist,reminder,organize,daily,planner,schedule,deadline,goals,habit,widget,sync,team
```

**改进点：**
- 移除逗号后的空格（+8 字符）
- 移除重复词（task manager → task）
- 移除复数形式（reminders → reminder）
- 移除标题中已有的词
- 添加更多相关关键词

### 描述开场

**优化前：**
```
MyTasks is a comprehensive task management solution designed
to help busy professionals organize their daily activities
and boost productivity.
```

**优化后：**
```
Forget missed deadlines. MyTasks keeps every task, reminder,
and project in one place—so you focus on doing, not remembering.
Trusted by 500,000+ professionals.
```

**改进点：**
- 以用户痛点开篇
- 具体收益（而非泛泛的 "boost productivity"）
- 包含社会认同
- 关键词自然，无堆砌

### 截图说明文字演进

| 版本 | 说明文字 | 问题 |
|---------|---------|-------|
| 优化前 | "Task List Feature" | 以功能为中心，被动 |
| 更好 | "Create Task Lists" | 动作动词，但仍以功能为主 |
| 最佳 | "Never Miss a Deadline" | 以收益为中心，富有情感 |

---

## 工具与参考资料

### 脚本

| 脚本 | 用途 | 用法 |
|--------|---------|-------|
| [keyword_analyzer.py](scripts/keyword_analyzer.py) | 分析关键词的搜索量和竞争度 | `python keyword_analyzer.py --keywords "todo,task,planner"` |
| [metadata_optimizer.py](scripts/metadata_optimizer.py) | 校验元数据的字符限制和密度 | `python metadata_optimizer.py --platform ios --title "App Title"` |
| [competitor_analyzer.py](scripts/competitor_analyzer.py) | 提取并比较竞争对手关键词 | `python competitor_analyzer.py --competitors "App1,App2,App3"` |
| [aso_scorer.py](scripts/aso_scorer.py) | 计算整体 ASO 健康分 | `python aso_scorer.py --app-id com.example.app` |
| [ab_test_planner.py](scripts/ab_test_planner.py) | 规划测试并计算样本量 | `python ab_test_planner.py --cvr 0.05 --lift 0.10` |
| [review_analyzer.py](scripts/review_analyzer.py) | 分析评论情感和主题 | `python review_analyzer.py --app-id com.example.app` |
| [launch_checklist.py](scripts/launch_checklist.py) | 生成特定平台的发布检查清单 | `python launch_checklist.py --platform ios` |
| [localization_helper.py](scripts/localization_helper.py) | 管理多语言元数据 | `python localization_helper.py --locales "en,es,de,ja"` |

### 参考资料

| 文档 | 内容 |
|----------|---------|
| [platform-requirements.md](references/platform-requirements.md) | iOS 和 Android 元数据规范、视觉素材要求 |
| [aso-best-practices.md](references/aso-best-practices.md) | 优化策略、评分管理、发布战术 |
| [keyword-research-guide.md](references/keyword-research-guide.md) | 研究方法、评估框架、跟踪 |

### 素材

| 模板 | 用途 |
|----------|---------|
| [aso-audit-template.md](assets/aso-audit-template.md) | 应用商店列表的结构化审计检查清单 |

---

## 平台注意事项

| 平台 / 约束 | 行为 / 影响 |
|-----------------------|-------------------|
| iOS 关键词更改 | 需要提交应用 |
| iOS 推广文案 | 无需应用更新即可编辑 |
| Android 元数据更改 | 1-2 小时内被索引 |
| Android 关键词字段 | 无 — 改用描述 |
| 关键词搜索量数据 | 仅为估算；无官方来源 |
| 竞争对手数据 | 仅限公开列表 |

**何时不应使用本技能：** Web 应用（使用 Web SEO）、企业/内部应用、仅 TestFlight 的测试版，或付费广告策略。

---

## 相关技能

| 技能 | 集成点 |
|-------|-------------------|
| [content-creator](../content-creator/) | 应用描述文案撰写 |
| [marketing-demand-acquisition](../marketing-demand-acquisition/) | 发布推广活动 |
| [marketing-strategy-pmm](../marketing-strategy-pmm/) | 上市规划 |

## 主动触发条件

- **标题中无关键词优化** → 应用标题是排名第一的因素。包含首选关键词。
- **截图未展示价值** → 截图应讲述一个故事，而非展示界面。
- **无评分策略** → 低于 4.0 星会扼杀转化。实施应用内评分提示。
- **描述堆砌关键词** → 含关键词的自然语言胜过关键词堆砌。

## 输出产物

| 当你请求…… | 你会得到…… |
|---------------------|------------|
| "ASO audit" | 含优先级修复项的完整应用商店列表审计 |
| "Keyword research" | 含搜索量和难度评分的关键词列表 |
| "Optimize my listing" | 重写后的标题、副标题、描述、关键词字段 |

## 沟通

所有输出都经过质量验证：
- 自我验证：来源归属、假设审计、置信度评分
- 输出格式：Bottom Line → What（含置信度）→ Why → How to Act
- 仅给结果。每项发现都标注：🟢 已验证、🟡 中等、🔴 假设。
