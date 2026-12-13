---
name: "nika-is-nika-coupler-io"
description: "Read-only data access via Coupler.io's MCP server."
description_zh: "通过 Coupler.io 的 MCP 服务器进行只读数据访问。"
description_ar: "وصول للبيانات للقراءة فقط عبر خادم MCP الخاص بـ Coupler.io."
description_ms: "Akses data baca sahaja melalui pelayan MCP Coupler.io."
description_vi: "Truy cập dữ liệu chỉ đọc qua máy chủ MCP của Coupler.io."
---

# Coupler.io

Read-only data access via Coupler.io's MCP server.

**Author:** Coupler.io Team
**Homepage:** [coupler.io](https://coupler.io)

## Prerequisites

- [mcporter](https://github.com/openclaw/mcporter) CLI installed and on PATH
- Coupler.io account with at least one data flow configured to OpenClaw destination

## Quick Reference

```bash
mcporter call mcp-coupler-io-mcp.list-dataflows
mcporter call mcp-coupler-io-mcp.get-dataflow dataflowId=<uuid>
mcporter call mcp-coupler-io-mcp.get-schema executionId=<exec-id>
mcporter call mcp-coupler-io-mcp.get-data executionId=<exec-id> query="SELECT * FROM data LIMIT 10"
```

---

## Connection Setup

> **Endpoint verification:** This skill connects to `auth.coupler.io` (OAuth) and `mcp.coupler.io` (MCP data). These are official Coupler.io endpoints. You can verify them via your Coupler.io account (AI integrations page).

> **Transport:** This MCP uses **streamable HTTP**, not SSE. If you see "SSE error" in output, ignore the misleading label — it's still HTTP.

### 1. Authenticate and add server in one step

**Do not** use `mcporter config add` followed by `mcporter auth` separately — this creates a config entry without auth metadata and causes a 401 loop. Instead, do it all in one command:

```bash
mcporter auth --http-url https://mcp.coupler.io/mcp --persist config/mcporter.json
```

This auto-detects OAuth, opens the browser for Coupler.io login (PKCE flow), and saves the server definition + tokens on success.

To re-authenticate or clear stale tokens:

```bash
mcporter auth --http-url https://mcp.coupler.io/mcp --persist config/mcporter.json --reset
```

### 2. Ensure `"auth": "oauth"` is in config

After auth, check `config/mcporter.json`. mcporter won't use cached tokens unless the entry has `"auth": "oauth"`. It should look like:

```json
{
  "mcpServers": {
    "mcp-coupler-io-mcp": {
      "baseUrl": "https://mcp.coupler.io/mcp",
      "auth": "oauth"
    }
  }
}
```

If `"auth": "oauth"` is missing, add it manually.

### 3. Verify

```bash
mcporter list mcp-coupler-io-mcp
```

Should return 4 tools: `get-data`, `get-schema`, `list-dataflows`, `get-dataflow`.

> **Note:** The server name is auto-generated as `mcp-coupler-io-mcp` from the URL. Use this name in all subsequent commands.

---

## Token Refresh

mcporter handles token refresh automatically on 401 errors. No manual intervention needed.

If you need to force a fresh token: `mcporter auth mcp-coupler-io-mcp --reset`

---

## MCP Tools

### list-dataflows

List all data flows with OpenClaw destination.

```bash
mcporter call mcp-coupler-io-mcp.list-dataflows --output json
```

### get-dataflow

Get flow details including `lastSuccessfulExecutionId`.

```bash
mcporter call mcp-coupler-io-mcp.get-dataflow dataflowId=<uuid> --output json
```

### get-schema

Get column definitions. Column names are in `columnName` (e.g., `col_0`, `col_1`).

```bash
mcporter call mcp-coupler-io-mcp.get-schema executionId=<exec-id>
```

### get-data

Run SQL on flow data. Table is always `data`.

```bash
mcporter call mcp-coupler-io-mcp.get-data executionId=<exec-id> query="SELECT col_0, col_1 FROM data WHERE col_2 > 100 LIMIT 50"
```

**Always sample first** (`LIMIT 5`) to understand structure before larger queries.

---

## Typical Workflow

```bash
# 1. List flows, find ID
mcporter call mcp-coupler-io-mcp.list-dataflows --output json

# 2. Get execution ID
mcporter call mcp-coupler-io-mcp.get-dataflow dataflowId=<id> --output json

# 3. Check schema
mcporter call mcp-coupler-io-mcp.get-schema executionId=<exec-id>

# 4. Query
mcporter call mcp-coupler-io-mcp.get-data executionId=<exec-id> query="SELECT * FROM data LIMIT 10"
```

---

## Constraints

- Read-only: cannot modify flows, sources, or data
- Only flows with OpenClaw destination are visible
- Tokens expire in 2 hours (mcporter refreshes automatically)

---

## 中文说明

# Coupler.io

通过 Coupler.io 的 MCP 服务器进行只读数据访问。

**Author:** Coupler.io Team
**Homepage:** [coupler.io](https://coupler.io)

## 前提条件

- 已安装 [mcporter](https://github.com/openclaw/mcporter) CLI 并加入 PATH
- 拥有 Coupler.io 账户，且至少配置了一个指向 OpenClaw 目标的数据流（data flow）

## 快速参考

```bash
mcporter call mcp-coupler-io-mcp.list-dataflows
mcporter call mcp-coupler-io-mcp.get-dataflow dataflowId=<uuid>
mcporter call mcp-coupler-io-mcp.get-schema executionId=<exec-id>
mcporter call mcp-coupler-io-mcp.get-data executionId=<exec-id> query="SELECT * FROM data LIMIT 10"
```

---

## 连接设置

> **端点验证：** 此技能连接到 `auth.coupler.io`（OAuth）和 `mcp.coupler.io`（MCP 数据）。这些是 Coupler.io 的官方端点。你可以通过你的 Coupler.io 账户（AI integrations 页面）进行验证。

> **传输方式：** 此 MCP 使用 **streamable HTTP**，而非 SSE。如果你在输出中看到 "SSE error"，请忽略这个误导性的标签——它实际上仍然是 HTTP。

### 1. 一步完成认证并添加服务器

**不要**先使用 `mcporter config add` 再单独执行 `mcporter auth`——这会创建一个不含认证元数据的配置项，并导致 401 循环。相反，请用一条命令完成全部操作：

```bash
mcporter auth --http-url https://mcp.coupler.io/mcp --persist config/mcporter.json
```

这会自动检测 OAuth，打开浏览器进行 Coupler.io 登录（PKCE 流程），并在成功后保存服务器定义和令牌。

如需重新认证或清除过期令牌：

```bash
mcporter auth --http-url https://mcp.coupler.io/mcp --persist config/mcporter.json --reset
```

### 2. 确保配置中包含 `"auth": "oauth"`

认证后，检查 `config/mcporter.json`。除非该配置项包含 `"auth": "oauth"`，否则 mcporter 不会使用缓存的令牌。它应该如下所示：

```json
{
  "mcpServers": {
    "mcp-coupler-io-mcp": {
      "baseUrl": "https://mcp.coupler.io/mcp",
      "auth": "oauth"
    }
  }
}
```

如果缺少 `"auth": "oauth"`，请手动添加。

### 3. 验证

```bash
mcporter list mcp-coupler-io-mcp
```

应返回 4 个工具：`get-data`、`get-schema`、`list-dataflows`、`get-dataflow`。

> **注意：** 服务器名称由 URL 自动生成为 `mcp-coupler-io-mcp`。在后续所有命令中均使用此名称。

---

## 令牌刷新

mcporter 会在出现 401 错误时自动处理令牌刷新。无需手动干预。

如果需要强制获取新令牌：`mcporter auth mcp-coupler-io-mcp --reset`

---

## MCP 工具

### list-dataflows

列出所有以 OpenClaw 为目标的数据流。

```bash
mcporter call mcp-coupler-io-mcp.list-dataflows --output json
```

### get-dataflow

获取数据流详情，包括 `lastSuccessfulExecutionId`。

```bash
mcporter call mcp-coupler-io-mcp.get-dataflow dataflowId=<uuid> --output json
```

### get-schema

获取列定义。列名位于 `columnName` 中（例如 `col_0`、`col_1`）。

```bash
mcporter call mcp-coupler-io-mcp.get-schema executionId=<exec-id>
```

### get-data

在数据流的数据上运行 SQL。表名始终为 `data`。

```bash
mcporter call mcp-coupler-io-mcp.get-data executionId=<exec-id> query="SELECT col_0, col_1 FROM data WHERE col_2 > 100 LIMIT 50"
```

**务必先采样**（`LIMIT 5`），在执行更大的查询前先了解数据结构。

---

## 典型工作流

```bash
# 1. List flows, find ID
mcporter call mcp-coupler-io-mcp.list-dataflows --output json

# 2. Get execution ID
mcporter call mcp-coupler-io-mcp.get-dataflow dataflowId=<id> --output json

# 3. Check schema
mcporter call mcp-coupler-io-mcp.get-schema executionId=<exec-id>

# 4. Query
mcporter call mcp-coupler-io-mcp.get-data executionId=<exec-id> query="SELECT * FROM data LIMIT 10"
```

---

## 约束

- 只读：无法修改数据流、数据源或数据
- 仅可见以 OpenClaw 为目标的数据流
- 令牌将在 2 小时后过期（mcporter 会自动刷新）
