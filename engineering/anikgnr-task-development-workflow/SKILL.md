---
name: task-development-workflow
description: TDD 优先的开发工作流程，具有结构化规划、任务跟踪和基于 PR 的代码审查。在构建需要澄清阶段、规划审批关口、Trello 任务管理、测试驱动开发、Git 分支策略以及与审阅者的 PR 反馈循环的软件项目时使用。
description_en: "A TDD-first development process with structured planning, task tracking, and PR-based code reviews. Used when building software projects that require clarification phases, planning approval gates, Trello task management, test-driven development, Git branching strategies, and PR feedback loops with reviewers."
description_ar: "عملية تطوير TDD الأولى مع التخطيط المنظم وتتبع المهام ومراجعات التعليمات البرمجية المستندة إلى العلاقات العامة. يُستخدم عند إنشاء مشاريع برمجية تتطلب مراحل التوضيح، وبوابات الموافقة على التخطيط، وإدارة مهام Trello، والتطوير القائم على الاختبار، واستراتيجيات تفرع Git، وحلقات تعليقات العلاقات العامة مع المراجعين."
description_ms: "Aliran kerja pembangunan berasaskan TDD dengan perancangan berstruktur, penjejakan tugas dan semakan kod berasaskan PR. Gunakan semasa membina projek perisian yang memerlukan fasa penjelasan, gerbang kelulusan perancangan, pengurusan tugas Trello, pembangunan dipacu ujian, strategi cawangan Git dan gelung maklum balas PR dengan penyemak."
description_vi: "Quy trình phát triển ưu tiên TDD Quy trình, với lập kế hoạch có cấu trúc, theo dõi nhiệm vụ và xem xét mã dựa trên PR. Dùng khi xây dựng dự án phần mềm cần giai đoạn làm rõ, cổng phê duyệt kế hoạch, quản lý nhiệm vụ Trello, phát triển hướng kiểm thử, chiến lược nhánh Git và vòng phản hồi PR với người xem xét."

---

# Task Workflow

A structured development workflow enforcing quality through planning, TDD, and code review.

## Workflow Overview

```
Clarify → Plan → Approve → Implement (TDD) → PR → Review → Merge → Next Task
```

## Phase 1: Clarification

Before any implementation, ask questions to clarify:
- Business requirements and goals
- UI/UX flow expectations
- Architecture decisions
- Technical constraints
- Ambiguous requirements

**Do not proceed until requirements are clear.**

## Phase 2: Planning & Approval

1. Present a detailed plan with task breakdown
2. Keep tasks small and focused
3. **Wait for explicit approval** before starting
4. No implementation without approval

## Phase 3: Task Tracking Setup

Set up Trello board (or similar) with columns:
- 📝 Backlog
- 📋 To Do
- 🔨 In Progress
- 🔍 Review
- ✅ Done

All tasks must be tracked on the board.

## Phase 4: Implementation (Per Task)

For each task:

1. **Move card** to "In Progress"
2. **Write tests first** (TDD):
   - Define expected behavior in tests
   - Run tests (should fail)
   - Implement the feature
   - Run tests (should pass)
3. **Commit** after task completion
4. Tests may be skipped **only with explicit approval**

## Phase 5: Branching & PR Policy

**Rules:**
- Never push directly to `main`
- Never change the default branch — `main` must always remain default
- Create feature branches for each task

**After task completion:**
1. Open PR from task branch → `main`
2. Include Trello task link in PR description
3. Move card to "Review"
4. Notify Reviewer with both Trello link and PR link

## Phase 6: PR Feedback Loop

When CR comments arrive:
1. Move task back to "In Progress"
2. Address all review comments
3. Push fixes
4. Notify Reviewer to re-review (include both links)

Repeat until approved.

## Phase 7: Merge Gate

- **Only pick the next task after current PR is merged**
- Move completed card to "Done"
- Then proceed to next task from "To Do"

## Flow Diagram

```
Backlog → To Do → In Progress → Review → Done
                      ↑            │
                      └─── CR ─────┘
```

## New Project Bootstrap

For new projects:
1. Create repository with initial README
2. Push to remote
3. Then begin implementation tasks

## Key Principles

- **Quality over speed** — TDD catches bugs early
- **Small tasks** — easier to review and merge
- **Clear communication** — always notify reviewers
- **No shortcuts** — follow the process every time
