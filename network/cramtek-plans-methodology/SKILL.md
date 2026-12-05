---
name: plans-methodology
description: |
  使用计划的结构化工作跟踪方法。在创建、管理、审查或委派重要工作的计划时使用。涵盖计划生命周期（草稿、已批准、进行中、已完成、已存档）、文件夹结构、审批权限、跨代理委派和任务跟踪。当用户要求创建计划、跟踪工作、将任务委派给子代理或查看计划状态时使用。
description_en: "Use a planned, structured approach to work tracking. Use when creating, managing, reviewing, or delegating plans for important work. Covers the plan lifecycle (draft, approved, in progress, completed, archived), folder structure, approval authority, cross-agent delegation, and task tracking. Use when users ask to create a plan, track work, delegate tasks to sub-agents, or view plan status."
description_ar: "استخدم طريقة منظمة لتتبع العمل عبر الخطط. استخدمها عند إنشاء خطط للعمل المهم أو إدارتها أو مراجعتها أو تفويضها. تغطي دورة حياة الخطة (مسودة، معتمدة، قيد التنفيذ، مكتملة، مؤرشفة)، وهيكل المجلدات، وصلاحيات الموافقة، والتفويض بين الوكلاء، وتتبع المهام. استخدمها عندما يطلب المستخدم إنشاء خطة، أو تتبع عمل، أو تفويض مهام إلى وكلاء فرعيين، أو عرض حالة خطة."
description_ms: "Kaedah penjejakan kerja berstruktur menggunakan pelan. Gunakan semasa mencipta, mengurus, menyemak atau mewakilkan pelan untuk kerja penting. Meliputi kitaran hayat pelan (draf, diluluskan, dalam proses, selesai, diarkibkan), struktur folder, kebenaran kelulusan, pewakilan merentas ejen dan penjejakan tugas. Gunakan apabila pengguna meminta untuk mencipta pelan, menjejak kerja, mewakilkan tugas kepada sub-ejen atau melihat status pelan."
description_vi: "Phương pháp theo dõi công việc có cấu trúc bằng kế hoạch sử dụng. Dùng khi tạo, quản lý, xem xét hoặc ủy thác kế hoạch cho công việc quan trọng. Bao gồm vòng đời kế hoạch (bản nháp, đã phê duyệt, đang thực hiện, đã hoàn thành, đã lưu trữ), cấu trúc thư mục, quyền phê duyệt, ủy thác giữa các tác nhân và theo dõi nhiệm vụ. Dùng khi người dùng yêu cầu tạo kế hoạch, theo dõi công việc, ủy thác nhiệm vụ cho tác nhân con hoặc xem trạng thái kế hoạch."

---

# Plans Methodology

Structured work tracking for individuals or multi-agent teams. Each agent maintains `plans/` in their workspace.

## Directory Structure

```
plans/
  README.md
  draft/          # Being defined, not yet approved
  approved/       # Ready for execution
  in_progress/    # Currently executing
  completed/      # Done
  archived/       # Historical reference
```

Each plan is a folder: `YYYY-MM-DD-plan-name/`

## Plan Contents

```
YYYY-MM-DD-plan-name/
  specs/              # Problem statements, requirements
  proposal.md         # Why: justification, impact, risks
  design.md           # How: architecture, flows, decisions
  tasks.md            # What: checkboxes, owners, phases
```

### proposal.md

```markdown
# Proposal: [Plan Name]

## Status
Draft | Submitted | Approved | Rejected

## Parent Plan
[agent]/plans/[state]/[plan-name] (if child plan)

## Problem
What problem are we solving?

## Proposed Solution
High-level approach.

## Impact
What changes? What improves?

## Cost / Effort
Time, resources, dependencies.

## Risks
What could go wrong?

## Decision
Approved by [name] on [date] | Rejected because [reason]
```

### design.md

```markdown
# Design: [Plan Name]

## Overview
What are we building/doing?

## Architecture / Approach
How does it work? Diagrams, flows, decisions.

## Dependencies
What do we need? Other plans, external services, other agents.

## Constraints
Limitations, rules, non-negotiables.

## Open Questions
Things still to be decided.
```

### tasks.md

```markdown
# Tasks: [Plan Name]

## Summary
Brief overview.

## Tasks

### Phase 1: [Name]
- [x] Task description -> Owner
  Completed YYYY-MM-DD. Notes.
- [ ] Task description -> Owner
  Details, acceptance criteria.
- [ ] Delegate to [Agent]: [what] -> [Agent]
  Child plan: [agent]/plans/[state]/[plan-name]
```

## Lifecycle

1. **Draft** - Specs written, proposal drafted
2. **Approved** - Proposal approved, design and tasks written
3. **In Progress** - Execution started
4. **Completed** - All tasks done
5. **Archived** - Kept for reference

Move the plan folder between state directories to change state.

## When to Create a Plan

Create when: multi-agent coordination needed, significant effort, multiple phases, needs approval, or progress tracking desired.

Skip for: quick tasks, simple lookups, routine operations.

## Approval Authority

Define your own hierarchy. Typical pattern:

- **Owner/CEO** approves strategic plans
- **Lead agent** can approve plans aligned with established vision
- **Sub-agents** submit proposals to their lead for approval

Document your approval chain in your workspace's `plans/README.md`.

## Delegation

When delegating work to another agent:

1. Parent plan's `tasks.md` references the child plan path
2. Child plan's `proposal.md` references the parent plan path

Example in parent `tasks.md`:
```markdown
- [ ] Delegate to [Agent]: implement feature X
  Child plan: [agent]/plans/in_progress/2026-02-20-feature-x
```

Example in child `proposal.md`:
```markdown
## Parent Plan
[lead-agent]/plans/in_progress/2026-02-20-parent-plan
```

## On Session Start

1. Check `plans/in_progress/` for active plans
2. Check `plans/draft/` for plans awaiting action
3. Continue where you left off

## Granularity Tips

- Not everything needs a plan. Use for significant, multi-step work.
- A single agent working on a quick fix does not need a plan.
- Plans shine when coordination, tracking, or approval is involved.
- Keep plan documents concise. Verbose plans get ignored.
