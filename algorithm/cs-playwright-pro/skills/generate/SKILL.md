---
name: "generate"
description: >-
  生成 Playwright 测试。当用户说"编写测试""生成测试""为……添加测试""测试这个组件""e2e 测试""为……创建测试""测试这个页面"或"测试这个功能"时使用。
description_en: >-
  Generates Playwright tests. Use when the user says "write tests", "generate tests", "add tests for...", "test this component", "e2e test", "create tests for...", "test this page", or "test this feature".
description_ar: >-
  أنشئ اختبارات Playwright. استخدمه عندما يقول المستخدم "اكتب اختبارًا" أو "أنشئ اختبارًا" أو "أضف اختبارًا لـ..." أو "اختبر هذا المكوّن" أو "اختبار e2e" أو "أنشئ اختبارًا لـ..." أو "اختبر هذه الصفحة" أو "اختبر هذه الميزة".
description_ms: >-
  Jana ujian Playwright. Gunakan apabila pengguna berkata "tulis ujian", "jana ujian", "tambah ujian untuk...", "uji komponen ini", "ujian e2e", "cipta ujian untuk...", "uji halaman ini", atau "uji ciri ini".
description_vi: >-
  Tạo bài kiểm thử Playwright. Dùng khi người dùng nói "viết kiểm thử", "tạo kiểm thử", "thêm kiểm thử cho...", "kiểm thử thành phần này", "kiểm thử e2e", "tạo kiểm thử cho...", "kiểm thử trang này" hoặc "kiểm thử tính năng này".
---

# Generate Playwright Tests

Generate production-ready Playwright tests from a user story, URL, component name, or feature description.

## Input

`$ARGUMENTS` contains what to test. Examples:
- `"user can log in with email and password"`
- `"the checkout flow"`
- `"src/components/UserProfile.tsx"`
- `"the search page with filters"`

## Steps

### 1. Understand the Target

Parse `$ARGUMENTS` to determine:
- **User story**: Extract the behavior to verify
- **Component path**: Read the component source code
- **Page/URL**: Identify the route and its elements
- **Feature name**: Map to relevant app areas

### 2. Explore the Codebase

Use the `Explore` subagent to gather context:

- Read `playwright.config.ts` for `testDir`, `baseURL`, `projects`
- Check existing tests in `testDir` for patterns, fixtures, and conventions
- If a component path is given, read the component to understand its props, states, and interactions
- Check for existing page objects in `pages/`
- Check for existing fixtures in `fixtures/`
- Check for auth setup (`auth.setup.ts` or `storageState` config)

### 3. Select Templates

Check `templates/` in this plugin for matching patterns:

| If testing... | Load template from |
|---|---|
| Login/auth flow | `templates/auth/login.md` |
| CRUD operations | `templates/crud/` |
| Checkout/payment | `templates/checkout/` |
| Search/filter UI | `templates/search/` |
| Form submission | `templates/forms/` |
| Dashboard/data | `templates/dashboard/` |
| Settings page | `templates/settings/` |
| Onboarding flow | `templates/onboarding/` |
| API endpoints | `templates/api/` |
| Accessibility | `templates/accessibility/` |

Adapt the template to the specific app — replace `{{placeholders}}` with actual selectors, URLs, and data.

### 4. Generate the Test

Follow these rules:

**Structure:**
```typescript
import { test, expect } from '@playwright/test';
// Import custom fixtures if the project uses them

test.describe('Feature Name', () => {
  // Group related behaviors

  test('should <expected behavior>', async ({ page }) => {
    // Arrange: navigate, set up state
    // Act: perform user action
    // Assert: verify outcome
  });
});
```

**Locator priority** (use the first that works):
1. `getByRole()` — buttons, links, headings, form elements
2. `getByLabel()` — form fields with labels
3. `getByText()` — non-interactive text content
4. `getByPlaceholder()` — inputs with placeholder text
5. `getByTestId()` — when semantic options aren't available

**Assertions** — always web-first:
```typescript
// GOOD — auto-retries
await expect(page.getByRole('heading')).toBeVisible();
await expect(page.getByRole('alert')).toHaveText('Success');

// BAD — no retry
const text = await page.textContent('.msg');
expect(text).toBe('Success');
```

**Never use:**
- `page.waitForTimeout()`
- `page.$(selector)` or `page.$$(selector)`
- Bare CSS selectors unless absolutely necessary
- `page.evaluate()` for things locators can do

**Always include:**
- Descriptive test names that explain the behavior
- Error/edge case tests alongside happy path
- Proper `await` on every Playwright call
- `baseURL`-relative navigation (`page.goto('/')` not `page.goto('http://...')`)

### 5. Match Project Conventions

- If project uses TypeScript → generate `.spec.ts`
- If project uses JavaScript → generate `.spec.js` with `require()` imports
- If project has page objects → use them instead of inline locators
- If project has custom fixtures → import and use them
- If project has a test data directory → create test data files there

### 6. Generate Supporting Files (If Needed)

- **Page object**: If the test touches 5+ unique locators on one page, create a page object
- **Fixture**: If the test needs shared setup (auth, data), create or extend a fixture
- **Test data**: If the test uses structured data, create a JSON file in `test-data/`

### 7. Verify

Run the generated test:

```bash
npx playwright test <generated-file> --reporter=list
```

If it fails:
1. Read the error
2. Fix the test (not the app)
3. Run again
4. If it's an app issue, report it to the user

## Output

- Generated test file(s) with path
- Any supporting files created (page objects, fixtures, data)
- Test run result
- Coverage note: what behaviors are now tested

---

## 中文说明

# 生成 Playwright 测试

根据用户故事、URL、组件名称或功能描述，生成可用于生产环境的 Playwright 测试。

## 输入

`$ARGUMENTS` 包含要测试的内容。示例：
- `"user can log in with email and password"`
- `"the checkout flow"`
- `"src/components/UserProfile.tsx"`
- `"the search page with filters"`

## 步骤

### 1. 理解目标

解析 `$ARGUMENTS` 以确定：
- **用户故事**：提取要验证的行为
- **组件路径**：读取组件源代码
- **页面/URL**：识别路由及其元素
- **功能名称**：映射到相关的应用区域

### 2. 探索代码库

使用 `Explore` 子代理收集上下文：

- 读取 `playwright.config.ts` 以获取 `testDir`、`baseURL`、`projects`
- 检查 `testDir` 中现有的测试，了解其模式、fixture 和约定
- 如果给出了组件路径，读取该组件以了解其 props、状态和交互
- 检查 `pages/` 中现有的 page object
- 检查 `fixtures/` 中现有的 fixture
- 检查认证配置（`auth.setup.ts` 或 `storageState` 配置）

### 3. 选择模板

在本插件的 `templates/` 中查找匹配的模式：

| 如果测试…… | 加载模板自 |
|---|---|
| 登录/认证流程 | `templates/auth/login.md` |
| CRUD 操作 | `templates/crud/` |
| 结账/支付 | `templates/checkout/` |
| 搜索/筛选 UI | `templates/search/` |
| 表单提交 | `templates/forms/` |
| 仪表盘/数据 | `templates/dashboard/` |
| 设置页面 | `templates/settings/` |
| 新手引导流程 | `templates/onboarding/` |
| API 端点 | `templates/api/` |
| 无障碍 | `templates/accessibility/` |

根据具体应用调整模板——将 `{{placeholders}}` 替换为实际的选择器、URL 和数据。

### 4. 生成测试

遵循以下规则：

**结构：**
```typescript
import { test, expect } from '@playwright/test';
// Import custom fixtures if the project uses them

test.describe('Feature Name', () => {
  // Group related behaviors

  test('should <expected behavior>', async ({ page }) => {
    // Arrange: navigate, set up state
    // Act: perform user action
    // Assert: verify outcome
  });
});
```

**定位器优先级**（使用第一个有效的）：
1. `getByRole()` —— 按钮、链接、标题、表单元素
2. `getByLabel()` —— 带标签的表单字段
3. `getByText()` —— 非交互式文本内容
4. `getByPlaceholder()` —— 带占位符文本的输入框
5. `getByTestId()` —— 当没有语义化选项可用时

**断言** —— 始终使用 web-first：
```typescript
// GOOD — auto-retries
await expect(page.getByRole('heading')).toBeVisible();
await expect(page.getByRole('alert')).toHaveText('Success');

// BAD — no retry
const text = await page.textContent('.msg');
expect(text).toBe('Success');
```

**切勿使用：**
- `page.waitForTimeout()`
- `page.$(selector)` 或 `page.$$(selector)`
- 除非绝对必要，否则不使用裸 CSS 选择器
- 用 `page.evaluate()` 做定位器能做的事

**始终包含：**
- 能说明行为的描述性测试名称
- 在 happy path 之外，同时包含错误/边界场景测试
- 在每个 Playwright 调用上正确使用 `await`
- 基于 `baseURL` 的相对导航（`page.goto('/')` 而非 `page.goto('http://...')`）

### 5. 匹配项目约定

- 如果项目使用 TypeScript → 生成 `.spec.ts`
- 如果项目使用 JavaScript → 生成 `.spec.js` 并使用 `require()` 导入
- 如果项目有 page object → 使用它们而非内联定位器
- 如果项目有自定义 fixture → 导入并使用它们
- 如果项目有测试数据目录 → 在那里创建测试数据文件

### 6. 生成支持文件（如有需要）

- **Page object**：如果测试在一个页面上涉及 5 个以上独立定位器，创建一个 page object
- **Fixture**：如果测试需要共享的初始化设置（认证、数据），创建或扩展一个 fixture
- **测试数据**：如果测试使用结构化数据，在 `test-data/` 中创建一个 JSON 文件

### 7. 验证

运行生成的测试：

```bash
npx playwright test <generated-file> --reporter=list
```

如果失败：
1. 阅读错误信息
2. 修复测试（而非应用）
3. 再次运行
4. 如果是应用本身的问题，向用户报告

## 输出

- 生成的测试文件及其路径
- 创建的任何支持文件（page object、fixture、数据）
- 测试运行结果
- 覆盖说明：现在测试了哪些行为
