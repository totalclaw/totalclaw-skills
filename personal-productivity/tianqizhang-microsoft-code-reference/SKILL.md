---
name: microsoft-code-reference
description: |
  查找 Microsoft API 参考、查找工作代码示例并验证 SDK 代码是否正确。使用 Azure SDK、.NET 库或 Microsoft API 时使用 — 查找正确的方法、检查参数、获取工作示例或排除错误。通过查询官方文档来捕获幻觉方法、错误签名和不推荐使用的模式。
description_en: "Find Microsoft API references, find working code examples, and verify whether SDK code is correct. Use when working with Azure SDK, .NET libraries, or Microsoft API — to find the right method, check parameters, get working examples, or troubleshoot errors. Catches hallucinated methods, wrong signatures, and deprecated patterns by querying official documentation."
description_ar: "البحث عن مراجع Microsoft API، والعثور على أمثلة كود عاملة، والتحقق من صحة كود SDK. يُستخدم عند العمل مع Azure SDK أو مكتبات .NET أو Microsoft API — للعثور على الطريقة الصحيحة، أو فحص المعاملات، أو الحصول على مثال عامل، أو استكشاف الأخطاء وإصلاحها. يلتقط الطرق الوهمية والتوقيعات الخاطئة والأنماط المهملة من خلال الاستعلام عن الوثائق الرسمية."
description_ms: "Cari rujukan Microsoft API, cari contoh kod berfungsi dan sahkan sama ada kod SDK betul. Gunakan apabila menggunakan Azure SDK, pustaka .NET atau Microsoft API — cari kaedah yang betul, semak parameter, dapatkan contoh berfungsi atau selesaikan ralat. Tangkap kaedah halusinasi, tandatangan salah dan corak lapuk dengan menyemak dokumentasi rasmi."
description_vi: "Tra cứu tài liệu tham khảo Microsoft API, tìm ví dụ mã làm việc và xác minh mã SDK có đúng không. Khi dùng Azure SDK, thư viện .NET hoặc Microsoft API — tìm phương thức đúng, kiểm tra tham số, lấy ví dụ làm việc hoặc loại trừ lỗi. Bắt các phương thức ảo giác, chữ ký sai và mẫu không được khuyến nghị bằng cách tra cứu tài liệu chính thức."
context: fork
compatibility: Works best with Microsoft Learn MCP Server (https://learn.microsoft.com/api/mcp). Can also use the mslearn CLI as a fallback.
---

# Microsoft Code Reference

## Tools

| Need | Tool | Example |
|------|------|---------|
| API method/class lookup | `microsoft_docs_search` | `"BlobClient UploadAsync Azure.Storage.Blobs"` |
| Working code sample | `microsoft_code_sample_search` | `query: "upload blob managed identity", language: "python"` |
| Full API reference | `microsoft_docs_fetch` | Fetch URL from `microsoft_docs_search` (for overloads, full signatures) |

## Finding Code Samples

Use `microsoft_code_sample_search` to get official, working examples:

```
microsoft_code_sample_search(query: "upload file to blob storage", language: "csharp")
microsoft_code_sample_search(query: "authenticate with managed identity", language: "python")
microsoft_code_sample_search(query: "send message service bus", language: "javascript")
```

**When to use:**
- Before writing code—find a working pattern to follow
- After errors—compare your code against a known-good sample
- Unsure of initialization/setup—samples show complete context

## API Lookups

```
# Verify method exists (include namespace for precision)
"BlobClient UploadAsync Azure.Storage.Blobs"
"GraphServiceClient Users Microsoft.Graph"

# Find class/interface
"DefaultAzureCredential class Azure.Identity"

# Find correct package
"Azure Blob Storage NuGet package"
"azure-storage-blob pip package"
```

Fetch full page when method has multiple overloads or you need complete parameter details.

## Error Troubleshooting

Use `microsoft_code_sample_search` to find working code samples and compare with your implementation. For specific errors, use `microsoft_docs_search` and `microsoft_docs_fetch`:

| Error Type | Query |
|------------|-------|
| Method not found | `"[ClassName] methods [Namespace]"` |
| Type not found | `"[TypeName] NuGet package namespace"` |
| Wrong signature | `"[ClassName] [MethodName] overloads"` → fetch full page |
| Deprecated warning | `"[OldType] migration v12"` |
| Auth failure | `"DefaultAzureCredential troubleshooting"` |
| 403 Forbidden | `"[ServiceName] RBAC permissions"` |

## When to Verify

Always verify when:
- Method name seems "too convenient" (`UploadFile` vs actual `Upload`)
- Mixing SDK versions (v11 `CloudBlobClient` vs v12 `BlobServiceClient`)
- Package name doesn't follow conventions (`Azure.*` for .NET, `azure-*` for Python)
- Using an API for the first time

## Validation Workflow

Before generating code using Microsoft SDKs, verify it's correct:

1. **Confirm method or package exists** — `microsoft_docs_search(query: "[ClassName] [MethodName] [Namespace]")`
2. **Fetch full details** (for overloads/complex params) — `microsoft_docs_fetch(url: "...")`
3. **Find working sample** — `microsoft_code_sample_search(query: "[task]", language: "[lang]")`

For simple lookups, step 1 alone may suffice. For complex API usage, complete all three steps.

## CLI Alternative

If the Learn MCP server is not available, use the `mslearn` CLI from the command line instead:

```sh
# Run directly (no install needed)
npx @microsoft/learn-cli search "BlobClient UploadAsync Azure.Storage.Blobs"

# Or install globally, then run
npm install -g @microsoft/learn-cli
mslearn search "BlobClient UploadAsync Azure.Storage.Blobs"
```

| MCP Tool | CLI Command |
|----------|-------------|
| `microsoft_docs_search(query: "...")` | `mslearn search "..."` |
| `microsoft_code_sample_search(query: "...", language: "...")` | `mslearn code-search "..." --language ...` |
| `microsoft_docs_fetch(url: "...")` | `mslearn fetch "..."` |

Pass `--json` to `search` or `code-search` to get raw JSON output for further processing.
