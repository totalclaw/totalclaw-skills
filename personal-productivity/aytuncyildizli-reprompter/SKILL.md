---
name: reprompter
description: |
  将杂乱的提示转变为结构良好、有效的提示（单代理或多代理）。
  使用时间：“重新提示”、“重新提示此”、“清理此提示”、“构建我的提示”、需要 XML 标签和最佳实践的粗文本、“重新提示者团队”、“重新提示接收”、“高质量运行”、“智能运行”、“智能代理”、多代理任务、审计、并行工作、任何发送给代理团队的内容。
  不要使用以下情况：简单的问答、纯粹的聊天、仅立即执行的任务。有关详细信息，请参阅“何时不要使用”部分。
  输出：结构化 XML/Markdown 提示、质量得分（之前/之后）、可选团队简介 + 每个代理子提示、代理团队输出文件。
  成功标准：单模质量评分≥7/10； Repromptception 每个代理提示质量得分 8+/10；所有必需的部分都存在、可操作且具体。
description_en: >-
  Turn messy prompts into well-structured, effective prompts (single-agent or multi-agent). Use for: "reprompt", "reprompt this", "clean up this prompt", "build my prompt", rough text needing XML tags and best practices, "reprompter team", "reprompt intake", "high-quality run", "smart run", "smart agent", multi-agent tasks, audits, parallel work, anything sent to an agent team. Do not use for: simple Q&A, pure chat, or tasks that are just immediate execution. See the "When not to use" section for details. Output: structured XML/Markdown prompt, quality score (before/after), optional team brief + per-agent sub-prompts, agent team output files. Success criteria: single-mode quality score ≥7/10; Repromptception per-agent prompt quality score 8+/10; all required sections present, actionable, and specific.
description_ar: >-
  حوّل المطالبات الفوضوية إلى مطالبات فعّالة ومنظمة (وكيل واحد أو عدة وكلاء). استخدمه عند: "أعد صياغة المطالبة"، "أعد صياغة هذه"، "نظّف هذه المطالبة"، "ابنِ مطالبتي"، النصوص الخام التي تحتاج إلى وسوم XML وأفضل الممارسات، "فريق إعادة الصياغة"، "استقبال إعادة الصياغة"، "تشغيل عالي الجودة"، "تشغيل ذكي"، "وكيل ذكي"، مهام متعددة الوكلاء، التدقيق، العمل المتوازي، أي شيء يُرسل إلى فريق وكلاء. لا تستخدمه في: الأسئلة والأجوبة البسيطة، الدردشة البحتة، المهام التي تُنفّذ فورًا فقط. راجع قسم "متى لا تستخدم" للتفاصيل. المخرجات: مطالبة منظمة بصيغة XML/Markdown، درجة الجودة (قبل/بعد)، ملف تعريف الفريق الاختياري + مطالبة فرعية لكل وكيل، ملف مخرجات فريق الوكلاء. معايير النجاح: درجة جودة النموذج الواحد ≥7/10؛ درجة جودة كل مطالبة وكيل في Repromptception 8+/10؛ جميع الأقسام المطلوبة موجودة وقابلة للتنفيذ ومحددة.
description_ms: "Menukar gesaan yang bersepah menjadi gesaan berstruktur dan berkesan (ejen tunggal atau berbilang ejen). Penggunaan masa: 'reprompt', 'reprompt ini', 'bersihkan gesaan ini', 'bina gesaan saya', teks tebal yang memerlukan tag XML dan amalan terbaik, 'pasukan reprompter', 'terima reprompt', 'larian berkualiti tinggi', 'larian pintar', 'ejen pintar', tugasan berbilang ejen, audit, kerja selari, apa-apa yang dihantar kepada pasukan ejen. Jangan gunakan untuk: soal jawab mudah, perbualan semata-mata, tugasan yang hanya perlu dilaksanakan serta-merta. Untuk maklumat lanjut, rujuk bahagian 'Bila tidak boleh digunakan'. Output: gesaan XML/Markdown berstruktur, skor kualiti (sebelum/selepas), profil pasukan pilihan + sub-gesaan setiap ejen, fail output pasukan ejen. Kriteria kejayaan: skor kualiti mod tunggal ≥7/10; skor kualiti setiap gesaan ejen Repromptception 8+/10; semua bahagian yang diperlukan hadir, boleh dilaksanakan dan khusus."
description_vi: >-
  Chuyển đổi các prompt lộn xộn thành prompt có cấu trúc tốt, hiệu quả (một tác nhân hoặc nhiều tác nhân). Cách dùng: "re-prompt", "re-prompt cái này", "dọn dẹp prompt này", "xây dựng prompt của tôi", văn bản thô cần thẻ XML và thực hành tốt nhất, "đội re-prompter", "nhận re-prompt", "chạy chất lượng cao", "chạy thông minh", "tác nhân thông minh", tác vụ đa tác nhân, kiểm toán, công việc song song, bất cứ thứ gì gửi đến đội tác nhân. Không dùng cho: hỏi đáp đơn giản, trò chuyện thuần túy, tác vụ chỉ thực thi ngay lập tức. Xem phần "Khi nào không nên dùng" để biết chi tiết. Đầu ra: prompt XML/Markdown có cấu trúc, điểm chất lượng (trước/sau), hồ sơ đội tùy chọn + prompt con cho mỗi tác nhân, tệp đầu ra của đội tác nhân. Tiêu chí thành công: điểm chất lượng một mô hình ≥7/10; điểm chất lượng mỗi prompt tác nhân của Repromptception 8+/10; tất cả các phần bắt buộc đều có mặt, có thể hành động và cụ thể.
compatibility: |
  Single mode works on all Claude surfaces (Claude.ai, Claude Code, API).
  Repromptception mode requires Claude Code with tmux and CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1.
metadata:
  author: AytuncYildizli
  version: 7.0.0
---

# RePrompter v7.0

> **Your prompt sucks. Let's fix that.** Single prompts or full agent teams — one skill, two modes.

---

## Two Modes

| Mode | Trigger | What happens |
|------|---------|-------------|
| **Single** | "reprompt this", "clean up this prompt" | Interview → structured prompt → score |
| **Repromptception** | "reprompter teams", "repromptception", "run with quality", "smart run", "smart agents" | Plan team → reprompt each agent → tmux Agent Teams → evaluate → retry |

Auto-detection: if task mentions 2+ systems, "audit", or "parallel" → ask: "This looks like a multi-agent task. Want to use Repromptception mode?"

Definition — **2+ systems** means at least two distinct technical domains that can be worked independently. Examples: frontend + backend, API + database, mobile app + backend, infrastructure + application code, security audit + cost audit.

## Don't Use When

- User wants a simple direct answer (no prompt generation needed)
- User wants casual chat/conversation
- Task is immediate execution-only with no reprompting step
- Scope does not involve prompt design, structure, or orchestration

> Clarification: RePrompter **does** support code-related tasks (feature, bugfix, API, refactor) by generating better prompts. It does **not** directly apply code changes in Single mode. Direct code execution belongs to coding-agent unless Repromptception execution mode is explicitly requested.

---

## Mode 1: Single Prompt

### Process

1. **Receive raw input**
2. **Input guard** — if input is empty, a single word with no verb, or clearly not a task → ask the user to describe what they want to accomplish
   - Reject examples: "hi", "thanks", "lol", "what's up", "good morning", random emoji-only input
   - Accept examples: "fix login bug", "write API tests", "improve this prompt"
3. **Quick Mode gate** — under 20 words, single action, no complexity indicators → generate immediately
4. **Smart Interview** — use `AskUserQuestion` with clickable options (2-5 questions max)
5. **Generate + Score** — apply template, show before/after quality metrics

### ⚠️ MUST GENERATE AFTER INTERVIEW

After interview completes, IMMEDIATELY:
1. Select template based on task type
2. Generate the full polished prompt
3. Show quality score (before/after table)
4. Ask if user wants to execute or copy

```
❌ WRONG: Ask interview questions → stop
✅ RIGHT: Ask interview questions → generate prompt → show score → offer to execute
```

### Interview Questions

Ask via `AskUserQuestion`. **Max 5 questions total.**

**Standard questions** (priority order — drop lower ones if task-specific questions are needed):
1. Task type: Build Feature / Fix Bug / Refactor / Write Tests / API Work / UI / Security / Docs / Content / Research / Multi-Agent
   - If user selects **Multi-Agent** while currently in **Single mode**, immediately transition to **Repromptception Phase 1 (Team Plan)** and confirm team execution mode (Parallel vs Sequential).
2. Execution mode: Single Agent / Team (Parallel) / Team (Sequential) / Let RePrompter decide
3. Motivation: User-facing / Internal tooling / Bug fix / Exploration / Skip *(drop first if space needed)*
4. Output format: XML Tags / Markdown / Plain Text / JSON *(drop first if space needed)*

**Task-specific questions** (MANDATORY for compound prompts — replace lower-priority standard questions):
- Extract keywords from prompt → generate relevant follow-up options
- Example: prompt mentions "telegram" → ask about alert type, interactivity, delivery
- **Vague prompt fallback:** if input has no extractable keywords (e.g., "make it better"), ask open-ended: "What are you working on?" and "What's the goal?" before proceeding

### Auto-Detect Complexity

| Signal | Suggested mode |
|--------|---------------|
| 2+ distinct systems (e.g., frontend + backend, API + DB, mobile + backend) | Team (Parallel) |
| Pipeline (fetch → transform → deploy) | Team (Sequential) |
| Single file/component | Single Agent |
| "audit", "review", "analyze" across areas | Team (Parallel) |

### Quick Mode

Enable when ALL true:
- < 20 words (excluding code blocks)
- Exactly 1 action verb from: add, fix, remove, rename, move, delete, update, create, implement, write, change, configure, test, run
- Single target (one file, component, or identifier)
- No conjunctions (and, or, plus, also)
- No vague modifiers (better, improved, some, maybe, kind of)

**Force interview if ANY present:** compound tasks ("and", "plus"), state management ("track", "sync"), vague modifiers ("better", "improved"), integration work ("connect", "combine", "sync"), broad scope nouns after any action verb, ambiguous pronouns ("it", "this", "that" without clear referent).

### Task Types & Templates

Detect task type from input. Each type has a dedicated template in `docs/references/`:

| Type | Template | Use when |
|------|----------|----------|
| Feature | `feature-template.md` | New functionality (default fallback) |
| Bugfix | `bugfix-template.md` | Debug + fix |
| Refactor | `refactor-template.md` | Structural cleanup |
| Testing | `testing-template.md` | Test writing |
| API | `api-template.md` | Endpoint/API work |
| UI | `ui-template.md` | UI components |
| Security | `security-template.md` | Security audit/hardening |
| Docs | `docs-template.md` | Documentation |
| Content | `content-template.md` | Blog posts, articles, marketing copy |
| Research | `research-template.md` | Analysis/exploration |
| Multi-Agent | `swarm-template.md` | Multi-agent coordination |
| Team Brief | `team-brief-template.md` | Team orchestration brief |

**Priority** (most specific wins): api > security > ui > testing > bugfix > refactor > content > docs > research > feature. For multi-agent tasks, use `swarm-template` for the team brief and the type-specific template for each agent's sub-prompt.

**How it works:** Read the matching template from `docs/references/{type}-template.md`, then fill it with task-specific context. Templates are NOT loaded into context by default — only read on demand when generating a prompt. If the template file is not found, fall back to the Base XML Structure below.

> To add a new task type: create `docs/references/{type}-template.md` following the XML structure below, then add it to the table above.

### Base XML Structure

All templates follow this core structure (8 required tags). Use as fallback if no specific template matches:

Exception: `team-brief-template.md` uses Markdown format for orchestration briefs. This is intentional — see template header for rationale.

```xml
<role>{Expert role matching task type and domain}</role>

<context>
- Working environment, frameworks, tools
- Available resources, current state
</context>

<task>{Clear, unambiguous single-sentence task}</task>

<motivation>{Why this matters — priority, impact}</motivation>

<requirements>
- {Specific, measurable requirement 1}
- {At least 3-5 requirements}
</requirements>

<constraints>
- {What NOT to do}
- {Boundaries and limits}
</constraints>

<output_format>{Expected format, structure, length}</output_format>

<success_criteria>
- {Testable condition 1}
- {Measurable outcome 2}
</success_criteria>
```

### Project Context Detection

Auto-detect tech stack from current working directory ONLY:
- Scan `package.json`, `tsconfig.json`, `prisma/schema.prisma`, etc.
- Session-scoped — different directory = fresh context
- Opt out with "no context", "generic", or "manual context"
- Never scan parent directories or carry context between sessions

---

## Mode 2: Repromptception (Agent Teams)

### TL;DR

```
Raw task in → quality output out. Every agent gets a reprompted prompt.

Phase 1: Score raw prompt, plan team, define roles (YOU do this, ~30s)
Phase 2: Write XML-structured prompt per agent (YOU do this, ~2min)
Phase 3: Launch tmux Agent Teams (AUTOMATED)
Phase 4: Read results, score, retry if needed (YOU do this)
```

**Key insight:** The reprompt phase costs ZERO extra tokens — YOU write the prompts, not another AI.

### Phase 1: Team Plan (~30 seconds)

1. **Score raw prompt** (1-10): Clarity, Specificity, Structure, Constraints, Decomposition
   - Phase 1 uses 5 quick-assessment dimensions. The full 6-dimension scoring (adding Verifiability) is used in Phase 4 evaluation.
2. **Pick mode:** parallel (independent agents) or sequential (pipeline with dependencies)
3. **Define team:** 2-5 agents max, each owns ONE domain, no overlap
4. **Write team brief** to `/tmp/rpt-brief-{taskname}.md` (use unique tasknames to avoid collisions between concurrent runs)

### Phase 2: Repromptception (~2 minutes)

For EACH agent:
1. Pick the best-matching template from `docs/references/` (or use base XML structure)
2. Read it, then apply these **per-agent adaptations**:

- `<role>`: Specific expert title for THIS agent's domain
- `<context>`: Add exact file paths (verified with `ls`), what OTHER agents handle (boundary awareness)
- `<requirements>`: At least 5 specific, independently verifiable requirements
- `<constraints>`: Scope boundary with other agents, read-only vs write, file/directory boundaries
- `<output_format>`: Exact path `/tmp/rpt-{taskname}-{agent-domain}.md`, required sections
- `<success_criteria>`: Minimum N findings, file:line references, no hallucinated paths

**Score each prompt — target 8+/10.** If under 8, add more context/constraints.

Write all to `/tmp/rpt-agent-prompts-{taskname}.md`

### Phase 3: Execute (tmux Agent Teams)

```bash
# 1. Start Claude Code with Agent Teams
tmux new-session -d -s {session} "cd /path/to/workdir && CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1 claude --model opus"
# placeholders:
# - {session}: unique tmux session name (example: rpt-auth-audit)
# - /path/to/workdir: absolute repository path for the target project (example: /tmp/reprompter-check)

# 2. Wait for startup
sleep 12

# 3. Send prompt — MUST use -l (literal), Enter SEPARATE
# IMPORTANT: Include POLLING RULES to prevent lead TaskList loop bug
tmux send-keys -t {session} -l 'Create an agent team with N teammates. CRITICAL: Use model opus for ALL tasks.

POLLING RULES — YOU MUST FOLLOW THESE:
- After sending tasks, poll TaskList at most 10 times
- If ALL tasks show "done" status, IMMEDIATELY stop polling
- After 3 consecutive TaskList calls showing the same status, STOP polling regardless
- Once you stop polling: read the output files, then write synthesis
- DO NOT call TaskList more than 20 times total under any circumstances

Teammate 1 (ROLE): TASK. Write output to /tmp/rpt-{taskname}-{domain}.md. ... After all complete, synthesize into /tmp/rpt-{taskname}-final.md'
sleep 0.5
tmux send-keys -t {session} Enter

# 4. Monitor (poll every 15-30s)
tmux capture-pane -t {session} -p -S -100

# 5. Verify outputs
ls -la /tmp/rpt-{taskname}-*.md

# 6. Cleanup
tmux kill-session -t {session}
```

#### Critical tmux Rules

⚠️ **WARNING: Default teammate model is HAIKU unless explicitly overridden. Always set `--model opus` in both CLI launch command and team prompt.**

| Rule | Why |
|------|-----|
| Always `send-keys -l` (literal flag) | Without it, special chars break |
| Enter sent SEPARATELY | Combined fails for multiline |
| sleep 0.5 between text and Enter | Buffer processing time |
| sleep 12 after session start | Claude Code init time |
| `--model opus` in CLI AND prompt | Default teammate = HAIKU |
| Each agent writes own file | Prevents file conflicts |
| Unique taskname per run | Prevents collisions between concurrent sessions |

### Phase 4: Evaluate + Retry

1. Read each agent's report
2. Score against success criteria from Phase 2:
   - 8+/10 → ACCEPT
   - 4-6/10 → RETRY with delta prompt (tell them what's missing)
   - < 4/10 → RETRY with full rewrite
   
   **Accept checklist** (use alongside score — all must pass):
   - [ ] All required output sections present
   - [ ] Requirements from Phase 2 independently verifiable
   - [ ] No hallucinated file paths or line numbers
   - [ ] Scope boundaries respected (no overlap with other agents)
3. Max 2 retries (3 total attempts)
4. Deliver final report to user

**Delta prompt pattern:**
```
Previous attempt scored 5/10.
✅ Good: Sections 1-3 complete
❌ Missing: Section 4 empty, line references wrong
This retry: Focus on gaps. Verify all line numbers.
```

### Expected Cost & Time

| Team size | Time | Cost |
|-----------|------|------|
| 2 agents | ~5-8 min | ~$1-2 |
| 3 agents | ~8-12 min | ~$2-3 |
| 4 agents | ~10-15 min | ~$2-4 |

Estimates cover Phase 3 (execution) only. Add ~3 minutes for Phases 1-2 and ~5-8 minutes per retry. Each agent uses ~25-70% of their 200K token context window.

### Fallback: sessions_spawn (OpenClaw only)

When tmux/Claude Code is unavailable but running inside OpenClaw:
```
sessions_spawn(task: "<per-agent prompt>", model: "opus", label: "rpt-{role}")
```
Note: `sessions_spawn` is an OpenClaw-specific tool. Not available in standalone Claude Code.

**No tmux or OpenClaw?** Run agents sequentially: execute each agent's prompt one at a time in the same Claude Code session. Slower but works everywhere.

---

## Quality Scoring

**Always show before/after metrics:**

| Dimension | Weight | Criteria |
|-----------|--------|----------|
| Clarity | 20% | Task unambiguous? |
| Specificity | 20% | Requirements concrete? |
| Structure | 15% | Proper sections, logical flow? |
| Constraints | 15% | Boundaries defined? |
| Verifiability | 15% | Success measurable? |
| Decomposition | 15% | Work split cleanly? (Score 10 if task is correctly atomic) |

```markdown
| Dimension | Before | After | Change |
|-----------|--------|-------|--------|
| Clarity | 3/10 | 9/10 | +200% |
| Specificity | 2/10 | 8/10 | +300% |
| Structure | 1/10 | 10/10 | +900% |
| Constraints | 0/10 | 7/10 | new |
| Verifiability | 2/10 | 8/10 | +300% |
| Decomposition | 0/10 | 8/10 | new |
| **Overall** | **1.45/10** | **8.35/10** | **+476%** |
```

> **Bias note:** Scores are self-assessed. Treat as directional indicators, not absolutes.

---

## Closed-Loop Quality (v6.0+)

For both modes, RePrompter supports post-execution evaluation:

1. **IMPROVE** — Score raw → generate structured prompt
2. **EXECUTE** — **Repromptception mode only**: route to agent(s), collect output. **Single mode does not execute code/commands; it only generates prompts.**
3. **EVALUATE** — Score output/prompt against success criteria (0-10)
4. **RETRY** — Thresholds: Single mode retry if score < 7; Repromptception retry if score < 8. Max 2 retries.

---

## Advanced Features

### Reasoning-Friendly Prompting (Claude 4.x)
Prompts should be less prescriptive about HOW. Focus on WHAT — clear task, requirements, constraints, success criteria. Let the model's own reasoning handle execution strategy.

**Example:** Instead of "Step 1: read the file, Step 2: extract the function" → "Extract the authentication logic from auth.ts into a reusable middleware. Requirements: ..."

### Response Prefilling (API only)
Prefill assistant response start to enforce format:
- `{` → forces JSON output
- `## Analysis` → skips preamble, starts with content
- `| Column |` → forces table format

### Context Engineering
Generated prompts should COMPLEMENT runtime context (CLAUDE.md, skills, MCP tools), not duplicate it. Before generating:
1. Check what context is already loaded (project files, skills, MCP servers)
2. Reference existing context: "Using the project structure from CLAUDE.md..."
3. Add ONLY what's missing — avoid restating what the model already knows

### Token Budget
Keep generated prompts under ~2K tokens for single mode, ~1K per agent for Repromptception. Longer prompts waste context window without improving quality. If a prompt exceeds budget, split into phases or move detail into constraints.

### Uncertainty Handling
Always include explicit permission for the model to express uncertainty rather than fabricate:
- Add to constraints: "If unsure about any requirement, ask for clarification rather than assuming"
- For research tasks: "Clearly label confidence levels (high/medium/low) for each finding"
- For code tasks: "Flag any assumptions about the codebase with TODO comments"

---

## Settings (for Repromptception mode)

> Note: `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS` is an experimental flag that may change in future Claude Code versions. Check [Claude Code docs](https://docs.anthropic.com/en/docs/claude-code) for current status.

In `~/.claude/settings.json`:
```json
{
  "env": {
    "CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1"
  },
  "preferences": {
    "teammateMode": "tmux",
    "model": "opus"
  }
}
```

| Setting | Values | Effect |
|---------|--------|--------|
| `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS` | `"1"` | Enables agent team spawning |
| `teammateMode` | `"tmux"` / `"default"` | `tmux`: each teammate gets a visible split pane. `default`: teammates run in background |
| `model` | `"opus"` / `"sonnet"` | Teammates default to Haiku. Always set `model: opus` explicitly in your prompt — do not rely on runtime defaults. |

---

## Proven Results

### Single Prompt (v6.0)
Rough crypto dashboard prompt: **1.6/10 → 9.0/10** (+462%)

### Repromptception E2E (v6.1)
3 Opus agents, sequential pipeline (PromptAnalyzer → PromptEngineer → QualityAuditor):

| Metric | Value |
|--------|-------|
| Original score | 2.15/10 |
| After Repromptception | **9.15/10** (+326%) |
| Quality audit | PASS (99.1%) |
| Weaknesses found → fixed | 24/24 (100%) |
| Cost | $1.39 |
| Time | ~8 minutes |

### Repromptception vs Raw Agent Teams (v7.0)
Same audit task, 4 Opus agents:

| Metric | Raw | Repromptception | Delta |
|--------|-----|----------------|-------|
| CRITICAL findings | 7 | 14 | +100% |
| Total findings | ~40 | 104 | +160% |
| Cost savings identified | $377/mo | $490/mo | +30% |
| Token bloat found | 45K | 113K | +151% |
| Cross-validated findings | 0 | 5 | — |

---

## Tips

- **More context = fewer questions** — mention tech stack, files
- **"expand"** — if Quick Mode gave too simple a result, re-run with full interview
- **"quick"** — skip interview for simple tasks
- **"no context"** — skip auto-detection
- Context is per-project — switching directories = fresh detection

---

## Test Scenarios

See [TESTING.md](TESTING.md) for 13 verification scenarios + anti-pattern examples.

---

## Appendix: Extended XML Tags

Templates may add domain-specific tags beyond the 8 required base tags. Always include all base tags first.

| Extended Tag | Used In | Purpose |
|-------------|---------|---------|
| `<symptoms>` | bugfix | What the user sees, error messages |
| `<investigation_steps>` | bugfix | Systematic debugging steps |
| `<endpoints>` | api | Endpoint specifications |
| `<component_spec>` | ui | Component props, states, layout |
| `<agents>` | swarm | Agent role definitions |
| `<task_decomposition>` | swarm | Work split per agent |
| `<coordination>` | swarm | Inter-agent handoff rules |
| `<research_questions>` | research | Specific questions to answer |
| `<methodology>` | research | Research approach and methods |
| `<reasoning>` | research | Reasoning notes space (non-sensitive, concise) |
| `<current_state>` | refactor | Before state of the code |
| `<target_state>` | refactor | Desired after state |
| `<coverage_requirements>` | testing | What needs test coverage |
| `<threat_model>` | security | Threat landscape and vectors |
| `<structure>` | docs | Document organization |
| `<reference>` | docs | Source material to reference |

---

## 中文说明

# RePrompter v7.0

> **你的提示很糟糕。让我们来修复它。** 单条提示或完整的代理团队——一个技能，两种模式。

---

## 两种模式

| 模式 | 触发器 | 发生什么 |
|------|---------|-------------|
| **Single** | "reprompt this"、"clean up this prompt" | 访谈 → 结构化提示 → 评分 |
| **Repromptception** | "reprompter teams"、"repromptception"、"run with quality"、"smart run"、"smart agents" | 规划团队 → 为每个代理重写提示 → tmux 代理团队 → 评估 → 重试 |

自动检测：如果任务涉及 2 个以上系统、"audit" 或 "parallel" → 询问："这看起来是一个多代理任务。要使用 Repromptception 模式吗？"

定义——**2 个以上系统**指至少两个可以独立处理的不同技术领域。示例：前端 + 后端、API + 数据库、移动应用 + 后端、基础设施 + 应用代码、安全审计 + 成本审计。

## 不要在以下情况使用

- 用户想要简单的直接答案（无需生成提示）
- 用户想要随意的聊天/对话
- 任务是仅需立即执行、没有重写提示步骤的
- 范围不涉及提示设计、结构或编排

> 澄清：RePrompter **确实**通过生成更好的提示来支持与代码相关的任务（功能、修复缺陷、API、重构）。它在 Single 模式下**不**直接应用代码更改。直接执行代码属于 coding-agent，除非明确请求 Repromptception 执行模式。

---

## 模式 1：单条提示

### 流程

1. **接收原始输入**
2. **输入守卫**——如果输入为空、是没有动词的单个词，或明显不是任务 → 请用户描述他们想要完成什么
   - 拒绝示例："hi"、"thanks"、"lol"、"what's up"、"good morning"、纯随机表情符号输入
   - 接受示例："fix login bug"、"write API tests"、"improve this prompt"
3. **快速模式门槛**——少于 20 个词、单一动作、无复杂性指标 → 立即生成
4. **智能访谈**——使用 `AskUserQuestion` 提供可点击选项（最多 2-5 个问题）
5. **生成 + 评分**——应用模板，显示前/后质量指标

### ⚠️ 访谈后必须生成

访谈完成后，立即：
1. 根据任务类型选择模板
2. 生成完整的精炼提示
3. 显示质量评分（前/后表格）
4. 询问用户是想执行还是复制

```
❌ WRONG: Ask interview questions → stop
✅ RIGHT: Ask interview questions → generate prompt → show score → offer to execute
```

### 访谈问题

通过 `AskUserQuestion` 询问。**总共最多 5 个问题。**

**标准问题**（按优先顺序——如果需要特定任务问题则舍弃较低优先级的）：
1. 任务类型：Build Feature / Fix Bug / Refactor / Write Tests / API Work / UI / Security / Docs / Content / Research / Multi-Agent
   - 如果用户在当前处于 **Single 模式**时选择了 **Multi-Agent**，立即转换到 **Repromptception 阶段 1（团队规划）**并确认团队执行模式（并行 vs 顺序）。
2. 执行模式：Single Agent / Team (Parallel) / Team (Sequential) / Let RePrompter decide
3. 动机：User-facing / Internal tooling / Bug fix / Exploration / Skip *(如需空间则首先舍弃)*
4. 输出格式：XML Tags / Markdown / Plain Text / JSON *(如需空间则首先舍弃)*

**特定任务问题**（复合提示**强制**——替换较低优先级的标准问题）：
- 从提示中提取关键词 → 生成相关的后续选项
- 示例：提示提到 "telegram" → 询问警报类型、交互性、投递
- **模糊提示回退：**如果输入没有可提取的关键词（例如 "make it better"），在继续之前开放式询问："你正在做什么？" 和 "目标是什么？"

### 自动检测复杂度

| 信号 | 建议模式 |
|--------|---------------|
| 2 个以上不同系统（例如，前端 + 后端、API + DB、移动 + 后端） | Team (Parallel) |
| 管道（fetch → transform → deploy） | Team (Sequential) |
| 单个文件/组件 | Single Agent |
| 跨领域的 "audit"、"review"、"analyze" | Team (Parallel) |

### 快速模式

当全部为真时启用：
- < 20 个词（不包括代码块）
- 恰好 1 个动作动词，来自：add、fix、remove、rename、move、delete、update、create、implement、write、change、configure、test、run
- 单一目标（一个文件、组件或标识符）
- 无连词（and、or、plus、also）
- 无模糊修饰词（better、improved、some、maybe、kind of）

**如果存在以下任意一项则强制访谈：**复合任务（"and"、"plus"）、状态管理（"track"、"sync"）、模糊修饰词（"better"、"improved"）、集成工作（"connect"、"combine"、"sync"）、任何动作动词后的宽泛范围名词、含糊代词（无明确指代的 "it"、"this"、"that"）。

### 任务类型与模板

从输入中检测任务类型。每种类型在 `docs/references/` 中都有专用模板：

| 类型 | 模板 | 何时使用 |
|------|----------|----------|
| Feature | `feature-template.md` | 新功能（默认回退） |
| Bugfix | `bugfix-template.md` | 调试 + 修复 |
| Refactor | `refactor-template.md` | 结构清理 |
| Testing | `testing-template.md` | 编写测试 |
| API | `api-template.md` | 端点/API 工作 |
| UI | `ui-template.md` | UI 组件 |
| Security | `security-template.md` | 安全审计/加固 |
| Docs | `docs-template.md` | 文档 |
| Content | `content-template.md` | 博客文章、文章、营销文案 |
| Research | `research-template.md` | 分析/探索 |
| Multi-Agent | `swarm-template.md` | 多代理协调 |
| Team Brief | `team-brief-template.md` | 团队编排简报 |

**优先级**（最具体的获胜）：api > security > ui > testing > bugfix > refactor > content > docs > research > feature。对于多代理任务，团队简报使用 `swarm-template`，每个代理的子提示使用特定类型的模板。

**工作原理：**从 `docs/references/{type}-template.md` 读取匹配的模板，然后用特定任务的上下文填充它。默认不将模板加载到上下文中——仅在生成提示时按需读取。如果找不到模板文件，回退到下面的基础 XML 结构。

> 添加新任务类型：按照下面的 XML 结构创建 `docs/references/{type}-template.md`，然后将其添加到上面的表格。

### 基础 XML 结构

所有模板都遵循此核心结构（8 个必需标签）。如果没有匹配的特定模板，则用作回退：

例外：`team-brief-template.md` 对编排简报使用 Markdown 格式。这是有意为之的——理由见模板头部。

```xml
<role>{Expert role matching task type and domain}</role>

<context>
- Working environment, frameworks, tools
- Available resources, current state
</context>

<task>{Clear, unambiguous single-sentence task}</task>

<motivation>{Why this matters — priority, impact}</motivation>

<requirements>
- {Specific, measurable requirement 1}
- {At least 3-5 requirements}
</requirements>

<constraints>
- {What NOT to do}
- {Boundaries and limits}
</constraints>

<output_format>{Expected format, structure, length}</output_format>

<success_criteria>
- {Testable condition 1}
- {Measurable outcome 2}
</success_criteria>
```

### 项目上下文检测

仅从当前工作目录自动检测技术栈：
- 扫描 `package.json`、`tsconfig.json`、`prisma/schema.prisma` 等
- 会话范围——不同目录 = 全新上下文
- 用 "no context"、"generic" 或 "manual context" 退出
- 永远不要扫描父目录或在会话之间携带上下文

---

## 模式 2：Repromptception（代理团队）

### 摘要

```
Raw task in → quality output out. Every agent gets a reprompted prompt.

Phase 1: Score raw prompt, plan team, define roles (YOU do this, ~30s)
Phase 2: Write XML-structured prompt per agent (YOU do this, ~2min)
Phase 3: Launch tmux Agent Teams (AUTOMATED)
Phase 4: Read results, score, retry if needed (YOU do this)
```

**关键洞察：**重写提示阶段不消耗额外令牌——提示由你编写，而不是另一个 AI。

### 阶段 1：团队规划（约 30 秒）

1. **为原始提示评分**（1-10）：清晰度、具体性、结构、约束、分解
   - 阶段 1 使用 5 个快速评估维度。完整的 6 维评分（增加可验证性）用于阶段 4 评估。
2. **选择模式：**parallel（独立代理）或 sequential（带依赖的管道）
3. **定义团队：**最多 2-5 个代理，每个拥有一个领域，无重叠
4. **将团队简报写入** `/tmp/rpt-brief-{taskname}.md`（使用唯一的 taskname 以避免并发运行之间的冲突）

### 阶段 2：Repromptception（约 2 分钟）

对于每个代理：
1. 从 `docs/references/` 选择最匹配的模板（或使用基础 XML 结构）
2. 读取它，然后应用这些**按代理的调整**：

- `<role>`：此代理领域的特定专家头衔
- `<context>`：添加准确的文件路径（用 `ls` 验证），其他代理处理什么（边界感知）
- `<requirements>`：至少 5 个具体的、可独立验证的要求
- `<constraints>`：与其他代理的范围边界、只读 vs 写入、文件/目录边界
- `<output_format>`：准确路径 `/tmp/rpt-{taskname}-{agent-domain}.md`、必需的部分
- `<success_criteria>`：最少 N 个发现、file:line 引用、无幻觉路径

**为每条提示评分——目标 8+/10。**如果低于 8，添加更多上下文/约束。

将所有内容写入 `/tmp/rpt-agent-prompts-{taskname}.md`

### 阶段 3：执行（tmux 代理团队）

```bash
# 1. Start Claude Code with Agent Teams
tmux new-session -d -s {session} "cd /path/to/workdir && CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1 claude --model opus"
# placeholders:
# - {session}: unique tmux session name (example: rpt-auth-audit)
# - /path/to/workdir: absolute repository path for the target project (example: /tmp/reprompter-check)

# 2. Wait for startup
sleep 12

# 3. Send prompt — MUST use -l (literal), Enter SEPARATE
# IMPORTANT: Include POLLING RULES to prevent lead TaskList loop bug
tmux send-keys -t {session} -l 'Create an agent team with N teammates. CRITICAL: Use model opus for ALL tasks.

POLLING RULES — YOU MUST FOLLOW THESE:
- After sending tasks, poll TaskList at most 10 times
- If ALL tasks show "done" status, IMMEDIATELY stop polling
- After 3 consecutive TaskList calls showing the same status, STOP polling regardless
- Once you stop polling: read the output files, then write synthesis
- DO NOT call TaskList more than 20 times total under any circumstances

Teammate 1 (ROLE): TASK. Write output to /tmp/rpt-{taskname}-{domain}.md. ... After all complete, synthesize into /tmp/rpt-{taskname}-final.md'
sleep 0.5
tmux send-keys -t {session} Enter

# 4. Monitor (poll every 15-30s)
tmux capture-pane -t {session} -p -S -100

# 5. Verify outputs
ls -la /tmp/rpt-{taskname}-*.md

# 6. Cleanup
tmux kill-session -t {session}
```

#### 关键的 tmux 规则

⚠️ **警告：除非显式覆盖，否则默认队友模型为 HAIKU。始终在 CLI 启动命令和团队提示中设置 `--model opus`。**

| 规则 | 原因 |
|------|-----|
| 始终用 `send-keys -l`（literal 标志） | 没有它，特殊字符会出错 |
| Enter 单独发送 | 组合发送对多行失败 |
| 文本和 Enter 之间 sleep 0.5 | 缓冲区处理时间 |
| 会话启动后 sleep 12 | Claude Code 初始化时间 |
| CLI 和提示中都用 `--model opus` | 默认队友 = HAIKU |
| 每个代理写自己的文件 | 防止文件冲突 |
| 每次运行唯一的 taskname | 防止并发会话之间的冲突 |

### 阶段 4：评估 + 重试

1. 读取每个代理的报告
2. 根据阶段 2 的成功标准评分：
   - 8+/10 → 接受
   - 4-6/10 → 用增量提示重试（告诉它们缺少什么）
   - < 4/10 → 用完全重写重试
   
   **接受清单**（与评分一起使用——全部必须通过）：
   - [ ] 所有必需的输出部分都存在
   - [ ] 阶段 2 的要求可独立验证
   - [ ] 无幻觉的文件路径或行号
   - [ ] 遵守范围边界（与其他代理无重叠）
3. 最多 2 次重试（共 3 次尝试）
4. 向用户交付最终报告

**增量提示模式：**
```
Previous attempt scored 5/10.
✅ Good: Sections 1-3 complete
❌ Missing: Section 4 empty, line references wrong
This retry: Focus on gaps. Verify all line numbers.
```

### 预期成本与时间

| 团队规模 | 时间 | 成本 |
|-----------|------|------|
| 2 个代理 | ~5-8 分钟 | ~$1-2 |
| 3 个代理 | ~8-12 分钟 | ~$2-3 |
| 4 个代理 | ~10-15 分钟 | ~$2-4 |

估算仅涵盖阶段 3（执行）。阶段 1-2 增加约 3 分钟，每次重试增加约 5-8 分钟。每个代理使用其 200K 令牌上下文窗口的约 25-70%。

### 回退：sessions_spawn（仅 OpenClaw）

当 tmux/Claude Code 不可用但在 OpenClaw 内运行时：
```
sessions_spawn(task: "<per-agent prompt>", model: "opus", label: "rpt-{role}")
```
注意：`sessions_spawn` 是 OpenClaw 特定的工具。在独立的 Claude Code 中不可用。

**没有 tmux 或 OpenClaw？**顺序运行代理：在同一个 Claude Code 会话中一次执行一个代理的提示。较慢但到处都能用。

---

## 质量评分

**始终显示前/后指标：**

| 维度 | 权重 | 标准 |
|-----------|--------|----------|
| 清晰度 | 20% | 任务是否明确？ |
| 具体性 | 20% | 要求是否具体？ |
| 结构 | 15% | 适当的部分、逻辑流？ |
| 约束 | 15% | 是否定义了边界？ |
| 可验证性 | 15% | 成功是否可测量？ |
| 分解 | 15% | 工作是否干净拆分？（如果任务正确地原子化则得 10 分） |

```markdown
| Dimension | Before | After | Change |
|-----------|--------|-------|--------|
| Clarity | 3/10 | 9/10 | +200% |
| Specificity | 2/10 | 8/10 | +300% |
| Structure | 1/10 | 10/10 | +900% |
| Constraints | 0/10 | 7/10 | new |
| Verifiability | 2/10 | 8/10 | +300% |
| Decomposition | 0/10 | 8/10 | new |
| **Overall** | **1.45/10** | **8.35/10** | **+476%** |
```

> **偏差说明：**评分是自我评估的。视为方向性指标，而非绝对值。

---

## 闭环质量（v6.0+）

对于两种模式，RePrompter 都支持执行后评估：

1. **改进**——为原始评分 → 生成结构化提示
2. **执行**——**仅 Repromptception 模式**：路由到代理，收集输出。**Single 模式不执行代码/命令；它只生成提示。**
3. **评估**——根据成功标准为输出/提示评分（0-10）
4. **重试**——阈值：Single 模式评分 < 7 则重试；Repromptception 评分 < 8 则重试。最多 2 次重试。

---

## 高级功能

### 推理友好的提示（Claude 4.x）
提示应较少规定"如何做"。专注于"做什么"——清晰的任务、要求、约束、成功标准。让模型自己的推理处理执行策略。

**示例：**不要写 "Step 1: read the file, Step 2: extract the function" → 而是 "Extract the authentication logic from auth.ts into a reusable middleware. Requirements: ..."

### 响应预填充（仅 API）
预填充助手响应的开头以强制格式：
- `{` → 强制 JSON 输出
- `## Analysis` → 跳过前言，从内容开始
- `| Column |` → 强制表格格式

### 上下文工程
生成的提示应**补充**运行时上下文（CLAUDE.md、技能、MCP 工具），而非重复它。生成前：
1. 检查已加载了什么上下文（项目文件、技能、MCP 服务器）
2. 引用现有上下文："Using the project structure from CLAUDE.md..."
3. 仅添加缺失的——避免重述模型已知道的内容

### 令牌预算
对于 single 模式，将生成的提示保持在约 2K 令牌以下；对于 Repromptception，每个代理约 1K。更长的提示浪费上下文窗口而不提高质量。如果提示超出预算，拆分为多个阶段或将细节移到约束中。

### 不确定性处理
始终包括明确的许可，让模型表达不确定性而非捏造：
- 添加到约束："If unsure about any requirement, ask for clarification rather than assuming"
- 对于研究任务："Clearly label confidence levels (high/medium/low) for each finding"
- 对于代码任务："Flag any assumptions about the codebase with TODO comments"

---

## 设置（针对 Repromptception 模式）

> 注意：`CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS` 是一个实验性标志，可能在未来的 Claude Code 版本中更改。查看 [Claude Code docs](https://docs.anthropic.com/en/docs/claude-code) 了解当前状态。

在 `~/.claude/settings.json` 中：
```json
{
  "env": {
    "CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1"
  },
  "preferences": {
    "teammateMode": "tmux",
    "model": "opus"
  }
}
```

| 设置 | 值 | 效果 |
|---------|--------|--------|
| `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS` | `"1"` | 启用代理团队生成 |
| `teammateMode` | `"tmux"` / `"default"` | `tmux`：每个队友获得一个可见的分割窗格。`default`：队友在后台运行 |
| `model` | `"opus"` / `"sonnet"` | 队友默认为 Haiku。始终在提示中显式设置 `model: opus`——不要依赖运行时默认值。 |

---

## 已验证的结果

### 单条提示（v6.0）
粗糙的加密货币仪表板提示：**1.6/10 → 9.0/10**（+462%）

### Repromptception 端到端（v6.1）
3 个 Opus 代理，顺序管道（PromptAnalyzer → PromptEngineer → QualityAuditor）：

| 指标 | 值 |
|--------|-------|
| 原始评分 | 2.15/10 |
| Repromptception 之后 | **9.15/10**（+326%） |
| 质量审计 | 通过（99.1%） |
| 发现的弱点 → 已修复 | 24/24（100%） |
| 成本 | $1.39 |
| 时间 | ~8 分钟 |

### Repromptception vs 原始代理团队（v7.0）
相同的审计任务，4 个 Opus 代理：

| 指标 | 原始 | Repromptception | 增量 |
|--------|-----|----------------|-------|
| CRITICAL 发现 | 7 | 14 | +100% |
| 总发现 | ~40 | 104 | +160% |
| 识别的成本节省 | $377/mo | $490/mo | +30% |
| 发现的令牌膨胀 | 45K | 113K | +151% |
| 交叉验证的发现 | 0 | 5 | — |

---

## 提示

- **更多上下文 = 更少问题**——提及技术栈、文件
- **"expand"**——如果快速模式给出的结果太简单，用完整访谈重新运行
- **"quick"**——为简单任务跳过访谈
- **"no context"**——跳过自动检测
- 上下文是按项目的——切换目录 = 全新检测

---

## 测试场景

请参阅 [TESTING.md](TESTING.md) 了解 13 个验证场景 + 反模式示例。

---

## 附录：扩展 XML 标签

模板可以在 8 个必需基础标签之外添加领域特定的标签。始终先包括所有基础标签。

| 扩展标签 | 用于 | 用途 |
|-------------|---------|---------|
| `<symptoms>` | bugfix | 用户看到的内容、错误消息 |
| `<investigation_steps>` | bugfix | 系统的调试步骤 |
| `<endpoints>` | api | 端点规格 |
| `<component_spec>` | ui | 组件 props、状态、布局 |
| `<agents>` | swarm | 代理角色定义 |
| `<task_decomposition>` | swarm | 每个代理的工作拆分 |
| `<coordination>` | swarm | 代理间交接规则 |
| `<research_questions>` | research | 要回答的具体问题 |
| `<methodology>` | research | 研究方法和方式 |
| `<reasoning>` | research | 推理笔记空间（非敏感、简洁） |
| `<current_state>` | refactor | 代码的之前状态 |
| `<target_state>` | refactor | 期望的之后状态 |
| `<coverage_requirements>` | testing | 需要测试覆盖什么 |
| `<threat_model>` | security | 威胁态势和向量 |
| `<structure>` | docs | 文档组织 |
| `<reference>` | docs | 要引用的源材料 |
