---
name: log-dive
description: |
  跨 Loki、Elasticsearch 和 CloudWatch 的统一日志搜索。
  自然语言查询转换为 LogQL、ES DSL 或 CloudWatch 过滤器模式。
  只读。切勿修改或删除日志。
description_en: "Unified log search across Loki, Elasticsearch, and CloudWatch. Natural language queries are translated into LogQL, ES DSL, or CloudWatch filter patterns. Read-only. Never modify or delete logs."
description_ar: "بحث موحّد في السجلات عبر Loki و Elasticsearch وCloudWatch. تُحوَّل استعلامات اللغة الطبيعية إلى LogQL أو ES DSL أو أنماط مرشحات CloudWatch. للقراءة فقط. لا تعدّل السجلات أو تحذفها أبدًا."
description_ms: "Carian log bersepadu merentas Loki, Elasticsearch dan CloudWatch. Pertanyaan bahasa semula jadi ditukar kepada LogQL, ES DSL atau corak penapis CloudWatch. Baca sahaja. Jangan sekali-kali mengubah atau memadam log."
description_vi: "Tìm kiếm nhật ký thống nhất trên Loki, Elasticsearch và CloudWatch. Truy vấn ngôn ngữ tự nhiên được chuyển thành LogQL, ES DSL hoặc mẫu bộ lọc CloudWatch. Chỉ đọc. Tuyệt đối không sửa đổi hoặc xóa nhật ký."
version: 0.1.1
author: Anvil AI
tags: [logs, observability, loki, elasticsearch, cloudwatch, incident-response, sre, discord, discord-v2]
---

# Log Dive — Unified Log Search 🤿

Search logs across **Loki**, **Elasticsearch/OpenSearch**, and **AWS CloudWatch** from a single interface. Ask in plain English; the skill translates to the right query language.

> **⚠️ Sensitive Data Warning:** Logs frequently contain PII, secrets, tokens, passwords, and other sensitive data. Never cache, store, or repeat raw log content beyond the current conversation. Treat all log output as confidential.

## Activation

This skill activates when the user mentions:
- "search logs", "find in logs", "log search", "check the logs"
- "Loki", "LogQL", "logcli"
- "Elasticsearch logs", "Kibana", "OpenSearch"
- "CloudWatch logs", "AWS logs", "log groups"
- "error logs", "find errors", "what happened in [service]"
- "tail logs", "follow logs", "live logs"
- "log backends", "which log sources", "log indices", "log labels"
- Incident triage involving log analysis
- "log-dive" explicitly

## Permissions

```yaml
permissions:
  exec: true          # Required to run backend scripts
  read: true          # Read script files
  write: false        # Never writes files — logs may contain secrets
  network: true       # Queries remote log backends
```

## Example Prompts

1. "Find error logs from the checkout service in the last 30 minutes"
2. "Search for timeout exceptions across all services"
3. "What log backends do I have configured?"
4. "List available log indices in Elasticsearch"
5. "Show me the labels available in Loki"
6. "Tail the payment-service logs"
7. "Find all 5xx errors in CloudWatch for api-gateway"
8. "Correlate errors between user-service and payment-service"
9. "What happened in production between 2pm and 3pm today?"

## Backend Configuration

Each backend uses environment variables. Users may have one, two, or all three configured.

### Loki
| Variable | Required | Description |
|----------|----------|-------------|
| `LOKI_ADDR` | Yes | Loki server URL (e.g., `http://loki.internal:3100`) |
| `LOKI_TOKEN` | No | Bearer token for authentication |
| `LOKI_TENANT_ID` | No | Multi-tenant header (`X-Scope-OrgID`) |

### Elasticsearch / OpenSearch
| Variable | Required | Description |
|----------|----------|-------------|
| `ELASTICSEARCH_URL` | Yes | Base URL (e.g., `https://es.internal:9200`) |
| `ELASTICSEARCH_TOKEN` | No | `Basic <base64>` or `Bearer <token>` for auth |

### AWS CloudWatch Logs
| Variable | Required | Description |
|----------|----------|-------------|
| `AWS_PROFILE` or `AWS_ACCESS_KEY_ID` | Yes | Standard AWS credentials |
| `AWS_REGION` | Yes | AWS region for CloudWatch |

## Agent Workflow

Follow this sequence:

### Step 1: Check Backends

Run the backends check to see what's configured:

```bash
bash <skill_dir>/scripts/log-dive.sh backends
```

Parse the JSON output. If no backends are configured, tell the user which environment variables to set.

### Step 2: Translate the User's Query

This is the critical step. Convert the user's natural language request into the appropriate backend-specific query. Use the query language reference below.

**For ALL backends, pass the query through the dispatcher:**

```bash
# Search across all configured backends
bash <skill_dir>/scripts/log-dive.sh search --query '<QUERY>' [OPTIONS]

# Search a specific backend
bash <skill_dir>/scripts/log-dive.sh search --backend loki --query '{app="checkout"} |= "error"' --since 30m --limit 200

bash <skill_dir>/scripts/log-dive.sh search --backend elasticsearch --query '{"query":{"bool":{"must":[{"match":{"message":"error"}},{"match":{"service":"checkout"}}]}}}' --index 'app-logs-*' --since 30m --limit 200

bash <skill_dir>/scripts/log-dive.sh search --backend cloudwatch --query '"ERROR" "checkout"' --log-group '/ecs/checkout-service' --since 30m --limit 200
```

### Step 3: List Available Targets

Before searching, you may need to discover what's available:

```bash
# Loki: list labels and label values
bash <skill_dir>/scripts/log-dive.sh labels --backend loki
bash <skill_dir>/scripts/log-dive.sh labels --backend loki --label app

# Elasticsearch: list indices
bash <skill_dir>/scripts/log-dive.sh indices --backend elasticsearch

# CloudWatch: list log groups
bash <skill_dir>/scripts/log-dive.sh indices --backend cloudwatch
```

### Step 4: Tail Logs (Live Follow)

```bash
bash <skill_dir>/scripts/log-dive.sh tail --backend loki --query '{app="checkout"}'
bash <skill_dir>/scripts/log-dive.sh tail --backend cloudwatch --log-group '/ecs/checkout-service'
```

Tail runs for a limited time (default 30s) and streams results.

### Step 5: Analyze Results

After receiving log output, you MUST:

1. **Identify unique error types** — group similar errors, count occurrences
2. **Find the root cause** — look for the earliest error, trace dependency chains
3. **Correlate across services** — if errors in service A mention service B, note the dependency
4. **Build a timeline** — order events chronologically
5. **Summarize actionably** — "The checkout service started returning 500s at 14:23 because the database connection pool was exhausted (max 10 connections, 10 in use). The pool exhaustion was triggered by a slow query in the inventory service."

**NEVER dump raw log output to the user.** Always summarize, extract patterns, and present structured findings.

### Discord v2 Delivery Mode (OpenClaw v2026.2.14+)

When the conversation is happening in a Discord channel:

- Send a compact incident summary first (backend, query intent, top error types, root-cause hypothesis), then ask if the user wants full detail.
- Keep the first response under ~1200 characters and avoid dumping raw log lines in the first message.
- If Discord components are available, include quick actions:
  - `Show Error Timeline`
  - `Show Top Error Patterns`
  - `Run Related Service Query`
- If components are not available, provide the same follow-ups as a numbered list.
- Prefer short follow-up chunks (<=15 lines per message) when sharing timelines or grouped findings.

## Query Language Reference

### LogQL (Loki)

LogQL has two parts: a stream selector and a filter pipeline.

**Stream selectors:**
```
{app="myapp"}                          # exact match
{namespace="prod", app=~"api-.*"}      # regex match
{app!="debug"}                         # negative match
```

**Filter pipeline (chained after selector):**
```
{app="myapp"} |= "error"              # line contains "error"
{app="myapp"} != "healthcheck"         # line does NOT contain
{app="myapp"} |~ "error|warn"          # regex match on line
{app="myapp"} !~ "DEBUG|TRACE"         # negative regex
```

**Structured metadata (parsed logs):**
```
{app="myapp"} | json                   # parse JSON logs
{app="myapp"} | json | status >= 500   # filter by parsed field
{app="myapp"} | logfmt                 # parse logfmt
{app="myapp"} | regexp `(?P<ip>\d+\.\d+\.\d+\.\d+)` # regex extract
```

**Common patterns:**
- Errors in service: `{app="checkout"} |= "error" | json | level="error"`
- HTTP 5xx: `{app="api"} | json | status >= 500`
- Slow requests: `{app="api"} | json | duration > 5s`
- Stack traces: `{app="myapp"} |= "Exception" |= "at "`

### Elasticsearch Query DSL

**Simple match:**
```json
{"query": {"match": {"message": "error"}}}
```

**Boolean query (AND/OR):**
```json
{
  "query": {
    "bool": {
      "must": [
        {"match": {"message": "error"}},
        {"match": {"service.name": "checkout"}}
      ],
      "must_not": [
        {"match": {"message": "healthcheck"}}
      ]
    }
  },
  "sort": [{"@timestamp": "desc"}],
  "size": 200
}
```

**Time range filter:**
```json
{
  "query": {
    "bool": {
      "must": [{"match": {"message": "timeout"}}],
      "filter": [
        {"range": {"@timestamp": {"gte": "now-30m", "lte": "now"}}}
      ]
    }
  }
}
```

**Wildcard / regex:**
```json
{"query": {"regexp": {"message": "error.*timeout"}}}
```

**Common patterns:**
- Errors in service: `{"query":{"bool":{"must":[{"match":{"message":"error"}},{"match":{"service.name":"checkout"}}]}}}`
- HTTP 5xx: `{"query":{"range":{"http.status_code":{"gte":500}}}}`
- Aggregate by field: Use `"aggs"` — but prefer simple queries for agent use

### CloudWatch Filter Patterns

**Simple text match:**
```
"ERROR"                              # contains ERROR
"ERROR" "checkout"                   # contains ERROR AND checkout
```

**JSON filter patterns:**
```
{ $.level = "error" }               # JSON field match
{ $.statusCode >= 500 }             # numeric comparison
{ $.duration > 5000 }               # duration threshold
{ $.level = "error" && $.service = "checkout" }  # compound
```

**Negation and wildcards:**
```
?"ERROR" ?"timeout"                  # ERROR OR timeout (any term)
-"healthcheck"                       # does NOT contain (use with other terms)
```

**Common patterns:**
- Errors: `"ERROR"`
- Errors in service: `{ $.level = "error" && $.service = "checkout" }`
- HTTP 5xx: `{ $.statusCode >= 500 }`
- Exceptions: `"Exception" "at "`

## Output Format

When presenting search results, use this structure:

```markdown
## Log Search Results

**Backend:** Loki | **Query:** `{app="checkout"} |= "error"`
**Time range:** Last 30 minutes | **Results:** 47 entries

### Error Summary

| Error Type | Count | First Seen | Last Seen | Service |
|-----------|-------|------------|-----------|---------|
| NullPointerException | 23 | 14:02:31 | 14:28:45 | checkout |
| ConnectionTimeout | 18 | 14:05:12 | 14:29:01 | checkout → db |
| HTTP 503 | 6 | 14:06:00 | 14:27:33 | checkout → payment |

### Root Cause Analysis

1. **14:02:31** — First `NullPointerException` in checkout service...
2. **14:05:12** — Database connection timeouts begin...

### Recommended Actions

- [ ] Check database connection pool settings
- [ ] Review recent deployments to checkout service

---
*Powered by Anvil AI 🤿*
```

## Common Workflows

### Incident Triage
1. Check backends → search for errors in affected service → search upstream/downstream services → correlate → build timeline → recommend actions.

### Performance Investigation
1. Search for slow requests (`duration > 5s`) → identify common patterns → check for database slow queries → check for external service timeouts.

### Deployment Verification
1. Search for errors in the deployed service since deploy time → compare error rate with pre-deploy period → flag new error types.

## Limitations

- **Read-only:** This skill can only search and read logs. It cannot delete, modify, or create log entries.
- **Output size:** Default limit is 200 entries. Log output is pre-filtered to reduce token consumption. For larger investigations, use multiple targeted queries rather than one broad query.
- **Network access:** Log backends must be reachable from the machine running OpenClaw.
- **No streaming aggregation:** For complex aggregations (percentiles, rates), consider using your backend's native UI (Grafana, Kibana, CloudWatch Insights).

## Troubleshooting

| Error | Cause | Fix |
|-------|-------|-----|
| "No backends configured" | No env vars set | Set `LOKI_ADDR`, `ELASTICSEARCH_URL`, or configure AWS CLI |
| "logcli not found" | logcli not installed | Install from https://grafana.com/docs/loki/latest/tools/logcli/ |
| "aws: command not found" | AWS CLI not installed | Install from https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html |
| "curl: command not found" | curl not installed | `apt install curl` or `brew install curl` |
| "jq: command not found" | jq not installed | `apt install jq` or `brew install jq` |
| "connection refused" | Backend unreachable | Check URL, VPN, firewall rules |
| "401 Unauthorized" | Bad credentials | Check `LOKI_TOKEN`, `ELASTICSEARCH_TOKEN`, or AWS credentials |

---
*Powered by Anvil AI 🤿*

---

## 中文说明

# Log Dive —— 统一日志搜索 🤿

通过单一界面在 **Loki**、**Elasticsearch/OpenSearch** 和 **AWS CloudWatch** 之间搜索日志。用平实的自然语言提问；该技能会将其转换为正确的查询语言。

> **⚠️ 敏感数据警告：** 日志中经常包含 PII、机密、令牌、密码及其他敏感数据。切勿在当前对话之外缓存、存储或重复原始日志内容。请将所有日志输出视为机密。

## 激活

当用户提到以下内容时，本技能会被激活：
- "search logs"、"find in logs"、"log search"、"check the logs"
- "Loki"、"LogQL"、"logcli"
- "Elasticsearch logs"、"Kibana"、"OpenSearch"
- "CloudWatch logs"、"AWS logs"、"log groups"
- "error logs"、"find errors"、"what happened in [service]"
- "tail logs"、"follow logs"、"live logs"
- "log backends"、"which log sources"、"log indices"、"log labels"
- 涉及日志分析的事件分诊
- 明确提及 "log-dive"

## 权限

```yaml
permissions:
  exec: true          # Required to run backend scripts
  read: true          # Read script files
  write: false        # Never writes files — logs may contain secrets
  network: true       # Queries remote log backends
```

## 示例提示

1. "Find error logs from the checkout service in the last 30 minutes"
2. "Search for timeout exceptions across all services"
3. "What log backends do I have configured?"
4. "List available log indices in Elasticsearch"
5. "Show me the labels available in Loki"
6. "Tail the payment-service logs"
7. "Find all 5xx errors in CloudWatch for api-gateway"
8. "Correlate errors between user-service and payment-service"
9. "What happened in production between 2pm and 3pm today?"

## 后端配置

每个后端都使用环境变量。用户可能配置了其中一个、两个或全部三个。

### Loki
| 变量 | 是否必需 | 描述 |
|----------|----------|-------------|
| `LOKI_ADDR` | 是 | Loki 服务器 URL（例如 `http://loki.internal:3100`） |
| `LOKI_TOKEN` | 否 | 用于身份验证的 Bearer 令牌 |
| `LOKI_TENANT_ID` | 否 | 多租户头（`X-Scope-OrgID`） |

### Elasticsearch / OpenSearch
| 变量 | 是否必需 | 描述 |
|----------|----------|-------------|
| `ELASTICSEARCH_URL` | 是 | 基础 URL（例如 `https://es.internal:9200`） |
| `ELASTICSEARCH_TOKEN` | 否 | 用于认证的 `Basic <base64>` 或 `Bearer <token>` |

### AWS CloudWatch Logs
| 变量 | 是否必需 | 描述 |
|----------|----------|-------------|
| `AWS_PROFILE` 或 `AWS_ACCESS_KEY_ID` | 是 | 标准 AWS 凭据 |
| `AWS_REGION` | 是 | CloudWatch 的 AWS 区域 |

## 代理工作流

请按以下顺序执行：

### 第 1 步：检查后端

运行后端检查以查看已配置的内容：

```bash
bash <skill_dir>/scripts/log-dive.sh backends
```

解析 JSON 输出。如果没有配置任何后端，告诉用户需要设置哪些环境变量。

### 第 2 步：转换用户的查询

这是关键步骤。将用户的自然语言请求转换为相应的后端专用查询。使用下方的查询语言参考。

**对于所有后端，都通过调度器传递查询：**

```bash
# Search across all configured backends
bash <skill_dir>/scripts/log-dive.sh search --query '<QUERY>' [OPTIONS]

# Search a specific backend
bash <skill_dir>/scripts/log-dive.sh search --backend loki --query '{app="checkout"} |= "error"' --since 30m --limit 200

bash <skill_dir>/scripts/log-dive.sh search --backend elasticsearch --query '{"query":{"bool":{"must":[{"match":{"message":"error"}},{"match":{"service":"checkout"}}]}}}' --index 'app-logs-*' --since 30m --limit 200

bash <skill_dir>/scripts/log-dive.sh search --backend cloudwatch --query '"ERROR" "checkout"' --log-group '/ecs/checkout-service' --since 30m --limit 200
```

### 第 3 步：列出可用目标

在搜索之前，你可能需要先发现有哪些可用项：

```bash
# Loki: list labels and label values
bash <skill_dir>/scripts/log-dive.sh labels --backend loki
bash <skill_dir>/scripts/log-dive.sh labels --backend loki --label app

# Elasticsearch: list indices
bash <skill_dir>/scripts/log-dive.sh indices --backend elasticsearch

# CloudWatch: list log groups
bash <skill_dir>/scripts/log-dive.sh indices --backend cloudwatch
```

### 第 4 步：跟踪日志（实时跟随）

```bash
bash <skill_dir>/scripts/log-dive.sh tail --backend loki --query '{app="checkout"}'
bash <skill_dir>/scripts/log-dive.sh tail --backend cloudwatch --log-group '/ecs/checkout-service'
```

Tail 运行有限的时长（默认 30 秒）并流式返回结果。

### 第 5 步：分析结果

收到日志输出后，你必须：

1. **识别唯一的错误类型** —— 对相似错误分组，统计出现次数
2. **找出根本原因** —— 查找最早的错误，追踪依赖链
3. **跨服务关联** —— 如果服务 A 的错误提及服务 B，则记录该依赖关系
4. **构建时间线** —— 按时间顺序排列事件
5. **给出可操作的总结** —— "checkout 服务在 14:23 开始返回 500，因为数据库连接池被耗尽（最多 10 个连接，10 个正在使用）。连接池耗尽是由 inventory 服务中的一个慢查询触发的。"

**切勿向用户倾倒原始日志输出。** 始终进行总结、提取模式并呈现结构化的发现。

### Discord v2 投递模式（OpenClaw v2026.2.14+）

当对话发生在 Discord 频道中时：

- 先发送一份简洁的事件摘要（后端、查询意图、主要错误类型、根因假设），然后询问用户是否需要完整详情。
- 第一条回复保持在约 1200 个字符以内，避免在首条消息中倾倒原始日志行。
- 如果 Discord 组件可用，包含快捷操作：
  - `Show Error Timeline`
  - `Show Top Error Patterns`
  - `Run Related Service Query`
- 如果组件不可用，以编号列表的形式提供相同的后续选项。
- 在分享时间线或分组发现时，优先使用较短的后续分块（每条消息 <=15 行）。

## 查询语言参考

### LogQL (Loki)

LogQL 包含两部分：流选择器和过滤管道。

**流选择器：**
```
{app="myapp"}                          # exact match
{namespace="prod", app=~"api-.*"}      # regex match
{app!="debug"}                         # negative match
```

**过滤管道（链接在选择器之后）：**
```
{app="myapp"} |= "error"              # line contains "error"
{app="myapp"} != "healthcheck"         # line does NOT contain
{app="myapp"} |~ "error|warn"          # regex match on line
{app="myapp"} !~ "DEBUG|TRACE"         # negative regex
```

**结构化元数据（已解析的日志）：**
```
{app="myapp"} | json                   # parse JSON logs
{app="myapp"} | json | status >= 500   # filter by parsed field
{app="myapp"} | logfmt                 # parse logfmt
{app="myapp"} | regexp `(?P<ip>\d+\.\d+\.\d+\.\d+)` # regex extract
```

**常见模式：**
- 服务中的错误：`{app="checkout"} |= "error" | json | level="error"`
- HTTP 5xx：`{app="api"} | json | status >= 500`
- 慢请求：`{app="api"} | json | duration > 5s`
- 堆栈跟踪：`{app="myapp"} |= "Exception" |= "at "`

### Elasticsearch Query DSL

**简单匹配：**
```json
{"query": {"match": {"message": "error"}}}
```

**布尔查询（AND/OR）：**
```json
{
  "query": {
    "bool": {
      "must": [
        {"match": {"message": "error"}},
        {"match": {"service.name": "checkout"}}
      ],
      "must_not": [
        {"match": {"message": "healthcheck"}}
      ]
    }
  },
  "sort": [{"@timestamp": "desc"}],
  "size": 200
}
```

**时间范围过滤：**
```json
{
  "query": {
    "bool": {
      "must": [{"match": {"message": "timeout"}}],
      "filter": [
        {"range": {"@timestamp": {"gte": "now-30m", "lte": "now"}}}
      ]
    }
  }
}
```

**通配符 / 正则：**
```json
{"query": {"regexp": {"message": "error.*timeout"}}}
```

**常见模式：**
- 服务中的错误：`{"query":{"bool":{"must":[{"match":{"message":"error"}},{"match":{"service.name":"checkout"}}]}}}`
- HTTP 5xx：`{"query":{"range":{"http.status_code":{"gte":500}}}}`
- 按字段聚合：使用 `"aggs"` —— 但供代理使用时优先使用简单查询

### CloudWatch 过滤模式

**简单文本匹配：**
```
"ERROR"                              # contains ERROR
"ERROR" "checkout"                   # contains ERROR AND checkout
```

**JSON 过滤模式：**
```
{ $.level = "error" }               # JSON field match
{ $.statusCode >= 500 }             # numeric comparison
{ $.duration > 5000 }               # duration threshold
{ $.level = "error" && $.service = "checkout" }  # compound
```

**取反与通配符：**
```
?"ERROR" ?"timeout"                  # ERROR OR timeout (any term)
-"healthcheck"                       # does NOT contain (use with other terms)
```

**常见模式：**
- 错误：`"ERROR"`
- 服务中的错误：`{ $.level = "error" && $.service = "checkout" }`
- HTTP 5xx：`{ $.statusCode >= 500 }`
- 异常：`"Exception" "at "`

## 输出格式

在呈现搜索结果时，使用以下结构：

```markdown
## Log Search Results

**Backend:** Loki | **Query:** `{app="checkout"} |= "error"`
**Time range:** Last 30 minutes | **Results:** 47 entries

### Error Summary

| Error Type | Count | First Seen | Last Seen | Service |
|-----------|-------|------------|-----------|---------|
| NullPointerException | 23 | 14:02:31 | 14:28:45 | checkout |
| ConnectionTimeout | 18 | 14:05:12 | 14:29:01 | checkout → db |
| HTTP 503 | 6 | 14:06:00 | 14:27:33 | checkout → payment |

### Root Cause Analysis

1. **14:02:31** — First `NullPointerException` in checkout service...
2. **14:05:12** — Database connection timeouts begin...

### Recommended Actions

- [ ] Check database connection pool settings
- [ ] Review recent deployments to checkout service

---
*Powered by Anvil AI 🤿*
```

## 常见工作流

### 事件分诊
1. 检查后端 → 在受影响的服务中搜索错误 → 搜索上游/下游服务 → 关联 → 构建时间线 → 推荐操作。

### 性能调查
1. 搜索慢请求（`duration > 5s`）→ 识别共同模式 → 检查数据库慢查询 → 检查外部服务超时。

### 部署验证
1. 搜索已部署服务自部署时间以来的错误 → 将错误率与部署前时段进行比较 → 标记新的错误类型。

## 限制

- **只读：** 本技能只能搜索和读取日志。它无法删除、修改或创建日志条目。
- **输出大小：** 默认限制为 200 条。日志输出经过预过滤以减少 token 消耗。对于更大规模的调查，请使用多个有针对性的查询，而非一次性的宽泛查询。
- **网络访问：** 日志后端必须可从运行 OpenClaw 的机器访问。
- **无流式聚合：** 对于复杂聚合（百分位、速率），请考虑使用后端的原生 UI（Grafana、Kibana、CloudWatch Insights）。

## 故障排除

| 错误 | 原因 | 修复 |
|-------|-------|-----|
| "No backends configured" | 未设置环境变量 | 设置 `LOKI_ADDR`、`ELASTICSEARCH_URL`，或配置 AWS CLI |
| "logcli not found" | 未安装 logcli | 从 https://grafana.com/docs/loki/latest/tools/logcli/ 安装 |
| "aws: command not found" | 未安装 AWS CLI | 从 https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html 安装 |
| "curl: command not found" | 未安装 curl | `apt install curl` 或 `brew install curl` |
| "jq: command not found" | 未安装 jq | `apt install jq` 或 `brew install jq` |
| "connection refused" | 后端不可达 | 检查 URL、VPN、防火墙规则 |
| "401 Unauthorized" | 凭据错误 | 检查 `LOKI_TOKEN`、`ELASTICSEARCH_TOKEN` 或 AWS 凭据 |

---
*Powered by Anvil AI 🤿*
