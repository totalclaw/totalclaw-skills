---
name: Ethereum History
description: |
  有关历史以太坊主网合约的只读事实数据。当用户询问特定合约地址、早期以太坊合约、部署时代、部署者、字节码、反编译代码或记录历史（合约是什么和不是什么）时使用。数据是非主观的，包括运行时字节码、反编译代码和可用的编辑历史记录。基本 URL https://ethereumhistory.com （或为本地/暂存设置 BASE_URL）。
description_en: "Read-only factual data about historical Ethereum mainnet contracts. Use when the user asks about a specific contract address, early Ethereum contracts, deployment era, deployer, bytecode, decompiled code, or recorded history (what a contract is and is not). Data is non-subjective and includes runtime bytecode, decompiled code and available edit history. Basic URL https://ethereumhistory.com (or set BASE_URL for local/staging)."
description_ar: "بيانات واقعية للقراءة فقط حول عقود شبكة إيثريوم الرئيسية التاريخية. تُستخدم عندما يسأل المستخدم عن عنوان عقد محدد، أو عقود إيثريوم المبكرة، أو حقبة النشر، أو الناشر، أو البايت كود، أو الكود المفكوك، أو سجل التاريخ (ما هو العقد وما ليس كذلك). البيانات غير ذاتية وتشمل البايت كود وقت التشغيل والكود المفكوك وسجل التعديلات المتاح. إعداد URL https://ethereumhistory.com الأساسي (أو BASE_URL للإعداد المحلي/المؤقت)."
description_ms: "Fakta data baca sahaja tentang kontrak mainnet Ethereum sejarah. Gunakan apabila pengguna bertanya tentang alamat kontrak tertentu, kontrak Ethereum awal, era penggunaan, pengguna, baitkod, kod penyahkompilasi atau rekod sejarah (apa kontrak itu dan bukan). Data tidak subjektif, termasuk baitkod masa jalan, kod penyahkompilasi dan sejarah suntingan yang tersedia. Asas URL https://ethereumhistory.com (atau untuk BASE_URL tempatan/sementara Tetapan)."
description_vi: "Dữ liệu thực tế chỉ đọc về các hợp đồng mạng chính Ethereum lịch sử. Dùng khi người dùng hỏi về địa chỉ hợp đồng cụ thể, hợp đồng Ethereum thời kỳ đầu, thời đại triển khai, người triển khai, bytecode, mã đã dịch ngược hoặc lịch sử ghi nhận (hợp đồng là gì và không là gì). Dữ liệu là khách quan, bao gồm bytecode thời gian chạy, mã đã dịch ngược và lịch sử chỉnh sửa có sẵn. Cơ bản URL https://ethereumhistory.com (hoặc cho cục bộ/tạm Cài đặt BASE_URL)."

---

# Ethereum History — Agent Skill

Ethereum History exposes **read-only, factual** data about historical Ethereum mainnet contracts. Use this skill when the user asks about:

- A specific contract address (what is it, when was it deployed, who deployed it, bytecode, decompiled code, documented history)
- Early Ethereum contracts, deployment era (Frontier, Homestead, DAO fork, etc.), or undocumented/notable contracts
- Contract facts: deployer, deployment block/timestamp, short description, historical summary, links, metadata

All endpoints are **GET only**. No authentication required. Responses are JSON with snake_case keys.

## Base URL

- Production: `https://ethereumhistory.com`
- Manifest (full schema): `GET {BASE_URL}/api/agent/manifest`

## Endpoints

### 1. Contract facts (one address)

**GET** `{BASE_URL}/api/agent/contracts/{address}`

Returns full factual data for one contract: address, era, deployer, deployment block/timestamp, **runtime_bytecode**, **decompiled_code** (when available), short_description, historical_summary, historical_significance, historical_context, token metadata, heuristics, links, metadata. Use when the user provides or asks about a specific contract address.

Example: `GET https://ethereumhistory.com/api/agent/contracts/0xdbf03b407c01e7cd3cbea99509d93f8dddc8c6fb`

### 2. Discovery (list contracts)

**GET** `{BASE_URL}/api/agent/contracts`

Query params (all optional):

- `era_id` — Filter by era (e.g. `frontier`, `homestead`, `dao`, `tangerine`, `spurious`)
- `featured` — `true` or `1` for featured contracts only
- `undocumented_only` — `true` or `1` for contracts with no short_description yet
- `limit` — Max 200, default 50
- `offset` — Pagination offset, default 0

Returns a list with minimal fields: address, era_id, deployer_address, deployment_timestamp, has_short_description, decompilation_success, etherscan_contract_name, token_name, token_symbol. Use for discovery; then fetch full facts via endpoint 1 if needed.

### 3. Temporal queries (by time range)

**GET** `{BASE_URL}/api/agent/contracts?from_timestamp=...&to_timestamp=...`

Query params:

- `from_timestamp` — ISO 8601 (e.g. `2015-07-30T00:00:00Z`)
- `to_timestamp` — ISO 8601
- `era_id`, `limit`, `offset` — Same as discovery

Use when the user asks for contracts deployed in a date range or era.

## Requests and responses

### 1. Contract facts — GET `{BASE_URL}/api/agent/contracts/{address}`

**Request**

- Path: `address` — Ethereum address (0x + 40 hex chars). Required.

**Success (200)**

```json
{
  "data": {
    "address": "string",
    "era_id": "string | null",
    "era": { "id": "string", "name": "string", "start_block": number, "end_block": number | null, "start_date": "string", "end_date": "string | null" } | null,
    "deployer_address": "string | null",
    "deployment_tx_hash": "string | null",
    "deployment_block": number | null,
    "deployment_timestamp": "string | null",
    "runtime_bytecode": "string | null",
    "decompiled_code": "string | null",
    "decompilation_success": boolean,
    "code_size_bytes": number | null,
    "gas_used": number | null,
    "gas_price": "string | null",
    "heuristics": { "contract_type": "string | null", "confidence": number, "is_proxy": boolean, "has_selfdestruct": boolean, "is_erc20_like": boolean },
    "etherscan_contract_name": "string | null",
    "etherscan_verified": boolean,
    "source_code": "string | null",
    "abi": "string | null",
    "token_name": "string | null",
    "token_symbol": "string | null",
    "token_decimals": number | null,
    "token_logo": "string | null",
    "short_description": "string | null",
    "description": "string | null",
    "historical_summary": "string | null",
    "historical_significance": "string | null",
    "historical_context": "string | null",
    "verification_status": "string",
    "links": [{ "id": number, "title": "string | null", "url": "string", "source": "string | null", "note": "string | null", "created_at": "string" }],
    "metadata": [{ "key": "string", "value": "string | null", "json_value": unknown, "source_url": "string | null", "created_at": "string" }]
  },
  "meta": { "timestamp": "string (ISO 8601)", "cached": false }
}
```

**Errors**

- **400** — Invalid address format. Body: `{ "error": "Invalid Ethereum address format. Must be 0x followed by 40 hex characters." }`
- **404** — Contract not found. Body: `{ "error": "Contract not found in our historical archive." }`
- **500** — Server error. Body: `{ "error": "string" }`

---

### 2. Discovery / temporal — GET `{BASE_URL}/api/agent/contracts`

**Request (query params, all optional)**

| Param | Type | Description |
|-------|------|-------------|
| `era_id` | string | Era id: `frontier`, `homestead`, `dao`, `tangerine`, `spurious` |
| `featured` | string | `true` or `1` = featured only; `false` or `0` = no filter |
| `undocumented_only` | string | `true` or `1` = contracts with no short_description |
| `from_timestamp` | string | ISO 8601; deployment_timestamp >= this |
| `to_timestamp` | string | ISO 8601; deployment_timestamp <= this |
| `limit` | number | 1–200, default 50 |
| `offset` | number | Pagination offset, default 0 |

**Success (200)**

```json
{
  "data": [
    {
      "address": "string",
      "era_id": "string | null",
      "deployer_address": "string | null",
      "deployment_timestamp": "string | null",
      "has_short_description": boolean,
      "decompilation_success": boolean,
      "etherscan_contract_name": "string | null",
      "token_name": "string | null",
      "token_symbol": "string | null"
    }
  ],
  "meta": {
    "timestamp": "string (ISO 8601)",
    "cached": false,
    "limit": number,
    "offset": number,
    "count": number
  }
}
```

When the database is not configured, response is still **200** with `"data": []` and `meta.message` indicating discovery requires PostgreSQL.

---

### 3. Manifest — GET `{BASE_URL}/api/agent/manifest`

**Request:** None.

**Success (200):** JSON object with `name`, `id`, `description`, `version`, `base_url`, `capabilities`, `endpoints`, `terms`. See the live URL for full shape.

---

## Usage notes

- **Read-only.** No opinions or editorial stance. Data as documented on EthereumHistory.com.
- **Factual only.** What something is and is not. No hype or persuasion.
- When history (short_description, etc.) is not yet documented, contract facts still include runtime_bytecode and decompiled_code when available.
- For the full machine-readable manifest (capabilities, endpoints, terms), call `GET {BASE_URL}/api/agent/manifest`.

---

## 中文说明

# Ethereum History — Agent Skill

Ethereum History 提供有关历史以太坊主网合约的**只读、事实性**数据。当用户询问以下内容时使用本技能：

- 某个特定合约地址（它是什么、何时部署、由谁部署、字节码、反编译代码、已记录的历史）
- 早期以太坊合约、部署时代（Frontier、Homestead、DAO 分叉等），或未记录/值得关注的合约
- 合约事实：部署者、部署区块/时间戳、简短描述、历史摘要、链接、元数据

所有端点都**仅支持 GET**。无需认证。响应为采用 snake_case 键的 JSON。

## Base URL

- 生产环境：`https://ethereumhistory.com`
- 清单（完整 schema）：`GET {BASE_URL}/api/agent/manifest`

## Endpoints

### 1. 合约事实（单个地址）

**GET** `{BASE_URL}/api/agent/contracts/{address}`

返回单个合约的完整事实数据：address、era、deployer、部署区块/时间戳、**runtime_bytecode**、**decompiled_code**（可用时）、short_description、historical_summary、historical_significance、historical_context、代币元数据、heuristics、links、metadata。当用户提供或询问某个特定合约地址时使用。

示例：`GET https://ethereumhistory.com/api/agent/contracts/0xdbf03b407c01e7cd3cbea99509d93f8dddc8c6fb`

### 2. 发现（列出合约）

**GET** `{BASE_URL}/api/agent/contracts`

查询参数（均为可选）：

- `era_id` — 按时代筛选（例如 `frontier`、`homestead`、`dao`、`tangerine`、`spurious`）
- `featured` — `true` 或 `1` 表示仅返回精选合约
- `undocumented_only` — `true` 或 `1` 表示返回尚无 short_description 的合约
- `limit` — 最大 200，默认 50
- `offset` — 分页偏移量，默认 0

返回包含最少字段的列表：address、era_id、deployer_address、deployment_timestamp、has_short_description、decompilation_success、etherscan_contract_name、token_name、token_symbol。用于发现；如有需要，再通过端点 1 获取完整事实。

### 3. 时间查询（按时间范围）

**GET** `{BASE_URL}/api/agent/contracts?from_timestamp=...&to_timestamp=...`

查询参数：

- `from_timestamp` — ISO 8601（例如 `2015-07-30T00:00:00Z`）
- `to_timestamp` — ISO 8601
- `era_id`、`limit`、`offset` — 与发现端点相同

当用户询问在某个日期范围或时代内部署的合约时使用。

## Requests and responses

### 1. 合约事实 — GET `{BASE_URL}/api/agent/contracts/{address}`

**请求**

- 路径：`address` — 以太坊地址（0x + 40 个十六进制字符）。必填。

**成功 (200)**

```json
{
  "data": {
    "address": "string",
    "era_id": "string | null",
    "era": { "id": "string", "name": "string", "start_block": number, "end_block": number | null, "start_date": "string", "end_date": "string | null" } | null,
    "deployer_address": "string | null",
    "deployment_tx_hash": "string | null",
    "deployment_block": number | null,
    "deployment_timestamp": "string | null",
    "runtime_bytecode": "string | null",
    "decompiled_code": "string | null",
    "decompilation_success": boolean,
    "code_size_bytes": number | null,
    "gas_used": number | null,
    "gas_price": "string | null",
    "heuristics": { "contract_type": "string | null", "confidence": number, "is_proxy": boolean, "has_selfdestruct": boolean, "is_erc20_like": boolean },
    "etherscan_contract_name": "string | null",
    "etherscan_verified": boolean,
    "source_code": "string | null",
    "abi": "string | null",
    "token_name": "string | null",
    "token_symbol": "string | null",
    "token_decimals": number | null,
    "token_logo": "string | null",
    "short_description": "string | null",
    "description": "string | null",
    "historical_summary": "string | null",
    "historical_significance": "string | null",
    "historical_context": "string | null",
    "verification_status": "string",
    "links": [{ "id": number, "title": "string | null", "url": "string", "source": "string | null", "note": "string | null", "created_at": "string" }],
    "metadata": [{ "key": "string", "value": "string | null", "json_value": unknown, "source_url": "string | null", "created_at": "string" }]
  },
  "meta": { "timestamp": "string (ISO 8601)", "cached": false }
}
```

**错误**

- **400** — 地址格式无效。响应体：`{ "error": "Invalid Ethereum address format. Must be 0x followed by 40 hex characters." }`
- **404** — 未找到合约。响应体：`{ "error": "Contract not found in our historical archive." }`
- **500** — 服务器错误。响应体：`{ "error": "string" }`

---

### 2. 发现 / 时间查询 — GET `{BASE_URL}/api/agent/contracts`

**请求（查询参数，均为可选）**

| Param | Type | Description |
|-------|------|-------------|
| `era_id` | string | 时代 id：`frontier`、`homestead`、`dao`、`tangerine`、`spurious` |
| `featured` | string | `true` 或 `1` = 仅精选；`false` 或 `0` = 不筛选 |
| `undocumented_only` | string | `true` 或 `1` = 尚无 short_description 的合约 |
| `from_timestamp` | string | ISO 8601；deployment_timestamp >= 此值 |
| `to_timestamp` | string | ISO 8601；deployment_timestamp <= 此值 |
| `limit` | number | 1–200，默认 50 |
| `offset` | number | 分页偏移量，默认 0 |

**成功 (200)**

```json
{
  "data": [
    {
      "address": "string",
      "era_id": "string | null",
      "deployer_address": "string | null",
      "deployment_timestamp": "string | null",
      "has_short_description": boolean,
      "decompilation_success": boolean,
      "etherscan_contract_name": "string | null",
      "token_name": "string | null",
      "token_symbol": "string | null"
    }
  ],
  "meta": {
    "timestamp": "string (ISO 8601)",
    "cached": false,
    "limit": number,
    "offset": number,
    "count": number
  }
}
```

当数据库未配置时，响应仍为 **200**，`"data": []`，并通过 `meta.message` 指示发现功能需要 PostgreSQL。

---

### 3. 清单 — GET `{BASE_URL}/api/agent/manifest`

**请求：** 无。

**成功 (200)：** JSON 对象，包含 `name`、`id`、`description`、`version`、`base_url`、`capabilities`、`endpoints`、`terms`。完整结构请参见实时 URL。

---

## 使用说明

- **只读。** 不带任何观点或编辑立场。数据以 EthereumHistory.com 上记录的为准。
- **仅限事实。** 说明某事物是什么、不是什么。无夸大或劝导。
- 当历史信息（short_description 等）尚未记录时，合约事实在可用情况下仍包含 runtime_bytecode 和 decompiled_code。
- 如需完整的机器可读清单（capabilities、endpoints、terms），请调用 `GET {BASE_URL}/api/agent/manifest`。
