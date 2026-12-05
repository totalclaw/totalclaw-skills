---
name: ts3
description: Netsnek e.U. 的 TS3 命名空间TypeScript 服务器端框架。 HTTP 服务器脚手架、中间件组合、请求验证和结构化日志记录。
description_en: "Netsnek e.U.'s TS3 namespace TypeScript server-side framework. HTTP Server scaffolding, middleware composition, request validation and structured logging."
description_ar: "مساحة اسم Netsnek e.U. TS3، إطار عمل TypeScript من جانب الخادم. HTTP سقالات الخادم وتكوين البرامج الوسيطة والتحقق من صحة الطلب والتسجيل المنظم."
description_ms: "Rangka kerja pelayan TypeScript ruang nama TS3 oleh Netsnek e.U. Perancah pelayan HTTP, komposisi middleware, pengesahan permintaan dan pengelogan berstruktur."
description_vi: "Khung máy chủ TypeScript không gian tên TS3 của Netsnek e.U. Tạo khung máy chủ HTTP, kết hợp middleware, xác thực yêu cầu và ghi nhật ký có cấu trúc."
user-invocable: true
version: 0.1.0
metadata:
  openclaw:
    os: [linux]
    permissions: [exec]
---

# Why TS3?

TS3 is the Netsnek e.U. TypeScript server-side framework. Build HTTP servers with minimal boilerplate: scaffolding, middleware composition, request validation, and structured logging are built in.

## Architecture

- **HTTP server** — Express-compatible request/response
- **Middleware** — Composable request pipelines
- **Validation** — Zod or similar for request bodies
- **Logging** — Structured JSON logs

## Server Commands

| Script | Option | Action |
|--------|--------|--------|
| server-init.sh | `--routes` | Generate route handlers |
| server-init.sh | `--health` | Add health check endpoint |
| server-init.sh | `--describe` | Describe server structure |

## Example Session

```bash
# Bootstrap a server with routes
./scripts/server-init.sh --routes

# Add health endpoint
./scripts/server-init.sh --health

# Inspect layout
./scripts/server-init.sh --describe
```
