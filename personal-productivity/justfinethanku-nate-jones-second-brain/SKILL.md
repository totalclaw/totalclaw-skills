---
name: nate-jones-second-brain
description: |
  使用 Supabase (pgvector) 和 OpenRouter 建立并运行个人知识系统。五个结构化表格——想法（收件箱日志）、人员、项目、想法、管理——具有人工智能驱动的分类、基于置信度的路由和跨所有类别的语义搜索。从任何来源捕获想法，通过 LLM 对它们进行分类，将它们路由到正确的表（排序器），拒绝低置信度分类（保镖），并记录所有内容（收据）。两个固执己见的原语——用于持久上下文架构的 Supabase，作为 AI 网关的 OpenRouter——可以在顶部解锁无限的应用程序。个人知识体系的基础层。作者：限量版乔纳森·natebjones.com
description_en: "Set up and run a personal knowledge system with Supabase (pgvector) and OpenRouter. Five structured tables—Ideas (inbox log), People, Projects, Thoughts, Admin—with AI-driven classification, confidence-based routing, and semantic search across all categories. Capture ideas from any source, classify them via LLM, route them to the right table (sorter), reject low-confidence classifications (bouncer), and log everything (receipts). Two opinionated primitives—Supabase for persistent context architecture and OpenRouter as the AI gateway—unlock unlimited applications on top. The foundational layer of a personal knowledge system. Author: Limited Edition Jonathan natebjones.com"
description_ar: "أنشئ نظام معرفة شخصيًا وشغّله باستخدام Supabase (pgvector) وOpenRouter. خمسة جداول منظمة — الأفكار (سجل الوارد)، الأشخاص، المشاريع، الأفكار، الإدارة — مع تصنيف مدعوم بالذكاء الاصطناعي وتوجيه قائم على الثقة وبحث دلالي عبر جميع الفئات. التقط الأفكار من أي مصدر، وصنّفها عبر LLM، ووجّهها إلى الجدول الصحيح (الموجّه)، وارفض التصنيفات منخفضة الثقة (الحارس)، وسجّل كل شيء (الإيصالات). بدائيان ذوا رأي — Supabase لهندسة السياق الدائم، وOpenRouter كبوابة AI — يفتحان تطبيقات لا حصر لها فوقهما. الطبقة الأساسية لنظام المعرفة الشخصي. المؤلف: Jonathan Edwards المحدود - natebjones.com"
description_ms: "Sediakan dan jalankan sistem pengetahuan peribadi menggunakan Supabase (pgvector) dan OpenRouter. Lima jadual berstruktur — idea (log peti masuk), orang, projek, idea, pengurusan — dengan pengelasan dipacu AI, penghalaan berasaskan keyakinan dan carian semantik merentas semua kategori. Tangkap idea daripada mana-mana sumber, klasifikasikan melalui LLM, halakan ke jadual yang betul (penyusun), tolak pengelasan berkeyakinan rendah (pengawal) dan rekod segala-galanya (resit). Dua primitif berpendapat — Supabase untuk seni bina konteks berterusan, OpenRouter sebagai gerbang AI — boleh membuka aplikasi tanpa had di atasnya. Lapisan asas sistem pengetahuan peribadi. Oleh Edisi Terhad Jonathan natebjones.com"
description_vi: "Thiết lập và vận hành hệ thống tri thức cá nhân bằng Supabase (pgvector) và OpenRouter. Năm bảng có cấu trúc — ý tưởng (nhật ký hộp thư đến), người, dự án, ý tưởng, quản lý — với phân loại do AI điều khiển, định tuyến dựa trên độ tin cậy và tìm kiếm ngữ nghĩa trên tất cả danh mục. Ghi lại ý tưởng từ mọi nguồn, phân loại chúng bằng LLM, định tuyến chúng đến bảng đúng (bộ sắp xếp), từ chối phân loại có độ tin cậy thấp (vệ sĩ) và ghi lại mọi thứ (biên lai). Hai nguyên thủy quan điểm — Supabase cho kiến trúc ngữ cảnh liên tục, OpenRouter làm cổng AI — có thể mở khóa vô số ứng dụng ở tầng trên. Tầng nền tảng của hệ thống tri thức cá nhân. Tác giả: Jonathan bản giới hạn natebjones.com"
metadata: {"openclaw": {"requires": {"env": ["SUPABASE_URL", "SUPABASE_SERVICE_ROLE_KEY", "OPENROUTER_API_KEY"]}, "homepage": "https://natebjones.com"}}
---

# Nate Jones Second Brain

When intelligence is abundant, context becomes the scarce resource. This skill is context architecture — a persistent, searchable knowledge layer that turns your agent into a personal knowledge manager.

Two opinionated primitives:

- **Supabase** — your database, and so much more. PostgreSQL + pgvector. Stores thoughts, people, projects, ideas, and tasks as structured data with vector embeddings. REST API built in. Your data, your infrastructure. Models come and go; your context persists. And once you have a Supabase project, you've unlocked the foundation for everything else you'll want to build — the Second Brain is just the beginning.
- **OpenRouter** — your AI gateway. One API key, every model. Embeddings and LLM calls for classification and routing. Swap models by changing a string. Future-proof by design.

Everything else — how you capture thoughts, how you retrieve them, what you build on top — is application layer. The skill covers the foundation.

> If the tables don't exist yet, see `{baseDir}/references/setup.md`

## Building Blocks

These are the operational concepts behind the system. Understanding them helps you operate correctly.

| Block | What It Does | Implementation |
|-------|-------------|----------------|
| **Drop Box** | One frictionless capture point | Everything goes to `thoughts` first |
| **Sorter** | AI classification + routing | LLM classifies type, then routes to structured table |
| **Form** | Consistent data contracts | Each table has a defined schema |
| **Filing Cabinet** | Source of truth per category | `people`, `projects`, `ideas`, `admin` tables |
| **Bouncer** | Confidence threshold | confidence < 0.6 = don't route, stay in inbox |
| **Receipt** | Audit trail | `thoughts` row logs what came in, where it went |
| **Tap on the Shoulder** | Proactive surfacing | Daily digest queries (application layer) |
| **Fix Button** | Agent-mediated corrections | Move records between tables on user request |

Full conceptual framework: `{baseDir}/references/concepts.md`

## Five Tables

| Table | Role | Key Fields |
|-------|------|------------|
| `thoughts` | Inbox Log / audit trail | content, embedding, metadata (type, topics, people, confidence, routed_to) |
| `people` | Relationship tracking | name (unique), context, follow_ups, tags, embedding |
| `projects` | Work tracking | name, status, next_action, notes, tags, embedding |
| `ideas` | Insight capture | title, summary, elaboration, topics, embedding |
| `admin` | Task management | name, due_date, status, notes, embedding |

Every table has semantic search via its own `match_*` function. Cross-table search via `search_all`.

## Routing Rules

When a thought is classified:

| Type | Route | Action |
|------|-------|--------|
| `person_note` | `people` | Upsert: create person or append to existing context |
| `task` | `admin` | Insert new task (status=pending) |
| `idea` | `ideas` | Insert new idea |
| `observation` | none | Stays in thoughts only |
| `reference` | none | Stays in thoughts only |

If confidence < 0.6, don't route. Leave in thoughts, tell user.

## Quick Start

### Capture a thought (full pipeline)

```bash
# 1. Embed
EMBEDDING=$(curl -s -X POST "https://openrouter.ai/api/v1/embeddings" \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "openai/text-embedding-3-small", "input": "Sarah mentioned she is thinking about leaving her job to start consulting"}' \
  | jq -c '.data[0].embedding')

# 2. Classify (run in parallel with step 1)
METADATA=$(curl -s -X POST "https://openrouter.ai/api/v1/chat/completions" \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "openai/gpt-4o-mini", "response_format": {"type": "json_object"}, "messages": [{"role": "system", "content": "Extract metadata from the captured thought. Return JSON with: type (observation/task/idea/reference/person_note), topics (1-3 tags), people (array), action_items (array), dates_mentioned (array), confidence (0-1), suggested_route (people/projects/ideas/admin/null), extracted_fields (structured data for destination table)."}, {"role": "user", "content": "Sarah mentioned she is thinking about leaving her job to start consulting"}]}' \
  | jq -r '.choices[0].message.content')

# 3. Store in thoughts (the Receipt)
curl -s -X POST "$SUPABASE_URL/rest/v1/thoughts" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Content-Type: application/json" \
  -H "Prefer: return=representation" \
  -d "[{\"content\": \"Sarah mentioned she is thinking about leaving her job to start consulting\", \"embedding\": $EMBEDDING, \"metadata\": $METADATA}]"

# 4. Route based on classification (if confidence >= 0.6)
```

Full pipeline with routing logic: `{baseDir}/references/ingest.md`

### Semantic search (single table)

```bash
QUERY_EMBEDDING=$(curl -s -X POST "https://openrouter.ai/api/v1/embeddings" \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "openai/text-embedding-3-small", "input": "career changes"}' \
  | jq -c '.data[0].embedding')

curl -s -X POST "$SUPABASE_URL/rest/v1/rpc/match_thoughts" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"query_embedding\": $QUERY_EMBEDDING, \"match_threshold\": 0.5, \"match_count\": 10, \"filter\": {}}"
```

### Cross-table search

```bash
curl -s -X POST "$SUPABASE_URL/rest/v1/rpc/search_all" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"query_embedding\": $QUERY_EMBEDDING, \"match_threshold\": 0.5, \"match_count\": 20}"
```

Returns `table_name`, `record_id`, `label`, `detail`, `similarity`, `created_at` from all tables.

### List active projects

```bash
curl -s "$SUPABASE_URL/rest/v1/projects?status=eq.active&select=name,next_action,notes&order=updated_at.desc" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY"
```

### List pending tasks

```bash
curl -s "$SUPABASE_URL/rest/v1/admin?status=eq.pending&select=name,due_date,notes&order=due_date.asc" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY"
```

## Ingest Pipeline

When content arrives from any source:

1. **Embed** the text via OpenRouter (1536-dim vector)
2. **Classify** via OpenRouter LLM (type, topics, people, confidence, suggested route)
3. **Log** in `thoughts` (the Receipt — always, regardless of routing)
4. **Bounce check** — if confidence < 0.6, stop here
5. **Route** to structured table based on type (the Sorter)
6. **Confirm** to the user what was captured and where it was filed

Full pipeline details: `{baseDir}/references/ingest.md`

## Metadata Schema

Every thought gets classified with:

| Field | Type | Values |
|-------|------|--------|
| `type` | string | `observation`, `task`, `idea`, `reference`, `person_note` |
| `topics` | string[] | 1-3 short topic tags (always at least one) |
| `people` | string[] | People mentioned (empty if none) |
| `action_items` | string[] | Implied to-dos (empty if none) |
| `dates_mentioned` | string[] | Dates in YYYY-MM-DD format (empty if none) |
| `source` | string | Where it came from: `slack`, `signal`, `cli`, `manual`, etc. |
| `confidence` | float | LLM classification confidence (0-1). The Bouncer uses this. |
| `routed_to` | string | Which table the thought was filed into (null if unrouted) |
| `routed_id` | string | UUID of the record in the destination table (null if unrouted) |

## References

- **Conceptual framework:** `{baseDir}/references/concepts.md`
- **First-time setup:** `{baseDir}/references/setup.md`
- **Database schema (SQL):** `{baseDir}/references/schema.md`
- **Ingest pipeline details:** `{baseDir}/references/ingest.md`
- **Retrieval operations:** `{baseDir}/references/retrieval.md`
- **OpenRouter API patterns:** `{baseDir}/references/openrouter.md`

## Env Vars

| Variable | Service |
|----------|---------|
| `SUPABASE_URL` | Supabase project REST base URL |
| `SUPABASE_SERVICE_ROLE_KEY` | Supabase auth (full access) |
| `OPENROUTER_API_KEY` | OpenRouter API key |

## Security Notes

**Why service_role key?** Supabase provides two keys: `anon` (public, respects RLS) and `service_role` (full access, bypasses RLS). This skill uses `service_role` because:

- This is a **single-user personal knowledge base**, not a multi-tenant app
- Your agent IS the trusted server-side component
- The RLS policy restricts access to `service_role` only — the most restrictive option
- Using the `anon` key would require loosening RLS to allow anonymous access to your thoughts, which is worse

**Data sent to OpenRouter:** All captured text (thoughts, names, action items) is sent to OpenRouter for embedding and classification. This is inherent to the design — you need AI to understand meaning. Don't capture highly sensitive information unless you accept OpenRouter's data handling policies.

**Key handling:** Store `SUPABASE_SERVICE_ROLE_KEY` and `OPENROUTER_API_KEY` securely. Never commit them to public repos. Rotate periodically. In OpenClaw, store them in `openclaw.json` under `skills.entries` or as environment variables.

---

Built by Limited Edition Jonathan • natebjones.com

---

## 中文说明

# Nate Jones Second Brain

当智能变得充裕时，上下文便成为稀缺资源。本技能即上下文架构——一个持久、可搜索的知识层，它将你的代理转变为个人知识管理器。

两个固执己见的原语：

- **Supabase** — 你的数据库，而且远不止于此。PostgreSQL + pgvector。将想法、人员、项目、点子和任务作为带向量嵌入的结构化数据存储。内置 REST API。你的数据，你的基础设施。模型来来去去；你的上下文持续存在。而一旦你有了一个 Supabase 项目，你就解锁了你之后想要构建的一切的基础——Second Brain 只是起点。
- **OpenRouter** — 你的 AI 网关。一个 API 密钥，所有模型。用于分类和路由的嵌入和 LLM 调用。通过更改一个字符串来切换模型。在设计上面向未来。

其他一切——你如何捕获想法、如何检索它们、在其上构建什么——都属于应用层。本技能涵盖的是基础。

> 如果这些表还不存在，参见 `{baseDir}/references/setup.md`

## 构建模块

这些是系统背后的运作概念。理解它们有助于你正确操作。

| 模块 | 功能 | 实现 |
|-------|-------------|----------------|
| **Drop Box** | 一个无摩擦的捕获点 | 所有内容首先进入 `thoughts` |
| **Sorter** | AI 分类 + 路由 | LLM 对类型分类，然后路由到结构化表 |
| **Form** | 一致的数据契约 | 每个表都有一个已定义的 schema |
| **Filing Cabinet** | 每个类别的事实来源 | `people`、`projects`、`ideas`、`admin` 表 |
| **Bouncer** | 置信度阈值 | confidence < 0.6 = 不路由，留在收件箱 |
| **Receipt** | 审计轨迹 | `thoughts` 行记录进来了什么、去了哪里 |
| **Tap on the Shoulder** | 主动呈现 | 每日摘要查询（应用层） |
| **Fix Button** | 由代理中介的修正 | 应用户请求在表之间移动记录 |

完整概念框架：`{baseDir}/references/concepts.md`

## 五个表

| 表 | 角色 | 关键字段 |
|-------|------|------------|
| `thoughts` | 收件箱日志 / 审计轨迹 | content, embedding, metadata (type, topics, people, confidence, routed_to) |
| `people` | 关系追踪 | name (unique), context, follow_ups, tags, embedding |
| `projects` | 工作追踪 | name, status, next_action, notes, tags, embedding |
| `ideas` | 洞见捕获 | title, summary, elaboration, topics, embedding |
| `admin` | 任务管理 | name, due_date, status, notes, embedding |

每个表都通过其自己的 `match_*` 函数提供语义搜索。跨表搜索通过 `search_all`。

## 路由规则

当一个想法被分类时：

| 类型 | 路由 | 操作 |
|------|-------|--------|
| `person_note` | `people` | Upsert：创建人员或追加到现有 context |
| `task` | `admin` | 插入新任务 (status=pending) |
| `idea` | `ideas` | 插入新点子 |
| `observation` | 无 | 仅留在 thoughts 中 |
| `reference` | 无 | 仅留在 thoughts 中 |

如果 confidence < 0.6，不要路由。留在 thoughts 中，并告知用户。

## 快速开始

### 捕获一个想法（完整流水线）

```bash
# 1. Embed
EMBEDDING=$(curl -s -X POST "https://openrouter.ai/api/v1/embeddings" \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "openai/text-embedding-3-small", "input": "Sarah mentioned she is thinking about leaving her job to start consulting"}' \
  | jq -c '.data[0].embedding')

# 2. Classify (run in parallel with step 1)
METADATA=$(curl -s -X POST "https://openrouter.ai/api/v1/chat/completions" \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "openai/gpt-4o-mini", "response_format": {"type": "json_object"}, "messages": [{"role": "system", "content": "Extract metadata from the captured thought. Return JSON with: type (observation/task/idea/reference/person_note), topics (1-3 tags), people (array), action_items (array), dates_mentioned (array), confidence (0-1), suggested_route (people/projects/ideas/admin/null), extracted_fields (structured data for destination table)."}, {"role": "user", "content": "Sarah mentioned she is thinking about leaving her job to start consulting"}]}' \
  | jq -r '.choices[0].message.content')

# 3. Store in thoughts (the Receipt)
curl -s -X POST "$SUPABASE_URL/rest/v1/thoughts" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Content-Type: application/json" \
  -H "Prefer: return=representation" \
  -d "[{\"content\": \"Sarah mentioned she is thinking about leaving her job to start consulting\", \"embedding\": $EMBEDDING, \"metadata\": $METADATA}]"

# 4. Route based on classification (if confidence >= 0.6)
```

带路由逻辑的完整流水线：`{baseDir}/references/ingest.md`

### 语义搜索（单表）

```bash
QUERY_EMBEDDING=$(curl -s -X POST "https://openrouter.ai/api/v1/embeddings" \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "openai/text-embedding-3-small", "input": "career changes"}' \
  | jq -c '.data[0].embedding')

curl -s -X POST "$SUPABASE_URL/rest/v1/rpc/match_thoughts" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"query_embedding\": $QUERY_EMBEDDING, \"match_threshold\": 0.5, \"match_count\": 10, \"filter\": {}}"
```

### 跨表搜索

```bash
curl -s -X POST "$SUPABASE_URL/rest/v1/rpc/search_all" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"query_embedding\": $QUERY_EMBEDDING, \"match_threshold\": 0.5, \"match_count\": 20}"
```

从所有表返回 `table_name`、`record_id`、`label`、`detail`、`similarity`、`created_at`。

### 列出活跃项目

```bash
curl -s "$SUPABASE_URL/rest/v1/projects?status=eq.active&select=name,next_action,notes&order=updated_at.desc" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY"
```

### 列出待办任务

```bash
curl -s "$SUPABASE_URL/rest/v1/admin?status=eq.pending&select=name,due_date,notes&order=due_date.asc" \
  -H "apikey: $SUPABASE_SERVICE_ROLE_KEY" \
  -H "Authorization: Bearer $SUPABASE_SERVICE_ROLE_KEY"
```

## 摄取流水线

当内容从任何来源到达时：

1. 通过 OpenRouter **嵌入** 文本（1536 维向量）
2. 通过 OpenRouter LLM **分类**（类型、主题、人员、置信度、建议路由）
3. 在 `thoughts` 中 **记录**（即 Receipt——始终记录，无论是否路由）
4. **拦截检查** — 如果 confidence < 0.6，在此停止
5. 根据类型 **路由** 到结构化表（即 Sorter）
6. 向用户 **确认** 捕获了什么以及归档到了哪里

完整流水线细节：`{baseDir}/references/ingest.md`

## 元数据 Schema

每个想法都会被分类并附带：

| 字段 | 类型 | 取值 |
|-------|------|--------|
| `type` | string | `observation`, `task`, `idea`, `reference`, `person_note` |
| `topics` | string[] | 1-3 个简短的主题标签（始终至少一个） |
| `people` | string[] | 提及的人员（若无则为空） |
| `action_items` | string[] | 隐含的待办事项（若无则为空） |
| `dates_mentioned` | string[] | YYYY-MM-DD 格式的日期（若无则为空） |
| `source` | string | 来自何处：`slack`、`signal`、`cli`、`manual` 等 |
| `confidence` | float | LLM 分类置信度 (0-1)。Bouncer 会使用它。 |
| `routed_to` | string | 想法被归档进了哪个表（未路由则为 null） |
| `routed_id` | string | 目标表中记录的 UUID（未路由则为 null） |

## 参考资料

- **概念框架：** `{baseDir}/references/concepts.md`
- **首次设置：** `{baseDir}/references/setup.md`
- **数据库 schema (SQL)：** `{baseDir}/references/schema.md`
- **摄取流水线细节：** `{baseDir}/references/ingest.md`
- **检索操作：** `{baseDir}/references/retrieval.md`
- **OpenRouter API 模式：** `{baseDir}/references/openrouter.md`

## 环境变量

| 变量 | 服务 |
|----------|---------|
| `SUPABASE_URL` | Supabase 项目 REST 基础 URL |
| `SUPABASE_SERVICE_ROLE_KEY` | Supabase 认证（完全访问权限） |
| `OPENROUTER_API_KEY` | OpenRouter API 密钥 |

## 安全说明

**为什么用 service_role 密钥？** Supabase 提供两个密钥：`anon`（公开，遵守 RLS）和 `service_role`（完全访问，绕过 RLS）。本技能使用 `service_role`，原因如下：

- 这是一个 **单用户个人知识库**，而非多租户应用
- 你的代理就是受信任的服务端组件
- RLS 策略将访问限制为仅 `service_role`——这是限制性最强的选项
- 使用 `anon` 密钥将需要放宽 RLS 以允许匿名访问你的想法，这更糟糕

**发送给 OpenRouter 的数据：** 所有捕获的文本（想法、姓名、行动项）都会被发送给 OpenRouter 进行嵌入和分类。这是设计本身固有的——你需要 AI 来理解含义。除非你接受 OpenRouter 的数据处理政策，否则不要捕获高度敏感的信息。

**密钥处理：** 安全地存储 `SUPABASE_SERVICE_ROLE_KEY` 和 `OPENROUTER_API_KEY`。绝不要将它们提交到公开仓库。定期轮换。在 OpenClaw 中，将它们存储在 `openclaw.json` 的 `skills.entries` 下，或作为环境变量。

---

Built by Limited Edition Jonathan • natebjones.com
