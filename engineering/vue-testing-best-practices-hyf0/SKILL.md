---
name: vue-testing-best-practices
version: 1.0.0
license: MIT
author: github.com/vuejs-ai
description: 用于 Vue.js 测试。涵盖 Vitest、Vue Test Utils、组件测试、模拟、测试模式和用于 E2E 测试的 Playwright。
description_en: "Used for Vue.js testing. Covers Vitest, Vue Test Utils, component testing, mocking, test patterns and Playwright for E2E testing."
description_ar: "يُستخدم لاختبار Vue.js. يغطي Vitest، Vue أدوات الاختبار واختبار المكونات والسخرية وأنماط الاختبار والكاتب المسرحي لاختبار E2E."
description_ms: "Untuk ujian Vue.js. Merangkumi Vitest, Vue Test Utils, ujian komponen, mock, mod ujian dan Playwright untuk ujian E2E."
description_vi: "Dùng cho kiểm thử Vue.js. Bao gồm Vitest, Vue Test Utils, kiểm thử thành phần, mô phỏng, chế độ kiểm thử và Playwright cho kiểm thử E2E."

---

Vue.js testing best practices, patterns, and common gotchas.

### Testing
- Setting up test infrastructure for Vue 3 projects → See [testing-vitest-recommended-for-vue](reference/testing-vitest-recommended-for-vue.md)
- Tests keep breaking when refactoring component internals → See [testing-component-blackbox-approach](reference/testing-component-blackbox-approach.md)
- Tests fail intermittently with race conditions → See [testing-async-await-flushpromises](reference/testing-async-await-flushpromises.md)
- Composables using lifecycle hooks or inject fail to test → See [testing-composables-helper-wrapper](reference/testing-composables-helper-wrapper.md)
- Getting "injection Symbol(pinia) not found" errors in tests → See [testing-pinia-store-setup](reference/testing-pinia-store-setup.md)
- Components with async setup won't render in tests → See [testing-suspense-async-components](reference/testing-suspense-async-components.md)
- Snapshot tests keep passing despite broken functionality → See [testing-no-snapshot-only](reference/testing-no-snapshot-only.md)
- Choosing end-to-end testing framework for Vue apps → See [testing-e2e-playwright-recommended](reference/testing-e2e-playwright-recommended.md)
- Tests need to verify computed styles or real DOM events → See [testing-browser-vs-node-runners](reference/testing-browser-vs-node-runners.md)
- Testing components created with defineAsyncComponent fails → See [async-component-testing](reference/async-component-testing.md)
- Teleported modal content can't be found in wrapper queries → See [teleport-testing-complexity](reference/teleport-testing-complexity.md)

## Reference

- [Vue.js Testing Guide](https://vuejs.org/guide/scaling-up/testing)
- [Vue Test Utils](https://test-utils.vuejs.org/)
- [Vitest Documentation](https://vitest.dev/)
- [Playwright Documentation](https://playwright.dev/)
