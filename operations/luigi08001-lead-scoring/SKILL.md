---
name: lead-scoring
description: |
  为 HubSpot 和其他 CRM 设置并自动进行潜在客户评分。当用户想要对潜在客户进行评分、定义 MQL/SQL 标准、构建评分矩阵、配置生命周期阶段、实施参与度评分或自动化潜在客户资格时使用。仅具有评分框架和分步 HubSpot 设置指南的指导技能。
description_en: "Set up and automate lead scoring for HubSpot and other CRMs. Use when the user wants to score leads, define MQL/SQL criteria, build a scoring matrix, configure lifecycle stages, implement engagement scoring, or automate lead qualification. A guidance-only skill with scoring frameworks and step-by-step HubSpot setup guides."
description_ar: "إعداد وأتمتة تقييم العملاء المحتملين في HubSpot وأنظمة CRM الأخرى. يُستخدم عندما يريد المستخدم تقييم العملاء المحتملين، أو تعريف معايير MQL/SQL، أو بناء مصفوفة تقييم، أو تهيئة مراحل دورة الحياة، أو تطبيق تقييم التفاعل، أو أتمتة تأهيل العملاء المحتملين. مهارة إرشادية تتضمن إطار التقييم ودليل إعداد HubSpot خطوة بخطوة."
description_ms: "Skor petunjuk secara automatik untuk HubSpot dan CRM lain Tetapan. Gunakan apabila pengguna ingin menilai petunjuk, mentakrifkan kriteria MQL/SQL, membina matriks pemarkahan, mengkonfigurasi peringkat kitaran hayat, melaksanakan pemarkahan penglibatan atau mengautomasikan kelayakan petunjuk. Hanya Kemahiran panduan dengan rangka kerja pemarkahan dan panduan langkah demi langkah HubSpot Tetapan."
description_vi: "Tích hợp HubSpot và các CRM khác Cài đặt và tự động chấm điểm khách hàng tiềm năng. Sử dụng khi người dùng muốn chấm điểm khách hàng tiềm năng, xác định tiêu chí MQL/SQL, xây dựng ma trận chấm điểm, định cấu hình giai đoạn vòng đời, triển khai chấm điểm mức độ tương tác hoặc tự động hóa việc đủ điều kiện của khách hàng tiềm năng. Chỉ Kỹ năng hướng dẫn với khung chấm điểm và hướng dẫn HubSpot Cài đặt từng bước."
metadata:
  openclaw:
    requires:
      env:
        - HUBSPOT_ACCESS_TOKEN
    primaryCredential: HUBSPOT_ACCESS_TOKEN
    credentialNotes: "Required for HubSpot API access to configure scoring properties and workflows. For Salesforce, set SALESFORCE_ACCESS_TOKEN instead."
---

# Lead Scoring Autopilot — AI-Powered Scoring for HubSpot & CRMs

## Overview

Lead scoring is the process of assigning numerical values to leads based on their likelihood to convert into customers. This systematic approach helps sales and marketing teams prioritize their efforts on the most promising prospects, dramatically improving conversion rates and ROI.

This skill provides you with frameworks, templates, and automation tools to implement comprehensive lead scoring across major CRM platforms, with special focus on HubSpot integration.

## Table of Contents

1. [Understanding Lead Scoring](#understanding-lead-scoring)
2. [Lead Scoring Components](#lead-scoring-components)
3. [Setting Up Your Scoring Model](#setting-up-your-scoring-model)
4. [Platform-Specific Implementation](#platform-specific-implementation)
5. [Advanced Scoring Techniques](#advanced-scoring-techniques)
6. [Monitoring and Optimization](#monitoring-and-optimization)
7. [Common Pitfalls and Solutions](#common-pitfalls-and-solutions)

## Understanding Lead Scoring

### What Makes a Good Lead?

Before diving into scoring mechanisms, you need to understand what makes a lead valuable to your business. Great lead scoring combines two critical dimensions:

**Explicit Scoring (Demographic Fit)**
- Company size, industry, location
- Job title, seniority, department
- Budget indicators, technology stack

**Implicit Scoring (Behavioral Engagement)**
- Website activity, content consumption
- Email engagement, social media interaction
- Sales interaction history, meeting attendance

### Lead Scoring vs. Lead Grading

Many organizations confuse scoring with grading:

- **Lead Score**: Measures interest level (behavior-based, changes frequently)
- **Lead Grade**: Measures fit (demographic-based, relatively static)

Combine both for maximum effectiveness: A+25 means excellent fit with high interest.

## Lead Scoring Components

### 1. Demographic Scoring (Fit Score)

#### Company-Level Attributes

**Industry Scoring** (0-20 points)
- Perfect fit industries: +20 points
- Good fit industries: +10 points
- Poor fit industries: -5 points
- Exclude list industries: -50 points

Example for B2B SaaS:
- Technology/Software: +20
- Professional Services: +15
- Financial Services: +15
- Healthcare: +10
- Retail: +5
- Government: -5
- Non-profit: -10

**Company Size Scoring** (0-25 points)
- Ideal size range (e.g., 100-1000 employees): +25
- Acceptable range (50-99 or 1001-5000): +15
- Too small (<10 employees): -10
- Too large (>10,000 employees): -5

**Revenue Indicators** (0-20 points)
- Public revenue data in target range: +20
- Funding announcements (Series B+): +15
- Fast-growing company indicators: +10
- Financial distress indicators: -15

#### Individual-Level Attributes

**Job Title Scoring** (0-30 points)
- Decision makers (CEO, CTO, VP): +30
- Influencers (Director, Manager): +20
- Users (Coordinator, Specialist): +10
- Students, job seekers: -10

**Seniority Levels** (0-15 points)
- C-level: +15
- VP level: +12
- Director level: +10
- Manager level: +8
- Individual contributor: +5
- Intern/entry level: +2

**Department Relevance** (0-15 points)
- Primary buying department: +15
- Secondary influence departments: +10
- Unrelated departments: +2
- Departments that typically block: -5

### 2. Behavioral Scoring (Interest Score)

#### Website Engagement

**Page Visit Scoring** (1-10 points per visit)
- Pricing page: +10 points
- Product demo page: +8 points
- Case studies: +6 points
- Blog posts: +2 points
- Careers page: -2 points
- Multiple visits to same page: diminishing returns (50% after 3rd visit)

**Time on Site** (0-5 points)
- >5 minutes: +5 points
- 2-5 minutes: +3 points
- 30 seconds-2 minutes: +1 point
- <30 seconds: 0 points

**Download Actions** (5-20 points)
- White papers: +15 points
- Product datasheets: +12 points
- Case studies: +10 points
- Blog content: +5 points
- General resources: +3 points

#### Email Engagement

**Email Interaction Scoring**
- Email open: +2 points
- Link click: +5 points
- Multiple link clicks: +3 points each
- Forward/share: +8 points
- Reply: +15 points
- Unsubscribe: -10 points
- Marked as spam: -20 points

**Email Campaign Performance**
- Opened all emails in sequence: +10 points
- Clicked multiple campaigns: +15 points
- Progressive engagement (opening more over time): +8 points
- Declining engagement: -5 points

#### Social Media Engagement

**LinkedIn Activity** (2-10 points)
- Company page follow: +5 points
- Content share: +8 points
- Comment on posts: +10 points
- Direct connection request: +12 points

**Twitter Engagement** (1-5 points)
- Follow company account: +3 points
- Retweet content: +4 points
- Reply to posts: +5 points

#### Event Participation

**Webinar Engagement** (10-25 points)
- Registration: +10 points
- Attendance (full): +15 points
- Partial attendance: +8 points
- Q&A participation: +5 points
- No-show after registration: -3 points

**Trade Show/Conference** (15-30 points)
- Booth visit: +15 points
- Demo request: +25 points
- Literature request: +10 points
- Business card exchange: +20 points

### 3. Intent Signal Scoring

#### Third-Party Intent Data

**Research Activity** (5-20 points)
- Researching your solution category: +15 points
- Researching competitors: +10 points
- Reading comparison content: +12 points
- Looking at implementation guides: +20 points

**Technographic Changes** (10-25 points)
- Adding complementary technologies: +15 points
- Removing competing solutions: +25 points
- Technology stack expansion: +10 points
- Infrastructure investments: +12 points

#### First-Party Intent Signals

**Content Consumption Patterns** (5-15 points)
- Bottom-funnel content (ROI calculators): +15 points
- Implementation content: +12 points
- Comparison content: +10 points
- Educational content: +5 points

**Search Behavior** (3-12 points)
- Branded searches: +12 points
- Solution category searches: +8 points
- Implementation-focused searches: +10 points
- Problem-focused searches: +5 points

## Setting Up Your Scoring Model

### Phase 1: Historical Analysis

Before implementing lead scoring, analyze your existing customer data:

1. **Customer Profile Analysis**
   - Export all customers from last 12 months
   - Identify common demographic attributes
   - Note typical engagement patterns before conversion
   - Calculate average deal size by customer type

2. **Lead Source Performance**
   - Analyze conversion rates by traffic source
   - Identify highest-value lead sources
   - Weight scoring based on source quality
   - Account for lead source in initial scoring

3. **Sales Team Input**
   - Interview sales team on ideal customer profiles
   - Understand lead qualification criteria
   - Identify common objections and blockers
   - Gather feedback on lead quality by attribute

### Phase 2: Model Design

**Step 1: Define Scoring Ranges**
- Cold leads: 0-30 points
- Warm leads: 31-70 points
- Hot leads: 71-100 points
- Sales-ready leads: 100+ points

**Step 2: Assign Point Values**
Use the 100-point scale as your foundation:
- Demographic attributes: 40% of total score
- Behavioral signals: 50% of total score
- Intent signals: 10% of total score

**Step 3: Create Decay Rules**
Not all activity should count forever:
- Website visits: Decay 50% after 30 days
- Email engagement: Decay 25% after 60 days
- Content downloads: No decay for 90 days
- Event attendance: No decay for 180 days

**Step 4: Negative Scoring**
Implement negative scoring for:
- Job titles that never buy (students, interns)
- Companies outside target market
- Unsubscribe/spam activities
- Competitor employees
- Inactive engagement (no activity for 90+ days)

### Phase 3: Lifecycle Integration

**MQL (Marketing Qualified Lead) Criteria**
- Lead Score: 70+ points
- Demographic Grade: B+ or higher
- Recent activity: Within last 30 days
- Required information: Email, company, role

**SQL (Sales Qualified Lead) Criteria**
- Lead Score: 85+ points
- Demographic Grade: A- or higher
- Budget qualification: Completed
- Timeline: Within 6-12 months
- Decision-making authority: Confirmed

**Opportunity Creation Criteria**
- Lead Score: 95+ points
- All qualification criteria met
- Discovery call completed
- Budget and timeline confirmed

## Platform-Specific Implementation

### HubSpot Lead Scoring

HubSpot offers native lead scoring with custom properties and workflows. Here's how to set it up:

**Step 1: Create Scoring Properties**
1. Go to Settings > Properties > Contact Properties
2. Create custom number properties:
   - "Lead Score" (number field, 0-200 range)
   - "Demographic Score" (number field, 0-100 range)
   - "Behavioral Score" (number field, 0-100 range)
   - "Last Score Update" (date field)

**Step 2: Build Scoring Workflows**
Create separate workflows for each scoring component:

*Demographic Scoring Workflow:*
- Trigger: Contact is created or updated
- Conditions: Check company size, industry, job title
- Actions: Set property value for demographic score
- Re-enrollment: Yes (when property changes)

*Behavioral Scoring Workflow:*
- Trigger: Contact activity (page views, email opens, etc.)
- Conditions: Activity type and recency
- Actions: Increment behavioral score
- Re-enrollment: Yes

*Score Decay Workflow:*
- Trigger: Daily at 9 AM
- Conditions: Last activity date > 30 days ago
- Actions: Reduce behavioral score by 25%
- Re-enrollment: Yes

**Step 3: Create Lists**
Build smart lists based on lead scores:
- Cold Leads (0-30 points)
- Warm Leads (31-70 points)
- Hot Leads (71-100 points)
- MQLs (70+ points + recent activity)
- SQLs (85+ points + qualification)

### Salesforce Lead Scoring

**Step 1: Custom Fields**
Create custom fields on Lead and Contact objects:
- Lead_Score__c (Number, 2 decimal places)
- Demographic_Score__c (Number)
- Behavioral_Score__c (Number)
- Score_Last_Updated__c (Date/Time)

**Step 2: Process Builder/Flow**
Build processes to update scores:
- Lead/Contact creation
- Activity logging
- Email engagement
- Website activity (via Pardot/Marketing Cloud)

**Step 3: Lead Assignment Rules**
Update lead assignment rules to consider lead scores:
- High scores to senior reps
- Medium scores to standard queue
- Low scores to nurturing campaigns

### Pipedrive Lead Scoring

**Step 1: Custom Fields**
Add custom fields:
- Lead Score (Numeric)
- Fit Score (Dropdown: A+, A, B+, B, C+, C, D)
- Last Scored (Date)

**Step 2: Automation**
Use Pipedrive automation to:
- Update scores based on activities
- Move high-scoring leads to sales pipeline
- Trigger email sequences for different score ranges

## Advanced Scoring Techniques

### Predictive Lead Scoring

For organizations with substantial historical data, implement machine learning-based scoring:

**Data Requirements**
- 1000+ historical leads
- 100+ conversions
- 12+ months of activity data
- Clean data with outcome labels

**Algorithm Options**
- Logistic Regression (interpretable, works with small data)
- Random Forest (handles missing data well)
- XGBoost (high accuracy, feature importance)
- Neural Networks (for complex patterns)

**Implementation Steps**
1. Data preparation and feature engineering
2. Model training and validation
3. Score calibration (convert to 0-100 scale)
4. Integration with CRM platform
5. Ongoing model monitoring and retraining

### Account-Based Scoring

For B2B companies using account-based marketing:

**Account-Level Scoring**
- Company demographic fit: 40%
- Account engagement breadth: 30%
- Buying committee engagement: 20%
- Intent signals: 10%

**Multi-Contact Scoring**
- Primary contact score (weighted 40%)
- Secondary contacts (weighted 30%)
- Influencer contacts (weighted 20%)
- User-level contacts (weighted 10%)

### Dynamic Scoring Adjustments

**Seasonal Adjustments**
- Increase scoring during peak buying seasons
- Adjust for industry-specific cycles
- Account for economic conditions
- Modify for competitive landscape changes

**Campaign-Specific Scoring**
- Boost scores for specific campaign participants
- Adjust based on campaign performance
- Apply temporary scoring lifts for promotions
- Account for event-driven engagement

## Monitoring and Optimization

### Key Metrics to Track

**Model Performance Metrics**
- Precision: Percentage of high-scored leads that convert
- Recall: Percentage of conversions caught by scoring
- F1 Score: Harmonic mean of precision and recall
- ROC AUC: Overall model discrimination ability

**Business Impact Metrics**
- MQL to SQL conversion rate by score range
- Sales cycle length by lead score
- Deal size correlation with lead score
- Revenue attribution by scored leads

### A/B Testing Framework

**Test Scenarios**
- Different point allocations
- Scoring thresholds for MQL/SQL
- Decay rate variations
- New scoring attributes

**Testing Protocol**
1. Split leads randomly into control/test groups
2. Apply different scoring models
3. Measure conversion rates over 90 days
4. Statistical significance testing (95% confidence)
5. Implement winning variation

### Continuous Improvement Process

**Monthly Reviews**
- Score distribution analysis
- False positive/negative identification
- Sales feedback incorporation
- Performance metric updates

**Quarterly Model Updates**
- Retrain predictive models
- Adjust point allocations
- Update demographic criteria
- Refine behavioral weightings

**Annual Scoring Overhaul**
- Complete customer profile analysis
- Market condition assessment
- Competitive landscape review
- Technology stack evaluation

## Common Pitfalls and Solutions

### Pitfall 1: Over-Complicated Models

**Problem**: Too many variables make the model hard to understand and maintain.

**Solution**: Start with 10-15 key variables that explain 80% of conversions. Add complexity gradually based on performance improvements.

### Pitfall 2: Static Scoring

**Problem**: Scoring models that never change become less accurate over time.

**Solution**: Implement automated decay, regular review cycles, and feedback loops from sales teams.

### Pitfall 3: Ignoring Data Quality

**Problem**: Poor data quality leads to inaccurate scoring and bad decisions.

**Solution**: Implement data validation rules, regular cleaning processes, and progressive profiling strategies.

### Pitfall 4: Not Aligning with Sales

**Problem**: Scoring criteria don't match what sales teams know converts.

**Solution**: Regular collaboration sessions, feedback mechanisms, and joint optimization efforts.

### Pitfall 5: Focusing Only on Demographics

**Problem**: Demographic-only scoring misses engaged prospects who don't fit the "ideal" profile.

**Solution**: Balance demographic fit with behavioral engagement and intent signals.

## Getting Started Checklist

### Week 1: Foundation
- [ ] Define ideal customer profile
- [ ] Analyze historical conversion data
- [ ] Interview sales team on lead quality
- [ ] Set up basic scoring properties in CRM

### Week 2: Model Design
- [ ] Create initial scoring matrix
- [ ] Design demographic scoring criteria
- [ ] Define behavioral scoring rules
- [ ] Set MQL/SQL thresholds

### Week 3: Implementation
- [ ] Build scoring workflows/automation
- [ ] Create lead scoring reports/dashboards
- [ ] Set up decay rules
- [ ] Train team on new process

### Week 4: Testing and Refinement
- [ ] Test scoring on sample leads
- [ ] Validate score accuracy with sales
- [ ] Adjust point allocations
- [ ] Document final model

### Month 2-3: Optimization
- [ ] Monitor conversion rates by score
- [ ] Gather sales feedback
- [ ] Adjust thresholds based on performance
- [ ] Implement advanced features

## Integration with Marketing Automation

### Email Marketing Integration

**Campaign Scoring**
- Segment campaigns by lead score ranges
- Personalize content based on scoring
- Adjust send frequency by engagement level
- Track score changes from email activity

**Drip Campaign Triggers**
- High score leads → immediate sales handoff
- Medium score leads → nurturing sequences
- Low score leads → educational content
- Negative scores → re-engagement campaigns

### Content Marketing Integration

**Dynamic Content Display**
- Show pricing for high-scored visitors
- Display case studies for medium scores
- Offer educational content for low scores
- Customize CTAs based on scoring

**Content Scoring Impact**
- Track which content drives highest scores
- Optimize content for scoring criteria
- Create score-specific content paths
- Measure content ROI by score attribution

## Advanced CRM Integration

### Salesforce Integration

Use Salesforce's Einstein Lead Scoring for enhanced capabilities:
- Automatic model training and updates
- Score explanation features
- Integration with Sales Cloud Einstein
- Advanced reporting and analytics

### HubSpot Integration

Leverage HubSpot's predictive lead scoring:
- Machine learning-based scoring
- Automatic model optimization
- Integration with marketing workflows
- Advanced attribution reporting

### Custom API Integration

For advanced users, build custom scoring systems:
- Real-time scoring updates
- External data source integration
- Custom algorithm implementation
- Advanced analytics and reporting

## Conclusion

Effective lead scoring transforms marketing and sales performance by focusing efforts on the most promising prospects. Start with a simple model based on your ideal customer profile and engagement patterns, then evolve toward more sophisticated approaches as you gather data and experience.

Remember: the best lead scoring system is one that your team actually uses and trusts. Focus on accuracy, simplicity, and continuous improvement rather than complexity.

The tools and templates in this skill will help you implement professional-grade lead scoring that drives real business results. Start with the basics, measure everything, and optimize based on what you learn.

---

## 中文说明

# 潜在客户评分自动驾驶 — 面向 HubSpot 与各类 CRM 的 AI 驱动评分

## 概述

潜在客户评分是根据潜在客户转化为客户的可能性为其分配数值的过程。这种系统化方法帮助销售和营销团队将精力优先投入到最有希望的潜在客户身上，从而大幅提升转化率和投资回报率。

本技能为你提供框架、模板和自动化工具，以在主流 CRM 平台上实施全面的潜在客户评分，并特别专注于 HubSpot 集成。

## 目录

1. [理解潜在客户评分](#understanding-lead-scoring)
2. [潜在客户评分组成部分](#lead-scoring-components)
3. [搭建你的评分模型](#setting-up-your-scoring-model)
4. [特定平台的实施](#platform-specific-implementation)
5. [进阶评分技巧](#advanced-scoring-techniques)
6. [监控与优化](#monitoring-and-optimization)
7. [常见陷阱与解决方案](#common-pitfalls-and-solutions)

## 理解潜在客户评分

### 什么样的潜在客户才是好客户？

在深入评分机制之前，你需要理解什么样的潜在客户对你的业务有价值。优秀的潜在客户评分结合了两个关键维度：

**显性评分（人口属性契合度）**
- 公司规模、行业、地理位置
- 职位、资历、部门
- 预算指标、技术栈

**隐性评分（行为参与度）**
- 网站活动、内容消费
- 邮件互动、社交媒体互动
- 销售互动历史、会议出席情况

### 潜在客户评分（Scoring）与潜在客户分级（Grading）

许多组织混淆了评分与分级：

- **Lead Score（评分）**：衡量兴趣程度（基于行为，频繁变化）
- **Lead Grade（分级）**：衡量契合度（基于人口属性，相对稳定）

将两者结合以获得最大效果：A+25 表示极佳的契合度加上高兴趣。

## 潜在客户评分组成部分

### 1. 人口属性评分（契合度得分）

#### 公司层级属性

**行业评分**（0-20 分）
- 完美契合的行业：+20 分
- 良好契合的行业：+10 分
- 契合度差的行业：-5 分
- 排除清单中的行业：-50 分

B2B SaaS 示例：
- 科技/软件：+20
- 专业服务：+15
- 金融服务：+15
- 医疗保健：+10
- 零售：+5
- 政府：-5
- 非营利组织：-10

**公司规模评分**（0-25 分）
- 理想规模区间（如 100-1000 名员工）：+25
- 可接受区间（50-99 或 1001-5000）：+15
- 过小（<10 名员工）：-10
- 过大（>10,000 名员工）：-5

**营收指标**（0-20 分）
- 公开营收数据落在目标区间：+20
- 融资公告（B 轮及以上）：+15
- 快速增长公司指标：+10
- 财务困境指标：-15

#### 个人层级属性

**职位评分**（0-30 分）
- 决策者（CEO、CTO、VP）：+30
- 影响者（总监、经理）：+20
- 使用者（协调员、专员）：+10
- 学生、求职者：-10

**资历层级**（0-15 分）
- C 级高管：+15
- VP 级别：+12
- 总监级别：+10
- 经理级别：+8
- 个人贡献者：+5
- 实习生/初级岗位：+2

**部门相关性**（0-15 分）
- 主要采购部门：+15
- 次要影响部门：+10
- 无关部门：+2
- 通常会阻碍的部门：-5

### 2. 行为评分（兴趣得分）

#### 网站参与度

**页面访问评分**（每次访问 1-10 分）
- 定价页面：+10 分
- 产品演示页面：+8 分
- 案例研究：+6 分
- 博客文章：+2 分
- 招聘页面：-2 分
- 多次访问同一页面：收益递减（第 3 次访问后为 50%）

**停留时长**（0-5 分）
- >5 分钟：+5 分
- 2-5 分钟：+3 分
- 30 秒-2 分钟：+1 分
- <30 秒：0 分

**下载行为**（5-20 分）
- 白皮书：+15 分
- 产品数据表：+12 分
- 案例研究：+10 分
- 博客内容：+5 分
- 一般资源：+3 分

#### 邮件参与度

**邮件互动评分**
- 邮件打开：+2 分
- 链接点击：+5 分
- 多次链接点击：每次 +3 分
- 转发/分享：+8 分
- 回复：+15 分
- 退订：-10 分
- 标记为垃圾邮件：-20 分

**邮件营销活动表现**
- 打开序列中所有邮件：+10 分
- 点击多个营销活动：+15 分
- 渐进式参与（随时间打开得越来越多）：+8 分
- 参与度下降：-5 分

#### 社交媒体参与度

**LinkedIn 活动**（2-10 分）
- 关注公司主页：+5 分
- 分享内容：+8 分
- 在帖子下评论：+10 分
- 直接连接请求：+12 分

**Twitter 互动**（1-5 分）
- 关注公司账号：+3 分
- 转推内容：+4 分
- 回复帖子：+5 分

#### 活动参与

**网络研讨会参与度**（10-25 分）
- 注册：+10 分
- 出席（全程）：+15 分
- 部分出席：+8 分
- 参与问答：+5 分
- 注册后缺席：-3 分

**展会/会议**（15-30 分）
- 展位到访：+15 分
- 演示请求：+25 分
- 资料索取：+10 分
- 名片交换：+20 分

### 3. 意图信号评分

#### 第三方意图数据

**调研活动**（5-20 分）
- 调研你的解决方案品类：+15 分
- 调研竞争对手：+10 分
- 阅读对比内容：+12 分
- 查看实施指南：+20 分

**技术栈变化**（10-25 分）
- 添加互补技术：+15 分
- 移除竞品方案：+25 分
- 技术栈扩展：+10 分
- 基础设施投资：+12 分

#### 第一方意图信号

**内容消费模式**（5-15 分）
- 漏斗底部内容（ROI 计算器）：+15 分
- 实施类内容：+12 分
- 对比类内容：+10 分
- 教育类内容：+5 分

**搜索行为**（3-12 分）
- 品牌搜索：+12 分
- 解决方案品类搜索：+8 分
- 以实施为导向的搜索：+10 分
- 以问题为导向的搜索：+5 分

## 搭建你的评分模型

### 阶段 1：历史分析

在实施潜在客户评分之前，分析你现有的客户数据：

1. **客户画像分析**
   - 导出过去 12 个月的所有客户
   - 识别共同的人口属性
   - 记录转化前的典型参与模式
   - 按客户类型计算平均成交额

2. **潜在客户来源表现**
   - 按流量来源分析转化率
   - 识别价值最高的潜在客户来源
   - 根据来源质量加权评分
   - 在初始评分中考虑潜在客户来源

3. **销售团队输入**
   - 就理想客户画像访谈销售团队
   - 理解潜在客户资格标准
   - 识别常见的异议和阻碍因素
   - 按属性收集关于潜在客户质量的反馈

### 阶段 2：模型设计

**第 1 步：定义评分区间**
- 冷线索：0-30 分
- 温线索：31-70 分
- 热线索：71-100 分
- 销售就绪线索：100+ 分

**第 2 步：分配分值**
以 100 分制为基础：
- 人口属性：占总分的 40%
- 行为信号：占总分的 50%
- 意图信号：占总分的 10%

**第 3 步：创建衰减规则**
并非所有活动都应永久计分：
- 网站访问：30 天后衰减 50%
- 邮件参与：60 天后衰减 25%
- 内容下载：90 天内不衰减
- 活动出席：180 天内不衰减

**第 4 步：负向评分**
对以下情形实施负向评分：
- 从不购买的职位（学生、实习生）
- 目标市场之外的公司
- 退订/垃圾邮件行为
- 竞争对手的员工
- 不活跃的参与（90 天以上无活动）

### 阶段 3：生命周期集成

**MQL（营销合格线索）标准**
- 潜在客户评分：70+ 分
- 人口属性分级：B+ 或更高
- 近期活动：过去 30 天内
- 必需信息：邮箱、公司、职位

**SQL（销售合格线索）标准**
- 潜在客户评分：85+ 分
- 人口属性分级：A- 或更高
- 预算资格：已确认
- 时间线：6-12 个月内
- 决策权限：已确认

**商机创建标准**
- 潜在客户评分：95+ 分
- 满足所有资格标准
- 已完成探索性通话
- 预算和时间线已确认

## 特定平台的实施

### HubSpot 潜在客户评分

HubSpot 提供带自定义属性和工作流的原生潜在客户评分。设置方法如下：

**第 1 步：创建评分属性**
1. 前往 Settings > Properties > Contact Properties
2. 创建自定义数字属性：
   - "Lead Score"（数字字段，0-200 区间）
   - "Demographic Score"（数字字段，0-100 区间）
   - "Behavioral Score"（数字字段，0-100 区间）
   - "Last Score Update"（日期字段）

**第 2 步：构建评分工作流**
为每个评分组成部分创建单独的工作流：

*人口属性评分工作流：*
- 触发器：联系人被创建或更新
- 条件：检查公司规模、行业、职位
- 操作：设置人口属性得分的属性值
- 重新加入：是（属性变化时）

*行为评分工作流：*
- 触发器：联系人活动（页面浏览、邮件打开等）
- 条件：活动类型与近期程度
- 操作：增加行为得分
- 重新加入：是

*评分衰减工作流：*
- 触发器：每日上午 9 点
- 条件：上次活动日期 > 30 天前
- 操作：将行为得分降低 25%
- 重新加入：是

**第 3 步：创建列表**
基于潜在客户评分构建智能列表：
- 冷线索（0-30 分）
- 温线索（31-70 分）
- 热线索（71-100 分）
- MQL（70+ 分 + 近期活动）
- SQL（85+ 分 + 资格确认）

### Salesforce 潜在客户评分

**第 1 步：自定义字段**
在 Lead 和 Contact 对象上创建自定义字段：
- Lead_Score__c（数字，2 位小数）
- Demographic_Score__c（数字）
- Behavioral_Score__c（数字）
- Score_Last_Updated__c（日期/时间）

**第 2 步：Process Builder/Flow**
构建流程以更新评分：
- 线索/联系人创建
- 活动记录
- 邮件参与
- 网站活动（通过 Pardot/Marketing Cloud）

**第 3 步：线索分配规则**
更新线索分配规则以考虑潜在客户评分：
- 高分分配给资深销售代表
- 中分分配给标准队列
- 低分分配给培育营销活动

### Pipedrive 潜在客户评分

**第 1 步：自定义字段**
添加自定义字段：
- Lead Score（数值型）
- Fit Score（下拉菜单：A+、A、B+、B、C+、C、D）
- Last Scored（日期）

**第 2 步：自动化**
使用 Pipedrive 自动化来：
- 根据活动更新评分
- 将高分线索移入销售管道
- 为不同评分区间触发邮件序列

## 进阶评分技巧

### 预测性潜在客户评分

对于拥有大量历史数据的组织，可实施基于机器学习的评分：

**数据要求**
- 1000+ 历史线索
- 100+ 转化
- 12+ 个月的活动数据
- 带结果标签的干净数据

**算法选项**
- 逻辑回归（可解释，适用于小数据）
- 随机森林（很好地处理缺失数据）
- XGBoost（高准确率，特征重要性）
- 神经网络（适用于复杂模式）

**实施步骤**
1. 数据准备与特征工程
2. 模型训练与验证
3. 评分校准（转换为 0-100 制）
4. 与 CRM 平台集成
5. 持续的模型监控与再训练

### 基于客户的评分

对于使用基于客户营销（ABM）的 B2B 公司：

**客户层级评分**
- 公司人口属性契合度：40%
- 客户参与广度：30%
- 采购委员会参与度：20%
- 意图信号：10%

**多联系人评分**
- 主要联系人得分（加权 40%）
- 次要联系人（加权 30%）
- 影响者联系人（加权 20%）
- 使用者层级联系人（加权 10%）

### 动态评分调整

**季节性调整**
- 在采购高峰季提高评分
- 针对特定行业周期进行调整
- 考虑经济状况
- 针对竞争格局变化进行修改

**特定营销活动评分**
- 为特定营销活动参与者提升评分
- 根据营销活动表现进行调整
- 为促销活动应用临时评分提升
- 考虑由活动驱动的参与

## 监控与优化

### 需要追踪的关键指标

**模型表现指标**
- 精确率：高分线索中实现转化的百分比
- 召回率：被评分捕获的转化的百分比
- F1 分数：精确率与召回率的调和平均数
- ROC AUC：模型整体区分能力

**业务影响指标**
- 按评分区间的 MQL 到 SQL 转化率
- 按潜在客户评分的销售周期长度
- 成交额与潜在客户评分的相关性
- 按已评分线索的营收归因

### A/B 测试框架

**测试场景**
- 不同的分值分配
- MQL/SQL 的评分阈值
- 衰减率变化
- 新的评分属性

**测试协议**
1. 将线索随机分为对照组/测试组
2. 应用不同的评分模型
3. 在 90 天内衡量转化率
4. 统计显著性检验（95% 置信度）
5. 实施胜出方案

### 持续改进流程

**每月复盘**
- 评分分布分析
- 误报/漏报识别
- 纳入销售反馈
- 更新表现指标

**每季度模型更新**
- 重新训练预测模型
- 调整分值分配
- 更新人口属性标准
- 优化行为权重

**每年评分大修**
- 完整的客户画像分析
- 市场状况评估
- 竞争格局审查
- 技术栈评估

## 常见陷阱与解决方案

### 陷阱 1：模型过于复杂

**问题**：变量过多会使模型难以理解和维护。

**解决方案**：从能解释 80% 转化的 10-15 个关键变量入手，根据表现改进逐步增加复杂度。

### 陷阱 2：静态评分

**问题**：从不变化的评分模型会随时间推移而准确度下降。

**解决方案**：实施自动衰减、定期复盘周期以及来自销售团队的反馈闭环。

### 陷阱 3：忽视数据质量

**问题**：糟糕的数据质量会导致评分不准确和错误决策。

**解决方案**：实施数据验证规则、定期清洗流程和渐进式信息收集策略。

### 陷阱 4：未与销售对齐

**问题**：评分标准与销售团队所知的转化因素不匹配。

**解决方案**：定期协作会议、反馈机制和共同优化的努力。

### 陷阱 5：只关注人口属性

**问题**：仅靠人口属性评分会遗漏那些不符合"理想"画像但已积极参与的潜在客户。

**解决方案**：在人口属性契合度与行为参与度及意图信号之间取得平衡。

## 入门清单

### 第 1 周：基础

- [ ] 定义理想客户画像
- [ ] 分析历史转化数据
- [ ] 就潜在客户质量访谈销售团队
- [ ] 在 CRM 中设置基础评分属性

### 第 2 周：模型设计

- [ ] 创建初始评分矩阵
- [ ] 设计人口属性评分标准
- [ ] 定义行为评分规则
- [ ] 设定 MQL/SQL 阈值

### 第 3 周：实施

- [ ] 构建评分工作流/自动化
- [ ] 创建潜在客户评分报表/仪表盘
- [ ] 设置衰减规则
- [ ] 就新流程对团队进行培训

### 第 4 周：测试与优化

- [ ] 在样本线索上测试评分
- [ ] 与销售一起验证评分准确性
- [ ] 调整分值分配
- [ ] 记录最终模型

### 第 2-3 个月：优化

- [ ] 按评分监控转化率
- [ ] 收集销售反馈
- [ ] 根据表现调整阈值
- [ ] 实施进阶功能

## 与营销自动化集成

### 邮件营销集成

**营销活动评分**
- 按潜在客户评分区间细分营销活动
- 基于评分个性化内容
- 按参与度调整发送频率
- 追踪邮件活动带来的评分变化

**滴灌营销活动触发器**
- 高分线索 → 立即移交销售
- 中分线索 → 培育序列
- 低分线索 → 教育类内容
- 负分 → 重新激活营销活动

### 内容营销集成

**动态内容展示**
- 向高分访客展示定价
- 向中分访客展示案例研究
- 为低分访客提供教育类内容
- 基于评分自定义 CTA

**内容评分影响**
- 追踪哪些内容带来最高评分
- 针对评分标准优化内容
- 创建特定评分的内容路径
- 按评分归因衡量内容 ROI

## 进阶 CRM 集成

### Salesforce 集成

使用 Salesforce 的 Einstein Lead Scoring 以获得增强能力：
- 自动模型训练与更新
- 评分解释功能
- 与 Sales Cloud Einstein 集成
- 进阶报表与分析

### HubSpot 集成

利用 HubSpot 的预测性潜在客户评分：
- 基于机器学习的评分
- 自动模型优化
- 与营销工作流集成
- 进阶归因报表

### 自定义 API 集成

对于进阶用户，可构建自定义评分系统：
- 实时评分更新
- 外部数据源集成
- 自定义算法实现
- 进阶分析与报表

## 结语

有效的潜在客户评分通过将精力聚焦于最有希望的潜在客户来变革营销与销售表现。从基于理想客户画像和参与模式的简单模型入手，随着积累数据与经验，再演进到更精密的方法。

请记住：最好的潜在客户评分系统是你的团队真正会使用并信任的系统。请专注于准确性、简洁性和持续改进，而非复杂性。

本技能中的工具和模板将帮助你实施能带来真正业务成果的专业级潜在客户评分。从基础入手，衡量一切，并根据所学进行优化。