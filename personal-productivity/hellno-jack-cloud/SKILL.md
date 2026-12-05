---
name: jack-cloud
description: |
  与 Jack 一起将 Web 服务部署到云。
  使用时机：您需要创建 API、网站或后端并实时部署它们。
  教授：项目创建、部署、数据库、日志和所有 Jack Cloud 服务。
description_en: "Deploy web services to the cloud with Jack. When to use: you need to create API, websites, or backends and deploy them live. Teaches: project creation, deployment, databases, logs, and all Jack Cloud services."
description_ar: "نشر خدمات الويب إلى السحابة مع Jack. حالات الاستخدام: تحتاج إلى إنشاء API أو موقع ويب أو خدمة خلفية ونشرها في الوقت الفعلي. يعلّم: إنشاء المشاريع، والنشر، وقواعد البيانات، والسجلات، وجميع خدمات Jack Cloud."
description_ms: "Deploy perkhidmatan web ke awan bersama Jack. Bila untuk digunakan: anda perlu mencipta API, laman web atau bahagian belakang dan deploy secara masa nyata. Mengajar: penciptaan projek, deployment, pangkalan data, log dan semua perkhidmatan Jack Cloud."
description_vi: "Triển khai dịch vụ web lên đám mây cùng Jack. Dùng khi: bạn cần tạo API, trang web hoặc backend và triển khai chúng theo thời gian thực. Hướng dẫn: tạo dự án, triển khai, cơ sở dữ liệu, nhật ký và mọi dịch vụ Jack Cloud."
homepage: https://getjack.org
metadata: {"clawdbot":{"emoji":"🃏","homepage":"https://github.com/getjack-org/skills","requires":{"bins":["node","npm"],"env":[]},"install":[{"id":"npm","kind":"npm","package":"@getjack/jack","bins":["jack"],"label":"Install Jack CLI (npm)"}]}}
allowed-tools: Read, Edit, Grep, Glob
---

# Jack Cloud — Deploy Anything from the Terminal

Jack deploys Cloudflare Workers projects in one command. Create an API, add a database, ship it live — all from the terminal.

## Install

```bash
npm i -g @getjack/jack
jack login
```

## External Endpoints

| Endpoint | Data Sent | Purpose |
|----------|-----------|---------|
| `auth.getjack.org` | OAuth tokens (GitHub/Google via WorkOS) | Authentication |
| `control.getjack.org` | Project metadata, source code during deploy | Project management and deployments |

## Security & Privacy

- `jack login` authenticates via browser OAuth (GitHub/Google via WorkOS). Auth token stored at `~/.config/jack/auth.json`
- No environment variables required — authentication is interactive
- Source code is uploaded during `jack ship` and deployed to Cloudflare Workers via Jack Cloud
- Project metadata (name, slug, deploy history) is stored on Jack Cloud
- No telemetry is sent without user consent (`jack telemetry` to configure)
- **npm package:** [@getjack/jack](https://www.npmjs.com/package/@getjack/jack) — open source CLI

## MCP Tools

If your agent has `mcp__jack__*` tools available, prefer those over CLI commands. They return structured JSON and are tracked automatically. The CLI equivalents are noted below for agents without MCP.

---

## Create & Deploy a Project

```bash
jack new my-api
```

This creates a project from a template, deploys it, and prints the live URL.

**Pick a template** when prompted (or pass `--template`):

| Template | What you get |
|----------|-------------|
| `api` | Hono API with example routes |
| `hello` | Minimal hello-world starter |
| `miniapp` | Full-stack app with frontend |
| `ai-chat` | AI chat app with streaming |
| `nextjs` | Next.js full-stack app |

Run `jack new` to see all available templates.

**MCP:** `mcp__jack__create_project` with `name` and `template` params.

After creation, your project is live at `https://<slug>.runjack.xyz`.

---

## Deploy Changes

After editing code, push changes live:

```bash
jack ship
```

For machine-readable output (useful in scripts and agents):

```bash
jack ship --json
```

Builds the project and deploys to production. Takes a few seconds.

**MCP:** `mcp__jack__deploy_project`

---

## Check Status

```bash
jack info
```

Shows: live URL, last deploy time, attached services (databases, storage, etc.).

**MCP:** `mcp__jack__get_project_status`

---

## Database (D1)

```bash
jack services db create                  # Add D1 database (auto-configures wrangler.jsonc)
jack db execute "SELECT * FROM users"    # Query data
jack db execute --json "SELECT ..."      # JSON output
jack db execute --write "INSERT INTO users (name, email) VALUES ('Alice', 'alice@example.com')"
jack db execute --write "CREATE TABLE posts (id INTEGER PRIMARY KEY, title TEXT, body TEXT, created_at TEXT DEFAULT CURRENT_TIMESTAMP)"
jack db execute "SELECT name FROM sqlite_master WHERE type='table'"   # View schema
jack db execute "PRAGMA table_info(users)"
```

After schema changes, redeploy with `jack ship`.

**MCP:** `mcp__jack__create_database`, `mcp__jack__execute_sql` (set `allow_write: true` for writes; DROP/TRUNCATE blocked by default).

---

## Logs

Stream production logs to debug issues:

```bash
jack logs
```

Shows real-time request/response logs. Press Ctrl+C to stop.

**MCP:** `mcp__jack__tail_logs` with `duration_ms` and `max_events` params for a bounded sample.

---

## Common Workflow: API with Database

```bash
# 1. Create project
jack new my-api --template api

# 2. Add database
jack services db create

# 3. Create tables
jack db execute --write "CREATE TABLE items (id INTEGER PRIMARY KEY, name TEXT, created_at TEXT DEFAULT CURRENT_TIMESTAMP)"

# 4. Edit src/index.ts — add routes that query the DB
#    Access DB via: c.env.DB (the D1 binding)

# 5. Deploy
jack ship

# 6. Verify
curl https://my-api.runjack.xyz/api/items
```

---

## Secrets

Store API keys and sensitive values:

```bash
# Set a secret (prompts for value)
jack secrets set STRIPE_SECRET_KEY

# Set multiple
jack secrets set API_KEY WEBHOOK_SECRET

# List secrets (names only, values hidden)
jack secrets list
```

Secrets are available in your worker as `c.env.SECRET_NAME`. Redeploy after adding secrets:

```bash
jack ship
```

---

## Project Structure

```
my-project/
├── src/
│   └── index.ts          # Worker entry point
├── wrangler.jsonc        # Config: bindings, routes, compatibility
├── package.json
└── .jack/
    └── project.json      # Links to Jack Cloud
```

- `wrangler.jsonc` defines D1 bindings, environment vars, compatibility flags
- `.jack/project.json` links the local directory to your Jack Cloud project
- `src/index.ts` is the main entry point — typically a Hono app

---

## Advanced Services

### Storage (R2)

```bash
jack services storage create          # Create R2 bucket
jack services storage list            # List buckets
jack services storage info            # Bucket details
```

Access in worker via `c.env.BUCKET` binding. Use for file uploads, images, assets.

**MCP:** `mcp__jack__create_storage_bucket`, `mcp__jack__list_storage_buckets`, `mcp__jack__get_storage_info`

### Vector Search (Vectorize)

```bash
jack services vectorize create                    # Create index (768 dims, cosine)
jack services vectorize create --dimensions 1536  # Custom dimensions
jack services vectorize list
jack services vectorize info
```

Access via `c.env.VECTORIZE_INDEX` binding. Use for semantic search, RAG, embeddings.

**MCP:** `mcp__jack__create_vectorize_index`, `mcp__jack__list_vectorize_indexes`, `mcp__jack__get_vectorize_info`

### Cron Scheduling

```bash
jack services cron create "*/15 * * * *"   # Every 15 minutes
jack services cron create "0 * * * *"      # Every hour
jack services cron list
jack services cron test "0 9 * * MON"      # Validate + show next runs
```

Your worker needs a `scheduled()` handler or `POST /__scheduled` route.

**MCP:** `mcp__jack__create_cron`, `mcp__jack__list_crons`, `mcp__jack__test_cron`

### Custom Domains

```bash
jack domain connect app.example.com      # Reserve domain
jack domain assign app.example.com       # Assign to current project
jack domain unassign app.example.com     # Unassign
jack domain disconnect app.example.com   # Fully remove
```

Follow the DNS instructions printed after `assign`. Typically add a CNAME record.

---

## List Projects

```bash
jack ls           # List all your projects
jack info my-api  # Details for a specific project
jack open my-api  # Open in browser
```

**MCP:** `mcp__jack__list_projects` with optional `filter` (all, local, deployed, cloud).

---

## Troubleshooting

| Problem | Fix |
|---------|-----|
| "Not authenticated" | Run `jack login` |
| "No wrangler config found" | Run from a jack project directory |
| "Database not found" | Run `jack services db create` |
| Deploy fails | Check `jack logs` for errors, fix code, `jack ship` again |
| Need to start over | `jack new` creates a fresh project |

---

## Reference

- [Services deep dive](reference/services-guide.md) — detailed patterns for each service
- [Jack documentation](https://docs.getjack.org)

---

## 中文说明

# Jack Cloud —— 从终端部署任何东西

Jack 用一条命令部署 Cloudflare Workers 项目。创建 API、添加数据库、上线发布 —— 全部在终端完成。

## 安装

```bash
npm i -g @getjack/jack
jack login
```

## 外部端点

| 端点 | 发送的数据 | 用途 |
|----------|-----------|---------|
| `auth.getjack.org` | OAuth 令牌（通过 WorkOS 的 GitHub/Google） | 身份验证 |
| `control.getjack.org` | 项目元数据、部署期间的源代码 | 项目管理和部署 |

## 安全与隐私

- `jack login` 通过浏览器 OAuth（通过 WorkOS 的 GitHub/Google）进行身份验证。认证令牌存储在 `~/.config/jack/auth.json`
- 无需环境变量 —— 身份验证是交互式的
- 源代码在 `jack ship` 期间上传，并通过 Jack Cloud 部署到 Cloudflare Workers
- 项目元数据（名称、slug、部署历史）存储在 Jack Cloud 上
- 未经用户同意不发送遥测数据（用 `jack telemetry` 配置）
- **npm 包：** [@getjack/jack](https://www.npmjs.com/package/@getjack/jack) —— 开源 CLI

## MCP 工具

如果你的代理可使用 `mcp__jack__*` 工具，请优先使用它们而非 CLI 命令。它们返回结构化的 JSON 并被自动跟踪。下文为没有 MCP 的代理标注了等效的 CLI 命令。

---

## 创建并部署项目

```bash
jack new my-api
```

这会从模板创建一个项目、部署它，并打印出实时 URL。

提示时**选择一个模板**（或传入 `--template`）：

| 模板 | 你会得到什么 |
|----------|-------------|
| `api` | 带示例路由的 Hono API |
| `hello` | 最小的 hello-world 起始模板 |
| `miniapp` | 带前端的全栈应用 |
| `ai-chat` | 带流式传输的 AI 聊天应用 |
| `nextjs` | Next.js 全栈应用 |

运行 `jack new` 以查看所有可用模板。

**MCP：** 带 `name` 和 `template` 参数的 `mcp__jack__create_project`。

创建后，你的项目在 `https://<slug>.runjack.xyz` 上线。

---

## 部署改动

编辑代码后，将改动推送上线：

```bash
jack ship
```

获取机器可读的输出（在脚本和代理中很有用）：

```bash
jack ship --json
```

构建项目并部署到生产环境。耗时几秒。

**MCP：** `mcp__jack__deploy_project`

---

## 检查状态

```bash
jack info
```

显示：实时 URL、上次部署时间、附加的服务（数据库、存储等）。

**MCP：** `mcp__jack__get_project_status`

---

## 数据库（D1）

```bash
jack services db create                  # Add D1 database (auto-configures wrangler.jsonc)
jack db execute "SELECT * FROM users"    # Query data
jack db execute --json "SELECT ..."      # JSON output
jack db execute --write "INSERT INTO users (name, email) VALUES ('Alice', 'alice@example.com')"
jack db execute --write "CREATE TABLE posts (id INTEGER PRIMARY KEY, title TEXT, body TEXT, created_at TEXT DEFAULT CURRENT_TIMESTAMP)"
jack db execute "SELECT name FROM sqlite_master WHERE type='table'"   # View schema
jack db execute "PRAGMA table_info(users)"
```

修改 schema 后，用 `jack ship` 重新部署。

**MCP：** `mcp__jack__create_database`、`mcp__jack__execute_sql`（写入时设置 `allow_write: true`；默认阻止 DROP/TRUNCATE）。

---

## 日志

流式输出生产日志以调试问题：

```bash
jack logs
```

显示实时的请求/响应日志。按 Ctrl+C 停止。

**MCP：** 带 `duration_ms` 和 `max_events` 参数的 `mcp__jack__tail_logs`，用于有界采样。

---

## 常见工作流：带数据库的 API

```bash
# 1. Create project
jack new my-api --template api

# 2. Add database
jack services db create

# 3. Create tables
jack db execute --write "CREATE TABLE items (id INTEGER PRIMARY KEY, name TEXT, created_at TEXT DEFAULT CURRENT_TIMESTAMP)"

# 4. Edit src/index.ts — add routes that query the DB
#    Access DB via: c.env.DB (the D1 binding)

# 5. Deploy
jack ship

# 6. Verify
curl https://my-api.runjack.xyz/api/items
```

---

## 密钥

存储 API 密钥和敏感值：

```bash
# Set a secret (prompts for value)
jack secrets set STRIPE_SECRET_KEY

# Set multiple
jack secrets set API_KEY WEBHOOK_SECRET

# List secrets (names only, values hidden)
jack secrets list
```

密钥在你的 worker 中以 `c.env.SECRET_NAME` 形式可用。添加密钥后重新部署：

```bash
jack ship
```

---

## 项目结构

```
my-project/
├── src/
│   └── index.ts          # Worker entry point
├── wrangler.jsonc        # Config: bindings, routes, compatibility
├── package.json
└── .jack/
    └── project.json      # Links to Jack Cloud
```

- `wrangler.jsonc` 定义 D1 绑定、环境变量、兼容性标志
- `.jack/project.json` 将本地目录链接到你的 Jack Cloud 项目
- `src/index.ts` 是主入口点 —— 通常是一个 Hono 应用

---

## 高级服务

### 存储（R2）

```bash
jack services storage create          # Create R2 bucket
jack services storage list            # List buckets
jack services storage info            # Bucket details
```

在 worker 中通过 `c.env.BUCKET` 绑定访问。用于文件上传、图像、资源。

**MCP：** `mcp__jack__create_storage_bucket`、`mcp__jack__list_storage_buckets`、`mcp__jack__get_storage_info`

### 向量搜索（Vectorize）

```bash
jack services vectorize create                    # Create index (768 dims, cosine)
jack services vectorize create --dimensions 1536  # Custom dimensions
jack services vectorize list
jack services vectorize info
```

通过 `c.env.VECTORIZE_INDEX` 绑定访问。用于语义搜索、RAG、嵌入。

**MCP：** `mcp__jack__create_vectorize_index`、`mcp__jack__list_vectorize_indexes`、`mcp__jack__get_vectorize_info`

### Cron 调度

```bash
jack services cron create "*/15 * * * *"   # Every 15 minutes
jack services cron create "0 * * * *"      # Every hour
jack services cron list
jack services cron test "0 9 * * MON"      # Validate + show next runs
```

你的 worker 需要一个 `scheduled()` 处理器或 `POST /__scheduled` 路由。

**MCP：** `mcp__jack__create_cron`、`mcp__jack__list_crons`、`mcp__jack__test_cron`

### 自定义域名

```bash
jack domain connect app.example.com      # Reserve domain
jack domain assign app.example.com       # Assign to current project
jack domain unassign app.example.com     # Unassign
jack domain disconnect app.example.com   # Fully remove
```

按 `assign` 之后打印的 DNS 说明操作。通常添加一条 CNAME 记录。

---

## 列出项目

```bash
jack ls           # List all your projects
jack info my-api  # Details for a specific project
jack open my-api  # Open in browser
```

**MCP：** 带可选 `filter`（all、local、deployed、cloud）的 `mcp__jack__list_projects`。

---

## 故障排查

| 问题 | 解决方法 |
|---------|-----|
| "Not authenticated" | 运行 `jack login` |
| "No wrangler config found" | 从 jack 项目目录运行 |
| "Database not found" | 运行 `jack services db create` |
| 部署失败 | 检查 `jack logs` 中的错误，修复代码，再次 `jack ship` |
| 需要重新开始 | `jack new` 会创建一个全新项目 |

---

## 参考

- [Services deep dive](reference/services-guide.md) —— 每个服务的详细模式
- [Jack documentation](https://docs.getjack.org)
