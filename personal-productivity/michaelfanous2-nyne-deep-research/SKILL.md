---
name: nyne-deep-research
description: |
  使用 Nyne Deep Research API 研究任何人。提交电子邮件、电话、社交网址、
  或命名并接收包含心理概况、社交图谱的综合情报档案，
  职业分析、对话开头和方法策略。异步处理 2-5 分钟。
description_en: "Research anyone with Nyne Deep Research API. Submit an email, phone, social URL, or name and receive a comprehensive intelligence profile including psychological profile, social graph, career analysis, conversation starters, and approach strategy. Processes asynchronously in 2-5 minutes."
description_ar: "ابحث عن أي شخص باستخدام Nyne Deep Research API. أرسل بريدًا إلكترونيًا أو هاتفًا أو رابطًا اجتماعيًا أو اسمًا واستلم ملفًا استخباراتيًا شاملًا يتضمن ملفًا نفسيًا ورسمًا اجتماعيًا وتحليلًا مهنيًا وافتتاحيات محادثة واستراتيجية تواصل. تُعالج بشكل غير متزامن خلال 2-5 دقائق."
description_ms: "Selidik sesiapa menggunakan Nyne Deep Research API. Hantar e-mel, telefon, URL sosial atau nama dan terima profil risikan menyeluruh yang merangkumi profil psikologi, graf sosial, analisis kerjaya, Sembang pembukaan dan strategi pendekatan. Diproses secara tak segerak selama 2-5 minit."
description_vi: "Nghiên cứu bất kỳ ai bằng Nyne Deep Research API. Gửi email, điện thoại, URL mạng xã hội hoặc tên và nhận hồ sơ tình báo toàn diện gồm hồ sơ tâm lý, đồ thị xã hội, phân tích nghề nghiệp, Trò chuyện mở đầu và chiến lược phương pháp. Xử lý bất đồng bộ 2-5 phút."

---

# Nyne Deep Research Skill

Research any person by email, phone, social URL, or name. Returns a comprehensive intelligence dossier with psychographic profile, social graph, career analysis, conversation starters, and approach strategy.

**Important:** This API is async with high latency (2-5 min processing). You submit a request, get a `request_id`, then poll until complete.

## Agent Instructions

When presenting results to the user, show **maximum depth** — display every section of the dossier in full. Do not summarize or truncate. Walk through each section sequentially:

1. **Identity Snapshot** — who they are
2. **Career DNA** — trajectory and superpower
3. **Psychographic Profile** — values, motivations, archetypes
4. **Personal Life & Hobbies** — interests outside work
5. **Social Graph Analysis** — inner circle, professional network, interest graph
6. **Interest Cluster Deep Dive** — all 9 clusters with detail
7. **Content & Voice Analysis** — topics, tone, opinions, quotes
8. **Key Relationships** — full list with relationship nature and importance
9. **Conversation Starters** — all 4 hook categories
10. **Recommendations / How Others See Them** — reputation signals
11. **Warnings & Landmines** — topics to avoid, sensitivities
12. **Creepy-Good Insights** — non-obvious findings with evidence
13. **Approach Strategy** — best angle, topics, what not to do

Also include `enrichment` data (contact info, work history, education) and note whether `following` and `articles` sections have data.

If `dossier` is null, present the `enrichment` data and let the user know the full dossier was not generated (this can happen with duplicate or cached requests — resubmit with a different identifier).

If `following` or `articles` are null, simply note they were not available for this person.

## Setup

**Required environment variables:**
- `NYNE_API_KEY` — your Nyne API key
- `NYNE_API_SECRET` — your Nyne API secret

Get credentials at [https://api.nyne.ai](https://api.nyne.ai).

Set these in your shell before running any commands:
```bash
export NYNE_API_KEY="your-api-key"
export NYNE_API_SECRET="your-api-secret"
```

To persist across sessions, add the exports to your shell profile (`~/.zshrc`, `~/.bashrc`, etc.) or create a `.env` file and source it:
```bash
# Create .env file (keep out of version control)
echo 'export NYNE_API_KEY="your-api-key"' >> ~/.nyne_env
echo 'export NYNE_API_SECRET="your-api-secret"' >> ~/.nyne_env
source ~/.nyne_env
```

Verify they're set:
```bash
echo "Key: ${NYNE_API_KEY:0:8}... Secret: ${NYNE_API_SECRET:0:6}..."
```

## Important: JSON Handling

The API response can contain control characters in JSON string values that break `jq`. All examples below use a `nyne_parse` helper that pipes through `python3` to clean and re-encode the JSON before passing to `jq`. Define it once per session:

```bash
nyne_parse() {
  python3 -c "
import sys, json, re
raw = sys.stdin.read()
clean = re.sub(r'[\x00-\x1f]+', ' ', raw)
data = json.loads(clean)
json.dump(data, sys.stdout)
"
}
```

## Quick Start

Submit a research request by email and poll until complete:

```bash
# Define helper (strips control chars, re-encodes clean JSON)
nyne_parse() {
  python3 -c "
import sys, json, re
raw = sys.stdin.read()
clean = re.sub(r'[\x00-\x1f]+', ' ', raw)
data = json.loads(clean)
json.dump(data, sys.stdout)
"
}

# Submit research request
REQUEST_ID=$(curl -s -X POST "https://api.nyne.ai/person/deep-research" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" \
  -d '{"email": "someone@example.com"}' | nyne_parse | jq -r '.data.request_id')

echo "Request submitted: $REQUEST_ID"

# Poll until complete (checks every 5s, times out after 10 min)
SECONDS_WAITED=0
while [ $SECONDS_WAITED -lt 600 ]; do
  curl -s "https://api.nyne.ai/person/deep-research?request_id=$REQUEST_ID" \
    -H "X-API-Key: $NYNE_API_KEY" \
    -H "X-API-Secret: $NYNE_API_SECRET" | nyne_parse > /tmp/nyne_response.json
  STATUS=$(jq -r '.data.status' /tmp/nyne_response.json)
  echo "Status: $STATUS ($SECONDS_WAITED seconds elapsed)"
  if [ "$STATUS" = "completed" ]; then
    jq '.data.result' /tmp/nyne_response.json
    break
  elif [ "$STATUS" = "failed" ]; then
    echo "Research failed."
    jq . /tmp/nyne_response.json
    break
  fi
  sleep 5
  SECONDS_WAITED=$((SECONDS_WAITED + 5))
done

if [ $SECONDS_WAITED -ge 600 ]; then
  echo "Timed out after 10 minutes. Try polling manually with request_id: $REQUEST_ID"
fi
```

## Submit Research (POST)

**Endpoint:** `POST https://api.nyne.ai/person/deep-research`

**Headers:**
```
Content-Type: application/json
X-API-Key: $NYNE_API_KEY
X-API-Secret: $NYNE_API_SECRET
```

**Parameters:**

| Parameter | Type | Description |
|-----------|------|-------------|
| `email` | string | Email address |
| `phone` | string | Phone number |
| `social_media_url` | string or array | Social profile URL(s), up to 3 |
| `name` | string | Full name (use with `company` or `city` for disambiguation) |
| `company` | string | Company name (helps disambiguate `name`) |
| `city` | string | City (helps disambiguate `name`) |
| `callback_url` | string | Webhook URL to POST results when complete |

At least one identifier is required: `email`, `phone`, `social_media_url`, or `name` with `company`/`city`.

### Examples

**By email:**
```bash
curl -s -X POST "https://api.nyne.ai/person/deep-research" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" \
  -d '{"email": "someone@example.com"}' | nyne_parse | jq .
```

**By social media URL:**
```bash
curl -s -X POST "https://api.nyne.ai/person/deep-research" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" \
  -d '{"social_media_url": "https://twitter.com/elonmusk"}' | nyne_parse | jq .
```

**By multiple social URLs:**
```bash
curl -s -X POST "https://api.nyne.ai/person/deep-research" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" \
  -d '{"social_media_url": ["https://twitter.com/elonmusk", "https://linkedin.com/in/elonmusk"]}' | nyne_parse | jq .
```

**By name + company:**
```bash
curl -s -X POST "https://api.nyne.ai/person/deep-research" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" \
  -d '{"name": "Jane Smith", "company": "Acme Corp"}' | nyne_parse | jq .
```

**By phone:**
```bash
curl -s -X POST "https://api.nyne.ai/person/deep-research" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" \
  -d '{"phone": "+14155551234"}' | nyne_parse | jq .
```

**Submit response (HTTP 202):**
```json
{
  "success": true,
  "data": {
    "request_id": "abc123-def456-...",
    "status": "pending"
  }
}
```

## Poll for Results (GET)

**Endpoint:** `GET https://api.nyne.ai/person/deep-research?request_id={id}`

**Headers:** Same `X-API-Key` and `X-API-Secret` as above.

**Status progression:** `pending` → `enriching` → `gathering` → `analyzing` → `completed` (or `failed`)

This typically takes 2-3 minutes.

### Check status once
```bash
curl -s "https://api.nyne.ai/person/deep-research?request_id=$REQUEST_ID" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" | nyne_parse | jq '{status: .data.status, completed: .data.completed}'
```

### Full polling loop

```bash
SECONDS_WAITED=0
TIMEOUT=600  # 10 minutes

while [ $SECONDS_WAITED -lt $TIMEOUT ]; do
  curl -s "https://api.nyne.ai/person/deep-research?request_id=$REQUEST_ID" \
    -H "X-API-Key: $NYNE_API_KEY" \
    -H "X-API-Secret: $NYNE_API_SECRET" | nyne_parse > /tmp/nyne_response.json
  STATUS=$(jq -r '.data.status' /tmp/nyne_response.json)

  echo "[$(date +%H:%M:%S)] Status: $STATUS ($SECONDS_WAITED s)"

  case "$STATUS" in
    completed)
      jq '.data.result' /tmp/nyne_response.json
      break
      ;;
    failed)
      echo "Research failed:"
      jq '.data' /tmp/nyne_response.json
      break
      ;;
    *)
      sleep 5
      SECONDS_WAITED=$((SECONDS_WAITED + 5))
      ;;
  esac
done

if [ "$STATUS" != "completed" ] && [ "$STATUS" != "failed" ]; then
  echo "Timed out. Resume polling with request_id: $REQUEST_ID"
fi
```

## Response Structure

When `status` is `completed`, the response looks like:

```json
{
  "success": true,
  "timestamp": "2025-01-15T12:00:00Z",
  "data": {
    "status": "completed",
    "completed": true,
    "request_id": "abc123-...",
    "created_on": "2025-01-15T11:57:00Z",
    "completed_on": "2025-01-15T12:00:00Z",
    "result": {
      "enrichment": { ... },
      "dossier": { ... },
      "following": { ... },
      "articles": [ ... ]
    }
  }
}
```

### `result` sections

| Section | Description |
|---------|-------------|
| `enrichment` | Contact info, social profiles, bio, schools, work history (20+ keys) |
| `dossier` | The main intelligence output — 15 sections (see below) |
| `following` | Twitter/Instagram following data (can be null) |
| `articles` | Press and media mentions (can be null) |

## Dossier Sections Reference

The `dossier` object contains 15 sections:

### `identity_snapshot`
Top-level identity summary.
- `full_name`, `current_role`, `company`, `location`, `age_estimate`, `emails`, `social_profiles`, `headline`, `birthday`, `self_description`

### `career_dna`
Career trajectory and strengths.
- `trajectory`, `superpower`

### `psychographic_profile`
Values, motivations, and personality archetypes.
- `values`, `motivations`, `archetypes`, `political_leanings`, `cluster_analysis`

### `personal_life_hobbies`
Interests and personality outside of work.
- `life_outside_work`, `entertainment_culture`, `personal_passions`, `active_hobbies_sports`, `quirks_personality`

### `social_graph_analysis`
Network and relationship mapping.
- `inner_circle`, `professional_network`, `personal_interest_graph`

### `interest_cluster_deep_dive`
Deep analysis across 9 interest clusters.
- `tech`, `sports_fitness`, `music_entertainment`, `food_lifestyle`, `causes_politics`, `intellectual_interests`, `geographic_ties`, `personal_network`, `unexpected_surprising`

### `content_voice_analysis`
How they communicate and what they care about.
- `topics`, `tone`, `humor_style`, `strong_opinions`, `frustrations`, `notable_quotes`, `recent_wins`

### `content_analysis`
Alias of `content_voice_analysis` (kept for backward compatibility).

### `key_relationships`
List of ~25 objects describing important connections.
- Each: `name`, `handle`, `followers`, `relationship_nature`, `why_important`

### `key_influencers`
Alias of `key_relationships`.

### `conversation_starters`
Hooks to open conversation, in 4 categories.
- `professional_hooks`, `personal_interest_hooks`, `current_events_hooks`, `shared_experience_hooks`

### `recommendations_how_others_see_them`
Public perception and reputation signals.
- `highlighted_qualities`, `colleague_descriptions`, `patterns_in_praise`

### `warnings_landmines`
Topics and areas to avoid.
- `topics_to_avoid`, `political_hot_buttons`, `sensitive_career_history`, `competitors_they_dislike`

### `creepy_good_insights`
Non-obvious insights derived from data.
- List of objects: `insight`, `evidence`

### `approach_strategy`
How to approach this person.
- `best_angle`, `topics_that_resonate`, `personal_interests_to_reference`, `shared_connections`, `what_not_to_do`

## Useful jq Filters

After polling completes, the clean response is at `/tmp/nyne_response.json`. Use `jq` directly on the file:

```bash
# Extract identity snapshot
jq '.data.result.dossier.identity_snapshot' /tmp/nyne_response.json

# Get all conversation starters
jq '.data.result.dossier.conversation_starters' /tmp/nyne_response.json

# List key relationships (name + why important)
jq '.data.result.dossier.key_relationships[] | {name, why_important}' /tmp/nyne_response.json

# Get approach strategy
jq '.data.result.dossier.approach_strategy' /tmp/nyne_response.json

# Extract a specific dossier section by name
jq --arg s "psychographic_profile" '.data.result.dossier[$s]' /tmp/nyne_response.json

# Get enrichment contact info
jq '.data.result.enrichment | {emails, phones, linkedin_url, twitter_url}' /tmp/nyne_response.json

# Check processing status only
jq '{status: .data.status, completed: .data.completed, request_id: .data.request_id}' /tmp/nyne_response.json

# Get warnings and landmines
jq '.data.result.dossier.warnings_landmines' /tmp/nyne_response.json

# List all creepy-good insights
jq '.data.result.dossier.creepy_good_insights[].insight' /tmp/nyne_response.json
```

## Error Handling

| HTTP Code | Error | Description |
|-----------|-------|-------------|
| 400 | `INVALID_PARAMETERS` | Malformed request body |
| 400 | `MISSING_PARAMETER` | No identifier provided (need email, phone, social_media_url, or name+company/city) |
| 401 | `AUTHENTICATION_FAILED` | Invalid or missing API key/secret |
| 402 | `INSUFFICIENT_CREDITS` | Not enough credits (100 credits per request) |
| 403 | `NO_ACTIVE_SUBSCRIPTION` | Subscription required |
| 403 | `ACCESS_DENIED` | Account does not have access |
| 429 | `RATE_LIMIT_EXCEEDED` | Too many requests |
| 500 | `QUEUE_ERROR` | Internal processing error |

## Rate Limits & Costs

- **Rate limits:** 10 requests/minute, 100 requests/hour
- **Cost:** 100 credits per research request
- **Processing time:** Typically 2-3 minutes, up to 5 minutes

---

## 中文说明

# Nyne Deep Research Skill

通过电子邮件、电话、社交 URL 或姓名研究任何人。返回一份综合情报档案，包含心理特征画像、社交图谱、职业分析、对话开场白和接触策略。

**重要：** 此 API 是异步的且具有较高延迟（2-5 分钟处理时间）。你先提交一个请求，获得一个 `request_id`，然后轮询直到完成。

## 代理说明

向用户呈现结果时，请展示**最大深度**——完整显示档案的每一个章节。不要总结或截断。按顺序逐节讲解：

1. **Identity Snapshot** — 此人是谁
2. **Career DNA** — 职业轨迹与超能力
3. **Psychographic Profile** — 价值观、动机、原型
4. **Personal Life & Hobbies** — 工作之外的兴趣
5. **Social Graph Analysis** — 核心圈、职业网络、兴趣图谱
6. **Interest Cluster Deep Dive** — 全部 9 个兴趣集群的细节
7. **Content & Voice Analysis** — 主题、语气、观点、引述
8. **Key Relationships** — 完整列表，含关系性质与重要性
9. **Conversation Starters** — 全部 4 类切入钩子
10. **Recommendations / How Others See Them** — 声誉信号
11. **Warnings & Landmines** — 应回避的话题、敏感点
12. **Creepy-Good Insights** — 带证据的非显而易见发现
13. **Approach Strategy** — 最佳切入角度、话题、不该做的事

同时包含 `enrichment` 数据（联系信息、工作经历、教育背景），并说明 `following` 和 `articles` 章节是否有数据。

如果 `dossier` 为 null，请呈现 `enrichment` 数据，并告知用户完整档案未生成（这可能在重复或缓存请求时发生——请使用不同的标识符重新提交）。

如果 `following` 或 `articles` 为 null，只需说明它们对此人不可用即可。

## 设置

**必需的环境变量：**
- `NYNE_API_KEY` — 你的 Nyne API 密钥
- `NYNE_API_SECRET` — 你的 Nyne API 密钥（secret）

在 [https://api.nyne.ai](https://api.nyne.ai) 获取凭据。

在运行任何命令前，在你的 shell 中设置这些变量：
```bash
export NYNE_API_KEY="your-api-key"
export NYNE_API_SECRET="your-api-secret"
```

要在多个会话间持久保存，将这些 export 添加到你的 shell 配置文件（`~/.zshrc`、`~/.bashrc` 等），或创建一个 `.env` 文件并 source 它：
```bash
# Create .env file (keep out of version control)
echo 'export NYNE_API_KEY="your-api-key"' >> ~/.nyne_env
echo 'export NYNE_API_SECRET="your-api-secret"' >> ~/.nyne_env
source ~/.nyne_env
```

验证它们已设置：
```bash
echo "Key: ${NYNE_API_KEY:0:8}... Secret: ${NYNE_API_SECRET:0:6}..."
```

## 重要：JSON 处理

API 响应的 JSON 字符串值中可能包含会破坏 `jq` 的控制字符。下面的所有示例都使用一个 `nyne_parse` 辅助函数，它通过管道传给 `python3`，在传递给 `jq` 之前清理并重新编码 JSON。每个会话定义一次：

```bash
nyne_parse() {
  python3 -c "
import sys, json, re
raw = sys.stdin.read()
clean = re.sub(r'[\x00-\x1f]+', ' ', raw)
data = json.loads(clean)
json.dump(data, sys.stdout)
"
}
```

## 快速开始

按电子邮件提交研究请求并轮询直到完成：

```bash
# Define helper (strips control chars, re-encodes clean JSON)
nyne_parse() {
  python3 -c "
import sys, json, re
raw = sys.stdin.read()
clean = re.sub(r'[\x00-\x1f]+', ' ', raw)
data = json.loads(clean)
json.dump(data, sys.stdout)
"
}

# Submit research request
REQUEST_ID=$(curl -s -X POST "https://api.nyne.ai/person/deep-research" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" \
  -d '{"email": "someone@example.com"}' | nyne_parse | jq -r '.data.request_id')

echo "Request submitted: $REQUEST_ID"

# Poll until complete (checks every 5s, times out after 10 min)
SECONDS_WAITED=0
while [ $SECONDS_WAITED -lt 600 ]; do
  curl -s "https://api.nyne.ai/person/deep-research?request_id=$REQUEST_ID" \
    -H "X-API-Key: $NYNE_API_KEY" \
    -H "X-API-Secret: $NYNE_API_SECRET" | nyne_parse > /tmp/nyne_response.json
  STATUS=$(jq -r '.data.status' /tmp/nyne_response.json)
  echo "Status: $STATUS ($SECONDS_WAITED seconds elapsed)"
  if [ "$STATUS" = "completed" ]; then
    jq '.data.result' /tmp/nyne_response.json
    break
  elif [ "$STATUS" = "failed" ]; then
    echo "Research failed."
    jq . /tmp/nyne_response.json
    break
  fi
  sleep 5
  SECONDS_WAITED=$((SECONDS_WAITED + 5))
done

if [ $SECONDS_WAITED -ge 600 ]; then
  echo "Timed out after 10 minutes. Try polling manually with request_id: $REQUEST_ID"
fi
```

## 提交研究（POST）

**端点：** `POST https://api.nyne.ai/person/deep-research`

**请求头：**
```
Content-Type: application/json
X-API-Key: $NYNE_API_KEY
X-API-Secret: $NYNE_API_SECRET
```

**参数：**

| 参数 | 类型 | 说明 |
|-----------|------|-------------|
| `email` | string | 电子邮件地址 |
| `phone` | string | 电话号码 |
| `social_media_url` | string 或 array | 社交资料 URL（最多 3 个） |
| `name` | string | 全名（与 `company` 或 `city` 配合使用以消除歧义） |
| `company` | string | 公司名称（有助于消除 `name` 的歧义） |
| `city` | string | 城市（有助于消除 `name` 的歧义） |
| `callback_url` | string | 完成时用于 POST 结果的 Webhook URL |

至少需要一个标识符：`email`、`phone`、`social_media_url`，或带 `company`/`city` 的 `name`。

### 示例

**按电子邮件：**
```bash
curl -s -X POST "https://api.nyne.ai/person/deep-research" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" \
  -d '{"email": "someone@example.com"}' | nyne_parse | jq .
```

**按社交媒体 URL：**
```bash
curl -s -X POST "https://api.nyne.ai/person/deep-research" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" \
  -d '{"social_media_url": "https://twitter.com/elonmusk"}' | nyne_parse | jq .
```

**按多个社交 URL：**
```bash
curl -s -X POST "https://api.nyne.ai/person/deep-research" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" \
  -d '{"social_media_url": ["https://twitter.com/elonmusk", "https://linkedin.com/in/elonmusk"]}' | nyne_parse | jq .
```

**按姓名 + 公司：**
```bash
curl -s -X POST "https://api.nyne.ai/person/deep-research" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" \
  -d '{"name": "Jane Smith", "company": "Acme Corp"}' | nyne_parse | jq .
```

**按电话：**
```bash
curl -s -X POST "https://api.nyne.ai/person/deep-research" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" \
  -d '{"phone": "+14155551234"}' | nyne_parse | jq .
```

**提交响应（HTTP 202）：**
```json
{
  "success": true,
  "data": {
    "request_id": "abc123-def456-...",
    "status": "pending"
  }
}
```

## 轮询结果（GET）

**端点：** `GET https://api.nyne.ai/person/deep-research?request_id={id}`

**请求头：** 与上文相同的 `X-API-Key` 和 `X-API-Secret`。

**状态推进：** `pending` → `enriching` → `gathering` → `analyzing` → `completed`（或 `failed`）

这通常需要 2-3 分钟。

### 检查一次状态
```bash
curl -s "https://api.nyne.ai/person/deep-research?request_id=$REQUEST_ID" \
  -H "X-API-Key: $NYNE_API_KEY" \
  -H "X-API-Secret: $NYNE_API_SECRET" | nyne_parse | jq '{status: .data.status, completed: .data.completed}'
```

### 完整轮询循环

```bash
SECONDS_WAITED=0
TIMEOUT=600  # 10 minutes

while [ $SECONDS_WAITED -lt $TIMEOUT ]; do
  curl -s "https://api.nyne.ai/person/deep-research?request_id=$REQUEST_ID" \
    -H "X-API-Key: $NYNE_API_KEY" \
    -H "X-API-Secret: $NYNE_API_SECRET" | nyne_parse > /tmp/nyne_response.json
  STATUS=$(jq -r '.data.status' /tmp/nyne_response.json)

  echo "[$(date +%H:%M:%S)] Status: $STATUS ($SECONDS_WAITED s)"

  case "$STATUS" in
    completed)
      jq '.data.result' /tmp/nyne_response.json
      break
      ;;
    failed)
      echo "Research failed:"
      jq '.data' /tmp/nyne_response.json
      break
      ;;
    *)
      sleep 5
      SECONDS_WAITED=$((SECONDS_WAITED + 5))
      ;;
  esac
done

if [ "$STATUS" != "completed" ] && [ "$STATUS" != "failed" ]; then
  echo "Timed out. Resume polling with request_id: $REQUEST_ID"
fi
```

## 响应结构

当 `status` 为 `completed` 时，响应形如：

```json
{
  "success": true,
  "timestamp": "2025-01-15T12:00:00Z",
  "data": {
    "status": "completed",
    "completed": true,
    "request_id": "abc123-...",
    "created_on": "2025-01-15T11:57:00Z",
    "completed_on": "2025-01-15T12:00:00Z",
    "result": {
      "enrichment": { ... },
      "dossier": { ... },
      "following": { ... },
      "articles": [ ... ]
    }
  }
}
```

### `result` 各章节

| 章节 | 说明 |
|---------|-------------|
| `enrichment` | 联系信息、社交资料、简介、学校、工作经历（20+ 个键） |
| `dossier` | 主要情报输出——15 个章节（见下文） |
| `following` | Twitter/Instagram 关注数据（可能为 null） |
| `articles` | 媒体报道与提及（可能为 null） |

## 档案章节参考

`dossier` 对象包含 15 个章节：

### `identity_snapshot`
顶层身份摘要。
- `full_name`、`current_role`、`company`、`location`、`age_estimate`、`emails`、`social_profiles`、`headline`、`birthday`、`self_description`

### `career_dna`
职业轨迹与优势。
- `trajectory`、`superpower`

### `psychographic_profile`
价值观、动机与人格原型。
- `values`、`motivations`、`archetypes`、`political_leanings`、`cluster_analysis`

### `personal_life_hobbies`
工作之外的兴趣与性格。
- `life_outside_work`、`entertainment_culture`、`personal_passions`、`active_hobbies_sports`、`quirks_personality`

### `social_graph_analysis`
网络与关系映射。
- `inner_circle`、`professional_network`、`personal_interest_graph`

### `interest_cluster_deep_dive`
跨 9 个兴趣集群的深入分析。
- `tech`、`sports_fitness`、`music_entertainment`、`food_lifestyle`、`causes_politics`、`intellectual_interests`、`geographic_ties`、`personal_network`、`unexpected_surprising`

### `content_voice_analysis`
他们如何沟通以及关心什么。
- `topics`、`tone`、`humor_style`、`strong_opinions`、`frustrations`、`notable_quotes`、`recent_wins`

### `content_analysis`
`content_voice_analysis` 的别名（为向后兼容而保留）。

### `key_relationships`
约 25 个对象的列表，描述重要的人际连接。
- 每项：`name`、`handle`、`followers`、`relationship_nature`、`why_important`

### `key_influencers`
`key_relationships` 的别名。

### `conversation_starters`
用于开启对话的钩子，分 4 类。
- `professional_hooks`、`personal_interest_hooks`、`current_events_hooks`、`shared_experience_hooks`

### `recommendations_how_others_see_them`
公众认知与声誉信号。
- `highlighted_qualities`、`colleague_descriptions`、`patterns_in_praise`

### `warnings_landmines`
应回避的话题与领域。
- `topics_to_avoid`、`political_hot_buttons`、`sensitive_career_history`、`competitors_they_dislike`

### `creepy_good_insights`
从数据中得出的非显而易见的洞察。
- 对象列表：`insight`、`evidence`

### `approach_strategy`
如何接触此人。
- `best_angle`、`topics_that_resonate`、`personal_interests_to_reference`、`shared_connections`、`what_not_to_do`

## 有用的 jq 过滤器

轮询完成后，清理后的响应位于 `/tmp/nyne_response.json`。直接在该文件上使用 `jq`：

```bash
# Extract identity snapshot
jq '.data.result.dossier.identity_snapshot' /tmp/nyne_response.json

# Get all conversation starters
jq '.data.result.dossier.conversation_starters' /tmp/nyne_response.json

# List key relationships (name + why important)
jq '.data.result.dossier.key_relationships[] | {name, why_important}' /tmp/nyne_response.json

# Get approach strategy
jq '.data.result.dossier.approach_strategy' /tmp/nyne_response.json

# Extract a specific dossier section by name
jq --arg s "psychographic_profile" '.data.result.dossier[$s]' /tmp/nyne_response.json

# Get enrichment contact info
jq '.data.result.enrichment | {emails, phones, linkedin_url, twitter_url}' /tmp/nyne_response.json

# Check processing status only
jq '{status: .data.status, completed: .data.completed, request_id: .data.request_id}' /tmp/nyne_response.json

# Get warnings and landmines
jq '.data.result.dossier.warnings_landmines' /tmp/nyne_response.json

# List all creepy-good insights
jq '.data.result.dossier.creepy_good_insights[].insight' /tmp/nyne_response.json
```

## 错误处理

| HTTP 状态码 | 错误 | 说明 |
|-----------|-------|-------------|
| 400 | `INVALID_PARAMETERS` | 请求体格式错误 |
| 400 | `MISSING_PARAMETER` | 未提供标识符（需要 email、phone、social_media_url，或 name+company/city） |
| 401 | `AUTHENTICATION_FAILED` | API key/secret 无效或缺失 |
| 402 | `INSUFFICIENT_CREDITS` | 额度不足（每次请求 100 额度） |
| 403 | `NO_ACTIVE_SUBSCRIPTION` | 需要订阅 |
| 403 | `ACCESS_DENIED` | 账户无访问权限 |
| 429 | `RATE_LIMIT_EXCEEDED` | 请求过多 |
| 500 | `QUEUE_ERROR` | 内部处理错误 |

## 速率限制与费用

- **速率限制：** 每分钟 10 次请求，每小时 100 次请求
- **费用：** 每次研究请求 100 额度
- **处理时间：** 通常 2-3 分钟，最多 5 分钟
