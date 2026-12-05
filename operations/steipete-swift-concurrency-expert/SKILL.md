---
name: swift-concurrency-expert
description: Swift 6.2+ 的 Swift 并发审查和修复。当要求检查 Swift 并发使用情况、提高并发合规性或修复功能或文件中的 Swift 并发编译器错误时使用。
description_en: "Swift concurrency review and fixes for Swift 6.2+. Use when asked to check Swift concurrency usage, improve concurrency compliance, or fix Swift concurrency compiler errors in features or files."
description_ar: "مراجعة التزامن السريع وإصلاحات لـ Swift 6.2+. استخدمه عندما يُطلب منك التحقق من استخدام التزامن في Swift، أو تحسين التوافق مع التزامن، أو إصلاح أخطاء مترجم التزامن في Swift في الميزات أو الملفات."
description_ms: "Semakan dan pembaikan konkurensi Swift 6.2+. Gunakan apabila diminta menyemak penggunaan konkurensi Swift, meningkatkan pematuhan konkurensi atau membaiki ralat pengkompil konkurensi Swift dalam ciri atau fail."
description_vi: "Xem xét và sửa lỗi Swift Concurrency cho Swift 6.2+. Dùng khi được yêu cầu kiểm tra việc sử dụng Swift Concurrency, cải thiện tính tuân thủ concurrency hoặc sửa lỗi biên dịch Swift Concurrency trong tính năng hoặc tệp."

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
