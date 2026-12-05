---
name: cairn
description: 使用 Markdown 文件对 AI 代理进行项目管理。安装并使用 cairn CLI 来创建项目、管理任务、跟踪状态并通过 Markdown 文件的共享工作区协调人类与人工智能的协作。
description_en: "Use Markdown files for project management of AI agents. Install and use cairn CLI to create projects, manage tasks, track status, and coordinate human-AI collaboration through the sharing of Markdown files Workspace."
description_ar: "استخدم ملفات Markdown لإدارة مشروع وكلاء الذكاء الاصطناعي. قم بتثبيت واستخدام cairn CLI لإنشاء المشاريع وإدارة المهام وتتبع الحالة وتنسيق التعاون بين الإنسان والذكاء الاصطناعي من خلال مشاركة ملفات Markdown مساحة العمل."
description_ms: "Pengurusan projek untuk ejen AI menggunakan fail Markdown. Pasang dan gunakan cairn CLI untuk mencipta projek, mengurus tugas, menjejak status dan menyelaraskan kerjasama manusia-AI melalui Ruang Kerja fail Markdown."
description_vi: "Quản lý dự án cho tác nhân AI bằng tệp Markdown. Cài đặt và sử dụng cairn CLI để tạo dự án, quản lý tác vụ, theo dõi trạng thái và điều phối cộng tác giữa con người và AI thông qua Không gian làm việc chia sẻ của tệp Markdown."

---

# Cairn — AI-Native Project Management

Cairn gives you and your AI agent a shared workspace of markdown files for managing projects and tasks. Statuses are the shared language. Any AI that can read files is ready to go.

## Installation

```bash
npm install -g cairn-work
cairn onboard
```

`cairn onboard` creates `~/cairn/` with auto-generated context files (`AGENTS.md` and `.cairn/planning.md`) that agents read automatically.

## Community

- Follow [@letcairnwork](https://x.com/letcairnwork) on X
- Visit [letcairn.work](https://letcairn.work/)
- [Submit issues](https://github.com/letcairnwork/cairn-cli/issues)
- [Join the discussion](https://github.com/letcairnwork/cairn-cli/discussions)

## Core Commands

### Workspace

- `cairn status` — Overview with task counts
- `cairn my` — Your assigned tasks
- `cairn active` — All in-progress tasks
- `cairn doctor` — Diagnose workspace health

### Projects & Tasks

- `cairn create project "Name" --description "..." --objective "..."` — Create a project with charter
- `cairn create task "Name" --project <slug> --description "..." --objective "..."` — Create a task
- `cairn list tasks [--status pending,in_progress] [--project slug]` — List tasks with filters
- `cairn search "keyword"` — Find tasks by content

### Task Workflow

- `cairn start <task-slug>` — Begin work (sets `in_progress`)
- `cairn note <task-slug> "Progress update"` — Add a status note
- `cairn artifact <task-slug> "Artifact Name"` — Create a linked deliverable
- `cairn done <task-slug>` — Finish work (moves to `review` or `completed`)
- `cairn block <task-slug> "Reason"` — Mark as blocked

### Maintenance

- `cairn update-skill` — Refresh context files after CLI updates
- `cairn upgrade` — Update CLI to latest version

## Workspace Structure

```
~/cairn/
  AGENTS.md                  # Agent context (auto-generated)
  .cairn/planning.md         # Planning guide (auto-generated)
  projects/
    project-slug/
      charter.md             # Why, success criteria, context
      artifacts/             # Deliverables (design docs, proposals, etc.)
      tasks/                 # Individual task markdown files
  inbox/                     # Ideas to triage
  memory/                    # Workspace memory
```

## Statuses

`pending` → `next_up` → `in_progress` → `review` → `completed` (or `blocked` at any point)

## Autonomy Levels

Set per-task to control how much the agent can do:
- **propose** — Agent plans only, finishes in `review`
- **draft** — Agent does work, you approve before shipping
- **execute** — Full autonomy, finishes as `completed`

## Tips

- Run `cairn onboard` first — it sets up everything the agent needs.
- Use `cairn my` to see your current workload at a glance.
- Artifacts (`cairn artifact`) create linked deliverables stored with the project.
- All data is plain markdown with YAML frontmatter — version control friendly.
