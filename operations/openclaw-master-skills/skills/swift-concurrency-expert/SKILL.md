---
name: swift-concurrency-expert
description: Swift Concurrency review and remediation for Swift 6.2+. Use when asked to review Swift Concurrency usage, improve concurrency compliance, or fix Swift concurrency compiler errors in a feature or file.
description_zh: "针对 Swift 6.2+ 的 Swift Concurrency 审查与修复。当被要求审查 Swift Concurrency 用法、提升并发合规性或修复功能或文件中的 Swift 并发编译器错误时使用。"
description_ar: "مراجعة Swift Concurrency ومعالجتها لـ Swift 6.2+. يُستخدم عند طلب مراجعة استخدام Swift Concurrency أو تحسين التوافق مع التزامن أو إصلاح أخطاء مترجم Swift المتعلقة بالتزامن في ميزة أو ملف."
description_ms: "Semakan dan pembaikan Swift Concurrency untuk Swift 6.2+. Gunakan apabila diminta menyemak penggunaan Swift Concurrency, meningkatkan pematuhan konkurensi atau membaiki ralat pengkompil konkurensi Swift dalam sesuatu ciri atau fail."
description_vi: "Đánh giá và khắc phục Swift Concurrency cho Swift 6.2+. Dùng khi được yêu cầu đánh giá việc sử dụng Swift Concurrency, cải thiện tuân thủ concurrency hoặc sửa lỗi biên dịch Swift concurrency trong một tính năng hoặc tệp."
---

# Swift Concurrency Expert

_Attribution: copied from @Dimillian’s `Dimillian/Skills` (2025-12-31)._

## Overview

Review and fix Swift Concurrency issues in Swift 6.2+ codebases by applying actor isolation, Sendable safety, and modern concurrency patterns with minimal behavior changes.

## Workflow

### 1. Triage the issue

- Capture the exact compiler diagnostics and the offending symbol(s).
- Identify the current actor context (`@MainActor`, `actor`, `nonisolated`) and whether a default actor isolation mode is enabled.
- Confirm whether the code is UI-bound or intended to run off the main actor.

### 2. Apply the smallest safe fix

Prefer edits that preserve existing behavior while satisfying data-race safety.

Common fixes:
- **UI-bound types**: annotate the type or relevant members with `@MainActor`.
- **Protocol conformance on main actor types**: make the conformance isolated (e.g., `extension Foo: @MainActor SomeProtocol`).
- **Global/static state**: protect with `@MainActor` or move into an actor.
- **Background work**: move expensive work into a `@concurrent` async function on a `nonisolated` type or use an `actor` to guard mutable state.
- **Sendable errors**: prefer immutable/value types; add `Sendable` conformance only when correct; avoid `@unchecked Sendable` unless you can prove thread safety.


## Reference material

- See `references/swift-6-2-concurrency.md` for Swift 6.2 changes, patterns, and examples.
- See `references/swiftui-concurrency-tour-wwdc.md` for SwiftUI-specific concurrency guidance.
