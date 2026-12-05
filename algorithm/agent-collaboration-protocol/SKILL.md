---
name: agent-collaboration-protocol
description: |
  用于后端+前端构建的结构化多代理协作。当协调器需要就同一功能协调后端工程师和前端工程师时使用。由多角色构建请求触发，例如“使用 API 和 UI 构建仪表板”或“创建全栈功能”或任何需要后端（API、数据、基础设施）和前端（UI、模板、设计）工作的任务。
description_en: >-
  Structured multi-agent collaboration for backend + frontend builds. Use when an orchestrator needs to coordinate a backend engineer and a frontend engineer on the same feature. Triggered by multi-role build requests such as "build a dashboard with API and UI" or "create a full-stack feature" or any task requiring backend (API, data, infrastructure) and frontend (UI, templates, design) work.
description_ar: >-
  تعاون متعدد الوكلاء منظم لبناء الواجهة الخلفية والواجهة الأمامية. استخدمه عندما يحتاج المنسق إلى تنسيق مهندس الواجهة الخلفية ومهندس الواجهة الأمامية على الميزة نفسها. يُفعَّل بطلبات البناء متعددة الأدوار، مثل "بناء لوحة معلومات باستخدام API وUI" أو "إنشاء ميزة متكاملة" أو أي مهمة تتطلب عمل الواجهة الخلفية (API، البيانات، البنية التحتية) والواجهة الأمامية (UI، القوالب، التصميم).
description_ms: >-
  Kerjasama berbilang ejen berstruktur untuk pembinaan backend+frontend. Gunakan apabila penyelaras perlu menyelaraskan jurutera backend dan jurutera frontend untuk ciri yang sama. Dicetuskan oleh permintaan yang dibina oleh berbilang Peranan, contohnya "bina papan pemuka menggunakan API dan UI" atau "cipta ciri full-stack" atau sebarang tugas yang memerlukan kerja backend (API, data, infrastruktur) dan frontend (UI, templat, reka bentuk).
description_vi: >-
  Cộng tác đa tác nhân có cấu trúc để xây dựng backend + frontend. Sử dụng khi điều phối viên cần phối hợp kỹ sư backend và kỹ sư frontend cho cùng một tính năng. Kích hoạt bởi yêu cầu xây dựng đa Vai trò, ví dụ "xây dựng bảng điều khiển bằng API và UI" hoặc "tạo tính năng full-stack" hoặc bất kỳ tác vụ nào cần công việc backend (API, dữ liệu, hạ tầng) và frontend (UI, mẫu, thiết kế).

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
