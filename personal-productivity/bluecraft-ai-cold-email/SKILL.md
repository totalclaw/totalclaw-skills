---
name: cold-email
description: 使用人工智能生成超个性化的冷电子邮件序列。将潜在客户数据转化为高转化率的外展活动。
description_en: "Use artificial intelligence to generate hyper-personalized cold email sequences. Turn lead data into high-converting outreach campaigns."
description_ar: "استخدم الذكاء الاصطناعي لإنشاء تسلسلات بريد إلكتروني باردة شديدة التخصيص. تحويل بيانات العملاء المحتملين إلى حملات توعية عالية التحويل."
description_ms: "Gunakan AI untuk menjana jujukan e-mel sejuk yang sangat diperibadikan. Tukar data prospek kepada kempen jangkauan berkadar penukaran tinggi."
description_vi: "Tạo chuỗi email lạnh siêu cá nhân hóa bằng AI. Chuyển dữ liệu khách hàng tiềm năng thành chiến dịch tiếp cận có tỷ lệ chuyển đổi cao."
metadata:
  clawdbot:
    requires:
      env:
        - MACHFIVE_API_KEY
---

# MachFive - AI Cold Email Generator

Generate personalized cold email sequences from lead data. MachFive uses AI to research prospects and craft unique, relevant outreach - not templates.

## Setup

1. Get your API key at https://app.machfive.io/settings (Integrations → API Keys)
2. Set `MACHFIVE_API_KEY` in your environment

## Campaign ID

Every generate request needs a **campaign ID** in the URL: `/api/v1/campaigns/{campaign_id}/generate` (or `/generate-batch`).

- **If the user has not provided a campaign name or ID:** Call **GET /api/v1/campaigns** (see below) to list campaigns in their workspace, then ask them to pick one by name or ID before running generate.
- **Where to get it manually:** https://app.machfive.io/campaigns → open a campaign → copy the ID from the URL or settings.
- **No default:** The skill does not assume a campaign. The user (or agent config) must provide one. Agents can store a default campaign ID for the workspace if the user provides it (e.g. "use campaign X for my requests").

## Endpoints

### List Campaigns (discover before generate)

List campaigns in the workspace so the agent can ask the user which campaign to use when they haven't provided a name or ID.
```
GET https://app.machfive.io/api/v1/campaigns
Authorization: Bearer {MACHFIVE_API_KEY}
```
Or use `X-API-Key: {MACHFIVE_API_KEY}` header.

Optional query: `?q=search` or `?name=search` to filter by campaign name.

**Response (200):**
```json
{
  "campaigns": [
    { "id": "cb1bbb14-e576-4d8f-a8f3-6fa929076fd8", "name": "SaaS Q1 Outreach", "created_at": "2025-01-15T12:00:00Z" },
    { "id": "a1b2c3d4-...", "name": "Enterprise Leads", "created_at": "2025-01-10T08:00:00Z" }
  ]
}
```
If no campaign name or ID was given, call this first, then ask the user: "Which campaign should I use? [list names/IDs]."

### Single Lead (Sync)

Generate an email sequence for one lead (3–5 emails per lead). Waits for completion, returns the sequence directly. **The request can take 3–5 minutes** (AI research + generation); use a client timeout of at least **300 seconds (5 min)** or **600 seconds (10 min)**. Do not use a 120s timeout or the response will be cut off.
```
POST https://app.machfive.io/api/v1/campaigns/{campaign_id}/generate
Authorization: Bearer {MACHFIVE_API_KEY}
Content-Type: application/json
```

Or use `X-API-Key: {MACHFIVE_API_KEY}` header.
```json
{
  "lead": {
    "name": "John Smith",
    "title": "VP of Marketing",
    "company": "Acme Corp",
    "email": "john@acme.com",
    "company_website": "https://acme.com",
    "linkedin_url": "https://linkedin.com/in/johnsmith"
  },
  "options": {
    "list_name": "Q1 Outreach",
    "email_count": 3,
    "email_signature": "Best,\nYour Name",
    "approved_ctas": ["Direct Meeting CTA", "Lead Magnet CTA"]
  }
}
```

**Response (200):**
```json
{
  "lead_id": "lead_xyz789",
  "list_id": "uuid",
  "sequence": [
    { "step": 1, "subject": "...", "body": "..." },
    { "step": 2, "subject": "...", "body": "..." },
    { "step": 3, "subject": "...", "body": "..." }
  ],
  "credits_remaining": 94
}
```

**Recovery:** The response includes `list_id`. If the request times out or the response is truncated, you can still get the result: call **GET /api/v1/lists/{list_id}** to confirm status, then **GET /api/v1/lists/{list_id}/export?format=json** to retrieve the sequence.

### Batch (Async)

Generate email sequences for multiple leads (one list; each lead gets a sequence). **Returns immediately** (202) with `list_id`; processing runs in the background. To get results: poll list status, then call export.
```
POST https://app.machfive.io/api/v1/campaigns/{campaign_id}/generate-batch
Authorization: Bearer {MACHFIVE_API_KEY}
Content-Type: application/json
```

Or use `X-API-Key: {MACHFIVE_API_KEY}` header.
```json
{
  "leads": [
    { "name": "John Smith", "email": "john@acme.com", "company": "Acme Corp", "title": "VP Marketing" },
    { "name": "Jane Doe", "email": "jane@beta.com", "company": "Beta Inc", "title": "Director Sales" }
  ],
  "options": {
    "list_name": "Q1 Outreach Batch",
    "email_count": 3
  }
}
```

**Response (202):**
```json
{
  "list_id": "uuid",
  "status": "processing",
  "leads_count": 2,
  "message": "Batch accepted. Poll list status or open in UI."
}
```

### List lead lists

List lead lists in the workspace. Optional query: `campaign_id`, `status` (`pending` | `processing` | `completed` | `failed`), `limit` (default 50, max 100), `offset`.
```
GET https://app.machfive.io/api/v1/lists
GET https://app.machfive.io/api/v1/lists?campaign_id={campaign_id}&status=completed&limit=20
Authorization: Bearer {MACHFIVE_API_KEY}
```

**Response (200):** `{ "lists": [ { "id", "campaign_id", "custom_name", "processing_status", "created_at", "completed_at" }, ... ] }`. Order is `created_at` desc.

### List status (poll)

Poll until the list is done. Use the `list_id` from generate or generate-batch.
```
GET https://app.machfive.io/api/v1/lists/{list_id}
Authorization: Bearer {MACHFIVE_API_KEY}
```

**Response (200):** `id`, `campaign_id`, `custom_name`, `processing_status` (`pending` | `processing` | `completed` | `failed`), `created_at`, `updated_at`. When `processing_status === 'completed'`: `leads_count`, `emails_created`, `completed_at`. When `failed`: `failed_at`. **404** if list not found or not in workspace.

Poll every 10–30 seconds until `processing_status === 'completed'` or `failed`. If `failed`, the list cannot be exported; retry by submitting a new batch.

### List export (get results)

After status is `completed`, fetch the processed output. **CSV** (default) or **JSON**.
```
GET https://app.machfive.io/api/v1/lists/{list_id}/export?format=csv
GET https://app.machfive.io/api/v1/lists/{list_id}/export?format=json
Authorization: Bearer {MACHFIVE_API_KEY}
```

- **format=csv** (default): Returns the processed CSV (same as UI download), with `Content-Disposition: attachment; filename="MachFive-{list_id}.csv"`.
- **format=json**: Returns `{ "leads": [ { "email": "...", "sequence": [ { "step": 1, "subject": "...", "body": "..." }, ... ] }, ... ] }`. Each lead may include optional `name`, `company`, `title` when present, e.g. `{ "email": "john@acme.com", "name": "John Smith", "company": "Acme Corp", "title": "VP Marketing", "sequence": [ ... ] }`.
- **409** if list is not yet completed (poll GET /lists/:id first). **404** if list not found or not in workspace.

**Batch flow:** POST generate-batch → 202 + list_id → poll GET /lists/:id until `processing_status === 'completed'` → GET /lists/:id/export?format=csv or json → return result to user.

## Lead Fields

Each lead must include a valid **`email`**; it is used to map the lead through processing and to match generated sequences back to the lead in exports (same as the app UI). All other fields are optional but improve personalization.

| Field | Required | Description |
|-------|----------|-------------|
| `email` | **Yes** | Lead's email address; used to map the lead through processing and in exports |
| `name` | No | Full name or first name (improves personalization) |
| `company` | No | Company name (improves personalization) |
| `title` | No | Job title (improves personalization) |
| `company_website` | No | Company URL for research |
| `linkedin_url` | No | LinkedIn profile for deeper personalization |

## Options

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `list_name` | string | Auto | Display name for this list in MachFive UI |
| `email_count` | number | 3 | Emails per lead (1-5) |
| `email_signature` | string | None | Signature appended to emails |
| `campaign_angle` | string | None | Context for personalization |
| `approved_ctas` | array | From campaign | CTAs to use (omit to use campaign defaults) |

## Limits

- **Single lead (sync):** Request can take 5–10 minutes; use a client timeout of at least 300s (5 min) or 600s (10 min).
- **Batch (async):** Returns 202 immediately; poll **GET /api/v1/lists/{list_id}** every 10–30s until `processing_status` is `completed` or `failed`. Workspaces have a concurrent batch limit; if you get **429**, retry later.
- **List lists:** Query param `limit` default 50, max 100; `offset` for pagination.

## Errors

| Code | Error | Description |
|------|-------|-------------|
| 400 | BAD_REQUEST | Invalid JSON, missing `lead`/`leads`, or missing/invalid lead `email`; or campaign has no vector store |
| 401 | UNAUTHORIZED | Invalid or missing API key |
| 402 | INSUFFICIENT_CREDITS | Out of credits |
| 403 | FORBIDDEN | Campaign not in your workspace |
| 404 | NOT_FOUND | Campaign or list doesn't exist |
| 409 | NOT_READY | Export called before list completed (poll GET /lists/:id first) |
| 429 | WORKSPACE_LIMIT | Too many concurrent batch jobs; try again later |

## Usage Examples

"Generate a cold email for the VP of Sales at Stripe"
"Create outreach sequences for these 10 leads"
"Write a 3-email sequence targeting marketing directors at SaaS companies"

## Pricing

- Free: 100 credits/month
- Starter: 2,000 credits/month
- Growth: 5,000 credits/month
- Enterprise: Custom credits/month
- 1 credit = 1 lead processed

Get started: https://machfive.io

---

## 中文说明

# MachFive - AI 冷邮件生成器

从潜在客户数据生成个性化的冷邮件序列。MachFive 使用 AI 调研潜在客户，并撰写独特、相关的外展邮件——而非套用模板。

## 设置

1. 在 https://app.machfive.io/settings 获取你的 API 密钥（Integrations → API Keys）
2. 在你的环境中设置 `MACHFIVE_API_KEY`

## Campaign ID

每个生成请求都需要在 URL 中提供 **campaign ID**：`/api/v1/campaigns/{campaign_id}/generate`（或 `/generate-batch`）。

- **如果用户尚未提供活动名称或 ID：** 调用 **GET /api/v1/campaigns**（见下文）列出其工作区中的活动，然后在执行生成前请用户按名称或 ID 选择一个。
- **如何手动获取：** https://app.machfive.io/campaigns → 打开某个活动 → 从 URL 或设置中复制 ID。
- **无默认值：** 此技能不会假定任何活动。用户（或代理配置）必须提供一个。如果用户提供了默认值，代理可以为该工作区存储一个默认 campaign ID（例如“在我的请求中使用活动 X”）。

## 端点

### 列出活动（在生成前发现）

列出工作区中的活动，以便代理在用户未提供名称或 ID 时询问应使用哪个活动。
```
GET https://app.machfive.io/api/v1/campaigns
Authorization: Bearer {MACHFIVE_API_KEY}
```
或使用 `X-API-Key: {MACHFIVE_API_KEY}` 请求头。

可选查询参数：`?q=search` 或 `?name=search` 按活动名称过滤。

**响应 (200)：**
```json
{
  "campaigns": [
    { "id": "cb1bbb14-e576-4d8f-a8f3-6fa929076fd8", "name": "SaaS Q1 Outreach", "created_at": "2025-01-15T12:00:00Z" },
    { "id": "a1b2c3d4-...", "name": "Enterprise Leads", "created_at": "2025-01-10T08:00:00Z" }
  ]
}
```
如果未给出活动名称或 ID，请先调用此接口，然后询问用户：“我应该使用哪个活动？[列出名称/ID]。”

### 单个潜在客户（同步）

为单个潜在客户生成一个邮件序列（每个客户 3–5 封邮件）。等待完成后直接返回序列。**该请求可能需要 3–5 分钟**（AI 调研 + 生成）；请使用至少 **300 秒（5 分钟）** 或 **600 秒（10 分钟）** 的客户端超时。不要使用 120 秒超时，否则响应会被截断。
```
POST https://app.machfive.io/api/v1/campaigns/{campaign_id}/generate
Authorization: Bearer {MACHFIVE_API_KEY}
Content-Type: application/json
```

或使用 `X-API-Key: {MACHFIVE_API_KEY}` 请求头。
```json
{
  "lead": {
    "name": "John Smith",
    "title": "VP of Marketing",
    "company": "Acme Corp",
    "email": "john@acme.com",
    "company_website": "https://acme.com",
    "linkedin_url": "https://linkedin.com/in/johnsmith"
  },
  "options": {
    "list_name": "Q1 Outreach",
    "email_count": 3,
    "email_signature": "Best,\nYour Name",
    "approved_ctas": ["Direct Meeting CTA", "Lead Magnet CTA"]
  }
}
```

**响应 (200)：**
```json
{
  "lead_id": "lead_xyz789",
  "list_id": "uuid",
  "sequence": [
    { "step": 1, "subject": "...", "body": "..." },
    { "step": 2, "subject": "...", "body": "..." },
    { "step": 3, "subject": "...", "body": "..." }
  ],
  "credits_remaining": 94
}
```

**恢复：** 响应中包含 `list_id`。如果请求超时或响应被截断，你仍可获取结果：调用 **GET /api/v1/lists/{list_id}** 确认状态，然后调用 **GET /api/v1/lists/{list_id}/export?format=json** 取回序列。

### 批量（异步）

为多个潜在客户生成邮件序列（一个列表；每个客户获得一个序列）。**立即返回**（202）并带有 `list_id`；处理在后台运行。要获取结果：轮询列表状态，然后调用导出。
```
POST https://app.machfive.io/api/v1/campaigns/{campaign_id}/generate-batch
Authorization: Bearer {MACHFIVE_API_KEY}
Content-Type: application/json
```

或使用 `X-API-Key: {MACHFIVE_API_KEY}` 请求头。
```json
{
  "leads": [
    { "name": "John Smith", "email": "john@acme.com", "company": "Acme Corp", "title": "VP Marketing" },
    { "name": "Jane Doe", "email": "jane@beta.com", "company": "Beta Inc", "title": "Director Sales" }
  ],
  "options": {
    "list_name": "Q1 Outreach Batch",
    "email_count": 3
  }
}
```

**响应 (202)：**
```json
{
  "list_id": "uuid",
  "status": "processing",
  "leads_count": 2,
  "message": "Batch accepted. Poll list status or open in UI."
}
```

### 列出潜在客户列表

列出工作区中的潜在客户列表。可选查询参数：`campaign_id`、`status`（`pending` | `processing` | `completed` | `failed`）、`limit`（默认 50，最大 100）、`offset`。
```
GET https://app.machfive.io/api/v1/lists
GET https://app.machfive.io/api/v1/lists?campaign_id={campaign_id}&status=completed&limit=20
Authorization: Bearer {MACHFIVE_API_KEY}
```

**响应 (200)：** `{ "lists": [ { "id", "campaign_id", "custom_name", "processing_status", "created_at", "completed_at" }, ... ] }`。按 `created_at` 降序排列。

### 列表状态（轮询）

轮询直到列表完成。使用来自 generate 或 generate-batch 的 `list_id`。
```
GET https://app.machfive.io/api/v1/lists/{list_id}
Authorization: Bearer {MACHFIVE_API_KEY}
```

**响应 (200)：** `id`、`campaign_id`、`custom_name`、`processing_status`（`pending` | `processing` | `completed` | `failed`）、`created_at`、`updated_at`。当 `processing_status === 'completed'` 时：`leads_count`、`emails_created`、`completed_at`。当 `failed` 时：`failed_at`。如果列表未找到或不在工作区中，返回 **404**。

每 10–30 秒轮询一次，直到 `processing_status === 'completed'` 或 `failed`。如果 `failed`，则无法导出该列表；请通过提交新的批次重试。

### 列表导出（获取结果）

状态变为 `completed` 后，获取处理后的输出。**CSV**（默认）或 **JSON**。
```
GET https://app.machfive.io/api/v1/lists/{list_id}/export?format=csv
GET https://app.machfive.io/api/v1/lists/{list_id}/export?format=json
Authorization: Bearer {MACHFIVE_API_KEY}
```

- **format=csv**（默认）：返回处理后的 CSV（与 UI 下载相同），带有 `Content-Disposition: attachment; filename="MachFive-{list_id}.csv"`。
- **format=json**：返回 `{ "leads": [ { "email": "...", "sequence": [ { "step": 1, "subject": "...", "body": "..." }, ... ] }, ... ] }`。每个潜在客户在存在时可包含可选的 `name`、`company`、`title`，例如 `{ "email": "john@acme.com", "name": "John Smith", "company": "Acme Corp", "title": "VP Marketing", "sequence": [ ... ] }`。
- 如果列表尚未完成，返回 **409**（请先轮询 GET /lists/:id）。如果列表未找到或不在工作区中，返回 **404**。

**批量流程：** POST generate-batch → 202 + list_id → 轮询 GET /lists/:id 直到 `processing_status === 'completed'` → GET /lists/:id/export?format=csv 或 json → 将结果返回给用户。

## 潜在客户字段

每个潜在客户必须包含有效的 **`email`**；它用于在处理过程中映射客户，并在导出时将生成的序列与客户匹配回来（与应用 UI 相同）。所有其他字段均为可选，但能提升个性化效果。

| 字段 | 是否必需 | 描述 |
|-------|----------|-------------|
| `email` | **是** | 潜在客户的电子邮箱地址；用于在处理过程中和导出时映射该客户 |
| `name` | 否 | 全名或名字（提升个性化效果） |
| `company` | 否 | 公司名称（提升个性化效果） |
| `title` | 否 | 职位（提升个性化效果） |
| `company_website` | 否 | 用于调研的公司 URL |
| `linkedin_url` | 否 | 用于深度个性化的 LinkedIn 资料 |

## 选项

| 选项 | 类型 | 默认值 | 描述 |
|--------|------|---------|-------------|
| `list_name` | string | Auto | 此列表在 MachFive UI 中的显示名称 |
| `email_count` | number | 3 | 每个客户的邮件数（1-5） |
| `email_signature` | string | None | 附加到邮件的签名 |
| `campaign_angle` | string | None | 用于个性化的上下文 |
| `approved_ctas` | array | From campaign | 要使用的 CTA（省略则使用活动默认值） |

## 限制

- **单个客户（同步）：** 请求可能需要 5–10 分钟；请使用至少 300 秒（5 分钟）或 600 秒（10 分钟）的客户端超时。
- **批量（异步）：** 立即返回 202；每 10–30 秒轮询一次 **GET /api/v1/lists/{list_id}**，直到 `processing_status` 为 `completed` 或 `failed`。工作区有并发批次限制；如果收到 **429**，请稍后重试。
- **列出列表：** 查询参数 `limit` 默认 50，最大 100；`offset` 用于分页。

## 错误

| 代码 | 错误 | 描述 |
|------|-------|-------------|
| 400 | BAD_REQUEST | JSON 无效、缺少 `lead`/`leads`，或客户 `email` 缺失/无效；或活动没有向量存储 |
| 401 | UNAUTHORIZED | API 密钥无效或缺失 |
| 402 | INSUFFICIENT_CREDITS | 额度不足 |
| 403 | FORBIDDEN | 活动不在你的工作区中 |
| 404 | NOT_FOUND | 活动或列表不存在 |
| 409 | NOT_READY | 在列表完成前调用了导出（请先轮询 GET /lists/:id） |
| 429 | WORKSPACE_LIMIT | 并发批次任务过多；请稍后重试 |

## 使用示例

“为 Stripe 的销售副总裁生成一封冷邮件”
“为这 10 个潜在客户创建外展序列”
“撰写一个针对 SaaS 公司营销总监的 3 封邮件序列”

## 定价

- 免费版：100 额度/月
- 入门版：2,000 额度/月
- 成长版：5,000 额度/月
- 企业版：自定义额度/月
- 1 额度 = 处理 1 个潜在客户

立即开始：https://machfive.io
