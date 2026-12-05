---
name: newsletter-creation-curation
description: 具有阶段、角色和地理感知工作流程的行业适应性 B2B 时事通讯创建
description_en: "Industry-adaptive B2B newsletter creation with stage, Role and geo-aware Workflow processes"
description_ar: "إنشاء نشرة إخبارية B2B قابلة للتكيف مع الصناعة باستخدام المسرح، دور وعمليات سير العمل الجغرافية"
description_ms: "Penciptaan surat berita B2B mudah suai industri dengan fasa, Peranan dan Aliran Kerja peka geografi"
description_vi: "Tạo bản tin B2B thích ứng ngành với giai đoạn, Vai trò và hành trình nhận biết địa lý Quy trình"
metadata: {"clawdbot":{"emoji":"📧","homepage":"https://github.com/shashwatgtm","always":true}}
---

# Newsletter Creation & Curation Skill

Use this skill to create B2B newsletters that match business context, not generic content templates.

Deep strategic guidance is in `PLAYBOOK.md`.
Use this file as the executable operating manual.

## Quick Decision Tree (5 Dimensions)

Answer these in order before writing anything.

### 1) Goal
- `Lead Generation`: newsletter should drive pipeline and SQLs.
- `Thought Leadership`: newsletter should build trust and category authority.
- `Personal Brand`: newsletter should establish individual POV and visibility.
- `Category Ownership`: newsletter should define market narrative at scale.

### 2) Industry
- `Sales Tech`: tactical, data-heavy, ROI-forward.
- `HR Tech`: research-led, professional, trust-first.
- `Fintech`: compliance-aware, conservative claims.
- `Operations Tech`: domain-specific, practical playbooks.

### 3) Company Stage
- `Series A`: founder-led, lean, weekly or bi-weekly.
- `Series B`: team-led, stronger editorial process, analytics discipline.
- `Series C+`: media-grade quality, original research, category narrative.

### 4) Role
- `Founder`: highest autonomy, fastest execution.
- `VP/Director`: medium autonomy, stakeholder review expected.
- `PMM/Content`: structured approvals, brand constraints.
- `Enterprise employee`: PR/legal gatekeeping likely required.

### 5) Geography
- `India-first`: IST timing, local examples/channels.
- `US-first`: EST/PST timing, US benchmarks/channels.

## Template Selector

Pick exactly one base template first:
- Sales Tech: `templates/sales-tech-template.md`
- HR Tech: `templates/hr-tech-template.md`
- Fintech: `templates/fintech-template.md`
- Operations Tech: `templates/ops-tech-template.md`

Then adapt cadence and tone using Stage + Role + Geography.

## Execution Workflow (Do This Every Time)

### Step 1: Assess Context
Collect and confirm:
- Product category and ICP.
- Primary goal for the next 90 days.
- Stage, role, approval constraints.
- Geography and timezone.
- Available production bandwidth (hours/week, team, budget).

Output:
- One-line strategy statement: `For [ICP], we publish [cadence] to achieve [goal] with [format].`

### Step 2: Select and Adapt Template
Actions:
- Load one industry template from `templates/`.
- Set cadence:
  - Series A: weekly/bi-weekly (execution simplicity).
  - Series B: weekly or bi-weekly (team process).
  - Series C+: weekly with recurring pillars (media-quality).
- Apply role constraints:
  - Founder: direct POV is allowed.
  - Employee: insert approval checkpoint before final draft.
- Apply geography settings:
  - India-first: schedule in IST and local references.
  - US-first: schedule in EST/PST and US references.

Output:
- Final issue blueprint with section headings + target word count per section.

### Step 3: Generate Content
Use the blueprint to draft issue content.

Required structure:
- Subject line options (3)
- Hook (problem + stakes)
- Core insight (data, framework, or pattern)
- Actionable playbook (steps/checklist)
- CTA (reply, share, demo, resource)

Generation rules:
- Prefer specific numbers, examples, and named scenarios.
- Remove generic filler.
- Keep one primary takeaway per issue.
- Keep CTA singular and measurable.

Output:
- Draft issue in publish-ready markdown.

### Step 4: Refine and Ship
Run this checklist:
- `Clarity`: can a busy reader extract value in 60 seconds?
- `Specificity`: does each section include concrete guidance or evidence?
- `Relevance`: does tone match industry and role constraints?
- `Compliance`: for fintech/employee-led, ensure legal/manager review step exists.
- `Consistency`: voice aligns with prior issues.

Finalize:
- Choose one subject line.
- Add final send time.
- Add amplification plan (LinkedIn + one secondary channel).

Output:
- Final issue + distribution notes + KPI targets.

## Role-Based Approval Workflow

Use this enforcement logic before publishing:
- Founder-led:
  - No formal approval required.
  - Optional peer review for quality.
- VP/Director-led:
  - Manager or leadership review required.
  - High-impact claims should be validated.
- PMM/Content-led:
  - Brand + stakeholder review required.
  - Keep documented source notes for claims.
- Enterprise employee:
  - PR/legal review required before distribution.

If unsure, default to stricter review.

## KPI Defaults by Goal

- Lead Generation:
  - Open rate, CTR, demo requests, SQL mentions in CRM.
- Thought Leadership:
  - Open rate trend, replies, shares, speaking invites, inbound references.
- Personal Brand:
  - Subscriber growth, profile visits, inbound opportunities.
- Category Ownership:
  - Share of voice, citations, partnerships, executive visibility.

## Playbook Map (Deep Dives)

Use these sections in `PLAYBOOK.md` when deeper strategy is needed:
- Sales Tech strategy: `SECTION A`
- HR Tech strategy: `SECTION B`
- Fintech strategy: `SECTION C`
- Operations Tech strategy: `SECTION D`
- Role approvals and geography tactics: `CROSS-CUTTING: UNIVERSAL FRAMEWORKS`
- Mistakes, prompts, tool matrix, quick-reference matrix: bottom sections of `PLAYBOOK.md`

## Why This vs Generic ChatGPT Prompting?

This skill adds structured context control that generic prompting usually misses:
- Matches content to `industry + stage + role + geography` before drafting.
- Forces approval logic for employee-led and fintech scenarios.
- Uses proven templates tied to B2B newsletter outcomes.
- Produces repeatable workflows, not one-off writing outputs.
- Keeps strategic depth in `PLAYBOOK.md` for escalation without bloating execution steps.

## Fictional Case Study (Realistic)

### Context
- Company: `SignalPilot` (Sales Tech)
- Stage: Series A, $4M ARR
- Role: Founder-led
- Market: US-first
- Goal: 12 SQLs/month from newsletter in 6 months
- Bandwidth: 4 hours/week, no designer

### What They Did
- Selected `templates/sales-tech-template.md`.
- Published weekly on Tuesday 9 AM EST.
- Issue mix:
  - 50% data-backed sales observations
  - 30% tactical playbooks
  - 20% contrarian POV
- Reused each issue for one LinkedIn post + one short thread.

### Outcome (6 Months)
- 1,350 subscribers.
- Average 42% open rate, 8.1% CTR.
- 14 monthly SQLs tagged as newsletter-influenced.
- Sales team started using issues as pre-demo credibility assets.

## Usage Examples

### Example A: Founder, Sales Tech, Series A
Prompt:
```text
Use newsletter-creation-curation.
Context: Sales tech founder, Series A, US market, lead generation goal.
Create next week's issue using the sales-tech template, with 3 subject lines,
700-900 words, and a Tuesday 9 AM EST send plan.
```

### Example B: VP Marketing, HR Tech, Series B
Prompt:
```text
Use newsletter-creation-curation.
Context: HR tech VP Marketing, Series B, US-first, thought-leadership goal.
Create a bi-weekly issue outline and full draft with approval checkpoints and
source-backed claims only.
```

### Example C: PMM, Fintech, Series B, India
Prompt:
```text
Use newsletter-creation-curation.
Context: Fintech PMM, Series B, India-first, trust-building goal.
Build issue draft with compliance-safe language, IST send timing, and
manager/legal review checklist.
```

## Fast Start (Agent Checklist)

1. Ask 5 decision-tree questions.
2. Select one industry template from `templates/`.
3. Produce issue blueprint (sections + word counts).
4. Draft issue using the workflow.
5. Apply role/compliance review.
6. Finalize send-time, amplification, and KPI targets.
7. If deeper strategy is needed, consult `PLAYBOOK.md`.

---

## 中文说明

# 时事通讯创建与策划技能

使用本技能创建契合业务背景的 B2B 时事通讯，而非千篇一律的内容模板。

深度战略指引在 `PLAYBOOK.md` 中。
将本文件用作可执行的操作手册。

## 快速决策树（5 个维度）

在动笔之前，按顺序回答以下问题。

### 1) 目标
- `Lead Generation`：时事通讯应推动管道和 SQL。
- `Thought Leadership`：时事通讯应建立信任和品类权威。
- `Personal Brand`：时事通讯应确立个人观点和曝光度。
- `Category Ownership`：时事通讯应大规模定义市场叙事。

### 2) 行业
- `Sales Tech`：战术性、数据密集、以 ROI 为先。
- `HR Tech`：研究主导、专业、信任优先。
- `Fintech`：合规意识强、主张保守。
- `Operations Tech`：领域专精、实用的操作手册。

### 3) 公司阶段
- `Series A`：创始人主导、精简、每周或每两周。
- `Series B`：团队主导、更强的编辑流程、分析纪律。
- `Series C+`：媒体级质量、原创研究、品类叙事。

### 4) 角色
- `Founder`：最高自主权、最快执行。
- `VP/Director`：中等自主权、需干系人审阅。
- `PMM/Content`：结构化审批、品牌约束。
- `Enterprise employee`：很可能需要 PR/法务把关。

### 5) 地理
- `India-first`：IST 时间、本地示例/渠道。
- `US-first`：EST/PST 时间、美国基准/渠道。

## 模板选择器

首先恰好挑选一个基础模板：
- Sales Tech：`templates/sales-tech-template.md`
- HR Tech：`templates/hr-tech-template.md`
- Fintech：`templates/fintech-template.md`
- Operations Tech：`templates/ops-tech-template.md`

然后用 阶段 + 角色 + 地理 来调整节奏和语气。

## 执行工作流（每次都要这样做）

### 步骤 1：评估背景
收集并确认：
- 产品品类和 ICP。
- 未来 90 天的主要目标。
- 阶段、角色、审批约束。
- 地理位置和时区。
- 可用的生产带宽（小时/周、团队、预算）。

输出：
- 一句话战略陈述：`For [ICP], we publish [cadence] to achieve [goal] with [format].`

### 步骤 2：选择并调整模板
操作：
- 从 `templates/` 加载一个行业模板。
- 设置节奏：
  - Series A：每周/每两周（执行简便）。
  - Series B：每周或每两周（团队流程）。
  - Series C+：每周，配以固定栏目（媒体级质量）。
- 应用角色约束：
  - Founder：允许直接表达观点。
  - Employee：在最终草稿前插入审批检查点。
- 应用地理设置：
  - India-first：按 IST 排期并使用本地参照。
  - US-first：按 EST/PST 排期并使用美国参照。

输出：
- 最终的期刊蓝图，含章节标题 + 各章节目标字数。

### 步骤 3：生成内容
使用蓝图起草期刊内容。

必需结构：
- 主题行选项（3 个）
- 引子（问题 + 利害关系）
- 核心洞察（数据、框架或模式）
- 可执行的操作手册（步骤/清单）
- CTA（回复、分享、演示、资源）

生成规则：
- 优先使用具体数字、示例和具名场景。
- 删除泛泛的填充内容。
- 每期保持一个主要要点。
- 保持 CTA 单一且可衡量。

输出：
- 可发布的 markdown 格式期刊草稿。

### 步骤 4：打磨并发布
执行此清单：
- `Clarity`：忙碌的读者能在 60 秒内提取价值吗？
- `Specificity`：每个章节是否包含具体指引或证据？
- `Relevance`：语气是否契合行业和角色约束？
- `Compliance`：对 fintech/员工主导的情形，确保存在法务/经理审阅步骤。
- `Consistency`：语气与往期一致。

定稿：
- 选定一个主题行。
- 添加最终发送时间。
- 添加放大计划（LinkedIn + 一个次要渠道）。

输出：
- 最终期刊 + 分发说明 + KPI 目标。

## 基于角色的审批工作流

发布前使用此强制执行逻辑：
- 创始人主导：
  - 无需正式审批。
  - 可选同行评审以保证质量。
- VP/Director 主导：
  - 需要经理或领导层审阅。
  - 高影响力的主张应予以验证。
- PMM/Content 主导：
  - 需要品牌 + 干系人审阅。
  - 为各项主张保留记录在案的来源备注。
- 企业员工：
  - 分发前需要 PR/法务审阅。

如不确定，默认采用更严格的审阅。

## 按目标划分的 KPI 默认值

- Lead Generation：
  - 打开率、CTR、演示请求、CRM 中的 SQL 提及。
- Thought Leadership：
  - 打开率趋势、回复、分享、演讲邀请、入站引用。
- Personal Brand：
  - 订阅者增长、资料访问、入站机会。
- Category Ownership：
  - 话语份额、引用、合作伙伴关系、高管曝光度。

## 操作手册地图（深入研究）

需要更深战略时，使用 `PLAYBOOK.md` 中的以下章节：
- Sales Tech 战略：`SECTION A`
- HR Tech 战略：`SECTION B`
- Fintech 战略：`SECTION C`
- Operations Tech 战略：`SECTION D`
- 角色审批与地理战术：`CROSS-CUTTING: UNIVERSAL FRAMEWORKS`
- 常见错误、提示词、工具矩阵、快速参考矩阵：`PLAYBOOK.md` 的底部章节

## 为什么用这个而不是通用的 ChatGPT 提示？

本技能加入了通用提示通常缺失的结构化背景控制：
- 在起草前将内容匹配到 `industry + stage + role + geography`。
- 为员工主导和 fintech 场景强制执行审批逻辑。
- 使用与 B2B 时事通讯成效挂钩的成熟模板。
- 产出可重复的工作流，而非一次性的写作输出。
- 将战略深度保留在 `PLAYBOOK.md` 中以备升级处理，同时不让执行步骤臃肿。

## 虚构案例研究（贴近现实）

### 背景
- 公司：`SignalPilot`（Sales Tech）
- 阶段：Series A，400 万美元 ARR
- 角色：创始人主导
- 市场：US-first
- 目标：6 个月内时事通讯每月带来 12 个 SQL
- 带宽：每周 4 小时，无设计师

### 他们做了什么
- 选择了 `templates/sales-tech-template.md`。
- 每周二上午 9 点 EST 发布。
- 期刊组合：
  - 50% 有数据支撑的销售观察
  - 30% 战术操作手册
  - 20% 反常识观点
- 每期复用为一篇 LinkedIn 帖子 + 一条短串文。

### 成果（6 个月）
- 1,350 名订阅者。
- 平均 42% 打开率、8.1% CTR。
- 每月 14 个标记为受时事通讯影响的 SQL。
- 销售团队开始将各期作为演示前的可信度资产。

## 使用示例

### 示例 A：创始人，Sales Tech，Series A
提示词：
```text
Use newsletter-creation-curation.
Context: Sales tech founder, Series A, US market, lead generation goal.
Create next week's issue using the sales-tech template, with 3 subject lines,
700-900 words, and a Tuesday 9 AM EST send plan.
```

### 示例 B：营销 VP，HR Tech，Series B
提示词：
```text
Use newsletter-creation-curation.
Context: HR tech VP Marketing, Series B, US-first, thought-leadership goal.
Create a bi-weekly issue outline and full draft with approval checkpoints and
source-backed claims only.
```

### 示例 C：PMM，Fintech，Series B，印度
提示词：
```text
Use newsletter-creation-curation.
Context: Fintech PMM, Series B, India-first, trust-building goal.
Build issue draft with compliance-safe language, IST send timing, and
manager/legal review checklist.
```

## 快速上手（代理清单）

1. 提出 5 个决策树问题。
2. 从 `templates/` 选择一个行业模板。
3. 产出期刊蓝图（章节 + 字数）。
4. 用工作流起草期刊。
5. 应用角色/合规审阅。
6. 敲定发送时间、放大方案和 KPI 目标。
7. 如需更深战略，查阅 `PLAYBOOK.md`。
