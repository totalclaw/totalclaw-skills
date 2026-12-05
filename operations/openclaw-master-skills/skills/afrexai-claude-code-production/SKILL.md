---
name: afrexai-claude-code-production
version: "1.0.0"
description: "完整的 Claude Code 生产力系统——项目搭建、提示模式、子智能体编排、上下文管理、调试、重构、TDD，以及以 10 倍速度交付。无需任何脚本。"
description_en: "A complete Claude Code productivity system—project setup, prompting patterns, sub-agent orchestration, context management, debugging, refactoring, TDD, and shipping at 10x speed. No scripts required."
description_ar: "نظام إنتاجية شامل لـ Claude Code — إعداد المشاريع وأنماط الأوامر وتنسيق الوكلاء الفرعيين وإدارة السياق وتصحيح الأخطاء وإعادة الهيكلة والتطوير الموجه بالاختبار والتسليم بسرعة مضاعفة عشر مرات. دون أي نصوص برمجية."
description_ms: "Sistem produktiviti Claude Code lengkap—persediaan projek, corak prompt, orkestrasi sub-ejen, pengurusan konteks, penyahpepijatan, pemfaktoran semula, TDD dan penghantaran 10 kali lebih pantas. Tanpa sebarang skrip."
description_vi: "Hệ thống năng suất Claude Code toàn diện — thiết lập dự án, mẫu prompt, điều phối sub-agent, quản lý ngữ cảnh, gỡ lỗi, tái cấu trúc, TDD và bàn giao nhanh gấp 10 lần. Không cần bất kỳ script nào."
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

用 Claude Code 以 10 倍速度交付生产级代码的完整方法论。不是安装脚本——而是真正能让产出复利增长的模式、工作流和技巧。

---

## 快速健康检查（每次开始会话前在脑中过一遍）

| 信号 | 健康 | 修复 |
|--------|---------|-----|
| 项目根目录存在 CLAUDE.md | ✅ | 创建一个（见 §1） |
| 已配置 .claueignore | ✅ | 添加噪声目录 |
| 会话上下文低于 60% | ✅ | `/compact` 或重新开始 |
| 提示前已明确任务范围 | ✅ | 先写任务简报 |
| 目标代码已有测试 | ✅ | 先写测试（§7） |
| 大改动前 Git 干净 | ✅ | 提交或 stash |
| 用子智能体做并行工作 | ✅ | 使用 `/new` 或 Task 工具 |
| 验证输出，而非盲目信任 | ✅ | 始终审查 diff |

得分：/8。低于 6 = 慢且多 bug 的会话。开始写代码前先修复。

---

## 1. 项目搭建——CLAUDE.md 架构

CLAUDE.md 是你项目的大脑。Claude 在会话开始时会读取它。一份好的 CLAUDE.md 每次会话能节省数千 token。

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

1. **要具体** —— 写“TypeScript strict”而不是“使用类型”。写明技术栈版本，而不只是名称。
2. **包含命令** —— Claude 需要知道如何运行各项任务。给出确切命令，而非描述。
3. **架构决策** —— 记录“为什么”，而不只是“是什么”。“错误作为值，因为我们使用 Result 类型”能告诉 Claude 这一模式。
4. **控制在 200 行以内** —— CLAUDE.md 每次会话都会被读取。臃肿就是浪费 token。
5. **模式变化时更新** —— 过时的 CLAUDE.md 会让 Claude 与你的代码库对着干。
6. **嵌套的 CLAUDE.md** —— 子目录可以有自己的 CLAUDE.md。Claude 会合并它们。适用于 monorepo 中的各个包。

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

规则：如果 Claude 不需要读它，就忽略它。大型 lock 文件和构建产物会浪费上下文。

---

## 2. 提示模式——真正重要的 5 个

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

### 模式 2：展示，而非描述

差："Make the API more robust"
好："Add input validation to POST /api/users — validate email format, name 1-100 chars, reject extra fields. Return 422 with field-level errors matching this shape: `{ errors: { field: string, message: string }[] }`"

规则：如果你无法描述确切的输出结构，说明你还不知道自己想要什么。先想清楚。

### 模式 3：增量打磨

```
Step 1: "Create the database schema for a todo app with projects and tasks"
[review output]
Step 2: "Now add the CRUD service layer for tasks — pure functions, no framework imports"
[review output]
Step 3: "Now the API routes that call those services — input validation with zod"
```

为什么：相比一个巨大的提示，Claude 在聚焦的步骤中能产出更好的代码。每一步都在已验证的上下文上累积。

### 模式 4：用证据修复

差："It's broken"
好："Running `pnpm test` gives this error:
```
TypeError: Cannot read properties of undefined (reading 'id')
  at getUserById (src/lib/users.ts:23:15)
```
The function expects a User object but receives undefined when the database query returns no rows. Add a null check and return a Result type."

规则：把真实的错误粘贴出来。当 Claude 能看到堆栈跟踪时，它非常擅长修 bug。

### 模式 5：架构讨论

```
I'm deciding between these approaches for real-time updates:
A) Server-Sent Events from Next.js API routes
B) WebSocket via separate service
C) Polling every 5 seconds

Context: 500 concurrent users, updates every 30 seconds on average, deployed on Vercel.

What are the tradeoffs? Recommend one with reasoning.
```

用它来做决策，而非实现。先拿到答案，然后切换到任务简报去构建。

---

## 3. 上下文管理——第一生产力杠杆

### 上下文就像牛奶——会变质

| 上下文 % | 行动 |
|-----------|--------|
| 0-30% | 新鲜。在此处做复杂工作。 |
| 30-60% | 良好。继续当前任务。 |
| 60-80% | 开始变质。完成当前单元，然后压缩。 |
| 80%+ | 危险。立即 `/compact` 或开启新会话。 |

### 何时重新开始（`/new`）

- 切换到不相关的任务
- 上下文超过 70%
- Claude 开始重复自己，或犯它之前没犯过的错误
- 交付一个功能之后（为下一个功能清空状态）

### 何时压缩（`/compact`）

- 任务进行到一半，但探索导致上下文膨胀
- 调试会话之后（大量错误输出消耗了上下文）
- 复杂实现步骤之前

### 节省上下文的习惯

1. **不要粘贴整个文件** —— 用路径引用。Claude 能自己读。
2. **不要重复解释** —— 如果已写进 CLAUDE.md，就别在提示里重复。
3. **使用具体文件路径** —— 写“Look at `src/lib/auth.ts` line 45”而不是“看看那段 auth 代码”。
4. **及时收住岔路** —— 如果 Claude 钻进了牛角尖，立即纠偏。别让糟糕的输出消耗上下文。
5. **一条消息一个关注点** —— “修 auth bug 并且重构数据库层并且加测试”= 上下文爆炸。在单次会话中，顺序 > 并行。

---

## 4. 子智能体编排——并行生产力

### 何时使用子智能体

| 场景 | 模式 |
|----------|--------|
| 相互独立的功能 | 每个功能派生一个子智能体 |
| 测试 + 实现 | 一个智能体写测试，主线程写代码 |
| 研究 + 构建 | 子智能体研究 API 文档，主线程构建 |
| 重构 + 维护 | 子智能体重构模块 A，主线程在 B 上工作 |
| 代码审查 | 子智能体用新鲜视角审查你的 PR |

### Task 工具模式（Claude Code 原生）

```
Use the Task tool to:
1. Research the Stripe API for subscription billing
2. Return: webhook event types we need, API calls for create/update/cancel, error codes to handle
```

Task 工具会派生一个拥有自己上下文的子智能体。结果以摘要形式返回。非常适合那些会让主上下文膨胀的研究工作。

### 交接文档

当子智能体完成复杂工作后，让它写一份 HANDOFF.md：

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

## 5. 调试工作流——系统化，而非随机

### DEBUG 协议

**D**escribe（描述症状：你看到什么 vs 你预期什么）
**E**rror output（错误输出：粘贴完整堆栈跟踪，而非摘要）
**B**isect（二分定位：上次正常是什么时候？改了什么？）
**U**nit isolate（单元隔离：能在测试中复现吗？）
**G**enerate hypothesis（生成假设：让 Claude 给出 3 个可能原因，并排序）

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

1. **增加约束** —— “修复方案不得改变 API 契约”能缩小搜索空间。
2. **分享你已尝试过的** —— “我已经试过 revalidatePath('/profile')，但没用，因为……”
3. **请求替代方案** —— “给我 3 种不同的解决思路，并说明各自取舍。”
4. **开新会话** —— 有时上下文已被污染。只带 bug 描述，干净地重新开始。

---

## 6. 重构模式——安全的大规模改动

### 重构安全网

任何重构会话开始前：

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

1. **一次只做一种改动** —— 不要同时重命名、重构结构和优化。
2. **每步之后跑测试** —— 尽早发现破坏，而不是改了 20 个文件之后。
3. **保留导出** —— 用 index.ts 重新导出，以免使用方崩溃。
4. **增量提交** —— 每个逻辑改动一个提交，而非一个巨型提交。

---

## 7. 用 Claude Code 做测试驱动开发

### TDD 循环

```
Step 1: "Write a failing test for: creating a user with valid email stores them in the database"
Step 2: [verify test fails for the right reason]
Step 3: "Now write the minimum code to make this test pass"
Step 4: [verify test passes]
Step 5: "Refactor the implementation — the test must still pass"
```

### 为什么 TDD 与 Claude 配合得格外好

- **测试就是验收标准** —— Claude 确切知道“完成”意味着什么。
- **即时验证** —— 代码是否可用没有任何歧义。
- **防止镀金（过度设计）** —— “能通过的最少代码”能阻止 Claude 过度工程化。
- **回归安全** —— 未来的改动无法悄无声息地破坏已有功能。

### 测试先行提示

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

## 8. 用 Claude Code 做 Git 工作流

### 开工前检查清单

```bash
git status          # Clean working tree?
git pull            # Up to date?
git checkout -b feat/[description]   # New branch
```

### 提交策略

| 范围 | 提交模式 |
|-------|---------------|
| 新增单个函数 | `feat: add calculateShipping function` |
| 修复 bug | `fix: handle null user in profile fetch` |
| 添加测试 | `test: add shipping calculation edge cases` |
| 重构（行为不变） | `refactor: extract validation into shared module` |
| 多个相关改动 | 每个逻辑单元单独提交 |
| 大型功能 | 在功能分支上多次提交，合并时 squash |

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

## 9. 代码审查模式——Claude 作为审查者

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

### 提 PR 前的自我审查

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

## 10. 生产交付检查清单

部署任何 Claude 生成的代码之前：

### P0 —— 必做

- [ ] 所有测试通过（`pnpm test && pnpm test:e2e`）
- [ ] Lint 干净（`pnpm lint`）
- [ ] 类型检查干净（`tsc --noEmit`）
- [ ] 代码中无硬编码密钥（grep 查找 API key、token、密码）
- [ ] 所有外部调用（DB、API、文件 I/O）都有错误处理
- [ ] 所有面向用户的端点都有输入校验
- [ ] 数据库迁移已审查（无数据丢失，向后兼容）

### P1 —— 应做

- [ ] 性能：无 N+1 查询，无无界列表，有分页
- [ ] 日志：在适当级别的结构化日志（而非 console.log）
- [ ] 鉴权：所有新端点都有恰当的授权检查
- [ ] 公开端点上有限流
- [ ] 已记录回滚方案（出问题如何回退）

### P2 —— 锦上添花

- [ ] 用预期流量做负载测试
- [ ] 为新端点配置监控告警
- [ ] 更新文档（API 文档、README、CHANGELOG）
- [ ] 检查可访问性（如有 UI 改动）

---

## 11. 反模式——什么会扼杀生产力

| 反模式 | 为什么糟糕 | 修复 |
|-------------|-------------|-----|
| 一个提示里“给我做一个完整应用” | 上下文爆炸，处处平庸 | 拆成 5-10 个聚焦任务 |
| 不读代码就接受 | bug 累积，技术债增长 | 审查每个 diff。对任何不清楚的地方提问。 |
| 同样的话反复提示，指望出现不同结果 | 浪费 token 和上下文 | 换提示。加约束。换个思路。 |
| 忽略测试失败 | “大致能跑”→ 生产事故 | 立即修测试。绿了再前进。 |
| 从不用 `/compact` | 上下文退化，Claude 变糊涂 | 每 30-45 分钟活跃工作压缩一次 |
| 粘贴整个代码库 | 上下文充满噪声 | 用路径引用文件。让 Claude 自己读所需内容。 |
| 把本该自己想清楚的任务交给 Claude | 把架构决策外包给 AI | 与 Claude 讨论，但由你决定。 |
| 任务之间不提交 | 无法回退，无法二分 | 每达到一个可用状态就提交 |
| 用模糊语言提示 | “弄好一点”→ 随机改动 | 具体的输入、具体的输出、具体的约束 |
| 跟 Claude 的建议对着干 | 如果 Claude 一直建议某个不同方案，也许它是对的 | 认真考虑该建议。若不认同，解释为什么你的方式更好。 |

---

## 12. 速度倍增器——进阶技巧

### 斜杠命令参考

| 命令 | 何时使用 |
|---------|------------|
| `/new` | 新任务，全新上下文 |
| `/compact` | 上下文变重，任务进行中 |
| `/clear` | 核选项——清空一切 |
| `/cost` | 查看本次会话的 token 花费 |
| `/model` | 切换模型（Sonnet 求速度，Opus 应对复杂） |
| `/vim` | 进入 vim 模式编辑文件 |

### 模型选择策略

| 任务类型 | 最佳模型 | 原因 |
|-----------|-----------|-----|
| 简单 bug 修复 | Sonnet | 快、省、够用 |
| 新功能实现 | Sonnet | 速度与质量的良好平衡 |
| 复杂架构 | Opus | 更深推理，更好的取舍分析 |
| 代码审查 | Opus | 能捕捉细微问题 |
| 重构 | Sonnet | 机械性改动，速度重要 |
| 调试竞态条件 | Opus | 需要对状态进行推理 |

### 键盘快捷键

- `Esc` → 中断 Claude（方向不对时停止生成）
- `Up arrow` → 编辑上一条提示（不必重打就能改错字）
- `Tab` → 接受文件编辑建议

### 会话叠加

为在大型功能上获得最高吞吐：
1. 终端 1：主实现（Claude Code）
2. 终端 2：为终端 1 构建的内容写测试（用 `/new` 的 Claude Code）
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

每周追踪这些指标：

| 指标 | 目标 | 如何衡量 |
|--------|--------|----------------|
| 交付的功能数 | 3-5/周 | 标记为 feat: 的 Git 提交 |
| 引入的 bug 数 | <1/周 | 上线后事故数 |
| 测试覆盖率趋势 | ↑ 或持平 | 覆盖率报告 |
| 每功能 token 成本 | 下降 | 每次会话的 `/cost` |
| 首段可用代码所需时间 | <30 分钟 | 从任务开始计时 |
| 每会话压缩次数 | 1-2 | 统计你的 `/compact` 使用 |

---

## 自然语言命令

| 这样说 | 它会做 |
|----------|----------|
| "Set up my project for Claude Code" | 根据你的技术栈创建 CLAUDE.md + .claueignore |
| "Review this code" | 对改动文件运行 5 维审查 |
| "Help me debug [error]" | 走一遍 DEBUG 协议 |
| "Refactor [file/module]" | 带测试验证的安全重构 |
| "Write tests for [function]" | TDD 风格的测试生成 |
| "Ship this feature" | 运行生产检查清单 |
| "Start a new task" | 清空上下文 + 分支搭建 |
| "How's my productivity?" | 审查 git log 并给出改进建议 |
| "Optimize my CLAUDE.md" | 审查并改进你的项目配置 |
| "What model should I use for [task]?" | 模型选择建议 |
| "Help me with my PR" | PR 描述 + 自我审查 |
| "Estimate this task" | 拆解为步骤并给出时间估算 |

---

*Built by [AfrexAI](https://afrexai-cto.github.io/context-packs/) — AI-native business tools that ship.*
