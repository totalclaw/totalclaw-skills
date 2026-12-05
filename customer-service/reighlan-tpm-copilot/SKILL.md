---
name: tpm-copilot
description: |
  面向技术项目经理和项目经理的人工智能操作系统。从 Jira、Linear、GitHub 和日历中提取数据，以自动生成状态报告、跟踪风险和阻碍因素、管理会议工作流程、映射依赖关系并提供利益相关者仪表板。在以下情况下使用：(1) 生成状态报告或程序更新，(2) 跟踪风险、阻碍因素或陈旧票据，(3) 准备会议议程或提取行动项目，(4) 映射跨团队依赖关系，(5) 创建利益相关者仪表板，(6) 监控冲刺运行状况或速度，(7) 编写执行摘要，或 (8) 自动化任何 TPM/PM 工作流程。
description_en: "An AI operating system for technical program managers and project managers. Pulls data from Jira, Linear, GitHub, and calendars to auto-generate status reports, track risks and blockers, manage meeting workflows, map dependencies, and provide stakeholder dashboards. Use when: (1) generating status reports or program updates, (2) tracking risks, blockers, or stale tickets, (3) preparing meeting agendas or extracting action items, (4) mapping cross-team dependencies, (5) creating stakeholder dashboards, (6) monitoring sprint health or velocity, (7) writing executive summaries, or (8) automating any TPM/PM workflow."
description_ar: "نظام تشغيل بالذكاء الاصطناعي لمديري المشاريع التقنية ومديري المشاريع. يستخرج البيانات من Jira وLinear و GitHub والتقويم لإنشاء تقارير الحالة تلقائيًا، وتتبع المخاطر والعوائق، وإدارة سير عمل الاجتماعات، ورسم خرائط التبعيات، وتقديم لوحات معلومات لأصحاب المصلحة. استخدمه في الحالات التالية: (1) إنشاء تقرير حالة أو تحديث برنامج، (2) تتبع المخاطر أو العوائق أو التذاكر القديمة، (3) إعداد جدول أعمال اجتماع أو استخراج بنود إجراء، (4) رسم خرائط التبعيات بين الفرق، (5) إنشاء لوحة معلومات لأصحاب المصلحة، (6) مراقبة صحة السبرنت أو سرعته، (7) كتابة ملخص تنفيذي، أو (8) أتمتة أي سير عمل لمدير مشروع تقني/مدير مشروع."
description_ms: "Sistem pengendalian AI untuk pengurus projek teknikal dan pengurus projek. Ekstrak data daripada Jira, Linear, GitHub dan kalendar untuk menjana laporan status secara automatik, menjejak risiko dan halangan, mengurus aliran kerja mesyuarat, memetakan kebergantungan dan menyediakan papan pemuka pihak berkepentingan. Gunakan apabila: (1) menjana laporan status atau kemas kini program, (2) menjejak risiko, halangan atau tiket lapuk, (3) menyediakan agenda mesyuarat atau mengekstrak item tindakan, (4) memetakan kebergantungan merentas pasukan, (5) mencipta papan pemuka pihak berkepentingan, (6) memantau kesihatan atau kelajuan sprint, (7) menulis ringkasan eksekutif, atau (8) mengautomasikan mana-mana aliran kerja TPM/PM."
description_vi: "Hệ điều hành AI dành cho quản lý dự án kỹ thuật và quản lý dự án. Trích xuất dữ liệu từ Jira, Linear, GitHub và lịch để tự động tạo báo cáo trạng thái, theo dõi rủi ro và điểm nghẽn, quản lý quy trình họp, ánh xạ phụ thuộc và cung cấp bảng điều khiển cho các bên liên quan. Sử dụng khi: (1) tạo báo cáo trạng thái hoặc cập nhật chương trình, (2) theo dõi rủi ro, điểm nghẽn hoặc ticket tồn đọng, (3) chuẩn bị chương trình họp hoặc trích xuất mục hành động, (4) ánh xạ phụ thuộc giữa các nhóm, (5) tạo bảng điều khiển cho các bên liên quan, (6) giám sát tình trạng sprint hoặc tốc độ, (7) viết tóm tắt điều hành, hoặc (8) tự động hóa bất kỳ quy trình TPM/PM nào."

---

# TPM Copilot

Your AI program management operator. Pulls from Jira, Linear, GitHub, and calendars — synthesizes everything into status reports, risk alerts, meeting prep, and stakeholder dashboards.

## Setup

### Dependencies

```bash
pip3 install requests
```

For GitHub: install `gh` CLI and authenticate (`gh auth login`).

### API Connections (configure in `config.json`)

- **Jira** — `JIRA_BASE_URL`, `JIRA_EMAIL`, `JIRA_API_TOKEN` (Atlassian API token)
- **Linear** — `LINEAR_API_KEY`
- **GitHub** — uses `gh` CLI (already authenticated) or `GITHUB_TOKEN`
- **Slack** — `SLACK_WEBHOOK_URL` (for report delivery)
- **Calendar** — iCal URL or Google Calendar API

Not all required — skill adapts to what's configured.

### Workspace

```
tpm/
├── config.json           # API keys, project settings, team config
├── programs/             # Per-program data
│   └── program-name/
│       ├── config.json   # Program-specific settings (board IDs, repos, teams)
│       ├── reports/      # Generated status reports
│       ├── risks/        # Risk register snapshots
│       └── dependencies/ # Dependency maps
├── templates/            # Report templates
├── meetings/             # Meeting notes and action items
└── state.json            # Persistent state (last check timestamps, etc.)
```

Run `scripts/init-workspace.sh` to create this structure.

## Core Workflows

### 1. Status Report Generator

The flagship workflow. Pulls from all connected tools, generates audience-specific reports.

```bash
scripts/status-report.sh --program "my-program" --audience exec
scripts/status-report.sh --program "my-program" --audience eng
scripts/status-report.sh --program "my-program" --audience full
scripts/status-report.sh --program "my-program" --audience exec --deliver slack
```

**Data pulled:**
- Jira/Linear: sprint progress, tickets by status, velocity, blockers, recent completions
- GitHub: PRs merged/open/stale, CI status, release tags
- Calendar: upcoming milestones, meetings this week

**Audience formats:**
- **exec** — 3-5 bullet executive summary, RAG status per workstream, top risks, key decisions needed. Under 200 words.
- **eng** — sprint metrics, PR review queue, blockers, velocity trends, upcoming deadlines
- **full** — comprehensive program update with all sections, dependencies, action items

**Delivery options:**
- stdout (default) — prints to terminal
- slack — posts to configured webhook
- email — sends via Resend/SMTP
- confluence — creates/updates a Confluence page
- file — saves to `programs/<name>/reports/`

### 2. Risk & Blocker Radar

Proactive scanning for problems before they become crises.

```bash
scripts/risk-radar.sh --program "my-program"
scripts/risk-radar.sh --program "my-program" --alert     # Send alerts for new risks
scripts/risk-radar.sh --program "my-program" --history    # Show risk trends
```

**Auto-detected risks:**
- **Stale tickets** — no updates in N days (configurable, default 5)
- **Blocked tickets** — status = blocked, or flagged
- **PR review bottlenecks** — PRs open >48h without review
- **Sprint scope creep** — tickets added mid-sprint
- **Missed commitments** — tickets rolled over from previous sprint
- **CI failures** — broken builds on main branch
- **Dependency delays** — upstream team's deliverables slipping

**Risk register** maintained as JSON in `programs/<name>/risks/`:
```json
{
  "id": "RISK-001",
  "severity": "high",
  "category": "delivery",
  "title": "Auth service migration blocked on Team B API",
  "detected_at": "2026-02-24",
  "source": "jira_blocked_ticket",
  "ticket": "PROJ-1234",
  "status": "open",
  "mitigation": "",
  "owner": ""
}
```

### 3. Meeting Autopilot

Automate meeting prep, notes processing, and follow-up tracking.

```bash
scripts/meeting-prep.sh --program "my-program" --type standup
scripts/meeting-prep.sh --program "my-program" --type sprint-review
scripts/meeting-prep.sh --program "my-program" --type exec-sync
scripts/meeting-prep.sh --program "my-program" --type program-review

scripts/process-notes.sh --file meeting-notes.md         # Extract action items
scripts/action-tracker.sh --program "my-program"          # Show overdue actions
scripts/action-tracker.sh --program "my-program" --create-tickets  # Create Jira tickets for actions
```

**Meeting types and auto-generated agendas:**
- **standup** — yesterday's completions, today's focus, blockers (from Jira)
- **sprint-review** — sprint metrics, completed work, demos, carry-over items
- **exec-sync** — program RAG, top risks, decisions needed, timeline status
- **program-review** — full workstream status, dependencies, resource needs

**Notes processing:**
- Parse markdown notes for action items (lines starting with `AI:`, `TODO:`, `ACTION:`, or `[ ]`)
- Extract owners and due dates
- Optionally create Jira/Linear tickets
- Track completion status across meetings

### 4. Dependency Tracker

Map and monitor cross-team dependencies.

```bash
scripts/dependency-map.sh --program "my-program"           # Generate dependency map
scripts/dependency-map.sh --program "my-program" --check   # Check for slips
scripts/dependency-map.sh --program "my-program" --alert   # Alert on at-risk dependencies
```

**Sources:**
- Jira issue links (blocks/is-blocked-by)
- Jira/Linear labels (e.g., `depends-on:team-b`)
- Manual entries in `programs/<name>/dependencies/deps.json`

**Output:**
- Markdown dependency table with status
- Critical path highlighting
- Alert when upstream dependencies slip

### 5. Program Dashboard

Quick terminal dashboard for program health.

```bash
scripts/dashboard.sh --program "my-program"
```

Shows:
- Overall RAG status
- Sprint progress (% complete, days remaining)
- Open risks by severity
- PR review queue
- Upcoming milestones
- Action items overdue

## Configuration

### Program Config (`programs/<name>/config.json`)

```json
{
  "name": "Project Phoenix",
  "workstreams": [
    {
      "name": "Backend",
      "jira_project": "PHX",
      "jira_board_id": "123",
      "github_repos": ["org/backend-api"],
      "team_lead": "Alice"
    },
    {
      "name": "Frontend",
      "jira_project": "PHX",
      "jira_board_id": "124",
      "github_repos": ["org/web-app"],
      "team_lead": "Bob"
    }
  ],
  "milestones": [
    {"name": "Alpha Release", "date": "2026-03-15", "status": "on-track"},
    {"name": "Beta Release", "date": "2026-04-30", "status": "on-track"}
  ],
  "stakeholders": {
    "exec": ["vp-eng@company.com"],
    "eng": ["#eng-phoenix-slack-channel"],
    "full": ["phoenix-team@company.com"]
  },
  "settings": {
    "stale_ticket_days": 5,
    "pr_review_threshold_hours": 48,
    "sprint_length_weeks": 2,
    "tracker": "jira"
  }
}
```

### Tracker Selection

Set `settings.tracker` to `"jira"` or `"linear"`. Scripts auto-adapt API calls accordingly.

## Cron Integration

- **Daily standup prep** — generate at 8:30 AM before standup
- **Daily risk scan** — run at end of day, alert on new risks
- **Weekly status report** — generate and deliver Monday AM
- **Action item follow-up** — check overdue items daily
- **Sprint boundary** — auto-generate sprint review data on last day of sprint

## References

- `references/jira-setup.md` — Jira API authentication and project configuration
- `references/linear-setup.md` — Linear API setup and GraphQL queries
- `references/report-templates.md` — Customizing report formats and sections
- `references/risk-categories.md` — Risk taxonomy and severity definitions
