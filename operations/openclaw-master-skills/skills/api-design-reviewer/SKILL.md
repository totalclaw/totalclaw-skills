---
name: "api-design-reviewer"
description: "API 设计评审器"
description_en: "API design reviewer"
description_ar: "مراجع تصميم API"
description_ms: "Penyemak reka bentuk API"
description_vi: "Trình đánh giá thiết kế API"
---

# API Design Reviewer

**Tier:** POWERFUL  
**Category:** Engineering / Architecture  
**Maintainer:** Claude Skills Team  

## Overview

The API Design Reviewer skill provides comprehensive analysis and review of API designs, focusing on REST conventions, best practices, and industry standards. This skill helps engineering teams build consistent, maintainable, and well-designed APIs through automated linting, breaking change detection, and design scorecards.

## Core Capabilities

### 1. API Linting and Convention Analysis
- **Resource Naming Conventions**: Enforces kebab-case for resources, camelCase for fields
- **HTTP Method Usage**: Validates proper use of GET, POST, PUT, PATCH, DELETE
- **URL Structure**: Analyzes endpoint patterns for consistency and RESTful design
- **Status Code Compliance**: Ensures appropriate HTTP status codes are used
- **Error Response Formats**: Validates consistent error response structures
- **Documentation Coverage**: Checks for missing descriptions and documentation gaps

### 2. Breaking Change Detection
- **Endpoint Removal**: Detects removed or deprecated endpoints
- **Response Shape Changes**: Identifies modifications to response structures
- **Field Removal**: Tracks removed or renamed fields in API responses
- **Type Changes**: Catches field type modifications that could break clients
- **Required Field Additions**: Flags new required fields that could break existing integrations
- **Status Code Changes**: Detects changes to expected status codes

### 3. API Design Scoring and Assessment
- **Consistency Analysis** (30%): Evaluates naming conventions, response patterns, and structural consistency
- **Documentation Quality** (20%): Assesses completeness and clarity of API documentation
- **Security Implementation** (20%): Reviews authentication, authorization, and security headers
- **Usability Design** (15%): Analyzes ease of use, discoverability, and developer experience
- **Performance Patterns** (15%): Evaluates caching, pagination, and efficiency patterns

## REST Design Principles

### Resource Naming Conventions
```
✅ Good Examples:
- /api/v1/users
- /api/v1/user-profiles
- /api/v1/orders/123/line-items

❌ Bad Examples:
- /api/v1/getUsers
- /api/v1/user_profiles
- /api/v1/orders/123/lineItems
```

### HTTP Method Usage
- **GET**: Retrieve resources (safe, idempotent)
- **POST**: Create new resources (not idempotent)
- **PUT**: Replace entire resources (idempotent)
- **PATCH**: Partial resource updates (not necessarily idempotent)
- **DELETE**: Remove resources (idempotent)

### URL Structure Best Practices
```
Collection Resources: /api/v1/users
Individual Resources: /api/v1/users/123
Nested Resources: /api/v1/users/123/orders
Actions: /api/v1/users/123/activate (POST)
Filtering: /api/v1/users?status=active&role=admin
```

## Versioning Strategies

### 1. URL Versioning (Recommended)
```
/api/v1/users
/api/v2/users
```
**Pros**: Clear, explicit, easy to route  
**Cons**: URL proliferation, caching complexity

### 2. Header Versioning
```
GET /api/users
Accept: application/vnd.api+json;version=1
```
**Pros**: Clean URLs, content negotiation  
**Cons**: Less visible, harder to test manually

### 3. Media Type Versioning
```
GET /api/users
Accept: application/vnd.myapi.v1+json
```
**Pros**: RESTful, supports multiple representations  
**Cons**: Complex, harder to implement

### 4. Query Parameter Versioning
```
/api/users?version=1
```
**Pros**: Simple to implement  
**Cons**: Not RESTful, can be ignored

## Pagination Patterns

### Offset-Based Pagination
```json
{
  "data": [...],
  "pagination": {
    "offset": 20,
    "limit": 10,
    "total": 150,
    "hasMore": true
  }
}
```

### Cursor-Based Pagination
```json
{
  "data": [...],
  "pagination": {
    "nextCursor": "eyJpZCI6MTIzfQ==",
    "hasMore": true
  }
}
```

### Page-Based Pagination
```json
{
  "data": [...],
  "pagination": {
    "page": 3,
    "pageSize": 10,
    "totalPages": 15,
    "totalItems": 150
  }
}
```

## Error Response Formats

### Standard Error Structure
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "The request contains invalid parameters",
    "details": [
      {
        "field": "email",
        "code": "INVALID_FORMAT",
        "message": "Email address is not valid"
      }
    ],
    "requestId": "req-123456",
    "timestamp": "2024-02-16T13:00:00Z"
  }
}
```

### HTTP Status Code Usage
- **400 Bad Request**: Invalid request syntax or parameters
- **401 Unauthorized**: Authentication required
- **403 Forbidden**: Access denied (authenticated but not authorized)
- **404 Not Found**: Resource not found
- **409 Conflict**: Resource conflict (duplicate, version mismatch)
- **422 Unprocessable Entity**: Valid syntax but semantic errors
- **429 Too Many Requests**: Rate limit exceeded
- **500 Internal Server Error**: Unexpected server error

## Authentication and Authorization Patterns

### Bearer Token Authentication
```
Authorization: Bearer <token>
```

### API Key Authentication
```
X-API-Key: <api-key>
Authorization: Api-Key <api-key>
```

### OAuth 2.0 Flow
```
Authorization: Bearer <oauth-access-token>
```

### Role-Based Access Control (RBAC)
```json
{
  "user": {
    "id": "123",
    "roles": ["admin", "editor"],
    "permissions": ["read:users", "write:orders"]
  }
}
```

## Rate Limiting Implementation

### Headers
```
X-RateLimit-Limit: 1000
X-RateLimit-Remaining: 999
X-RateLimit-Reset: 1640995200
```

### Response on Limit Exceeded
```json
{
  "error": {
    "code": "RATE_LIMIT_EXCEEDED",
    "message": "Too many requests",
    "retryAfter": 3600
  }
}
```

## HATEOAS (Hypermedia as the Engine of Application State)

### Example Implementation
```json
{
  "id": "123",
  "name": "John Doe",
  "email": "john@example.com",
  "_links": {
    "self": { "href": "/api/v1/users/123" },
    "orders": { "href": "/api/v1/users/123/orders" },
    "profile": { "href": "/api/v1/users/123/profile" },
    "deactivate": { 
      "href": "/api/v1/users/123/deactivate",
      "method": "POST"
    }
  }
}
```

## Idempotency

### Idempotent Methods
- **GET**: Always safe and idempotent
- **PUT**: Should be idempotent (replace entire resource)
- **DELETE**: Should be idempotent (same result)
- **PATCH**: May or may not be idempotent

### Idempotency Keys
```
POST /api/v1/payments
Idempotency-Key: 123e4567-e89b-12d3-a456-426614174000
```

## Backward Compatibility Guidelines

### Safe Changes (Non-Breaking)
- Adding optional fields to requests
- Adding fields to responses
- Adding new endpoints
- Making required fields optional
- Adding new enum values (with graceful handling)

### Breaking Changes (Require Version Bump)
- Removing fields from responses
- Making optional fields required
- Changing field types
- Removing endpoints
- Changing URL structures
- Modifying error response formats

## OpenAPI/Swagger Validation

### Required Components
- **API Information**: Title, description, version
- **Server Information**: Base URLs and descriptions
- **Path Definitions**: All endpoints with methods
- **Parameter Definitions**: Query, path, header parameters
- **Request/Response Schemas**: Complete data models
- **Security Definitions**: Authentication schemes
- **Error Responses**: Standard error formats

### Best Practices
- Use consistent naming conventions
- Provide detailed descriptions for all components
- Include examples for complex objects
- Define reusable components and schemas
- Validate against OpenAPI specification

## Performance Considerations

### Caching Strategies
```
Cache-Control: public, max-age=3600
ETag: "123456789"
Last-Modified: Wed, 21 Oct 2015 07:28:00 GMT
```

### Efficient Data Transfer
- Use appropriate HTTP methods
- Implement field selection (`?fields=id,name,email`)
- Support compression (gzip)
- Implement efficient pagination
- Use ETags for conditional requests

### Resource Optimization
- Avoid N+1 queries
- Implement batch operations
- Use async processing for heavy operations
- Support partial updates (PATCH)

## Security Best Practices

### Input Validation
- Validate all input parameters
- Sanitize user data
- Use parameterized queries
- Implement request size limits

### Authentication Security
- Use HTTPS everywhere
- Implement secure token storage
- Support token expiration and refresh
- Use strong authentication mechanisms

### Authorization Controls
- Implement principle of least privilege
- Use resource-based permissions
- Support fine-grained access control
- Audit access patterns

## Tools and Scripts

### api_linter.py
Analyzes API specifications for compliance with REST conventions and best practices.

**Features:**
- OpenAPI/Swagger spec validation
- Naming convention checks
- HTTP method usage validation
- Error format consistency
- Documentation completeness analysis

### breaking_change_detector.py
Compares API specification versions to identify breaking changes.

**Features:**
- Endpoint comparison
- Schema change detection
- Field removal/modification tracking
- Migration guide generation
- Impact severity assessment

### api_scorecard.py
Provides comprehensive scoring of API design quality.

**Features:**
- Multi-dimensional scoring
- Detailed improvement recommendations
- Letter grade assessment (A-F)
- Benchmark comparisons
- Progress tracking

## Integration Examples

### CI/CD Integration
```yaml
- name: "api-linting"
  run: python scripts/api_linter.py openapi.json

- name: "breaking-change-detection"
  run: python scripts/breaking_change_detector.py openapi-v1.json openapi-v2.json

- name: "api-scorecard"
  run: python scripts/api_scorecard.py openapi.json
```

### Pre-commit Hooks
```bash
#!/bin/bash
python engineering/api-design-reviewer/scripts/api_linter.py api/openapi.json
if [ $? -ne 0 ]; then
  echo "API linting failed. Please fix the issues before committing."
  exit 1
fi
```

## Best Practices Summary

1. **Consistency First**: Maintain consistent naming, response formats, and patterns
2. **Documentation**: Provide comprehensive, up-to-date API documentation
3. **Versioning**: Plan for evolution with clear versioning strategies
4. **Error Handling**: Implement consistent, informative error responses
5. **Security**: Build security into every layer of the API
6. **Performance**: Design for scale and efficiency from the start
7. **Backward Compatibility**: Minimize breaking changes and provide migration paths
8. **Testing**: Implement comprehensive testing including contract testing
9. **Monitoring**: Add observability for API usage and performance
10. **Developer Experience**: Prioritize ease of use and clear documentation

## Common Anti-Patterns to Avoid

1. **Verb-based URLs**: Use nouns for resources, not actions
2. **Inconsistent Response Formats**: Maintain standard response structures
3. **Over-nesting**: Avoid deeply nested resource hierarchies
4. **Ignoring HTTP Status Codes**: Use appropriate status codes for different scenarios
5. **Poor Error Messages**: Provide actionable, specific error information
6. **Missing Pagination**: Always paginate list endpoints
7. **No Versioning Strategy**: Plan for API evolution from day one
8. **Exposing Internal Structure**: Design APIs for external consumption, not internal convenience
9. **Missing Rate Limiting**: Protect your API from abuse and overload
10. **Inadequate Testing**: Test all aspects including error cases and edge conditions

## Conclusion

The API Design Reviewer skill provides a comprehensive framework for building, reviewing, and maintaining high-quality REST APIs. By following these guidelines and using the provided tools, development teams can create APIs that are consistent, well-documented, secure, and maintainable.

Regular use of the linting, breaking change detection, and scoring tools ensures continuous improvement and helps maintain API quality throughout the development lifecycle.

---

## 中文说明

# API 设计评审器

**层级：** POWERFUL  
**类别：** 工程 / 架构  
**维护者：** Claude Skills Team  

## 概述

API 设计评审器技能提供对 API 设计的全面分析与评审，重点关注 REST 约定、最佳实践和行业标准。该技能通过自动化代码检查、破坏性变更检测和设计评分卡，帮助工程团队构建一致、可维护、设计良好的 API。

## 核心能力

### 1. API 检查与约定分析
- **资源命名约定**：强制资源使用 kebab-case，字段使用 camelCase
- **HTTP 方法使用**：验证 GET、POST、PUT、PATCH、DELETE 的正确使用
- **URL 结构**：分析端点模式的一致性和 RESTful 设计
- **状态码合规性**：确保使用恰当的 HTTP 状态码
- **错误响应格式**：验证错误响应结构的一致性
- **文档覆盖率**：检查缺失的描述和文档缺口

### 2. 破坏性变更检测
- **端点移除**：检测被移除或弃用的端点
- **响应结构变化**：识别对响应结构的修改
- **字段移除**：跟踪 API 响应中被移除或重命名的字段
- **类型变更**：捕获可能破坏客户端的字段类型修改
- **新增必填字段**：标记可能破坏现有集成的新增必填字段
- **状态码变更**：检测预期状态码的变化

### 3. API 设计评分与评估
- **一致性分析**（30%）：评估命名约定、响应模式和结构一致性
- **文档质量**（20%）：评估 API 文档的完整性和清晰度
- **安全实现**（20%）：评审认证、授权和安全头
- **可用性设计**（15%）：分析易用性、可发现性和开发者体验
- **性能模式**（15%）：评估缓存、分页和效率模式

## REST 设计原则

### 资源命名约定
```
✅ Good Examples:
- /api/v1/users
- /api/v1/user-profiles
- /api/v1/orders/123/line-items

❌ Bad Examples:
- /api/v1/getUsers
- /api/v1/user_profiles
- /api/v1/orders/123/lineItems
```

### HTTP 方法使用
- **GET**：检索资源（安全、幂等）
- **POST**：创建新资源（非幂等）
- **PUT**：替换整个资源（幂等）
- **PATCH**：部分更新资源（不一定幂等）
- **DELETE**：移除资源（幂等）

### URL 结构最佳实践
```
Collection Resources: /api/v1/users
Individual Resources: /api/v1/users/123
Nested Resources: /api/v1/users/123/orders
Actions: /api/v1/users/123/activate (POST)
Filtering: /api/v1/users?status=active&role=admin
```

## 版本控制策略

### 1. URL 版本控制（推荐）
```
/api/v1/users
/api/v2/users
```
**优点**：清晰、明确、易于路由  
**缺点**：URL 泛滥，缓存复杂

### 2. 请求头版本控制
```
GET /api/users
Accept: application/vnd.api+json;version=1
```
**优点**：URL 简洁，支持内容协商  
**缺点**：不够直观，手动测试更困难

### 3. 媒体类型版本控制
```
GET /api/users
Accept: application/vnd.myapi.v1+json
```
**优点**：符合 RESTful，支持多种表示形式  
**缺点**：复杂，实现更困难

### 4. 查询参数版本控制
```
/api/users?version=1
```
**优点**：实现简单  
**缺点**：不符合 RESTful，可能被忽略

## 分页模式

### 基于偏移量的分页
```json
{
  "data": [...],
  "pagination": {
    "offset": 20,
    "limit": 10,
    "total": 150,
    "hasMore": true
  }
}
```

### 基于游标的分页
```json
{
  "data": [...],
  "pagination": {
    "nextCursor": "eyJpZCI6MTIzfQ==",
    "hasMore": true
  }
}
```

### 基于页码的分页
```json
{
  "data": [...],
  "pagination": {
    "page": 3,
    "pageSize": 10,
    "totalPages": 15,
    "totalItems": 150
  }
}
```

## 错误响应格式

### 标准错误结构
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "The request contains invalid parameters",
    "details": [
      {
        "field": "email",
        "code": "INVALID_FORMAT",
        "message": "Email address is not valid"
      }
    ],
    "requestId": "req-123456",
    "timestamp": "2024-02-16T13:00:00Z"
  }
}
```

### HTTP 状态码使用
- **400 Bad Request**：请求语法或参数无效
- **401 Unauthorized**：需要认证
- **403 Forbidden**：拒绝访问（已认证但未授权）
- **404 Not Found**：未找到资源
- **409 Conflict**：资源冲突（重复、版本不匹配）
- **422 Unprocessable Entity**：语法有效但存在语义错误
- **429 Too Many Requests**：超出速率限制
- **500 Internal Server Error**：意外的服务器错误

## 认证与授权模式

### Bearer 令牌认证
```
Authorization: Bearer <token>
```

### API 密钥认证
```
X-API-Key: <api-key>
Authorization: Api-Key <api-key>
```

### OAuth 2.0 流程
```
Authorization: Bearer <oauth-access-token>
```

### 基于角色的访问控制（RBAC）
```json
{
  "user": {
    "id": "123",
    "roles": ["admin", "editor"],
    "permissions": ["read:users", "write:orders"]
  }
}
```

## 速率限制实现

### 请求头
```
X-RateLimit-Limit: 1000
X-RateLimit-Remaining: 999
X-RateLimit-Reset: 1640995200
```

### 超出限制时的响应
```json
{
  "error": {
    "code": "RATE_LIMIT_EXCEEDED",
    "message": "Too many requests",
    "retryAfter": 3600
  }
}
```

## HATEOAS（超媒体作为应用状态引擎）

### 实现示例
```json
{
  "id": "123",
  "name": "John Doe",
  "email": "john@example.com",
  "_links": {
    "self": { "href": "/api/v1/users/123" },
    "orders": { "href": "/api/v1/users/123/orders" },
    "profile": { "href": "/api/v1/users/123/profile" },
    "deactivate": { 
      "href": "/api/v1/users/123/deactivate",
      "method": "POST"
    }
  }
}
```

## 幂等性

### 幂等方法
- **GET**：始终安全且幂等
- **PUT**：应当幂等（替换整个资源）
- **DELETE**：应当幂等（结果相同）
- **PATCH**：可能幂等也可能不幂等

### 幂等键
```
POST /api/v1/payments
Idempotency-Key: 123e4567-e89b-12d3-a456-426614174000
```

## 向后兼容性指南

### 安全变更（非破坏性）
- 向请求添加可选字段
- 向响应添加字段
- 添加新端点
- 将必填字段改为可选
- 添加新的枚举值（带优雅处理）

### 破坏性变更（需要提升版本）
- 从响应中移除字段
- 将可选字段改为必填
- 更改字段类型
- 移除端点
- 更改 URL 结构
- 修改错误响应格式

## OpenAPI/Swagger 验证

### 必需组件
- **API 信息**：标题、描述、版本
- **服务器信息**：基础 URL 和描述
- **路径定义**：包含方法的所有端点
- **参数定义**：查询、路径、请求头参数
- **请求/响应模式**：完整的数据模型
- **安全定义**：认证方案
- **错误响应**：标准错误格式

### 最佳实践
- 使用一致的命名约定
- 为所有组件提供详细描述
- 为复杂对象包含示例
- 定义可复用的组件和模式
- 对照 OpenAPI 规范进行验证

## 性能考量

### 缓存策略
```
Cache-Control: public, max-age=3600
ETag: "123456789"
Last-Modified: Wed, 21 Oct 2015 07:28:00 GMT
```

### 高效数据传输
- 使用恰当的 HTTP 方法
- 实现字段选择（`?fields=id,name,email`）
- 支持压缩（gzip）
- 实现高效分页
- 对条件请求使用 ETag

### 资源优化
- 避免 N+1 查询
- 实现批量操作
- 对繁重操作使用异步处理
- 支持部分更新（PATCH）

## 安全最佳实践

### 输入验证
- 验证所有输入参数
- 净化用户数据
- 使用参数化查询
- 实现请求大小限制

### 认证安全
- 全程使用 HTTPS
- 实现安全的令牌存储
- 支持令牌过期和刷新
- 使用强认证机制

### 授权控制
- 实施最小权限原则
- 使用基于资源的权限
- 支持细粒度访问控制
- 审计访问模式

## 工具与脚本

### api_linter.py
分析 API 规范是否符合 REST 约定和最佳实践。

**功能：**
- OpenAPI/Swagger 规范验证
- 命名约定检查
- HTTP 方法使用验证
- 错误格式一致性
- 文档完整性分析

### breaking_change_detector.py
比较 API 规范版本以识别破坏性变更。

**功能：**
- 端点比较
- 模式变更检测
- 字段移除/修改跟踪
- 迁移指南生成
- 影响严重性评估

### api_scorecard.py
提供对 API 设计质量的全面评分。

**功能：**
- 多维度评分
- 详细的改进建议
- 字母等级评估（A-F）
- 基准比较
- 进度跟踪

## 集成示例

### CI/CD 集成
```yaml
- name: "api-linting"
  run: python scripts/api_linter.py openapi.json

- name: "breaking-change-detection"
  run: python scripts/breaking_change_detector.py openapi-v1.json openapi-v2.json

- name: "api-scorecard"
  run: python scripts/api_scorecard.py openapi.json
```

### 预提交钩子
```bash
#!/bin/bash
python engineering/api-design-reviewer/scripts/api_linter.py api/openapi.json
if [ $? -ne 0 ]; then
  echo "API linting failed. Please fix the issues before committing."
  exit 1
fi
```

## 最佳实践总结

1. **一致性优先**：保持一致的命名、响应格式和模式
2. **文档**：提供全面、最新的 API 文档
3. **版本控制**：通过清晰的版本控制策略规划演进
4. **错误处理**：实现一致、信息丰富的错误响应
5. **安全**：在 API 的每一层都构建安全性
6. **性能**：从一开始就为规模和效率而设计
7. **向后兼容性**：尽量减少破坏性变更并提供迁移路径
8. **测试**：实施全面的测试，包括契约测试
9. **监控**：为 API 使用和性能添加可观测性
10. **开发者体验**：优先考虑易用性和清晰的文档

## 应避免的常见反模式

1. **基于动词的 URL**：资源使用名词，而非动作
2. **不一致的响应格式**：保持标准的响应结构
3. **过度嵌套**：避免层级过深的资源层次结构
4. **忽视 HTTP 状态码**：针对不同场景使用恰当的状态码
5. **糟糕的错误消息**：提供可操作、具体的错误信息
6. **缺少分页**：始终对列表端点进行分页
7. **无版本控制策略**：从第一天起就规划 API 演进
8. **暴露内部结构**：为外部使用而设计 API，而非内部便利
9. **缺少速率限制**：保护 API 免受滥用和过载
10. **测试不足**：测试所有方面，包括错误情况和边界条件

## 结论

API 设计评审器技能为构建、评审和维护高质量 REST API 提供了全面的框架。通过遵循这些指南并使用所提供的工具，开发团队可以创建一致、文档完善、安全且可维护的 API。

定期使用代码检查、破坏性变更检测和评分工具可确保持续改进，并有助于在整个开发生命周期中维护 API 质量。