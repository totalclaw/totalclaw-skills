---
name: swift-architecture-skill
description: |
  Swift 架构设计和实现模式的代理技能，以及特定于架构的剧本和审查清单。在设计新功能、重构现有模块、审查拉取请求或调试 SwiftUI/UIKit 项目中的可维护性问题时使用，并且您需要 MVVM、MVI、TCA、Clean Architecture、VIPER 或 Reactive 模式的具体指导。
description_en: "Agent skill for Swift architecture design and implementation patterns, plus architecture-specific playbooks and review checklists. Use when designing new features, refactoring existing modules, reviewing pull requests, or debugging maintainability issues in SwiftUI/UIKit projects, and you need concrete guidance on MVVM, MVI, TCA, Clean Architecture, VIPER, or Reactive patterns."
description_ar: "مهارة وكيل لأنماط تصميم وتنفيذ بنية Swift، مع أدلة خاصة بالبنية وقوائم مراجعة. تُستخدم عند تصميم ميزة جديدة أو إعادة هيكلة وحدة قائمة أو مراجعة طلب سحب أو تصحيح مشكلات قابلية الصيانة في مشاريع SwiftUI/UIKit، وعندما تحتاج إلى إرشاد محدد حول أنماط MVVM أو MVI أو TCA أو Clean Architecture أو VIPER أو Reactive."
description_ms: "Kemahiran ejen untuk corak reka bentuk dan pelaksanaan seni bina Swift, serta playbook dan senarai semak khusus seni bina. Gunakan semasa mereka bentuk ciri baharu, membina semula modul sedia ada, menyemak permintaan tarik atau menyahpepijat isu kebolehselenggaraan dalam projek SwiftUI/UIKit, dan anda memerlukan panduan khusus untuk corak MVVM, MVI, TCA, Clean Architecture, VIPER atau Reactive."
description_vi: "Agent Kỹ năng về thiết kế kiến trúc Swift và mẫu triển khai, cùng các playbook và danh sách kiểm tra dành riêng cho kiến trúc. Dùng khi thiết kế tính năng mới, tái cấu trúc mô-đun hiện có, xem xét pull request hoặc gỡ lỗi các vấn đề bảo trì trong dự án SwiftUI/UIKit, và bạn cần hướng dẫn cụ thể về MVVM, MVI, TCA, Clean Architecture, VIPER hoặc mẫu Reactive."

---

# Swift Architecture Skill

## Overview

Use this skill to pick the best Swift architecture playbook for SwiftUI/UIKit codebases and apply it to the user’s task.

## Workflow

### Step 1: Analyze the Request Context

Before selecting an architecture, capture:
- task type (new feature, refactor, PR review, debugging)
- UI stack (SwiftUI, UIKit, or mixed)
- scope (single screen, multi-screen, app-wide)
- existing conventions to preserve

### Step 2: Select the Architecture

If the user explicitly names an architecture, treat it as the initial candidate and run a fit check before committing:
- validate against UI stack fit (SwiftUI/UIKit/mixed), state complexity, effect orchestration needs, team familiarity, and existing codebase conventions
- if it fits, proceed with the requested architecture
- if it mismatches key constraints, explicitly explain the mismatch and recommend the closest-fit alternative from `references/selection-guide.md`
- if the user still insists on a mismatched architecture, proceed with a risk-mitigated plan and state the risks up front

When no architecture is named, load `references/selection-guide.md` and infer the best fit from stated constraints (state complexity, team familiarity, testing goals, effect orchestration needs, and framework preferences). Explain the recommendation briefly.

Architecture reference mapping:
- MVVM → `references/mvvm.md`
- MVI → `references/mvi.md`
- TCA → `references/tca.md`
- Clean Architecture → `references/clean-architecture.md`
- VIPER → `references/viper.md`
- Reactive → `references/reactive.md`

### Step 3: Analyze Existing Codebase (When Applicable)

When code already exists:
- detect current architecture and DI style
- note concurrency model (async/await, Combine, GCD, mixed)
- align recommendations to local conventions

### Step 4: Produce Concrete Deliverables

Read the selected architecture reference and convert its guidance into deliverables tailored to the user's request:

- **File and module structure**: directory layout with file names specific to the feature
- **State and dependency boundaries**: concrete types, protocols, and injection points
- **Async strategy**: cancellation, actor isolation, and error paths
- **Testing strategy**: what to test, how to stub dependencies, and example test structure
- **Migration path** (for refactors): incremental steps to move from current to target architecture
- **UI stack adaptation**: where SwiftUI and UIKit guidance should differ for the chosen architecture

### Step 5: Validate with Checklist

End with the architecture-specific PR review checklist from the reference file, adapted to the user's feature.

## Output Requirements

- Keep recommendations scoped to the requested feature or review task.
- Prefer protocol-based dependency injection and explicit state modeling.
- Flag anti-patterns found in existing code and provide direct fixes.
- Include cancellation and error handling in all async flows.
- For explicit architecture requests, include a short fit result (`fit` or `mismatch`) with 1-2 reasons.
- For mismatch cases, include one closest-fit alternative and why it better matches the stated constraints.
- When writing code, include only the patterns relevant to the task — do not dump entire playbooks.
- Treat reference snippets as illustrative by default; add full compile scaffolding only if the user asks for runnable code.
- Ask only minimum blocking questions; otherwise proceed with explicit assumptions stated up front.
- When reviewing PRs, use the architecture-specific checklist and call out specific violations with line-level fixes.

---

## 中文说明

# Swift Architecture Skill

## 概述

使用此技能为 SwiftUI/UIKit 代码库挑选最合适的 Swift 架构剧本，并将其应用到用户的任务中。

## 工作流程

### 第 1 步：分析请求上下文

在选择架构之前，先捕获以下信息：
- 任务类型（新功能、重构、PR 审查、调试）
- UI 技术栈（SwiftUI、UIKit 或混合）
- 范围（单一界面、多界面、应用级）
- 需要保留的现有约定

### 第 2 步：选择架构

如果用户明确指定了某种架构，将其视为初始候选方案，并在最终确定前进行适配性检查：
- 针对 UI 技术栈适配性（SwiftUI/UIKit/混合）、状态复杂度、副作用编排需求、团队熟悉度以及现有代码库约定进行验证
- 如果适配，则继续采用所请求的架构
- 如果与关键约束不匹配，明确说明不匹配之处，并从 `references/selection-guide.md` 中推荐最贴合的替代方案
- 如果用户仍坚持使用不匹配的架构，则按照风险缓解方案推进，并预先说明相关风险

当未指定架构时，加载 `references/selection-guide.md`，并根据所述约束（状态复杂度、团队熟悉度、测试目标、副作用编排需求以及框架偏好）推断最佳适配方案。简要说明推荐理由。

架构参考映射：
- MVVM → `references/mvvm.md`
- MVI → `references/mvi.md`
- TCA → `references/tca.md`
- Clean Architecture → `references/clean-architecture.md`
- VIPER → `references/viper.md`
- Reactive → `references/reactive.md`

### 第 3 步：分析现有代码库（如适用）

当代码已经存在时：
- 检测当前架构和 DI 风格
- 记录并发模型（async/await、Combine、GCD、混合）
- 使推荐方案与本地约定保持一致

### 第 4 步：产出具体交付物

阅读所选架构的参考文档，并将其指导转化为针对用户请求量身定制的交付物：

- **文件和模块结构**：包含针对该功能的具体文件名的目录布局
- **状态与依赖边界**：具体的类型、协议和注入点
- **异步策略**：取消、actor 隔离以及错误路径
- **测试策略**：测试什么、如何对依赖进行打桩，以及示例测试结构
- **迁移路径**（针对重构）：从当前架构迁移到目标架构的增量步骤
- **UI 技术栈适配**：针对所选架构，SwiftUI 与 UIKit 指导应在何处有所不同

### 第 5 步：用清单进行验证

以参考文件中特定于该架构的 PR 审查清单作为结尾，并根据用户的功能进行调整。

## 输出要求

- 将推荐范围限定在所请求的功能或审查任务内。
- 优先采用基于协议的依赖注入和显式状态建模。
- 标记现有代码中发现的反模式，并提供直接的修复方案。
- 在所有异步流程中包含取消和错误处理。
- 对于明确的架构请求，附上简短的适配结果（`fit` 或 `mismatch`）及 1-2 条理由。
- 对于不匹配的情况，给出一个最贴合的替代方案，并说明它为何更符合所述约束。
- 编写代码时，只包含与任务相关的模式——不要倾倒整本剧本。
- 默认将参考代码片段视为示意性内容；仅在用户要求可运行代码时才添加完整的编译脚手架。
- 仅询问最少的阻塞性问题；否则按照预先声明的显式假设推进。
- 审查 PR 时，使用特定于架构的清单，并指出具体的违规之处及行级修复方案。
