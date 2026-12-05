---
name: alchemy-openapi-skill
description: 通过 UXC 使用精选的 OpenAPI schema、路径模板化的 API-key 认证以及读优先的护栏，执行 Alchemy Prices API 的读取操作。
description_en: "Perform read operations on the Alchemy Prices API via UXC, using curated OpenAPI schemas, path-templated API-key auth, and read-first guardrails."
description_ar: "تنفيذ عمليات القراءة من Alchemy Prices API عبر UXC باستخدام مخططات OpenAPI منتقاة، ومصادقة مفتاح API بقوالب مسارات، وضوابط تفضّل القراءة."
description_ms: "Laksanakan operasi baca Alchemy Prices API melalui UXC menggunakan skema OpenAPI terpilih, pengesahan kunci API berasaskan templat laluan dan pagar mengutamakan baca."
description_vi: "Thực hiện thao tác đọc Alchemy Prices API thông qua UXC với schema OpenAPI tuyển chọn, xác thực API-key theo mẫu đường dẫn và rào chắn ưu tiên đọc."
---

# Alchemy Prices API Skill

Use this skill to run Alchemy Prices API operations through `uxc` + OpenAPI.

Reuse the `uxc` skill for shared execution, auth, and error-handling guidance.

## Prerequisites

- `uxc` is installed and available in `PATH`.
- Network access to `https://api.g.alchemy.com`.
- Access to the curated OpenAPI schema URL:
  - `https://raw.githubusercontent.com/holon-run/uxc/main/skills/alchemy-openapi-skill/references/alchemy-prices.openapi.json`
- An Alchemy API key.

## Scope

This v1 skill intentionally covers the narrow Prices API surface:

- token price lookup by symbol
- token price lookup by contract address
- historical token prices

This skill does **not** cover:

- node JSON-RPC
- NFT or portfolio APIs
- write operations
- the broader Alchemy API surface
- multi-symbol batch lookup in one `uxc` call

## Authentication

Alchemy Prices API places the API key in the request path: `/prices/v1/{apiKey}/...`.

Configure one API-key credential with a request path prefix template:

```bash
uxc auth credential set alchemy-prices \
  --auth-type api_key \
  --secret-env ALCHEMY_API_KEY \
  --path-prefix-template "/prices/v1/{{secret}}"

uxc auth binding add \
  --id alchemy-prices \
  --host api.g.alchemy.com \
  --scheme https \
  --credential alchemy-prices \
  --priority 100
```

Validate the active mapping when auth looks wrong:

```bash
uxc auth binding match https://api.g.alchemy.com
```

## Core Workflow

1. Use the fixed link command by default:
   - `command -v alchemy-openapi-cli`
   - If missing, create it:
     `uxc link alchemy-openapi-cli https://api.g.alchemy.com --schema-url https://raw.githubusercontent.com/holon-run/uxc/main/skills/alchemy-openapi-skill/references/alchemy-prices.openapi.json`
   - `alchemy-openapi-cli -h`

2. Inspect operation schema first:
   - `alchemy-openapi-cli get:/tokens/by-symbol -h`
   - `alchemy-openapi-cli post:/tokens/by-address -h`
   - `alchemy-openapi-cli post:/tokens/historical -h`

3. Start with narrow single-asset reads before batch historical requests:
   - `alchemy-openapi-cli get:/tokens/by-symbol symbols=ETH currency=USD`
   - `alchemy-openapi-cli post:/tokens/by-address '{"addresses":[{"network":"eth-mainnet","address":"0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48"}],"currency":"USD"}'`

 4. Use positional JSON only for the POST endpoints:
   - `alchemy-openapi-cli post:/tokens/historical '{"symbol":"ETH","startTime":"2025-01-01T00:00:00Z","endTime":"2025-01-07T00:00:00Z","interval":"1d","currency":"USD"}'`

## Operations

- `get:/tokens/by-symbol`
- `post:/tokens/by-address`
- `post:/tokens/historical`

## Guardrails

- Keep automation on the JSON output envelope; do not use `--text`.
- Parse stable fields first: `ok`, `kind`, `protocol`, `data`, `error`.
- Treat this v1 skill as read-only and prices-only. Do not imply RPC, trade execution, or wallet mutation support.
- API keys are sensitive because they appear in the request path. Use `--secret-env` or `--secret-op`, not shell history literals, when possible.
- `/tokens/by-symbol` is query-based in the live API.
- The live API supports repeated `symbols=` parameters, but this v1 skill intentionally narrows that endpoint to a single `symbols=<TOKEN>` query because current `uxc` query argument handling does not reliably execute array-shaped query parameters.
- Historical requests can expand quickly. Keep time windows tight unless the user explicitly wants a larger backfill.
- `alchemy-openapi-cli <operation> ...` is equivalent to `uxc https://api.g.alchemy.com --schema-url <alchemy_openapi_schema> <operation> ...`.

## References

- Usage patterns: `references/usage-patterns.md`
- Curated OpenAPI schema: `references/alchemy-prices.openapi.json`
- Alchemy Prices API docs: https://www.alchemy.com/docs/reference/prices-api
- Prices API endpoints: https://www.alchemy.com/docs/reference/prices-api-endpoints

---

## 中文说明

# Alchemy Prices API 技能

使用本技能通过 `uxc` + OpenAPI 运行 Alchemy Prices API 操作。

复用 `uxc` 技能，以获得共享的执行、认证和错误处理指引。

## 前置条件

- 已安装 `uxc` 并在 `PATH` 中可用。
- 可访问 `https://api.g.alchemy.com`。
- 可访问精选的 OpenAPI schema URL：
  - `https://raw.githubusercontent.com/holon-run/uxc/main/skills/alchemy-openapi-skill/references/alchemy-prices.openapi.json`
- 拥有一个 Alchemy API key。

## 范围

本 v1 技能刻意只覆盖狭窄的 Prices API 面：

- 按符号查询 token 价格
- 按合约地址查询 token 价格
- 历史 token 价格

本技能**不**覆盖：

- 节点 JSON-RPC
- NFT 或 portfolio API
- 写操作
- 更广泛的 Alchemy API 面
- 在单次 `uxc` 调用中进行多符号批量查询

## 认证

Alchemy Prices API 将 API key 放在请求路径中：`/prices/v1/{apiKey}/...`。

配置一个带有请求路径前缀模板的 API-key 凭据：

```bash
uxc auth credential set alchemy-prices \
  --auth-type api_key \
  --secret-env ALCHEMY_API_KEY \
  --path-prefix-template "/prices/v1/{{secret}}"

uxc auth binding add \
  --id alchemy-prices \
  --host api.g.alchemy.com \
  --scheme https \
  --credential alchemy-prices \
  --priority 100
```

当认证看起来不对时，校验当前生效的映射：

```bash
uxc auth binding match https://api.g.alchemy.com
```

## 核心工作流

1. 默认使用固定的 link 命令：
   - `command -v alchemy-openapi-cli`
   - 若缺失，创建它：
     `uxc link alchemy-openapi-cli https://api.g.alchemy.com --schema-url https://raw.githubusercontent.com/holon-run/uxc/main/skills/alchemy-openapi-skill/references/alchemy-prices.openapi.json`
   - `alchemy-openapi-cli -h`

2. 先检查操作 schema：
   - `alchemy-openapi-cli get:/tokens/by-symbol -h`
   - `alchemy-openapi-cli post:/tokens/by-address -h`
   - `alchemy-openapi-cli post:/tokens/historical -h`

3. 在批量历史请求之前，先从狭窄的单资产读取开始：
   - `alchemy-openapi-cli get:/tokens/by-symbol symbols=ETH currency=USD`
   - `alchemy-openapi-cli post:/tokens/by-address '{"addresses":[{"network":"eth-mainnet","address":"0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48"}],"currency":"USD"}'`

 4. 仅对 POST 端点使用位置式 JSON：
   - `alchemy-openapi-cli post:/tokens/historical '{"symbol":"ETH","startTime":"2025-01-01T00:00:00Z","endTime":"2025-01-07T00:00:00Z","interval":"1d","currency":"USD"}'`

## 操作

- `get:/tokens/by-symbol`
- `post:/tokens/by-address`
- `post:/tokens/historical`

## 护栏

- 让自动化保持在 JSON 输出信封上；不要使用 `--text`。
- 优先解析稳定字段：`ok`、`kind`、`protocol`、`data`、`error`。
- 将本 v1 技能视为只读且仅限价格。不要暗示支持 RPC、交易执行或钱包变更。
- API key 是敏感信息，因为它出现在请求路径中。尽可能使用 `--secret-env` 或 `--secret-op`，而非 shell 历史中的明文。
- `/tokens/by-symbol` 在实时 API 中是基于查询参数的。
- 实时 API 支持重复的 `symbols=` 参数，但本 v1 技能刻意将该端点收窄为单个 `symbols=<TOKEN>` 查询，因为当前 `uxc` 的查询参数处理无法可靠地执行数组形态的查询参数。
- 历史请求会迅速膨胀。除非用户明确想要更大范围的回填，否则请保持时间窗口紧凑。
- `alchemy-openapi-cli <operation> ...` 等价于 `uxc https://api.g.alchemy.com --schema-url <alchemy_openapi_schema> <operation> ...`。

## 参考

- 用法范式：`references/usage-patterns.md`
- 精选的 OpenAPI schema：`references/alchemy-prices.openapi.json`
- Alchemy Prices API 文档：https://www.alchemy.com/docs/reference/prices-api
- Prices API 端点：https://www.alchemy.com/docs/reference/prices-api-endpoints
