---
name: vue-pinia-best-practices
description: Pinia 商店、状态管理模式、商店设置以及商店的反应性。
description_en: "Pinia stores, state management patterns, store setup, and store reactivity."
description_ar: "متاجر Pinia وأنماط إدارة الحالة وإعداد المتجر وتفاعلية المتجر."
description_ms: "Kedai Pinia, corak pengurusan keadaan, kedai Tetapan dan kereaktifan kedai."
description_vi: "Pinia store, mô hình quản lý trạng thái, Cài đặt store và tính phản ứng của store."
version: 1.0.0
license: MIT
author: github.com/vuejs-ai
---

Pinia best practices, common gotchas, and state management patterns.

### Store Setup
- Getting "getActivePinia was called" error at startup → See [pinia-no-active-pinia-error](reference/pinia-no-active-pinia-error.md)
- Setup stores missing state in DevTools or SSR → See [pinia-setup-store-return-all-state](reference/pinia-setup-store-return-all-state.md)

### Reactivity
- Store destructuring stops updating UI reactively → See [pinia-store-destructuring-breaks-reactivity](reference/pinia-store-destructuring-breaks-reactivity.md)
- Store methods lose context in template calls → See [store-method-binding-parentheses](reference/store-method-binding-parentheses.md)

### State Patterns
- Filters reset on refresh or can't be shared → See [state-url-for-ephemeral-filters](reference/state-url-for-ephemeral-filters.md)
- Building production app without DevTools or conventions → See [state-use-pinia-for-large-apps](reference/state-use-pinia-for-large-apps.md)
