---
name: fosmvvm-serverrequest-test-generator
description: 使用 VaporTesting 生成 ServerRequest 测试。涵盖显示、创建、更新和删除操作的键入请求/响应验证。
description_en: "Use VaporTesting to generate ServerRequest tests. Covers typed request/response validation for display, create, update, and delete operations."
description_ar: "استخدم VaporTesting لإنشاء اختبارات ServerRequest. يغطي التحقق من صحة الطلب/الاستجابة المكتوبة لعمليات العرض والإنشاء والتحديث والحذف."
description_ms: "Gunakan VaporTesting untuk menjana ujian ServerRequest. Meliputi pengesahan permintaan/respons bertaip untuk operasi papar, cipta, kemas kini dan padam."
description_vi: "Sử dụng VaporTesting để tạo kiểm thử ServerRequest. Bao gồm xác thực yêu cầu/phản hồi có kiểu cho các thao tác hiển thị, tạo, cập nhật và xóa."
homepage: https://github.com/foscomputerservices/FOSUtilities
metadata: {"clawdbot": {"emoji": "🧪", "os": ["darwin", "linux"]}}
---

# FOSMVVM ServerRequest Test Generator

Generate test files for ServerRequest types using VaporTesting infrastructure.

## Conceptual Foundation

> For full architecture context, see [FOSMVVMArchitecture.md](../../docs/FOSMVVMArchitecture.md) | [OpenClaw reference]({baseDir}/references/FOSMVVMArchitecture.md)

ServerRequest testing uses **VaporTesting** infrastructure to send typed requests through the full server stack:

```
┌─────────────────────────────────────────────────────────────────────┐
│                    ServerRequest Test Flow                           │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  Test Code:                                                          │
│    let request = MyRequest(query: .init(...))                        │
│    app.testing().test(request, locale: en) { response in }           │
│                                                                      │
│  Infrastructure handles:                                             │
│    • Path derivation from type name (MyRequest → /my)                │
│    • HTTP method from action (ShowRequest → GET)                     │
│    • Query/body encoding                                             │
│    • Header injection (locale, version)                              │
│    • Response decoding to ResponseBody type                          │
│                                                                      │
│  You verify:                                                         │
│    • response.status (HTTPStatus)                                    │
│    • response.body (R.ResponseBody? - typed!)                        │
│    • response.error (R.ResponseError? - typed!)                      │
│                                                                      │
└─────────────────────────────────────────────────────────────────────┘
```

---

## STOP AND READ THIS

**Testing ServerRequests uses VaporTesting infrastructure. No manual URL construction. Ever.**

```
┌──────────────────────────────────────────────────────────────────────┐
│          SERVERREQUEST TESTING USES TestingApplicationTester          │
├──────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  1. Configure Vapor Application with routes                           │
│  2. Use app.testing().test(request, locale:) { response in }          │
│  3. Verify response.status, response.body, response.error             │
│                                                                       │
│  TestingServerRequestResponse<R> provides TYPED access to:            │
│    • status: HTTPStatus                                               │
│    • headers: HTTPHeaders                                             │
│    • body: R.ResponseBody?     ← Auto-decoded!                        │
│    • error: R.ResponseError?   ← Auto-decoded!                        │
│                                                                       │
└──────────────────────────────────────────────────────────────────────┘
```

### What You Must NEVER Do

```swift
// ❌ WRONG - manual URL construction
let url = URL(string: "http://localhost:8080/my_request?query=value")!
let response = try await URLSession.shared.data(from: url)

// ❌ WRONG - string path with method
try await app.test(.GET, "/my_request") { response in }

// ❌ WRONG - manual JSON encoding/decoding
let json = try JSONEncoder().encode(requestBody)
let decoded = try JSONDecoder().decode(ResponseBody.self, from: data)

// ❌ WRONG - constructing TestingHTTPRequest manually
let httpRequest = TestingHTTPRequest(method: .GET, url: "/path", headers: headers)
try await app.testing().performTest(request: httpRequest)
```

### What You Must ALWAYS Do

```swift
// ✅ RIGHT - Use TestingApplicationTester.test() with ServerRequest
let request = MyShowRequest(query: .init(userId: userId))
try await app.testing().test(request, locale: en) { response in
    #expect(response.status == .ok)
    #expect(response.body?.viewModel.name == "Expected Name")
}

// ✅ RIGHT - Test multiple locales
for locale in [en, es] {
    try await app.testing().test(request, locale: locale) { response in
        #expect(response.status == .ok)
        // Localized values are automatically handled
    }
}

// ✅ RIGHT - Test error responses
let badRequest = MyShowRequest(query: .init(userId: invalidId))
try await app.testing().test(badRequest, locale: en) { response in
    #expect(response.status == .notFound)
    #expect(response.error != nil)
}
```

**The path is derived from the ServerRequest type. HTTP method comes from the action. Headers are automatic. You NEVER write URL strings or decode JSON manually.**

---

## When to Use This Skill

- Testing any ServerRequest implementation
- Verifying server responses for CRUD operations
- Testing error handling and edge cases
- Multi-locale response verification
- Integration testing between client request types and server controllers

**If you're about to write `URLSession`, `app.test(.GET, "/path")`, or manual JSON decoding, STOP and use this skill instead.**

## What This Skill Generates

| File | Location | Purpose |
|------|----------|---------|
| `{Feature}RequestTests.swift` | `Tests/{Target}Tests/Requests/` | Test suite for ServerRequest |
| Test YAML (if needed) | `Tests/{Target}Tests/TestYAML/` | Localization for test ViewModels |

## Project Structure Configuration

| Placeholder | Description | Example |
|-------------|-------------|---------|
| `{Feature}` | Feature or entity name (PascalCase) | `Idea`, `User`, `Dashboard` |
| `{Target}` | Server test target | `WebServerTests`, `AppTests` |
| `{ViewModelsTarget}` | Shared ViewModels SPM target | `ViewModels` |
| `{WebServerTarget}` | Server-side target | `WebServer`, `AppServer` |
| `{ResourceDir}` | YAML resource directory | `TestYAML`, `Resources` |

---

## Key Types

### TestingServerRequestResponse<R>

Wraps HTTP response with typed access:

| Property | Type | Description |
|----------|------|-------------|
| `status` | `HTTPStatus` | HTTP status code (.ok, .notFound, etc.) |
| `headers` | `HTTPHeaders` | Response headers |
| `body` | `R.ResponseBody?` | **Typed** response body (auto-decoded) |
| `error` | `R.ResponseError?` | **Typed** error (auto-decoded) |

### TestingApplicationTester Extension

```swift
func test<R: ServerRequest>(
    _ request: R,
    locale: Locale = en,
    headers: HTTPHeaders = [:],
    afterResponse: (TestingServerRequestResponse<R>) async throws -> Void
) async throws -> any TestingApplicationTester
```

### Convenience Locales

Available on `TestingApplicationTester`:
- `en` - English
- `enUS` - English (US)
- `enGB` - English (UK)
- `es` - Spanish

---

## Test Structure

### Basic Test Suite

```swift
import FOSFoundation
@testable import FOSMVVM
import FOSTesting
import FOSTestingVapor
import Foundation
import Testing
import Vapor
import VaporTesting

@Suite("MyFeature Request Tests")
struct MyFeatureRequestTests {
    @Test func showRequest_success() async throws {
        try await withTestApp { app in
            let request = MyShowRequest(query: .init(id: validId))

            try await app.testing().test(request, locale: en) { response in
                #expect(response.status == .ok)
                #expect(response.body?.viewModel != nil)
            }
        }
    }

    @Test func showRequest_notFound() async throws {
        try await withTestApp { app in
            let request = MyShowRequest(query: .init(id: invalidId))

            try await app.testing().test(request, locale: en) { response in
                #expect(response.status == .notFound)
            }
        }
    }
}

private func withTestApp(_ test: (Application) async throws -> Void) async throws {
    try await withApp { app in
        // Configure routes
        try app.routes.register(collection: MyController())
        try await test(app)
    }
}
```

### Testing Different Request Types

| Request Type | HTTP Method | What to Test |
|--------------|-------------|--------------|
| `ShowRequest` | GET | Query params, response body, localization |
| `ViewModelRequest` | GET | ViewModel population, all localized fields |
| `CreateRequest` | POST | RequestBody validation, created entity, ID response |
| `UpdateRequest` | PATCH | RequestBody validation, updated entity, response |
| `DeleteRequest` | DELETE | Entity removal, status code |

---

## How to Use This Skill

**Invocation:**
/fosmvvm-serverrequest-test-generator

**Prerequisites:**
- ServerRequest type understood from conversation context
- Test scenarios identified (success paths, error paths, validation)
- Controller implementation exists or is being created
- VaporTesting infrastructure understood

**Workflow integration:**
This skill is used when testing ServerRequest implementations. The skill references conversation context automatically—no file paths or Q&A needed. Typically follows fosmvvm-serverrequest-generator.

## Pattern Implementation

This skill references conversation context to determine test structure:

### Request Analysis

From conversation context, the skill identifies:
- **ServerRequest type** (from prior discussion or server implementation)
- **Request protocol** (ShowRequest, CreateRequest, UpdateRequest, etc.)
- **ResponseBody type** (ViewModel or simple structure)
- **ResponseError type** (custom errors or EmptyError)

### Test Scenario Planning

Based on operation semantics:
- **Success paths** (valid input, expected output)
- **Error paths** (not found, validation failure, business logic errors)
- **Localization** (if ResponseBody has localized fields)
- **Multi-locale** (testing across supported locales)

### Infrastructure Detection

From project state:
- **Existing test patterns** (similar test files in codebase)
- **Localization setup** (YAML fixtures needed)
- **Database requirements** (seed data for tests)

### Test File Generation

1. Test suite conforming to VaporTesting patterns
2. One @Test function per scenario
3. withTestApp helper for application setup
4. Route registration
5. Request invocations using app.testing().test()

### Context Sources

Skill references information from:
- **Prior conversation**: Test requirements, scenarios discussed
- **ServerRequest**: If Claude has read ServerRequest code into context
- **Controller**: From server implementation
- **Existing tests**: From codebase analysis of similar test files

---

## Common Scenarios

### Testing ViewModelRequest with Localization

```swift
@Test func viewModelRequest_multiLocale() async throws {
    try await withTestApp { app in
        let request = DashboardViewModelRequest()

        // Test English
        try await app.testing().test(request, locale: en) { response in
            #expect(response.status == .ok)
            let vm = try #require(response.body)
            #expect(try vm.pageTitle.localizedString == "Dashboard")
        }

        // Test Spanish
        try await app.testing().test(request, locale: es) { response in
            #expect(response.status == .ok)
            let vm = try #require(response.body)
            #expect(try vm.pageTitle.localizedString == "Tablero")
        }
    }
}
```

### Testing CreateRequest with Validation

```swift
@Test func createRequest_validInput() async throws {
    try await withTestApp { app in
        let request = CreateIdeaRequest(requestBody: .init(
            content: "Valid idea content"
        ))

        try await app.testing().test(request, locale: en) { response in
            #expect(response.status == .ok)
            #expect(response.body?.id != nil)
        }
    }
}

@Test func createRequest_invalidInput() async throws {
    try await withTestApp { app in
        let request = CreateIdeaRequest(requestBody: .init(
            content: ""  // Empty content should fail validation
        ))

        try await app.testing().test(request, locale: en) { response in
            #expect(response.status == .badRequest)
            #expect(response.error != nil)
        }
    }
}
```

### Testing UpdateRequest

```swift
@Test func updateRequest_success() async throws {
    try await withTestApp { app in
        // First create an entity
        let createRequest = CreateIdeaRequest(requestBody: .init(content: "Original"))
        var createdId: ModelIdType?
        try await app.testing().test(createRequest, locale: en) { response in
            createdId = response.body?.id
        }

        // Then update it
        let updateRequest = UpdateIdeaRequest(requestBody: .init(
            ideaId: try #require(createdId),
            content: "Updated content"
        ))

        try await app.testing().test(updateRequest, locale: en) { response in
            #expect(response.status == .ok)
            #expect(response.body?.viewModel.content == "Updated content")
        }
    }
}
```

### Testing DeleteRequest

```swift
@Test func deleteRequest_success() async throws {
    try await withTestApp { app in
        // Create, then delete
        let deleteRequest = DeleteIdeaRequest(requestBody: .init(ideaId: existingId))

        try await app.testing().test(deleteRequest, locale: en) { response in
            #expect(response.status == .ok)
        }

        // Verify deleted (should return not found)
        let showRequest = ShowIdeaRequest(query: .init(ideaId: existingId))
        try await app.testing().test(showRequest, locale: en) { response in
            #expect(response.status == .notFound)
        }
    }
}
```

### Testing ShowRequest with Query Parameters

```swift
@Test func showRequest_withQuery() async throws {
    try await withTestApp { app in
        let request = UserShowRequest(query: .init(
            userId: userId,
            includeDetails: true
        ))

        try await app.testing().test(request, locale: en) { response in
            #expect(response.status == .ok)
            #expect(response.body?.user.details != nil)
        }
    }
}
```

---

## Testing ServerRequestError Localizations

### Why Error Localization Testing is Different

Unlike ViewModels, `ServerRequestError` types:
- Are often **enums**, not structs
- Do **not** conform to `Stubbable` or `RetrievablePropertyNames`
- Cannot use `expectTranslations(ErrorType.self)` like ViewModels

This means you must **manually test each error case** individually.

### The Pattern

Use `LocalizableTestCase.expectTranslations(_ localizable:)` on each error's `Localizable` property:

```swift
@Suite("MyError Localization Tests")
struct MyErrorLocalizationTests: LocalizableTestCase {
    let locStore: LocalizationStore

    init() throws {
        self.locStore = try Self.loadLocalizationStore(
            bundle: Bundle.module,
            resourceDirectoryName: "TestYAML"
        )
    }

    @Test func errorMessages_simpleErrors() throws {
        // Test each error case individually
        let serverFailed = MyError(code: .serverFailed)
        try expectTranslations(serverFailed.message)

        let appFailed = MyError(code: .applicationFailed)
        try expectTranslations(appFailed.message)
    }

    @Test func errorMessages_withSubstitutions() throws {
        // For errors with associated values, test with representative values
        let quotaError = QuotaError(code: .quotaExceeded(requested: 100, maximum: 50))
        try expectTranslations(quotaError.message)
    }
}
```

### Testing Error Messages in Integration Tests

When testing the full request/response cycle, verify error messages resolve:

```swift
@Test func createRequest_validationError_hasLocalizedMessage() async throws {
    try await withTestApp { app in
        let request = CreateIdeaRequest(requestBody: .init(content: ""))

        try await app.testing().test(request, locale: en) { response in
            #expect(response.status == .badRequest)
            let error = try #require(response.error)

            // Verify the message resolved (not empty or pending)
            #expect(!error.message.isEmpty)

            // Optionally verify specific text for English locale
            #expect(try error.message.localizedString.contains("required"))
        }
    }
}
```

### Why Not Stubbable?

`Stubbable` works well for ViewModels because:
- ViewModels are structs with many properties
- A single `stub()` provides a complete test instance

`ServerRequestError` types are often enums where:
- Each case may have different associated values
- Each case may have a different localized message
- A single `stub()` can't cover all cases

**You must enumerate and test each error case explicitly.**

### Checklist for Error Localization Tests

- [ ] Test each enum case for simple errors
- [ ] Test representative associated values for parameterized errors
- [ ] Verify messages resolve (not empty) for all configured locales
- [ ] Verify substitution placeholders are replaced in `LocalizableSubstitutions`

---

## Troubleshooting

### "Route not found" Error

**Cause:** Controller not registered in test app.

**Fix:** Register the controller before testing:
```swift
try app.routes.register(collection: MyController())
```

### Response body is nil but status is .ok

**Cause:** JSON decoding failed silently.

**Fix:** Check that `ResponseBody` type matches server response exactly. Use `response.headers` to verify Content-Type.

### Localization not applied

**Cause:** Locale not passed to encoder.

**Fix:** The `test(_:locale:)` method handles this automatically. Ensure you're passing the locale parameter.

### "Missing Translation" in Response

**Cause:** YAML localization not loaded.

**Fix:** Initialize localization store in test app setup:
```swift
try app.initYamlLocalization(
    bundle: Bundle.module,
    resourceDirectoryName: "TestYAML"
)
```

---

## Naming Conventions

| Concept | Convention | Example |
|---------|------------|---------|
| Test suite | `{Feature}RequestTests` | `IdeaRequestTests` |
| Test file | `{Feature}RequestTests.swift` | `IdeaRequestTests.swift` |
| Test method (success) | `{action}Request_success` | `showRequest_success` |
| Test method (error) | `{action}Request_{errorCase}` | `showRequest_notFound` |
| Test method (validation) | `{action}Request_{validationCase}` | `createRequest_emptyContent` |
| Test helper | `withTestApp` | `withTestApp { app in }` |
| Locale constant | `en`, `es`, `enUS`, `enGB` | `locale: en` |

---

---

## File Templates

See [reference.md](reference.md) for complete file templates.

---

## See Also

- [FOSMVVMArchitecture.md](../../docs/FOSMVVMArchitecture.md) - Full architecture
- [fosmvvm-serverrequest-generator](../fosmvvm-serverrequest-generator/SKILL.md) - Creating ServerRequest types
- [fosmvvm-viewmodel-test-generator](../fosmvvm-viewmodel-test-generator/SKILL.md) - Testing ViewModels (localization only)
- [reference.md](reference.md) - Complete file templates

---

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.1 | 2025-01-20 | Add ServerRequestError localization testing guidance |
| 1.2 | 2026-01-24 | Update to context-aware approach (remove file-parsing/Q&A). Skill references conversation context instead of asking questions or accepting file paths. |
| 1.0 | 2025-01-05 | Initial skill |

---

## 中文说明

# FOSMVVM ServerRequest 测试生成器

使用 VaporTesting 基础设施为 ServerRequest 类型生成测试文件。

## 概念基础

> 完整架构背景请参见 [FOSMVVMArchitecture.md](../../docs/FOSMVVMArchitecture.md) | [OpenClaw 参考]({baseDir}/references/FOSMVVMArchitecture.md)

ServerRequest 测试使用 **VaporTesting** 基础设施，将类型化的请求通过完整的服务器栈发送：

```
┌─────────────────────────────────────────────────────────────────────┐
│                    ServerRequest Test Flow                           │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  Test Code:                                                          │
│    let request = MyRequest(query: .init(...))                        │
│    app.testing().test(request, locale: en) { response in }           │
│                                                                      │
│  Infrastructure handles:                                             │
│    • Path derivation from type name (MyRequest → /my)                │
│    • HTTP method from action (ShowRequest → GET)                     │
│    • Query/body encoding                                             │
│    • Header injection (locale, version)                              │
│    • Response decoding to ResponseBody type                          │
│                                                                      │
│  You verify:                                                         │
│    • response.status (HTTPStatus)                                    │
│    • response.body (R.ResponseBody? - typed!)                        │
│    • response.error (R.ResponseError? - typed!)                      │
│                                                                      │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 停下来阅读

**测试 ServerRequest 使用 VaporTesting 基础设施。绝不手动构造 URL。永远不要。**

```
┌──────────────────────────────────────────────────────────────────────┐
│          SERVERREQUEST TESTING USES TestingApplicationTester          │
├──────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  1. Configure Vapor Application with routes                           │
│  2. Use app.testing().test(request, locale:) { response in }          │
│  3. Verify response.status, response.body, response.error             │
│                                                                       │
│  TestingServerRequestResponse<R> provides TYPED access to:            │
│    • status: HTTPStatus                                               │
│    • headers: HTTPHeaders                                             │
│    • body: R.ResponseBody?     ← Auto-decoded!                        │
│    • error: R.ResponseError?   ← Auto-decoded!                        │
│                                                                       │
└──────────────────────────────────────────────────────────────────────┘
```

### 你绝不能做的事

```swift
// ❌ WRONG - manual URL construction
let url = URL(string: "http://localhost:8080/my_request?query=value")!
let response = try await URLSession.shared.data(from: url)

// ❌ WRONG - string path with method
try await app.test(.GET, "/my_request") { response in }

// ❌ WRONG - manual JSON encoding/decoding
let json = try JSONEncoder().encode(requestBody)
let decoded = try JSONDecoder().decode(ResponseBody.self, from: data)

// ❌ WRONG - constructing TestingHTTPRequest manually
let httpRequest = TestingHTTPRequest(method: .GET, url: "/path", headers: headers)
try await app.testing().performTest(request: httpRequest)
```

### 你必须始终做的事

```swift
// ✅ RIGHT - Use TestingApplicationTester.test() with ServerRequest
let request = MyShowRequest(query: .init(userId: userId))
try await app.testing().test(request, locale: en) { response in
    #expect(response.status == .ok)
    #expect(response.body?.viewModel.name == "Expected Name")
}

// ✅ RIGHT - Test multiple locales
for locale in [en, es] {
    try await app.testing().test(request, locale: locale) { response in
        #expect(response.status == .ok)
        // Localized values are automatically handled
    }
}

// ✅ RIGHT - Test error responses
let badRequest = MyShowRequest(query: .init(userId: invalidId))
try await app.testing().test(badRequest, locale: en) { response in
    #expect(response.status == .notFound)
    #expect(response.error != nil)
}
```

**路径从 ServerRequest 类型派生。HTTP 方法来自 action。请求头自动处理。你绝不手动编写 URL 字符串或解码 JSON。**

---

## 何时使用此 Skill

- 测试任意 ServerRequest 实现
- 验证 CRUD 操作的服务器响应
- 测试错误处理和边界情况
- 多语言响应验证
- 客户端请求类型与服务器控制器之间的集成测试

**如果你准备编写 `URLSession`、`app.test(.GET, "/path")` 或手动 JSON 解码，请停下来，改用此 skill。**

## 此 Skill 生成什么

| 文件 | 位置 | 用途 |
|------|------|------|
| `{Feature}RequestTests.swift` | `Tests/{Target}Tests/Requests/` | ServerRequest 的测试套件 |
| 测试 YAML（如需要） | `Tests/{Target}Tests/TestYAML/` | 测试 ViewModel 的本地化 |

## 项目结构配置

| 占位符 | 说明 | 示例 |
|--------|------|------|
| `{Feature}` | 功能或实体名称（PascalCase） | `Idea`、`User`、`Dashboard` |
| `{Target}` | 服务器测试目标 | `WebServerTests`、`AppTests` |
| `{ViewModelsTarget}` | 共享 ViewModels SPM 目标 | `ViewModels` |
| `{WebServerTarget}` | 服务器端目标 | `WebServer`、`AppServer` |
| `{ResourceDir}` | YAML 资源目录 | `TestYAML`、`Resources` |

---

## 关键类型

### TestingServerRequestResponse<R>

包装 HTTP 响应并提供类型化访问：

| 属性 | 类型 | 说明 |
|------|------|------|
| `status` | `HTTPStatus` | HTTP 状态码（.ok、.notFound 等） |
| `headers` | `HTTPHeaders` | 响应头 |
| `body` | `R.ResponseBody?` | **类型化**响应体（自动解码） |
| `error` | `R.ResponseError?` | **类型化**错误（自动解码） |

### TestingApplicationTester 扩展

```swift
func test<R: ServerRequest>(
    _ request: R,
    locale: Locale = en,
    headers: HTTPHeaders = [:],
    afterResponse: (TestingServerRequestResponse<R>) async throws -> Void
) async throws -> any TestingApplicationTester
```

### 便捷 Locale

可在 `TestingApplicationTester` 上使用：
- `en` - 英语
- `enUS` - 英语（美国）
- `enGB` - 英语（英国）
- `es` - 西班牙语

---

## 测试结构

### 基本测试套件

```swift
import FOSFoundation
@testable import FOSMVVM
import FOSTesting
import FOSTestingVapor
import Foundation
import Testing
import Vapor
import VaporTesting

@Suite("MyFeature Request Tests")
struct MyFeatureRequestTests {
    @Test func showRequest_success() async throws {
        try await withTestApp { app in
            let request = MyShowRequest(query: .init(id: validId))

            try await app.testing().test(request, locale: en) { response in
                #expect(response.status == .ok)
                #expect(response.body?.viewModel != nil)
            }
        }
    }

    @Test func showRequest_notFound() async throws {
        try await withTestApp { app in
            let request = MyShowRequest(query: .init(id: invalidId))

            try await app.testing().test(request, locale: en) { response in
                #expect(response.status == .notFound)
            }
        }
    }
}

private func withTestApp(_ test: (Application) async throws -> Void) async throws {
    try await withApp { app in
        // Configure routes
        try app.routes.register(collection: MyController())
        try await test(app)
    }
}
```

### 测试不同的请求类型

| 请求类型 | HTTP 方法 | 测试内容 |
|----------|-----------|----------|
| `ShowRequest` | GET | 查询参数、响应体、本地化 |
| `ViewModelRequest` | GET | ViewModel 填充、所有本地化字段 |
| `CreateRequest` | POST | RequestBody 校验、创建的实体、ID 响应 |
| `UpdateRequest` | PATCH | RequestBody 校验、更新的实体、响应 |
| `DeleteRequest` | DELETE | 实体移除、状态码 |

---

## 如何使用此 Skill

**调用方式：**
/fosmvvm-serverrequest-test-generator

**前置条件：**
- 已从对话上下文中理解 ServerRequest 类型
- 已确定测试场景（成功路径、错误路径、校验）
- 控制器实现已存在或正在创建
- 已理解 VaporTesting 基础设施

**工作流集成：**
此 skill 用于测试 ServerRequest 实现。该 skill 自动引用对话上下文——无需文件路径或问答。通常紧随 fosmvvm-serverrequest-generator 之后使用。

## 模式实现

此 skill 引用对话上下文以确定测试结构：

### 请求分析

从对话上下文中，该 skill 识别：
- **ServerRequest 类型**（来自先前的讨论或服务器实现）
- **请求协议**（ShowRequest、CreateRequest、UpdateRequest 等）
- **ResponseBody 类型**（ViewModel 或简单结构）
- **ResponseError 类型**（自定义错误或 EmptyError）

### 测试场景规划

基于操作语义：
- **成功路径**（有效输入、预期输出）
- **错误路径**（未找到、校验失败、业务逻辑错误）
- **本地化**（如果 ResponseBody 含有本地化字段）
- **多语言**（跨支持的 locale 进行测试）

### 基础设施检测

从项目状态：
- **现有测试模式**（代码库中类似的测试文件）
- **本地化设置**（所需的 YAML fixture）
- **数据库要求**（测试的种子数据）

### 测试文件生成

1. 符合 VaporTesting 模式的测试套件
2. 每个场景一个 @Test 函数
3. 用于应用设置的 withTestApp 辅助函数
4. 路由注册
5. 使用 app.testing().test() 进行请求调用

### 上下文来源

Skill 引用来自以下来源的信息：
- **先前对话**：讨论过的测试需求、场景
- **ServerRequest**：如果 Claude 已将 ServerRequest 代码读入上下文
- **控制器**：来自服务器实现
- **现有测试**：来自对代码库中类似测试文件的分析

---

## 常见场景

### 测试带本地化的 ViewModelRequest

```swift
@Test func viewModelRequest_multiLocale() async throws {
    try await withTestApp { app in
        let request = DashboardViewModelRequest()

        // Test English
        try await app.testing().test(request, locale: en) { response in
            #expect(response.status == .ok)
            let vm = try #require(response.body)
            #expect(try vm.pageTitle.localizedString == "Dashboard")
        }

        // Test Spanish
        try await app.testing().test(request, locale: es) { response in
            #expect(response.status == .ok)
            let vm = try #require(response.body)
            #expect(try vm.pageTitle.localizedString == "Tablero")
        }
    }
}
```

### 测试带校验的 CreateRequest

```swift
@Test func createRequest_validInput() async throws {
    try await withTestApp { app in
        let request = CreateIdeaRequest(requestBody: .init(
            content: "Valid idea content"
        ))

        try await app.testing().test(request, locale: en) { response in
            #expect(response.status == .ok)
            #expect(response.body?.id != nil)
        }
    }
}

@Test func createRequest_invalidInput() async throws {
    try await withTestApp { app in
        let request = CreateIdeaRequest(requestBody: .init(
            content: ""  // Empty content should fail validation
        ))

        try await app.testing().test(request, locale: en) { response in
            #expect(response.status == .badRequest)
            #expect(response.error != nil)
        }
    }
}
```

### 测试 UpdateRequest

```swift
@Test func updateRequest_success() async throws {
    try await withTestApp { app in
        // First create an entity
        let createRequest = CreateIdeaRequest(requestBody: .init(content: "Original"))
        var createdId: ModelIdType?
        try await app.testing().test(createRequest, locale: en) { response in
            createdId = response.body?.id
        }

        // Then update it
        let updateRequest = UpdateIdeaRequest(requestBody: .init(
            ideaId: try #require(createdId),
            content: "Updated content"
        ))

        try await app.testing().test(updateRequest, locale: en) { response in
            #expect(response.status == .ok)
            #expect(response.body?.viewModel.content == "Updated content")
        }
    }
}
```

### 测试 DeleteRequest

```swift
@Test func deleteRequest_success() async throws {
    try await withTestApp { app in
        // Create, then delete
        let deleteRequest = DeleteIdeaRequest(requestBody: .init(ideaId: existingId))

        try await app.testing().test(deleteRequest, locale: en) { response in
            #expect(response.status == .ok)
        }

        // Verify deleted (should return not found)
        let showRequest = ShowIdeaRequest(query: .init(ideaId: existingId))
        try await app.testing().test(showRequest, locale: en) { response in
            #expect(response.status == .notFound)
        }
    }
}
```

### 测试带查询参数的 ShowRequest

```swift
@Test func showRequest_withQuery() async throws {
    try await withTestApp { app in
        let request = UserShowRequest(query: .init(
            userId: userId,
            includeDetails: true
        ))

        try await app.testing().test(request, locale: en) { response in
            #expect(response.status == .ok)
            #expect(response.body?.user.details != nil)
        }
    }
}
```

---

## 测试 ServerRequestError 本地化

### 为什么错误本地化测试不同

与 ViewModel 不同，`ServerRequestError` 类型：
- 通常是**枚举**，而非结构体
- **不**遵循 `Stubbable` 或 `RetrievablePropertyNames`
- 无法像 ViewModel 那样使用 `expectTranslations(ErrorType.self)`

这意味着你必须**单独手动测试每个错误 case**。

### 模式

对每个错误的 `Localizable` 属性使用 `LocalizableTestCase.expectTranslations(_ localizable:)`：

```swift
@Suite("MyError Localization Tests")
struct MyErrorLocalizationTests: LocalizableTestCase {
    let locStore: LocalizationStore

    init() throws {
        self.locStore = try Self.loadLocalizationStore(
            bundle: Bundle.module,
            resourceDirectoryName: "TestYAML"
        )
    }

    @Test func errorMessages_simpleErrors() throws {
        // Test each error case individually
        let serverFailed = MyError(code: .serverFailed)
        try expectTranslations(serverFailed.message)

        let appFailed = MyError(code: .applicationFailed)
        try expectTranslations(appFailed.message)
    }

    @Test func errorMessages_withSubstitutions() throws {
        // For errors with associated values, test with representative values
        let quotaError = QuotaError(code: .quotaExceeded(requested: 100, maximum: 50))
        try expectTranslations(quotaError.message)
    }
}
```

### 在集成测试中测试错误消息

测试完整的请求/响应周期时，验证错误消息能够解析：

```swift
@Test func createRequest_validationError_hasLocalizedMessage() async throws {
    try await withTestApp { app in
        let request = CreateIdeaRequest(requestBody: .init(content: ""))

        try await app.testing().test(request, locale: en) { response in
            #expect(response.status == .badRequest)
            let error = try #require(response.error)

            // Verify the message resolved (not empty or pending)
            #expect(!error.message.isEmpty)

            // Optionally verify specific text for English locale
            #expect(try error.message.localizedString.contains("required"))
        }
    }
}
```

### 为什么不用 Stubbable？

`Stubbable` 对 ViewModel 效果很好，因为：
- ViewModel 是带有许多属性的结构体
- 单个 `stub()` 即可提供完整的测试实例

`ServerRequestError` 类型通常是枚举，其中：
- 每个 case 可能有不同的关联值
- 每个 case 可能有不同的本地化消息
- 单个 `stub()` 无法覆盖所有 case

**你必须显式枚举并测试每个错误 case。**

### 错误本地化测试清单

- [ ] 测试每个枚举 case 的简单错误
- [ ] 测试参数化错误的代表性关联值
- [ ] 验证所有已配置 locale 的消息能够解析（非空）
- [ ] 验证 `LocalizableSubstitutions` 中的替换占位符已被替换

---

## 故障排查

### “Route not found” 错误

**原因：** 控制器未在测试应用中注册。

**解决：** 在测试前注册控制器：
```swift
try app.routes.register(collection: MyController())
```

### 响应体为 nil 但状态为 .ok

**原因：** JSON 解码静默失败。

**解决：** 检查 `ResponseBody` 类型是否与服务器响应完全匹配。使用 `response.headers` 验证 Content-Type。

### 本地化未生效

**原因：** locale 未传递给编码器。

**解决：** `test(_:locale:)` 方法会自动处理此问题。确保你传递了 locale 参数。

### 响应中出现 “Missing Translation”

**原因：** YAML 本地化未加载。

**解决：** 在测试应用设置中初始化本地化存储：
```swift
try app.initYamlLocalization(
    bundle: Bundle.module,
    resourceDirectoryName: "TestYAML"
)
```

---

## 命名约定

| 概念 | 约定 | 示例 |
|------|------|------|
| 测试套件 | `{Feature}RequestTests` | `IdeaRequestTests` |
| 测试文件 | `{Feature}RequestTests.swift` | `IdeaRequestTests.swift` |
| 测试方法（成功） | `{action}Request_success` | `showRequest_success` |
| 测试方法（错误） | `{action}Request_{errorCase}` | `showRequest_notFound` |
| 测试方法（校验） | `{action}Request_{validationCase}` | `createRequest_emptyContent` |
| 测试辅助函数 | `withTestApp` | `withTestApp { app in }` |
| Locale 常量 | `en`、`es`、`enUS`、`enGB` | `locale: en` |

---

---

## 文件模板

完整的文件模板请参见 [reference.md](reference.md)。

---

## 另见

- [FOSMVVMArchitecture.md](../../docs/FOSMVVMArchitecture.md) - 完整架构
- [fosmvvm-serverrequest-generator](../fosmvvm-serverrequest-generator/SKILL.md) - 创建 ServerRequest 类型
- [fosmvvm-viewmodel-test-generator](../fosmvvm-viewmodel-test-generator/SKILL.md) - 测试 ViewModel（仅本地化）
- [reference.md](reference.md) - 完整的文件模板

---

## 版本历史

| 版本 | 日期 | 变更 |
|------|------|------|
| 1.1 | 2025-01-20 | 新增 ServerRequestError 本地化测试指南 |
| 1.2 | 2026-01-24 | 更新为上下文感知方式（移除文件解析/问答）。Skill 引用对话上下文，而非提问或接受文件路径。 |
| 1.0 | 2025-01-05 | 初始 skill |
