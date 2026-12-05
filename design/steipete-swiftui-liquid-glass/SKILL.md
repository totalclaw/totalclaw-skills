---
name: swiftui-liquid-glass
description: |
  使用 iOS 26+ Liquid Glass API 实施、审查或改进 SwiftUI 功能。当被要求在新的 SwiftUI UI 中采用 Liquid Glass、将现有功能重构为 Liquid Glass 或检查 Liquid Glass 使用情况的正确性、性能和设计一致性时使用。
description_en: "Implement, review, or improve SwiftUI features using iOS 26+ Liquid Glass API. Use when asked to adopt Liquid Glass in a new SwiftUI UI, refactor existing features to Liquid Glass, or check Liquid Glass usage for correctness, performance, and design consistency."
description_ar: "استخدم iOS 26+ Liquid Glass API لتنفيذ ميزات SwiftUI أو مراجعتها أو تحسينها. استخدمه عند الطلب لاعتماد Liquid Glass في واجهة SwiftUI جديدة، أو إعادة هيكلة ميزات موجودة إلى Liquid Glass، أو التحقق من صحة استخدام Liquid Glass وأدائه واتساقه التصميمي."
description_ms: "Laksanakan, semak atau perbaiki ciri SwiftUI menggunakan API Liquid Glass iOS 26+. Gunakan apabila diminta untuk mengguna pakai Liquid Glass dalam UI SwiftUI baharu, membina semula ciri sedia ada kepada Liquid Glass atau menyemak ketepatan, prestasi dan konsistensi reka bentuk penggunaan Liquid Glass."
description_vi: "Triển khai, đánh giá hoặc cải thiện các tính năng SwiftUI bằng iOS 26+ Liquid Glass API. Sử dụng khi được yêu cầu áp dụng Liquid Glass trong giao diện SwiftUI mới, tái cấu trúc các tính năng hiện có sang Liquid Glass hoặc kiểm tra tính đúng đắn, hiệu năng và tính nhất quán thiết kế của việc sử dụng Liquid Glass."

---

# SwiftUI Liquid Glass

_Attribution: copied from @Dimillian’s `Dimillian/Skills` (2025-12-31)._

## Overview
Use this skill to build or review SwiftUI features that fully align with the iOS 26+ Liquid Glass API. Prioritize native APIs (`glassEffect`, `GlassEffectContainer`, glass button styles) and Apple design guidance. Keep usage consistent, interactive where needed, and performance aware.

## Workflow Decision Tree
Choose the path that matches the request:

### 1) Review an existing feature
- Inspect where Liquid Glass should be used and where it should not.
- Verify correct modifier order, shape usage, and container placement.
- Check for iOS 26+ availability handling and sensible fallbacks.

### 2) Improve a feature using Liquid Glass
- Identify target components for glass treatment (surfaces, chips, buttons, cards).
- Refactor to use `GlassEffectContainer` where multiple glass elements appear.
- Introduce interactive glass only for tappable or focusable elements.

### 3) Implement a new feature using Liquid Glass
- Design the glass surfaces and interactions first (shape, prominence, grouping).
- Add glass modifiers after layout/appearance modifiers.
- Add morphing transitions only when the view hierarchy changes with animation.

## Core Guidelines
- Prefer native Liquid Glass APIs over custom blurs.
- Use `GlassEffectContainer` when multiple glass elements coexist.
- Apply `.glassEffect(...)` after layout and visual modifiers.
- Use `.interactive()` for elements that respond to touch/pointer.
- Keep shapes consistent across related elements for a cohesive look.
- Gate with `#available(iOS 26, *)` and provide a non-glass fallback.

## Review Checklist
- **Availability**: `#available(iOS 26, *)` present with fallback UI.
- **Composition**: Multiple glass views wrapped in `GlassEffectContainer`.
- **Modifier order**: `glassEffect` applied after layout/appearance modifiers.
- **Interactivity**: `interactive()` only where user interaction exists.
- **Transitions**: `glassEffectID` used with `@Namespace` for morphing.
- **Consistency**: Shapes, tinting, and spacing align across the feature.

## Implementation Checklist
- Define target elements and desired glass prominence.
- Wrap grouped glass elements in `GlassEffectContainer` and tune spacing.
- Use `.glassEffect(.regular.tint(...).interactive(), in: .rect(cornerRadius: ...))` as needed.
- Use `.buttonStyle(.glass)` / `.buttonStyle(.glassProminent)` for actions.
- Add morphing transitions with `glassEffectID` when hierarchy changes.
- Provide fallback materials and visuals for earlier iOS versions.

## Quick Snippets
Use these patterns directly and tailor shapes/tints/spacing.

```swift
if #available(iOS 26, *) {
    Text("Hello")
        .padding()
        .glassEffect(.regular.interactive(), in: .rect(cornerRadius: 16))
} else {
    Text("Hello")
        .padding()
        .background(.ultraThinMaterial, in: RoundedRectangle(cornerRadius: 16))
}
```

```swift
GlassEffectContainer(spacing: 24) {
    HStack(spacing: 24) {
        Image(systemName: "scribble.variable")
            .frame(width: 72, height: 72)
            .font(.system(size: 32))
            .glassEffect()
        Image(systemName: "eraser.fill")
            .frame(width: 72, height: 72)
            .font(.system(size: 32))
            .glassEffect()
    }
}
```

```swift
Button("Confirm") { }
    .buttonStyle(.glassProminent)
```

## Resources
- Reference guide: `references/liquid-glass.md`
- Prefer Apple docs for up-to-date API details.
