---
name: agent-collaboration-protocol
description: 面向后端 + 前端构建的结构化多智能体协作。当编排者需要协调一名后端工程师和一名前端工程师共同开发同一功能时使用。由多角色构建请求触发，例如"构建一个带 API 和 UI 的仪表盘""创建一个全栈功能"，或任何同时需要后端（API、数据、基础设施）和前端（UI、模板、设计）工作的任务。
description_en: >-
  Structured multi-agent collaboration for backend + frontend builds. Use when an orchestrator needs to coordinate a backend engineer and a frontend engineer working on the same feature. Triggered by multi-role build requests such as "build a dashboard with an API and UI," "create a full-stack feature," or any task requiring both backend (API, data, infrastructure) and frontend (UI, templates, design) work.
description_ar: >-
  تعاون متعدد الوكلاء المهيكل لبناء الواجهة الخلفية والواجهة الأمامية. يُستخدم عندما يحتاج المنسّق إلى تنسيق مهندس واجهة خلفية ومهندس واجهة أمامية لتطوير الميزة نفسها معًا. يُفعَّل بواسطة طلبات بناء متعددة الأدوار، مثل "ابنِ لوحة تحكم مع API وواجهة مستخدم" أو "أنشئ ميزة متكاملة"، أو أي مهمة تتطلب في الوقت نفسه عملًا على الواجهة الخلفية (API، البيانات، البنية التحتية) والواجهة الأمامية (واجهة المستخدم، القوالب، التصميم).
description_ms: >-
  Kerjasama berbilang ejen berstruktur untuk pembinaan bahagian belakang + bahagian hadapan. Digunakan apabila pengaturcara perlu menyelaraskan seorang jurutera bahagian belakang dan seorang jurutera bahagian hadapan untuk membangunkan ciri yang sama. Dicetuskan oleh permintaan pembinaan berbilang peranan, seperti "bina papan pemuka dengan API dan UI", "cipta ciri timbunan penuh", atau mana-mana tugas yang memerlukan kerja bahagian belakang (API, data, infrastruktur) dan bahagian hadapan (UI, templat, reka bentuk) serentak.
description_vi: >-
  Cộng tác đa tác nhân có cấu trúc cho phát triển backend + frontend. Dùng khi người điều phối cần phối hợp một kỹ sư backend và một kỹ sư frontend cùng phát triển một tính năng. Được kích hoạt bởi yêu cầu xây dựng đa vai trò, ví dụ "xây dựng một dashboard có API và UI", "tạo một tính năng full-stack", hoặc bất kỳ tác vụ nào cần đồng thời công việc backend (API, dữ liệu, hạ tầng) và frontend (UI, template, thiết kế).
---

# Agent Collaboration Protocol

## How It Works

Three roles collaborate through a shared workspace:

| Role | Responsibility |
|------|---------------|
| **Orchestrator** | Defines the contract, spawns both builders, verifies integration, merges |
| **Backend Engineer** | Writes API code, data models, infrastructure |
| **Frontend Engineer** | Writes UI components, templates, styles |

The contract lives in `shared/build-{YYYYMMDD}/`. Both builders write to the same directory. The orchestrator inspects and merges when both are done.

## Workflow

### Step 1: Orchestrator Creates the Build Directory and Contract

```
shared/build-{YYYYMMDD}/
  SPEC.md          ← Integration contract
  backend/         ← Backend Engineer writes here
  frontend/        ← Frontend Engineer writes here
  integration.md   ← Both update as they work
```

Write `SPEC.md` with these sections:

```markdown
# SPEC: {Feature Name}

## Contract
- API base path, auth scheme, content type
- Data models (all entities, fields, types, relationships)
- Endpoints (method, path, request/response shapes)
- Error format

## Routes
Backend Engineer implements these. Frontend Engineer consumes them.

## UI Components
Frontend Engineer builds these. Backend Engineer doesn't touch them.

## Success Criteria
Observable behavior. Not "tests pass" — "user can log in and see calendar."
```

### Step 2: Orchestrator Spawns Agents

Spawn two subagents with `sessions_spawn`:

**Backend Engineer:**
```
task: >
  Implement the API spec in shared/build-{YYYYMMDD}/SPEC.md.
  Write all backend code to shared/build-{YYYYMMDD}/backend/.
  Update shared/build-{YYYYMMDD}/integration.md with progress.
  Use {backend framework} (FastAPI, Express, etc.).
```

**Frontend Engineer:**
```
task: >
  Implement the UI for the spec in shared/build-{YYYYMMDD}/SPEC.md.
  Write all frontend code to shared/build-{YYYYMMDD}/frontend/.
  Use the API contract in SPEC.md for your fetch calls.
  Update shared/build-{YYYYMMDD}/integration.md with progress.
  Use {frontend stack} (HTMX+Tailwind, React, etc.).
```

Set `mode: "run"` for one-shot completion.

### Step 3: Both Build Simultaneously

**Backend Engineer writes to** `shared/build-{YYYYMMDD}/backend/`:
- Router/handler code
- Data models and schemas
- Config and infrastructure files
- Updates `integration.md` with progress and any blockers

**Frontend Engineer writes to** `shared/build-{YYYYMMDD}/frontend/`:
- UI components / templates
- Styles and layout
- API client code
- Updates `integration.md` with progress and any blockers

### Step 4: Orchestrator Verifies and Merges

1. Read `integration.md` from both agents
2. Inspect files in `backend/` and `frontend/`
3. Verify API responses match UI expectations
4. If mismatches found, send corrections to the responsible agent
5. Move code to production paths
6. Archive the build directory (or delete it)

## Setup Script

Run once per project to initialize the collaboration structure:

```
scripts/init_collab.sh /path/to/project
```

Creates `shared/` with template `SPEC.md` and `.gitignore`.

## Reference Files

For deeper patterns and templates:
- `references/spec-template.md` — Full SPEC.md template with examples
- `references/integration-log.md` — integration.md status format
- `references/handoff-format.md` — Task handoff message template

## When Not to Use

- Single-file changes (just do it directly)
- Solo tasks that don't cross backend/frontend boundaries
- Bug fixes that are purely backend or purely frontend
- Tasks where one agent can handle both sides (use a single subagent instead)

## Limitations

- Requires the `sessions_spawn` tool (OpenClaw v1.0+)
- Works best with model pairs that have complementary strengths (e.g., backend-specialized + frontend-specialized)
- Not a replacement for a design system — frontend engineer should have access to design tokens separately

---

## 中文说明

# 智能体协作协议

## 工作原理

三个角色通过一个共享工作区进行协作：

| 角色 | 职责 |
|------|---------------|
| **Orchestrator（编排者）** | 定义契约，派生两个构建者，验证集成，合并成果 |
| **Backend Engineer（后端工程师）** | 编写 API 代码、数据模型、基础设施 |
| **Frontend Engineer（前端工程师）** | 编写 UI 组件、模板、样式 |

契约存放在 `shared/build-{YYYYMMDD}/` 中。两个构建者都写入同一目录。当双方都完成后，编排者进行检查并合并。

## 工作流

### 步骤 1：编排者创建构建目录和契约

```
shared/build-{YYYYMMDD}/
  SPEC.md          ← Integration contract
  backend/         ← Backend Engineer writes here
  frontend/        ← Frontend Engineer writes here
  integration.md   ← Both update as they work
```

编写 `SPEC.md`，包含以下章节：

```markdown
# SPEC: {Feature Name}

## Contract
- API base path, auth scheme, content type
- Data models (all entities, fields, types, relationships)
- Endpoints (method, path, request/response shapes)
- Error format

## Routes
Backend Engineer implements these. Frontend Engineer consumes them.

## UI Components
Frontend Engineer builds these. Backend Engineer doesn't touch them.

## Success Criteria
Observable behavior. Not "tests pass" — "user can log in and see calendar."
```

### 步骤 2：编排者派生智能体

使用 `sessions_spawn` 派生两个子智能体：

**后端工程师：**
```
task: >
  Implement the API spec in shared/build-{YYYYMMDD}/SPEC.md.
  Write all backend code to shared/build-{YYYYMMDD}/backend/.
  Update shared/build-{YYYYMMDD}/integration.md with progress.
  Use {backend framework} (FastAPI, Express, etc.).
```

**前端工程师：**
```
task: >
  Implement the UI for the spec in shared/build-{YYYYMMDD}/SPEC.md.
  Write all frontend code to shared/build-{YYYYMMDD}/frontend/.
  Use the API contract in SPEC.md for your fetch calls.
  Update shared/build-{YYYYMMDD}/integration.md with progress.
  Use {frontend stack} (HTMX+Tailwind, React, etc.).
```

设置 `mode: "run"` 以实现一次性完成。

### 步骤 3：双方同时构建

**后端工程师写入** `shared/build-{YYYYMMDD}/backend/`：
- 路由 / 处理器代码
- 数据模型和 schema
- 配置和基础设施文件
- 在 `integration.md` 中更新进度和任何阻塞点

**前端工程师写入** `shared/build-{YYYYMMDD}/frontend/`：
- UI 组件 / 模板
- 样式和布局
- API 客户端代码
- 在 `integration.md` 中更新进度和任何阻塞点

### 步骤 4：编排者验证并合并

1. 阅读两个智能体提交的 `integration.md`
2. 检查 `backend/` 和 `frontend/` 中的文件
3. 验证 API 响应与 UI 的期望相匹配
4. 如发现不一致，向相应的智能体发送修正指示
5. 将代码迁移到生产路径
6. 归档构建目录（或将其删除）

## 初始化脚本

每个项目运行一次以初始化协作结构：

```
scripts/init_collab.sh /path/to/project
```

创建 `shared/`，附带模板 `SPEC.md` 和 `.gitignore`。

## 参考文件

如需更深入的模式和模板：
- `references/spec-template.md` — 带示例的完整 SPEC.md 模板
- `references/integration-log.md` — integration.md 状态格式
- `references/handoff-format.md` — 任务交接消息模板

## 不适用场景

- 单文件改动（直接做即可）
- 不跨越后端/前端边界的单独任务
- 纯后端或纯前端的缺陷修复
- 一个智能体即可同时处理两侧的任务（改用单个子智能体）

## 局限性

- 需要 `sessions_spawn` 工具（OpenClaw v1.0+）
- 与具有互补优势的模型搭配效果最佳（例如后端专精 + 前端专精）
- 不能替代设计系统——前端工程师应能单独访问设计令牌
