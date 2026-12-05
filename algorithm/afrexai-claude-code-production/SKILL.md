---
name: afrexai-claude-code-production
version: "1.0.0"
description: 完整的 Claude Code 生产力系统 — 项目设置、提示模式、子代理编排、上下文管理、调试、重构、TDD 以及交付速度提高 10 倍。需要零脚本。
description_en: "Complete Claude Code Productivity System - Project Settings, prompt mode, subagent orchestration, context management, debugging, refactoring, TDD, and 10x faster delivery. Zero scripting required."
description_ar: "نظام إنتاجية Claude Code الكامل - إعداد المشروع، وأنماط المطالبات، وتنسيق الوكلاء الفرعيين، وإدارة السياق، وتصحيح الأخطاء، وإعادة الهيكلة، وTDD، وتسليم أسرع 10x. لا يتطلب أي برمجة نصية."
description_ms: "Sistem produktiviti Claude Code lengkap — Tetapan projek, mod gesaan, orkestrasi subagen, pengurusan konteks, penyahpepijatan, pemfaktoran semula, TDD dan penghantaran 10 kali lebih pantas. Sifar skrip diperlukan."
description_vi: "Hệ thống năng suất Claude Code hoàn chỉnh — Cài đặt dự án, mẫu gợi ý, điều phối tác nhân con, quản lý ngữ cảnh, gỡ lỗi, tái cấu trúc, TDD và tăng tốc độ giao hàng gấp 10 lần. Không cần script."
author: "AfrexAI"
license: "MIT"
metadata: {"openclaw":{"emoji":"⚡"}}
---

# Claude Code Production Engineering

The complete methodology for shipping production code with Claude Code at 10X speed. Not installation scripts — actual patterns, workflows, and techniques that compound your output.

---

## Quick Health Check (run mentally before every session)

| Signal | Healthy | Fix |
|--------|---------|-----|
| CLAUDE.md exists at project root | ✅ | Create one (see §1) |
| .claueignore configured | ✅ | Add noise directories |
| Session context under 60% | ✅ | `/compact` or start fresh |
| Clear task scope before prompting | ✅ | Write task brief first |
| Tests exist for target code | ✅ | Write tests first (§7) |
| Git clean before big changes | ✅ | Commit or stash |
| Sub-agents for parallel work | ✅ | Use `/new` or Task tool |
| Verifying output, not trusting blindly | ✅ | Always review diffs |

Score: /8. Below 6 = slow, buggy sessions. Fix before coding.

---

## 1. Project Setup — CLAUDE.md Architecture

CLAUDE.md is your project's brain. Claude reads it at session start. A good one saves thousands of tokens per session.

### Template

```markdown
# Project: [name]

## Tech Stack
- Language: TypeScript (strict mode)
- Framework: Next.js 15 App Router
- Database: PostgreSQL via Drizzle ORM
- Testing: Vitest + Playwright
- Styling: Tailwind CSS v4

## Architecture Rules
- Max 50 lines per function, 300 lines per file
- One responsibility per file
- All exports typed — no `any`
- Errors as values (Result type), not thrown exceptions
- Database: migrations via `drizzle-kit generate` then `drizzle-kit push`

## File Structure
src/
  app/         → Next.js routes (thin — call services)
  lib/         → Business logic (pure functions)
  db/          → Schema, migrations, queries
  components/  → UI (server components default, 'use client' only when needed)
  types/       → Shared type definitions

## Commands
- `pnpm dev` — start dev server
- `pnpm test` — run vitest
- `pnpm test:e2e` — run playwright
- `pnpm lint` — eslint + tsc --noEmit
- `pnpm db:generate` — generate migration
- `pnpm db:push` — apply migration

## Conventions
- Imports: absolute from `@/` (mapped to `src/`)
- Naming: camelCase functions, PascalCase components/types, SCREAMING_SNAKE constants
- Commits: conventional commits (feat:, fix:, refactor:, test:, docs:)
- PRs: always create branch, never commit to main directly
```

### CLAUDE.md Rules

1. **Be specific** — "TypeScript strict" not "use types." Stack versions, not just names.
2. **Include commands** — Claude needs to know how to run things. Exact commands, not descriptions.
3. **Architecture decisions** — document WHY, not just what. "Errors as values because we use Result type" tells Claude the pattern.
4. **Keep it under 200 lines** — CLAUDE.md is read every session. Bloat wastes tokens.
5. **Update when patterns change** — stale CLAUDE.md causes Claude to fight your codebase.
6. **Nested CLAUDE.md** — subdirectories can have their own. Claude merges them. Use for monorepo packages.

### .claueignore

```
node_modules/
.next/
dist/
coverage/
*.lock
.git/
*.min.js
*.map
public/assets/
```

Rule: if Claude doesn't need to read it, ignore it. Large lock files and build artifacts waste context.

---

## 2. Prompting Patterns — The 5 That Matter

### Pattern 1: Task Brief (use for any non-trivial work)

```
Task: Add user authentication with magic links
Context: Using Resend for email, no password system exists yet
Constraints:
- Server actions only (no API routes)
- Session via httpOnly cookies
- Token expires in 15 minutes
Acceptance: User enters email → receives link → clicks → logged in → cookie set
Start with: the database schema for sessions and tokens
```

Why it works: scope + constraints + acceptance criteria + starting point. Claude doesn't wander.

### Pattern 2: Show, Don't Tell

Bad: "Make the API more robust"
Good: "Add input validation to POST /api/users — validate email format, name 1-100 chars, reject extra fields. Return 422 with field-level errors matching this shape: `{ errors: { field: string, message: string }[] }`"

Rule: if you can't describe the exact output shape, you don't know what you want yet. Think first.

### Pattern 3: Incremental Refinement

```
Step 1: "Create the database schema for a todo app with projects and tasks"
[review output]
Step 2: "Now add the CRUD service layer for tasks — pure functions, no framework imports"
[review output]
Step 3: "Now the API routes that call those services — input validation with zod"
```

Why: Claude produces better code in focused steps than in one massive prompt. Each step builds verified context.

### Pattern 4: Fix With Evidence

Bad: "It's broken"
Good: "Running `pnpm test` gives this error:
```
TypeError: Cannot read properties of undefined (reading 'id')
  at getUserById (src/lib/users.ts:23:15)
```
The function expects a User object but receives undefined when the database query returns no rows. Add a null check and return a Result type."

Rule: paste the actual error. Claude is excellent at fixing bugs when it can see the stack trace.

### Pattern 5: Architecture Discussion

```
I'm deciding between these approaches for real-time updates:
A) Server-Sent Events from Next.js API routes
B) WebSocket via separate service
C) Polling every 5 seconds

Context: 500 concurrent users, updates every 30 seconds on average, deployed on Vercel.

What are the tradeoffs? Recommend one with reasoning.
```

Use this for decisions, not implementation. Get the answer, THEN switch to Task Brief for building.

---

## 3. Context Management — The #1 Productivity Lever

### Context Is Milk — It Spoils

| Context % | Action |
|-----------|--------|
| 0-30% | Fresh. Do complex work here. |
| 30-60% | Good. Continue current task. |
| 60-80% | Getting stale. Finish current unit, then compact. |
| 80%+ | Dangerous. `/compact` immediately or start new session. |

### When to Start Fresh (`/new`)

- Switching to unrelated task
- Context above 70%
- Claude starts repeating itself or making mistakes it didn't make earlier
- After shipping a feature (clean slate for next one)

### When to Compact (`/compact`)

- Mid-task but context bloating from exploration
- After a debugging session (lots of error output consumed context)
- Before a complex implementation step

### Context-Efficient Habits

1. **Don't paste entire files** — reference by path. Claude can read them.
2. **Don't re-explain** — if it's in CLAUDE.md, don't repeat it in prompts.
3. **Use specific file paths** — "Look at `src/lib/auth.ts` line 45" not "look at the auth code."
4. **Close tangents** — if Claude goes down a rabbit hole, redirect immediately. Don't let bad output consume context.
5. **One concern per message** — "Fix the auth bug AND refactor the database layer AND add tests" = context explosion. Sequential > parallel in a single session.

---

## 4. Sub-Agent Orchestration — Parallel Productivity

### When to Use Sub-Agents

| Scenario | Pattern |
|----------|---------|
| Independent features | Spawn sub-agent per feature |
| Tests + implementation | One agent writes tests, main writes code |
| Research + build | Sub-agent researches API docs, main builds |
| Refactor + maintain | Sub-agent refactors module A, main works on B |
| Code review | Sub-agent reviews your PR with fresh eyes |

### Task Tool Pattern (Claude Code native)

```
Use the Task tool to:
1. Research the Stripe API for subscription billing
2. Return: webhook event types we need, API calls for create/update/cancel, error codes to handle
```

Task tool spawns a sub-agent with its own context. Results come back summarized. Perfect for research that would bloat your main context.

### Handoff Documents

When a sub-agent finishes complex work, have it write a HANDOFF.md:

```markdown
## What Was Done
- Implemented Stripe webhook handler at src/app/api/webhooks/stripe/route.ts
- Added 4 event handlers: checkout.session.completed, invoice.paid, invoice.payment_failed, customer.subscription.deleted

## Key Decisions
- Used Stripe SDK v14 (not raw HTTP) for type safety
- Webhook signature verification via stripe.webhooks.constructEvent()
- Idempotency: check processed_events table before handling

## What's Next
- Wire up subscription status updates to user table
- Add retry logic for failed database writes
- E2E test with Stripe CLI: `stripe trigger checkout.session.completed`

## Gotchas
- Must use raw body (not parsed JSON) for signature verification
- Next.js App Router: export const runtime = 'nodejs' (not edge)
```

---

## 5. Debugging Workflow — Systematic, Not Random

### The DEBUG Protocol

**D**escribe the symptom (what you see vs. what you expect)
**E**rror output (paste full stack trace, not summary)
**B**isect (when did it last work? what changed?)
**U**nit isolate (can you reproduce in a test?)
**G**enerate hypothesis (ask Claude for 3 possible causes, ranked)

### Effective Bug Prompts

```
Bug: Users see stale data after updating their profile.

Expected: After PUT /api/profile, the profile page shows updated data.
Actual: Old data persists until hard refresh (Cmd+Shift+R).

Stack:
- Next.js 15 App Router
- Server component fetches user data
- Client component with form calls server action
- Server action calls db.update()

Hypothesis: Next.js is caching the server component fetch. Need to revalidate.

Can you confirm and show me the fix?
```

### When Claude Gets Stuck

1. **Add constraints** — "The fix must not change the API contract" narrows the search space.
2. **Share what you've tried** — "I already tried revalidatePath('/profile') and it didn't work because..."
3. **Ask for alternatives** — "Give me 3 different approaches to solve this, with tradeoffs."
4. **Fresh session** — sometimes the context is poisoned. Start clean with just the bug description.

---

## 6. Refactoring Patterns — Safe Large-Scale Changes

### The Refactoring Safety Net

Before any refactoring session:

```
Before we start refactoring:
1. Run the test suite and confirm it passes: `pnpm test`
2. Commit current state: `git add -A && git commit -m "chore: pre-refactor checkpoint"`
3. Create a branch: `git checkout -b refactor/[description]`
```

### Safe Refactoring Prompts

**Extract function:**
```
Extract the email validation logic from src/lib/users.ts (lines 34-67) into a separate
function `validateEmail` in src/lib/validation.ts. Update all imports. Run tests after.
```

**Rename across codebase:**
```
Rename the `getUserData` function to `fetchUserProfile` across the entire codebase.
This includes: function definition, all call sites, all imports, all test references.
Run `pnpm test` and `pnpm lint` after to verify nothing broke.
```

**Split large file:**
```
src/lib/api.ts is 800 lines. Split it into:
- src/lib/api/users.ts (user-related functions)
- src/lib/api/projects.ts (project-related functions)
- src/lib/api/shared.ts (shared types and helpers)
- src/lib/api/index.ts (re-exports for backward compatibility)

Preserve all existing exports from the index file so no external imports break.
Run tests after each file move.
```

### Multi-File Refactoring Rules

1. **One type of change at a time** — don't rename AND restructure AND optimize simultaneously.
2. **Run tests after each step** — catch breaks early, not after 20 files changed.
3. **Preserve exports** — use index.ts re-exports so consumers don't break.
4. **Commit incrementally** — one commit per logical change, not one giant commit.

---

## 7. Test-Driven Development With Claude Code

### The TDD Loop

```
Step 1: "Write a failing test for: creating a user with valid email stores them in the database"
Step 2: [verify test fails for the right reason]
Step 3: "Now write the minimum code to make this test pass"
Step 4: [verify test passes]
Step 5: "Refactor the implementation — the test must still pass"
```

### Why TDD Works Especially Well With Claude

- **Tests are acceptance criteria** — Claude knows exactly what "done" means.
- **Immediate verification** — no ambiguity about whether the code works.
- **Prevents gold-plating** — "minimum code to pass" stops Claude from over-engineering.
- **Regression safety** — future changes can't silently break working features.

### Test-First Prompts

```
Write tests for a `calculateShipping` function that:
- Free shipping for orders over $100
- $5.99 flat rate for orders $50-$100
- $9.99 flat rate for orders under $50
- International orders: add $15 surcharge
- Express: 2x the base rate
- Edge cases: $0 order, negative amount (throw), exactly $50, exactly $100

Use vitest. Don't implement the function yet — just the tests.
```

Then: "Now implement `calculateShipping` to pass all tests."

---

## 8. Git Workflow With Claude Code

### Pre-Work Checklist

```bash
git status          # Clean working tree?
git pull            # Up to date?
git checkout -b feat/[description]   # New branch
```

### Commit Strategy

| Scope | Commit Pattern |
|-------|---------------|
| Single function added | `feat: add calculateShipping function` |
| Bug fixed | `fix: handle null user in profile fetch` |
| Tests added | `test: add shipping calculation edge cases` |
| Refactor (no behavior change) | `refactor: extract validation into shared module` |
| Multiple related changes | Commit each logical unit separately |
| Large feature | Multiple commits on feature branch, squash on merge |

### Claude Code Git Prompts

```
# After completing work:
"Commit the changes with an appropriate conventional commit message. 
Group related files into logical commits if there are multiple concerns."

# For PR creation:
"Create a PR description for these changes. Include:
- What changed and why
- How to test it
- Any migration steps needed
- Screenshots if UI changed"
```

---

## 9. Code Review Mode — Claude as Reviewer

### Review Prompt Template

```
Review this code for:
1. Correctness — does it do what it claims?
2. Security — any injection, auth bypass, data leak risks?
3. Performance — N+1 queries, unnecessary re-renders, missing indexes?
4. Maintainability — clear naming, reasonable complexity, documented edge cases?
5. Testing — are the tests sufficient? Any missing cases?

Be specific. For each issue, cite the file:line and suggest a fix.
Skip style nits unless they affect readability.
```

### Self-Review Before PR

```
I'm about to open a PR. Review all changed files (`git diff main`) for:
- Any hardcoded secrets or credentials
- TODO/FIXME/HACK comments that should be resolved
- Console.logs that should be removed
- Missing error handling
- Type assertions (as any) that should be proper types
- Missing tests for new public functions
```

---

## 10. Production Shipping Checklist

Before deploying any Claude-generated code:

### P0 — Must Do

- [ ] All tests pass (`pnpm test && pnpm test:e2e`)
- [ ] Linting clean (`pnpm lint`)
- [ ] Type checking clean (`tsc --noEmit`)
- [ ] No hardcoded secrets in code (grep for API keys, tokens, passwords)
- [ ] Error handling exists for all external calls (DB, API, file I/O)
- [ ] Input validation on all user-facing endpoints
- [ ] Database migrations reviewed (no data loss, backward compatible)

### P1 — Should Do

- [ ] Performance: no N+1 queries, no unbounded lists, pagination exists
- [ ] Logging: structured logs at appropriate levels (not console.log)
- [ ] Auth: all new endpoints have proper authorization checks
- [ ] Rate limiting on public endpoints
- [ ] Rollback plan documented (how to revert if broken)

### P2 — Nice to Have

- [ ] Load test with expected traffic
- [ ] Monitoring alerts for new endpoints
- [ ] Documentation updated (API docs, README, CHANGELOG)
- [ ] Accessibility checked (if UI changes)

---

## 11. Anti-Patterns — What Kills Productivity

| Anti-Pattern | Why It's Bad | Fix |
|-------------|-------------|-----|
| "Build me a full app" in one prompt | Context explosion, mediocre everything | Break into 5-10 focused tasks |
| Accepting code without reading it | Bugs compound, technical debt grows | Review every diff. Question anything unclear. |
| Re-prompting the same thing hoping for different results | Wastes tokens and context | Change your prompt. Add constraints. Try a different approach. |
| Ignoring test failures | "It mostly works" → production incidents | Fix tests immediately. Green before moving on. |
| Never using `/compact` | Context degrades, Claude gets confused | Compact every 30-45 minutes of active work |
| Pasting entire codebases | Context full of noise | Reference files by path. Let Claude read what it needs. |
| Using Claude for tasks you should think through | Outsourcing architecture decisions to AI | Discuss with Claude, but YOU decide. |
| Not committing between tasks | Can't revert, can't bisect | Commit after every working state |
| Prompting in vague language | "Make it better" → random changes | Specific inputs, specific outputs, specific constraints |
| Fighting Claude's suggestions | If Claude keeps suggesting something different, maybe it's right | Consider the suggestion. Explain why your way is better if you disagree. |

---

## 12. Speed Multipliers — Advanced Techniques

### Slash Commands Reference

| Command | When to Use |
|---------|------------|
| `/new` | New task, fresh context |
| `/compact` | Context getting heavy, mid-task |
| `/clear` | Nuclear option — wipe everything |
| `/cost` | Check token spend this session |
| `/model` | Switch models (Sonnet for speed, Opus for complexity) |
| `/vim` | Enter vim mode for file editing |

### Model Selection Strategy

| Task Type | Best Model | Why |
|-----------|-----------|-----|
| Simple bug fix | Sonnet | Fast, cheap, sufficient |
| New feature implementation | Sonnet | Good balance of speed + quality |
| Complex architecture | Opus | Deeper reasoning, better tradeoff analysis |
| Code review | Opus | Catches subtle issues |
| Refactoring | Sonnet | Mechanical changes, speed matters |
| Debugging race conditions | Opus | Needs to reason about state |

### Keyboard Shortcuts

- `Esc` → interrupt Claude (stop generation if going wrong direction)
- `Up arrow` → edit last prompt (fix typo without re-typing)
- `Tab` → accept file edit suggestion

### Session Stacking

For maximum throughput on a large feature:
1. Terminal 1: main implementation (Claude Code)
2. Terminal 2: tests for what Terminal 1 builds (Claude Code with `/new`)
3. Terminal 3: manual testing / running the app

---

## 13. Workflow Templates

### New Feature Workflow

```
1. "Create branch feat/[name]"
2. "Write failing tests for [feature spec]"
3. "Implement minimum code to pass tests"
4. "Refactor — tests must stay green"
5. "Run full test suite + lint + typecheck"
6. "Commit with conventional commit message"
7. "Self-review: check diff for security, performance, missing edge cases"
8. "Create PR with description"
```

### Bug Fix Workflow

```
1. "Create branch fix/[description]"
2. "Write a test that reproduces this bug: [paste error]"
3. "Fix the bug — test must pass"
4. "Run full test suite to check for regressions"
5. "Commit: fix: [description of what was wrong]"
```

### Refactoring Workflow

```
1. "Create branch refactor/[description]"
2. "Run tests — confirm all green"
3. "Commit pre-refactor state"
4. "[Specific refactoring instruction]"
5. "Run tests — must still be green"
6. "Commit this step"
7. [Repeat 4-6 for each refactoring step]
```

### Spike / Research Workflow

```
1. "Use Task tool to research [topic]. Return: key findings, API surface, gotchas, recommended approach."
2. [Read Task output]
3. "Based on the research, build a minimal proof of concept in /tmp/spike-[name]/"
4. [Evaluate POC]
5. "Spike looks good. Now implement properly in the main codebase."
```

---

## 14. Measuring Your Productivity

Track these weekly:

| Metric | Target | How to Measure |
|--------|--------|----------------|
| Features shipped | 3-5/week | Git commits tagged feat: |
| Bugs introduced | <1/week | Post-deploy incidents |
| Test coverage trend | ↑ or stable | Coverage reports |
| Token cost / feature | Decreasing | `/cost` per session |
| Time to first working code | <30 min | Stopwatch from task start |
| Context compacts per session | 1-2 | Count your `/compact` usage |

---

## Natural Language Commands

| Say This | Does This |
|----------|----------|
| "Set up my project for Claude Code" | Creates CLAUDE.md + .claueignore from your stack |
| "Review this code" | Runs 5-dimension review on changed files |
| "Help me debug [error]" | Walks through DEBUG protocol |
| "Refactor [file/module]" | Safe refactoring with test verification |
| "Write tests for [function]" | TDD-style test generation |
| "Ship this feature" | Runs production checklist |
| "Start a new task" | Clean context + branch setup |
| "How's my productivity?" | Reviews git log and suggests improvements |
| "Optimize my CLAUDE.md" | Reviews and improves your project config |
| "What model should I use for [task]?" | Model selection recommendation |
| "Help me with my PR" | PR description + self-review |
| "Estimate this task" | Breaks down into steps with time estimates |

---

*Built by [AfrexAI](https://afrexai-cto.github.io/context-packs/) — AI-native business tools that ship.*

---

## 中文说明

# Claude Code 生产工程

使用 Claude Code 以 10 倍速度交付生产代码的完整方法论。不是安装脚本——而是真正能让你产出复利增长的模式、工作流和技巧。

---

## 快速健康检查（每次会话前在心里过一遍）

| 信号 | 健康 | 修复 |
|--------|---------|-----|
| 项目根目录存在 CLAUDE.md | ✅ | 创建一个（见 §1） |
| 已配置 .claueignore | ✅ | 添加噪音目录 |
| 会话上下文低于 60% | ✅ | `/compact` 或重新开始 |
| 提示前任务范围清晰 | ✅ | 先写任务简报 |
| 目标代码有测试 | ✅ | 先写测试（§7） |
| 重大改动前 Git 干净 | ✅ | 提交或暂存 |
| 用子代理做并行工作 | ✅ | 使用 `/new` 或 Task 工具 |
| 验证输出而非盲目信任 | ✅ | 始终审查差异 |

得分：/8。低于 6 = 缓慢、有 bug 的会话。编码前先修复。

---

## 1. 项目设置 —— CLAUDE.md 架构

CLAUDE.md 是项目的大脑。Claude 在会话开始时会读取它。一份好的 CLAUDE.md 每次会话能节省数千 token。

### 模板

```markdown
# Project: [name]

## Tech Stack
- Language: TypeScript (strict mode)
- Framework: Next.js 15 App Router
- Database: PostgreSQL via Drizzle ORM
- Testing: Vitest + Playwright
- Styling: Tailwind CSS v4

## Architecture Rules
- Max 50 lines per function, 300 lines per file
- One responsibility per file
- All exports typed — no `any`
- Errors as values (Result type), not thrown exceptions
- Database: migrations via `drizzle-kit generate` then `drizzle-kit push`

## File Structure
src/
  app/         → Next.js routes (thin — call services)
  lib/         → Business logic (pure functions)
  db/          → Schema, migrations, queries
  components/  → UI (server components default, 'use client' only when needed)
  types/       → Shared type definitions

## Commands
- `pnpm dev` — start dev server
- `pnpm test` — run vitest
- `pnpm test:e2e` — run playwright
- `pnpm lint` — eslint + tsc --noEmit
- `pnpm db:generate` — generate migration
- `pnpm db:push` — apply migration

## Conventions
- Imports: absolute from `@/` (mapped to `src/`)
- Naming: camelCase functions, PascalCase components/types, SCREAMING_SNAKE constants
- Commits: conventional commits (feat:, fix:, refactor:, test:, docs:)
- PRs: always create branch, never commit to main directly
```

### CLAUDE.md 规则

1. **要具体** —— 写 "TypeScript strict" 而非 "use types"。写技术栈版本，而非仅仅名称。
2. **包含命令** —— Claude 需要知道如何运行各项任务。给出确切命令，而非描述。
3. **架构决策** —— 记录为什么，而不仅是做了什么。"Errors as values because we use Result type" 能告诉 Claude 你的模式。
4. **保持在 200 行以内** —— CLAUDE.md 每次会话都会被读取。臃肿会浪费 token。
5. **模式变更时更新** —— 过时的 CLAUDE.md 会导致 Claude 与你的代码库对抗。
6. **嵌套 CLAUDE.md** —— 子目录可以有自己的 CLAUDE.md。Claude 会合并它们。适用于 monorepo 包。

### .claueignore

```
node_modules/
.next/
dist/
coverage/
*.lock
.git/
*.min.js
*.map
public/assets/
```

规则：如果 Claude 不需要读取它，就忽略它。大型 lock 文件和构建产物会浪费上下文。

---

## 2. 提示模式 —— 真正重要的 5 个

### 模式 1：任务简报（用于任何非琐碎的工作）

```
Task: Add user authentication with magic links
Context: Using Resend for email, no password system exists yet
Constraints:
- Server actions only (no API routes)
- Session via httpOnly cookies
- Token expires in 15 minutes
Acceptance: User enters email → receives link → clicks → logged in → cookie set
Start with: the database schema for sessions and tokens
```

为什么有效：范围 + 约束 + 验收标准 + 起点。Claude 不会跑偏。

### 模式 2：展示而非陈述

不好："Make the API more robust"
好："Add input validation to POST /api/users — validate email format, name 1-100 chars, reject extra fields. Return 422 with field-level errors matching this shape: `{ errors: { field: string, message: string }[] }`"

规则：如果你无法描述确切的输出形状，说明你还不知道你想要什么。先思考。

### 模式 3：增量精化

```
Step 1: "Create the database schema for a todo app with projects and tasks"
[review output]
Step 2: "Now add the CRUD service layer for tasks — pure functions, no framework imports"
[review output]
Step 3: "Now the API routes that call those services — input validation with zod"
```

为什么：Claude 在聚焦的步骤中比在一个庞大提示中产出更好的代码。每一步都构建经过验证的上下文。

### 模式 4：用证据修复

不好："It's broken"
好："Running `pnpm test` gives this error:
```
TypeError: Cannot read properties of undefined (reading 'id')
  at getUserById (src/lib/users.ts:23:15)
```
The function expects a User object but receives undefined when the database query returns no rows. Add a null check and return a Result type."

规则：粘贴真实的错误。当 Claude 能看到堆栈跟踪时，它非常擅长修复 bug。

### 模式 5：架构讨论

```
I'm deciding between these approaches for real-time updates:
A) Server-Sent Events from Next.js API routes
B) WebSocket via separate service
C) Polling every 5 seconds

Context: 500 concurrent users, updates every 30 seconds on average, deployed on Vercel.

What are the tradeoffs? Recommend one with reasoning.
```

用它来做决策，而非实现。先拿到答案，然后切换到任务简报来构建。

---

## 3. 上下文管理 —— 第一生产力杠杆

### 上下文如牛奶 —— 它会变质

| 上下文 % | 行动 |
|-----------|--------|
| 0-30% | 新鲜。在这里做复杂工作。 |
| 30-60% | 良好。继续当前任务。 |
| 60-80% | 开始变质。完成当前单元，然后压缩。 |
| 80%+ | 危险。立即 `/compact` 或开始新会话。 |

### 何时重新开始（`/new`）

- 切换到无关任务
- 上下文超过 70%
- Claude 开始重复自己，或犯它之前没犯过的错误
- 交付一个功能之后（为下一个清空白板）

### 何时压缩（`/compact`）

- 任务进行中但上下文因探索而臃肿
- 调试会话之后（大量错误输出消耗了上下文）
- 复杂实现步骤之前

### 上下文高效习惯

1. **不要粘贴整个文件** —— 用路径引用。Claude 能读取它们。
2. **不要重复解释** —— 如果它在 CLAUDE.md 中，不要在提示中重复。
3. **使用具体文件路径** —— "Look at `src/lib/auth.ts` line 45" 而非 "look at the auth code"。
4. **关闭岔路** —— 如果 Claude 钻了牛角尖，立即重定向。不要让糟糕的输出消耗上下文。
5. **每条消息一个关注点** —— "Fix the auth bug AND refactor the database layer AND add tests" = 上下文爆炸。在单个会话中，串行优于并行。

---

## 4. 子代理编排 —— 并行生产力

### 何时使用子代理

| 场景 | 模式 |
|----------|---------|
| 独立功能 | 为每个功能派生一个子代理 |
| 测试 + 实现 | 一个代理写测试，主代理写代码 |
| 研究 + 构建 | 子代理研究 API 文档，主代理构建 |
| 重构 + 维护 | 子代理重构模块 A，主代理处理 B |
| 代码审查 | 子代理以新视角审查你的 PR |

### Task 工具模式（Claude Code 原生）

```
Use the Task tool to:
1. Research the Stripe API for subscription billing
2. Return: webhook event types we need, API calls for create/update/cancel, error codes to handle
```

Task 工具派生出拥有自己上下文的子代理。结果以摘要形式返回。非常适合会让主上下文臃肿的研究。

### 交接文档

当子代理完成复杂工作时，让它写一份 HANDOFF.md：

```markdown
## What Was Done
- Implemented Stripe webhook handler at src/app/api/webhooks/stripe/route.ts
- Added 4 event handlers: checkout.session.completed, invoice.paid, invoice.payment_failed, customer.subscription.deleted

## Key Decisions
- Used Stripe SDK v14 (not raw HTTP) for type safety
- Webhook signature verification via stripe.webhooks.constructEvent()
- Idempotency: check processed_events table before handling

## What's Next
- Wire up subscription status updates to user table
- Add retry logic for failed database writes
- E2E test with Stripe CLI: `stripe trigger checkout.session.completed`

## Gotchas
- Must use raw body (not parsed JSON) for signature verification
- Next.js App Router: export const runtime = 'nodejs' (not edge)
```

---

## 5. 调试工作流 —— 系统化，而非随机

### DEBUG 协议

**D**escribe 描述症状（你看到的 vs. 你期望的）
**E**rror 错误输出（粘贴完整堆栈跟踪，而非摘要）
**B**isect 二分（上次正常是什么时候？改了什么？）
**U**nit 单元隔离（能在测试中复现吗？）
**G**enerate 生成假设（让 Claude 给出 3 个可能原因，按排序）

### 有效的 bug 提示

```
Bug: Users see stale data after updating their profile.

Expected: After PUT /api/profile, the profile page shows updated data.
Actual: Old data persists until hard refresh (Cmd+Shift+R).

Stack:
- Next.js 15 App Router
- Server component fetches user data
- Client component with form calls server action
- Server action calls db.update()

Hypothesis: Next.js is caching the server component fetch. Need to revalidate.

Can you confirm and show me the fix?
```

### 当 Claude 卡住时

1. **添加约束** —— "The fix must not change the API contract" 缩小了搜索空间。
2. **分享你已尝试的** —— "I already tried revalidatePath('/profile') and it didn't work because..."
3. **请求替代方案** —— "Give me 3 different approaches to solve this, with tradeoffs."
4. **新会话** —— 有时上下文被污染了。仅用 bug 描述重新开始。

---

## 6. 重构模式 —— 安全的大规模改动

### 重构安全网

任何重构会话之前：

```
Before we start refactoring:
1. Run the test suite and confirm it passes: `pnpm test`
2. Commit current state: `git add -A && git commit -m "chore: pre-refactor checkpoint"`
3. Create a branch: `git checkout -b refactor/[description]`
```

### 安全重构提示

**提取函数：**
```
Extract the email validation logic from src/lib/users.ts (lines 34-67) into a separate
function `validateEmail` in src/lib/validation.ts. Update all imports. Run tests after.
```

**跨代码库重命名：**
```
Rename the `getUserData` function to `fetchUserProfile` across the entire codebase.
This includes: function definition, all call sites, all imports, all test references.
Run `pnpm test` and `pnpm lint` after to verify nothing broke.
```

**拆分大文件：**
```
src/lib/api.ts is 800 lines. Split it into:
- src/lib/api/users.ts (user-related functions)
- src/lib/api/projects.ts (project-related functions)
- src/lib/api/shared.ts (shared types and helpers)
- src/lib/api/index.ts (re-exports for backward compatibility)

Preserve all existing exports from the index file so no external imports break.
Run tests after each file move.
```

### 多文件重构规则

1. **一次只改一种类型** —— 不要同时重命名、重构、优化。
2. **每步之后运行测试** —— 尽早发现破坏，而非改了 20 个文件之后。
3. **保留导出** —— 使用 index.ts 重新导出，这样消费者不会出问题。
4. **增量提交** —— 每个逻辑改动一次提交，而非一个巨大的提交。

---

## 7. 用 Claude Code 进行测试驱动开发

### TDD 循环

```
Step 1: "Write a failing test for: creating a user with valid email stores them in the database"
Step 2: [verify test fails for the right reason]
Step 3: "Now write the minimum code to make this test pass"
Step 4: [verify test passes]
Step 5: "Refactor the implementation — the test must still pass"
```

### 为什么 TDD 与 Claude 配合得格外好

- **测试即验收标准** —— Claude 确切知道 "完成" 意味着什么。
- **即时验证** —— 代码是否工作没有歧义。
- **防止镀金** —— "minimum code to pass" 阻止 Claude 过度工程化。
- **回归安全** —— 未来的改动无法悄无声息地破坏已工作的功能。

### 测试优先提示

```
Write tests for a `calculateShipping` function that:
- Free shipping for orders over $100
- $5.99 flat rate for orders $50-$100
- $9.99 flat rate for orders under $50
- International orders: add $15 surcharge
- Express: 2x the base rate
- Edge cases: $0 order, negative amount (throw), exactly $50, exactly $100

Use vitest. Don't implement the function yet — just the tests.
```

然后："Now implement `calculateShipping` to pass all tests."

---

## 8. 用 Claude Code 进行 Git 工作流

### 工作前清单

```bash
git status          # Clean working tree?
git pull            # Up to date?
git checkout -b feat/[description]   # New branch
```

### 提交策略

| 范围 | 提交模式 |
|-------|---------------|
| 添加单个函数 | `feat: add calculateShipping function` |
| 修复 bug | `fix: handle null user in profile fetch` |
| 添加测试 | `test: add shipping calculation edge cases` |
| 重构（无行为变更） | `refactor: extract validation into shared module` |
| 多个相关改动 | 分别提交每个逻辑单元 |
| 大型功能 | 在功能分支上多次提交，合并时压缩 |

### Claude Code Git 提示

```
# After completing work:
"Commit the changes with an appropriate conventional commit message. 
Group related files into logical commits if there are multiple concerns."

# For PR creation:
"Create a PR description for these changes. Include:
- What changed and why
- How to test it
- Any migration steps needed
- Screenshots if UI changed"
```

---

## 9. 代码审查模式 —— Claude 作为审查者

### 审查提示模板

```
Review this code for:
1. Correctness — does it do what it claims?
2. Security — any injection, auth bypass, data leak risks?
3. Performance — N+1 queries, unnecessary re-renders, missing indexes?
4. Maintainability — clear naming, reasonable complexity, documented edge cases?
5. Testing — are the tests sufficient? Any missing cases?

Be specific. For each issue, cite the file:line and suggest a fix.
Skip style nits unless they affect readability.
```

### PR 前自审

```
I'm about to open a PR. Review all changed files (`git diff main`) for:
- Any hardcoded secrets or credentials
- TODO/FIXME/HACK comments that should be resolved
- Console.logs that should be removed
- Missing error handling
- Type assertions (as any) that should be proper types
- Missing tests for new public functions
```

---

## 10. 生产交付清单

部署任何 Claude 生成的代码之前：

### P0 —— 必须做

- [ ] 所有测试通过（`pnpm test && pnpm test:e2e`）
- [ ] Lint 干净（`pnpm lint`）
- [ ] 类型检查干净（`tsc --noEmit`）
- [ ] 代码中无硬编码密钥（grep 查找 API key、token、密码）
- [ ] 所有外部调用都有错误处理（DB、API、文件 I/O）
- [ ] 所有面向用户的端点都有输入校验
- [ ] 数据库迁移已审查（无数据丢失，向后兼容）

### P1 —— 应该做

- [ ] 性能：无 N+1 查询，无无界列表，存在分页
- [ ] 日志：在合适级别有结构化日志（而非 console.log）
- [ ] 鉴权：所有新端点都有恰当的授权检查
- [ ] 公开端点有限流
- [ ] 已记录回滚计划（出问题时如何回退）

### P2 —— 锦上添花

- [ ] 用预期流量做负载测试
- [ ] 新端点有监控告警
- [ ] 文档已更新（API 文档、README、CHANGELOG）
- [ ] 已检查可访问性（如有 UI 改动）

---

## 11. 反模式 —— 什么会扼杀生产力

| 反模式 | 为什么糟糕 | 修复 |
|-------------|-------------|-----|
| 在一个提示里 "Build me a full app" | 上下文爆炸，处处平庸 | 拆成 5-10 个聚焦任务 |
| 不读就接受代码 | bug 累积，技术债增长 | 审查每个差异。质疑任何不清楚的地方。 |
| 重复同样的提示，指望得到不同结果 | 浪费 token 和上下文 | 改变你的提示。添加约束。尝试不同方法。 |
| 忽略测试失败 | "It mostly works" → 生产事故 | 立即修复测试。继续之前先变绿。 |
| 从不使用 `/compact` | 上下文退化，Claude 变糊涂 | 每 30-45 分钟主动工作后压缩一次 |
| 粘贴整个代码库 | 上下文充满噪音 | 用路径引用文件。让 Claude 读取它需要的。 |
| 把你应该自己想清楚的任务交给 Claude | 把架构决策外包给 AI | 与 Claude 讨论，但由你决定。 |
| 任务之间不提交 | 无法回退，无法二分 | 每个可工作状态后提交 |
| 用模糊语言提示 | "Make it better" → 随机改动 | 具体输入、具体输出、具体约束 |
| 与 Claude 的建议对抗 | 如果 Claude 一直建议某个不同方案，也许它是对的 | 考虑这个建议。如果你不同意，解释为什么你的方式更好。 |

---

## 12. 速度倍增器 —— 高级技巧

### 斜杠命令参考

| 命令 | 何时使用 |
|---------|------------|
| `/new` | 新任务，全新上下文 |
| `/compact` | 上下文变重，任务进行中 |
| `/clear` | 核选项 —— 清空一切 |
| `/cost` | 检查本次会话的 token 花费 |
| `/model` | 切换模型（Sonnet 求速度，Opus 应对复杂性） |
| `/vim` | 进入 vim 模式编辑文件 |

### 模型选择策略

| 任务类型 | 最佳模型 | 原因 |
|-----------|-----------|-----|
| 简单 bug 修复 | Sonnet | 快、便宜、够用 |
| 新功能实现 | Sonnet | 速度与质量的良好平衡 |
| 复杂架构 | Opus | 更深的推理，更好的权衡分析 |
| 代码审查 | Opus | 捕捉微妙问题 |
| 重构 | Sonnet | 机械改动，速度更重要 |
| 调试竞态条件 | Opus | 需要对状态进行推理 |

### 键盘快捷键

- `Esc` → 中断 Claude（方向跑偏时停止生成）
- `Up arrow` → 编辑上一条提示（修正错字而无需重打）
- `Tab` → 接受文件编辑建议

### 会话叠加

为大型功能实现最大吞吐量：
1. 终端 1：主实现（Claude Code）
2. 终端 2：为终端 1 构建的内容写测试（带 `/new` 的 Claude Code）
3. 终端 3：手动测试 / 运行应用

---

## 13. 工作流模板

### 新功能工作流

```
1. "Create branch feat/[name]"
2. "Write failing tests for [feature spec]"
3. "Implement minimum code to pass tests"
4. "Refactor — tests must stay green"
5. "Run full test suite + lint + typecheck"
6. "Commit with conventional commit message"
7. "Self-review: check diff for security, performance, missing edge cases"
8. "Create PR with description"
```

### Bug 修复工作流

```
1. "Create branch fix/[description]"
2. "Write a test that reproduces this bug: [paste error]"
3. "Fix the bug — test must pass"
4. "Run full test suite to check for regressions"
5. "Commit: fix: [description of what was wrong]"
```

### 重构工作流

```
1. "Create branch refactor/[description]"
2. "Run tests — confirm all green"
3. "Commit pre-refactor state"
4. "[Specific refactoring instruction]"
5. "Run tests — must still be green"
6. "Commit this step"
7. [Repeat 4-6 for each refactoring step]
```

### 探针 / 研究工作流

```
1. "Use Task tool to research [topic]. Return: key findings, API surface, gotchas, recommended approach."
2. [Read Task output]
3. "Based on the research, build a minimal proof of concept in /tmp/spike-[name]/"
4. [Evaluate POC]
5. "Spike looks good. Now implement properly in the main codebase."
```

---

## 14. 衡量你的生产力

每周跟踪这些：

| 指标 | 目标 | 如何衡量 |
|--------|--------|----------------|
| 交付的功能数 | 3-5/周 | 标记 feat: 的 Git 提交 |
| 引入的 bug 数 | <1/周 | 部署后事故 |
| 测试覆盖率趋势 | ↑ 或稳定 | 覆盖率报告 |
| 每功能 token 成本 | 递减 | 每会话的 `/cost` |
| 首次可工作代码用时 | <30 分钟 | 从任务开始计时 |
| 每会话压缩次数 | 1-2 | 统计你的 `/compact` 使用 |

---

## 自然语言命令

| 说这句 | 执行这个 |
|----------|----------|
| "Set up my project for Claude Code" | 根据你的技术栈创建 CLAUDE.md + .claueignore |
| "Review this code" | 对改动的文件运行 5 维度审查 |
| "Help me debug [error]" | 走一遍 DEBUG 协议 |
| "Refactor [file/module]" | 带测试验证的安全重构 |
| "Write tests for [function]" | TDD 风格的测试生成 |
| "Ship this feature" | 运行生产清单 |
| "Start a new task" | 干净上下文 + 分支设置 |
| "How's my productivity?" | 审查 git log 并提出改进建议 |
| "Optimize my CLAUDE.md" | 审查并改进你的项目配置 |
| "What model should I use for [task]?" | 模型选择建议 |
| "Help me with my PR" | PR 描述 + 自审 |
| "Estimate this task" | 拆解为步骤并给出时间估算 |

---

*Built by [AfrexAI](https://afrexai-cto.github.io/context-packs/) — AI-native business tools that ship.*
