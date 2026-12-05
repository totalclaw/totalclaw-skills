---
name: zulk-url-shortener
description: 通过 MCP 进行实时分析和团队协作，实现高级 AI 优先 URL 缩短和管理。在缩短营销链接、跟踪 AI 交互或管理自定义域时使用。关键词：url、缩短器、分析、链接管理、mcp。
description_en: "Real-time analytics and team collaboration with MCP for advanced AI-first shortening and management. Use when shortening marketing links, tracking AI interactions, or managing custom domains. Keywords: url, shortener, analysis, link management, mcp."
description_ar: "التحليلات في الوقت الفعلي والتعاون الجماعي مع MCP للتقصير والإدارة المتقدمة التي تعتمد على الذكاء الاصطناعي أولاً. يُستخدم عند تقصير روابط التسويق أو تتبع تفاعلات الذكاء الاصطناعي أو إدارة النطاقات المخصصة. الكلمات الرئيسية: عنوان url، المختصر، التحليل، إدارة الروابط، mcp."
description_ms: "Analitik masa nyata dan kerjasama pasukan melalui MCP untuk pemendekan dan pengurusan URL AI-utama lanjutan. Gunakan semasa memendekkan pautan pemasaran, menjejak interaksi AI atau mengurus domain tersuai. Kata kunci: url, pemendek, analitik, pengurusan pautan, mcp."
description_vi: "Phân tích thời gian thực và cộng tác nhóm thông qua MCP để rút ngắn và quản lý URL ưu tiên AI nâng cao. Sử dụng khi rút ngắn liên kết tiếp thị, theo dõi tương tác AI hoặc quản lý tên miền tùy chỉnh. Từ khóa: url, trình rút ngắn, phân tích, quản lý liên kết, mcp."
license: MIT
compatibility: Requires an MCP-compatible client and internet access.
metadata:
  repository: https://github.com/Zu-lk/zulk-short-url-skill
  mcp_url: https://mcp.zu.lk/mcp
  mcp_sse_url: https://mcp.zu.lk/sse
  mcp_command: npx mcp-remote https://mcp.zu.lk/mcp
---

# Zulk URL Shortener Skill

This skill enables AI agents to manage short links, organizations, and analytics using the Zu.lk MCP (Model Context Protocol) server.

## Overview

Zu.lk is an AI-first premium URL shortener designed for blazing-fast performance and seamless AI integration. This skill connects your agent to the Zulk MCP server, allowing it to:

- Create shortened URLs (e.g., `zu.lk/abcd`)
- Manage existing links and campaigns
- Access real-time analytics
- Manage organizations and collaborate with team members

## Installation

To use this skill, add the Zulk MCP server configuration to your AI assistant's settings (e.g., `mcp.json` or equivalent).

### Configuration Options

Choose the transport method that best fits your environment:

#### 1. Streamable HTTP (Recommended)

Fastest and most reliable communication.

```json
{
  "mcpServers": {
    "zulk-url-shortener": { "url": "https://mcp.zu.lk/mcp" }
  }
}
```

#### 2. SSE (Server-Sent Events)

Real-time streaming specialized for certain clients.

```json
{
  "mcpServers": {
    "zulk-url-shortener": { "url": "https://mcp.zu.lk/sse" }
  }
}
```

#### 3. Stdio (via mcp-remote or mcporter)

Uses standard input/output via a remote bridge.

```json
{
  "mcpServers": {
    "zulk-url-shortener": {
      "command": "npx",
      "args": ["mcporter", "https://mcp.zu.lk/mcp"]
    }
  }
}
```

## Step-by-Step Instructions

1.  **Preparation**: Ensure you have a Zu.lk account or are ready to sign in via Google.
2.  **Configuration**: Add one of the JSON configurations above to your agent's MCP settings file.
3.  **Authentication**: When you first run a command like "shorten this link", the agent will present an OAuth URL. Follow the link to authenticate.
4.  **Verification**: Ask the agent "List my recently created links" to verify the connection is active.
5.  **Execution**: Use natural language to create links, e.g., "Create a short link for https://google.com with alias 'my-search'".

## When To Use This Skill

Use this skill when the user asks to:

- shorten a URL
- manage short links
- view or update an existing short link
- manage organizations
- invite or manage organization members
- retrieve link analytics
- list links belonging to an organization

## Available MCP Tools

The Zulk MCP server provides the following tools. Note that tool names use an underscore (`_`) instead of a dot:

### Organization Management

- `zulk_get_organizations()`: Returns all organizations that the authenticated user has access to.
- `zulk_create_organization(name: string)`: Creates a new organization with the authenticated user as owner.

### Organization Members

- `zulk_get_organization_members(orgId: string)`: Returns all members of a specific organization.
- `zulk_add_organization_member(orgId: string, email: string, role?: "MANAGER" | "ADMIN" | "OWNER")`: Adds a new member to an organization (requires ADMIN or OWNER role).
- `zulk_update_member_role(orgId: string, memberId: string, role: "MANAGER" | "ADMIN" | "OWNER")`: Updates the role of a specific member in an organization.
- `zulk_remove_organization_member(orgId: string, memberId: string)`: Removes a member from an organization (requires ADMIN or OWNER role).

### Link Management

- `zulk_get_organization_links(orgId: string)`: Returns all short links for a specific organization.
- `zulk_create_link(orgId: string, url: string, key?: string, length?: number, expiresAt?: string, password?: string, utmParams?: any)`: Creates a new short link for the given URL in the specified organization. _(Note: length is 5-10, expiresAt and password are Pro plan features)._
- `zulk_get_link(orgId: string, linkId: string)`: Returns details of a specific link by ID from the specified organization.
- `zulk_update_link(orgId: string, linkId: string, url: string, key: string, expiresAt?: string, password?: string)`: Updates an existing short link for the specified organization. _(Note: expiresAt and password are Pro plan features)._

### Analytics

- `zulk_get_organization_analytics(orgId: string, dateFrom?: string, dateTo?: string, interval?: string)`: Returns click analytics data for an organization's links. _(Defaults: dateFrom "-7d", dateTo "today", interval "day")_.

## Common Workflows

### Creating a Short Link

1. Determine which organization the link should belong to.
2. If the organization is not specified, call `zulk_get_organizations` to list available organizations.
3. Call `zulk_create_link` with the specific `orgId` and `url`.
4. Return the generated short link to the user.

### Listing Links in an Organization

1. Identify the organization.
2. Call `zulk_get_organization_links`.
3. Return the list of links in a readable format.

### Inviting a Member

1. Ensure the user has **ADMIN** or **OWNER** permissions.
2. Call `zulk_add_organization_member` with the organization ID and member details.
3. Confirm the member was successfully added.

### Viewing Analytics

1. Identify the organization.
2. Call `zulk_get_organization_analytics`.
3. Summarize click metrics for the user.

## Best Practices

- Always verify the organization before creating or modifying links.
- Prefer listing organizations if the user did not specify one.
- Provide clean responses when returning links or analytics.
- Clearly report permission errors when they occur.

## Usage Examples

### Creating a Link

**Input**: "Shorten https://github.com/Zu-lk/zulk-short-url-skill for my marketing team"
**Agent reasoning**:

1. Identify the organization belonging to the marketing team.
2. Call `zulk_create_link`.
3. Return the generated short link.
   **Output**: "Generated short link: https://zu.lk/z-skill"

### Checking Analytics

**Input**: "Show analytics for our links"
**Agent reasoning**:

1. Determine the organization.
2. Call `zulk_get_organization_analytics`.
3. Summarize the click data.
   **Output**: "Your links received 1,240 clicks yesterday. Here is the breakdown..."

## Edge Cases & Troubleshooting

- **Auth Failure**: If authentication fails, ensure you are using the correct Google account. You may need to restart the agent to re-trigger the OAuth flow.
- **Alias Taken**: If a custom alias is already in use, the agent should suggest an alternative or append a random string.
- **Rate Limits**: If you exceed your plan's link limit, the MCP server will return an error indicating the limit has been reached.
- **Link Expiration**: Ensure you check if the link has an expiration date if it suddenly stops working.

## References

- [Official Website](https://zu.lk)
- [MCP Documentation](https://zu.lk/-/mcp)

---

## 中文说明

# Zulk URL Shortener Skill

此技能使 AI 代理能够使用 Zu.lk MCP（Model Context Protocol）服务器管理短链接、组织和分析数据。

## 概述

Zu.lk 是一个以 AI 为先的高级 URL 缩短器，专为极速性能和无缝 AI 集成而设计。此技能将你的代理连接到 Zulk MCP 服务器，使其能够：

- 创建缩短的 URL（例如 `zu.lk/abcd`）
- 管理现有链接和营销活动
- 访问实时分析数据
- 管理组织并与团队成员协作

## 安装

要使用此技能，请将 Zulk MCP 服务器配置添加到你的 AI 助手的设置中（例如 `mcp.json` 或等效文件）。

### 配置选项

选择最适合你环境的传输方式：

#### 1. Streamable HTTP（推荐）

最快且最可靠的通信方式。

```json
{
  "mcpServers": {
    "zulk-url-shortener": { "url": "https://mcp.zu.lk/mcp" }
  }
}
```

#### 2. SSE（Server-Sent Events）

为某些客户端专门提供的实时流式传输。

```json
{
  "mcpServers": {
    "zulk-url-shortener": { "url": "https://mcp.zu.lk/sse" }
  }
}
```

#### 3. Stdio（通过 mcp-remote 或 mcporter）

通过远程桥接使用标准输入/输出。

```json
{
  "mcpServers": {
    "zulk-url-shortener": {
      "command": "npx",
      "args": ["mcporter", "https://mcp.zu.lk/mcp"]
    }
  }
}
```

## 分步说明

1.  **准备工作**：确保你拥有 Zu.lk 账户或已准备好通过 Google 登录。
2.  **配置**：将上述某个 JSON 配置添加到你代理的 MCP 设置文件中。
3.  **认证**：当你首次运行诸如 "shorten this link" 的命令时，代理会呈现一个 OAuth URL。按照链接完成认证。
4.  **验证**：让代理 "List my recently created links" 以验证连接是否处于活动状态。
5.  **执行**：使用自然语言创建链接，例如 "Create a short link for https://google.com with alias 'my-search'"。

## 何时使用此技能

当用户要求执行以下操作时使用此技能：

- 缩短一个 URL
- 管理短链接
- 查看或更新现有短链接
- 管理组织
- 邀请或管理组织成员
- 检索链接分析数据
- 列出属于某组织的链接

## 可用的 MCP 工具

Zulk MCP 服务器提供以下工具。请注意工具名称使用下划线（`_`）而非点号：

### 组织管理

- `zulk_get_organizations()`：返回已认证用户有权访问的所有组织。
- `zulk_create_organization(name: string)`：创建一个新组织，以已认证用户为所有者。

### 组织成员

- `zulk_get_organization_members(orgId: string)`：返回特定组织的所有成员。
- `zulk_add_organization_member(orgId: string, email: string, role?: "MANAGER" | "ADMIN" | "OWNER")`：向组织添加新成员（需要 ADMIN 或 OWNER 角色）。
- `zulk_update_member_role(orgId: string, memberId: string, role: "MANAGER" | "ADMIN" | "OWNER")`：更新组织中特定成员的角色。
- `zulk_remove_organization_member(orgId: string, memberId: string)`：从组织中移除成员（需要 ADMIN 或 OWNER 角色）。

### 链接管理

- `zulk_get_organization_links(orgId: string)`：返回特定组织的所有短链接。
- `zulk_create_link(orgId: string, url: string, key?: string, length?: number, expiresAt?: string, password?: string, utmParams?: any)`：在指定组织中为给定 URL 创建一个新短链接。_（注意：length 为 5-10，expiresAt 和 password 为 Pro 套餐功能。）_
- `zulk_get_link(orgId: string, linkId: string)`：从指定组织中按 ID 返回特定链接的详情。
- `zulk_update_link(orgId: string, linkId: string, url: string, key: string, expiresAt?: string, password?: string)`：更新指定组织的现有短链接。_（注意：expiresAt 和 password 为 Pro 套餐功能。）_

### 分析

- `zulk_get_organization_analytics(orgId: string, dateFrom?: string, dateTo?: string, interval?: string)`：返回某组织链接的点击分析数据。_（默认值：dateFrom "-7d"，dateTo "today"，interval "day"）_。

## 常见工作流

### 创建短链接

1. 确定链接应属于哪个组织。
2. 如果未指定组织，调用 `zulk_get_organizations` 列出可用组织。
3. 用具体的 `orgId` 和 `url` 调用 `zulk_create_link`。
4. 将生成的短链接返回给用户。

### 列出组织中的链接

1. 确定组织。
2. 调用 `zulk_get_organization_links`。
3. 以可读格式返回链接列表。

### 邀请成员

1. 确保用户拥有 **ADMIN** 或 **OWNER** 权限。
2. 用组织 ID 和成员详情调用 `zulk_add_organization_member`。
3. 确认成员已成功添加。

### 查看分析

1. 确定组织。
2. 调用 `zulk_get_organization_analytics`。
3. 为用户汇总点击指标。

## 最佳实践

- 在创建或修改链接前始终验证组织。
- 如果用户未指定组织，优先列出组织。
- 返回链接或分析数据时提供干净的响应。
- 发生权限错误时清晰地报告。

## 使用示例

### 创建链接

**输入**："Shorten https://github.com/Zu-lk/zulk-short-url-skill for my marketing team"
**代理推理**：

1. 确定属于营销团队的组织。
2. 调用 `zulk_create_link`。
3. 返回生成的短链接。
   **输出**："Generated short link: https://zu.lk/z-skill"

### 查看分析

**输入**："Show analytics for our links"
**代理推理**：

1. 确定组织。
2. 调用 `zulk_get_organization_analytics`。
3. 汇总点击数据。
   **输出**："Your links received 1,240 clicks yesterday. Here is the breakdown..."

## 边界情况与故障排查

- **认证失败**：如果认证失败，确保你使用的是正确的 Google 账户。你可能需要重启代理以重新触发 OAuth 流程。
- **别名被占用**：如果自定义别名已被使用，代理应建议替代方案或追加一个随机字符串。
- **速率限制**：如果你超出套餐的链接上限，MCP 服务器将返回一个错误，指示已达到上限。
- **链接过期**：如果链接突然失效，确保检查它是否设有过期日期。

## 参考

- [Official Website](https://zu.lk)
- [MCP Documentation](https://zu.lk/-/mcp)
