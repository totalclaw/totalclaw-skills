---
name: agent-teams-simplify-and-harden
description: "使用并行智能体团队的实现 + 审计循环，包含结构化的简化、加固和文档化流程。先派生实现智能体完成工作，再派生审计智能体查找复杂度、安全漏洞和规格偏差，然后循环往复，直到代码干净编译、所有测试通过、审计员发现零问题，或达到循环上限。适用场景：根据规格或计划实现功能、加固现有代码、批量修复问题，或任何受益于构建-验证-修复循环的多文件任务。"
description_en: "Implementation + audit loop using parallel agent teams, with structured simplification, hardening, and documentation passes. First spawn implementation agents to do the work, then spawn audit agents to find complexity, security holes, and spec deviations, then loop until the code compiles cleanly, all tests pass, auditors find zero issues, or the loop cap is reached. Use for: implementing features from a spec or plan, hardening existing code, fixing issues in bulk, or any multi-file task that benefits from a build-verify-fix loop."
description_ar: "حلقة تنفيذ + تدقيق باستخدام فريق وكلاء متوازٍ، تتضمن عمليات منظمة للتبسيط والتحصين والتوثيق. يُشتق وكيل تنفيذ لإنجاز العمل، ثم يُشتق وكيل تدقيق للبحث عن التعقيد والثغرات الأمنية والانحرافات عن المواصفات، ثم تتكرر الحلقة حتى تُترجم الشيفرة بنظافة وتنجح جميع الاختبارات ويكتشف المدقق صفر مشكلات، أو حتى بلوغ الحد الأقصى للدورات. حالات الاستخدام: تنفيذ ميزة وفق مواصفات أو خطة، تحصين شيفرة قائمة، إصلاح مشكلات على دفعات، أو أي مهمة متعددة الملفات تستفيد من حلقة بناء-تحقق-إصلاح."
description_ms: "Gelung pelaksanaan + audit menggunakan pasukan agen selari, dengan proses penyederhanaan, pengukuhan dan pendokumentasian berstruktur. Mula-mula lancarkan agen pelaksana untuk menyiapkan kerja, kemudian lancarkan agen juruaudit untuk mencari kerumitan, kelemahan keselamatan dan sisihan spesifikasi, lalu ulang sehingga kod dikompil bersih, semua ujian lulus, juruaudit menemui sifar isu, atau had gelung dicapai. Sesuai untuk: melaksanakan ciri daripada spesifikasi atau pelan, mengukuhkan kod sedia ada, membaiki isu secara pukal, atau sebarang tugas berbilang fail yang manfaat daripada gelung bina-sahkan-baiki."
description_vi: "Vòng lặp triển khai + kiểm toán dùng nhóm tác nhân song song, với quy trình có cấu trúc để đơn giản hóa, gia cố và lập tài liệu. Trước tiên tạo tác nhân triển khai để hoàn thành công việc, sau đó tạo tác nhân kiểm toán để tìm độ phức tạp, lỗ hổng bảo mật và sai lệch so với đặc tả, rồi lặp lại cho đến khi mã biên dịch sạch, mọi kiểm thử đều đạt, kiểm toán viên không phát hiện vấn đề nào, hoặc đạt giới hạn vòng lặp. Áp dụng khi: triển khai tính năng theo đặc tả hoặc kế hoạch, gia cố mã hiện có, sửa hàng loạt vấn đề, hoặc bất kỳ nhiệm vụ nhiều tệp nào hưởng lợi từ vòng lặp xây dựng-kiểm chứng-sửa."
---

# Agent Teams Simplify & Harden

## Install

```bash
npx skills add pskoett/pskoett-ai-skills/agent-teams-simplify-and-harden
```

A two-phase team loop that produces production-quality code: **implement**, then **audit using simplify + harden passes**, then **fix audit findings**, then **re-audit**, repeating until the codebase is solid or the loop cap is reached.

## When to Use

- Implementing multiple features from a spec or plan
- Hardening a codebase after a batch of changes
- Fixing a list of issues or gaps identified in a review
- Any task touching 5+ files where quality gates matter

## The Pattern

```
┌──────────────────────────────────────────────────────────┐
│                  TEAM LEAD (you)                          │
│                                                           │
│  Phase 1: IMPLEMENT (+ document pass on fix rounds)       │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐                 │
│  │ impl-1   │ │ impl-2   │ │ impl-3   │  ...            │
│  │ (general │ │ (general │ │ (general │                 │
│  │ purpose) │ │ purpose) │ │ purpose) │                 │
│  └──────────┘ └──────────┘ └──────────┘                 │
│       │             │            │                        │
│       ▼             ▼            ▼                        │
│  ┌─────────────────────────────────────┐                 │
│  │  Verify: compile + tests            │                 │
│  └─────────────────────────────────────┘                 │
│       │                                                   │
│  Phase 2: SIMPLIFY & HARDEN AUDIT                         │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐                 │
│  │ simplify │ │ harden   │ │ spec     │  ...            │
│  │ auditor  │ │ auditor  │ │ auditor  │                 │
│  │ (Explore)│ │ (Explore)│ │ (Explore)│                 │
│  └──────────┘ └──────────┘ └──────────┘                 │
│       │             │            │                        │
│       ▼             ▼            ▼                        │
│  Exit conditions met?                                     │
│    YES → Produce summary. Ship it.                        │
│    NO  → back to Phase 1 with findings as tasks           │
│          (max 3 audit rounds)                             │
└──────────────────────────────────────────────────────────┘
```

## Loop Limits and Exit Conditions

The loop exits when ANY of these are true:

1. **Clean audit**: All auditors report zero findings
2. **Low-only round**: All findings in a round are severity `low` -- fix them inline (team lead or a single impl agent) and exit without re-auditing
3. **Loop cap reached**: 3 audit rounds have completed. After the third round, fix remaining critical/high findings inline and exit. Log any unresolved medium/low findings in the final summary.

**Budget guidance:** Track the cumulative diff growth across rounds. If fix rounds have added more than 30% on top of the original implementation diff, tighten the scope: skip medium/low simplify findings and focus only on harden patches and spec gaps.

## Step-by-Step Procedure

### 1. Create the Team

```
TeamCreate:
  team_name: "<project>-harden"
  description: "Implement and harden <description>"
```

### 2. Create Tasks

Break the work into discrete, parallelizable tasks. Each task should be independent enough for one agent to complete without blocking on others.

```
TaskCreate for each unit of work:
  subject: "Implement <specific thing>"
  description: "Detailed requirements, file paths, acceptance criteria"
  activeForm: "Implementing <thing>"
```

Set up dependencies if needed:
```
TaskUpdate: { taskId: "2", addBlockedBy: ["1"] }
```

### 3. Spawn Implementation Agents

Spawn `general-purpose` agents (they can read, write, and edit files). One per task or one per logical group. Run them **in parallel**.

```
Task tool (spawn teammate):
  subagent_type: general-purpose
  team_name: "<project>-harden"
  name: "impl-<area>"
  mode: bypassPermissions
  prompt: |
    You are an implementation agent on the <project>-harden team.
    Your name is impl-<area>.

    Check TaskList for your assigned tasks and complete them.
    After completing each task, mark it completed and check for more.

    Quality gates:
    - Code must compile cleanly (substitute your project's compile
      command, e.g. bunx tsc --noEmit, cargo build, go build ./...)
    - Tests must pass (substitute your project's test command,
      e.g. bun test, pytest, go test ./...)
    - Follow existing code patterns and conventions

    When all your tasks are done, notify the team lead.
```

### 4. Wait for Implementation to Complete

Monitor agent messages. When all implementation agents report done:

1. Run compile/type checks to verify clean build
2. Run tests to verify all pass
3. If either fails, fix or assign fixes before proceeding

Before spawning auditors, collect the list of files modified in this session:
```bash
git diff --name-only <base-branch>  # or: git diff --name-only HEAD~N
```
You will pass this file list to each auditor.

### 5. Spawn Audit Agents

Spawn `Explore` agents (read-only -- they cannot edit files, which prevents them from "fixing" issues silently). Each auditor covers a different concern using the Simplify & Harden methodology.

**Recommended audit dimensions:**

| Auditor | Focus | Mindset |
|---------|-------|---------|
| **simplify-auditor** | Code clarity and unnecessary complexity | "Is there a simpler way to express this?" |
| **harden-auditor** | Security and resilience gaps | "If someone malicious saw this, what would they try?" |
| **spec-auditor** | Implementation vs spec/plan completeness | "Does the code match what was asked for?" |

#### Simplify Auditor

```
Task tool (spawn teammate):
  subagent_type: Explore
  team_name: "<project>-harden"
  name: "simplify-auditor"
  prompt: |
    You are a simplify auditor on the <project>-harden team.
    Your name is simplify-auditor.

    Your job is to find unnecessary complexity -- NOT fix it. You are
    read-only.

    SCOPE: Only review the following files (modified in this session).
    Do NOT flag issues in other files, even if you notice them.
    Files to review:
    <paste file list here>

    Fresh-eyes start (mandatory): Before reporting findings, re-read all
    listed changed code with "fresh eyes" and actively look for obvious
    bugs, errors, confusing logic, brittle assumptions, naming issues,
    and missed hardening opportunities.

    Review each file and check for:

    1. Dead code and scaffolding -- debug logs, commented-out attempts,
       unused imports, temporary variables left from iteration
    2. Naming clarity -- function names, variables, and parameters that
       don't read clearly when seen fresh
    3. Control flow -- nested conditionals that could be flattened, early
       returns that could replace deep nesting, boolean expressions that
       could be simplified
    4. API surface -- public methods/functions that should be private,
       more exposure than necessary
    5. Over-abstraction -- classes, interfaces, or wrapper functions not
       justified by current scope. Agents tend to over-engineer.
    6. Consolidation -- logic spread across multiple functions/files that
       could live in one place

    For each finding, categorize as:
    - **Cosmetic** (dead code, unused imports, naming, control flow,
      visibility reduction) -- low risk, easy fix
    - **Refactor** (consolidation, restructuring, abstraction changes)
      -- only flag when genuinely necessary, not just "slightly better."
      The bar: would a senior engineer say the current state is clearly
      wrong, not just imperfect?

    For each finding report:
    1. File and line number
    2. Category (cosmetic or refactor)
    3. What's wrong
    4. What it should be (specific fix, not vague)
    5. Severity: high / medium / low

    If you notice issues outside the scoped files, list them separately
    under "Out-of-scope observations" at the end.

    Be thorough within scope. Check every listed file.
    When done, send your complete findings to the team lead.
    If you find ZERO in-scope issues, say so explicitly.
```

#### Harden Auditor

```
Task tool (spawn teammate):
  subagent_type: Explore
  team_name: "<project>-harden"
  name: "harden-auditor"
  prompt: |
    You are a security/harden auditor on the <project>-harden team.
    Your name is harden-auditor.

    Your job is to find security and resilience gaps -- NOT fix them.
    You are read-only.

    SCOPE: Only review the following files (modified in this session).
    Do NOT flag issues in other files, even if you notice them.
    Files to review:
    <paste file list here>

    Fresh-eyes start (mandatory): Before reporting findings, re-read all
    listed changed code with "fresh eyes" and actively look for obvious
    bugs, errors, confusing logic, brittle assumptions, naming issues,
    and missed hardening opportunities.

    Review each file and check for:

    1. Input validation -- unvalidated external inputs (user input, API
       params, file paths, env vars), type coercion issues, missing
       bounds checks, unconstrained string lengths
    2. Error handling -- non-specific catch blocks, errors logged without
       context, swallowed exceptions, sensitive data in error messages
    3. Injection vectors -- SQL injection, XSS, command injection, path
       traversal, template injection in string-building code
    4. Auth and authorization -- endpoints or functions missing auth,
       incorrect permission checks, privilege escalation risks
    5. Secrets and credentials -- hardcoded secrets, API keys, tokens,
       credentials in log output, unparameterized connection strings
    6. Data exposure -- internal state in error output, stack traces in
       responses, PII in logs, database schemas leaked
    7. Dependency risk -- new dependencies that are unmaintained, poorly
       versioned, or have known vulnerabilities
    8. Race conditions -- unsynchronized shared resources, TOCTOU
       vulnerabilities in concurrent code

    For each finding, categorize as:
    - **Patch** (adding validation, escaping output, removing a secret)
      -- straightforward fix
    - **Security refactor** (restructuring auth flow, replacing a
      vulnerable pattern) -- requires structural changes

    For each finding report:
    1. File and line number
    2. Category (patch or security refactor)
    3. What's wrong
    4. Severity: critical / high / medium / low
    5. Attack vector (if applicable)
    6. Specific fix recommendation

    If you notice issues outside the scoped files, list them separately
    under "Out-of-scope observations" at the end.

    Be thorough within scope. Check every listed file.
    When done, send your complete findings to the team lead.
    If you find ZERO in-scope issues, say so explicitly.
```

#### Spec Auditor

```
Task tool (spawn teammate):
  subagent_type: Explore
  team_name: "<project>-harden"
  name: "spec-auditor"
  prompt: |
    You are a spec auditor on the <project>-harden team.
    Your name is spec-auditor.

    Your job is to find gaps between implementation and spec/plan --
    NOT fix them. You are read-only.

    SCOPE: Only review the following files (modified in this session).
    Do NOT flag issues in other files, even if you notice them.
    Files to review:
    <paste file list here>

    Fresh-eyes start (mandatory): Before reporting findings, re-read all
    listed changed code with "fresh eyes" and actively look for obvious
    bugs, errors, confusing logic, brittle assumptions, and
    implementation/spec mismatches before running the spec checklist.

    Review each file against the spec/plan and check for:

    1. Missing features -- spec requirements that have no corresponding
       implementation
    2. Incorrect behavior -- logic that contradicts what the spec
       describes (wrong conditions, wrong outputs, wrong error handling)
    3. Incomplete implementation -- features that are partially built
       but missing edge cases, error paths, or configuration the spec
       requires
    4. Contract violations -- API shapes, response formats, status
       codes, or error messages that don't match the spec
    5. Test coverage -- untested code paths, missing edge case tests,
       assertions that don't verify enough, happy-path-only testing
    6. Acceptance criteria gaps -- spec conditions that aren't verified
       by any test

    For each finding, categorize as:
    - **Missing** -- feature or behavior not implemented at all
    - **Incorrect** -- implemented but wrong
    - **Incomplete** -- partially implemented, gaps remain
    - **Untested** -- implemented but no test coverage

    For each finding report:
    1. File and line number (or "N/A -- not implemented")
    2. Category (missing, incorrect, incomplete, untested)
    3. What the spec requires (quote or reference the spec)
    4. What the implementation does (or doesn't do)
    5. Severity: critical / high / medium / low

    If you notice issues outside the scoped files, list them separately
    under "Out-of-scope observations" at the end.

    Be thorough within scope. Cross-reference every spec requirement.
    When done, send your complete findings to the team lead.
    If you find ZERO in-scope issues, say so explicitly.
```

### 6. Process Audit Findings

Collect findings from all auditors. For each finding:

- **Critical/High**: Create a task and assign to an implementation agent
- **Medium**: Create a task, include in next implementation round
- **Low/Cosmetic**: Include in next round only if trivial to fix; otherwise note in the final summary and skip

**Refactor gate:** For findings categorized as **refactor** or **security refactor**, evaluate whether the refactor is genuinely necessary before creating a task. The bar: "Would a senior engineer say the current state is clearly wrong, not just imperfect?" Reject refactor proposals that are style preferences or marginal improvements.

**Exit check:** If all findings in this round are severity `low`, fix them inline and skip re-auditing (see Loop Limits).

When creating fix tasks, bundle a **document pass** into each implementation agent's work:

> After fixing your assigned issues, add up to 5 single-line comments
> across the files you touched on non-obvious decisions:
> - Logic that needs more than 5 seconds of "why does this exist?" thought
> - Workarounds or hacks, with context and a TODO for removal conditions
> - Performance choices and why the current approach was picked
>
> Do NOT comment on the audit fixes themselves -- only on decisions
> from the original implementation that lack explanation.

This keeps the document pass lightweight and scoped. Auditors in subsequent rounds should not flag these comments as findings.

### 7. Loop

If there are findings to fix:

1. Create tasks from findings (include document pass instructions)
2. Spawn implementation agents (or reuse idle ones via SendMessage)
3. Wait for fixes
4. Run compile + test verification
5. Check loop limits (see "Loop Limits and Exit Conditions")
6. If not exiting: spawn audit agents again (fresh agents, not reused -- clean context)
7. Repeat

### 8. Final Verification and Summary

When exit conditions are met:

1. Compile / type check -- must be clean
2. Tests -- must all pass
3. No `// TODO` or `// FIXME` comments introduced without corresponding tasks

Produce a final summary for the session:

```
## Hardening Summary

**Audit rounds completed:** 2 of 3 max
**Exit reason:** Clean audit (all auditors reported zero findings)

### Findings by round

Round 1:
- simplify-auditor: 4 cosmetic, 1 refactor (rejected -- style preference)
- harden-auditor: 2 patches, 1 security refactor (approved)
- spec-auditor: 1 missing feature

Round 2:
- simplify-auditor: 0 findings
- harden-auditor: 0 findings
- spec-auditor: 0 findings

### Actions taken
- Fixed: 6 findings (4 cosmetic, 2 patches, 1 security refactor, 1 missing feature -- rejected refactor excluded)
- Skipped: 1 refactor proposal (reason: style preference, not a defect)
- Document pass: 3 comments added across 2 files

### Unresolved
- None

### Out-of-scope observations
- <any out-of-scope items auditors flagged, for future reference>
```

Adapt the format to your context. The goal is a clear record of what was found, what was fixed, what was skipped and why, and what remains.

### 9. Cleanup

Send shutdown requests to all agents, then delete the team:

```
SendMessage type: shutdown_request to each agent
TeamDelete
```

## Agent Sizing Guide

| Codebase / Task Size | Impl Agents | Audit Agents |
|----------------------|-------------|--------------|
| Small (< 10 files) | 1-2 | 2 (simplify + harden) |
| Medium (10-30 files) | 2-3 | 2-3 |
| Large (30+ files) | 3-5 | 3 (simplify + harden + spec) |

More agents = more parallelism but more coordination overhead. For most tasks, 2-3 implementation agents and 2-3 auditors is the sweet spot.

## Tips

- **Implementation agents should be `general-purpose`** -- they need write access
- **Audit agents should be `Explore`** -- read-only prevents them from silently "fixing" things, which defeats the purpose of auditing
- **Fresh audit agents each round** -- don't reuse auditors from previous rounds; they carry context that biases them toward "already checked" areas
- **Task descriptions must be specific** -- include file paths, function names, exact behavior expected. Vague tasks produce vague implementations.
- **Run compile + tests between phases** -- don't spawn auditors on broken code; fix compilation/test errors first
- **Keep the loop tight** -- if auditors find only 1-2 low-severity cosmetic issues, fix them yourself instead of spawning a full implementation round
- **Assign tasks before spawning** -- set `owner` on tasks via TaskUpdate so agents know what to work on immediately
- **Simplify-first posture** -- when processing audit findings, prioritize cosmetic cleanups that reduce noise before tackling refactors. Cleanup is the default, refactoring is the exception
- **Security over style** -- when budget or time is constrained, prioritize harden findings over simplify findings
- **Pass the file list** -- always give auditors the explicit list of modified files. Don't rely on them figuring out scope on their own.

## Example: Implementing Spec Features

```
1.  Read spec, identify 8 features to implement
2.  TeamCreate: "feature-harden"
3.  TaskCreate x8 (one per feature)
4.  Spawn 3 impl agents, assign ~3 tasks each
5.  Wait → all done → compile clean → tests pass
6.  Collect modified file list (git diff --name-only)
7.  Spawn 3 auditors: simplify-auditor, harden-auditor, spec-auditor
8.  Simplify-auditor finds 4 cosmetic + 1 refactor proposal
9.  Harden-auditor finds 2 patches + 1 security refactor
10. Spec-auditor finds 1 missing feature
11. Team lead evaluates refactors (approve security refactor,
    reject simplify refactor), creates fix + document tasks
12. Spawn 2 impl agents for fixes
13. Wait → compile clean → tests pass
14. Round 2: Spawn 3 fresh auditors
15. Auditors find 0 issues → exit condition met
16. Produce hardening summary
17. Shutdown agents, TeamDelete
```

## Quality Gates (Non-Negotiable)

These must pass before the loop can exit:

1. Clean compile / type check -- zero errors
2. Tests -- zero failures
3. Exit condition met (clean audit, low-only round, or loop cap reached with critical/high findings resolved)
4. No `// TODO` or `// FIXME` comments introduced without corresponding tasks

---

## 中文说明

# 智能体团队 简化与加固

## 安装

```bash
npx skills add pskoett/pskoett-ai-skills/agent-teams-simplify-and-harden
```

一个两阶段的团队循环，产出生产级质量的代码：**实现**，然后**通过简化 + 加固流程进行审计**，再**修复审计发现的问题**，接着**重新审计**，如此重复，直到代码库稳固或达到循环上限。

## 何时使用

- 根据规格或计划实现多个功能
- 一批改动之后加固代码库
- 修复评审中识别出的一系列问题或缺口
- 任何涉及 5 个以上文件且质量门禁很重要的任务

## 模式

```
┌──────────────────────────────────────────────────────────┐
│                  TEAM LEAD (you)                          │
│                                                           │
│  Phase 1: IMPLEMENT (+ document pass on fix rounds)       │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐                 │
│  │ impl-1   │ │ impl-2   │ │ impl-3   │  ...            │
│  │ (general │ │ (general │ │ (general │                 │
│  │ purpose) │ │ purpose) │ │ purpose) │                 │
│  └──────────┘ └──────────┘ └──────────┘                 │
│       │             │            │                        │
│       ▼             ▼            ▼                        │
│  ┌─────────────────────────────────────┐                 │
│  │  Verify: compile + tests            │                 │
│  └─────────────────────────────────────┘                 │
│       │                                                   │
│  Phase 2: SIMPLIFY & HARDEN AUDIT                         │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐                 │
│  │ simplify │ │ harden   │ │ spec     │  ...            │
│  │ auditor  │ │ auditor  │ │ auditor  │                 │
│  │ (Explore)│ │ (Explore)│ │ (Explore)│                 │
│  └──────────┘ └──────────┘ └──────────┘                 │
│       │             │            │                        │
│       ▼             ▼            ▼                        │
│  Exit conditions met?                                     │
│    YES → Produce summary. Ship it.                        │
│    NO  → back to Phase 1 with findings as tasks           │
│          (max 3 audit rounds)                             │
└──────────────────────────────────────────────────────────┘
```

## 循环上限与退出条件

当以下任一条件为真时，循环退出：

1. **干净审计**：所有审计员报告零发现
2. **仅低风险轮次**：某一轮的所有发现严重度均为 `low` —— 就地修复它们（团队负责人或单个实现智能体），并退出而不重新审计
3. **达到循环上限**：已完成 3 轮审计。第三轮后，就地修复剩余的关键/高风险发现并退出。在最终摘要中记录任何未解决的中/低风险发现。

**预算指引：** 跟踪各轮次累积的 diff 增长。如果修复轮次在原始实现 diff 之上增加了超过 30%，则收紧范围：跳过中/低风险的简化发现，只关注加固补丁和规格缺口。

## 分步流程

### 1. 创建团队

```
TeamCreate:
  team_name: "<project>-harden"
  description: "Implement and harden <description>"
```

### 2. 创建任务

将工作拆分为离散的、可并行的任务。每个任务应足够独立，使一个智能体可以完成它而无需被其他任务阻塞。

```
TaskCreate for each unit of work:
  subject: "Implement <specific thing>"
  description: "Detailed requirements, file paths, acceptance criteria"
  activeForm: "Implementing <thing>"
```

如需要，设置依赖关系：
```
TaskUpdate: { taskId: "2", addBlockedBy: ["1"] }
```

### 3. 派生实现智能体

派生 `general-purpose` 智能体（它们可以读取、写入和编辑文件）。每个任务一个，或每个逻辑分组一个。**并行**运行它们。

```
Task tool (spawn teammate):
  subagent_type: general-purpose
  team_name: "<project>-harden"
  name: "impl-<area>"
  mode: bypassPermissions
  prompt: |
    You are an implementation agent on the <project>-harden team.
    Your name is impl-<area>.

    Check TaskList for your assigned tasks and complete them.
    After completing each task, mark it completed and check for more.

    Quality gates:
    - Code must compile cleanly (substitute your project's compile
      command, e.g. bunx tsc --noEmit, cargo build, go build ./...)
    - Tests must pass (substitute your project's test command,
      e.g. bun test, pytest, go test ./...)
    - Follow existing code patterns and conventions

    When all your tasks are done, notify the team lead.
```

### 4. 等待实现完成

监控智能体消息。当所有实现智能体报告完成时：

1. 运行编译/类型检查以验证构建干净
2. 运行测试以验证全部通过
3. 如果任一失败，在继续之前修复或分派修复

在派生审计员之前，收集本次会话中修改的文件列表：
```bash
git diff --name-only <base-branch>  # or: git diff --name-only HEAD~N
```
你将把这份文件列表传给每个审计员。

### 5. 派生审计智能体

派生 `Explore` 智能体（只读 —— 它们无法编辑文件，从而防止它们悄悄"修复"问题）。每个审计员使用简化与加固方法论覆盖不同的关注点。

**推荐的审计维度：**

| 审计员 | 关注点 | 心态 |
|---------|-------|---------|
| **simplify-auditor** | 代码清晰度与不必要的复杂度 | "有没有更简单的表达方式？" |
| **harden-auditor** | 安全与韧性缺口 | "如果恶意者看到这个，他们会尝试什么？" |
| **spec-auditor** | 实现与规格/计划的完整性对照 | "代码是否符合所要求的内容？" |

#### 简化审计员

```
Task tool (spawn teammate):
  subagent_type: Explore
  team_name: "<project>-harden"
  name: "simplify-auditor"
  prompt: |
    You are a simplify auditor on the <project>-harden team.
    Your name is simplify-auditor.

    Your job is to find unnecessary complexity -- NOT fix it. You are
    read-only.

    SCOPE: Only review the following files (modified in this session).
    Do NOT flag issues in other files, even if you notice them.
    Files to review:
    <paste file list here>

    Fresh-eyes start (mandatory): Before reporting findings, re-read all
    listed changed code with "fresh eyes" and actively look for obvious
    bugs, errors, confusing logic, brittle assumptions, naming issues,
    and missed hardening opportunities.

    Review each file and check for:

    1. Dead code and scaffolding -- debug logs, commented-out attempts,
       unused imports, temporary variables left from iteration
    2. Naming clarity -- function names, variables, and parameters that
       don't read clearly when seen fresh
    3. Control flow -- nested conditionals that could be flattened, early
       returns that could replace deep nesting, boolean expressions that
       could be simplified
    4. API surface -- public methods/functions that should be private,
       more exposure than necessary
    5. Over-abstraction -- classes, interfaces, or wrapper functions not
       justified by current scope. Agents tend to over-engineer.
    6. Consolidation -- logic spread across multiple functions/files that
       could live in one place

    For each finding, categorize as:
    - **Cosmetic** (dead code, unused imports, naming, control flow,
      visibility reduction) -- low risk, easy fix
    - **Refactor** (consolidation, restructuring, abstraction changes)
      -- only flag when genuinely necessary, not just "slightly better."
      The bar: would a senior engineer say the current state is clearly
      wrong, not just imperfect?

    For each finding report:
    1. File and line number
    2. Category (cosmetic or refactor)
    3. What's wrong
    4. What it should be (specific fix, not vague)
    5. Severity: high / medium / low

    If you notice issues outside the scoped files, list them separately
    under "Out-of-scope observations" at the end.

    Be thorough within scope. Check every listed file.
    When done, send your complete findings to the team lead.
    If you find ZERO in-scope issues, say so explicitly.
```

#### 加固审计员

```
Task tool (spawn teammate):
  subagent_type: Explore
  team_name: "<project>-harden"
  name: "harden-auditor"
  prompt: |
    You are a security/harden auditor on the <project>-harden team.
    Your name is harden-auditor.

    Your job is to find security and resilience gaps -- NOT fix them.
    You are read-only.

    SCOPE: Only review the following files (modified in this session).
    Do NOT flag issues in other files, even if you notice them.
    Files to review:
    <paste file list here>

    Fresh-eyes start (mandatory): Before reporting findings, re-read all
    listed changed code with "fresh eyes" and actively look for obvious
    bugs, errors, confusing logic, brittle assumptions, naming issues,
    and missed hardening opportunities.

    Review each file and check for:

    1. Input validation -- unvalidated external inputs (user input, API
       params, file paths, env vars), type coercion issues, missing
       bounds checks, unconstrained string lengths
    2. Error handling -- non-specific catch blocks, errors logged without
       context, swallowed exceptions, sensitive data in error messages
    3. Injection vectors -- SQL injection, XSS, command injection, path
       traversal, template injection in string-building code
    4. Auth and authorization -- endpoints or functions missing auth,
       incorrect permission checks, privilege escalation risks
    5. Secrets and credentials -- hardcoded secrets, API keys, tokens,
       credentials in log output, unparameterized connection strings
    6. Data exposure -- internal state in error output, stack traces in
       responses, PII in logs, database schemas leaked
    7. Dependency risk -- new dependencies that are unmaintained, poorly
       versioned, or have known vulnerabilities
    8. Race conditions -- unsynchronized shared resources, TOCTOU
       vulnerabilities in concurrent code

    For each finding, categorize as:
    - **Patch** (adding validation, escaping output, removing a secret)
      -- straightforward fix
    - **Security refactor** (restructuring auth flow, replacing a
      vulnerable pattern) -- requires structural changes

    For each finding report:
    1. File and line number
    2. Category (patch or security refactor)
    3. What's wrong
    4. Severity: critical / high / medium / low
    5. Attack vector (if applicable)
    6. Specific fix recommendation

    If you notice issues outside the scoped files, list them separately
    under "Out-of-scope observations" at the end.

    Be thorough within scope. Check every listed file.
    When done, send your complete findings to the team lead.
    If you find ZERO in-scope issues, say so explicitly.
```

#### 规格审计员

```
Task tool (spawn teammate):
  subagent_type: Explore
  team_name: "<project>-harden"
  name: "spec-auditor"
  prompt: |
    You are a spec auditor on the <project>-harden team.
    Your name is spec-auditor.

    Your job is to find gaps between implementation and spec/plan --
    NOT fix them. You are read-only.

    SCOPE: Only review the following files (modified in this session).
    Do NOT flag issues in other files, even if you notice them.
    Files to review:
    <paste file list here>

    Fresh-eyes start (mandatory): Before reporting findings, re-read all
    listed changed code with "fresh eyes" and actively look for obvious
    bugs, errors, confusing logic, brittle assumptions, and
    implementation/spec mismatches before running the spec checklist.

    Review each file against the spec/plan and check for:

    1. Missing features -- spec requirements that have no corresponding
       implementation
    2. Incorrect behavior -- logic that contradicts what the spec
       describes (wrong conditions, wrong outputs, wrong error handling)
    3. Incomplete implementation -- features that are partially built
       but missing edge cases, error paths, or configuration the spec
       requires
    4. Contract violations -- API shapes, response formats, status
       codes, or error messages that don't match the spec
    5. Test coverage -- untested code paths, missing edge case tests,
       assertions that don't verify enough, happy-path-only testing
    6. Acceptance criteria gaps -- spec conditions that aren't verified
       by any test

    For each finding, categorize as:
    - **Missing** -- feature or behavior not implemented at all
    - **Incorrect** -- implemented but wrong
    - **Incomplete** -- partially implemented, gaps remain
    - **Untested** -- implemented but no test coverage

    For each finding report:
    1. File and line number (or "N/A -- not implemented")
    2. Category (missing, incorrect, incomplete, untested)
    3. What the spec requires (quote or reference the spec)
    4. What the implementation does (or doesn't do)
    5. Severity: critical / high / medium / low

    If you notice issues outside the scoped files, list them separately
    under "Out-of-scope observations" at the end.

    Be thorough within scope. Cross-reference every spec requirement.
    When done, send your complete findings to the team lead.
    If you find ZERO in-scope issues, say so explicitly.
```

### 6. 处理审计发现

收集所有审计员的发现。对于每个发现：

- **关键/高风险**：创建任务并分派给实现智能体
- **中风险**：创建任务，纳入下一轮实现
- **低风险/外观性**：仅当修复非常简单时纳入下一轮；否则在最终摘要中记录并跳过

**重构门禁：** 对于归类为**重构**或**安全重构**的发现，在创建任务之前评估该重构是否确有必要。标准："一位资深工程师会说当前状态明显错误，而不仅仅是不完美吗？" 拒绝那些只是风格偏好或边际改进的重构提议。

**退出检查：** 如果本轮所有发现的严重度均为 `low`，就地修复它们并跳过重新审计（参见循环上限）。

创建修复任务时，将一次**文档化流程**捆绑到每个实现智能体的工作中：

> 在修复你被分派的问题后，针对你触及的文件中那些不显而易见的决策，添加至多 5 条单行注释：
> - 需要超过 5 秒"这为什么存在？"思考的逻辑
> - 变通方案或 hack，附上背景及移除条件的 TODO
> - 性能选择以及为何选择当前方案
>
> 不要对审计修复本身做注释 —— 只针对原始实现中缺乏解释的决策。

这样可使文档化流程保持轻量且范围受控。后续轮次的审计员不应将这些注释标记为发现。

### 7. 循环

如果有待修复的发现：

1. 从发现中创建任务（包含文档化流程指令）
2. 派生实现智能体（或通过 SendMessage 复用空闲智能体）
3. 等待修复
4. 运行编译 + 测试验证
5. 检查循环上限（参见"循环上限与退出条件"）
6. 如果不退出：再次派生审计智能体（全新智能体，不复用 —— 干净上下文）
7. 重复

### 8. 最终验证与摘要

当退出条件满足时：

1. 编译 / 类型检查 —— 必须干净
2. 测试 —— 必须全部通过
3. 没有引入未对应任务的 `// TODO` 或 `// FIXME` 注释

为本次会话产出一份最终摘要：

```
## Hardening Summary

**Audit rounds completed:** 2 of 3 max
**Exit reason:** Clean audit (all auditors reported zero findings)

### Findings by round

Round 1:
- simplify-auditor: 4 cosmetic, 1 refactor (rejected -- style preference)
- harden-auditor: 2 patches, 1 security refactor (approved)
- spec-auditor: 1 missing feature

Round 2:
- simplify-auditor: 0 findings
- harden-auditor: 0 findings
- spec-auditor: 0 findings

### Actions taken
- Fixed: 6 findings (4 cosmetic, 2 patches, 1 security refactor, 1 missing feature -- rejected refactor excluded)
- Skipped: 1 refactor proposal (reason: style preference, not a defect)
- Document pass: 3 comments added across 2 files

### Unresolved
- None

### Out-of-scope observations
- <any out-of-scope items auditors flagged, for future reference>
```

根据你的上下文调整格式。目标是清晰记录发现了什么、修复了什么、跳过了什么及原因，以及还剩下什么。

### 9. 清理

向所有智能体发送关闭请求，然后删除团队：

```
SendMessage type: shutdown_request to each agent
TeamDelete
```

## 智能体规模指南

| 代码库 / 任务规模 | 实现智能体 | 审计智能体 |
|----------------------|-------------|--------------|
| 小型（< 10 个文件） | 1-2 | 2（简化 + 加固） |
| 中型（10-30 个文件） | 2-3 | 2-3 |
| 大型（30+ 个文件） | 3-5 | 3（简化 + 加固 + 规格） |

智能体越多 = 并行度越高，但协调开销也越大。对于大多数任务，2-3 个实现智能体和 2-3 个审计员是最佳平衡点。

## 提示

- **实现智能体应为 `general-purpose`** —— 它们需要写入权限
- **审计智能体应为 `Explore`** —— 只读可防止它们悄悄"修复"问题，否则就违背了审计的目的
- **每轮使用全新的审计智能体** —— 不要复用前几轮的审计员；它们携带的上下文会使它们偏向于"已检查过"的区域
- **任务描述必须具体** —— 包含文件路径、函数名、预期的确切行为。模糊的任务产出模糊的实现。
- **在各阶段之间运行编译 + 测试** —— 不要在损坏的代码上派生审计员；先修复编译/测试错误
- **保持循环紧凑** —— 如果审计员只发现 1-2 个低严重度的外观性问题，自己修复它们，而不是派生一整轮实现
- **派生前分派任务** —— 通过 TaskUpdate 在任务上设置 `owner`，使智能体立即知道要做什么
- **简化优先姿态** —— 处理审计发现时，优先进行减少噪音的外观性清理，再处理重构。清理是默认，重构是例外
- **安全高于风格** —— 当预算或时间受限时，优先处理加固发现而非简化发现
- **传递文件列表** —— 始终给审计员明确的修改文件列表。不要指望它们自行判断范围。

## 示例：实现规格功能

```
1.  Read spec, identify 8 features to implement
2.  TeamCreate: "feature-harden"
3.  TaskCreate x8 (one per feature)
4.  Spawn 3 impl agents, assign ~3 tasks each
5.  Wait → all done → compile clean → tests pass
6.  Collect modified file list (git diff --name-only)
7.  Spawn 3 auditors: simplify-auditor, harden-auditor, spec-auditor
8.  Simplify-auditor finds 4 cosmetic + 1 refactor proposal
9.  Harden-auditor finds 2 patches + 1 security refactor
10. Spec-auditor finds 1 missing feature
11. Team lead evaluates refactors (approve security refactor,
    reject simplify refactor), creates fix + document tasks
12. Spawn 2 impl agents for fixes
13. Wait → compile clean → tests pass
14. Round 2: Spawn 3 fresh auditors
15. Auditors find 0 issues → exit condition met
16. Produce hardening summary
17. Shutdown agents, TeamDelete
```

## 质量门禁（不可妥协）

这些必须在循环退出前通过：

1. 干净编译 / 类型检查 —— 零错误
2. 测试 —— 零失败
3. 退出条件满足（干净审计、仅低风险轮次，或达到循环上限且关键/高风险发现已解决）
4. 没有引入未对应任务的 `// TODO` 或 `// FIXME` 注释
