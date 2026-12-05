---
name: mcporter
description: 使用 mcporter CLI 直接列出、配置、验证和调用 MCP 服务器/工具（HTTP 或 stdio），包括临时服务器、配置编辑和 CLI/类型生成。
description_en: "Use mcporter CLI to directly list, configure, verify, and invoke MCP servers/tools (HTTP or stdio), including staging servers, configuration editing, and CLI/type generation."
description_ar: "استخدم mcporter CLI لإدراج خوادم/أدوات MCP وتكوينها والتحقق منها واستدعائها مباشرةً (HTTP أو stdio)، بما في ذلك الخوادم المرحلية وتحرير التكوين وإنشاء CLI/النوع."
description_ms: "Gunakan mcporter CLI untuk menyenaraikan, mengkonfigurasi, mengesahkan dan memanggil pelayan/alat MCP secara langsung (HTTP atau stdio), termasuk pelayan sementara, penyuntingan konfigurasi dan penjanaan CLI/jenis."
description_vi: "Sử dụng mcporter CLI để liệt kê, cấu hình, xác thực và gọi trực tiếp các máy chủ/công cụ MCP (HTTP hoặc stdio), bao gồm máy chủ tạm thời, chỉnh sửa cấu hình và tạo CLI/kiểu."
homepage: http://mcporter.dev
metadata: {"clawdbot":{"emoji":"📦","requires":{"bins":["mcporter"]},"install":[{"id":"node","kind":"node","package":"mcporter","bins":["mcporter"],"label":"Install mcporter (node)"}]}}
---

# mcporter

Use `mcporter` to work with MCP servers directly.

Quick start
- `mcporter list`
- `mcporter list <server> --schema`
- `mcporter call <server.tool> key=value`

Call tools
- Selector: `mcporter call linear.list_issues team=ENG limit:5`
- Function syntax: `mcporter call "linear.create_issue(title: \"Bug\")"`
- Full URL: `mcporter call https://api.example.com/mcp.fetch url:https://example.com`
- Stdio: `mcporter call --stdio "bun run ./server.ts" scrape url=https://example.com`
- JSON payload: `mcporter call <server.tool> --args '{"limit":5}'`

Auth + config
- OAuth: `mcporter auth <server | url> [--reset]`
- Config: `mcporter config list|get|add|remove|import|login|logout`

Daemon
- `mcporter daemon start|status|stop|restart`

Codegen
- CLI: `mcporter generate-cli --server <name>` or `--command <url>`
- Inspect: `mcporter inspect-cli <path> [--json]`
- TS: `mcporter emit-ts <server> --mode client|types`

Notes
- Config default: `./config/mcporter.json` (override with `--config`).
- Prefer `--output json` for machine-readable results.

---

## 中文说明

# mcporter

使用 `mcporter` 直接操作 MCP 服务器。

快速开始
- `mcporter list`
- `mcporter list <server> --schema`
- `mcporter call <server.tool> key=value`

调用工具
- 选择器：`mcporter call linear.list_issues team=ENG limit:5`
- 函数语法：`mcporter call "linear.create_issue(title: \"Bug\")"`
- 完整 URL：`mcporter call https://api.example.com/mcp.fetch url:https://example.com`
- Stdio：`mcporter call --stdio "bun run ./server.ts" scrape url=https://example.com`
- JSON 负载：`mcporter call <server.tool> --args '{"limit":5}'`

身份验证 + 配置
- OAuth：`mcporter auth <server | url> [--reset]`
- 配置：`mcporter config list|get|add|remove|import|login|logout`

守护进程
- `mcporter daemon start|status|stop|restart`

代码生成
- CLI：`mcporter generate-cli --server <name>` 或 `--command <url>`
- 检查：`mcporter inspect-cli <path> [--json]`
- TS：`mcporter emit-ts <server> --mode client|types`

注意事项
- 配置默认路径：`./config/mcporter.json`（可用 `--config` 覆盖）。
- 优先使用 `--output json` 以获取机器可读的结果。
