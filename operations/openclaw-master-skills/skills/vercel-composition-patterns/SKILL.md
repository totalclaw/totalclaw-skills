---
name: vercel-composition-patterns
description:
  React composition patterns that scale. Use when refactoring components with
  boolean prop proliferation, building flexible component libraries, or
  designing reusable APIs. Triggers on tasks involving compound components,
  render props, context providers, or component architecture. Includes React 19
  API changes.
description_zh: "可扩展的 React 组合模式。适用于重构存在布尔属性泛滥的组件、构建灵活的组件库或设计可复用 API 时。触发场景包括复合组件、渲染属性、上下文提供者或组件架构相关任务。包含 React 19 API 变更。"
description_ar: "أنماط تركيب React القابلة للتوسع. استخدمها عند إعادة هيكلة المكونات التي تعاني من تكاثر الخصائص المنطقية، أو بناء مكتبات مكونات مرنة، أو تصميم واجهات برمجة تطبيقات قابلة لإعادة الاستخدام. تُفعّل في المهام المتعلقة بالمكونات المركبة أو خصائص العرض أو مزوّدي السياق أو هندسة المكونات. تشمل تغييرات واجهة React 19."
description_ms: "Corak komposisi React yang berskala. Gunakan semasa membina semula komponen dengan percambahan prop boolean, membina pustaka komponen yang fleksibel, atau mereka bentuk API boleh guna semula. Dicetuskan oleh tugasan yang melibatkan komponen kompaun, render prop, penyedia konteks atau seni bina komponen. Termasuk perubahan API React 19."
description_vi: "Các mẫu kết hợp React có thể mở rộng. Dùng khi tái cấu trúc component bị gia tăng prop boolean, xây dựng thư viện component linh hoạt hoặc thiết kế API tái sử dụng. Kích hoạt cho các tác vụ liên quan đến compound component, render props, context provider hoặc kiến trúc component. Bao gồm các thay đổi API của React 19."
license: MIT
metadata:
  author: vercel
  version: '1.0.0'
---

# React Composition Patterns

Composition patterns for building flexible, maintainable React components. Avoid
boolean prop proliferation by using compound components, lifting state, and
composing internals. These patterns make codebases easier for both humans and AI
agents to work with as they scale.

## When to Apply

Reference these guidelines when:

- Refactoring components with many boolean props
- Building reusable component libraries
- Designing flexible component APIs
- Reviewing component architecture
- Working with compound components or context providers

## Rule Categories by Priority

| Priority | Category                | Impact | Prefix          |
| -------- | ----------------------- | ------ | --------------- |
| 1        | Component Architecture  | HIGH   | `architecture-` |
| 2        | State Management        | MEDIUM | `state-`        |
| 3        | Implementation Patterns | MEDIUM | `patterns-`     |
| 4        | React 19 APIs           | MEDIUM | `react19-`      |

## Quick Reference

### 1. Component Architecture (HIGH)

- `architecture-avoid-boolean-props` - Don't add boolean props to customize
  behavior; use composition
- `architecture-compound-components` - Structure complex components with shared
  context

### 2. State Management (MEDIUM)

- `state-decouple-implementation` - Provider is the only place that knows how
  state is managed
- `state-context-interface` - Define generic interface with state, actions, meta
  for dependency injection
- `state-lift-state` - Move state into provider components for sibling access

### 3. Implementation Patterns (MEDIUM)

- `patterns-explicit-variants` - Create explicit variant components instead of
  boolean modes
- `patterns-children-over-render-props` - Use children for composition instead
  of renderX props

### 4. React 19 APIs (MEDIUM)

> **⚠️ React 19+ only.** Skip this section if using React 18 or earlier.

- `react19-no-forwardref` - Don't use `forwardRef`; use `use()` instead of `useContext()`

## How to Use

Read individual rule files for detailed explanations and code examples:

```
rules/architecture-avoid-boolean-props.md
rules/state-context-interface.md
```

Each rule file contains:

- Brief explanation of why it matters
- Incorrect code example with explanation
- Correct code example with explanation
- Additional context and references

## Full Compiled Document

For the complete guide with all rules expanded: `AGENTS.md`
