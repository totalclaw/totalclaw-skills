---
name: "agile-product-owner"
description: 面向待办列表管理与冲刺执行的敏捷产品负责人技能。涵盖用户故事编写、验收标准、冲刺规划和速度跟踪。适用于编写用户故事、创建验收标准、规划冲刺、估算故事点、拆分史诗或对待办列表排定优先级。
description_en: "Agile product owner skill for backlog management and sprint execution. Covers user story writing, acceptance criteria, sprint planning, and velocity tracking. Use for writing user stories, creating acceptance criteria, planning sprints, estimating story points, splitting epics, or prioritizing the backlog."
description_ar: "مهارة مالك منتج رشيق لإدارة قائمة المهام المتراكمة وتنفيذ السبرنتات. تغطي كتابة قصص المستخدم ومعايير القبول وتخطيط السبرنت وتتبع السرعة. استخدمها لكتابة قصص المستخدم، أو إنشاء معايير القبول، أو تخطيط سبرنت، أو تقدير نقاط القصة، أو تقسيم الملاحم، أو ترتيب أولويات قائمة المهام المتراكمة."
description_ms: "Kemahiran product owner tangkas untuk pengurusan senarai tugasan dan pelaksanaan sprint. Merangkumi penulisan cerita pengguna, kriteria penerimaan, perancangan sprint dan penjejakan halaju. Digunakan untuk menulis cerita pengguna, mencipta kriteria penerimaan, merancang sprint, menganggar mata cerita, memecahkan epik atau mengutamakan senarai tugasan."
description_vi: "Kỹ năng product owner agile cho quản lý danh sách việc cần làm và thực thi sprint. Bao gồm viết user story, tiêu chí chấp nhận, lập kế hoạch sprint và theo dõi tốc độ. Dùng khi viết user story, tạo tiêu chí chấp nhận, lập kế hoạch sprint, ước lượng story point, tách epic hoặc ưu tiên danh sách việc cần làm."
triggers:
  - write user story
  - create acceptance criteria
  - plan sprint
  - estimate story points
  - break down epic
  - prioritize backlog
  - sprint planning
  - INVEST criteria
  - Given When Then
  - user story template
  - sprint capacity
  - velocity tracking
---

# Agile Product Owner

Backlog management and sprint execution toolkit for product owners, including user story generation, acceptance criteria patterns, sprint planning, and velocity tracking.

---

## Table of Contents

- [User Story Generation Workflow](#user-story-generation-workflow)
- [Acceptance Criteria Patterns](#acceptance-criteria-patterns)
- [Epic Breakdown Workflow](#epic-breakdown-workflow)
- [Sprint Planning Workflow](#sprint-planning-workflow)
- [Backlog Prioritization](#backlog-prioritization)
- [Reference Documentation](#reference-documentation)
- [Tools](#tools)

---

## User Story Generation Workflow

Create INVEST-compliant user stories from requirements:

1. Identify the persona (who benefits from this feature)
2. Define the action or capability needed
3. Articulate the benefit or value delivered
4. Write acceptance criteria using Given-When-Then
5. Estimate story points using Fibonacci scale
6. Validate against INVEST criteria
7. Add to backlog with priority
8. **Validation:** Story passes all INVEST criteria; acceptance criteria are testable

### User Story Template

```
As a [persona],
I want to [action/capability],
So that [benefit/value].
```

**Example:**
```
As a marketing manager,
I want to export campaign reports to PDF,
So that I can share results with stakeholders who don't have system access.
```

### Story Types

| Type | Template | Example |
|------|----------|---------|
| Feature | As a [persona], I want to [action] so that [benefit] | As a user, I want to filter search results so that I find items faster |
| Improvement | As a [persona], I need [capability] to [goal] | As a user, I need faster page loads to complete tasks without frustration |
| Bug Fix | As a [persona], I expect [behavior] when [condition] | As a user, I expect my cart to persist when I refresh the page |
| Enabler | As a developer, I need to [technical task] to enable [capability] | As a developer, I need to implement caching to enable instant search |

### Persona Reference

| Persona | Typical Needs | Context |
|---------|--------------|---------|
| End User | Efficiency, simplicity, reliability | Daily feature usage |
| Administrator | Control, visibility, security | System management |
| Power User | Automation, customization, shortcuts | Expert workflows |
| New User | Guidance, learning, safety | Onboarding |

---

## Acceptance Criteria Patterns

Write testable acceptance criteria using Given-When-Then format.

### Given-When-Then Template

```
Given [precondition/context],
When [action/trigger],
Then [expected outcome].
```

**Examples:**
```
Given the user is logged in with valid credentials,
When they click the "Export" button,
Then a PDF download starts within 2 seconds.

Given the user has entered an invalid email format,
When they submit the registration form,
Then an inline error message displays "Please enter a valid email address."

Given the shopping cart contains items,
When the user refreshes the browser,
Then the cart contents remain unchanged.
```

### Acceptance Criteria Checklist

Each story should include criteria for:

| Category | Example |
|----------|---------|
| Happy Path | Given valid input, When submitted, Then success message displayed |
| Validation | Should reject input when required field is empty |
| Error Handling | Must show user-friendly message when API fails |
| Performance | Should complete operation within 2 seconds |
| Accessibility | Must be navigable via keyboard only |

### Minimum Criteria by Story Size

| Story Points | Minimum AC Count |
|--------------|------------------|
| 1-2 | 3-4 criteria |
| 3-5 | 4-6 criteria |
| 8 | 5-8 criteria |
| 13+ | Split the story |

See `references/user-story-templates.md` for complete template library.

---

## Epic Breakdown Workflow

Break epics into deliverable sprint-sized stories:

1. Define epic scope and success criteria
2. Identify all personas affected by the epic
3. List all capabilities needed for each persona
4. Group capabilities into logical stories
5. Validate each story is ≤8 points
6. Identify dependencies between stories
7. Sequence stories for incremental delivery
8. **Validation:** Each story delivers standalone value; total stories cover epic scope

### Splitting Techniques

| Technique | When to Use | Example |
|-----------|-------------|---------|
| By workflow step | Linear process | "Checkout" → "Add to cart" + "Enter payment" + "Confirm order" |
| By persona | Multiple user types | "Dashboard" → "Admin dashboard" + "User dashboard" |
| By data type | Multiple inputs | "Import" → "Import CSV" + "Import Excel" |
| By operation | CRUD functionality | "Manage users" → "Create" + "Edit" + "Delete" |
| Happy path first | Risk reduction | "Feature" → "Basic flow" + "Error handling" + "Edge cases" |

### Epic Example

**Epic:** User Dashboard

**Breakdown:**
```
Epic: User Dashboard (34 points total)
├── US-001: View key metrics (5 pts) - End User
├── US-002: Customize layout (5 pts) - Power User
├── US-003: Export data to CSV (3 pts) - End User
├── US-004: Share with team (5 pts) - End User
├── US-005: Set up alerts (5 pts) - Power User
├── US-006: Filter by date range (3 pts) - End User
├── US-007: Admin overview (5 pts) - Admin
└── US-008: Enable caching (3 pts) - Enabler
```

---

## Sprint Planning Workflow

Plan sprint capacity and select stories:

1. Calculate team capacity (velocity × availability)
2. Review sprint goal with stakeholders
3. Select stories from prioritized backlog
4. Fill to 80-85% of capacity (committed)
5. Add stretch goals (10-15% additional)
6. Identify dependencies and risks
7. Break complex stories into tasks
8. **Validation:** Committed points ≤85% capacity; all stories have acceptance criteria

### Capacity Calculation

```
Sprint Capacity = Average Velocity × Availability Factor

Example:
Average Velocity: 30 points
Team availability: 90% (one member partially out)
Adjusted Capacity: 27 points

Committed: 23 points (85% of 27)
Stretch: 4 points (15% of 27)
```

### Availability Factors

| Scenario | Factor |
|----------|--------|
| Full sprint, no PTO | 1.0 |
| One team member out 50% | 0.9 |
| Holiday during sprint | 0.8 |
| Multiple members out | 0.7 |

### Sprint Loading Template

```
Sprint Capacity: 27 points
Sprint Goal: [Clear, measurable objective]

COMMITTED (23 points):
[H] US-001: User dashboard (5 pts)
[H] US-002: Export feature (3 pts)
[H] US-003: Search filter (5 pts)
[M] US-004: Settings page (5 pts)
[M] US-005: Help tooltips (3 pts)
[L] US-006: Theme options (2 pts)

STRETCH (4 points):
[L] US-007: Sort options (2 pts)
[L] US-008: Print view (2 pts)
```

See `references/sprint-planning-guide.md` for complete planning procedures.

---

## Backlog Prioritization

Prioritize backlog using value and effort assessment.

### Priority Levels

| Priority | Definition | Sprint Target |
|----------|------------|---------------|
| Critical | Blocking users, security, data loss | Immediate |
| High | Core functionality, key user needs | This sprint |
| Medium | Improvements, enhancements | Next 2-3 sprints |
| Low | Nice-to-have, minor improvements | Backlog |

### Prioritization Factors

| Factor | Weight | Questions |
|--------|--------|-----------|
| Business Value | 40% | Revenue impact? User demand? Strategic alignment? |
| User Impact | 30% | How many users? How frequently used? |
| Risk/Dependencies | 15% | Technical risk? External dependencies? |
| Effort | 15% | Size? Complexity? Uncertainty? |

### INVEST Criteria Validation

Before adding to sprint, validate each story:

| Criterion | Question | Pass If... |
|-----------|----------|------------|
| **I**ndependent | Can this be developed without other uncommitted stories? | No blocking dependencies |
| **N**egotiable | Is the implementation flexible? | Multiple approaches possible |
| **V**aluable | Does this deliver user or business value? | Clear benefit in "so that" |
| **E**stimable | Can the team estimate this? | Understood well enough to size |
| **S**mall | Can this complete in one sprint? | ≤8 story points |
| **T**estable | Can we verify this is done? | Clear acceptance criteria |

---

## Reference Documentation

### User Story Templates

`references/user-story-templates.md` contains:

- Standard story formats by type (feature, improvement, bug fix, enabler)
- Acceptance criteria patterns (Given-When-Then, Should/Must/Can)
- INVEST criteria validation checklist
- Story point estimation guide (Fibonacci scale)
- Common story antipatterns and fixes
- Story splitting techniques

### Sprint Planning Guide

`references/sprint-planning-guide.md` contains:

- Sprint planning meeting agenda
- Capacity calculation formulas
- Backlog prioritization framework (WSJF)
- Sprint ceremony guides (standup, review, retro)
- Velocity tracking and burndown patterns
- Definition of Done checklist
- Sprint metrics and targets

---

## Tools

### User Story Generator

```bash
# Generate stories from sample epic
python scripts/user_story_generator.py

# Plan sprint with capacity
python scripts/user_story_generator.py sprint 30
```

Generates:
- INVEST-compliant user stories
- Given-When-Then acceptance criteria
- Story point estimates (Fibonacci scale)
- Priority assignments
- Sprint loading with committed and stretch items

### Sample Output

```
USER STORY: USR-001
========================================
Title: View Key Metrics
Type: story
Priority: HIGH
Points: 5

Story:
As a End User, I want to view key metrics and KPIs
so that I can save time and work more efficiently

Acceptance Criteria:
  1. Given user has access, When they view key metrics, Then the result is displayed
  2. Should validate input before processing
  3. Must show clear error message when action fails
  4. Should complete within 2 seconds
  5. Must be accessible via keyboard navigation

INVEST Checklist:
  ✓ Independent
  ✓ Negotiable
  ✓ Valuable
  ✓ Estimable
  ✓ Small
  ✓ Testable
```

---

## Sprint Metrics

Track sprint health and team performance.

### Key Metrics

| Metric | Formula | Target |
|--------|---------|--------|
| Velocity | Points completed / sprint | Stable ±10% |
| Commitment Reliability | Completed / Committed | >85% |
| Scope Change | Points added or removed mid-sprint | <10% |
| Carryover | Points not completed | <15% |

### Velocity Tracking

```
Sprint 1: 25 points
Sprint 2: 28 points
Sprint 3: 30 points
Sprint 4: 32 points
Sprint 5: 29 points
------------------------
Average Velocity: 28.8 points
Trend: Stable

Planning: Commit to 24-26 points
```

### Definition of Done

Story is complete when:

- [ ] Code complete and peer reviewed
- [ ] Unit tests written and passing
- [ ] Acceptance criteria verified
- [ ] Documentation updated
- [ ] Deployed to staging environment
- [ ] Product Owner accepted
- [ ] No critical bugs remaining

---

## 中文说明

# 敏捷产品负责人

面向产品负责人的待办列表管理与冲刺执行工具集，包括用户故事生成、验收标准模式、冲刺规划和速度跟踪。

---

## 目录

- [User Story Generation Workflow](#user-story-generation-workflow)
- [Acceptance Criteria Patterns](#acceptance-criteria-patterns)
- [Epic Breakdown Workflow](#epic-breakdown-workflow)
- [Sprint Planning Workflow](#sprint-planning-workflow)
- [Backlog Prioritization](#backlog-prioritization)
- [Reference Documentation](#reference-documentation)
- [Tools](#tools)

---

## 用户故事生成工作流

从需求创建符合 INVEST 的用户故事：

1. 识别角色（谁从此功能受益）
2. 定义所需的动作或能力
3. 阐明所交付的收益或价值
4. 使用 Given-When-Then 编写验收标准
5. 使用斐波那契刻度估算故事点
6. 对照 INVEST 标准进行验证
7. 带优先级添加到待办列表
8. **验证：** 故事通过所有 INVEST 标准；验收标准可测试

### 用户故事模板

```
As a [persona],
I want to [action/capability],
So that [benefit/value].
```

**示例：**
```
As a marketing manager,
I want to export campaign reports to PDF,
So that I can share results with stakeholders who don't have system access.
```

### 故事类型

| 类型 | 模板 | 示例 |
|------|----------|---------|
| 功能 | As a [persona], I want to [action] so that [benefit] | As a user, I want to filter search results so that I find items faster |
| 改进 | As a [persona], I need [capability] to [goal] | As a user, I need faster page loads to complete tasks without frustration |
| 缺陷修复 | As a [persona], I expect [behavior] when [condition] | As a user, I expect my cart to persist when I refresh the page |
| 使能项 | As a developer, I need to [technical task] to enable [capability] | As a developer, I need to implement caching to enable instant search |

### 角色参考

| 角色 | 典型需求 | 上下文 |
|---------|--------------|---------|
| 终端用户 | 效率、简洁、可靠 | 日常功能使用 |
| 管理员 | 控制、可见性、安全 | 系统管理 |
| 高级用户 | 自动化、定制、快捷方式 | 专家工作流 |
| 新用户 | 引导、学习、安全感 | 上手引导 |

---

## 验收标准模式

使用 Given-When-Then 格式编写可测试的验收标准。

### Given-When-Then 模板

```
Given [precondition/context],
When [action/trigger],
Then [expected outcome].
```

**示例：**
```
Given the user is logged in with valid credentials,
When they click the "Export" button,
Then a PDF download starts within 2 seconds.

Given the user has entered an invalid email format,
When they submit the registration form,
Then an inline error message displays "Please enter a valid email address."

Given the shopping cart contains items,
When the user refreshes the browser,
Then the cart contents remain unchanged.
```

### 验收标准检查清单

每个故事应包含针对以下方面的标准：

| 类别 | 示例 |
|----------|---------|
| 正常路径 | Given valid input, When submitted, Then success message displayed |
| 校验 | Should reject input when required field is empty |
| 错误处理 | Must show user-friendly message when API fails |
| 性能 | Should complete operation within 2 seconds |
| 无障碍 | Must be navigable via keyboard only |

### 按故事规模的最少标准数

| 故事点 | 最少 AC 数量 |
|--------------|------------------|
| 1-2 | 3-4 条标准 |
| 3-5 | 4-6 条标准 |
| 8 | 5-8 条标准 |
| 13+ | 拆分该故事 |

完整模板库参见 `references/user-story-templates.md`。

---

## 史诗拆分工作流

将史诗拆分为可交付的、适合冲刺规模的故事：

1. 定义史诗范围和成功标准
2. 识别受该史诗影响的所有角色
3. 列出每个角色所需的所有能力
4. 将能力归组为逻辑故事
5. 验证每个故事 ≤8 点
6. 识别故事之间的依赖关系
7. 为增量交付排定故事顺序
8. **验证：** 每个故事都交付独立价值；故事总和覆盖史诗范围

### 拆分技巧

| 技巧 | 何时使用 | 示例 |
|-----------|-------------|---------|
| 按工作流步骤 | 线性流程 | "Checkout" → "Add to cart" + "Enter payment" + "Confirm order" |
| 按角色 | 多种用户类型 | "Dashboard" → "Admin dashboard" + "User dashboard" |
| 按数据类型 | 多种输入 | "Import" → "Import CSV" + "Import Excel" |
| 按操作 | CRUD 功能 | "Manage users" → "Create" + "Edit" + "Delete" |
| 正常路径优先 | 降低风险 | "Feature" → "Basic flow" + "Error handling" + "Edge cases" |

### 史诗示例

**史诗：** 用户仪表盘

**拆分：**
```
Epic: User Dashboard (34 points total)
├── US-001: View key metrics (5 pts) - End User
├── US-002: Customize layout (5 pts) - Power User
├── US-003: Export data to CSV (3 pts) - End User
├── US-004: Share with team (5 pts) - End User
├── US-005: Set up alerts (5 pts) - Power User
├── US-006: Filter by date range (3 pts) - End User
├── US-007: Admin overview (5 pts) - Admin
└── US-008: Enable caching (3 pts) - Enabler
```

---

## 冲刺规划工作流

规划冲刺容量并选择故事：

1. 计算团队容量（速度 × 可用率）
2. 与利益相关者评审冲刺目标
3. 从已排序的待办列表中选择故事
4. 填充至容量的 80-85%（承诺部分）
5. 添加冲刺目标（额外 10-15%）
6. 识别依赖与风险
7. 将复杂故事拆分为任务
8. **验证：** 承诺点数 ≤85% 容量；所有故事都有验收标准

### 容量计算

```
Sprint Capacity = Average Velocity × Availability Factor

Example:
Average Velocity: 30 points
Team availability: 90% (one member partially out)
Adjusted Capacity: 27 points

Committed: 23 points (85% of 27)
Stretch: 4 points (15% of 27)
```

### 可用率因子

| 场景 | 因子 |
|----------|--------|
| 完整冲刺，无休假 | 1.0 |
| 一名团队成员缺勤 50% | 0.9 |
| 冲刺期间有假日 | 0.8 |
| 多名成员缺勤 | 0.7 |

### 冲刺装载模板

```
Sprint Capacity: 27 points
Sprint Goal: [Clear, measurable objective]

COMMITTED (23 points):
[H] US-001: User dashboard (5 pts)
[H] US-002: Export feature (3 pts)
[H] US-003: Search filter (5 pts)
[M] US-004: Settings page (5 pts)
[M] US-005: Help tooltips (3 pts)
[L] US-006: Theme options (2 pts)

STRETCH (4 points):
[L] US-007: Sort options (2 pts)
[L] US-008: Print view (2 pts)
```

完整规划流程参见 `references/sprint-planning-guide.md`。

---

## 待办列表优先级排定

使用价值和工作量评估对待办列表排定优先级。

### 优先级层级

| 优先级 | 定义 | 冲刺目标 |
|----------|------------|---------------|
| 关键 | 阻塞用户、安全、数据丢失 | 立即 |
| 高 | 核心功能、关键用户需求 | 本冲刺 |
| 中 | 改进、增强 | 接下来 2-3 个冲刺 |
| 低 | 锦上添花、小改进 | 待办列表 |

### 优先级排定因素

| 因素 | 权重 | 问题 |
|--------|--------|-----------|
| 业务价值 | 40% | 收入影响？用户需求？战略契合度？ |
| 用户影响 | 30% | 涉及多少用户？使用频率如何？ |
| 风险/依赖 | 15% | 技术风险？外部依赖？ |
| 工作量 | 15% | 规模？复杂度？不确定性？ |

### INVEST 标准验证

加入冲刺之前，验证每个故事：

| 标准 | 问题 | 通过条件…… |
|-----------|----------|------------|
| **I**ndependent（独立） | 能否在不依赖其他未承诺故事的情况下开发？ | 无阻塞依赖 |
| **N**egotiable（可协商） | 实现是否灵活？ | 存在多种可行方案 |
| **V**aluable（有价值） | 是否交付用户或业务价值？ | "so that" 中有明确收益 |
| **E**stimable（可估算） | 团队能否估算它？ | 理解足够充分以便估算 |
| **S**mall（小） | 能否在一个冲刺内完成？ | ≤8 故事点 |
| **T**estable（可测试） | 我们能否验证它已完成？ | 有清晰的验收标准 |

---

## 参考文档

### 用户故事模板

`references/user-story-templates.md` 包含：

- 按类型划分的标准故事格式（功能、改进、缺陷修复、使能项）
- 验收标准模式（Given-When-Then、Should/Must/Can）
- INVEST 标准验证检查清单
- 故事点估算指南（斐波那契刻度）
- 常见故事反模式及修正
- 故事拆分技巧

### 冲刺规划指南

`references/sprint-planning-guide.md` 包含：

- 冲刺规划会议议程
- 容量计算公式
- 待办列表优先级排定框架（WSJF）
- 冲刺仪式指南（站会、评审、回顾）
- 速度跟踪与燃尽模式
- 完成定义检查清单
- 冲刺度量与目标

---

## 工具

### 用户故事生成器

```bash
# Generate stories from sample epic
python scripts/user_story_generator.py

# Plan sprint with capacity
python scripts/user_story_generator.py sprint 30
```

生成：
- 符合 INVEST 的用户故事
- Given-When-Then 验收标准
- 故事点估算（斐波那契刻度）
- 优先级分配
- 包含承诺项和冲刺目标项的冲刺装载

### 样例输出

```
USER STORY: USR-001
========================================
Title: View Key Metrics
Type: story
Priority: HIGH
Points: 5

Story:
As a End User, I want to view key metrics and KPIs
so that I can save time and work more efficiently

Acceptance Criteria:
  1. Given user has access, When they view key metrics, Then the result is displayed
  2. Should validate input before processing
  3. Must show clear error message when action fails
  4. Should complete within 2 seconds
  5. Must be accessible via keyboard navigation

INVEST Checklist:
  ✓ Independent
  ✓ Negotiable
  ✓ Valuable
  ✓ Estimable
  ✓ Small
  ✓ Testable
```

---

## 冲刺度量

跟踪冲刺健康度和团队表现。

### 关键度量

| 度量 | 公式 | 目标 |
|--------|---------|--------|
| 速度 | 每冲刺完成点数 | 稳定 ±10% |
| 承诺可靠性 | 完成 / 承诺 | >85% |
| 范围变更 | 冲刺中途增减的点数 | <10% |
| 遗留 | 未完成的点数 | <15% |

### 速度跟踪

```
Sprint 1: 25 points
Sprint 2: 28 points
Sprint 3: 30 points
Sprint 4: 32 points
Sprint 5: 29 points
------------------------
Average Velocity: 28.8 points
Trend: Stable

Planning: Commit to 24-26 points
```

### 完成定义

当满足以下条件时，故事即完成：

- [ ] 代码完成并经同行评审
- [ ] 单元测试已编写并通过
- [ ] 验收标准已验证
- [ ] 文档已更新
- [ ] 已部署到预演环境
- [ ] 产品负责人已验收
- [ ] 无剩余关键缺陷
