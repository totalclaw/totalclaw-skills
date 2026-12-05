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
