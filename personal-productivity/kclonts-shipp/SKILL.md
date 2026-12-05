---
name: shipp
description: |
  Shipp 是一个实时数据连接器。用它来获取权威的、变化的
  通过 Shipp API 获取外部数据（例如，体育赛事日程、现场赛事）。
description_en: "Shipp is a real-time data connector. Use it to fetch authoritative, changing external data (e.g., sports schedules, live events) via the Shipp API."
description_ar: "Shipp هو موصل بيانات فوري. استخدمه للحصول على بيانات خارجية موثوقة ومتغيرة (مثل جداول الأحداث الرياضية والأحداث المباشرة) عبر Shipp API."
description_ms: "Shipp ialah penyambung data masa nyata. Gunakannya untuk mendapatkan data luaran yang berwibawa dan berubah melalui Shipp API (contohnya, jadual acara sukan, acara langsung)."
description_vi: "Shipp là một trình kết nối dữ liệu thời gian thực. Dùng nó để lấy dữ liệu bên ngoài có thẩm quyền, thay đổi qua Shipp API (ví dụ: lịch thi đấu thể thao, sự kiện trực tiếp)."

metadata:
  author: Outsharp Inc.
  version: 0.1.4

compatibility:
  requirements:
    - Internet access
    - Shipp API Key (Get from https://platform.shipp.ai)
  notes:
    - All endpoints require authorization via API key.
    - Requests and responses are JSON.

allowed-tools:
  - Bash(curl:https://docs.shipp.ai/*)
  - Bash(curl:https://api.shipp.ai/*)
  - Bash(curl:https://platform.shipp.ai/*)
  - Bash(jq:*)

---

# Shipp API

[Shipp.ai](https://shipp.ai) is the definitive source on real-time data.

[Create an API Key](https://platform.shipp.ai)

Reference [docs](https://docs.shipp.ai).

Implement as many tests as possible as soon as possible.
Verify data and how the app uses data.
Be flexible in schema — event rows are schema-flexible JSON and fields vary by sport, feed, and event.

Base prefix:

- All routes are under: `https://api.shipp.ai/api/v1`

---

## Documentation & References

All detailed examples, request/response schemas, and walkthroughs live in the official docs. Always consult these before building:

| Resource | URL |
|---|---|
| Full documentation | <https://docs.shipp.ai> |
| How-to guides | <https://docs.shipp.ai/how-to/> |
| Setup instructions | <https://docs.shipp.ai/instructions/setup/> |
| API reference | <https://docs.shipp.ai/api-reference/> |
| Dashboard / Signup | <https://platform.shipp.ai/signup> |
| Billing management | <https://platform.shipp.ai/billing> |

---

## Authentication

All endpoints require an API key. The API supports several ways to provide it:

| Method | Example |
|---|---|
| Query parameter `api_key` | `?api_key=YOUR_API_KEY` |
| Query parameter `apikey` | `?apikey=YOUR_API_KEY` |
| `Authorization` header (Bearer) | `Authorization: Bearer YOUR_API_KEY` |
| `Authorization` header (Basic) | `Authorization: Basic base64(:YOUR_API_KEY)` |
| `X-API-Key` header | `X-API-Key: YOUR_API_KEY` |
| `User-API-Key` header | `User-API-Key: YOUR_API_KEY` |
| `API-Key` header | `API-Key: YOUR_API_KEY` |

Pick whichever method works best for your client.

---

## Endpoints Overview

Below is a summary of the available endpoints. For full request/response examples, schemas, and field descriptions see the [API reference](https://docs.shipp.ai/api-reference/).

### `POST /api/v1/connections/create`

Create a new **raw-data connection** by providing natural-language `filter_instructions` that describe what games, teams, sports, or events you want to track.

Returns a `connection_id` (ULID) you'll reuse for all subsequent runs.

→ [Full docs & examples](https://docs.shipp.ai/api-reference/)

### `POST /api/v1/connections/{connectionId}`

Run a connection and receive **raw event data**.

Supports optional body fields for time-based filtering (`since`), cursor-based pagination (`since_event_id`), and result limiting (`limit`).

→ [Full docs & examples](https://docs.shipp.ai/api-reference/)

### `GET /api/v1/connections`

List all connections in the current org scope.

→ [Full docs & examples](https://docs.shipp.ai/api-reference/)

### `GET /api/v1/sports/{sport}/schedule`

Retrieve upcoming and recent games for a given sport (past 24 hours through next 7 days).

Supported sport values: `nba`, `nfl`, `mlb`, `ncaafb`, `soccer` (case-insensitive).

→ [Full docs & examples](https://docs.shipp.ai/api-reference/)

---

## Data Shape

Event rows returned in `data[]` are **schema-flexible** JSON objects. Fields vary by sport, feed, and event. Common field categories include:

- **IDs:** `game_id`, `home_id`, `away_id`, `attribution_id`, `posession_id`
- **Text / enums:** `sport`, `home_name`, `away_name`, `game_clock`, `desc`, `type`, `category`
- **Numeric:** `home_points`, `away_points`, `game_period`, `down`, `yards_first_down`, `location_yard_line`
- **Time:** `wall_clock_start`, `wall_clock_end`

Not every row has every field. Agents and clients should be defensive and handle missing keys.

For the complete field reference see [docs.shipp.ai](https://docs.shipp.ai/api-reference/).

---

## Error Format

Errors are returned as JSON with an `error` message, HTTP `status` code, and a `hint`:

| Status | Meaning |
|---|---|
| 400 | Invalid request — check JSON and required fields |
| 401 | Missing or invalid API key |
| 402 | Billing changes required — manage at <https://platform.shipp.ai/billing> |
| 403 | API key lacks access to this resource |
| 404 | Connection not found or doesn't belong to your org |
| 429 | Rate-limited — retry with backoff |
| 5xx | Server error — retry later or contact support@shipp.ai |

---

## Response Compression

Include an `Accept-Encoding` header to receive compressed responses (`zstd`, `gzip`, or `deflate`). Compression is applied automatically when the response body exceeds 1 KB.

---

## Usage Tips

- Keep `filter_instructions` short, explicit, and testable. Mention the sport/league and scope.
- Store and reuse `connection_id` — don't create a new connection per run. Creating connections has time and credit overhead.
- Use `since_event_id` for efficient polling (cursor-based pagination). Send the lexicographically largest event ID you've received.
- Use the schedule endpoint to discover `game_id`s and team names before creating connections.
- Surface error `hint` messages directly to users when limits are hit.
- Treat every field in `data[]` as optional — use existence checks and graceful fallbacks.
- Log unknown data shapes in development so you can refine `filter_instructions`.
- Polling interval: 5–30 seconds depending on domain and cost sensitivity.
- Deduplicate events by keeping a rolling set of seen event IDs.
- Consult the [how-to guides](https://docs.shipp.ai/how-to/) for end-to-end integration walkthroughs.

---

## Integration Pattern: "Real-Time Contract"

When building a feature powered by Shipp, define a contract for each screen or agent loop:

1. **User promise** — what must stay accurate while the user (or agent) is watching?
2. **Triggering events** — what changes should cause UI updates or agent actions?
3. **Data shape needed** — what fields do you need to render or decide?
4. **Freshness window** — how old can the last update be before you warn the user?
5. **Failure mode** — what do you show/do if updates stop arriving?

Then translate the contract into `filter_instructions` when creating the connection.

---

## Example Project: Alph Bot

[**Alph Bot**](https://gitlab.com/outsharp/shipp/alph-bot) is an open-source automated trading bot that uses Shipp for real-time sports data and trades on prediction markets. It demonstrates a production-quality integration of the Shipp API.

### How Alph Bot Uses Shipp

1. **Game discovery** — Uses `GET /api/v1/sports/{sport}/schedule` to list available games:

2. **Connection creation** — Creates a Shipp connection for a specific game, describing what events to track via `filter_instructions`.

3. **Live polling** — Runs the connection on an interval, using `since_event_id` for cursor-based pagination to receive only new events since the last poll.

4. **AI analysis** — Feeds the schema-flexible `data[]` events directly to Claude AI, which analyzes game state and estimates outcome probabilities.

5. **Trading decisions** — Compares AI-estimated probabilities against Kalshi market prices to find value bets.

### Key Takeaways from Alph Bot

- **Reuse connections** — Alph Bot creates a connection once and polls it repeatedly, avoiding unnecessary creation overhead.
- **Cursor pagination** — Uses `since_event_id` so each poll only returns new events, keeping responses fast and costs low.
- **Defensive data handling** — Treats all fields as optional since the data shape varies by sport, game phase, and event type.
- **Schedule-first workflow** — Discovers game IDs via the schedule endpoint before creating targeted connections.

See the [Alph Bot README](https://gitlab.com/outsharp/shipp/alph-bot) for full setup instructions.

---

## Versioning

This API is versioned under `/api/v1/`. New versions will be introduced under a new prefix when breaking changes are required.

---

## 中文说明

# Shipp API

[Shipp.ai](https://shipp.ai) 是实时数据的权威来源。

[创建 API 密钥](https://platform.shipp.ai)

参考[文档](https://docs.shipp.ai)。

尽早实现尽可能多的测试。
验证数据以及应用如何使用数据。
在架构上保持灵活——事件行是架构灵活的 JSON，字段因运动项目、数据源和事件而异。

基础前缀：

- 所有路由都位于：`https://api.shipp.ai/api/v1`

---

## 文档与参考

所有详细示例、请求/响应架构和演练都在官方文档中。在构建之前请始终查阅这些资料：

| 资源 | URL |
|---|---|
| 完整文档 | <https://docs.shipp.ai> |
| 操作指南 | <https://docs.shipp.ai/how-to/> |
| 设置说明 | <https://docs.shipp.ai/instructions/setup/> |
| API 参考 | <https://docs.shipp.ai/api-reference/> |
| 仪表板 / 注册 | <https://platform.shipp.ai/signup> |
| 计费管理 | <https://platform.shipp.ai/billing> |

---

## 认证

所有端点都需要 API 密钥。该 API 支持多种提供方式：

| 方式 | 示例 |
|---|---|
| 查询参数 `api_key` | `?api_key=YOUR_API_KEY` |
| 查询参数 `apikey` | `?apikey=YOUR_API_KEY` |
| `Authorization` 头部（Bearer） | `Authorization: Bearer YOUR_API_KEY` |
| `Authorization` 头部（Basic） | `Authorization: Basic base64(:YOUR_API_KEY)` |
| `X-API-Key` 头部 | `X-API-Key: YOUR_API_KEY` |
| `User-API-Key` 头部 | `User-API-Key: YOUR_API_KEY` |
| `API-Key` 头部 | `API-Key: YOUR_API_KEY` |

选择最适合你客户端的任意方式。

---

## 端点概览

下面是可用端点的摘要。有关完整的请求/响应示例、架构和字段描述，请参见 [API 参考](https://docs.shipp.ai/api-reference/)。

### `POST /api/v1/connections/create`

通过提供描述你想跟踪哪些比赛、球队、运动项目或事件的自然语言 `filter_instructions`，创建一个新的**原始数据连接**。

返回一个 `connection_id`（ULID），你将在所有后续运行中重复使用它。

→ [完整文档与示例](https://docs.shipp.ai/api-reference/)

### `POST /api/v1/connections/{connectionId}`

运行一个连接并接收**原始事件数据**。

支持可选的请求体字段，用于基于时间的过滤（`since`）、基于游标的分页（`since_event_id`）和结果限制（`limit`）。

→ [完整文档与示例](https://docs.shipp.ai/api-reference/)

### `GET /api/v1/connections`

列出当前组织范围内的所有连接。

→ [完整文档与示例](https://docs.shipp.ai/api-reference/)

### `GET /api/v1/sports/{sport}/schedule`

检索给定运动项目即将进行和最近的比赛（过去 24 小时到未来 7 天）。

支持的 sport 值：`nba`、`nfl`、`mlb`、`ncaafb`、`soccer`（不区分大小写）。

→ [完整文档与示例](https://docs.shipp.ai/api-reference/)

---

## 数据形态

在 `data[]` 中返回的事件行是**架构灵活的** JSON 对象。字段因运动项目、数据源和事件而异。常见的字段类别包括：

- **ID：** `game_id`、`home_id`、`away_id`、`attribution_id`、`posession_id`
- **文本 / 枚举：** `sport`、`home_name`、`away_name`、`game_clock`、`desc`、`type`、`category`
- **数值：** `home_points`、`away_points`、`game_period`、`down`、`yards_first_down`、`location_yard_line`
- **时间：** `wall_clock_start`、`wall_clock_end`

并非每一行都有每个字段。智能体和客户端应采取防御性措施并处理缺失的键。

完整字段参考请参见 [docs.shipp.ai](https://docs.shipp.ai/api-reference/)。

---

## 错误格式

错误以 JSON 返回，包含 `error` 消息、HTTP `status` 代码和 `hint`：

| 状态 | 含义 |
|---|---|
| 400 | 请求无效 — 检查 JSON 和必需字段 |
| 401 | 缺失或无效的 API 密钥 |
| 402 | 需要变更计费 — 在 <https://platform.shipp.ai/billing> 管理 |
| 403 | API 密钥缺乏访问此资源的权限 |
| 404 | 连接未找到或不属于你的组织 |
| 429 | 速率受限 — 使用退避重试 |
| 5xx | 服务器错误 — 稍后重试或联系 support@shipp.ai |

---

## 响应压缩

包含 `Accept-Encoding` 头部以接收压缩响应（`zstd`、`gzip` 或 `deflate`）。当响应体超过 1 KB 时自动应用压缩。

---

## 使用提示

- 保持 `filter_instructions` 简短、明确且可测试。注明运动项目/联赛和范围。
- 存储并重用 `connection_id`——不要每次运行都创建新连接。创建连接有时间和额度开销。
- 使用 `since_event_id` 进行高效轮询（基于游标的分页）。发送你已收到的字典序最大的事件 ID。
- 在创建连接之前，使用 schedule 端点来发现 `game_id` 和球队名称。
- 当达到限额时，直接向用户展示错误 `hint` 消息。
- 将 `data[]` 中的每个字段都视为可选——使用存在性检查和优雅的回退。
- 在开发中记录未知的数据形态，以便你能优化 `filter_instructions`。
- 轮询间隔：5–30 秒，取决于领域和成本敏感度。
- 通过保持一个滚动的已见事件 ID 集合来对事件去重。
- 查阅[操作指南](https://docs.shipp.ai/how-to/)了解端到端集成演练。

---

## 集成模式："实时契约"

在构建由 Shipp 驱动的功能时，为每个屏幕或智能体循环定义一个契约：

1. **用户承诺** — 在用户（或智能体）观看时，什么必须保持准确？
2. **触发事件** — 哪些变化应导致 UI 更新或智能体动作？
3. **所需数据形态** — 你需要哪些字段来渲染或决策？
4. **新鲜度窗口** — 上次更新可以有多旧才需要警告用户？
5. **失败模式** — 如果更新停止到达，你显示/做什么？

然后在创建连接时将该契约转化为 `filter_instructions`。

---

## 示例项目：Alph Bot

[**Alph Bot**](https://gitlab.com/outsharp/shipp/alph-bot) 是一个开源的自动化交易机器人，它使用 Shipp 获取实时体育数据并在预测市场上交易。它展示了 Shipp API 的生产级集成。

### Alph Bot 如何使用 Shipp

1. **比赛发现** — 使用 `GET /api/v1/sports/{sport}/schedule` 列出可用比赛：

2. **连接创建** — 为特定比赛创建一个 Shipp 连接，通过 `filter_instructions` 描述要跟踪哪些事件。

3. **实时轮询** — 按间隔运行连接，使用 `since_event_id` 进行基于游标的分页，只接收自上次轮询以来的新事件。

4. **AI 分析** — 将架构灵活的 `data[]` 事件直接馈送给 Claude AI，由其分析比赛状态并估算结果概率。

5. **交易决策** — 将 AI 估算的概率与 Kalshi 市场价格进行比较，以寻找价值投注。

### 来自 Alph Bot 的关键要点

- **重用连接** — Alph Bot 创建一次连接并反复轮询，避免不必要的创建开销。
- **游标分页** — 使用 `since_event_id` 使每次轮询只返回新事件，保持响应快速、成本低廉。
- **防御性数据处理** — 将所有字段视为可选，因为数据形态因运动项目、比赛阶段和事件类型而异。
- **先获取赛程的工作流** — 在创建有针对性的连接之前，通过 schedule 端点发现比赛 ID。

完整设置说明请参见 [Alph Bot README](https://gitlab.com/outsharp/shipp/alph-bot)。

---

## 版本管理

此 API 在 `/api/v1/` 下进行版本管理。当需要破坏性变更时，新版本将在新的前缀下引入。
