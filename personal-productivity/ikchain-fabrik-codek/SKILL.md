---
name: fabrik-codek
description: |
  了解您如何工作的个人认知架构。根据您的会话构建知识图，分析您的专业知识，调整每个任务的检索，并通过结果反馈进行自我纠正。三层混合RAG（向量+图+全文）。与任何 Ollama 模型一起在本地运行 — 没有来自 Fabrik-Codek 本身的出站网络调用。
description_en: "A personal cognitive architecture for understanding how you work. Builds a knowledge graph from your sessions, analyzes your expertise, adapts retrieval for each task, and self-corrects through outcome feedback. Three-layer hybrid RAG (vector + graph + full-text). Runs locally with any Ollama model—no outbound network calls from Fabrik-Codek itself."
description_ar: "بنية معرفية شخصية لكيفية عملك. تبني رسمًا بيانيًا للمعرفة من جلساتك، تحلل خبرتك، تكيّف الاسترجاع لكل مهمة، وتصحح ذاتها عبر تغذية راجعة من النتائج. RAG هجين ثلاثي الطبقات (متجهات + رسم بياني + نص كامل). يعمل محليًا مع أي نموذج Ollama — بدون اتصالات شبكية صادرة من Fabrik-Codek نفسه."
description_ms: "Arkitektur kognitif peribadi yang memahami cara anda bekerja. Bina graf pengetahuan berdasarkan Sesi anda, analisis kepakaran anda, laraskan capaian bagi setiap tugasan dan betulkan sendiri melalui maklum balas hasil. RAG hibrid tiga lapis (vektor+graf+teks penuh). Berjalan secara setempat dengan mana-mana model Ollama — tiada panggilan rangkaian keluar daripada Fabrik-Codek itu sendiri."
description_vi: "Kiến trúc nhận thức cá nhân hiểu cách bạn làm việc. Xây dựng đồ thị tri thức dựa trên Phiên của bạn, phân tích chuyên môn của bạn, điều chỉnh truy xuất cho từng tác vụ và tự sửa lỗi thông qua phản hồi kết quả. RAG lai ba lớp (vector + đồ thị + toàn văn). Chạy cục bộ với bất kỳ mô hình Ollama nào — không có cuộc gọi mạng ra ngoài từ chính Fabrik-Codek."
version: 1.10.0
homepage: https://github.com/ikchain/Fabrik-Codek
user-invocable: true
metadata:
  clawdbot:
    requires:
      bins: [fabrik]
      anyBins: [python3, python]
    homepage: https://github.com/ikchain/Fabrik-Codek
    os: [macos, linux]
    emoji: "🧠"
    configPaths:
      - "./data/embeddings/"
      - "./data/graphdb/"
      - "./data/profile/"
      - "./data/01-raw/outcomes/"
---

# Fabrik-Codek

> A 7B model that knows you is worth more than a 400B that doesn't.

Fabrik-Codek is a **personal cognitive architecture** that runs locally with any Ollama model. It doesn't just retrieve documents — it builds a knowledge graph from how you work, measures your expertise per topic, routes tasks to the right model with the right retrieval strategy, observes whether its responses actually helped, and refines itself over time.

## How It Works

1. **You work** — Fabrik-Codek captures code changes, session transcripts, decisions, and learnings in a local datalake
2. **Knowledge extraction** — An 11-step pipeline extracts entities and relationships into a knowledge graph alongside a vector DB
3. **Personal profiling** — Analyzes your datalake to learn your domain, stack, patterns, and tooling preferences
4. **Competence scoring** — Measures how deep your knowledge is per topic (Expert / Competent / Novice / Unknown)
5. **Adaptive routing** — Classifies each query by task type and topic, selects the right model, adapts retrieval depth, and builds a 3-layer system prompt
6. **Outcome tracking** — Infers whether responses were useful from conversational patterns (zero friction, no manual feedback)
7. **Self-correction** — Adjusts retrieval parameters for underperforming task/topic combinations

Every interaction feeds back into the system. Fabrik-Codek itself makes zero outbound network requests — it only connects to Ollama and optionally Meilisearch on localhost. Model downloads are handled by Ollama's own CLI (`ollama pull`), not by Fabrik-Codek.

## Setup

Configure as an MCP server in your `openclaw.json` or `~/.claude/settings.json`:

```json
{
  "mcpServers": {
    "fabrik-codek": {
      "command": "fabrik",
      "args": ["mcp"]
    }
  }
}
```

For network access (SSE transport):

```json
{
  "mcpServers": {
    "fabrik-codek": {
      "command": "fabrik",
      "args": ["mcp", "--transport", "sse", "--port", "8421"]
    }
  }
}
```

### First Run

After installing, initialize and build the knowledge base:

```bash
fabrik init                              # Set up config, download models
fabrik graph build --include-transcripts  # Build knowledge graph from sessions
fabrik rag index                         # Index datalake into vector DB
fabrik profile build                     # Build your personal profile
fabrik competence build                  # Build competence map
```

## Available MCP Tools

### fabrik_ask

Ask a question to the local LLM with optional context from the knowledge base. The Task Router automatically classifies your query, selects the right model based on your competence, adapts retrieval strategy, and builds a personalized system prompt.

- `use_rag=true` — vector search context
- `use_graph=true` — hybrid context (vector + graph + full-text)

Example: *"How should I handle database connection pooling?"*

### fabrik_search

Semantic vector search across your accumulated knowledge. Returns the most relevant documents, patterns, and examples by meaning — not just keywords.

Example: *"Find examples of retry logic with exponential backoff"*

### fabrik_graph_search

Traverse the knowledge graph to find entities (technologies, patterns, strategies) and their relationships. Useful for understanding how concepts connect in your experience.

- `depth` — how many hops to traverse (default: 2)

Example: *"What technologies are related to FastAPI in my knowledge graph?"*

### fabrik_fulltext_search

Full-text keyword search via Meilisearch. Use this for exact keyword or phrase matching when you know the specific terms. Optional — the system works without Meilisearch installed.

Example: *"Search for 'EXPLAIN ANALYZE' in my knowledge base"*

### fabrik_graph_stats

Knowledge graph statistics: entity count, edge count, connected components, type breakdown, and relation types.

### fabrik_status

System health check: Ollama availability, RAG engine, knowledge graph, full-text search, and datalake status.

## Available MCP Resources

| URI | Description |
|-----|-------------|
| `fabrik://status` | System component status |
| `fabrik://graph/stats` | Knowledge graph statistics |
| `fabrik://config` | Current configuration (sanitized) |

## When to Use Each Tool

| Scenario | Tool | Why |
|----------|------|-----|
| Coding question needing context | `fabrik_ask` with `use_graph=true` | Gets hybrid retrieval + personalized prompt |
| Find similar patterns or examples | `fabrik_search` | Semantic similarity across all knowledge |
| Understand how concepts relate | `fabrik_graph_search` | Graph traversal shows entity relationships |
| Find exact terms or phrases | `fabrik_fulltext_search` | BM25 keyword matching |
| Check if knowledge base is healthy | `fabrik_status` | Component health check |
| Understand knowledge distribution | `fabrik_graph_stats` | Entity/edge counts and types |

## The Cognitive Loop

The system gets smarter the more you use it:

```
You work → Flywheel captures it → Pipeline extracts knowledge
    ↑                                        ↓
Strategy Optimizer ← Outcome Tracker ← LLM responds with context
    ↓                                        ↑
    └──── adjusts retrieval ──→ Task Router ─┘
                                    ↓
                  Profile + Competence + task-specific prompt
```

- **Personal Profile** learns your domain, stack, and preferences from your datalake
- **Competence Model** scores expertise per topic using 4 signals (entry count, graph density, recency, outcome rate)
- **Task Router** classifies queries into 7 task types, detects topic, selects model, adapts retrieval
- **Outcome Tracker** infers response quality from conversational patterns (topic change = accepted, reformulation = rejected)
- **Strategy Optimizer** adjusts retrieval parameters for weak spots
- **Graph Temporal Decay** fades stale knowledge, reinforces recent activity
- **Semantic Drift Detection** alerts when an entity's context shifts between graph builds
- **Context Gate** decides whether to inject RAG context at all (skips for generic queries where context would be noise)
- **Relevance Filter** drops retrieved chunks with low query-text token overlap, preventing domain-specific knowledge from contaminating generic answers

## Requirements

- [Fabrik-Codek](https://github.com/ikchain/Fabrik-Codek) installed from source (`git clone` + `pip install -e ".[dev]"`)
- [Ollama](https://ollama.ai/) running locally with any model (e.g., `ollama pull qwen2.5-coder:7b`)
- Optional: [Meilisearch](https://meilisearch.com/) for full-text search (system works without it)

**Note on installation**: Fabrik-Codek is an **instruction-only skill** — there is no automated installer. You install it manually from the [GitHub repository](https://github.com/ikchain/Fabrik-Codek) via `git clone` + `pip install -e ".[dev]"`. This lets you audit the full source code before installing. The skill itself contains documentation and MCP server configuration, not executable code.

## Security & Privacy

### No external network calls

Fabrik-Codek makes **zero outbound network requests**. It connects only to services running on your own machine:

- **Ollama** at `localhost:11434` — your locally running LLM server (for inference and embeddings)
- **Meilisearch** at `localhost:7700` (optional) — your locally running search engine

No telemetry, no analytics, no phone-home. Verify in the source: `grep -r "requests\.\|httpx\.\|urllib" src/` — all HTTP calls target `localhost` only. The only network activity that occurs during setup is `ollama pull`, which is Ollama's own CLI downloading models from [ollama.ai/library](https://ollama.ai/library) — Fabrik-Codek does not initiate or control these downloads.

### What `fabrik init` does

`fabrik init` performs these local-only operations:

1. Checks Python version (>= 3.11)
2. Detects if Ollama is running at `localhost:11434`
3. Creates a `.env` config file in the current directory
4. Creates local data directories (`./data/embeddings/`, `./data/graphdb/`, `./data/profile/`)
5. Pulls Ollama models via `ollama pull` — models are downloaded **by Ollama itself** from [ollama.ai/library](https://ollama.ai/library), not by Fabrik-Codek

Fabrik-Codek does not download any files from any server. Model downloads are handled entirely by Ollama's own CLI.

### Data access scope

**Reads** (all local, all opt-in, never automatic):

| Path | What | When | Why |
|------|------|------|-----|
| `~/.claude/projects/*/` | Session transcript JSONL files (already on disk from Claude Code) | **Only** when you explicitly run `fabrik learn process` or `fabrik graph build --include-transcripts` | Extracts entities and reasoning patterns to build the knowledge graph. This path is NOT in `configPaths` because Fabrik-Codek does not write to it — it is read-only and user-initiated. |
| `./data/` or `FABRIK_DATALAKE_PATH` | Your datalake (training pairs, captures, metadata) | During `graph build`, `rag index`, `profile build`, `competence build` | Source data for building the knowledge base and personal profile |

**Writes** (all local):

| Path | What |
|------|------|
| `./data/embeddings/` | LanceDB vector index |
| `./data/graphdb/` | NetworkX knowledge graph (JSON) |
| `./data/profile/` | Personal profile, competence map, strategy overrides (JSON) |
| `./data/01-raw/outcomes/` | Outcome tracking records (JSONL) |

All paths are declared in the skill metadata `configPaths`. The skill never writes outside these directories.

### Network transport

- **Default: `stdio`** — no network listener, no ports opened, no exposure
- **Optional: `sse`** — starts an HTTP server bound to **`127.0.0.1:8421`** by default (localhost only, not reachable from other machines)
- If you change the SSE bind address to `0.0.0.0`, your indexed data would be accessible over the network. **Do not do this** without proper firewall/ACL rules

### Session transcript privacy

The `fabrik learn` command reads Claude Code session transcripts, which may contain sensitive data (code, credentials, conversation history). This command is **opt-in** — you must run it manually. It does not run in the background or on a schedule unless you explicitly configure `fabrik learn watch`. Review what's in your `~/.claude/projects/` before indexing.

### Source verification

Fully open source at [github.com/ikchain/Fabrik-Codek](https://github.com/ikchain/Fabrik-Codek) (MIT license). Clone the repo and audit before installing.

---

## 中文说明

# Fabrik-Codek

> 一个了解你的 7B 模型，胜过一个不了解你的 400B 模型。

Fabrik-Codek 是一个**个人认知架构**，可与任何 Ollama 模型一起在本地运行。它不仅仅检索文档 —— 它会根据你的工作方式构建知识图，按主题衡量你的专业水平，将任务路由到合适的模型并采用合适的检索策略，观察其响应是否真正起到了帮助，并随时间不断完善自身。

## 工作原理

1. **你工作** —— Fabrik-Codek 在本地数据湖中捕获代码变更、会话记录、决策和经验
2. **知识提取** —— 一个 11 步流水线将实体和关系提取到知识图中，并同时构建向量数据库
3. **个人画像** —— 分析你的数据湖，学习你的领域、技术栈、模式和工具偏好
4. **能力评分** —— 按主题衡量你的知识深度（Expert / Competent / Novice / Unknown）
5. **自适应路由** —— 按任务类型和主题对每个查询进行分类，选择合适的模型，调整检索深度，并构建一个 3 层系统提示
6. **结果跟踪** —— 从对话模式中推断响应是否有用（零摩擦，无需手动反馈）
7. **自我纠正** —— 针对表现不佳的任务/主题组合调整检索参数

每一次交互都会反馈到系统中。Fabrik-Codek 本身发起零次出站网络请求 —— 它只连接 localhost 上的 Ollama 和可选的 Meilisearch。模型下载由 Ollama 自身的 CLI（`ollama pull`）处理，而非由 Fabrik-Codek 处理。

## 设置

在你的 `openclaw.json` 或 `~/.claude/settings.json` 中将其配置为 MCP 服务器：

```json
{
  "mcpServers": {
    "fabrik-codek": {
      "command": "fabrik",
      "args": ["mcp"]
    }
  }
}
```

用于网络访问（SSE 传输）：

```json
{
  "mcpServers": {
    "fabrik-codek": {
      "command": "fabrik",
      "args": ["mcp", "--transport", "sse", "--port", "8421"]
    }
  }
}
```

### 首次运行

安装后，初始化并构建知识库：

```bash
fabrik init                              # Set up config, download models
fabrik graph build --include-transcripts  # Build knowledge graph from sessions
fabrik rag index                         # Index datalake into vector DB
fabrik profile build                     # Build your personal profile
fabrik competence build                  # Build competence map
```

## 可用的 MCP 工具

### fabrik_ask

向本地 LLM 提问，并可选地附带来自知识库的上下文。Task Router 会自动对你的查询进行分类，根据你的能力选择合适的模型，调整检索策略，并构建个性化的系统提示。

- `use_rag=true` —— 向量搜索上下文
- `use_graph=true` —— 混合上下文（向量 + 图 + 全文）

示例：*"How should I handle database connection pooling?"*

### fabrik_search

在你积累的知识上进行语义向量搜索。按语义（而非仅按关键词）返回最相关的文档、模式和示例。

示例：*"Find examples of retry logic with exponential backoff"*

### fabrik_graph_search

遍历知识图以查找实体（技术、模式、策略）及其关系。有助于理解概念在你的经验中是如何相互关联的。

- `depth` —— 要遍历的跳数（默认：2）

示例：*"What technologies are related to FastAPI in my knowledge graph?"*

### fabrik_fulltext_search

通过 Meilisearch 进行全文关键词搜索。当你知道具体术语时，使用它进行精确的关键词或短语匹配。可选 —— 系统在未安装 Meilisearch 的情况下也能工作。

示例：*"Search for 'EXPLAIN ANALYZE' in my knowledge base"*

### fabrik_graph_stats

知识图统计：实体数量、边数量、连通分量、类型分布和关系类型。

### fabrik_status

系统健康检查：Ollama 可用性、RAG 引擎、知识图、全文搜索和数据湖状态。

## 可用的 MCP 资源

| URI | 说明 |
|-----|-------------|
| `fabrik://status` | 系统组件状态 |
| `fabrik://graph/stats` | 知识图统计 |
| `fabrik://config` | 当前配置（已脱敏） |

## 何时使用各工具

| 场景 | 工具 | 原因 |
|----------|------|-----|
| 需要上下文的编码问题 | `fabrik_ask` 配合 `use_graph=true` | 获得混合检索 + 个性化提示 |
| 查找相似的模式或示例 | `fabrik_search` | 在全部知识上进行语义相似度匹配 |
| 理解概念之间如何关联 | `fabrik_graph_search` | 图遍历展示实体关系 |
| 查找精确的术语或短语 | `fabrik_fulltext_search` | BM25 关键词匹配 |
| 检查知识库是否健康 | `fabrik_status` | 组件健康检查 |
| 理解知识分布 | `fabrik_graph_stats` | 实体/边数量及类型 |

## 认知循环

系统使用得越多就越聪明：

```
You work → Flywheel captures it → Pipeline extracts knowledge
    ↑                                        ↓
Strategy Optimizer ← Outcome Tracker ← LLM responds with context
    ↓                                        ↑
    └──── adjusts retrieval ──→ Task Router ─┘
                                    ↓
                  Profile + Competence + task-specific prompt
```

- **Personal Profile** 从你的数据湖中学习你的领域、技术栈和偏好
- **Competence Model** 使用 4 个信号（条目数、图密度、时效性、结果率）按主题为专业水平评分
- **Task Router** 将查询分类为 7 种任务类型，检测主题，选择模型，调整检索
- **Outcome Tracker** 从对话模式推断响应质量（话题转换 = 接受，重新表述 = 拒绝）
- **Strategy Optimizer** 针对薄弱环节调整检索参数
- **Graph Temporal Decay** 让陈旧知识逐渐淡化，强化近期活动
- **Semantic Drift Detection** 在某个实体的上下文在两次图构建之间发生变化时发出提醒
- **Context Gate** 决定是否要注入 RAG 上下文（对于上下文会成为噪声的通用查询则跳过）
- **Relevance Filter** 丢弃与查询文本词元重叠度低的检索片段，防止特定领域知识污染通用回答

## 要求

- 从源码安装的 [Fabrik-Codek](https://github.com/ikchain/Fabrik-Codek)（`git clone` + `pip install -e ".[dev]"`）
- 在本地运行任意模型的 [Ollama](https://ollama.ai/)（例如 `ollama pull qwen2.5-coder:7b`）
- 可选：用于全文搜索的 [Meilisearch](https://meilisearch.com/)（系统无它也能工作）

**安装说明**：Fabrik-Codek 是一个**仅含指令的技能** —— 没有自动安装器。你需通过 `git clone` + `pip install -e ".[dev]"` 从 [GitHub 仓库](https://github.com/ikchain/Fabrik-Codek) 手动安装。这让你能在安装前审计完整源码。技能本身包含的是文档和 MCP 服务器配置，而非可执行代码。

## 安全与隐私

### 无外部网络调用

Fabrik-Codek 发起**零次出站网络请求**。它只连接运行在你自己机器上的服务：

- 位于 `localhost:11434` 的 **Ollama** —— 你本地运行的 LLM 服务器（用于推理和嵌入）
- 位于 `localhost:7700` 的 **Meilisearch**（可选）—— 你本地运行的搜索引擎

无遥测、无分析、无回传。可在源码中验证：`grep -r "requests\.\|httpx\.\|urllib" src/` —— 所有 HTTP 调用都仅指向 `localhost`。安装过程中发生的唯一网络活动是 `ollama pull`，那是 Ollama 自身的 CLI 从 [ollama.ai/library](https://ollama.ai/library) 下载模型 —— Fabrik-Codek 不会发起或控制这些下载。

### `fabrik init` 的作用

`fabrik init` 执行以下仅限本地的操作：

1. 检查 Python 版本（>= 3.11）
2. 检测 Ollama 是否运行在 `localhost:11434`
3. 在当前目录创建一个 `.env` 配置文件
4. 创建本地数据目录（`./data/embeddings/`、`./data/graphdb/`、`./data/profile/`）
5. 通过 `ollama pull` 拉取 Ollama 模型 —— 模型由 **Ollama 自身**从 [ollama.ai/library](https://ollama.ai/library) 下载，而非由 Fabrik-Codek 下载

Fabrik-Codek 不会从任何服务器下载任何文件。模型下载完全由 Ollama 自身的 CLI 处理。

### 数据访问范围

**读取**（全部本地、全部需主动选择、绝不自动）：

| 路径 | 内容 | 时机 | 原因 |
|------|------|------|-----|
| `~/.claude/projects/*/` | 会话记录 JSONL 文件（已由 Claude Code 写在磁盘上） | **仅**在你显式运行 `fabrik learn process` 或 `fabrik graph build --include-transcripts` 时 | 提取实体和推理模式以构建知识图。此路径不在 `configPaths` 中，因为 Fabrik-Codek 不会写入它 —— 它是只读的且由用户发起。 |
| `./data/` 或 `FABRIK_DATALAKE_PATH` | 你的数据湖（训练对、捕获数据、元数据） | 在 `graph build`、`rag index`、`profile build`、`competence build` 期间 | 用于构建知识库和个人画像的源数据 |

**写入**（全部本地）：

| 路径 | 内容 |
|------|------|
| `./data/embeddings/` | LanceDB 向量索引 |
| `./data/graphdb/` | NetworkX 知识图（JSON） |
| `./data/profile/` | 个人画像、能力图、策略覆盖项（JSON） |
| `./data/01-raw/outcomes/` | 结果跟踪记录（JSONL） |

所有路径都在技能元数据 `configPaths` 中声明。技能绝不会写入这些目录之外的地方。

### 网络传输

- **默认：`stdio`** —— 无网络监听器，不打开端口，无暴露
- **可选：`sse`** —— 启动一个默认绑定到 **`127.0.0.1:8421`** 的 HTTP 服务器（仅 localhost，其他机器无法访问）
- 如果你将 SSE 绑定地址改为 `0.0.0.0`，你的索引数据将可通过网络访问。在没有适当的防火墙/ACL 规则之前，**请勿这样做**

### 会话记录隐私

`fabrik learn` 命令会读取 Claude Code 会话记录，其中可能包含敏感数据（代码、凭证、对话历史）。此命令**需主动选择** —— 你必须手动运行它。除非你显式配置 `fabrik learn watch`，否则它不会在后台或按计划运行。在索引之前，请检查你的 `~/.claude/projects/` 中的内容。

### 源码验证

完全开源，地址为 [github.com/ikchain/Fabrik-Codek](https://github.com/ikchain/Fabrik-Codek)（MIT 许可证）。请克隆仓库并在安装前进行审计。
