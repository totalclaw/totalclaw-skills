---
name: ogt-docs-define
description: 创建定义文档的一般指南。当您需要定义什么是概念、实体、系统或域时使用。路由到特定定义类型（业务、功能、代码、营销、品牌、工具）的专门子技能。
description_en: "General guidelines for creating definition documents. Used when you need to define what a concept, entity, system, or domain is. Route to specialized sub-skills for specific definition types (Business, Functional, Code, Marketing, Brand, Tools)."
description_ar: "إرشادات عامة لإنشاء وثائق التعريف. يُستخدم عندما تحتاج إلى تحديد المفهوم أو الكيان أو النظام أو المجال. قم بالتوجيه إلى المهارات الفرعية المتخصصة لأنواع التعريف المحددة (الأعمال، والوظائف، والتعليمات البرمجية، والتسويق، والعلامة التجارية، والأدوات)."
description_ms: "Cipta panduan umum untuk dokumen definisi. Gunakan apabila anda perlu mentakrifkan apa itu konsep, entiti, sistem atau domain. Halakan kepada sub-Kemahiran khusus untuk jenis definisi tertentu (perniagaan, fungsi, kod, pemasaran, jenama, alat)."
description_vi: "Tạo hướng dẫn chung để định nghĩa tài liệu. Dùng khi bạn cần định nghĩa khái niệm, thực thể, hệ thống hoặc miền là gì. Định tuyến đến Kỹ năng chuyên biệt cho loại định nghĩa cụ thể (kinh doanh, chức năng, mã, tiếp thị, thương hiệu, công cụ)."

---

# OGT Docs - Define

Guide for creating definition documents that establish WHAT things ARE in your system.

## Philosophy

**Definitions are the foundation of shared understanding.**

Before anyone can implement, market, or discuss something, there must be a clear, agreed-upon definition of what it IS.

```
┌─────────────────────────────────────────────────────────────────┐
│                    THE DEFINITION PRINCIPLE                     │
├─────────────────────────────────────────────────────────────────┤
│  A definition answers:                                          │
│    • WHAT is this thing?                                        │
│    • WHY does it exist?                                         │
│    • WHAT are its boundaries? (what it is NOT)                  │
│    • HOW does it relate to other things?                        │
│                                                                 │
│  A definition does NOT specify:                                 │
│    • HOW to implement it (that's rules/)                        │
│    • WHAT to do with it (that's todo/)                          │
└─────────────────────────────────────────────────────────────────┘
```

## When to Use This Skill

Use `ogt-docs-define` when you need to:

- Understand the definitions folder structure
- Choose the right definition sub-skill
- Create a definition that doesn't fit specialized categories

**For specific definition types, use:**

| Type                   | Sub-Skill                   | Use When                               |
| ---------------------- | --------------------------- | -------------------------------------- |
| Business concepts      | `ogt-docs-define-business`  | Pricing, users, revenue, market        |
| Product features       | `ogt-docs-define-feature`   | New capabilities, user-facing features |
| Technical architecture | `ogt-docs-define-code`      | Services, data models, APIs            |
| Marketing concepts     | `ogt-docs-define-marketing` | Messaging, positioning, audience       |
| Brand identity         | `ogt-docs-define-branding`  | Visual identity, tone, guidelines      |
| Developer tools        | `ogt-docs-define-tools`     | CLI, scripts, dev workflows            |

## Folder Structure

```
docs/definitions/
├── business/                   # Business model and operations
│   ├── pricing_model/
│   │   ├── definition.md
│   │   ├── tiers.md
│   │   ├── limits.md
│   │   └── .approved_by_founder
│   ├── user_types/
│   ├── revenue_model/
│   └── market_position/
│
├── features/                   # Product features
│   ├── global_search/
│   │   ├── feature.md
│   │   ├── mvp.md
│   │   ├── phase_0.md
│   │   ├── phase_1.md
│   │   ├── nice_to_have.md
│   │   └── .version
│   ├── user_auth/
│   └── campaign_manager/
│
├── technical/                  # Architecture and systems
│   ├── service_layer/
│   │   ├── definition.md
│   │   ├── contracts.md
│   │   ├── patterns.md
│   │   └── .version
│   ├── data_model/
│   └── api_design/
│
├── domain/                     # Domain-specific concepts
│   ├── creatures/
│   ├── abilities/
│   └── campaigns/
│
├── marketing/                  # Marketing and communications
│   ├── value_proposition/
│   ├── target_audience/
│   └── messaging/
│
├── branding/                   # Brand identity
│   ├── visual_identity/
│   ├── tone_of_voice/
│   └── brand_guidelines/
│
└── tools/                      # Developer tooling
    ├── cli/
    ├── scripts/
    └── workflows/
```

## The Folder-as-Entity Pattern

Every definition is a **folder** containing:

```
{definition_slug}/
├── {type}.md                   # Primary definition file
├── {aspect}.md                 # Additional aspects/details
├── {related}.md                # Related concepts
└── .{signals}                  # Status and metadata
```

### Primary File Naming

| Definition Type | Primary File    |
| --------------- | --------------- |
| Business        | `definition.md` |
| Feature         | `feature.md`    |
| Technical       | `definition.md` |
| Domain          | `definition.md` |
| Marketing       | `definition.md` |
| Branding        | `definition.md` |
| Tools           | `definition.md` |

## Definition Lifecycle

```mermaid
flowchart LR
    subgraph lifecycle ["Definition Lifecycle"]
        D[draft] --> R[review]
        R --> A[approved]
        R --> REJ[rejected]
        REJ --> D
        A --> DEP[deprecated]
    end

    style D fill:#fef3c7
    style R fill:#e0e7ff
    style A fill:#d1fae5
    style REJ fill:#fecaca
    style DEP fill:#e5e7eb
```

### Draft State

Definition is being written, not yet ready for review.

```
{definition_slug}/
├── definition.md
├── .version
└── .draft                      # Empty signal: still in draft
```

### Review State

Definition is complete and awaiting approval.

```
{definition_slug}/
├── definition.md
├── .version
├── .ready_for_review           # Empty signal
└── .review_requested_at        # Timestamp
```

### Approved State

Definition is approved and can be referenced/implemented.

```
{definition_slug}/
├── definition.md
├── .version
├── .approved                   # Empty signal
├── .approved_by_{name}         # Who approved
└── .approved_at                # When approved
```

### Rejected State

Definition was rejected, needs rework.

```
{definition_slug}/
├── definition.md
├── .version
├── .rejected                   # Empty signal
├── .rejected_reason            # Why rejected
└── .rejected_at                # When rejected
```

### Deprecated State

Definition is outdated, replaced by something else.

```
{definition_slug}/
├── definition.md
├── .version
├── .deprecated                 # Empty signal
├── .deprecated_reason          # Why deprecated
├── .deprecated_at              # When deprecated
└── .superseded_by              # What replaces it
```

---

## Creating a Definition: The Process

```mermaid
flowchart TD
    A[Need to define something] --> B{What type?}
    B -->|Business| C[ogt-docs-define-business]
    B -->|Feature| D[ogt-docs-define-feature]
    B -->|Technical| E[ogt-docs-define-code]
    B -->|Marketing| F[ogt-docs-define-marketing]
    B -->|Brand| G[ogt-docs-define-branding]
    B -->|Tools| H[ogt-docs-define-tools]
    B -->|Other| I[Use this skill]

    I --> J[Ask clarifying questions]
    J --> K[Draft definition]
    K --> L[Request review]
    L --> M{Approved?}
    M -->|Yes| N[Mark approved]
    M -->|No| O[Address feedback]
    O --> K
```

### Step 1: Ask Clarifying Questions

Before writing any definition, gather information:

**Core Questions (always ask):**

1. What is the name/identifier for this concept?
2. In one sentence, what IS it?
3. Why does it need to exist? What problem does it solve?
4. What is it NOT? (boundaries)
5. What other concepts does it relate to?

**Context Questions (ask as relevant):** 6. Who are the stakeholders? 7. Are there existing similar concepts? 8. What decisions led to this concept? 9. What are the success criteria?

### Step 2: Draft the Definition

Use the appropriate template based on type (see sub-skills).

**Generic Definition Template:**

```markdown
# Definition: {Name}

## Overview

One paragraph explaining what this is and why it exists.

## Core Concept

Detailed explanation of the concept.

### Key Characteristics

- Characteristic 1
- Characteristic 2
- Characteristic 3

### Boundaries

What this is NOT:

- Not X
- Not Y
- Not Z

## Relationships

How this relates to other concepts.

| Related Concept | Relationship               |
| --------------- | -------------------------- |
| Concept A       | Uses/Contains/Depends on   |
| Concept B       | Parallel to/Alternative to |

## Examples

Concrete examples that illustrate the concept.

### Example 1: {Name}

Description of example.

### Example 2: {Name}

Description of example.

## Open Questions

Unresolved questions that need future discussion.

- Question 1?
- Question 2?
```

### Step 3: Add Signal Files

```bash
# Create version file
echo '{"schema": "1.0", "created": "'$(date -Iseconds)'"}' > .version

# Mark as draft
touch .draft
```

### Step 4: Request Review

```bash
# Remove draft signal
rm .draft

# Add review signals
touch .ready_for_review
echo "$(date -Iseconds)" > .review_requested_at
```

### Step 5: Handle Review Outcome

**If Approved:**

```bash
rm .ready_for_review .review_requested_at
touch .approved
touch .approved_by_{reviewer_name}
echo "$(date -Iseconds)" > .approved_at
```

**If Rejected:**

```bash
rm .ready_for_review .review_requested_at
touch .rejected
echo "Reason for rejection" > .rejected_reason
echo "$(date -Iseconds)" > .rejected_at
# Then address feedback and restart from Step 2
```

---

## Signal Files Reference

### Status Signals (empty files)

| Signal              | Meaning                |
| ------------------- | ---------------------- |
| `.draft`            | Still being written    |
| `.ready_for_review` | Ready for review       |
| `.approved`         | Approved for use       |
| `.rejected`         | Rejected, needs rework |
| `.deprecated`       | No longer current      |

### Attribution Signals (empty files)

| Signal                | Meaning      |
| --------------------- | ------------ |
| `.approved_by_{name}` | Who approved |
| `.created_by_{name}`  | Who created  |
| `.reviewed_by_{name}` | Who reviewed |

### Content Signals (contain text)

| Signal                 | Content                                     |
| ---------------------- | ------------------------------------------- |
| `.version`             | JSON: `{"schema": "1.0", "created": "..."}` |
| `.rejected_reason`     | Why rejected                                |
| `.deprecated_reason`   | Why deprecated                              |
| `.superseded_by`       | Path to replacement definition              |
| `.review_requested_at` | ISO timestamp                               |
| `.approved_at`         | ISO timestamp                               |
| `.rejected_at`         | ISO timestamp                               |
| `.deprecated_at`       | ISO timestamp                               |

---

## Referencing Definitions

When other documents reference a definition:

```markdown
See [Definition: User Types](docs/definitions/business/user_types/)
Per the [Service Layer Definition](docs/definitions/technical/service_layer/)
```

When code implements a definition, add a comment:

```typescript
/**
 * Implements: docs/definitions/technical/service_layer/
 * @see definition.md for contracts
 */
export class UserService implements IService {
  // ...
}
```

---

## Common Mistakes

| Mistake                      | Why It's Wrong                             | Correct Approach                        |
| ---------------------------- | ------------------------------------------ | --------------------------------------- |
| Mixing definition with rules | Conflates WHAT with HOW                    | Keep definition pure, put HOW in rules/ |
| No boundaries section        | Unclear scope leads to scope creep         | Always define what it is NOT            |
| Skipping review              | Unvalidated definitions cause misalignment | Always get approval                     |
| Editing approved definitions | Breaks references                          | Create new version or deprecate         |
| No relationships section     | Isolated definitions miss connections      | Map relationships explicitly            |
| Too abstract                 | Can't be implemented                       | Include concrete examples               |
| Too specific                 | Can't adapt to change                      | Keep at concept level                   |

---

## Quality Checklist

Before requesting review, verify:

- [ ] Overview explains WHAT and WHY in one paragraph
- [ ] Core concept is detailed enough to understand
- [ ] Boundaries clearly state what this is NOT
- [ ] Relationships map to other definitions
- [ ] At least 2 concrete examples provided
- [ ] Open questions listed (if any)
- [ ] .version file created
- [ ] .draft signal present (will be removed when requesting review)

---

## 中文说明

# OGT Docs - 定义（Define）

用于创建定义文档的指南，这些文档确立系统中各事物"是什么"。

## 理念

**定义是共同理解的基础。**

在任何人着手实现、营销或讨论某事物之前，必须对它"是什么"有一个清晰且达成共识的定义。

```
┌─────────────────────────────────────────────────────────────────┐
│                    THE DEFINITION PRINCIPLE                     │
├─────────────────────────────────────────────────────────────────┤
│  A definition answers:                                          │
│    • WHAT is this thing?                                        │
│    • WHY does it exist?                                         │
│    • WHAT are its boundaries? (what it is NOT)                  │
│    • HOW does it relate to other things?                        │
│                                                                 │
│  A definition does NOT specify:                                 │
│    • HOW to implement it (that's rules/)                        │
│    • WHAT to do with it (that's todo/)                          │
└─────────────────────────────────────────────────────────────────┘
```

## 何时使用本技能

在以下情况下使用 `ogt-docs-define`：

- 了解 definitions 文件夹结构
- 选择正确的定义子技能
- 创建不属于专门类别的定义

**对于特定的定义类型，请使用：**

| 类型                   | 子技能                      | 使用场景                               |
| ---------------------- | --------------------------- | -------------------------------------- |
| 业务概念               | `ogt-docs-define-business`  | 定价、用户、收入、市场                 |
| 产品功能               | `ogt-docs-define-feature`   | 新能力、面向用户的功能                 |
| 技术架构               | `ogt-docs-define-code`      | 服务、数据模型、API                    |
| 营销概念               | `ogt-docs-define-marketing` | 信息传递、定位、受众                   |
| 品牌标识               | `ogt-docs-define-branding`  | 视觉标识、语气、规范                   |
| 开发者工具             | `ogt-docs-define-tools`     | CLI、脚本、开发工作流                  |

## 文件夹结构

```
docs/definitions/
├── business/                   # Business model and operations
│   ├── pricing_model/
│   │   ├── definition.md
│   │   ├── tiers.md
│   │   ├── limits.md
│   │   └── .approved_by_founder
│   ├── user_types/
│   ├── revenue_model/
│   └── market_position/
│
├── features/                   # Product features
│   ├── global_search/
│   │   ├── feature.md
│   │   ├── mvp.md
│   │   ├── phase_0.md
│   │   ├── phase_1.md
│   │   ├── nice_to_have.md
│   │   └── .version
│   ├── user_auth/
│   └── campaign_manager/
│
├── technical/                  # Architecture and systems
│   ├── service_layer/
│   │   ├── definition.md
│   │   ├── contracts.md
│   │   ├── patterns.md
│   │   └── .version
│   ├── data_model/
│   └── api_design/
│
├── domain/                     # Domain-specific concepts
│   ├── creatures/
│   ├── abilities/
│   └── campaigns/
│
├── marketing/                  # Marketing and communications
│   ├── value_proposition/
│   ├── target_audience/
│   └── messaging/
│
├── branding/                   # Brand identity
│   ├── visual_identity/
│   ├── tone_of_voice/
│   └── brand_guidelines/
│
└── tools/                      # Developer tooling
    ├── cli/
    ├── scripts/
    └── workflows/
```

## 文件夹即实体模式（Folder-as-Entity）

每个定义都是一个**文件夹**，包含：

```
{definition_slug}/
├── {type}.md                   # Primary definition file
├── {aspect}.md                 # Additional aspects/details
├── {related}.md                # Related concepts
└── .{signals}                  # Status and metadata
```

### 主文件命名

| 定义类型 | 主文件          |
| --------------- | --------------- |
| 业务（Business）        | `definition.md` |
| 功能（Feature）         | `feature.md`    |
| 技术（Technical）       | `definition.md` |
| 领域（Domain）          | `definition.md` |
| 营销（Marketing）       | `definition.md` |
| 品牌（Branding）        | `definition.md` |
| 工具（Tools）           | `definition.md` |

## 定义的生命周期

```mermaid
flowchart LR
    subgraph lifecycle ["Definition Lifecycle"]
        D[draft] --> R[review]
        R --> A[approved]
        R --> REJ[rejected]
        REJ --> D
        A --> DEP[deprecated]
    end

    style D fill:#fef3c7
    style R fill:#e0e7ff
    style A fill:#d1fae5
    style REJ fill:#fecaca
    style DEP fill:#e5e7eb
```

### 草稿（Draft）状态

定义正在编写中，尚未准备好评审。

```
{definition_slug}/
├── definition.md
├── .version
└── .draft                      # Empty signal: still in draft
```

### 评审（Review）状态

定义已完成，等待批准。

```
{definition_slug}/
├── definition.md
├── .version
├── .ready_for_review           # Empty signal
└── .review_requested_at        # Timestamp
```

### 已批准（Approved）状态

定义已获批准，可被引用/实现。

```
{definition_slug}/
├── definition.md
├── .version
├── .approved                   # Empty signal
├── .approved_by_{name}         # Who approved
└── .approved_at                # When approved
```

### 已拒绝（Rejected）状态

定义被拒绝，需要返工。

```
{definition_slug}/
├── definition.md
├── .version
├── .rejected                   # Empty signal
├── .rejected_reason            # Why rejected
└── .rejected_at                # When rejected
```

### 已弃用（Deprecated）状态

定义已过时，被其他内容取代。

```
{definition_slug}/
├── definition.md
├── .version
├── .deprecated                 # Empty signal
├── .deprecated_reason          # Why deprecated
├── .deprecated_at              # When deprecated
└── .superseded_by              # What replaces it
```

---

## 创建定义：流程

```mermaid
flowchart TD
    A[Need to define something] --> B{What type?}
    B -->|Business| C[ogt-docs-define-business]
    B -->|Feature| D[ogt-docs-define-feature]
    B -->|Technical| E[ogt-docs-define-code]
    B -->|Marketing| F[ogt-docs-define-marketing]
    B -->|Brand| G[ogt-docs-define-branding]
    B -->|Tools| H[ogt-docs-define-tools]
    B -->|Other| I[Use this skill]

    I --> J[Ask clarifying questions]
    J --> K[Draft definition]
    K --> L[Request review]
    L --> M{Approved?}
    M -->|Yes| N[Mark approved]
    M -->|No| O[Address feedback]
    O --> K
```

### 第 1 步：提出澄清性问题

在编写任何定义之前，先收集信息：

**核心问题（始终提问）：**

1. 这个概念的名称/标识符是什么？
2. 用一句话描述它"是什么"？
3. 它为何需要存在？它解决什么问题？
4. 它"不是"什么？（边界）
5. 它与哪些其他概念相关？

**上下文问题（按相关性提问）：** 6. 利益相关者是谁？ 7. 是否已有类似的概念？ 8. 哪些决策导致了这个概念？ 9. 成功标准是什么？

### 第 2 步：起草定义

根据类型使用相应的模板（见各子技能）。

**通用定义模板：**

```markdown
# Definition: {Name}

## Overview

One paragraph explaining what this is and why it exists.

## Core Concept

Detailed explanation of the concept.

### Key Characteristics

- Characteristic 1
- Characteristic 2
- Characteristic 3

### Boundaries

What this is NOT:

- Not X
- Not Y
- Not Z

## Relationships

How this relates to other concepts.

| Related Concept | Relationship               |
| --------------- | -------------------------- |
| Concept A       | Uses/Contains/Depends on   |
| Concept B       | Parallel to/Alternative to |

## Examples

Concrete examples that illustrate the concept.

### Example 1: {Name}

Description of example.

### Example 2: {Name}

Description of example.

## Open Questions

Unresolved questions that need future discussion.

- Question 1?
- Question 2?
```

### 第 3 步：添加信号文件

```bash
# Create version file
echo '{"schema": "1.0", "created": "'$(date -Iseconds)'"}' > .version

# Mark as draft
touch .draft
```

### 第 4 步：请求评审

```bash
# Remove draft signal
rm .draft

# Add review signals
touch .ready_for_review
echo "$(date -Iseconds)" > .review_requested_at
```

### 第 5 步：处理评审结果

**如果获批准：**

```bash
rm .ready_for_review .review_requested_at
touch .approved
touch .approved_by_{reviewer_name}
echo "$(date -Iseconds)" > .approved_at
```

**如果被拒绝：**

```bash
rm .ready_for_review .review_requested_at
touch .rejected
echo "Reason for rejection" > .rejected_reason
echo "$(date -Iseconds)" > .rejected_at
# Then address feedback and restart from Step 2
```

---

## 信号文件参考

### 状态信号（空文件）

| 信号                | 含义                   |
| ------------------- | ---------------------- |
| `.draft`            | 仍在编写中             |
| `.ready_for_review` | 已准备好评审           |
| `.approved`         | 已批准使用             |
| `.rejected`         | 被拒绝，需要返工       |
| `.deprecated`       | 不再有效               |

### 归属信号（空文件）

| 信号                  | 含义         |
| --------------------- | ------------ |
| `.approved_by_{name}` | 由谁批准     |
| `.created_by_{name}`  | 由谁创建     |
| `.reviewed_by_{name}` | 由谁评审     |

### 内容信号（包含文本）

| 信号                   | 内容                                        |
| ---------------------- | ------------------------------------------- |
| `.version`             | JSON: `{"schema": "1.0", "created": "..."}` |
| `.rejected_reason`     | 拒绝原因                                    |
| `.deprecated_reason`   | 弃用原因                                    |
| `.superseded_by`       | 替代定义的路径                              |
| `.review_requested_at` | ISO 时间戳                                  |
| `.approved_at`         | ISO 时间戳                                  |
| `.rejected_at`         | ISO 时间戳                                  |
| `.deprecated_at`       | ISO 时间戳                                  |

---

## 引用定义

当其他文档引用某个定义时：

```markdown
See [Definition: User Types](docs/definitions/business/user_types/)
Per the [Service Layer Definition](docs/definitions/technical/service_layer/)
```

当代码实现某个定义时，添加注释：

```typescript
/**
 * Implements: docs/definitions/technical/service_layer/
 * @see definition.md for contracts
 */
export class UserService implements IService {
  // ...
}
```

---

## 常见错误

| 错误                         | 为何错误                                   | 正确做法                                |
| ---------------------------- | ------------------------------------------ | --------------------------------------- |
| 将定义与规则混在一起         | 混淆了"是什么"与"如何做"                    | 保持定义纯粹，把"如何做"放到 rules/      |
| 缺少边界部分                 | 范围不清会导致范围蔓延                      | 始终定义它"不是"什么                     |
| 跳过评审                     | 未经验证的定义会导致认知不一致              | 始终获取批准                             |
| 编辑已批准的定义             | 破坏引用                                    | 创建新版本或弃用                        |
| 缺少关系部分                 | 孤立的定义会遗漏关联                        | 显式映射各项关系                        |
| 过于抽象                     | 无法实现                                    | 包含具体示例                            |
| 过于具体                     | 无法适应变化                                | 保持在概念层面                          |

---

## 质量检查清单

在请求评审之前，请确认：

- [ ] 概述在一段内说明了"是什么"和"为什么"
- [ ] 核心概念足够详细，便于理解
- [ ] 边界清晰地说明了它"不是"什么
- [ ] 关系映射到其他定义
- [ ] 提供了至少 2 个具体示例
- [ ] 列出了开放性问题（如有）
- [ ] 已创建 .version 文件
- [ ] 存在 .draft 信号（请求评审时将被移除）
