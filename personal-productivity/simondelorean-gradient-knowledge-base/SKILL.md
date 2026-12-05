---
name: gradient-knowledge-base
description: |
  DigitalOcean 梯度知识库的社区技能（非官方）。
  构建RAG管道：在DO Spaces中存储文档，配置数据源，
  管理索引，并运行语义或混合搜索查询。
description_en: "Community skill (unofficial) for DigitalOcean Gradient Knowledge Base. Build RAG pipelines: store documents in DO Spaces, configure data sources, manage indexes, and run semantic or hybrid search queries."
description_ar: "مهارة مجتمعية (غير رسمية) لقاعدة معرفة DigitalOcean Gradient. ابنِ خط أنابيب RAG: خزّن المستندات في DO Spaces، واضبط مصادر البيانات، وأدر الفهارس، وشغّل استعلامات بحث دلالية أو هجينة."
description_ms: "Kemahiran komuniti untuk pangkalan pengetahuan DigitalOcean Gradient (tidak rasmi). Bina saluran RAG: simpan dokumen dalam DO Spaces, konfigurasikan sumber data, urus indeks dan jalankan carian semantik atau carian hibrid."
description_vi: "Kỹ năng cộng đồng (không chính thức) cho cơ sở tri thức DigitalOcean Gradient. Xây dựng pipeline RAG: lưu tài liệu trong DO Spaces, cấu hình nguồn dữ liệu, quản lý chỉ mục và chạy truy vấn tìm kiếm ngữ nghĩa hoặc kết hợp."
files: ["scripts/*"]
homepage: https://github.com/Rogue-Iteration/TheBigClaw
metadata:
  clawdbot:
    emoji: "📚"
    primaryEnv: DO_API_TOKEN
    requires:
      env:
        - DO_API_TOKEN
        - DO_SPACES_ACCESS_KEY
        - DO_SPACES_SECRET_KEY
        - GRADIENT_API_KEY
      bins:
        - python3
      pip:
        - requests>=2.31.0
        - boto3>=1.34.0
  author: Rogue Iteration
  version: "0.1.4"
  tags: ["digitalocean", "gradient-ai", "knowledge-base", "rag", "semantic-search", "do-spaces"]
---

# 🦞 Gradient AI — Knowledge Bases & RAG

> ⚠️ **This is an unofficial community skill**, not maintained by DigitalOcean. Use at your own risk.

> *"A lobster never forgets. Neither should your agent." — the KB lobster*

Build a [Retrieval-Augmented Generation](https://docs.digitalocean.com/products/gradient-ai-platform/details/features/#retrieval-augmented-generation-rag) pipeline using DigitalOcean's Gradient Knowledge Bases. Store your documents in DO Spaces, index them into a managed Knowledge Base (backed by OpenSearch), and query them with semantic or hybrid search.

## Architecture

```
Your Agent                   DigitalOcean
┌─────────────┐     upload    ┌──────────────┐
│  Documents  │ ──────────▶  │  DO Spaces   │
└─────────────┘              │  (S3-compat) │
                              └──────┬───────┘
                                     │ auto-index
                              ┌──────▼───────┐
                              │ Knowledge    │
                              │ Base (KBaaS) │
                              │ ┌──────────┐ │
                              │ │OpenSearch│ │
                              │ └──────────┘ │
                              └──────┬───────┘
                                     │ retrieve
┌─────────────┐     answer    ┌──────▼───────┐
│  Your Agent │ ◀──────────  │  RAG Results │
│  + LLM      │              │  + Citations │
└─────────────┘              └──────────────┘
```

📖 *[Knowledge Base docs](https://docs.digitalocean.com/products/gradient-ai-platform/how-to/create-manage-knowledge-bases/)*

## API Endpoints

This skill connects to three official DigitalOcean service endpoints:

| Hostname | Purpose | Docs |
|----------|---------|------|
| `api.digitalocean.com` | KB management (create, list, delete, data sources) | [DO API Reference](https://docs.digitalocean.com/reference/api/) |
| `kbaas.do-ai.run` | KB retrieval — semantic/hybrid search queries | [KB Retrieval docs](https://docs.digitalocean.com/products/gradient-ai-platform/how-to/create-manage-knowledge-bases/) |
| `inference.do-ai.run` | LLM chat completions for RAG synthesis | [Inference docs](https://docs.digitalocean.com/products/gradient-ai-platform/how-to/use-serverless-inference/) |
| `<region>.digitaloceanspaces.com` | S3-compatible object storage | [Spaces docs](https://docs.digitalocean.com/products/spaces/) |

All endpoints are owned and operated by DigitalOcean. The `*.do-ai.run` hostnames are the Gradient AI Platform's service domains.

## Authentication

This skill uses **two different credentials** — think of it as a two-claw approach:

| Credential | Used For | Env Var |
|------------|----------|---------|
| DO API Token | KB management, indexing, queries | `DO_API_TOKEN` |
| Gradient API Key | LLM inference for RAG synthesis | `GRADIENT_API_KEY` |
| Spaces Keys | S3-compatible uploads | `DO_SPACES_ACCESS_KEY` + `DO_SPACES_SECRET_KEY` |

> **Credential scoping:** Use minimally-scoped tokens. Create a dedicated [Model Access Key](https://docs.digitalocean.com/products/gradient-ai-platform/how-to/manage-access-keys/) for `GRADIENT_API_KEY`. For `DO_API_TOKEN`, use a [scoped API token](https://docs.digitalocean.com/reference/api/create-personal-access-token/) with only Knowledge Base and Spaces permissions. Avoid using your account-root token.

Optional but recommended:
```bash
export GRADIENT_KB_UUID="your-kb-uuid"     # Default KB for queries
export DO_SPACES_BUCKET="your-bucket"      # Default bucket for uploads
export DO_SPACES_ENDPOINT="https://nyc3.digitaloceanspaces.com"
```

---

## Tools

### 📦 Store Documents in Spaces

Upload files to DO Spaces for Knowledge Base indexing. This is the storage layer — documents land here before being indexed.

```bash
# Upload a file
python3 gradient_spaces.py --upload /path/to/report.md --bucket my-kb-data

# Upload with a key prefix (folder structure)
python3 gradient_spaces.py --upload report.md --bucket my-kb-data --prefix "research/2026-02-15/"

# List files in a bucket
python3 gradient_spaces.py --list --bucket my-kb-data

# List files with a prefix filter
python3 gradient_spaces.py --list --bucket my-kb-data --prefix "research/"

# Delete a file
python3 gradient_spaces.py --delete "research/old_report.md" --bucket my-kb-data
```

📖 *[DO Spaces docs](https://docs.digitalocean.com/products/spaces/)*

---

### 🏗️ Create and Manage Knowledge Bases

Full CRUD for Knowledge Bases. Create them programmatically instead of clicking through the console like a land-dweller.

```bash
# List all Knowledge Bases
python3 gradient_kb_manage.py --list

# Create a new KB
python3 gradient_kb_manage.py --create --name "My Research KB" --region nyc3

# Show details for a specific KB
python3 gradient_kb_manage.py --show --kb-uuid "your-kb-uuid"

# Delete a KB (⚠️ permanent!)
python3 gradient_kb_manage.py --delete --kb-uuid "your-kb-uuid"
```

📖 *[Create KBs via API](https://docs.digitalocean.com/products/gradient-ai-platform/how-to/create-manage-knowledge-bases/)*

---

### 📁 Manage Data Sources

Connect your Spaces bucket (or web URLs) to a Knowledge Base. This is what tells the KB "index these documents."

```bash
# Add a DO Spaces data source
python3 gradient_kb_manage.py --add-source \
  --kb-uuid "your-kb-uuid" \
  --bucket my-kb-data \
  --prefix "research/"

# List data sources for a KB
python3 gradient_kb_manage.py --list-sources --kb-uuid "your-kb-uuid"

# Trigger re-indexing (auto-detects the data source)
python3 gradient_kb_manage.py --reindex --kb-uuid "your-kb-uuid"

# Trigger re-indexing for a specific source
python3 gradient_kb_manage.py --reindex --kb-uuid "your-kb-uuid" --source-uuid "ds-uuid"
```

> **🦞 Pro tip: Auto-indexing.** If your KB has auto-indexing enabled, you can skip manual re-index triggers. The KB will detect changes in your Spaces bucket automatically. Configure it in the [DigitalOcean Console](https://cloud.digitalocean.com) → Knowledge Base → Settings.

---

### 🔍 Query the Knowledge Base

Search your indexed documents with semantic or hybrid queries. This is where the magic happens — your documents become answers.

```bash
# Basic query
python3 gradient_kb_query.py --query "What happened with the Q4 earnings?"

# Control number of results
python3 gradient_kb_query.py --query "Revenue trends" --num-results 20

# Tune hybrid search balance (see below)
python3 gradient_kb_query.py --query "$CAKE price movement" --alpha 0.5

# JSON output (for piping to other tools)
python3 gradient_kb_query.py --query "SEC filings summary" --json
```

**Direct API call:**
```bash
curl -s https://kbaas.do-ai.run/v1/{kb-uuid}/retrieve \
  -H "Authorization: Bearer $DO_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What happened with Q4 earnings?",
    "num_results": 10,
    "alpha": 0.5
  }'
```

📖 *[KB retrieval API](https://docs.digitalocean.com/products/gradient-ai-platform/how-to/create-manage-knowledge-bases/#query-a-knowledge-base)*

---

### 🎛️ The `alpha` Parameter — Hybrid Search Tuning

This is the secret sauce. The `alpha` parameter controls the balance between **lexical** (keyword) and **semantic** (meaning) search:

| Alpha | Behavior | Best For |
|-------|----------|----------|
| `0.0` | Pure lexical (keyword matching) | Exact terms: ticker symbols, filing numbers, dates |
| `0.5` | Balanced hybrid | General research queries |
| `1.0` | Pure semantic (meaning-based) | Open-ended: "what happened with...", "summarize..." |

> **🦞 Rule of claw:** Start at `0.5`. Go lower when searching for specific things (`$CAKE`, `10-K`, `2026-02-15`). Go higher when exploring ideas ("What's the market sentiment?").

---

### 🧠 RAG-Enhanced Queries

The full pipeline: query the KB → build a context prompt → call an LLM to synthesize. One command, complete answers with citations.

```bash
python3 gradient_kb_query.py \
  --query "Summarize all research on $CAKE" \
  --rag \
  --model "openai-gpt-oss-120b"
```

This automatically:
1. 🔍 Queries the Knowledge Base for relevant documents
2. 📝 Builds a prompt with the retrieved context
3. 🤖 Calls the LLM to synthesize an answer

> **Note:** RAG queries call the [Gradient Inference API](https://docs.digitalocean.com/products/gradient-ai-platform/how-to/use-serverless-inference/) under the hood, so you'll need `GRADIENT_API_KEY` set. If you have the `gradient-inference` skill loaded too, you're all set.

---

## Advanced Configuration

### Embedding Models & Chunking

When creating a Knowledge Base, you can choose how documents are split into searchable chunks:

| Strategy | How It Works | Best For |
|----------|-------------|----------|
| **Section-based** | Splits on document structure (headings, paragraphs) | Structured reports |
| **Semantic** | Splits on meaning boundaries | Narrative content |
| **Hierarchical** | Preserves document hierarchy in chunks | Technical docs |
| **Fixed-length** | Equal-sized chunks | Uniform data |

Configure these in the [DigitalOcean Console](https://cloud.digitalocean.com) when creating the KB, or via the API's `embedding_model` and chunking parameters.

📖 *[KB configuration options](https://docs.digitalocean.com/products/gradient-ai-platform/details/features/#retrieval-augmented-generation-rag)*

---

## CLI Reference

All scripts accept `--json` for machine-readable output.

```
gradient_spaces.py      --upload FILE | --list | --delete KEY
                        [--bucket NAME] [--prefix PATH] [--key KEY] [--json]

gradient_kb_manage.py   --list | --create | --show | --delete
                        | --list-sources | --add-source | --reindex
                        [--kb-uuid UUID] [--source-uuid UUID]
                        [--name NAME] [--region REGION] [--bucket NAME]
                        [--prefix PATH] [--json]

gradient_kb_query.py    --query TEXT [--kb-uuid UUID] [--num-results N]
                        [--alpha F] [--rag] [--model ID] [--json]
```

## Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `DO_API_TOKEN` | ✅ | DO API token (scopes: GenAI + Spaces) |
| `DO_SPACES_ACCESS_KEY` | ✅ | Spaces access key |
| `DO_SPACES_SECRET_KEY` | ✅ | Spaces secret key |
| `DO_SPACES_ENDPOINT` | Optional | Spaces endpoint (default: `https://nyc3.digitaloceanspaces.com`) |
| `DO_SPACES_BUCKET` | Optional | Default bucket name |
| `GRADIENT_KB_UUID` | Optional | Default KB UUID (saves typing `--kb-uuid` every time) |
| `GRADIENT_API_KEY` | For RAG | Needed when using `--rag` for LLM synthesis |

## External Endpoints

| Endpoint | Purpose |
|----------|---------|
| `https://kbaas.do-ai.run/v1/{uuid}/retrieve` | KB retrieval API |
| `https://api.digitalocean.com/v2/gen-ai/knowledge_bases/` | KB management API |
| `https://{region}.digitaloceanspaces.com` | DO Spaces (S3-compatible) |

## Security & Privacy

- Your `DO_API_TOKEN` is sent as a Bearer token to `api.digitalocean.com` and `kbaas.do-ai.run`
- Spaces credentials are used for S3-compatible uploads to `{region}.digitaloceanspaces.com`
- Documents you upload become **private** in your Spaces bucket by default
- KB queries are scoped to your account — no cross-tenant access
- No credentials or data are sent to any third-party endpoints

## Trust Statement

> By using this skill, documents and queries are sent to DigitalOcean's Knowledge Base
> and Spaces APIs. Only install if you trust DigitalOcean with the documents you index.

## Important Notes

- Documents uploaded to Spaces are **private by default**
- Re-indexing is **best-effort** — if the API call fails, auto-indexing kicks in on its own schedule
- The retrieval API returns document **chunks**, not full documents
- Deleting a KB is **permanent** — the indexed data is gone. The source files in Spaces are not affected.

---

## 中文说明

# 🦞 Gradient AI — 知识库与 RAG

> ⚠️ **这是一个非官方的社区技能**，并非由 DigitalOcean 维护。使用风险自负。

> *"龙虾永不遗忘，你的代理也不该遗忘。" — KB 龙虾*

使用 DigitalOcean 的 Gradient 知识库构建一条 [检索增强生成](https://docs.digitalocean.com/products/gradient-ai-platform/details/features/#retrieval-augmented-generation-rag) 管道。将文档存储在 DO Spaces 中，将其索引到托管的知识库（由 OpenSearch 支持），并通过语义或混合搜索进行查询。

## 架构

```
Your Agent                   DigitalOcean
┌─────────────┐     upload    ┌──────────────┐
│  Documents  │ ──────────▶  │  DO Spaces   │
└─────────────┘              │  (S3-compat) │
                              └──────┬───────┘
                                     │ auto-index
                              ┌──────▼───────┐
                              │ Knowledge    │
                              │ Base (KBaaS) │
                              │ ┌──────────┐ │
                              │ │OpenSearch│ │
                              │ └──────────┘ │
                              └──────┬───────┘
                                     │ retrieve
┌─────────────┐     answer    ┌──────▼───────┐
│  Your Agent │ ◀──────────  │  RAG Results │
│  + LLM      │              │  + Citations │
└─────────────┘              └──────────────┘
```

📖 *[知识库文档](https://docs.digitalocean.com/products/gradient-ai-platform/how-to/create-manage-knowledge-bases/)*

## API 端点

此技能连接到三个官方 DigitalOcean 服务端点：

| 主机名 | 用途 | 文档 |
|----------|---------|------|
| `api.digitalocean.com` | KB 管理（创建、列出、删除、数据源） | [DO API Reference](https://docs.digitalocean.com/reference/api/) |
| `kbaas.do-ai.run` | KB 检索 — 语义/混合搜索查询 | [KB Retrieval docs](https://docs.digitalocean.com/products/gradient-ai-platform/how-to/create-manage-knowledge-bases/) |
| `inference.do-ai.run` | 用于 RAG 综合的 LLM 聊天补全 | [Inference docs](https://docs.digitalocean.com/products/gradient-ai-platform/how-to/use-serverless-inference/) |
| `<region>.digitaloceanspaces.com` | 兼容 S3 的对象存储 | [Spaces docs](https://docs.digitalocean.com/products/spaces/) |

所有端点均由 DigitalOcean 拥有和运营。`*.do-ai.run` 主机名是 Gradient AI 平台的服务域名。

## 认证

此技能使用**两种不同的凭据**——可以把它想象成一种"双钳"方式：

| 凭据 | 用途 | 环境变量 |
|------------|----------|---------|
| DO API Token | KB 管理、索引、查询 | `DO_API_TOKEN` |
| Gradient API Key | 用于 RAG 综合的 LLM 推理 | `GRADIENT_API_KEY` |
| Spaces Keys | 兼容 S3 的上传 | `DO_SPACES_ACCESS_KEY` + `DO_SPACES_SECRET_KEY` |

> **凭据作用域：** 使用作用域最小化的令牌。为 `GRADIENT_API_KEY` 创建一个专用的 [Model Access Key](https://docs.digitalocean.com/products/gradient-ai-platform/how-to/manage-access-keys/)。对于 `DO_API_TOKEN`，使用仅具有知识库和 Spaces 权限的 [作用域 API 令牌](https://docs.digitalocean.com/reference/api/create-personal-access-token/)。避免使用你的账户根令牌。

可选但推荐：
```bash
export GRADIENT_KB_UUID="your-kb-uuid"     # Default KB for queries
export DO_SPACES_BUCKET="your-bucket"      # Default bucket for uploads
export DO_SPACES_ENDPOINT="https://nyc3.digitaloceanspaces.com"
```

---

## 工具

### 📦 在 Spaces 中存储文档

将文件上传到 DO Spaces 以供知识库索引。这是存储层——文档在被索引之前先落在这里。

```bash
# Upload a file
python3 gradient_spaces.py --upload /path/to/report.md --bucket my-kb-data

# Upload with a key prefix (folder structure)
python3 gradient_spaces.py --upload report.md --bucket my-kb-data --prefix "research/2026-02-15/"

# List files in a bucket
python3 gradient_spaces.py --list --bucket my-kb-data

# List files with a prefix filter
python3 gradient_spaces.py --list --bucket my-kb-data --prefix "research/"

# Delete a file
python3 gradient_spaces.py --delete "research/old_report.md" --bucket my-kb-data
```

📖 *[DO Spaces 文档](https://docs.digitalocean.com/products/spaces/)*

---

### 🏗️ 创建和管理知识库

知识库的完整 CRUD。以编程方式创建它们，而不是像个旱鸭子那样在控制台里一路点击。

```bash
# List all Knowledge Bases
python3 gradient_kb_manage.py --list

# Create a new KB
python3 gradient_kb_manage.py --create --name "My Research KB" --region nyc3

# Show details for a specific KB
python3 gradient_kb_manage.py --show --kb-uuid "your-kb-uuid"

# Delete a KB (⚠️ permanent!)
python3 gradient_kb_manage.py --delete --kb-uuid "your-kb-uuid"
```

📖 *[通过 API 创建 KB](https://docs.digitalocean.com/products/gradient-ai-platform/how-to/create-manage-knowledge-bases/)*

---

### 📁 管理数据源

将你的 Spaces 存储桶（或网页 URL）连接到知识库。这就是告诉 KB"索引这些文档"的方式。

```bash
# Add a DO Spaces data source
python3 gradient_kb_manage.py --add-source \
  --kb-uuid "your-kb-uuid" \
  --bucket my-kb-data \
  --prefix "research/"

# List data sources for a KB
python3 gradient_kb_manage.py --list-sources --kb-uuid "your-kb-uuid"

# Trigger re-indexing (auto-detects the data source)
python3 gradient_kb_manage.py --reindex --kb-uuid "your-kb-uuid"

# Trigger re-indexing for a specific source
python3 gradient_kb_manage.py --reindex --kb-uuid "your-kb-uuid" --source-uuid "ds-uuid"
```

> **🦞 专业提示：自动索引。** 如果你的 KB 启用了自动索引，你可以跳过手动的重新索引触发。KB 会自动检测你 Spaces 存储桶中的更改。在 [DigitalOcean 控制台](https://cloud.digitalocean.com) → Knowledge Base → Settings 中进行配置。

---

### 🔍 查询知识库

通过语义或混合查询搜索你已索引的文档。这就是魔法发生的地方——你的文档变成了答案。

```bash
# Basic query
python3 gradient_kb_query.py --query "What happened with the Q4 earnings?"

# Control number of results
python3 gradient_kb_query.py --query "Revenue trends" --num-results 20

# Tune hybrid search balance (see below)
python3 gradient_kb_query.py --query "$CAKE price movement" --alpha 0.5

# JSON output (for piping to other tools)
python3 gradient_kb_query.py --query "SEC filings summary" --json
```

**直接 API 调用：**
```bash
curl -s https://kbaas.do-ai.run/v1/{kb-uuid}/retrieve \
  -H "Authorization: Bearer $DO_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What happened with Q4 earnings?",
    "num_results": 10,
    "alpha": 0.5
  }'
```

📖 *[KB 检索 API](https://docs.digitalocean.com/products/gradient-ai-platform/how-to/create-manage-knowledge-bases/#query-a-knowledge-base)*

---

### 🎛️ `alpha` 参数 — 混合搜索调优

这是秘密配方。`alpha` 参数控制**词法**（关键词）搜索与**语义**（含义）搜索之间的平衡：

| Alpha | 行为 | 最适用于 |
|-------|----------|----------|
| `0.0` | 纯词法（关键词匹配） | 精确术语：股票代码、备案编号、日期 |
| `0.5` | 平衡混合 | 一般性研究查询 |
| `1.0` | 纯语义（基于含义） | 开放式问题："发生了什么……"、"总结……" |

> **🦞 钳之法则：** 从 `0.5` 开始。当搜索具体事物时（`$CAKE`、`10-K`、`2026-02-15`）调低。当探索想法时（"市场情绪如何？"）调高。

---

### 🧠 RAG 增强查询

完整的管道：查询 KB → 构建上下文提示 → 调用 LLM 进行综合。一条命令，得到带引用的完整答案。

```bash
python3 gradient_kb_query.py \
  --query "Summarize all research on $CAKE" \
  --rag \
  --model "openai-gpt-oss-120b"
```

它会自动：
1. 🔍 查询知识库以获取相关文档
2. 📝 用检索到的上下文构建提示
3. 🤖 调用 LLM 综合出答案

> **注意：** RAG 查询在底层调用 [Gradient Inference API](https://docs.digitalocean.com/products/gradient-ai-platform/how-to/use-serverless-inference/)，因此你需要设置 `GRADIENT_API_KEY`。如果你也加载了 `gradient-inference` 技能，那就一切就绪了。

---

## 高级配置

### 嵌入模型与分块

创建知识库时，你可以选择文档如何被切分为可搜索的块：

| 策略 | 工作原理 | 最适用于 |
|----------|-------------|----------|
| **Section-based** | 按文档结构切分（标题、段落） | 结构化报告 |
| **Semantic** | 按含义边界切分 | 叙事性内容 |
| **Hierarchical** | 在块中保留文档层级 | 技术文档 |
| **Fixed-length** | 等大小的块 | 均匀数据 |

在创建 KB 时于 [DigitalOcean 控制台](https://cloud.digitalocean.com) 中配置这些，或通过 API 的 `embedding_model` 和分块参数进行配置。

📖 *[KB 配置选项](https://docs.digitalocean.com/products/gradient-ai-platform/details/features/#retrieval-augmented-generation-rag)*

---

## CLI 参考

所有脚本都接受 `--json` 以输出机器可读格式。

```
gradient_spaces.py      --upload FILE | --list | --delete KEY
                        [--bucket NAME] [--prefix PATH] [--key KEY] [--json]

gradient_kb_manage.py   --list | --create | --show | --delete
                        | --list-sources | --add-source | --reindex
                        [--kb-uuid UUID] [--source-uuid UUID]
                        [--name NAME] [--region REGION] [--bucket NAME]
                        [--prefix PATH] [--json]

gradient_kb_query.py    --query TEXT [--kb-uuid UUID] [--num-results N]
                        [--alpha F] [--rag] [--model ID] [--json]
```

## 环境变量

| 变量 | 是否必需 | 描述 |
|----------|----------|-------------|
| `DO_API_TOKEN` | ✅ | DO API 令牌（作用域：GenAI + Spaces） |
| `DO_SPACES_ACCESS_KEY` | ✅ | Spaces 访问密钥 |
| `DO_SPACES_SECRET_KEY` | ✅ | Spaces 密钥 |
| `DO_SPACES_ENDPOINT` | 可选 | Spaces 端点（默认：`https://nyc3.digitaloceanspaces.com`） |
| `DO_SPACES_BUCKET` | 可选 | 默认存储桶名称 |
| `GRADIENT_KB_UUID` | 可选 | 默认 KB UUID（省去每次都输入 `--kb-uuid`） |
| `GRADIENT_API_KEY` | 用于 RAG | 使用 `--rag` 进行 LLM 综合时需要 |

## 外部端点

| 端点 | 用途 |
|----------|---------|
| `https://kbaas.do-ai.run/v1/{uuid}/retrieve` | KB 检索 API |
| `https://api.digitalocean.com/v2/gen-ai/knowledge_bases/` | KB 管理 API |
| `https://{region}.digitaloceanspaces.com` | DO Spaces（兼容 S3） |

## 安全与隐私

- 你的 `DO_API_TOKEN` 作为 Bearer 令牌发送到 `api.digitalocean.com` 和 `kbaas.do-ai.run`
- Spaces 凭据用于向 `{region}.digitaloceanspaces.com` 进行兼容 S3 的上传
- 你上传的文档默认在你的 Spaces 存储桶中为**私有**
- KB 查询的作用域限定于你的账户——不存在跨租户访问
- 不会向任何第三方端点发送凭据或数据

## 信任声明

> 使用此技能时，文档和查询会被发送到 DigitalOcean 的知识库
> 和 Spaces API。仅在你信任 DigitalOcean 处理你所索引的文档时才安装。

## 重要说明

- 上传到 Spaces 的文档**默认为私有**
- 重新索引是**尽力而为**的——如果 API 调用失败，自动索引会按其自身的计划启动
- 检索 API 返回的是文档**块**，而非完整文档
- 删除 KB 是**永久性的**——已索引的数据会消失。Spaces 中的源文件不受影响。
