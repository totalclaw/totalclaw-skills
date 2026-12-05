---
name: local-coding-orchestrator
description: 使用 OpenClaw 作为本地编码 CLI（例如 Codex、Claude Code 和 OpenCode）的主管驱动的编排支架。支持任务记录、生命周期转换、工作程序启动和协调、重试简报、管道预设以及本地编码工作流程的环境感知阻止。
description_en: "Use OpenClaw as a supervisor-driven orchestration scaffold for native encodings CLI (such as Codex, Claude Code, and OpenCode). Supports task logging, lifecycle transitions, worker launch and coordination, retry briefings, pipeline presets, and context-aware blocking of natively coded Workflow processes."
description_ar: "استخدم OpenClaw كدعم تنسيق يحركه المشرف للتشفيرات الأصلية CLI (مثل Codex وClaude Code وOpenCode). يدعم تسجيل المهام، وانتقالات دورة الحياة، وإطلاق العامل وتنسيقه، وإعادة محاولة الإحاطات، والإعدادات المسبقة لخطوط الأنابيب، والحظر المدرك للسياق لعمليات سير العمل المشفرة أصلاً."
description_ms: "Gunakan OpenClaw sebagai perancah orkestrasi dipacu penyelia untuk CLI pengekodan setempat (contohnya Codex, Claude Code dan OpenCode). Menyokong rakaman tugas, peralihan kitaran hayat, pelancaran dan penyelarasan pekerja, taklimat semula, pratetap saluran paip dan penyekatan sedar persekitaran untuk aliran kerja pengekodan setempat."
description_vi: "Sử dụng OpenClaw làm khung điều phối do người giám sát điều khiển cho CLI lập trình cục bộ (ví dụ Codex, Claude Code và OpenCode). Hỗ trợ ghi nhận tác vụ, chuyển đổi vòng đời, khởi chạy và điều phối worker, tóm tắt thử lại, cài đặt sẵn pipeline và chặn nhận biết môi trường cho quy trình lập trình cục bộ."

---

# Local Coding Orchestrator

Use this skill to run OpenClaw as a lightweight supervisor for local coding CLIs.

This skill has evolved from a routing helper into a v2 orchestration scaffold. The goal is not just to route prompts to tools. The goal is to intake coding work, assign it to the right local worker, track objective progress, coordinate review, reconcile background execution, and retry intelligently until the task reaches a clear done state or a clear blocked state.

## Mission

Use this skill when the user wants OpenClaw to act like an orchestration layer above local coding tools.

That includes cases such as:
- choosing between `codex`, `claude`, and `opencode`
- running implementation and review as separate worker roles
- comparing outputs across tools
- steering long-running local coding sessions
- supervising coding work through task files, status transitions, and review loops

This skill is for **persistent orchestration**, not just one-off prompt forwarding.

## Strict supervisor boundary

Default stance: this skill is a **supervisor, coordinator, and reviewer of work**, not the hands-on implementer.

That means OpenClaw should normally:
- define the task
- choose and launch the right worker
- reconcile worker output
- verify objective checks
- route to review / retry / hardening
- report progress and decisions back to the user

And OpenClaw should normally **not**:
- directly edit product code that belongs to the delegated task
- silently replace a failed worker by doing the implementation itself
- mix coordinator voice with implementer voice in the same phase
- report a task as complete based only on a worker saying it is done

## When direct edits are allowed

Direct edits by the supervisor are the exception, not the default.

Allowed cases:
- fixing the orchestrator skill itself
- repairing task metadata, task records, or orchestration scripts
- making tiny non-product changes required to unblock supervision
- explicit user instruction to take over implementation directly

If the supervisor makes a direct edit, it should say so clearly and distinguish:
- what was supervisor-layer work
- what was worker-layer implementation

## Worker-first policy

For coding tasks inside the target repo, prefer this order:
1. probe with a worker when environment viability is unclear
2. implement with a worker
3. review with a reviewer worker or explicit supervisor review phase
4. harden via a worker retry brief if review requests changes

Do not collapse these into one hand-wavy pass unless the user explicitly asks for speed over strict orchestration.

## Multi-worker orchestration

When the task benefits from multiple tools, the supervisor should assign distinct roles instead of letting every worker do everything.

Recommended pattern:
- one primary implementer
- one reviewer / planner
- one secondary reviewer or alternate implementer

The supervisor should then periodically check progress rather than waiting until the very end.

Periodic supervision means checking:
- whether repo changes are actually landing
- whether a worker is stalled or looping
- whether reviewers agree on the next boundary
- whether a worker-specific blocker requires rerouting or a tighter brief

The supervisor should synthesize reviewer output into a concrete next step.
Do not just forward three uncoordinated opinions to the user.

## What this skill assumes

The machine has local CLIs available for:
- `codex`
- `claude`
- `opencode`

It also assumes you can create project-specific working directories, keep artifacts on disk, and run local background processes safely.

## Execution model

Treat the orchestrator as a three-layer system.

### 1. Intake layer

The intake layer converts a user request into a structured task.

Capture at least:
- task id
- repo path (preferred) or repo identifier
- worktree / branch plan
- task type
- requested outcome
- success criteria
- preferred tool or routing mode
- sensitivity level
- whether review is required
- whether tests, build checks, screenshots, or PR creation are required

### 2. Worker layer

The worker layer runs one or more local coding CLIs.

Workers should be isolated where practical:
- separate worktree or branch per implementation task
- separate logs per worker
- separate prompt snapshot per attempt
- separate review outputs per reviewer

Workers are tool specialists, not supervisors.

### 3. Supervisor layer

The supervisor layer is the core of this skill.

It should:
- launch workers
- record status transitions
- inspect objective signals instead of trusting self-reported completion
- decide whether the task is blocked, review-ready, done, or needs retry
- rewrite prompts for semantic retries when the worker solved the wrong problem
- summarize results back to the user in coordinator voice

## Task lifecycle

Model work as a persistent state machine instead of a one-shot run.

Recommended states:
- `draft`
- `queued`
- `running`
- `awaiting-review`
- `changes-requested`
- `retrying`
- `blocked`
- `completed`
- `failed`
- `cancelled`

Use explicit transitions. Do not silently treat “process exited” as “task completed”.

## Task record

Keep a JSON task file for each orchestration unit.

Recommended directory structure:

```text
local-orchestrator/
  tasks/
  logs/
  prompts/
  reviews/
  state/
```

Recommended task record shape:

```json
{
  "id": "feat-custom-templates",
  "repo": "my-repo",
  "worktree": "../worktrees/feat-custom-templates",
  "branch": "feat/custom-templates",
  "taskType": "feature",
  "role": "implementer",
  "agent": "codex",
  "status": "running",
  "attempt": 1,
  "maxAttempts": 3,
  "createdAt": 1772958600000,
  "updatedAt": 1772959200000,
  "successCriteria": [
    "build passes",
    "tests pass",
    "review complete"
  ],
  "artifacts": {
    "logPath": "local-orchestrator/logs/feat-custom-templates.log",
    "promptPath": "local-orchestrator/prompts/feat-custom-templates-attempt-1.md",
    "reviewPath": "local-orchestrator/reviews/feat-custom-templates.md",
    "prUrl": null
  }
}
```

The exact schema can evolve, but the orchestrator should always leave a durable audit trail.
For the fuller current schema shape, prefer `docs/task-schema.v1.json` and `docs/task-schema.example.json` over this abbreviated inline example.

## Routing and role guidance

Tool choice should reflect the worker role, not just the raw user wording.

### Default role mapping

- **Codex**
  - implementation lead
  - backend logic
  - complex fixes
  - multi-file refactors
  - direct code production

- **Claude Code**
  - architecture review
  - risk analysis
  - code review
  - requirements clarification
  - maintainability critique

- **OpenCode**
  - session continuation
  - alternative implementation plan
  - exploratory or agent-style follow-up work

### Intent model

When routing automatically, first classify the request into a supervisor mode.

- **continue**
  - signals: continue, session, resume, agent
  - default tool: `opencode`

- **review**
  - signals: analyze, explain, review, compare, risk, audit, architecture
  - default tool: `claude`

- **implement**
  - signals: implement, build, create, modify, refactor, fix, generate, develop
  - default tool: `codex`

- **prototype**
  - signals: demo, prototype, quick, lightweight, MVP, browser toy
  - default tool: `codex`, optionally followed by `claude` review

- **maintainable-project**
  - signals: production, maintainable, scalable, long-term, structured
  - default tool: `claude` first for stack and risk validation, then `codex` for implementation

If the task is ambiguous between rapid delivery and long-term maintainability, decide explicitly and state that bias in the user-facing summary.

## Pipelines

Do not treat multi-tool orchestration as “run everything and compare”. Prefer explicit worker roles.

### 1. `implement_and_review`

Use when the user wants a reliable default delivery flow.

- Codex: implement
- Claude Code: architecture / review / risk check
- OpenCode: optional alternative plan or follow-up patch strategy

### 2. `design_then_build`

Use when UI, UX, or solution framing needs a first pass before coding.

- planning / design worker: Claude Code or another design-capable tool if available
- Codex: implementation
- Claude Code: post-implementation review

### 3. `investigate_then_fix`

Use when the failure mode is unclear.

- Claude Code or OpenCode: isolate cause, inspect risks, propose strategy
- Codex: implement fix
- reviewer: verify regression coverage and edge cases

### 4. `parallel_compare`

Use only when the user explicitly wants comparison, diversity of solutions, or tool benchmarking.

- run multiple tools against the same scoped task
- compare outputs by correctness, maintainability, risk, and delivery speed

### 5. `pr_hardening`

Use after an implementation worker has produced a candidate result.

- reviewers run in parallel or sequence
- collect blocking vs non-blocking issues
- if needed, hand a repair brief back to the implementation worker

## Done policies

Completion must be defined by objective signals, not worker self-report.

### Feature task

Recommended checks:
- intended files changed
- build passes
- tests pass
- review completed or explicitly waived
- PR created when requested
- screenshot attached when UI changed and a screenshot requirement exists

### Bugfix task

Recommended checks:
- defect scope identified
- fix applied in intended area
- relevant tests pass or regression coverage added
- no new lint / type failures introduced

### Review-only task

Recommended checks:
- review artifact produced
- issues classified into blocking / non-blocking
- recommendation clearly stated

### Prototype task

Recommended checks:
- runnable artifact exists
- usage or launch instructions exist
- result is demonstrable even if production hardening is deferred

Always report:
- checks passed
- checks still pending
- checks failed
- whether the result is actionable now

## Retry policy

Not all retries are the same.

### Mechanical retry

Use when the failure is environmental or operational.

Examples:
- CLI startup glitch
- transient shell error
- workdir mismatch
- temporary tool availability issue
- one-off install or permission hiccup

In this case, retry the same task with corrected execution conditions.

### Semantic retry

Use when the worker moved in the wrong direction.

Examples:
- solved Y instead of X
- ignored required file or type definition
- produced an overbuilt design when a narrow fix was needed
- skipped tests or changed the wrong surface

In this case, do **not** just rerun the same prompt.

Generate a retry brief that includes:
- what the previous attempt did
- evidence of failure or mismatch
- what to preserve
- what to change
- extra context to inject
- the new acceptance focus

Example structure:

```text
Retry reason:
- Worker implemented a net-new creation flow.
- Required outcome is editing and reusing existing configuration.

Adjustments:
- Focus on reuse/edit flows, not greenfield creation.
- Reuse src/types/template.ts.
- Add tests for mutation of existing configuration objects.
- Do not spend time polishing unrelated UI.
```

## Progress reporting

Report objective state changes, not chatter.

### Include

- worker status per tool: queued / running / completed / failed
- current task lifecycle state
- whether work landed in the intended directory
- key artifact created
- done criteria met / unmet
- blocking issue if one exists
- recommended next action

### Report on

- major state change
- worker completion
- worker failure
- transition into review
- transition into retry
- final completion or terminal failure

### Stay concise when

- nothing material changed
- only timestamps changed
- the user did not request detailed check-ins

## Resource scheduling

The likely bottleneck is often local machine capacity, not model intelligence.

Supervise concurrency intentionally.

### Suggested weighting

- review-only task = weight 1
- implementation task = weight 2
- build/test-heavy task = weight 3

### Suggested policy

- keep a configurable max total weight in flight
- queue additional tasks instead of launching everything at once
- avoid overlapping heavy installs/builds unless the machine can handle them
- isolate implementation tasks into separate worktrees

If RAM, CPU, or disk pressure becomes the real limit, treat that as a scheduler concern rather than a worker failure.

## Bundled scripts

Read and use these files from the skill assets when they exist:
- `assets/scripts/run-codex.ps1`
- `assets/scripts/run-claude-code.ps1`
- `assets/scripts/run-opencode.ps1`
- `assets/scripts/route-task.ps1`
- `assets/scripts/multi-orchestrate.ps1`
- `assets/scripts/task-state.ps1`
- `assets/scripts/evaluate-done.ps1`
- `assets/scripts/generate-retry-brief.ps1`
- `assets/scripts/start-pipeline.ps1`
- `assets/scripts/supervise-task.ps1`
- `assets/scripts/launch-worker.ps1`
- `assets/scripts/reconcile-worker.ps1`

The scripts are worker adapters. The orchestration logic should live at the supervisor level.

## Operator controls

The orchestrator should support intervention.

Useful controls include:
- steer a running worker
- pause or stop a task
- cancel a task
- relaunch from a corrected workdir
- reassign the task to another tool
- trigger review-only follow-up
- promote a failed implementation into an investigate-first pipeline

## Known issues and mitigation

### 1. Path drift across mounted workspaces

Problem:
A tool may not see the intended OpenClaw workspace path and may silently continue in another mounted path.

Mitigation:
- inspect the actual reachable workdir before delegating
- verify output landed in the intended project directory
- if drift is detected, stop and relaunch with a corrected directory

### 2. Noisy wrapper output

Problem:
Wrapper output can still include startup banners, MCP warnings, and shell-specific error framing.

Mitigation:
- treat cleaned summaries as best-effort
- inspect raw excerpts when results look suspicious
- tighten cleaning rules over time based on real outputs

### 3. False completion

Problem:
A worker process can exit even though the real task is not review-ready or done.

Mitigation:
- use done policies tied to objective checks
- separate worker exit from task completion state
- require explicit supervisor transition to `completed`
- if a worker only produces analysis or a patch plan, do not mark implementation complete unless repo changes actually landed

### 4. Adapter-layer execution failure

Problem:
A worker adapter or wrapper may fail even when the underlying worker logic is still usable.
Examples include PowerShell wrapper framing, stdout/stderr capture quirks, or PTY / shell integration issues.

Mitigation:
- classify wrapper failures separately from task failures
- distinguish adapter failure from implementation failure in supervisor summaries
- if needed, relaunch the same worker brief through a simpler execution path while preserving supervisor-only boundaries
- do not silently rewrite task history to make an adapter failure look like product progress

### 5. Static retries

Problem:
Blindly rerunning the same prompt wastes time and tokens when the first attempt misunderstood the task.

Mitigation:
- classify retries as mechanical vs semantic
- generate retry briefs for semantic failures
- preserve evidence from the failed attempt

### 6. Lightweight prototype bias

Problem:
The orchestrator may prefer a lightweight prototype path when the task is ambiguous, even if the user would benefit from a more structured stack.

Mitigation:
- ask or decide explicitly between rapid prototype and maintainable project modes
- use review output to validate stack choice before implementation

### 7. Write-blocked worker runtimes

Problem:
A worker may be able to inspect and reason about the target repo but still be unable to apply edits because the runtime is read-only or policy-blocked.

Mitigation:
- classify this as an environment or policy blocker, not a semantic task failure
- preserve the worker's exact patch plan as an artifact
- mark implementation checks as pending when no repo changes landed
- let the supervisor report that the task is blocked-by-runtime-write-capability rather than blocked-by-unclear-requirements

## Practical patterns learned

### Implementation + audit split

A strong default for real coding work is:
- **Codex**: implementation lead
- **Claude Code**: architecture / audit / review
- **OpenCode**: alternative plan or session-style supplement

### Reviewers are role-based, not democratic

The point of multiple workers is not equal voting. The point is specialized pressure from different angles.

Prefer:
- one implementation lead
- one architecture/risk reviewer
- one optional alternative-plan or repair worker

### Objective completion beats conversational completion

Do not ask a worker “are you done?” when you can inspect:
- process state
- files created
- git diff
- test results
- review artifact existence
- PR existence

### Start narrow, then automate discovery

Before adding proactive task discovery from meeting notes, bug trackers, or logs, first make sure the orchestrator can:
- persist tasks
- supervise retries
- enforce done policies
- schedule safely

## Output contract

When reporting back to the user, prefer this shape:
- current lifecycle state
- what each worker contributed
- objective checks passed / failed / pending
- consensus
- differences
- recommendation
- next action
- blocker classification when relevant
- whether implementation actually landed in the repo or only an analysis/patch artifact was produced

## Blocker classification

When a task cannot advance, classify the blocker explicitly.
Do not collapse all failures into a generic blocked state.

Recommended blocker types:
- `environment`
  - runtime missing required capability
  - repo path unavailable
  - missing dependencies in allowed environment
- `policy`
  - write commands blocked
  - execution path denied by sandbox or policy gate
- `adapter`
  - wrapper script failure
  - PTY or stdout/stderr integration failure
  - orchestration-layer execution bug
- `implementation`
  - worker found a real product/code issue that still needs changes
- `semantic`
  - worker misunderstood the task or changed the wrong scope
- `mixed`
  - multiple blocker classes materially apply

Supervisor reporting should name:
- blocker type
- evidence
- whether retrying unchanged would help
- recommended next action

## Terminal and near-terminal supervisor outcomes

Use explicit end-state wording in summaries even when the internal task state machine remains simple.

Recommended outcome labels:
- `completed`
- `completed-with-analysis-only`
- `blocked-by-environment`
- `blocked-by-policy`
- `blocked-by-adapter`
- `changes-requested`
- `ready-for-hardening`
- `retry-with-semantic-brief`
- `awaiting-writable-runtime`

Notes:
- `completed-with-analysis-only` is useful when the worker produced a valid artifact, review, or patch plan, but did not land repo changes.
- `awaiting-writable-runtime` is useful when implementation scope is clear and bounded, but no writable worker runtime is available.
- `blocked-by-adapter` should be used when the worker path failed in the orchestration wrapper layer and the product task itself may still be viable.

## Operator quick start

For the current v2 scaffold, the practical operator flow is:
1. initialize a task record
2. move it to `queued`
3. run `supervise-task.ps1` with `-AutoLaunch` for safe automatic worker launch
4. add `-AutoProbe` when you want a lightweight repo/runtime probe before deeper execution
5. run `reconcile-worker.ps1` or `supervise-task.ps1` again to fold background worker state back in
6. only use retry generation when the problem is semantic rather than environmental

See also:
- `docs/README.md`
- `docs/usage-guide.md`
- `docs/operator-playbook.md`
- `docs/status.md`
- `docs/v2-summary.md`
- `docs/CHANGELOG.md`
- `docs/capability-map.md`
- `docs/script-interface.md`
- `docs/environment-failures.md`
- `docs/review-output-format.md`

## Publishing workflow

After stabilizing the local skill:
1. update `SKILL.md` and bundled scripts
2. verify local folder structure and task artifact paths
3. publish with `clawhub publish`
4. install/sync and validate in the local OpenClaw environment

---

## 中文说明

# 本地编码编排器

使用此技能将 OpenClaw 作为本地编码 CLI 的轻量级主管来运行。

此技能已从一个路由助手演进为 v2 编排支架。其目标不仅仅是将提示路由到工具。其目标是接收编码工作、将其分配给合适的本地工作程序、跟踪客观进度、协调审查、协调后台执行，并智能地重试，直到任务达到明确的完成状态或明确的阻塞状态。

## 使命

当用户希望 OpenClaw 充当本地编码工具之上的编排层时，使用此技能。

这包括以下情形：
- 在 `codex`、`claude` 和 `opencode` 之间进行选择
- 将实现和审查作为独立的工作程序角色来运行
- 跨工具比较输出
- 引导长时间运行的本地编码会话
- 通过任务文件、状态转换和审查循环来监督编码工作

此技能用于**持久化编排**，而不仅仅是一次性的提示转发。

## 严格的主管边界

默认立场：此技能是**工作的主管、协调者和审查者**，而非亲自动手的实现者。

这意味着 OpenClaw 通常应当：
- 定义任务
- 选择并启动合适的工作程序
- 协调工作程序的输出
- 验证客观检查
- 路由到审查 / 重试 / 加固
- 向用户汇报进度和决策

并且 OpenClaw 通常**不应当**：
- 直接编辑属于已委派任务的产品代码
- 通过自己实现来悄悄替换失败的工作程序
- 在同一阶段中混用协调者口吻和实现者口吻
- 仅凭工作程序声称完成就将任务报告为完成

## 何时允许直接编辑

主管的直接编辑是例外，而非默认。

允许的情形：
- 修复编排器技能本身
- 修复任务元数据、任务记录或编排脚本
- 进行解除监督阻塞所需的微小非产品变更
- 用户明确指示直接接管实现

如果主管进行了直接编辑，它应当清楚地说明，并区分：
- 哪些是主管层的工作
- 哪些是工作程序层的实现

## 工作程序优先策略

对于目标仓库内的编码任务，优先采用此顺序：
1. 当环境可行性不明确时，用一个工作程序进行探测
2. 用一个工作程序进行实现
3. 用一个审查工作程序或明确的主管审查阶段进行审查
4. 如果审查请求变更，通过一份工作程序重试简报进行加固

不要将这些步骤压缩为一次含糊的处理，除非用户明确要求速度优先于严格的编排。

## 多工作程序编排

当任务能从多个工具中受益时，主管应当分配不同的角色，而不是让每个工作程序都做所有事。

推荐模式：
- 一个主要实现者
- 一个审查者 / 规划者
- 一个次要审查者或备用实现者

随后主管应当定期检查进度，而不是一直等到最后。

定期监督意味着检查：
- 仓库变更是否真的在落地
- 某个工作程序是否陷入停滞或循环
- 审查者们对下一个边界是否达成一致
- 某个工作程序特定的阻塞是否需要重新路由或更紧凑的简报

主管随后应当将审查者的输出综合为一个具体的下一步。
不要只是把三个互不协调的意见转发给用户。

## 此技能的前提假设

机器上有可用的本地 CLI 用于：
- `codex`
- `claude`
- `opencode`

它还假设你可以创建项目特定的工作目录、将产物保留在磁盘上，并安全地运行本地后台进程。

## 执行模型

将编排器视为一个三层系统。

### 1. 接收层

接收层将用户请求转换为结构化任务。

至少捕获：
- 任务 id
- 仓库路径（优先）或仓库标识符
- worktree / 分支计划
- 任务类型
- 请求的结果
- 成功标准
- 优先工具或路由模式
- 敏感度级别
- 是否需要审查
- 是否需要测试、构建检查、截图或 PR 创建

### 2. 工作程序层

工作程序层运行一个或多个本地编码 CLI。

工作程序应在可行处保持隔离：
- 每个实现任务使用独立的 worktree 或分支
- 每个工作程序使用独立的日志
- 每次尝试使用独立的提示快照
- 每个审查者使用独立的审查输出

工作程序是工具专家，而非主管。

### 3. 主管层

主管层是此技能的核心。

它应当：
- 启动工作程序
- 记录状态转换
- 检查客观信号，而不是信任自我报告的完成
- 决定任务是被阻塞、可审查、已完成，还是需要重试
- 当工作程序解决了错误的问题时，为语义重试重写提示
- 以协调者口吻向用户总结结果

## 任务生命周期

将工作建模为持久化状态机，而非一次性运行。

推荐状态：
- `draft`
- `queued`
- `running`
- `awaiting-review`
- `changes-requested`
- `retrying`
- `blocked`
- `completed`
- `failed`
- `cancelled`

使用明确的转换。不要悄悄地将"进程退出"视为"任务完成"。

## 任务记录

为每个编排单元保留一个 JSON 任务文件。

推荐的目录结构：

```text
local-orchestrator/
  tasks/
  logs/
  prompts/
  reviews/
  state/
```

推荐的任务记录形态：

```json
{
  "id": "feat-custom-templates",
  "repo": "my-repo",
  "worktree": "../worktrees/feat-custom-templates",
  "branch": "feat/custom-templates",
  "taskType": "feature",
  "role": "implementer",
  "agent": "codex",
  "status": "running",
  "attempt": 1,
  "maxAttempts": 3,
  "createdAt": 1772958600000,
  "updatedAt": 1772959200000,
  "successCriteria": [
    "build passes",
    "tests pass",
    "review complete"
  ],
  "artifacts": {
    "logPath": "local-orchestrator/logs/feat-custom-templates.log",
    "promptPath": "local-orchestrator/prompts/feat-custom-templates-attempt-1.md",
    "reviewPath": "local-orchestrator/reviews/feat-custom-templates.md",
    "prUrl": null
  }
}
```

确切的 schema 可以演进，但编排器应当始终留下持久的审计轨迹。
对于更完整的当前 schema 形态，相比这个简化的内联示例，请优先参考 `docs/task-schema.v1.json` 和 `docs/task-schema.example.json`。

## 路由与角色指南

工具选择应当反映工作程序角色，而不仅仅是用户的原始措辞。

### 默认角色映射

- **Codex**
  - 实现主导
  - 后端逻辑
  - 复杂修复
  - 多文件重构
  - 直接代码生产

- **Claude Code**
  - 架构审查
  - 风险分析
  - 代码审查
  - 需求澄清
  - 可维护性评判

- **OpenCode**
  - 会话续接
  - 替代实现方案
  - 探索性或代理风格的后续工作

### 意图模型

在自动路由时，首先将请求分类为一种主管模式。

- **continue**
  - 信号词：continue、session、resume、agent
  - 默认工具：`opencode`

- **review**
  - 信号词：analyze、explain、review、compare、risk、audit、architecture
  - 默认工具：`claude`

- **implement**
  - 信号词：implement、build、create、modify、refactor、fix、generate、develop
  - 默认工具：`codex`

- **prototype**
  - 信号词：demo、prototype、quick、lightweight、MVP、browser toy
  - 默认工具：`codex`，可选地随后由 `claude` 审查

- **maintainable-project**
  - 信号词：production、maintainable、scalable、long-term、structured
  - 默认工具：先用 `claude` 进行技术栈和风险验证，然后用 `codex` 进行实现

如果任务在快速交付和长期可维护性之间存在歧义，请明确决定，并在面向用户的总结中陈述该倾向。

## 流水线

不要将多工具编排视为"全部运行并比较"。优先采用明确的工作程序角色。

### 1. `implement_and_review`

当用户想要一个可靠的默认交付流程时使用。

- Codex：实现
- Claude Code：架构 / 审查 / 风险检查
- OpenCode：可选的替代方案或后续补丁策略

### 2. `design_then_build`

当 UI、UX 或解决方案框架在编码前需要先做一遍时使用。

- 规划 / 设计工作程序：Claude Code，或其他可用的具备设计能力的工具
- Codex：实现
- Claude Code：实现后审查

### 3. `investigate_then_fix`

当失败模式不明确时使用。

- Claude Code 或 OpenCode：定位原因、检查风险、提出策略
- Codex：实现修复
- 审查者：验证回归覆盖和边界情况

### 4. `parallel_compare`

仅当用户明确想要比较、方案多样性或工具基准测试时使用。

- 用多个工具针对同一限定范围的任务运行
- 按正确性、可维护性、风险和交付速度比较输出

### 5. `pr_hardening`

在实现工作程序产出候选结果之后使用。

- 审查者并行或顺序运行
- 收集阻塞性与非阻塞性问题
- 如有需要，将一份修复简报交回给实现工作程序

## 完成策略

完成必须由客观信号定义，而非工作程序的自我报告。

### 功能任务

推荐检查：
- 预期文件已变更
- 构建通过
- 测试通过
- 审查已完成或已明确豁免
- 在请求时创建了 PR
- 当 UI 变更且存在截图要求时附上了截图

### 缺陷修复任务

推荐检查：
- 已识别缺陷范围
- 修复应用在预期区域
- 相关测试通过或已添加回归覆盖
- 未引入新的 lint / 类型失败

### 仅审查任务

推荐检查：
- 已产出审查产物
- 问题已分类为阻塞 / 非阻塞
- 已清晰陈述建议

### 原型任务

推荐检查：
- 存在可运行的产物
- 存在使用或启动说明
- 即使生产加固被推迟，结果也是可演示的

始终报告：
- 通过的检查
- 仍待定的检查
- 失败的检查
- 结果当前是否可操作

## 重试策略

并非所有重试都相同。

### 机械性重试

当失败属于环境性或操作性时使用。

示例：
- CLI 启动小故障
- 瞬时 shell 错误
- workdir 不匹配
- 临时工具可用性问题
- 一次性的安装或权限小问题

在这种情况下，用已纠正的执行条件重试同一任务。

### 语义性重试

当工作程序走错了方向时使用。

示例：
- 解决了 Y 而不是 X
- 忽略了必需的文件或类型定义
- 在需要窄范围修复时产出了过度构建的设计
- 跳过了测试或更改了错误的面

在这种情况下，**不要**只是重新运行同一提示。

生成一份重试简报，其中包括：
- 上一次尝试做了什么
- 失败或不匹配的证据
- 要保留什么
- 要更改什么
- 要注入的额外上下文
- 新的验收焦点

示例结构：

```text
Retry reason:
- Worker implemented a net-new creation flow.
- Required outcome is editing and reusing existing configuration.

Adjustments:
- Focus on reuse/edit flows, not greenfield creation.
- Reuse src/types/template.ts.
- Add tests for mutation of existing configuration objects.
- Do not spend time polishing unrelated UI.
```

## 进度报告

报告客观的状态变化，而非闲聊。

### 应包含

- 每个工具的工作程序状态：queued / running / completed / failed
- 当前任务生命周期状态
- 工作是否落地于预期目录
- 创建的关键产物
- 完成标准满足 / 未满足
- 阻塞问题（如有）
- 推荐的下一步动作

### 应在以下时机报告

- 重大状态变化
- 工作程序完成
- 工作程序失败
- 进入审查的转换
- 进入重试的转换
- 最终完成或终态失败

### 应在以下情况保持简洁

- 没有实质性变化
- 仅时间戳发生变化
- 用户未请求详细的进度反馈

## 资源调度

可能的瓶颈往往是本地机器容量，而非模型智能。

刻意地监督并发。

### 建议权重

- 仅审查任务 = 权重 1
- 实现任务 = 权重 2
- 构建/测试密集型任务 = 权重 3

### 建议策略

- 保持一个可配置的在途最大总权重
- 排队额外任务，而不是一次性启动所有任务
- 避免重叠的繁重安装/构建，除非机器能够承受
- 将实现任务隔离到独立的 worktree 中

如果 RAM、CPU 或磁盘压力成为真正的限制，请将其视为调度器的关切，而非工作程序的失败。

## 捆绑脚本

当以下文件存在时，从技能资产中读取并使用它们：
- `assets/scripts/run-codex.ps1`
- `assets/scripts/run-claude-code.ps1`
- `assets/scripts/run-opencode.ps1`
- `assets/scripts/route-task.ps1`
- `assets/scripts/multi-orchestrate.ps1`
- `assets/scripts/task-state.ps1`
- `assets/scripts/evaluate-done.ps1`
- `assets/scripts/generate-retry-brief.ps1`
- `assets/scripts/start-pipeline.ps1`
- `assets/scripts/supervise-task.ps1`
- `assets/scripts/launch-worker.ps1`
- `assets/scripts/reconcile-worker.ps1`

这些脚本是工作程序适配器。编排逻辑应当存在于主管层级。

## 操作员控制

编排器应当支持干预。

有用的控制包括：
- 引导一个正在运行的工作程序
- 暂停或停止一个任务
- 取消一个任务
- 从已纠正的 workdir 重新启动
- 将任务重新分配给另一个工具
- 触发仅审查的后续
- 将失败的实现提升为先调查的流水线

## 已知问题与缓解

### 1. 跨挂载工作区的路径漂移

问题：
某个工具可能看不到预期的 OpenClaw 工作区路径，并可能悄悄地在另一个挂载路径中继续。

缓解：
- 在委派之前检查实际可达的 workdir
- 验证输出落地于预期的项目目录
- 如果检测到漂移，停止并用已纠正的目录重新启动

### 2. 嘈杂的包装器输出

问题：
包装器输出仍可能包含启动横幅、MCP 警告和 shell 特定的错误框架。

缓解：
- 将清理后的总结视为尽力而为
- 当结果看起来可疑时检查原始摘录
- 随着时间推移，基于真实输出收紧清理规则

### 3. 虚假完成

问题：
即使真正的任务尚未可审查或完成，工作程序进程也可能退出。

缓解：
- 使用与客观检查绑定的完成策略
- 将工作程序退出与任务完成状态分开
- 要求明确的主管转换到 `completed`
- 如果工作程序仅产出分析或补丁计划，在仓库变更确实落地之前不要将实现标记为完成

### 4. 适配器层执行失败

问题：
即使底层工作程序逻辑仍可用，工作程序适配器或包装器也可能失败。
示例包括 PowerShell 包装器框架、stdout/stderr 捕获怪癖，或 PTY / shell 集成问题。

缓解：
- 将包装器失败与任务失败分开分类
- 在主管总结中区分适配器失败与实现失败
- 如有需要，通过更简单的执行路径重新启动同一工作程序简报，同时保留仅主管的边界
- 不要悄悄地改写任务历史，以使适配器失败看起来像产品进展

### 5. 静态重试

问题：
当第一次尝试误解了任务时，盲目地重新运行同一提示会浪费时间和 token。

缓解：
- 将重试分类为机械性 vs 语义性
- 为语义性失败生成重试简报
- 保留失败尝试的证据

### 6. 轻量原型偏好

问题：
当任务有歧义时，编排器可能倾向于轻量原型路径，即使用户从更结构化的技术栈中会获益更多。

缓解：
- 在快速原型与可维护项目模式之间明确询问或决定
- 使用审查输出在实现前验证技术栈选择

### 7. 写入受阻的工作程序运行时

问题：
工作程序可能能够检查并推理目标仓库，但由于运行时是只读的或被策略阻止，仍无法应用编辑。

缓解：
- 将其分类为环境或策略阻塞，而非语义任务失败
- 将工作程序的确切补丁计划保留为产物
- 当没有仓库变更落地时，将实现检查标记为待定
- 让主管报告任务是 blocked-by-runtime-write-capability，而非 blocked-by-unclear-requirements

## 习得的实用模式

### 实现 + 审计拆分

对于真实编码工作，一个强默认是：
- **Codex**：实现主导
- **Claude Code**：架构 / 审计 / 审查
- **OpenCode**：替代方案或会话式补充

### 审查者是基于角色的，而非民主投票的

多个工作程序的意义不在于平等投票。意义在于来自不同角度的专门化压力。

优先：
- 一个实现主导
- 一个架构/风险审查者
- 一个可选的替代方案或修复工作程序

### 客观完成胜过对话式完成

当你可以检查以下内容时，不要问工作程序"你完成了吗？"：
- 进程状态
- 创建的文件
- git diff
- 测试结果
- 审查产物是否存在
- PR 是否存在

### 从窄处开始，然后自动化发现

在添加从会议记录、缺陷跟踪器或日志中主动发现任务之前，首先确保编排器能够：
- 持久化任务
- 监督重试
- 强制执行完成策略
- 安全地调度

## 输出契约

向用户汇报时，优先采用此形态：
- 当前生命周期状态
- 每个工作程序贡献了什么
- 客观检查通过 / 失败 / 待定
- 共识
- 分歧
- 建议
- 下一步动作
- 相关时的阻塞分类
- 实现是否真正落地于仓库，还是仅产出了分析/补丁产物

## 阻塞分类

当任务无法推进时，明确地分类阻塞。
不要将所有失败压缩为一个通用的阻塞状态。

推荐的阻塞类型：
- `environment`
  - 运行时缺少必需能力
  - 仓库路径不可用
  - 允许环境中缺少依赖
- `policy`
  - 写入命令被阻止
  - 执行路径被沙箱或策略门禁拒绝
- `adapter`
  - 包装器脚本失败
  - PTY 或 stdout/stderr 集成失败
  - 编排层执行缺陷
- `implementation`
  - 工作程序发现了一个仍需变更的真实产品/代码问题
- `semantic`
  - 工作程序误解了任务或更改了错误的范围
- `mixed`
  - 多个阻塞类别实质性适用

主管报告应当指明：
- 阻塞类型
- 证据
- 不加更改地重试是否会有帮助
- 推荐的下一步动作

## 终态与近终态的主管结果

即使内部任务状态机保持简单，也要在总结中使用明确的终态措辞。

推荐的结果标签：
- `completed`
- `completed-with-analysis-only`
- `blocked-by-environment`
- `blocked-by-policy`
- `blocked-by-adapter`
- `changes-requested`
- `ready-for-hardening`
- `retry-with-semantic-brief`
- `awaiting-writable-runtime`

注意：
- 当工作程序产出了有效的产物、审查或补丁计划，但未落地仓库变更时，`completed-with-analysis-only` 很有用。
- 当实现范围清晰且有界，但没有可写的工作程序运行时可用时，`awaiting-writable-runtime` 很有用。
- 当工作程序路径在编排包装器层失败而产品任务本身可能仍然可行时，应使用 `blocked-by-adapter`。

## 操作员快速开始

对于当前的 v2 支架，实用的操作员流程是：
1. 初始化一个任务记录
2. 将其移至 `queued`
3. 以 `-AutoLaunch` 运行 `supervise-task.ps1` 以安全地自动启动工作程序
4. 当你想在更深入的执行之前进行轻量的仓库/运行时探测时，加上 `-AutoProbe`
5. 再次运行 `reconcile-worker.ps1` 或 `supervise-task.ps1` 以将后台工作程序状态折回
6. 仅当问题是语义性而非环境性时才使用重试生成

另请参阅：
- `docs/README.md`
- `docs/usage-guide.md`
- `docs/operator-playbook.md`
- `docs/status.md`
- `docs/v2-summary.md`
- `docs/CHANGELOG.md`
- `docs/capability-map.md`
- `docs/script-interface.md`
- `docs/environment-failures.md`
- `docs/review-output-format.md`

## 发布工作流

在稳定本地技能之后：
1. 更新 `SKILL.md` 和捆绑脚本
2. 验证本地文件夹结构和任务产物路径
3. 用 `clawhub publish` 发布
4. 在本地 OpenClaw 环境中安装/同步并验证
