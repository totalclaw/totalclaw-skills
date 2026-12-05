---
name: mslearn-mcp
description: |
  连接到 Microsoft Learn MCP 服务器以搜索 Microsoft 文档、获取特定文档页面并查找代码示例。当您需要查询 Microsoft Learn 文档、Azure 文档、.NET 文档或查找官方 Microsoft 代码示例时使用。与 mcporter 配合使用，实现基于工具的 MCP 交互。
description_en: "Connect to the Microsoft Learn MCP server to search Microsoft documentation, fetch specific documentation pages, and find code samples. Use when you need to query Microsoft Learn docs, Azure docs, .NET docs, or find official Microsoft code samples. Works with mcporter for tool-based MCP interaction."
description_ar: "الاتصال بخادم MCP لـ Microsoft Learn للبحث في وثائق Microsoft، وجلب صفحات وثائق محددة، والعثور على أمثلة كود. يُستخدم عندما تحتاج إلى الاستعلام عن وثائق Microsoft Learn أو وثائق Azure أو وثائق .NET أو العثور على أمثلة كود Microsoft الرسمية. يعمل مع mcporter لتفاعل MCP قائم على الأدوات."
description_ms: "Sambung ke pelayan Microsoft Learn MCP untuk mencari dokumentasi Microsoft, dapatkan halaman dokumen tertentu dan cari contoh kod. Gunakan apabila anda perlu menyemak dokumentasi Microsoft Learn, dokumentasi Azure, dokumentasi .NET atau mencari contoh kod rasmi Microsoft. Gunakan bersama mcporter untuk interaksi MCP berasaskan alat."
description_vi: "Kết nối tới máy chủ Microsoft Learn MCP để tìm kiếm tài liệu Microsoft, lấy trang tài liệu cụ thể và tìm ví dụ mã. Dùng khi bạn cần tra cứu tài liệu Microsoft Learn, tài liệu Azure, tài liệu .NET hoặc tìm ví dụ mã chính thức của Microsoft. Kết hợp với mcporter để có tương tác MCP dựa trên công cụ."

---

# Microsoft Learn MCP

Connect to the Microsoft Learn MCP (Model Context Protocol) Server to interact with Microsoft documentation through structured tools.

## Endpoint

```
https://learn.microsoft.com/api/mcp
```

This is a remote MCP server using streamable HTTP. It provides three main tools:
- `microsoft_docs_search` — Search Microsoft documentation
- `microsoft_docs_fetch` — Fetch specific documentation pages
- `microsoft_code_sample_search` — Search for official code samples

## Setup

### Add to mcporter config

```bash
mcporter config add --name mslearn --url https://learn.microsoft.com/api/mcp --type http
```

Or manually add to `~/.config/mcporter/config.json`:

```json
{
  "servers": {
    "mslearn": {
      "type": "http",
      "url": "https://learn.microsoft.com/api/mcp"
    }
  }
}
```

### Verify connection

```bash
mcporter list mslearn --schema
```

## Usage

### Search documentation

```bash
mcporter call mslearn.microsoft_docs_search query="Azure Functions triggers"
```

### Fetch a specific doc page

```bash
mcporter call mslearn.microsoft_docs_fetch url="https://learn.microsoft.com/en-us/azure/azure-functions/functions-triggers-bindings"
```

### Search code samples

```bash
mcporter call mslearn.microsoft_code_sample_search query="Python blob storage" language="python"
```

## Tool Reference

Tool schemas are dynamic. Always check current schema with:

```bash
mcporter list mslearn --schema
```

Common patterns:

| Tool | Typical parameters |
|------|-------------------|
| `microsoft_docs_search` | `query` (required), `locale` (optional, e.g., "en-us") |
| `microsoft_docs_fetch` | `url` (required, full Learn URL) |
| `microsoft_code_sample_search` | `query` (required), `language` (optional), `product` (optional) |

## Output formats

Default output is human-readable. Use `--output json` for structured data:

```bash
mcporter call mslearn.microsoft_docs_search query="Entra ID" --output json
```

## Notes

- No authentication required for the Learn MCP Server
- The server interface may change dynamically; always call `list` to get current tools
- For complex queries, prefer search over fetch; let the tool find relevant pages
- Locale defaults to en-us if not specified
