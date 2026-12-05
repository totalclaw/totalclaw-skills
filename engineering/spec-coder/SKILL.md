---
name: spec-coder
description: |
  具有多角色专家评审门的结构化规范优先开发工作流程：
  澄清需求，编写规范文档（需求/设计/任务），
  根据规范生成代码，通过实际测试进行验证，并在保持不变的情况下进行迭代
  规范和代码同步。当用户想要构建一个功能或系统时使用
  规范优先的方法，提到“规范编码”，“规范驱动的开发”，
  或者要求在编码之前编写规范。
description_en: >-
  Structured spec-first development workflow with a multi-role expert review gate: clarify requirements, write spec documents (requirements/design/tasks), generate code from the spec, verify with real tests, and iterate while keeping spec and code in sync. Use when the user wants to build a feature or system with a spec-first approach, mentions "spec coding", "spec-driven development", or asks to write a spec before coding.
description_ar: >-
  سير عمل تطوير منظم يبدأ بالمواصفات مع بوابة مراجعة خبيرة متعددة الأدوار: توضيح المتطلبات، وكتابة وثائق المواصفات (المتطلبات/التصميم/المهام)، وتوليد الكود وفق المواصفات، والتحقق عبر اختبارات فعلية، والتكرار مع الحفاظ على تزامن المواصفات والكود. استخدمها عندما يريد المستخدم بناء ميزة أو نظام بنهج يبدأ بالمواصفات، أو يذكر "البرمجة بالمواصفات"، أو "التطوير المدفوع بالمواصفات"، أو يطلب كتابة مواصفات قبل البرمجة.
description_ms: >-
  Aliran kerja pembangunan berorientasikan spesifikasi berstruktur dengan gerbang semakan pakar berbilang peranan: jelaskan keperluan, tulis dokumen spesifikasi (keperluan/reka bentuk/tugas), jana kod daripada spesifikasi, sahkan melalui ujian sebenar, dan ulang sambil mengekalkan penyegerakan spesifikasi dan kod. Gunakan apabila pengguna ingin membina ciri atau sistem dengan pendekatan berorientasikan spesifikasi, menyebut "pengekodan spesifikasi", "pembangunan dipacu spesifikasi", atau meminta spesifikasi ditulis sebelum pengekodan.
description_vi: >-
  Quy trình phát triển ưu tiên đặc tả có cấu trúc với cổng đánh giá chuyên gia đa vai trò: làm rõ yêu cầu, viết tài liệu đặc tả (yêu cầu/thiết kế/nhiệm vụ), tạo mã từ đặc tả, xác minh bằng kiểm thử thực tế, và lặp lại trong khi giữ đặc tả và mã đồng bộ. Dùng khi người dùng muốn xây dựng một tính năng hoặc hệ thống theo cách ưu tiên đặc tả, đề cập đến "lập trình đặc tả", "phát triển dựa trên đặc tả", hoặc yêu cầu viết đặc tả trước khi lập trình.

---

# Spec Coding Workflow

Write specs first, then generate code. 5 phases, each producing artifacts that feed the next. Expert review gates between phases catch issues early.

## Session Start

On every new session:

1. **Read `specs/status.md`** to identify current phase, active changes, and deferred items.
2. **Read phase-relevant spec files** — see Quick Reference table below for which artifacts each phase produces/consumes.
3. **Confirm with the user** which phase/gate to continue from. If mid-phase, summarize progress so far.
4. **No `specs/status.md`?** This is a new project — start from Phase 0 (existing codebase) or Phase 1 (greenfield).

## Workflow Overview

```
Phase 0 ──→ Phase 1 ──→ ║Gate 1║ ──→ Phase 2a ──→ Phase 2b ──→ ║Gate 2║
(scan)      (clarify)    (req.)       (design)      (preview)     (design)
                                                                     │
    ┌────────────────────────────────────────────────────────────────┘
    ▼
Phase 2c ──→ Phase 2d ──→ ║Gate 3║ ──→ Phase 3 ──→ ║Gate 4║ ──→ Phase 4 ──→ Phase 5
(tasks)      (specs)       (plan)       (code)       (code)       (verify)    (iterate)
                                                                                  │
                                                                    ┌─────────────┘
                                                                    ▼
                                                              Re-trigger Gate
                                                              2 / 3 / 4 based
                                                              on change scope
```

Gates auto-approve when no Critical/Major issues. See [Expert Review Protocol](references/expert-review-protocol.md) for details.

### Quick Reference

| Phase | Input | Output | Gate | Next |
|-------|-------|--------|------|------|
| 0. Codebase Scan | codebase files | `status.md` § Codebase Context | — | Phase 1 |
| 1. Clarify & Scope | user requirements + Phase 0 context | `requirements.md` | Gate 1 (req.) | Phase 2a |
| 2a. Technical Design | `requirements.md` | `design.md` | — | Phase 2b |
| 2b. Design Preview | `design.md` | `design-preview/` | Gate 2 (design) | Phase 2c |
| 2c. Task Breakdown | `design.md` + `requirements.md` | `tasks.md` | — | Phase 2d |
| 2d. Feature Specs | `tasks.md` + `design.md` | `spec_xxx.md` | Gate 3 (plan) | Phase 3 |
| 3. Generate | `tasks.md` + `spec_xxx.md` | code + tests | Gate 4 (code) | Phase 4 |
| 4. Verify | code + tests + `spec_xxx.md` | test results, Implementation Map | — | Phase 5 or done |
| 5. Evolve | trunk specs + user request | `changes/` | scoped gate | → Phase 1–4 |

## When to Use

**Trigger conditions:**
- User mentions "spec coding", "spec-first", "spec-driven development"
- User asks to write specs / requirements / design docs before implementation
- User mentions phase keywords: "clarify requirements", "write a spec", "generate from spec"

**When NOT to use:** Pure bug fixes, one-line config changes, dependency updates, or tasks completable in < 15 minutes without design decisions.

**Complexity triage — choose the right track:**

| Track | When | Phases | Artifacts | Review Depth |
|-------|------|--------|-----------|-------------|
| **Small** | Single endpoint, field addition, < 1 hr | Spec (lite) → Generate → Verify | `spec_xxx.md` only | Lite (1–2 roles, skip if trivial) |
| **Medium** | Single feature, 1–4 hrs, 1–3 modules | Clarify (brief) → Spec → Generate → Verify | `spec_xxx.md` + `tasks.md` | Standard (2–3 roles) |
| **Large** | Multi-module, > 4 hrs, or new system | Full 5-phase workflow | All spec files | Full (all roles) |

Ask the user which track fits, or infer from the scope of their request.

**Small track shortcut:**
Skip Phase 1. Write a single `spec_xxx.md` (Interface + Business Rules + Test Points only), then go straight to Generate → Verify.

**Medium track shortcut:**
Phase 1 is a brief bullet-point confirmation (no full `requirements.md`). Phase 2 produces `tasks.md` + `spec_xxx.md` only (skip `design.md` and `design-preview/` unless architecture decisions are needed).

**Mid-project entry:**
If the user already has spec files or an existing codebase, read them first. Validate existing artifacts against the expected format, then confirm which phase to start from.

## File Organization

Two-layer structure: **trunk** (current system truth) + **changes** (incremental work).

```
specs/
├── index.md                    ← navigation hub: all features & recent changes
├── requirements.md             ← project-level requirements (grows incrementally)
├── design.md                   ← system-level architecture (grows incrementally)
├── design-preview/
├── tasks.md                    ← active tasks only
├── status.md
├── spec_<feature_name>.md      ← feature specs (current truth, one per feature)
└── changes/                    ← all incremental work
    ├── FEAT-NNN-name/          ← new feature (full spec lifecycle)
    │   ├── spec.md
    │   ├── design.md
    │   ├── tasks.md
    │   └── delta.md            ← merge instructions for trunk
    ├── CHG-NNN-name/           ← change/enhancement (delta only)
    │   ├── spec.md             ← ADDED / MODIFIED / REMOVED sections
    │   ├── tasks.md
    │   └── delta.md
    └── archive/                ← completed & merged changes
```

**First-time projects:** Start with trunk only (no `changes/` needed). The changes layer is introduced when the first post-v1 feature or modification begins.

For full lifecycle management details, see [Spec Lifecycle Management](references/spec-lifecycle.md).

## Phase 0 (Optional): Codebase Scan

For existing codebases, run before Phase 1: read dependency files to detect tech stack, list directory tree, identify existing interfaces/models/conventions, and summarize findings.

**Output:** Write results to `specs/status.md` under `## Codebase Context` (tech stack, key conventions, existing interfaces, directory structure summary). This persists the scan across sessions. Phase 1 references this for requirements scoping; Phase 2a references it for architecture decisions.

## Phase 1: Clarify & Scope

**Goal:** Turn informal requirements into a confirmed, structured `requirements.md`.

**Constraints:** Do NOT write any code. Only ask questions and produce documents.

1. **Interactive Clarification** — Ask user for raw requirements. Summarize goals (3–5 bullets), list ambiguities with options, suggest unconsidered constraints. Iterate until confirmed.
2. **Structured Requirements** — Produce `specs/requirements.md` (see [template](references/templates.md#requirementsmd-template)): Background & Objectives, User Roles & Use Cases, Functional Requirements (FR-001...), Non-Functional Requirements, Out of Scope. If Phase 0 ran, populate the "Existing Architecture" section with requirement-relevant context from `status.md` § Codebase Context.

### → Gate 1: Requirements Review

Per [Expert Review Protocol — Gate 1](references/expert-review-protocol.md#gate-1-requirements-review-after-phase-1). **Exit:** User approves (or auto-approved).

## Phase 2: Spec

**Goal:** Produce spec documents that directly drive code generation.

### 2a: Technical Design → `specs/design.md`

Based on `requirements.md`, produce `specs/design.md` (see [template](references/templates.md#designmd-template)):
1. Architecture overview (tech stack, layers, services)
2. Core module breakdown with responsibilities and dependency directions
3. Key data models, interfaces & interaction flows
4. Cross-cutting concerns (error handling, auth, observability, deployment) — skip on Small track
5. NFR fulfillment matrix + key architecture decisions (ADR format) — skip on Small/Medium track

For existing codebases: populate "Existing Architecture" section with architecture-relevant context from `status.md` § Codebase Context (what's new vs. modified).

### 2b: Design Preview → `specs/design-preview/`

Self-contained HTML prototype visualizing architecture, module layout, UI screens or API flows, and data models.

**Constraints:**
- Single HTML file per page/screen (inline CSS + JS, no external dependencies) — must open in any browser without a build step.
- Target: validate information architecture and user flow, not pixel-perfect design. Lo-fi is acceptable.
- Limit to ≤ 5 key screens/pages. Prioritize primary user workflow.
- For non-UI projects: Architecture Diagram Preview only (module relationships + data flow as a single HTML page).

**UI projects:** All generated UI must follow the [UI Design Guidelines](references/ui-design-guidelines.md) to avoid AI-template aesthetics.

### → Gate 2: Design Review (2a + 2b combined)

Per [Expert Review Protocol — Gate 2](references/expert-review-protocol.md#gate-2-design-review-after-phase-2a--2b-combined). **Exit:** User approves (or auto-approved).

### 2c: Task Breakdown → `specs/tasks.md`

Task table (see [template](references/templates.md#tasksmd-template)). Target granularity: 30–90 min per task.

### 2d: Feature Spec → `specs/spec_<feature>.md`

Per feature (see [template](references/templates.md#spec_xxxmd-template)): Feature Description & Use Cases, Interface Definition, Data Model, Business Rules & Edge Cases, Test Points (≥ 5 per feature, complex: 10–20; categories: Normal / Error / Boundary / Combination).

### → Gate 3: Implementation Plan Review (2c + 2d combined)

Per [Expert Review Protocol — Gate 3](references/expert-review-protocol.md#gate-3-implementation-plan-review-after-phase-2c--2d-combined). **Exit:** User approves (or auto-approved).

### Spec Quality Checklist

Before leaving Phase 2: every interface has explicit I/O types; every business rule has ≥ 1 test point; specs describe **what** not **how**; each spec is self-contained for code generation; edge cases are explicit, not implied.

## Phase 3: Generate

**Goal:** Produce implementation code + tests strictly based on the spec.

**Spec adherence — tiered rules:**

| Tier | Scope | Rule |
|------|-------|------|
| **Strict** | Interfaces, data models, business rules | Follow spec exactly. Do not change signatures, field names, or behavior. |
| **Flexible** | Internal implementation (function names, code organization, logging, error messages) | AI decides, but must note deviations in Human-review points. |
| **SPEC-GAP** | Scenarios the spec doesn't cover (discovered during coding) | Implement a reasonable solution, tag it `[SPEC-GAP]`, and continue. Collect all gaps for batch review in Phase 4. |

Never silently deviate from Strict-tier items. If a Strict item is wrong or incomplete, flag it and ask the user — but do not block on every minor gap.

### Execution Strategy

1. **Order:** Sort tasks by dependency graph (topological order). Infrastructure/setup tasks first.
2. **Parallelism:** Tasks with no mutual dependencies may be executed in parallel (e.g., via subagents). Tasks sharing the same module should be sequential to avoid merge conflicts.
3. **Commit cadence:** One commit per task, tagged with task ID: `feat(TASK-001): ...`
4. **Failure handling:** If a task fails to generate or test correctly after 2 attempts, mark it `Blocked` in `tasks.md`, log the reason, and continue with non-dependent tasks. Return to blocked tasks after unblocked tasks complete.
5. **Progress tracking:** Update `tasks.md` Status column (`Pending` → `In Progress` → `Done` / `Blocked`) as each task progresses.

### Steps

1. Scan project structure and tech stack (or use Phase 0 results).
2. For each task in `tasks.md` (per execution strategy above), take its linked `spec_xxx.md` as input.
3. Output per task:
   - File list (create vs. modify, with paths)
   - Implementation code
   - Tests derived from spec Test Points (TP-001 → test function)
   - Human-review points — Flexible-tier deviations + all `[SPEC-GAP]` items
4. Add spec traceability comments at module/class level: `// SPEC: spec_auth.md | TASK-002` — enables reverse lookup from code to spec.

For existing codebases: clearly distinguish "new file" vs. "modify existing file" and show diffs for modifications.

### → Gate 4: Code Review

Per [Expert Review Protocol — Gate 4](references/expert-review-protocol.md#gate-4-code-review-after-phase-3). **Exit:** User approves (or auto-approved). Proceed to Phase 4.

## Phase 4: Verify

**Goal:** Confirm generated code satisfies the spec through execution (static compliance is already covered by Gate 4).

### 4a: Dynamic Verification

Run the following checks in order. Stop and fix if any step fails.

1. **Build** — Project compiles / bundles without errors.
2. **Lint & Type Check** — Run linter and type checker (if available). Zero errors required; warnings acceptable.
3. **Unit Tests** — Execute test suite (`pytest`, `npm test`, `go test`, etc.). Map each TP-ID to pass/fail.
4. **Integration Tests** — Run integration / E2E tests if defined in `tasks.md`.
5. **Coverage Check** — Report test coverage. Flag spec Test Points that have no corresponding test execution.
6. **NFR Verification** — If `requirements.md` defines measurable NFRs (response time, throughput), run benchmarks and compare. Log results even if not blocking.
7. **Manual Test Checklist** — For tasks marked `AI-Auto: No` in `tasks.md`, generate a manual test checklist with steps and expected results for the user to execute.

### 4b: SPEC-GAP Resolution

For each `[SPEC-GAP]` from Phase 3: **Accept** (update spec) / **Reject** (fix code) / **Defer** (add to backlog).

### 4c: Implementation Map Update

After all tests pass, update the `## Implementation Map` section in each `spec_xxx.md` with the actual code file paths and function/class names. This enables reverse lookup from spec to code.

### Output & Transitions

- **Passed** — items satisfying the spec; **Failed** — items deviating (recommend: fix spec or fix code)
- All passed → Phase 5 or next task. Failed → fix in Phase 2 or 3 → re-verify.

**Exit condition:** All items pass, or user acknowledges remaining gaps.

**Workflow completion (initial build):** If this is the initial build and no further changes are planned, update `status.md`: mark all phases complete, remove the Initial Build Progress table, and present a summary to the user (features built, test pass rate, deferred items count).

## Phase 5: Evolve — New Features & Changes

**Goal:** Add new capabilities or modify existing ones while keeping all specs in sync.

**Key rule:** Always update the spec BEFORE updating the code. Every change goes through `specs/changes/`.

### Step 1: Classify the Work

| Type | Criteria | Action |
|------|----------|--------|
| **New Feature** | Independent business value, new interfaces/models | Create `specs/changes/FEAT-NNN-name/`, run full Phase 1–4 within it |
| **Change / Enhancement** | Modifies existing feature behavior | Create `specs/changes/CHG-NNN-name/`, write delta spec, run Phase 2d–4 |
| **Trivial Fix** | Single spec file, single section, no interface/model change | Update trunk spec directly with changelog entry, skip change dir |

### Step 2: Overlap Check

Before creating the change directory, run [Overlap Check](references/spec-lifecycle.md#overlap-check) against all In-Progress changes listed in `specs/index.md`. If overlapping Target Specs are found, warn the user and agree on a resolution strategy before proceeding.

### Step 3: Work Within the Change Directory

For Features: run the full workflow (Phase 1–4) inside `specs/changes/FEAT-NNN/`.
For Changes: write a delta-format `spec.md` (ADDED / MODIFIED / REMOVED), then run Phase 2d–4.
For Changes that add/remove screens, modify navigation structure, or alter primary interaction patterns (e.g., forms → tables): also run Phase 2b to update `design-preview/`.

**Path rule:** All Phase 1–4 outputs go into the change directory, not the trunk. For example, Phase 2a produces `specs/changes/FEAT-NNN/design.md`, not `specs/design.md`. The trunk is only updated during Step 4 (Merge to Trunk).

**Nesting rule:** Changes are always flat — never create a change inside another change directory. If FEAT-NNN's implementation reveals the need for an additional feature, create a sibling `FEAT-NNN+1` at the top level (`specs/changes/FEAT-NNN+1-name/`) and add a dependency note in both `tasks.md` files.

Apply the same review gates as the main workflow, scoped to the change:
- Interface/architecture change → Gate 2 | Business rule change → Gate 3 | Implementation-only → Gate 4

### Step 4: Cross-Feature Impact Analysis

Before generating code, analyze impact across ALL trunk specs:
- **Direct:** Specs explicitly modified by this change.
- **Indirect:** Specs that depend on modified interfaces or data models.
- **Test:** Test points in other specs that may need updating.

Present impact analysis to the user for confirmation.

### Step 5: Merge to Trunk

After code is verified (Phase 4 passed):
1. **(Features only)** Copy `changes/FEAT-NNN/spec.md` to `specs/spec_<feature>.md`.
2. Generate `delta.md` — merge instructions listing every trunk file/section to update.
3. Apply delta to trunk specs (`specs/*.md`): insert ADDED content, replace MODIFIED sections, remove REMOVED items.
4. Add changelog entries to every modified trunk file.
5. Update `specs/index.md` with the change reference.
6. Commit all trunk updates atomically: `spec: merge FEAT/CHG-NNN to trunk`.
7. Move change directory to `specs/changes/archive/`.

For full lifecycle details, merge rules, and scaling guidance, see [Spec Lifecycle Management](references/spec-lifecycle.md).

## Cross-Phase Guidelines

- **No phase skipping:** Do not generate code without a confirmed spec. Ask user for confirmation before advancing phases.
- **Spec-code traceability:** Every code change traces to a spec item (TASK-ID + TP-ID); every spec item has corresponding code and tests.
- **Status tracking:** Maintain `specs/status.md` (see [template](references/templates-lifecycle.md#statusmd-template)). Update at each phase end with current phase, gate results, and deferred item counts. On session start, read `specs/status.md` first to restore context.
- **Context management:** Keep each spec file under ~300 lines. In Phase 3, feed only the relevant `spec_xxx.md` + related `design.md` sections — not all spec files at once.
- **Expert review:** All review gates follow the [Expert Review Protocol](references/expert-review-protocol.md). Key points: auto-approve when no Critical/Major issues; max 3 rounds per gate; track prior issues across rounds; deferred items logged in spec files. Users can set review preferences in `specs/status.md`.
- **UI de-AI aesthetic:** All user-facing UI must follow the [UI Design Guidelines](references/ui-design-guidelines.md) to avoid AI-template aesthetics. Gate 2 and Gate 4 reviewers check UI against the de-AI checklist.

## Error Recovery

| Scenario | Recovery Action |
|----------|----------------|
| **Phase 3: Task fails after 2 attempts** | Mark task `Blocked` in `tasks.md`, log root cause, continue with non-dependent tasks. After all other tasks complete, revisit blocked tasks — may require spec revision (back to Phase 2d). |
| **Phase 4: Tests fail** | Categorize: spec bug (fix spec then re-generate) vs. code bug (fix code, re-run tests). Do not loop more than 3 fix-verify cycles per task — escalate to user. |
| **Phase 4: Test environment unavailable** | Generate manual test checklist, document expected setup, and mark verification as `Pending-Env` in `status.md`. Proceed with remaining phases that don't require the environment. |
| **SPEC-GAP: Cannot decide autonomously** | Tag as `[SPEC-GAP-BLOCKED]`, implement a safe no-op or error response as placeholder, and batch all blocked gaps for user decision before Phase 4 verification. |
| **Phase 5: Delta merge conflict** | Follow conflict handling in [spec-lifecycle.md](references/spec-lifecycle.md#conflict-handling). Never force-overwrite trunk — always present both versions to the user. |
| **Cross-session context loss** | Read `specs/status.md` + last completed artifacts (see Session Start). If status.md is missing or stale, scan `specs/` directory structure and `tasks.md` status to reconstruct state. |
| **Phase 1: Requirements deadlock** | If the user cannot decide after 3 clarification rounds, present a default recommendation with rationale. Ask for explicit approval or override. Do not loop indefinitely. |
| **Phase 2: Design deadlock** | If two design options are equally viable, document both in ADR format (pros/cons/consequences), provide a recommended option, and ask the user to decide. Limit to 2 discussion rounds, then adopt the recommendation if no response. |

## Templates

For spec file templates, see [templates.md](references/templates.md) (core) and [templates-lifecycle.md](references/templates-lifecycle.md) (lifecycle & review).

---

## 中文说明

# Spec Coding Workflow

先写规范，再生成代码。共 5 个阶段，每个阶段产出供下一阶段使用的产物。各阶段之间的专家评审门可尽早发现问题。

## 会话开始

每次新会话时：

1. **读取 `specs/status.md`** 以识别当前阶段、进行中的变更和已推迟的事项。
2. **读取与阶段相关的规范文件** —— 参见下方的快速参考表，了解每个阶段产出/消费哪些产物。
3. **与用户确认** 从哪个阶段/门继续。如果处于阶段中途，请总结目前的进展。
4. **没有 `specs/status.md`？** 这是一个新项目 —— 从 Phase 0（已有代码库）或 Phase 1（全新项目）开始。

## 工作流概览

```
Phase 0 ──→ Phase 1 ──→ ║Gate 1║ ──→ Phase 2a ──→ Phase 2b ──→ ║Gate 2║
(scan)      (clarify)    (req.)       (design)      (preview)     (design)
                                                                     │
    ┌────────────────────────────────────────────────────────────────┘
    ▼
Phase 2c ──→ Phase 2d ──→ ║Gate 3║ ──→ Phase 3 ──→ ║Gate 4║ ──→ Phase 4 ──→ Phase 5
(tasks)      (specs)       (plan)       (code)       (code)       (verify)    (iterate)
                                                                                  │
                                                                    ┌─────────────┘
                                                                    ▼
                                                              Re-trigger Gate
                                                              2 / 3 / 4 based
                                                              on change scope
```

当没有 Critical/Major 级别问题时，各门会自动批准。详见 [Expert Review Protocol](references/expert-review-protocol.md)。

### 快速参考

| Phase | Input | Output | Gate | Next |
|-------|-------|--------|------|------|
| 0. Codebase Scan | codebase files | `status.md` § Codebase Context | — | Phase 1 |
| 1. Clarify & Scope | user requirements + Phase 0 context | `requirements.md` | Gate 1 (req.) | Phase 2a |
| 2a. Technical Design | `requirements.md` | `design.md` | — | Phase 2b |
| 2b. Design Preview | `design.md` | `design-preview/` | Gate 2 (design) | Phase 2c |
| 2c. Task Breakdown | `design.md` + `requirements.md` | `tasks.md` | — | Phase 2d |
| 2d. Feature Specs | `tasks.md` + `design.md` | `spec_xxx.md` | Gate 3 (plan) | Phase 3 |
| 3. Generate | `tasks.md` + `spec_xxx.md` | code + tests | Gate 4 (code) | Phase 4 |
| 4. Verify | code + tests + `spec_xxx.md` | test results, Implementation Map | — | Phase 5 or done |
| 5. Evolve | trunk specs + user request | `changes/` | scoped gate | → Phase 1–4 |

## 何时使用

**触发条件：**
- 用户提到 "spec coding"、"spec-first"、"spec-driven development"
- 用户要求在实现前编写规范 / 需求 / 设计文档
- 用户提到阶段关键词："clarify requirements"、"write a spec"、"generate from spec"

**何时不使用：** 纯粹的 bug 修复、单行配置变更、依赖更新，或可在 < 15 分钟内完成且无需设计决策的任务。

**复杂度分诊 —— 选择合适的轨道：**

| Track | When | Phases | Artifacts | Review Depth |
|-------|------|--------|-----------|-------------|
| **Small** | Single endpoint, field addition, < 1 hr | Spec (lite) → Generate → Verify | `spec_xxx.md` only | Lite (1–2 roles, skip if trivial) |
| **Medium** | Single feature, 1–4 hrs, 1–3 modules | Clarify (brief) → Spec → Generate → Verify | `spec_xxx.md` + `tasks.md` | Standard (2–3 roles) |
| **Large** | Multi-module, > 4 hrs, or new system | Full 5-phase workflow | All spec files | Full (all roles) |

询问用户哪个轨道合适，或从其请求的范围推断。

**Small 轨道快捷方式：**
跳过 Phase 1。编写单个 `spec_xxx.md`（仅 Interface + Business Rules + Test Points），然后直接进入 Generate → Verify。

**Medium 轨道快捷方式：**
Phase 1 是简短的要点确认（不需要完整的 `requirements.md`）。Phase 2 仅产出 `tasks.md` + `spec_xxx.md`（除非需要架构决策，否则跳过 `design.md` 和 `design-preview/`）。

**项目中途进入：**
如果用户已有规范文件或现有代码库，请先读取它们。根据预期格式校验现有产物，然后确认从哪个阶段开始。

## 文件组织

两层结构：**trunk**（当前系统的事实真相）+ **changes**（增量工作）。

```
specs/
├── index.md                    ← navigation hub: all features & recent changes
├── requirements.md             ← project-level requirements (grows incrementally)
├── design.md                   ← system-level architecture (grows incrementally)
├── design-preview/
├── tasks.md                    ← active tasks only
├── status.md
├── spec_<feature_name>.md      ← feature specs (current truth, one per feature)
└── changes/                    ← all incremental work
    ├── FEAT-NNN-name/          ← new feature (full spec lifecycle)
    │   ├── spec.md
    │   ├── design.md
    │   ├── tasks.md
    │   └── delta.md            ← merge instructions for trunk
    ├── CHG-NNN-name/           ← change/enhancement (delta only)
    │   ├── spec.md             ← ADDED / MODIFIED / REMOVED sections
    │   ├── tasks.md
    │   └── delta.md
    └── archive/                ← completed & merged changes
```

**首次项目：** 仅从 trunk 开始（不需要 `changes/`）。当第一个 v1 之后的功能或修改开始时，才引入 changes 层。

完整的生命周期管理细节，参见 [Spec Lifecycle Management](references/spec-lifecycle.md)。

## Phase 0（可选）：代码库扫描

对于现有代码库，在 Phase 1 之前运行：读取依赖文件以检测技术栈、列出目录树、识别现有的接口/模型/约定，并总结发现。

**输出：** 将结果写入 `specs/status.md` 的 `## Codebase Context` 部分（技术栈、关键约定、现有接口、目录结构摘要）。这会跨会话持久化扫描结果。Phase 1 引用它进行需求范围界定；Phase 2a 引用它做架构决策。

## Phase 1：澄清与界定范围

**目标：** 将非正式需求转化为一份已确认的、结构化的 `requirements.md`。

**约束：** 不要编写任何代码。只提出问题并产出文档。

1. **交互式澄清** —— 向用户询问原始需求。总结目标（3–5 条要点），列出含可选项的歧义点，建议尚未考虑的约束。迭代直至确认。
2. **结构化需求** —— 产出 `specs/requirements.md`（参见 [模板](references/templates.md#requirementsmd-template)）：背景与目标、用户角色与用例、功能需求（FR-001...）、非功能需求、范围外事项。如果运行了 Phase 0，则用 `status.md` § Codebase Context 中与需求相关的上下文填充 "Existing Architecture" 部分。

### → Gate 1：需求评审

依照 [Expert Review Protocol — Gate 1](references/expert-review-protocol.md#gate-1-requirements-review-after-phase-1)。**退出条件：** 用户批准（或自动批准）。

## Phase 2：规范

**目标：** 产出可直接驱动代码生成的规范文档。

### 2a：技术设计 → `specs/design.md`

基于 `requirements.md`，产出 `specs/design.md`（参见 [模板](references/templates.md#designmd-template)）：
1. 架构概览（技术栈、分层、服务）
2. 核心模块拆分，包含职责和依赖方向
3. 关键数据模型、接口与交互流程
4. 横切关注点（错误处理、认证、可观测性、部署）—— Small 轨道跳过
5. NFR 满足矩阵 + 关键架构决策（ADR 格式）—— Small/Medium 轨道跳过

对于现有代码库：用 `status.md` § Codebase Context 中与架构相关的上下文填充 "Existing Architecture" 部分（新增 vs. 修改）。

### 2b：设计预览 → `specs/design-preview/`

自包含的 HTML 原型，用于可视化架构、模块布局、UI 界面或 API 流程以及数据模型。

**约束：**
- 每个页面/界面一个单独的 HTML 文件（内联 CSS + JS，无外部依赖）—— 必须能在任何浏览器中直接打开，无需构建步骤。
- 目标：验证信息架构和用户流程，而非像素级精确的设计。低保真度可接受。
- 限制为 ≤ 5 个关键界面/页面。优先呈现主要用户工作流。
- 对于非 UI 项目：仅做架构图预览（模块关系 + 数据流，作为单个 HTML 页面）。

**UI 项目：** 所有生成的 UI 都必须遵循 [UI Design Guidelines](references/ui-design-guidelines.md)，以避免 AI 模板化的视觉风格。

### → Gate 2：设计评审（2a + 2b 合并）

依照 [Expert Review Protocol — Gate 2](references/expert-review-protocol.md#gate-2-design-review-after-phase-2a--2b-combined)。**退出条件：** 用户批准（或自动批准）。

### 2c：任务拆分 → `specs/tasks.md`

任务表（参见 [模板](references/templates.md#tasksmd-template)）。目标粒度：每个任务 30–90 分钟。

### 2d：功能规范 → `specs/spec_<feature>.md`

按功能（参见 [模板](references/templates.md#spec_xxxmd-template)）：功能描述与用例、接口定义、数据模型、业务规则与边界情况、测试点（每个功能 ≥ 5 个，复杂的：10–20 个；类别：正常 / 错误 / 边界 / 组合）。

### → Gate 3：实现计划评审（2c + 2d 合并）

依照 [Expert Review Protocol — Gate 3](references/expert-review-protocol.md#gate-3-implementation-plan-review-after-phase-2c--2d-combined)。**退出条件：** 用户批准（或自动批准）。

### 规范质量检查清单

离开 Phase 2 之前：每个接口都有明确的 I/O 类型；每条业务规则至少有 1 个测试点；规范描述的是**做什么**而非**怎么做**；每份规范对代码生成而言都是自包含的；边界情况是显式的，而非隐含的。

## Phase 3：生成

**目标：** 严格基于规范产出实现代码 + 测试。

**规范遵循 —— 分层规则：**

| Tier | Scope | Rule |
|------|-------|------|
| **Strict** | Interfaces, data models, business rules | Follow spec exactly. Do not change signatures, field names, or behavior. |
| **Flexible** | Internal implementation (function names, code organization, logging, error messages) | AI decides, but must note deviations in Human-review points. |
| **SPEC-GAP** | Scenarios the spec doesn't cover (discovered during coding) | Implement a reasonable solution, tag it `[SPEC-GAP]`, and continue. Collect all gaps for batch review in Phase 4. |

绝不可悄悄偏离 Strict 层的事项。如果某个 Strict 项有误或不完整，请标记并询问用户 —— 但不要因每个微小缺口而阻塞。

### 执行策略

1. **顺序：** 按依赖图（拓扑顺序）对任务排序。基础设施/搭建类任务优先。
2. **并行：** 互不依赖的任务可并行执行（例如通过子代理）。共享同一模块的任务应顺序执行，以避免合并冲突。
3. **提交节奏：** 每个任务一次提交，并以任务 ID 标记：`feat(TASK-001): ...`
4. **失败处理：** 如果某任务在 2 次尝试后仍无法正确生成或测试，则在 `tasks.md` 中标记为 `Blocked`，记录原因，并继续执行无依赖的任务。在解除阻塞的任务完成后再回到被阻塞的任务。
5. **进度跟踪：** 随每个任务的推进更新 `tasks.md` 的 Status 列（`Pending` → `In Progress` → `Done` / `Blocked`）。

### 步骤

1. 扫描项目结构和技术栈（或使用 Phase 0 结果）。
2. 对 `tasks.md` 中的每个任务（按上述执行策略），以其关联的 `spec_xxx.md` 作为输入。
3. 每个任务的输出：
   - 文件列表（创建 vs. 修改，含路径）
   - 实现代码
   - 由规范测试点派生的测试（TP-001 → 测试函数）
   - 人工评审点 —— Flexible 层偏差 + 所有 `[SPEC-GAP]` 事项
4. 在模块/类级别添加规范可追溯性注释：`// SPEC: spec_auth.md | TASK-002` —— 实现从代码到规范的反向查找。

对于现有代码库：清晰区分“新文件”与“修改现有文件”，并为修改展示 diff。

### → Gate 4：代码评审

依照 [Expert Review Protocol — Gate 4](references/expert-review-protocol.md#gate-4-code-review-after-phase-3)。**退出条件：** 用户批准（或自动批准）。进入 Phase 4。

## Phase 4：验证

**目标：** 通过执行确认生成的代码满足规范（静态合规性已由 Gate 4 覆盖）。

### 4a：动态验证

按顺序运行以下检查。任何一步失败则停止并修复。

1. **构建** —— 项目编译 / 打包无错误。
2. **Lint 与类型检查** —— 运行 linter 和类型检查器（如有）。要求零错误；警告可接受。
3. **单元测试** —— 执行测试套件（`pytest`、`npm test`、`go test` 等）。将每个 TP-ID 映射为通过/失败。
4. **集成测试** —— 如果 `tasks.md` 中定义了集成 / E2E 测试，则运行。
5. **覆盖率检查** —— 报告测试覆盖率。标记没有对应测试执行的规范测试点。
6. **NFR 验证** —— 如果 `requirements.md` 定义了可度量的 NFR（响应时间、吞吐量），运行基准测试并比较。即便不阻塞也要记录结果。
7. **手动测试清单** —— 对于 `tasks.md` 中标记为 `AI-Auto: No` 的任务，生成包含步骤和预期结果的手动测试清单，供用户执行。

### 4b：SPEC-GAP 处置

对 Phase 3 的每个 `[SPEC-GAP]`：**接受**（更新规范）/ **拒绝**（修复代码）/ **推迟**（加入待办）。

### 4c：实现映射更新

所有测试通过后，用实际的代码文件路径和函数/类名更新每个 `spec_xxx.md` 中的 `## Implementation Map` 部分。这能实现从规范到代码的反向查找。

### 输出与转换

- **Passed** —— 满足规范的事项；**Failed** —— 偏离的事项（建议：修复规范或修复代码）
- 全部通过 → Phase 5 或下一个任务。失败 → 在 Phase 2 或 3 修复 → 重新验证。

**退出条件：** 所有事项通过，或用户确认接受剩余的缺口。

**工作流完成（初始构建）：** 如果这是初始构建且不再计划进一步变更，更新 `status.md`：标记所有阶段为完成，移除 Initial Build Progress 表，并向用户呈现总结（已构建的功能、测试通过率、已推迟事项数量）。

## Phase 5：演进 —— 新功能与变更

**目标：** 在保持所有规范同步的前提下，新增能力或修改现有能力。

**关键规则：** 始终在更新代码之前更新规范。每个变更都要经过 `specs/changes/`。

### 第 1 步：对工作分类

| Type | Criteria | Action |
|------|----------|--------|
| **New Feature** | Independent business value, new interfaces/models | Create `specs/changes/FEAT-NNN-name/`, run full Phase 1–4 within it |
| **Change / Enhancement** | Modifies existing feature behavior | Create `specs/changes/CHG-NNN-name/`, write delta spec, run Phase 2d–4 |
| **Trivial Fix** | Single spec file, single section, no interface/model change | Update trunk spec directly with changelog entry, skip change dir |

### 第 2 步：重叠检查

在创建变更目录之前，针对 `specs/index.md` 中列出的所有 In-Progress 变更运行 [Overlap Check](references/spec-lifecycle.md#overlap-check)。如果发现重叠的 Target Specs，请警告用户并在继续之前商定解决策略。

### 第 3 步：在变更目录内工作

对于 Features：在 `specs/changes/FEAT-NNN/` 内运行完整工作流（Phase 1–4）。
对于 Changes：编写 delta 格式的 `spec.md`（ADDED / MODIFIED / REMOVED），然后运行 Phase 2d–4。
对于新增/移除界面、修改导航结构或改变主要交互模式（例如 forms → tables）的 Changes：还需运行 Phase 2b 以更新 `design-preview/`。

**路径规则：** 所有 Phase 1–4 的输出都进入变更目录，而非 trunk。例如，Phase 2a 产出 `specs/changes/FEAT-NNN/design.md`，而非 `specs/design.md`。trunk 仅在第 4 步（合并到 Trunk）期间更新。

**嵌套规则：** 变更始终是扁平的 —— 绝不在另一个变更目录内创建变更。如果 FEAT-NNN 的实现揭示需要一个额外功能，请在顶层创建同级的 `FEAT-NNN+1`（`specs/changes/FEAT-NNN+1-name/`），并在两个 `tasks.md` 文件中添加依赖说明。

应用与主工作流相同的评审门，范围限定于该变更：
- 接口/架构变更 → Gate 2 | 业务规则变更 → Gate 3 | 仅实现 → Gate 4

### 第 4 步：跨功能影响分析

在生成代码之前，分析对所有 trunk 规范的影响：
- **直接：** 被此变更显式修改的规范。
- **间接：** 依赖被修改接口或数据模型的规范。
- **测试：** 其他规范中可能需要更新的测试点。

将影响分析呈现给用户以确认。

### 第 5 步：合并到 Trunk

代码验证通过后（Phase 4 通过）：
1. **（仅 Features）** 将 `changes/FEAT-NNN/spec.md` 复制到 `specs/spec_<feature>.md`。
2. 生成 `delta.md` —— 列出每个需更新的 trunk 文件/部分的合并指令。
3. 将 delta 应用到 trunk 规范（`specs/*.md`）：插入 ADDED 内容，替换 MODIFIED 部分，移除 REMOVED 项。
4. 为每个被修改的 trunk 文件添加变更日志条目。
5. 用变更引用更新 `specs/index.md`。
6. 原子化地提交所有 trunk 更新：`spec: merge FEAT/CHG-NNN to trunk`。
7. 将变更目录移至 `specs/changes/archive/`。

完整的生命周期细节、合并规则和扩展指导，参见 [Spec Lifecycle Management](references/spec-lifecycle.md)。

## 跨阶段准则

- **不跳过阶段：** 在没有确认规范的情况下不要生成代码。推进阶段前先征得用户确认。
- **规范-代码可追溯性：** 每处代码变更都可追溯到一个规范项（TASK-ID + TP-ID）；每个规范项都有对应的代码和测试。
- **状态跟踪：** 维护 `specs/status.md`（参见 [模板](references/templates-lifecycle.md#statusmd-template)）。在每个阶段结束时更新当前阶段、门评审结果和已推迟事项数量。会话开始时，先读取 `specs/status.md` 以恢复上下文。
- **上下文管理：** 每个规范文件保持在约 300 行以内。在 Phase 3 中，仅喂入相关的 `spec_xxx.md` + 相关的 `design.md` 部分 —— 不要一次性喂入所有规范文件。
- **专家评审：** 所有评审门都遵循 [Expert Review Protocol](references/expert-review-protocol.md)。要点：无 Critical/Major 问题时自动批准；每个门最多 3 轮；跨轮次跟踪先前的问题；已推迟事项记录在规范文件中。用户可在 `specs/status.md` 中设置评审偏好。
- **UI 去 AI 化审美：** 所有面向用户的 UI 都必须遵循 [UI Design Guidelines](references/ui-design-guidelines.md)，以避免 AI 模板化的审美。Gate 2 和 Gate 4 的评审者会对照去 AI 化检查清单审查 UI。

## 错误恢复

| Scenario | Recovery Action |
|----------|----------------|
| **Phase 3: Task fails after 2 attempts** | Mark task `Blocked` in `tasks.md`, log root cause, continue with non-dependent tasks. After all other tasks complete, revisit blocked tasks — may require spec revision (back to Phase 2d). |
| **Phase 4: Tests fail** | Categorize: spec bug (fix spec then re-generate) vs. code bug (fix code, re-run tests). Do not loop more than 3 fix-verify cycles per task — escalate to user. |
| **Phase 4: Test environment unavailable** | Generate manual test checklist, document expected setup, and mark verification as `Pending-Env` in `status.md`. Proceed with remaining phases that don't require the environment. |
| **SPEC-GAP: Cannot decide autonomously** | Tag as `[SPEC-GAP-BLOCKED]`, implement a safe no-op or error response as placeholder, and batch all blocked gaps for user decision before Phase 4 verification. |
| **Phase 5: Delta merge conflict** | Follow conflict handling in [spec-lifecycle.md](references/spec-lifecycle.md#conflict-handling). Never force-overwrite trunk — always present both versions to the user. |
| **Cross-session context loss** | Read `specs/status.md` + last completed artifacts (see Session Start). If status.md is missing or stale, scan `specs/` directory structure and `tasks.md` status to reconstruct state. |
| **Phase 1: Requirements deadlock** | If the user cannot decide after 3 clarification rounds, present a default recommendation with rationale. Ask for explicit approval or override. Do not loop indefinitely. |
| **Phase 2: Design deadlock** | If two design options are equally viable, document both in ADR format (pros/cons/consequences), provide a recommended option, and ask the user to decide. Limit to 2 discussion rounds, then adopt the recommendation if no response. |

## 模板

规范文件模板，参见 [templates.md](references/templates.md)（核心）和 [templates-lifecycle.md](references/templates-lifecycle.md)（生命周期与评审）。
