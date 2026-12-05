---
name: Vibe Coding Mastery
slug: afrexai-vibe-coding
version: 1.0.0
description: 使用 AI 构建软件的完整操作系统。从第一条提示词到生产部署 — 提示词框架、架构模式、测试策略、调试手册以及生产准入检查清单。适用于 Claude Code、Cursor、Windsurf、Copilot 以及任何 AI 编码工具。
description_en: "The complete operating system for building software with AI. From the first prompt to production deployment — prompt frameworks, architecture patterns, testing strategies, debugging playbooks, and production readiness checklists. Works with Claude Code, Cursor, Windsurf, Copilot, and any AI coding tool."
description_ar: "نظام تشغيل كامل لبناء البرمجيات بالذكاء الاصطناعي. من أول أمر إلى النشر في الإنتاج — أطر الأوامر وأنماط المعمارية واستراتيجيات الاختبار وأدلة تصحيح الأخطاء وقوائم التحقق قبل الإنتاج. يُستخدم مع Claude Code وCursor وWindsurf وCopilot وأي أداة برمجة بالذكاء الاصطناعي."
description_ms: "Sistem operasi lengkap untuk membina perisian dengan AI. Daripada gesaan pertama hingga penggunaan pengeluaran — rangka kerja gesaan, corak seni bina, strategi ujian, manual nyahpepijat dan senarai semak kemasukan pengeluaran. Sesuai untuk Claude Code, Cursor, Windsurf, Copilot dan mana-mana alat pengekodan AI."
description_vi: "Hệ điều hành hoàn chỉnh để xây dựng phần mềm bằng AI. Từ prompt đầu tiên đến triển khai production — khung prompt, mẫu kiến trúc, chiến lược kiểm thử, sổ tay gỡ lỗi và danh sách kiểm tra trước khi vào production. Dùng cho Claude Code, Cursor, Windsurf, Copilot và mọi công cụ lập trình AI."
metadata: {"openclaw":{"emoji":"🎸","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

# Vibe Coding Mastery

The complete system for building software with AI — from zero to production. Not tips. Not theory. A full operating methodology.

**What is vibe coding?** Programming where you describe what you want and let AI generate code. You evaluate by results, not by reading every line. Coined by Andrej Karpathy (Feb 2025).

**Key distinction (Simon Willison):** If you review, test, and explain the code — that's AI-assisted software development. Vibe coding means accepting AI output without fully understanding every function. This skill covers both modes and the spectrum between them.

---

## Phase 1: When to Vibe (Decision Matrix)

Before starting, classify your project:

| Factor | Vibe ✅ | Don't Vibe ❌ |
|--------|---------|---------------|
| **Stakes** | Low (prototype, internal, learning) | High (payments, auth, compliance) |
| **Timeline** | Hours to days | Months+ |
| **Team size** | Solo or pair | Large team with standards |
| **Domain knowledge** | You understand the domain | Unfamiliar territory |
| **Reversibility** | Easy to rewrite | Hard to change later |
| **Data sensitivity** | Public/test data | PII, financial, health |

**Scoring:** Count ✅ checks.
- 5-6: Full vibe mode. Ship fast.
- 3-4: Vibe with guardrails. Review critical paths.
- 1-2: AI-assisted development, not vibe coding. Review everything.
- 0: Write it yourself or hire someone who understands the domain.

### Vibe Coding Maturity Levels

| Level | Description | Who |
|-------|-------------|-----|
| **L1 — Passenger** | Copy-paste AI output, hope it works | Beginners |
| **L2 — Navigator** | Guide AI with context, catch obvious errors | Intermediate |
| **L3 — Pilot** | Architecture decisions, AI implements, you review | Experienced devs |
| **L4 — Conductor** | Orchestrate multiple AI sessions, parallel streams | Power users |

**Target: L3 minimum for anything going to production.**

---

## Phase 2: Tool Selection

### Primary Tools Matrix

| Tool | Best For | Context Window | Multi-file | Terminal | Cost |
|------|----------|---------------|------------|----------|------|
| **Claude Code** | Full-stack, complex refactors, CLI | 200K | Excellent | Native | API usage |
| **Cursor** | Editor-integrated, rapid iteration | 128K | Good | Via terminal | $20/mo + API |
| **Windsurf** | Beginner-friendly, guided flows | 128K | Good | Limited | $10/mo + API |
| **GitHub Copilot** | Inline completions, small edits | 8-32K | Limited | No | $10-19/mo |
| **Aider** | Git-aware, open source, CLI | Varies | Good | Native | API only |
| **Cline (VS Code)** | VS Code native, plan mode | Varies | Good | Via terminal | API only |

### Multi-Tool Strategy

Use tools in combination:
1. **Architecture & planning** → Claude Code or Claude chat (largest context, best reasoning)
2. **Implementation** → Cursor or Claude Code (fast iteration, multi-file edits)
3. **Quick fixes & completions** → Copilot (inline, zero friction)
4. **Code review** → Claude chat (paste diffs, get thorough review)

---

## Phase 3: Rules Files (Your Persistent Context)

Rules files teach AI your conventions once. Without them, every session starts from zero.

### Universal Rules File Template

```markdown
# Project Rules

## Stack
- Language: [TypeScript/Python/Go/etc.]
- Framework: [Next.js/FastAPI/etc.]
- Database: [PostgreSQL/SQLite/etc.]
- Styling: [Tailwind/CSS Modules/etc.]
- Package manager: [pnpm/npm/poetry/etc.]

## Code Style
- Max function length: 50 lines
- Max file length: 300 lines
- One export per file (prefer)
- Use [const/let, never var] / [type hints always]
- Error handling: [explicit try/catch, never swallow errors]
- Naming: [camelCase functions, PascalCase components, UPPER_SNAKE constants]

## Architecture
- File structure: [describe or reference]
- API pattern: [REST/tRPC/GraphQL]
- State management: [Zustand/Redux/signals/etc.]
- Auth pattern: [JWT/session/OAuth provider]

## Testing
- Framework: [Vitest/Jest/Pytest/etc.]
- Minimum coverage: [80%/90%/etc.]
- Test file location: [co-located/__tests__/tests/]
- Run before committing: [command]

## Do NOT
- Do not use `any` type in TypeScript
- Do not install new dependencies without asking
- Do not modify database schema without migration
- Do not hardcode secrets, URLs, or config values
- Do not remove existing tests

## When Unsure
- Ask before making architectural decisions
- Show the plan before implementing changes >100 lines
- Flag security-adjacent code for manual review
```

### Where to Put It

| Tool | File | Notes |
|------|------|-------|
| Claude Code | `CLAUDE.md` in repo root | Also reads .claude/ directory |
| Cursor | `.cursor/rules/*.mdc` | Supports conditional rules with globs |
| Windsurf | `.windsurfrules` in repo root | Single file |
| Aider | `.aider.conf.yml` + conventions in chat | YAML config + initial prompt |
| Generic | `AGENTS.md` or `CONVENTIONS.md` | Any tool can be told to read it |

### Cursor Conditional Rules (.mdc)

```markdown
---
description: React component standards
globs: src/components/**/*.tsx
alwaysApply: false
---

# Component Rules
- Functional components only (no class components)
- Props interface above component, named [Component]Props
- Use forwardRef for components that accept ref
- Co-locate styles in [component].module.css
- Co-locate tests in [component].test.tsx
- Export component as named export, not default
```

### Rules File Quality Checklist

- [ ] Stack and versions specified
- [ ] File/function size limits defined
- [ ] Naming conventions documented
- [ ] "Do NOT" section with common AI mistakes
- [ ] Testing expectations clear
- [ ] Architecture patterns described or referenced
- [ ] Security-sensitive areas flagged
- [ ] Dependencies policy stated

---

## Phase 4: Prompt Engineering for Code

### The 5-Level Prompt Quality Hierarchy

**Level 1 — Wish (bad)**
> "Build a todo app"

**Level 2 — Request (okay)**
> "Build a todo app with React and Tailwind"

**Level 3 — Specification (good)**
> "Build a todo app: React 18, TypeScript, Tailwind. Features: add/edit/delete/toggle todos. Store in localStorage. Responsive. Under 200 lines total."

**Level 4 — Brief (great)**
> "Build a todo app. Here's the spec:
> - Stack: React 18 + TS + Tailwind + Vite
> - Features: CRUD todos, toggle complete, filter (all/active/done), persist to localStorage
> - Constraints: Single component file, under 200 lines, no external deps beyond stack
> - Done when: All features work, page refresh preserves state, mobile responsive
> - Start with the data types, then build up."

**Level 5 — Contract (production-grade)**
```yaml
task: Todo application
stack:
  runtime: React 18 + TypeScript strict
  styling: Tailwind CSS 3.x
  build: Vite 5
  test: Vitest + Testing Library
features:
  - CRUD operations on todos
  - Toggle completion status
  - Filter: all | active | completed
  - Bulk actions: complete all, clear completed
  - Persist to localStorage with versioned schema
constraints:
  - Max 3 component files
  - Max 200 lines per file
  - No external state management library
  - Keyboard accessible (tab, enter, escape)
  - Mobile responsive (min 320px)
acceptance:
  - All features functional
  - Page refresh preserves state
  - 90%+ test coverage
  - No TypeScript errors (strict mode)
  - Lighthouse accessibility score > 90
approach: Start with types/interfaces, then hooks, then components, then tests.
```

### 12 Proven Prompt Patterns

1. **Scaffolding**: "Create the project structure with empty files and type definitions. Don't implement yet."
2. **Incremental**: "Implement only [specific function]. Don't touch other files."
3. **Explain-then-build**: "Explain how you'd architect this, then implement after I approve."
4. **Test-first**: "Write the tests first based on these requirements. Then implement to make them pass."
5. **Refactor**: "Refactor [file] to [goal]. Keep the same behavior. Don't add features."
6. **Debug**: [paste error] "This happens when [action]. Expected [behavior]. The relevant code is in [files]."
7. **Review**: "Review this code for [security/performance/readability]. Be specific about issues and fixes."
8. **Migrate**: "Convert this from [old pattern] to [new pattern]. Show me the plan first."
9. **Document**: "Add JSDoc/docstrings to all public functions in [file]. Include param types and examples."
10. **Optimize**: "This function is slow with >10K items. Profile, identify bottleneck, optimize. Keep same API."
11. **Parallel session**: "Read [these files] and summarize the architecture. Don't change anything."
12. **Recovery**: "The codebase is in a broken state. [describe symptoms]. Help me understand what went wrong before we fix it."

### Anti-Patterns (What NOT to Prompt)

| Anti-Pattern | Why It Fails | Fix |
|-------------|-------------|-----|
| "Build me an app" | Too vague, AI guesses everything | Use Level 4+ prompts |
| "Fix it" (no context) | AI doesn't know what "it" is | Paste error + expected behavior |
| "Rewrite everything" | Nukes working code, introduces regressions | Incremental refactors |
| "Make it better" | Subjective, AI changes random things | Specify what "better" means |
| "Use best practices" | AI's "best practices" may not match your stack | Specify the practices you want |
| Multiple unrelated asks | Context bleed, partial implementations | One task per prompt |
| Long conversation chains | Context degrades after 10+ turns | Start fresh sessions |

---

## Phase 5: The RPIV Workflow

**Research → Plan → Implement → Validate**

### Step 1: Research
> "Read [files/docs/codebase]. Explain how [feature/module] works. Don't modify anything."

Purpose: Load context. Catch misunderstandings before they cascade. AI explains back to you — if the explanation is wrong, the implementation will be wrong too.

### Step 2: Plan
> "Based on your understanding, write a plan:
> 1. Which files you'll create/modify
> 2. What changes in each file
> 3. What order you'll implement
> 4. What could go wrong"

Purpose: Review the approach before committing to it. 10x cheaper to fix a plan than debug cascading implementation errors.

**Plan Review Checklist:**
- [ ] Does it touch files it shouldn't?
- [ ] Is the change order logical (types → utils → components → tests)?
- [ ] Are there missing files or steps?
- [ ] Does it respect existing patterns?
- [ ] Did it flag risks/unknowns?

### Step 3: Implement
> "Proceed with the plan. Implement step by step. Stop after each file for me to verify."

**The 200-Line Rule:** If any single implementation step is >200 lines of changes, break it down further. Large changes = large bugs.

**Checkpoint System:**
- After each file: quick scan for obvious issues
- After each feature: run tests
- After each milestone: manual test + commit

### Step 4: Validate
> "Run the tests. Show me the output. If anything fails, explain why and fix it."

Then manually verify:
- [ ] Feature works as specified
- [ ] Edge cases handled (empty state, max length, special chars)
- [ ] No console errors
- [ ] Mobile responsive (if UI)
- [ ] Existing features still work (regression check)

---

## Phase 6: Architecture for Vibe Coding

AI generates better code when your architecture is clear and consistent.

### Recommended Project Structure

```
project/
├── CLAUDE.md (or .cursorrules)     # AI rules
├── README.md                        # What this is
├── src/
│   ├── types/                       # Shared types (AI reads these first)
│   │   ├── index.ts
│   │   └── [domain].ts
│   ├── lib/                         # Pure utilities (no side effects)
│   │   ├── [utility].ts
│   │   └── [utility].test.ts
│   ├── services/                    # External integrations (DB, API, etc.)
│   │   ├── [service].ts
│   │   └── [service].test.ts
│   ├── components/ (or routes/)     # UI or route handlers
│   │   ├── [Component]/
│   │   │   ├── index.tsx
│   │   │   ├── [Component].test.tsx
│   │   │   └── [Component].module.css
│   └── app/                         # App entry, layout, config
├── tests/                           # Integration/E2E tests
├── scripts/                         # Build/deploy/utility scripts
└── docs/                            # Architecture decisions, API docs
```

### Vibe-Friendly Patterns

1. **Types first.** Define your data shapes before anything else. AI uses these as contracts.
2. **Small files.** 300 lines max. AI handles small files better — fewer hallucinations, cleaner diffs.
3. **Explicit imports.** No barrel exports (index.ts re-exports). AI gets confused by indirect imports.
4. **Co-located tests.** `thing.ts` + `thing.test.ts` side by side. AI writes tests when they're right there.
5. **Config in one place.** Environment, feature flags, constants — one file AI can reference.
6. **Database schema as code.** Drizzle/Prisma schema file = single source of truth AI can read.

### Schema-First Design

```typescript
// src/types/todo.ts — AI reads this and understands your domain
export interface Todo {
  id: string;          // UUID v4
  title: string;       // 1-200 chars, trimmed
  completed: boolean;  // default false
  createdAt: Date;
  updatedAt: Date;
}

export interface CreateTodoInput {
  title: string;       // Required, 1-200 chars
}

export interface UpdateTodoInput {
  title?: string;
  completed?: boolean;
}

// This is ALL AI needs to implement CRUD operations correctly.
```

---

## Phase 7: Testing in Vibe Mode

### The Vibe Testing Pyramid

```
         /  E2E  \        ← 10% (critical user flows only)
        / Integration \    ← 30% (API endpoints, DB queries)
       /    Unit Tests  \  ← 60% (pure functions, utils, logic)
```

### Test-First Vibe Pattern

```
Prompt: "Write tests for a function that validates email addresses.
Requirements:
- Returns true for valid emails
- Returns false for empty string, missing @, missing domain
- Handles edge cases: plus addressing, subdomains, international domains
Write ONLY the tests. I'll implement after."
```

Then: "Now implement the function to make all tests pass."

This pattern produces better code because AI has clear acceptance criteria.

### What to Test (Minimum Viable Testing)

| Category | Test? | Why |
|----------|-------|-----|
| Pure functions | Always | Easy, high value, catches logic bugs |
| Data transformations | Always | Wrong transforms corrupt data silently |
| API endpoints | Always | Contract verification |
| UI components | Sometimes | Test behavior, not implementation |
| Database queries | Sometimes | Test complex queries, skip simple CRUD |
| Config/env loading | Rarely | Test once, trust after |
| Third-party wrappers | Rarely | Test integration, not their code |

### When AI Tests Are Wrong

Signs of bad AI tests:
- Tests that test the implementation, not the behavior
- Tests that pass with any input (always return true)
- Tests that mock everything (testing mocks, not code)
- Snapshot tests for everything (brittle, meaningless)

Fix: "These tests mock too much. Write tests that exercise real behavior. Only mock external services (DB, API calls). Use in-memory alternatives where possible."

---

## Phase 8: Debugging with AI

### The Error Paste Pattern

**What Karpathy does:** Copy error, paste with no comment, AI usually fixes it.

**When it works:** Clear error messages, stack traces, type errors, syntax errors.

**When it doesn't (and what to do instead):**

| Situation | Better Prompt |
|-----------|--------------|
| Vague runtime error | "When I [action], [behavior] happens. Expected [expected]. Here's the relevant code: [paste]" |
| Silent failure | "This function returns [wrong result] for input [input]. Expected [expected]. Walk me through the logic step by step." |
| Intermittent bug | "This works sometimes but fails with [condition]. I think it's a [race condition/state issue/timing problem]. Here's the code:" |
| Build/config error | Paste full error + your config files. "Don't guess — check the config values against the docs." |
| AI broke something while fixing | "Stop. Let's go back. The original issue was [X]. You introduced a new bug: [Y]. Let's fix the original issue without changing [Z]." |

### The 3-Strike Rule

If AI can't fix something in 3 attempts:
1. **Stop.** Don't keep asking the same thing.
2. **Reframe.** Describe the behavior you want, not the error.
3. **Simplify.** Create a minimal reproduction case.
4. **Start fresh.** New session, clean context.
5. **Manual.** Sometimes you need to read the code yourself.

### Recovery Playbooks

**Spaghetti Code (AI made a mess)**
```
1. git stash (save current mess)
2. git checkout [last good commit]
3. Start a NEW AI session
4. Paste only the requirements, not the broken code
5. "Implement this from scratch following these patterns: [your conventions]"
```

**Recurring Bug (Fix breaks something else)**
```
1. Write a failing test for the bug
2. Write regression tests for the things that keep breaking
3. "Make ALL these tests pass. Don't modify the tests."
```

**Dependency Hell**
```
1. Check `package.json` / `requirements.txt` — AI sometimes adds conflicting deps
2. "List all dependencies you added and why each is needed"
3. Remove anything that duplicates existing functionality
4. Lock versions: "Pin all dependencies to exact versions"
```

**Context Exhaustion (AI forgot earlier instructions)**
```
1. Start a new session
2. Load rules file + key files
3. Summarize what's done and what remains
4. Continue with fresh context
```

---

## Phase 9: Production Graduation Checklist

Before ANY vibe-coded project goes to production:

### P0 — Security (Must fix)
- [ ] No hardcoded secrets (grep for API keys, passwords, tokens)
- [ ] Input validation on all user inputs (XSS, SQL injection, path traversal)
- [ ] Authentication checks on protected routes
- [ ] Authorization: users can only access their own data
- [ ] HTTPS enforced
- [ ] Dependencies: `npm audit` / `pip audit` — zero critical/high
- [ ] Rate limiting on public endpoints
- [ ] CORS configured (not `*` in production)
- [ ] Error messages don't leak internals (no stack traces to users)

### P1 — Performance (Should fix)
- [ ] Database queries have indexes for common filters
- [ ] No N+1 queries (check ORM query logs)
- [ ] Images optimized (WebP, lazy load)
- [ ] Bundle size reasonable (<200KB initial JS)
- [ ] Loading states for async operations
- [ ] Pagination for list endpoints (no unbounded queries)

### P2 — Reliability (Should fix)
- [ ] Error handling: try/catch on all async operations
- [ ] Graceful degradation when services are down
- [ ] Health check endpoint
- [ ] Logging (structured, not console.log)
- [ ] Environment config via env vars (not hardcoded)
- [ ] Database migrations (not raw SQL)
- [ ] Backup strategy for data

### P3 — Quality (Nice to have)
- [ ] Test coverage >80%
- [ ] TypeScript strict mode / type hints everywhere
- [ ] Linter configured and clean
- [ ] README with setup instructions
- [ ] CI pipeline runs tests on push

**AI-Assisted Hardening Prompt:**
> "Review this codebase for production readiness. Check against this list: [paste checklist]. For each item, tell me: pass/fail/not applicable, and what to fix if fail. Be specific — file names and line numbers."

---

## Phase 10: Advanced Patterns

### Parallel AI Sessions

Run multiple AI sessions simultaneously:
- **Session A**: Implementing backend API
- **Session B**: Building frontend components
- **Session C**: Writing tests

**Rules for parallel sessions:**
- Define interfaces/types FIRST (shared contract)
- Each session gets its own rules file section
- Merge via git (commit each session's work to a branch)
- Integration test after merging

### Pair Programming Patterns

**Navigator-Driver (you navigate, AI drives)**
> You: "We need to add pagination. The API should accept page and limit query params. Return items, total count, and hasNextPage."
> AI: [implements]
> You: "Good. Now add cursor-based pagination as an alternative. The cursor should be the last item's ID."
> AI: [implements]

**Ping-Pong (alternate implementing)**
> You: Write the test
> AI: Write the implementation
> You: Write the next test
> AI: Write the next implementation
> (TDD style — extremely effective)

**Rubber Duck (AI explains, you catch issues)**
> "Walk me through this code line by line. Explain what each function does, what could go wrong, and what assumptions you're making."
> (AI explains → you catch bad assumptions before they become bugs)

### Context Window Management

| Strategy | When | How |
|----------|------|-----|
| **Fresh start** | Every 15-20 turns | New session, reload rules + key files |
| **Summarize** | Before complex task | "Summarize what we've done. Then let's tackle [next thing]." |
| **File focus** | Large codebase | "Only look at src/services/auth.ts. Ignore everything else." |
| **Memory file** | Multi-session project | Keep PROGRESS.md with what's done/remaining |

### Git Workflow for Vibe Coding

```bash
# Before starting
git checkout -b feature/[name]
git status  # clean working tree

# During (commit often!)
git add -A && git commit -m "feat: [what AI just implemented]"
# Every 2-3 AI turns, commit. Your safety net.

# If things go wrong
git diff  # see what AI changed
git stash  # save mess
git checkout .  # nuclear option: discard all changes

# When done
git diff main..HEAD  # review ALL changes before merging
```

---

## Phase 11: Common Mistakes & How to Avoid Them

| # | Mistake | Consequence | Prevention |
|---|---------|-------------|------------|
| 1 | No rules file | AI reinvents conventions each session | Write rules file before first prompt |
| 2 | Prompting implementation before plan | Cascading wrong assumptions | Always: Research → Plan → Implement |
| 3 | Never reading AI's code | Hidden bugs, security holes, debt | Review at least critical paths |
| 4 | One giant prompt | AI loses focus, partial implementation | One task per prompt, sequential |
| 5 | Not committing frequently | Can't rollback when AI breaks things | Commit every 2-3 turns |
| 6 | Ignoring test failures | "It works on my machine" | Tests pass = done. Not before. |
| 7 | Letting AI add dependencies freely | Bloated bundle, version conflicts | "Don't add deps without asking" in rules |
| 8 | No production checklist | Ship security holes | Phase 9 checklist before deploy |
| 9 | Marathon AI sessions | Context degrades, AI "forgets" | Fresh session every 15-20 turns |
| 10 | Vibe coding auth/payments | Critical bugs in critical paths | Manual review for all security code |
| 11 | No types/schema | AI guesses data shapes differently each time | Define types FIRST, always |
| 12 | Trusting AI's "it works" | AI confidently ships broken code | Verify yourself. Run it. Test it. |
| 13 | Same prompt after 3 failures | AI stuck in a loop | Reframe, simplify, or do it manually |
| 14 | Mixing concerns in one session | Context pollution | One feature per session |
| 15 | No architecture guidance | AI creates inconsistent patterns | Document patterns in rules file |

---

## Phase 12: Weekly Effectiveness Tracking

Track your vibe coding quality over time:

```yaml
week_of: "YYYY-MM-DD"
sessions: [count]
features_shipped: [count]
bugs_introduced: [count]  # found post-ship
bugs_caught_in_review: [count]  # caught before ship
avg_prompts_per_feature: [count]
time_saved_estimate_hours: [number]
fresh_session_restarts: [count]

# Score yourself (1-5):
prompt_quality: [1-5]      # Are you using Level 4+ prompts?
review_discipline: [1-5]   # Are you reviewing critical code?
testing_rigor: [1-5]       # Are you testing before shipping?
architecture: [1-5]        # Is the codebase staying clean?
commit_frequency: [1-5]    # Are you committing every 2-3 turns?

total_score: [5-25]
```

| Score | Rating | Action |
|-------|--------|--------|
| 20-25 | Elite | You're a vibe coding conductor. Teach others. |
| 15-19 | Solid | Good habits. Focus on weakest dimension. |
| 10-14 | Learning | Review this guide weekly. Build the habits. |
| 5-9 | Risky | Slow down. More planning, more testing, more review. |

---

## The 10 Commandments of Vibe Coding

1. **Types first.** Define your data before writing logic.
2. **Rules file always.** No rules = no consistency.
3. **Plan before implement.** 5 minutes planning saves 5 hours debugging.
4. **One task per prompt.** Focus = quality.
5. **Commit after every win.** Git is your safety net.
6. **Test the critical path.** At minimum: happy path + one edge case.
7. **Fresh sessions.** Don't let context rot.
8. **Review security code.** Auth, payments, data access — always manual review.
9. **200-line rule.** If a change is bigger, break it down.
10. **Know when to stop vibing.** If AI can't fix it in 3 tries, change approach.

---

## Quick Reference Commands

```
"Read [files] and explain the architecture. Don't change anything."
"Write a plan for [feature]. List files to create/modify and changes in each."
"Implement only [specific thing]. Don't touch other files."
"Write tests first for [requirements]. Then implement to pass them."
"Review this for [security/performance/readability]. Be specific."
"This error occurs when [action]. Expected [behavior]. Here's the code: [paste]"
"Refactor [file] to [goal]. Same behavior. Don't add features."
"What dependencies did you add and why? Remove anything unnecessary."
"Walk me through this code. Explain assumptions and potential issues."
"Stop. The original issue was [X]. Let's start fresh with a minimal approach."
"Run all tests. If any fail, fix them without breaking other tests."
"Check this against the production checklist: [paste P0-P3 items]."
```

---

*Built by AfrexAI — the team that ships AI agents, not just AI prompts.*

---

## 中文说明

# Vibe Coding 精通指南

使用 AI 构建软件的完整体系 — 从零到生产。不是零散技巧，不是空谈理论，而是一套完整的可操作方法论。

**什么是 vibe coding？** 一种编程方式：你描述你想要什么，让 AI 生成代码。你通过结果来评估，而不是逐行阅读每一行代码。该术语由 Andrej Karpathy 提出（2025 年 2 月）。

**关键区分（Simon Willison）：** 如果你评审、测试并能解释代码 — 那是 AI 辅助的软件开发。Vibe coding 意味着在没有完全理解每个函数的情况下接受 AI 的输出。本技能涵盖这两种模式以及两者之间的过渡区间。

---

## 阶段 1：何时该 Vibe（决策矩阵）

开始之前，先对你的项目进行分类：

| 因素 | 适合 Vibe ✅ | 不要 Vibe ❌ |
|--------|---------|---------------|
| **风险** | 低（原型、内部、学习） | 高（支付、认证、合规） |
| **时间线** | 数小时到数天 | 数月以上 |
| **团队规模** | 单人或结对 | 有规范的大团队 |
| **领域知识** | 你理解该领域 | 陌生领域 |
| **可逆性** | 易于重写 | 后续难以更改 |
| **数据敏感性** | 公开/测试数据 | PII、财务、健康数据 |

**评分：** 统计 ✅ 项的数量。
- 5-6：全力 vibe 模式，快速发布。
- 3-4：带护栏地 vibe，评审关键路径。
- 1-2：AI 辅助开发，而非 vibe coding，全部评审。
- 0：自己写，或聘请懂该领域的人。

### Vibe Coding 成熟度等级

| 等级 | 描述 | 适用人群 |
|-------|-------------|-----|
| **L1 — 乘客** | 复制粘贴 AI 输出，祈祷它能跑 | 初学者 |
| **L2 — 领航员** | 用上下文引导 AI，发现明显错误 | 中级 |
| **L3 — 飞行员** | 做架构决策，AI 实现，你评审 | 有经验的开发者 |
| **L4 — 指挥家** | 协调多个 AI 会话、并行推进 | 高级用户 |

**目标：任何要上生产的内容，至少达到 L3。**

---

## 阶段 2：工具选择

### 主要工具矩阵

| 工具 | 最适合 | 上下文窗口 | 多文件 | 终端 | 成本 |
|------|----------|---------------|------------|----------|------|
| **Claude Code** | 全栈、复杂重构、CLI | 200K | 优秀 | 原生 | API 用量 |
| **Cursor** | 编辑器集成、快速迭代 | 128K | 良好 | 通过终端 | $20/mo + API |
| **Windsurf** | 对新手友好、引导式流程 | 128K | 良好 | 有限 | $10/mo + API |
| **GitHub Copilot** | 行内补全、小幅编辑 | 8-32K | 有限 | 无 | $10-19/mo |
| **Aider** | 感知 Git、开源、CLI | 不定 | 良好 | 原生 | 仅 API |
| **Cline (VS Code)** | VS Code 原生、计划模式 | 不定 | 良好 | 通过终端 | 仅 API |

### 多工具策略

组合使用工具：
1. **架构与规划** → Claude Code 或 Claude chat（上下文最大、推理最佳）
2. **实现** → Cursor 或 Claude Code（快速迭代、多文件编辑）
3. **快速修复与补全** → Copilot（行内、零摩擦）
4. **代码评审** → Claude chat（粘贴 diff，获得全面评审）

---

## 阶段 3：规则文件（你的持久化上下文）

规则文件让 AI 一次性学会你的约定。没有它们，每次会话都要从零开始。

### 通用规则文件模板

```markdown
# Project Rules

## Stack
- Language: [TypeScript/Python/Go/etc.]
- Framework: [Next.js/FastAPI/etc.]
- Database: [PostgreSQL/SQLite/etc.]
- Styling: [Tailwind/CSS Modules/etc.]
- Package manager: [pnpm/npm/poetry/etc.]

## Code Style
- Max function length: 50 lines
- Max file length: 300 lines
- One export per file (prefer)
- Use [const/let, never var] / [type hints always]
- Error handling: [explicit try/catch, never swallow errors]
- Naming: [camelCase functions, PascalCase components, UPPER_SNAKE constants]

## Architecture
- File structure: [describe or reference]
- API pattern: [REST/tRPC/GraphQL]
- State management: [Zustand/Redux/signals/etc.]
- Auth pattern: [JWT/session/OAuth provider]

## Testing
- Framework: [Vitest/Jest/Pytest/etc.]
- Minimum coverage: [80%/90%/etc.]
- Test file location: [co-located/__tests__/tests/]
- Run before committing: [command]

## Do NOT
- Do not use `any` type in TypeScript
- Do not install new dependencies without asking
- Do not modify database schema without migration
- Do not hardcode secrets, URLs, or config values
- Do not remove existing tests

## When Unsure
- Ask before making architectural decisions
- Show the plan before implementing changes >100 lines
- Flag security-adjacent code for manual review
```

### 放在哪里

| 工具 | 文件 | 备注 |
|------|------|-------|
| Claude Code | `CLAUDE.md` in repo root | 也会读取 .claude/ 目录 |
| Cursor | `.cursor/rules/*.mdc` | 支持通过 glob 进行条件规则 |
| Windsurf | `.windsurfrules` in repo root | 单个文件 |
| Aider | `.aider.conf.yml` + conventions in chat | YAML 配置 + 初始提示词 |
| 通用 | `AGENTS.md` or `CONVENTIONS.md` | 任何工具都可被告知读取它 |

### Cursor 条件规则（.mdc）

```markdown
---
description: React component standards
globs: src/components/**/*.tsx
alwaysApply: false
---

# Component Rules
- Functional components only (no class components)
- Props interface above component, named [Component]Props
- Use forwardRef for components that accept ref
- Co-locate styles in [component].module.css
- Co-locate tests in [component].test.tsx
- Export component as named export, not default
```

### 规则文件质量清单

- [ ] 已指定技术栈和版本
- [ ] 已定义文件/函数大小限制
- [ ] 已记录命名约定
- [ ] 含"Do NOT"小节，列出常见 AI 错误
- [ ] 测试期望明确
- [ ] 已描述或引用架构模式
- [ ] 已标记安全敏感区域
- [ ] 已声明依赖策略

---

## 阶段 4：面向代码的提示词工程

### 5 级提示词质量层级

**第 1 级 — 许愿（差）**
> "Build a todo app"

**第 2 级 — 请求（一般）**
> "Build a todo app with React and Tailwind"

**第 3 级 — 规格说明（好）**
> "Build a todo app: React 18, TypeScript, Tailwind. Features: add/edit/delete/toggle todos. Store in localStorage. Responsive. Under 200 lines total."

**第 4 级 — 简报（很好）**
> "Build a todo app. Here's the spec:
> - Stack: React 18 + TS + Tailwind + Vite
> - Features: CRUD todos, toggle complete, filter (all/active/done), persist to localStorage
> - Constraints: Single component file, under 200 lines, no external deps beyond stack
> - Done when: All features work, page refresh preserves state, mobile responsive
> - Start with the data types, then build up."

**第 5 级 — 契约（生产级）**
```yaml
task: Todo application
stack:
  runtime: React 18 + TypeScript strict
  styling: Tailwind CSS 3.x
  build: Vite 5
  test: Vitest + Testing Library
features:
  - CRUD operations on todos
  - Toggle completion status
  - Filter: all | active | completed
  - Bulk actions: complete all, clear completed
  - Persist to localStorage with versioned schema
constraints:
  - Max 3 component files
  - Max 200 lines per file
  - No external state management library
  - Keyboard accessible (tab, enter, escape)
  - Mobile responsive (min 320px)
acceptance:
  - All features functional
  - Page refresh preserves state
  - 90%+ test coverage
  - No TypeScript errors (strict mode)
  - Lighthouse accessibility score > 90
approach: Start with types/interfaces, then hooks, then components, then tests.
```

### 12 个经过验证的提示词模式

1. **搭脚手架**："Create the project structure with empty files and type definitions. Don't implement yet."
2. **增量式**："Implement only [specific function]. Don't touch other files."
3. **先解释后构建**："Explain how you'd architect this, then implement after I approve."
4. **测试先行**："Write the tests first based on these requirements. Then implement to make them pass."
5. **重构**："Refactor [file] to [goal]. Keep the same behavior. Don't add features."
6. **调试**：[粘贴错误] "This happens when [action]. Expected [behavior]. The relevant code is in [files]."
7. **评审**："Review this code for [security/performance/readability]. Be specific about issues and fixes."
8. **迁移**："Convert this from [old pattern] to [new pattern]. Show me the plan first."
9. **文档**："Add JSDoc/docstrings to all public functions in [file]. Include param types and examples."
10. **优化**："This function is slow with >10K items. Profile, identify bottleneck, optimize. Keep same API."
11. **并行会话**："Read [these files] and summarize the architecture. Don't change anything."
12. **恢复**："The codebase is in a broken state. [describe symptoms]. Help me understand what went wrong before we fix it."

### 反模式（不要这样提示）

| 反模式 | 为何失败 | 修正 |
|-------------|-------------|-----|
| "Build me an app" | 太模糊，AI 全靠猜 | 使用第 4 级以上的提示词 |
| "Fix it"（无上下文） | AI 不知道"it"指什么 | 粘贴错误 + 预期行为 |
| "Rewrite everything" | 摧毁可用代码，引入回归 | 增量重构 |
| "Make it better" | 主观，AI 随机修改 | 明确"better"的含义 |
| "Use best practices" | AI 的"最佳实践"可能不匹配你的技术栈 | 指明你想要的实践 |
| 多个不相关的请求 | 上下文串扰、实现不完整 | 每条提示词只做一件事 |
| 冗长的对话链 | 超过 10 轮后上下文劣化 | 开启全新会话 |

---

## 阶段 5：RPIV 工作流

**研究 → 计划 → 实现 → 验证（Research → Plan → Implement → Validate）**

### 步骤 1：研究（Research）
> "Read [files/docs/codebase]. Explain how [feature/module] works. Don't modify anything."

目的：加载上下文。在误解级联扩散前发现它。让 AI 把理解复述给你 — 如果解释是错的，实现也会是错的。

### 步骤 2：计划（Plan）
> "Based on your understanding, write a plan:
> 1. Which files you'll create/modify
> 2. What changes in each file
> 3. What order you'll implement
> 4. What could go wrong"

目的：在投入之前评审方案。修正一份计划的成本比调试级联的实现错误便宜 10 倍。

**计划评审清单：**
- [ ] 是否改动了它不该碰的文件？
- [ ] 改动顺序是否合理（类型 → 工具函数 → 组件 → 测试）？
- [ ] 是否缺少文件或步骤？
- [ ] 是否遵循现有模式？
- [ ] 是否标记了风险/未知项？

### 步骤 3：实现（Implement）
> "Proceed with the plan. Implement step by step. Stop after each file for me to verify."

**200 行规则：** 如果任何单个实现步骤的改动超过 200 行，进一步拆分。大改动 = 大 bug。

**检查点系统：**
- 每个文件之后：快速扫一遍明显问题
- 每个功能之后：运行测试
- 每个里程碑之后：手动测试 + 提交

### 步骤 4：验证（Validate）
> "Run the tests. Show me the output. If anything fails, explain why and fix it."

然后手动验证：
- [ ] 功能按规格说明工作
- [ ] 边界情况已处理（空状态、最大长度、特殊字符）
- [ ] 无控制台错误
- [ ] 移动端自适应（如果是 UI）
- [ ] 现有功能仍正常（回归检查）

---

## 阶段 6：面向 Vibe Coding 的架构

当你的架构清晰且一致时，AI 会生成更好的代码。

### 推荐的项目结构

```
project/
├── CLAUDE.md (or .cursorrules)     # AI rules
├── README.md                        # What this is
├── src/
│   ├── types/                       # Shared types (AI reads these first)
│   │   ├── index.ts
│   │   └── [domain].ts
│   ├── lib/                         # Pure utilities (no side effects)
│   │   ├── [utility].ts
│   │   └── [utility].test.ts
│   ├── services/                    # External integrations (DB, API, etc.)
│   │   ├── [service].ts
│   │   └── [service].test.ts
│   ├── components/ (or routes/)     # UI or route handlers
│   │   ├── [Component]/
│   │   │   ├── index.tsx
│   │   │   ├── [Component].test.tsx
│   │   │   └── [Component].module.css
│   └── app/                         # App entry, layout, config
├── tests/                           # Integration/E2E tests
├── scripts/                         # Build/deploy/utility scripts
└── docs/                            # Architecture decisions, API docs
```

### 对 Vibe 友好的模式

1. **类型先行。** 在做任何事之前先定义你的数据结构。AI 把这些当作契约使用。
2. **小文件。** 最多 300 行。AI 对小文件处理得更好 — 幻觉更少、diff 更干净。
3. **显式导入。** 不用桶式导出（index.ts 再导出）。AI 会被间接导入搞糊涂。
4. **测试就近放置。** `thing.ts` + `thing.test.ts` 并排放。测试就在旁边时，AI 才会写测试。
5. **配置集中一处。** 环境、特性开关、常量 — 放一个 AI 可引用的文件里。
6. **数据库 schema 即代码。** Drizzle/Prisma schema 文件 = AI 可读取的单一事实来源。

### Schema 优先设计

```typescript
// src/types/todo.ts — AI reads this and understands your domain
export interface Todo {
  id: string;          // UUID v4
  title: string;       // 1-200 chars, trimmed
  completed: boolean;  // default false
  createdAt: Date;
  updatedAt: Date;
}

export interface CreateTodoInput {
  title: string;       // Required, 1-200 chars
}

export interface UpdateTodoInput {
  title?: string;
  completed?: boolean;
}

// This is ALL AI needs to implement CRUD operations correctly.
```

---

## 阶段 7：Vibe 模式下的测试

### Vibe 测试金字塔

```
         /  E2E  \        ← 10% (critical user flows only)
        / Integration \    ← 30% (API endpoints, DB queries)
       /    Unit Tests  \  ← 60% (pure functions, utils, logic)
```

### 测试先行的 Vibe 模式

```
Prompt: "Write tests for a function that validates email addresses.
Requirements:
- Returns true for valid emails
- Returns false for empty string, missing @, missing domain
- Handles edge cases: plus addressing, subdomains, international domains
Write ONLY the tests. I'll implement after."
```

然后："Now implement the function to make all tests pass."

这一模式产出更好的代码，因为 AI 有了明确的验收标准。

### 测什么（最小可行测试）

| 类别 | 是否测试？ | 原因 |
|----------|-------|-----|
| 纯函数 | 总是 | 简单、价值高、能抓出逻辑 bug |
| 数据转换 | 总是 | 错误的转换会悄悄损坏数据 |
| API 端点 | 总是 | 契约验证 |
| UI 组件 | 有时 | 测行为，而非实现 |
| 数据库查询 | 有时 | 测复杂查询，跳过简单 CRUD |
| 配置/环境加载 | 很少 | 测一次，之后信任 |
| 第三方封装 | 很少 | 测集成，而非他们的代码 |

### AI 测试出错的迹象

糟糕的 AI 测试的信号：
- 测的是实现而非行为的测试
- 对任何输入都通过的测试（总是返回 true）
- mock 了所有东西的测试（测的是 mock，而非代码）
- 对所有东西都用快照测试（脆弱、无意义）

修正："These tests mock too much. Write tests that exercise real behavior. Only mock external services (DB, API calls). Use in-memory alternatives where possible."

---

## 阶段 8：与 AI 一起调试

### 错误粘贴模式

**Karpathy 的做法：** 复制错误，不加任何说明地粘贴，AI 通常就能修好。

**何时奏效：** 清晰的错误信息、堆栈跟踪、类型错误、语法错误。

**何时不奏效（以及该改用什么）：**

| 情形 | 更好的提示词 |
|-----------|--------------|
| 模糊的运行时错误 | "When I [action], [behavior] happens. Expected [expected]. Here's the relevant code: [paste]" |
| 静默失败 | "This function returns [wrong result] for input [input]. Expected [expected]. Walk me through the logic step by step." |
| 间歇性 bug | "This works sometimes but fails with [condition]. I think it's a [race condition/state issue/timing problem]. Here's the code:" |
| 构建/配置错误 | 粘贴完整错误 + 你的配置文件。"Don't guess — check the config values against the docs." |
| AI 修复时弄坏了东西 | "Stop. Let's go back. The original issue was [X]. You introduced a new bug: [Y]. Let's fix the original issue without changing [Z]." |

### 3 次出局规则

如果 AI 在 3 次尝试内修不好某个问题：
1. **停下。** 别再问同一件事。
2. **重新表述。** 描述你想要的行为，而不是错误。
3. **简化。** 创建一个最小复现案例。
4. **重新开始。** 新会话，干净的上下文。
5. **手动。** 有时你需要自己读代码。

### 恢复手册

**意大利面代码（AI 弄得一团糟）**
```
1. git stash (save current mess)
2. git checkout [last good commit]
3. Start a NEW AI session
4. Paste only the requirements, not the broken code
5. "Implement this from scratch following these patterns: [your conventions]"
```

**反复出现的 bug（修了一个又坏一个）**
```
1. Write a failing test for the bug
2. Write regression tests for the things that keep breaking
3. "Make ALL these tests pass. Don't modify the tests."
```

**依赖地狱**
```
1. Check `package.json` / `requirements.txt` — AI sometimes adds conflicting deps
2. "List all dependencies you added and why each is needed"
3. Remove anything that duplicates existing functionality
4. Lock versions: "Pin all dependencies to exact versions"
```

**上下文耗尽（AI 忘了早先的指令）**
```
1. Start a new session
2. Load rules file + key files
3. Summarize what's done and what remains
4. Continue with fresh context
```

---

## 阶段 9：生产准入检查清单

任何 vibe 编写的项目上生产之前：

### P0 — 安全（必须修）
- [ ] 无硬编码密钥（grep 查找 API key、密码、token）
- [ ] 对所有用户输入做输入校验（XSS、SQL 注入、路径遍历）
- [ ] 受保护路由上的认证检查
- [ ] 授权：用户只能访问自己的数据
- [ ] 强制 HTTPS
- [ ] 依赖：`npm audit` / `pip audit` — 零 critical/high
- [ ] 公开端点上的限流
- [ ] CORS 已配置（生产环境不用 `*`）
- [ ] 错误信息不泄露内部细节（不向用户暴露堆栈跟踪）

### P1 — 性能（应当修）
- [ ] 数据库查询对常用筛选项有索引
- [ ] 无 N+1 查询（检查 ORM 查询日志）
- [ ] 图片已优化（WebP、懒加载）
- [ ] 包体积合理（初始 JS < 200KB）
- [ ] 异步操作有加载状态
- [ ] 列表端点有分页（无无界查询）

### P2 — 可靠性（应当修）
- [ ] 错误处理：所有异步操作都有 try/catch
- [ ] 服务宕机时优雅降级
- [ ] 健康检查端点
- [ ] 日志（结构化，而非 console.log）
- [ ] 通过环境变量做环境配置（而非硬编码）
- [ ] 数据库迁移（而非裸 SQL）
- [ ] 数据备份策略

### P3 — 质量（锦上添花）
- [ ] 测试覆盖率 >80%
- [ ] TypeScript 严格模式 / 处处类型注解
- [ ] Linter 已配置且无问题
- [ ] README 含搭建说明
- [ ] CI 流水线在推送时运行测试

**AI 辅助加固提示词：**
> "Review this codebase for production readiness. Check against this list: [paste checklist]. For each item, tell me: pass/fail/not applicable, and what to fix if fail. Be specific — file names and line numbers."

---

## 阶段 10：进阶模式

### 并行 AI 会话

同时运行多个 AI 会话：
- **会话 A**：实现后端 API
- **会话 B**：构建前端组件
- **会话 C**：编写测试

**并行会话规则：**
- 先定义接口/类型（共享契约）
- 每个会话拥有自己的规则文件章节
- 通过 git 合并（把每个会话的工作提交到一个分支）
- 合并后做集成测试

### 结对编程模式

**领航员-驾驶员（你领航，AI 驾驶）**
> 你："We need to add pagination. The API should accept page and limit query params. Return items, total count, and hasNextPage."
> AI：[实现]
> 你："Good. Now add cursor-based pagination as an alternative. The cursor should be the last item's ID."
> AI：[实现]

**乒乓（轮流实现）**
> 你：写测试
> AI：写实现
> 你：写下一个测试
> AI：写下一个实现
> （TDD 风格 — 极其高效）

**橡皮鸭（AI 解释，你发现问题）**
> "Walk me through this code line by line. Explain what each function does, what could go wrong, and what assumptions you're making."
> （AI 解释 → 你在坏假设变成 bug 之前发现它们）

### 上下文窗口管理

| 策略 | 何时 | 怎么做 |
|----------|------|-----|
| **重新开始** | 每 15-20 轮 | 新会话，重新加载规则 + 关键文件 |
| **总结** | 复杂任务之前 | "Summarize what we've done. Then let's tackle [next thing]." |
| **聚焦文件** | 大型代码库 | "Only look at src/services/auth.ts. Ignore everything else." |
| **记忆文件** | 跨会话项目 | 保留 PROGRESS.md，记录已完成/待办 |

### Vibe Coding 的 Git 工作流

```bash
# Before starting
git checkout -b feature/[name]
git status  # clean working tree

# During (commit often!)
git add -A && git commit -m "feat: [what AI just implemented]"
# Every 2-3 AI turns, commit. Your safety net.

# If things go wrong
git diff  # see what AI changed
git stash  # save mess
git checkout .  # nuclear option: discard all changes

# When done
git diff main..HEAD  # review ALL changes before merging
```

---

## 阶段 11：常见错误及如何避免

| # | 错误 | 后果 | 预防 |
|---|---------|-------------|------------|
| 1 | 没有规则文件 | AI 每个会话都重新发明约定 | 在第一条提示词之前写好规则文件 |
| 2 | 计划之前就提示实现 | 级联的错误假设 | 始终：研究 → 计划 → 实现 |
| 3 | 从不阅读 AI 的代码 | 隐藏 bug、安全漏洞、技术债 | 至少评审关键路径 |
| 4 | 一条巨型提示词 | AI 失焦、实现不完整 | 每条提示词一个任务，顺序进行 |
| 5 | 不频繁提交 | AI 弄坏东西时无法回滚 | 每 2-3 轮提交一次 |
| 6 | 忽视测试失败 | "在我机器上能跑" | 测试通过 = 完成。在此之前都不算。 |
| 7 | 放任 AI 随意添加依赖 | 包臃肿、版本冲突 | 规则里写"Don't add deps without asking" |
| 8 | 没有生产检查清单 | 把安全漏洞发布出去 | 部署前过一遍阶段 9 清单 |
| 9 | 马拉松式 AI 会话 | 上下文劣化，AI"遗忘" | 每 15-20 轮开新会话 |
| 10 | Vibe 编写认证/支付 | 关键路径出关键 bug | 所有安全代码人工评审 |
| 11 | 没有类型/schema | AI 每次都猜出不同的数据结构 | 始终先定义类型 |
| 12 | 相信 AI 说的"能跑" | AI 自信地发布坏掉的代码 | 自己验证。运行它。测试它。 |
| 13 | 3 次失败后还用同一提示词 | AI 困在循环里 | 重新表述、简化，或手动来做 |
| 14 | 一个会话里混合多个关注点 | 上下文污染 | 每个会话一个功能 |
| 15 | 没有架构指引 | AI 创造不一致的模式 | 在规则文件中记录模式 |

---

## 阶段 12：每周效能跟踪

随时间跟踪你的 vibe coding 质量：

```yaml
week_of: "YYYY-MM-DD"
sessions: [count]
features_shipped: [count]
bugs_introduced: [count]  # found post-ship
bugs_caught_in_review: [count]  # caught before ship
avg_prompts_per_feature: [count]
time_saved_estimate_hours: [number]
fresh_session_restarts: [count]

# Score yourself (1-5):
prompt_quality: [1-5]      # Are you using Level 4+ prompts?
review_discipline: [1-5]   # Are you reviewing critical code?
testing_rigor: [1-5]       # Are you testing before shipping?
architecture: [1-5]        # Is the codebase staying clean?
commit_frequency: [1-5]    # Are you committing every 2-3 turns?

total_score: [5-25]
```

| 得分 | 评级 | 行动 |
|-------|--------|--------|
| 20-25 | 精英 | 你是 vibe coding 指挥家。去教别人。 |
| 15-19 | 扎实 | 习惯良好。聚焦最弱的维度。 |
| 10-14 | 学习中 | 每周复习本指南。养成习惯。 |
| 5-9 | 有风险 | 慢下来。多规划、多测试、多评审。 |

---

## Vibe Coding 十诫

1. **类型先行。** 在写逻辑前先定义你的数据。
2. **永远要规则文件。** 没有规则 = 没有一致性。
3. **先计划再实现。** 5 分钟规划省下 5 小时调试。
4. **每条提示词一个任务。** 专注 = 质量。
5. **每次成功后提交。** Git 是你的安全网。
6. **测试关键路径。** 至少：正常路径 + 一个边界情况。
7. **保持会话新鲜。** 别让上下文腐烂。
8. **评审安全代码。** 认证、支付、数据访问 — 始终人工评审。
9. **200 行规则。** 改动更大就拆分。
10. **知道何时停止 vibe。** 如果 AI 三次都修不好，换个方法。

---

## 快速参考命令

```
"Read [files] and explain the architecture. Don't change anything."
"Write a plan for [feature]. List files to create/modify and changes in each."
"Implement only [specific thing]. Don't touch other files."
"Write tests first for [requirements]. Then implement to pass them."
"Review this for [security/performance/readability]. Be specific."
"This error occurs when [action]. Expected [behavior]. Here's the code: [paste]"
"Refactor [file] to [goal]. Same behavior. Don't add features."
"What dependencies did you add and why? Remove anything unnecessary."
"Walk me through this code. Explain assumptions and potential issues."
"Stop. The original issue was [X]. Let's start fresh with a minimal approach."
"Run all tests. If any fail, fix them without breaking other tests."
"Check this against the production checklist: [paste P0-P3 items]."
```

---

*Built by AfrexAI — the team that ships AI agents, not just AI prompts.*
