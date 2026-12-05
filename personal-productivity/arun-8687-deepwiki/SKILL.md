---
name: deepwiki
description: 查询 DeepWiki MCP 服务器以获取 GitHub 存储库文档、wiki 结构和 AI 驱动的问题。
description_en: "Query the DeepWiki MCP server for GitHub repository documentation, wiki structure, and AI-driven questions."
description_ar: "استعلم عن خادم DeepWiki MCP للحصول على وثائق مستودع GitHub وبنية wiki والأسئلة المستندة إلى الذكاء الاصطناعي."
description_ms: "Kueri pelayan DeepWiki MCP untuk dokumentasi repositori GitHub, struktur wiki dan soalan dipacu AI."
description_vi: "Truy vấn máy chủ DeepWiki MCP để lấy tài liệu kho GitHub, cấu trúc wiki và câu hỏi do AI điều khiển."
homepage: https://docs.devin.ai/work-with-devin/deepwiki-mcp
---

# DeepWiki

Use this skill to access documentation for public GitHub repositories via the DeepWiki MCP server. You can search repository wikis, get structure, and ask complex questions grounded in the repository's documentation.

## Commands

### Ask Question
Ask any question about a GitHub repository and get an AI-powered, context-grounded response.
```bash
node ./scripts/deepwiki.js ask <owner/repo> "your question"
```

### Read Wiki Structure
Get a list of documentation topics for a GitHub repository.
```bash
node ./scripts/deepwiki.js structure <owner/repo>
```

### Read Wiki Contents
View documentation about a specific path in a GitHub repository's wiki.
```bash
node ./scripts/deepwiki.js contents <owner/repo> <path>
```

## Examples

**Ask about Devin's MCP usage:**
```bash
node ./scripts/deepwiki.js ask cognitionlabs/devin "How do I use MCP?"
```

**Get the structure for the React docs:**
```bash
node ./scripts/deepwiki.js structure facebook/react
```

## Notes
- Base Server: `https://mcp.deepwiki.com/mcp`
- Works for public repositories only.
- No authentication required.

---

## 中文说明

# DeepWiki

使用本技能可通过 DeepWiki MCP 服务器访问公共 GitHub 存储库的文档。你可以搜索存储库 wiki、获取结构，并提出基于存储库文档的复杂问题。

## 命令

### 提问
针对某个 GitHub 存储库提出任何问题，获取由 AI 驱动、基于上下文的回答。
```bash
node ./scripts/deepwiki.js ask <owner/repo> "your question"
```

### 读取 Wiki 结构
获取某个 GitHub 存储库的文档主题列表。
```bash
node ./scripts/deepwiki.js structure <owner/repo>
```

### 读取 Wiki 内容
查看某个 GitHub 存储库 wiki 中特定路径的文档。
```bash
node ./scripts/deepwiki.js contents <owner/repo> <path>
```

## 示例

**询问 Devin 的 MCP 用法：**
```bash
node ./scripts/deepwiki.js ask cognitionlabs/devin "How do I use MCP?"
```

**获取 React 文档的结构：**
```bash
node ./scripts/deepwiki.js structure facebook/react
```

## 注意事项
- 基础服务器：`https://mcp.deepwiki.com/mcp`
- 仅适用于公共存储库。
- 无需身份验证。
