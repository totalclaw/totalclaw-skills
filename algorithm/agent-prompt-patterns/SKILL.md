---
name: agent-prompt-patterns
description: 用于生产 AI 代理的经过实战测试的提示模式。涵盖消费者优先设计、删除测试、级联验证、咨询模式层、工作量证明执行、心跳协议、矛盾检测、WAL 协议、规则升级阶梯和交叉验证模式。在设计代理行为、增强可靠性或构建代理操作手册时使用。
description_en: "A battle-tested prompt pattern for production AI agents. Covers consumer-first design, removal testing, cascade verification, advisory mode layer, proof-of-work execution, heartbeat protocol, conflict detection, WAL protocol, rule escalation ladder, and cross-validation mode. Use when designing agent behavior, enhancing reliability, or building agent playbooks."
description_ar: "نمط سريع تم اختباره في المعركة لعملاء الذكاء الاصطناعي للإنتاج. يغطي تصميم المستهلك أولاً، واختبار الإزالة، والتحقق المتتالي، وطبقة الوضع الاستشاري، وتنفيذ إثبات العمل، وبروتوكول نبضات القلب، واكتشاف التعارض، وبروتوكول WAL، وسلم تصعيد القواعد، ووضع التحقق المتبادل. يُستخدم عند تصميم سلوك الوكيل أو تعزيز الموثوقية أو إنشاء أدلة تشغيل الوكيل."
description_ms: "Corak gesaan yang telah teruji dalam pertempuran untuk agen AI pengeluaran. Merangkumi reka bentuk mengutamakan pengguna, ujian pemadaman, pengesahan berjuntaian, lapisan mod nasihat, pelaksanaan bukti kerja, protokol denyutan jantung, pengesanan percanggahan, protokol WAL, tangga peningkatan peraturan dan corak pengesahan silang. Gunakan semasa mereka bentuk tingkah laku agen, meningkatkan kebolehpercayaan atau membina manual operasi agen."
description_vi: "Các mẫu prompt đã được kiểm chứng thực tế cho tác nhân AI trong môi trường production. Bao gồm thiết kế ưu tiên người tiêu dùng, kiểm thử xóa, xác thực theo tầng, lớp chế độ tư vấn, thực thi proof-of-work, giao thức heartbeat, phát hiện mâu thuẫn, giao thức WAL, thang nâng cấp quy tắc và mẫu xác thực chéo. Dùng khi thiết kế hành vi tác nhân, tăng độ tin cậy hoặc xây dựng sổ tay vận hành tác nhân."
license: MIT
metadata:
  openclaw:
    emoji: '🎯'
---

# Agent Prompt Patterns

> Battle-tested patterns for agents that ship, not agents that demo.
> If your agent works in a live-fire notebook but breaks in production, you have a demo, not an agent.

---

## When to Use

- Designing a new agent's behavioral rules and operating manual
- An agent is hallucinating completions, skipping steps, or claiming work it didn't do
- Building multi-agent pipelines where output quality compounds (or collapses)
- Setting up human-in-the-loop approval tiers for different risk levels
- Enforcing reliability in automated workflows (cron jobs, scheduled tasks, pipelines)
- Writing AGENTS.md or operating manuals for production agent workspaces
- Debugging why an agent keeps violating rules you've already stated
- Evaluating whether an agent should exist at all (deletion test)
- Building harnesses that make autonomy safe and useful

## When NOT to Use

- One-shot prompts with no agent persistence — these patterns assume continuity
- Pure chatbot / conversational UX with no action-taking capability
- Academic prompt engineering research — these are production patterns, not benchmarks
- Agents with no filesystem, no tool access, and no side effects — nothing to harness
- You're still in the "make it work at all" phase — get basic functionality first, then harden

---

## 1. Consumer-First Design

**Principle:** Every agent output must have a named consumer. If nobody uses the output, the agent shouldn't exist.

This is the most important pattern because it kills bloat before it starts. Agents proliferate. Each one feels useful when you build it. Six months later you have 14 agents and can't remember what half of them do.

### The Deletion Test

Ask: *If I delete this agent, which other agent's work breaks?*

If the answer is "nothing" or "I'm not sure," the agent is a vanity project.

```markdown
# Agent Registry (in AGENTS.md)

## daily-digest
- **Consumers:** Sam (morning briefing), weekly-report agent (aggregation)
- **Deletion impact:** Sam loses morning summary, weekly-report loses daily inputs
- **Verdict:** KEEP

## inbox-sorter
- **Consumers:** None identified
- **Deletion impact:** Unknown
- **Verdict:** CANDIDATE FOR REMOVAL — validate or kill within 7 days
```

### How to Apply

Every agent entry in your operating manual should answer:

1. **Who consumes this output?** (name the human or agent)
2. **What format do they need?** (not what's convenient to produce)
3. **What breaks if this stops?** (the deletion test)
4. **What's the feedback loop?** (how does the consumer signal quality issues?)

If an agent produces beautiful summaries that nobody reads, it's burning tokens for nothing.

### Anti-Pattern: The "Nice to Have" Agent

```markdown
# BAD: No consumer, no deletion impact
## sentiment-tracker
Monitors social media sentiment about our brand.
Runs daily. Outputs to sentiment-log.md.

# GOOD: Named consumer, clear dependency
## sentiment-tracker
Monitors social media sentiment for weekly-report.
Consumer: weekly-report agent (pulls sentiment delta for executive summary)
Deletion impact: weekly-report loses sentiment section; Sam must manually check socials
Format: JSON with {platform, score_delta, top_mentions[3]}
```

---

## 2. Proof-of-Work Enforcement

**Principle:** Never claim done unless the action actually started. Every status update needs proof — PID, file path, URL, command output. No proof = didn't happen. Write first, speak second.

This pattern exists because LLMs are pathological completers. They want to say "Done!" because that's the satisfying end of a sequence. The problem is they'll say "Done!" before doing anything, or after attempting something that silently failed.

### The Rule

```
STATUS UPDATE FORMAT:
- "Started X" → must include: PID, command, or file path
- "Completed X" → must include: output snippet, file path, or URL
- "Failed X" → must include: error message, what was tried
- "Skipped X" → must include: reason with evidence
```

### Examples

```markdown
# BAD: No proof
✅ Backed up database
✅ Sent daily digest email
✅ Rotated API keys

# GOOD: Every claim has evidence
✅ Backed up database → /backups/2026-03-15-db.sql.gz (43MB, sha256: a1b2c3...)
✅ Sent daily digest → Message-ID: <abc123@mail.example.com>, 3 recipients
✅ Rotated API keys → new key fingerprint: sk-...x4f2, old key revoked at 14:32 UTC
```

### Implementation Pattern

```bash
# In a script gate or agent wrapper:
run_with_proof() {
  local task="$1"
  shift
  local output
  output=$("$@" 2>&1)
  local exit_code=$?

  if [ $exit_code -eq 0 ]; then
    echo "DONE: $task | proof: $(echo "$output" | tail -3)"
  else
    echo "FAIL: $task | exit=$exit_code | error: $(echo "$output" | tail -5)"
  fi
  return $exit_code
}

# Usage:
run_with_proof "database backup" pg_dump -Fc mydb -f /backups/latest.dump
```

### Agent Operating Manual Rule

```markdown
## Proof-of-Work (AGENTS.md entry)

NEVER say "done" without evidence. For every completed action, include at least one of:
- File path of output produced
- PID of process started
- URL of resource created/modified
- Command output (truncated to last 5 lines)
- Screenshot or hash of artifact

If you cannot produce proof, say "ATTEMPTED but cannot verify" and explain why.
```

---

## 3. Cascading Validation

**Principle:** Dependent sequential steps — each task validates the previous output before starting its own work. Failures loop back with fix instructions, not silent continuations.

Cascading validation prevents the "garbage in, garbage out" problem in multi-step pipelines. Without it, step 3 happily processes the corrupt output of step 2, and you don't discover the problem until step 7.

### The Pattern

```
Step 1: Produce output A
Step 2: Validate A meets spec → if invalid, return to Step 1 with fix instructions
Step 3: Use validated A to produce B
Step 4: Validate B meets spec → if invalid, return to Step 3 with fix instructions
...
```

### Example: Content Pipeline

```markdown
## Newsletter Pipeline (cascading validation)

### Step 1: Research
- Output: research-notes.md
- Validation: must contain ≥ 3 sources, each with URL and date
- Failure: "Research incomplete — need 3+ sourced items. Currently have {n}. Add more."

### Step 2: Draft
- Input: validated research-notes.md
- Pre-check: verify research-notes.md passes Step 1 validation (don't trust upstream)
- Output: draft.md
- Validation: 400-800 words, includes all research items, no placeholder text
- Failure: "Draft {issue}. Fix and resubmit. Do not proceed to editing."

### Step 3: Edit
- Input: validated draft.md
- Pre-check: verify draft.md passes Step 2 validation
- Output: final.md
- Validation: grammar check passes, links resolve, formatting correct
- Failure: "Edit issues found: {list}. Return to editing. Do not publish."

### Step 4: Publish
- Input: validated final.md
- Pre-check: verify final.md passes Step 3 validation
- Gate: HUMAN APPROVAL REQUIRED before publish
```

### Key Rule: Never Trust Upstream

Even if Step 1 "passed," Step 2 should re-validate Step 1's output before proceeding. This catches:
- Race conditions (output modified between steps)
- Silent corruption (file written but content wrong)
- Upstream validation bugs (Step 1's validator had a gap)

### Implementation

```python
def cascading_step(input_path, input_validator, processor, output_validator, max_retries=3):
    """Each step validates its input AND its output."""
    # Validate input (don't trust upstream)
    input_valid, input_errors = input_validator(input_path)
    if not input_valid:
        return {"status": "BLOCKED", "reason": f"Input validation failed: {input_errors}"}

    for attempt in range(max_retries):
        output = processor(input_path)
        output_valid, output_errors = output_validator(output)
        if output_valid:
            return {"status": "DONE", "output": output, "attempts": attempt + 1}
        # Loop back with fix instructions
        processor = make_fix_processor(processor, output_errors)

    return {"status": "FAILED", "reason": f"Failed after {max_retries} attempts", "last_errors": output_errors}
```

---

## 4. Advisory Mode Tiers

**Principle:** Not all actions carry the same risk. Categorize agent capabilities into tiers with different autonomy levels and approval requirements.

The mistake people make is binary: either the agent can do everything, or it can do nothing. Tiers let you give autonomy where it's safe and require approval where it's not.

### The Four Tiers

| Tier | Risk | Probation | Graduation | Example |
|------|------|-----------|------------|---------|
| **Low** | Reversible, internal only | 3 days | Self-promote after clean streak | Read files, search, summarize |
| **Medium** | Visible to user, recoverable | 2 weeks | Human approves promotion | Create files, edit code, run tests |
| **High** | Visible to others, hard to reverse | 2 weeks minimum | Never fully unsupervised | Git push, create PRs, post to Slack |
| **Restricted** | Irreversible or impersonation risk | Permanent | Always draft-only | Send email from user's account, delete data, financial transactions |

### Critical Rule: Email = Restricted

Sending email from a user's account is **always Restricted tier**. No exceptions. No graduation. Always draft-only with human send.

Why: Email is identity. An AI sending email "as you" creates legal, professional, and trust risks that no amount of testing eliminates.

```markdown
## Advisory Mode Configuration (AGENTS.md)

### Tier: Low (auto-approve after 3-day probation)
- Read any file in workspace
- Search codebase
- Generate summaries to memory files
- Run read-only API calls

### Tier: Medium (human approves after 2-week probation)
- Create/edit files in workspace
- Run test suites
- Generate reports
- Schedule cron jobs (read-only actions only)

### Tier: High (2-week probation, never fully autonomous)
- Git commit and push
- Create pull requests
- Post to Slack channels
- Modify cron jobs

### Tier: Restricted (always draft-only, human executes)
- Send email from user's account
- Delete files/data outside workspace
- Financial transactions (invoice, payment)
- Modify access controls or permissions
- Post to social media as user
```

### Probation Protocol

```markdown
## Probation Rules

1. New capability starts at its tier's probation period
2. During probation: agent proposes action, human approves/denies
3. Clean streak = no denials or corrections for full probation period
4. After clean streak:
   - Low: auto-promotes, agent logs the promotion
   - Medium: agent requests promotion, human approves
   - High: agent requests promotion, human approves, but spot-checks continue
   - Restricted: never promotes — always draft-only
5. Any denial during probation resets the probation clock
6. Graduated capability can be demoted if quality degrades
```

---

## 5. Completion Contracts

**Principle:** Every automated workflow needs binary done-criteria, observable evidence, staged approval, and timeout bounds. No "probably done" — it's done or it's not.

### The Contract Template

```markdown
## Completion Contract: {workflow name}

### Done Criteria (all must be true)
- [ ] {criterion 1} — verified by: {method}
- [ ] {criterion 2} — verified by: {method}
- [ ] {criterion 3} — verified by: {method}

### Evidence Required
- {artifact 1}: {location/format}
- {artifact 2}: {location/format}

### Approval Stages
1. Automated validation passes (criteria above)
2. Agent self-review (checklist)
3. Human approval (if tier requires it)

### Timeout
- Maximum duration: {time}
- On timeout: {action — alert human, retry once, abort}
- Escalation: {who gets notified}

### Rollback
- Revert procedure: {steps}
- Rollback trigger: {conditions}
```

### Example: Deployment Contract

```markdown
## Completion Contract: Production Deploy

### Done Criteria
- [ ] All tests pass on deploy branch — verified by: CI green check
- [ ] Docker image builds successfully — verified by: image SHA in registry
- [ ] Health check returns 200 — verified by: curl to /health within 60s
- [ ] No error spike in first 5 minutes — verified by: error rate < 0.1%

### Evidence Required
- CI run URL with green status
- Docker image SHA256
- Health check response (timestamp + status code)
- Error rate dashboard screenshot at T+5min

### Approval Stages
1. CI passes automatically
2. Agent verifies health check and error rate
3. Human confirms "deploy complete" in Slack

### Timeout
- Maximum duration: 15 minutes from deploy start
- On timeout: auto-rollback to previous version, alert #ops channel
- Escalation: page on-call engineer if rollback also fails

### Rollback
- Revert: deploy previous Docker image SHA
- Trigger: health check fails OR error rate > 0.5% OR human says "rollback"
```

---

## 6. Cross-Validation

**Principle:** Generate with one model, review with another. Different architectures catch different blind spots.

Single-model pipelines have correlated failure modes. If Claude hallucinates a fact, Claude reviewing its own work will often confirm the hallucination. A different model (or a human) brings uncorrelated errors.

### The Sub-Agent QC Workflow

```
Produce (Sonnet) → Review (Sam) → Cross-check (GPT) → Incorporate → Deliver
```

This isn't about which model is "better." It's about error decorrelation. Each reviewer catches things the others miss.

### Implementation

```markdown
## Cross-Validation Protocol

### Step 1: Produce (Primary Model)
- Model: Claude Sonnet (fast, cost-effective for drafts)
- Output: first draft with citations

### Step 2: Review (Human)
- Reviewer: Sam
- Focus: factual accuracy, tone, strategic alignment
- Output: annotated draft with corrections

### Step 3: Cross-Check (Secondary Model)
- Model: GPT-4 or different Claude variant
- Prompt: "Review this document for factual errors, logical inconsistencies,
  and unsupported claims. Do not rewrite — only flag issues with explanations."
- Focus: catch blind spots the primary model and human missed
- Output: issue list with severity ratings

### Step 4: Incorporate
- Primary model incorporates human + cross-check feedback
- Changes tracked and justified

### Step 5: Deliver
- Final version with revision history
- Confidence rating based on number of issues found and fixed
```

### When Cross-Validation Matters Most

- **Legal or compliance content** — different models interpret regulations differently
- **Financial calculations** — arithmetic errors are model-specific
- **Factual claims** — hallucination patterns differ across architectures
- **Security reviews** — different models catch different vulnerability classes

### When It's Overkill

- Internal notes nobody else will read
- Ephemeral content (daily logs, scratch work)
- Tasks where speed matters more than correctness
- Outputs with automated validation (tests, linters) that catch errors mechanically

---

## 7. Rule Escalation Ladder

**Principle:** Rules start as prose. If violated, they escalate to loaded rules. If violated again, they become script gates. Critical rules skip the ladder entirely.

The problem with prose rules is enforcement. An agent "knows" the rule but still violates it under pressure (long context, competing instructions, ambiguous situations). The escalation ladder adds mechanical enforcement for rules that matter.

### The Three Levels

```
Level 1: Prose Rule (in AGENTS.md)
  "Don't send emails without approval"
  → Relies on agent reading and following the rule
  → Appropriate for: new rules, low-risk guidelines

Level 2: Loaded Rule (in decisions.md, checked at session start)
  "EMAIL_SENDING: RESTRICTED — always draft-only, never auto-send"
  → Agent must load and acknowledge before acting
  → Appropriate for: rules violated once, medium-risk operations

Level 3: Script Gate (mechanical enforcement)
  Pre-send hook checks for human approval token
  → Agent literally cannot bypass the rule
  → Appropriate for: rules violated twice, high-risk operations, critical rules
```

### Escalation Protocol

```markdown
## Rule Escalation (AGENTS.md)

### Escalation Triggers
- First violation of a prose rule → add to decisions.md as loaded rule
- Second violation (now a loaded rule) → implement as script gate
- Any violation of a critical rule → skip to script gate immediately

### Critical Rules (always script-gated)
- Sending email from user's account
- Deleting files outside workspace
- Financial transactions
- Modifying access controls
- Publishing to external platforms

### Currently Loaded Rules (decisions.md)
- See decisions.md for the current set — these are checked every session start
```

### Script Gate Example

```bash
#!/bin/bash
# scripts/gate-email-send.sh — mechanical enforcement of email restriction

APPROVAL_TOKEN_FILE="/tmp/.email-approval-$(date +%Y%m%d)"

if [ ! -f "$APPROVAL_TOKEN_FILE" ]; then
  echo "BLOCKED: Email sending requires human approval."
  echo "Human: run 'echo APPROVED > $APPROVAL_TOKEN_FILE' to authorize."
  exit 1
fi

APPROVAL=$(cat "$APPROVAL_TOKEN_FILE")
if [ "$APPROVAL" != "APPROVED" ]; then
  echo "BLOCKED: Approval token invalid."
  exit 1
fi

echo "GATE PASSED: Email send authorized for today."
# Proceed with email send
"$@"

# Consume the token (one-time use)
rm "$APPROVAL_TOKEN_FILE"
```

---

## 8. Heartbeat Protocol

**Principle:** Periodic health checks batched together. Context monitor, system health, memory maintenance — all in one scheduled pulse, not scattered across individual crons.

### Heartbeat vs. Cron Decision

| Use Heartbeat When | Use Individual Cron When |
|---|---|
| Check is lightweight (< 30 seconds) | Task is heavyweight (minutes) |
| Multiple checks share context | Task is completely independent |
| Failure in one check should inform others | Task has its own retry/error handling |
| You want a single "system status" view | Task needs its own schedule (not aligned) |

### Heartbeat Structure

```markdown
## Heartbeat Protocol (runs every 4 hours)

### Phase 1: Context Monitor (5 seconds)
- Check MEMORY.md size (warn if > 200 lines)
- Check daily note exists for today
- Verify SOUL.md and AGENTS.md haven't been modified unexpectedly

### Phase 2: System Health (10 seconds)
- Disk space check (warn if < 10% free)
- Check if critical services are running (by PID file)
- Verify cron jobs are registered and last-ran within expected windows

### Phase 3: Memory Maintenance (15 seconds)
- Scan for contradictions (see Pattern 9)
- Archive daily notes older than 7 days
- Update system-health.json with current status

### Output
- Write to HEARTBEAT.md: timestamp, all-clear or issues found
- If issues found: list them with severity and suggested fix
- If critical issue: alert human immediately (don't wait for next heartbeat)
```

### Implementation

```bash
#!/bin/bash
# scripts/heartbeat.sh

HEARTBEAT_FILE="HEARTBEAT.md"
TIMESTAMP=$(date -u +"%Y-%m-%dT%H:%M:%SZ")
STATUS="ALL CLEAR"
ISSUES=""

# Phase 1: Context Monitor
MEMORY_LINES=$(wc -l < MEMORY.md 2>/dev/null || echo "0")
if [ "$MEMORY_LINES" -gt 200 ]; then
  ISSUES="$ISSUES\n- WARN: MEMORY.md is $MEMORY_LINES lines (limit: 200)"
  STATUS="ISSUES FOUND"
fi

if [ ! -f "memory/$(date +%Y-%m-%d).md" ]; then
  ISSUES="$ISSUES\n- INFO: No daily note for today"
fi

# Phase 2: System Health
DISK_FREE=$(df -h . | tail -1 | awk '{print $5}' | tr -d '%')
if [ "$DISK_FREE" -gt 90 ]; then
  ISSUES="$ISSUES\n- CRITICAL: Disk usage at ${DISK_FREE}%"
  STATUS="CRITICAL"
fi

# Phase 3: Memory Maintenance
# (Contradiction detection delegated to agent — see Pattern 9)

# Write heartbeat
cat > "$HEARTBEAT_FILE" << EOF
# Heartbeat
Last check: $TIMESTAMP
Status: $STATUS
$(if [ -n "$ISSUES" ]; then echo -e "\n## Issues\n$ISSUES"; fi)
EOF

echo "Heartbeat complete: $STATUS"
```

---

## 9. Contradiction Detection

**Principle:** Actively scan for conflicts between memory entries, between memory and SOUL, stale facts, and decision reversals. Don't wait for contradictions to cause errors — find them during maintenance.

### Contradiction Types

| Type | Description | Example |
|------|-------------|---------|
| **Memory-Memory** | Two memory entries say opposite things | "Client prefers email" vs "Client prefers Slack" |
| **Memory-SOUL** | Memory contradicts core identity/rules | SOUL says "never auto-send email" but memory says "auto-send enabled for digest" |
| **Stale Facts** | Memory entry is outdated | "API endpoint: api.v1.example.com" when v1 was deprecated |
| **Decision Reversal** | decisions.md contradicts earlier decision without noting the change | "Use PostgreSQL" then later "Use SQLite" with no migration note |

### Scan Protocol

```markdown
## Contradiction Detection (run during heartbeat Phase 3)

### Scan Checklist
1. Load all memory entries with type=project and type=reference
2. For each pair, check for semantic conflicts:
   - Same topic, different conclusions
   - Same entity, different attributes
   - Same process, different steps
3. Load SOUL.md rules and check memory entries against each rule
4. Check decisions.md for entries that reverse previous decisions without rationale
5. Flag entries older than 30 days for staleness review

### Output Format
- If contradictions found: write to memory/contradictions-{date}.md
- Each entry: the two conflicting sources, the conflict, suggested resolution
- Critical contradictions (SOUL violations): alert immediately

### Resolution
- Human reviews contradictions list
- For each: keep A, keep B, merge, or delete both
- Update affected files
- Log resolution in decisions.md
```

### Example Contradiction Report

```markdown
# Contradictions Found — 2026-03-15

## CRITICAL: Memory-SOUL Conflict
- **SOUL.md line 23:** "Never auto-send email from user's account"
- **memory/gmail-daily-summary.md:** "Auto-send daily digest at 7am"
- **Resolution needed:** Either update SOUL or disable auto-send
- **Severity:** CRITICAL — active violation of core rule

## WARN: Memory-Memory Conflict
- **memory/wallets-onchain-identity.md:** "Primary wallet: 0xABC..."
- **memory/2026-03-12.md:** "Migrated primary wallet to 0xDEF..."
- **Resolution needed:** Update wallets file with new primary address
- **Severity:** MEDIUM — stale reference may cause wrong wallet usage

## INFO: Stale Entry
- **memory/starred-repos.md:** Last updated 45 days ago
- **Suggestion:** Review and refresh or archive
- **Severity:** LOW
```

---

## 10. Tight Harness Principle

**Principle:** Autonomy gets useful when the harness is tight. Don't sell agents — sell harnesses. An agent without a harness is a liability. A harness without an agent is just a script.

### The Five Harness Components

Every autonomous agent operation needs all five:

| Component | Question | Example |
|-----------|----------|---------|
| **Objective Metric** | How do we know it worked? | "Test suite passes" not "code looks good" |
| **Bounded Scope** | What can it touch? | "Only files in /src/api/" not "any file" |
| **Time Budget** | When does it stop? | "15 minutes max" not "when it's done" |
| **Reversibility** | Can we undo it? | "Git branch, not direct commit to main" |
| **Observability** | Can we see what it did? | "Full command log" not "trust me" |

### The Key Insight

Most agent failures aren't capability failures — they're harness failures. The agent could do the task, but:
- Nobody defined "done" objectively (no metric)
- It modified files it shouldn't have (no scope bound)
- It ran for 3 hours burning tokens (no time budget)
- It pushed directly to main (no reversibility)
- Nobody could tell what it did (no observability)

### Harness Configuration Example

```markdown
## Harness: Automated PR Review Agent

### Objective Metric
- All review comments reference specific code lines
- No false positive rate > 10% (tracked over 2-week window)
- Review completed within 5 minutes of PR open

### Bounded Scope
- READ: any file in the repository
- WRITE: only PR comments via GitHub API
- CANNOT: approve PRs, merge PRs, modify code, close PRs

### Time Budget
- Maximum 5 minutes per PR
- Maximum 20 PRs per day
- On budget exceeded: skip PR, log reason, alert human

### Reversibility
- All comments can be deleted
- No permanent actions taken
- Human can dismiss any comment

### Observability
- Every review logged to reviews/{date}-{pr-number}.md
- Includes: files reviewed, issues found, comments posted, time taken
- Weekly accuracy report generated automatically
```

### Selling Harnesses, Not Agents

When someone asks "can your agent do X?" — the right answer is "here's the harness that makes X safe":

```
BAD:  "Yes, our agent can deploy to production!"
GOOD: "Yes, with this harness: deploys only to staging first, requires health
       check pass, auto-rollback on error spike, human approval for prod
       promotion, full audit log, 15-minute timeout."
```

The harness IS the product. The agent is just the engine inside it.

---

## Quick Reference: Pattern Selection Guide

| Situation | Pattern |
|-----------|---------|
| "Should this agent exist?" | Consumer-First Design (#1) |
| "Agent says it's done but I don't believe it" | Proof-of-Work (#2) |
| "Multi-step pipeline keeps producing garbage" | Cascading Validation (#3) |
| "How much autonomy should this agent have?" | Advisory Mode Tiers (#4) |
| "When is this workflow actually done?" | Completion Contracts (#5) |
| "Agent keeps making the same kind of error" | Cross-Validation (#6) |
| "Agent keeps violating a rule" | Rule Escalation Ladder (#7) |
| "How do I monitor agent health?" | Heartbeat Protocol (#8) |
| "Agent's memory is inconsistent" | Contradiction Detection (#9) |
| "How do I make autonomy safe?" | Tight Harness Principle (#10) |

---

## Combining Patterns

These patterns are composable. A production agent typically uses several together:

```
Consumer-First Design    → Does this agent need to exist?
  ↓ yes
Advisory Mode Tiers      → What can it do autonomously?
  ↓ configured
Completion Contracts     → How do we know each task is done?
  ↓ defined
Cascading Validation     → How do multi-step tasks flow?
  ↓ piped
Proof-of-Work            → How do we verify claims?
  ↓ enforced
Cross-Validation         → How do we catch blind spots?
  ↓ reviewed
Rule Escalation Ladder   → How do we handle violations?
  ↓ gated
Heartbeat Protocol       → How do we monitor ongoing health?
  ↓ pulsing
Contradiction Detection  → How do we keep memory consistent?
  ↓ clean
Tight Harness            → How do we keep all of this safe?
```

Start with #1 (does this agent need to exist?) and #10 (is the harness tight?). Add the others as complexity demands.

---

## 中文说明

# 代理提示模式

> 为能够交付的代理而非仅能演示的代理打造的、经过实战检验的模式。
> 如果你的代理在实弹演练的 notebook 里能工作，但在生产环境中崩溃，那你拥有的是一个演示，而不是一个代理。

---

## 何时使用

- 设计一个新代理的行为规则和操作手册
- 某个代理在臆造完成结果、跳过步骤，或者声称做了它并未做的工作
- 构建多代理流水线，其中输出质量会层层累积（或层层崩塌）
- 为不同风险等级设置人在回路（human-in-the-loop）的审批层级
- 在自动化工作流（cron 作业、定时任务、流水线）中强制保证可靠性
- 为生产代理工作区编写 AGENTS.md 或操作手册
- 调试为何某个代理总是违反你已经明确陈述过的规则
- 评估某个代理究竟是否应该存在（删除测试）
- 构建让自主性变得安全且有用的约束框架（harness）

## 何时不要使用

- 没有代理持久性的一次性提示——这些模式以连续性为前提
- 纯聊天机器人 / 对话式 UX，不具备执行动作的能力
- 学术性的提示工程研究——这些是生产模式，而非基准测试
- 没有文件系统、没有工具访问权限、没有副作用的代理——没有什么需要约束
- 你仍处于"先让它跑起来"的阶段——先获得基本功能，然后再加固

---

## 1. 消费者优先设计

**原则：** 每一个代理输出都必须有一个明确的消费者。如果没人使用该输出，这个代理就不应该存在。

这是最重要的模式，因为它在臃肿开始之前就将其扼杀。代理会不断繁殖。每一个在你构建它时都感觉有用。六个月后你有了 14 个代理，却记不清其中一半到底是做什么的。

### 删除测试

问：*如果我删除这个代理，哪个其他代理的工作会出问题？*

如果答案是"什么都不会"或"我不确定"，那么这个代理就是个面子工程。

```markdown
# Agent Registry (in AGENTS.md)

## daily-digest
- **Consumers:** Sam (morning briefing), weekly-report agent (aggregation)
- **Deletion impact:** Sam loses morning summary, weekly-report loses daily inputs
- **Verdict:** KEEP

## inbox-sorter
- **Consumers:** None identified
- **Deletion impact:** Unknown
- **Verdict:** CANDIDATE FOR REMOVAL — validate or kill within 7 days
```

### 如何应用

操作手册中的每一个代理条目都应回答：

1. **谁消费这个输出？**（点名具体的人或代理）
2. **他们需要什么格式？**（不是什么便于生产就用什么）
3. **如果它停止运行会有什么崩溃？**（删除测试）
4. **反馈回路是什么？**（消费者如何反馈质量问题？）

如果一个代理生产出无人阅读的精美摘要，那它就是在白白烧 token。

### 反模式："锦上添花"型代理

```markdown
# BAD: No consumer, no deletion impact
## sentiment-tracker
Monitors social media sentiment about our brand.
Runs daily. Outputs to sentiment-log.md.

# GOOD: Named consumer, clear dependency
## sentiment-tracker
Monitors social media sentiment for weekly-report.
Consumer: weekly-report agent (pulls sentiment delta for executive summary)
Deletion impact: weekly-report loses sentiment section; Sam must manually check socials
Format: JSON with {platform, score_delta, top_mentions[3]}
```

---

## 2. 工作量证明执行

**原则：** 除非动作确实已经启动，否则永远不要声称完成。每一次状态更新都需要证据——PID、文件路径、URL、命令输出。没有证据 = 没有发生。先写，后说。

这个模式之所以存在，是因为 LLM 是病态的"完成者"。它们想说"完成！"因为那是一个序列令人满意的终点。问题在于，它们会在做任何事情之前就说"完成！"，或者在尝试了某件静默失败的事情之后就说"完成！"。

### 规则

```
STATUS UPDATE FORMAT:
- "Started X" → must include: PID, command, or file path
- "Completed X" → must include: output snippet, file path, or URL
- "Failed X" → must include: error message, what was tried
- "Skipped X" → must include: reason with evidence
```

### 示例

```markdown
# BAD: No proof
✅ Backed up database
✅ Sent daily digest email
✅ Rotated API keys

# GOOD: Every claim has evidence
✅ Backed up database → /backups/2026-03-15-db.sql.gz (43MB, sha256: a1b2c3...)
✅ Sent daily digest → Message-ID: <abc123@mail.example.com>, 3 recipients
✅ Rotated API keys → new key fingerprint: sk-...x4f2, old key revoked at 14:32 UTC
```

### 实现模式

```bash
# In a script gate or agent wrapper:
run_with_proof() {
  local task="$1"
  shift
  local output
  output=$("$@" 2>&1)
  local exit_code=$?

  if [ $exit_code -eq 0 ]; then
    echo "DONE: $task | proof: $(echo "$output" | tail -3)"
  else
    echo "FAIL: $task | exit=$exit_code | error: $(echo "$output" | tail -5)"
  fi
  return $exit_code
}

# Usage:
run_with_proof "database backup" pg_dump -Fc mydb -f /backups/latest.dump
```

### 代理操作手册规则

```markdown
## Proof-of-Work (AGENTS.md entry)

NEVER say "done" without evidence. For every completed action, include at least one of:
- File path of output produced
- PID of process started
- URL of resource created/modified
- Command output (truncated to last 5 lines)
- Screenshot or hash of artifact

If you cannot produce proof, say "ATTEMPTED but cannot verify" and explain why.
```

---

## 3. 级联验证

**原则：** 依赖性的顺序步骤——每个任务在开始自己的工作之前先验证上一步的输出。失败会带着修复说明回环，而不是静默继续。

级联验证防止了多步流水线中"垃圾进，垃圾出"的问题。没有它，第 3 步会愉快地处理第 2 步损坏的输出，而你直到第 7 步才发现问题。

### 模式

```
Step 1: Produce output A
Step 2: Validate A meets spec → if invalid, return to Step 1 with fix instructions
Step 3: Use validated A to produce B
Step 4: Validate B meets spec → if invalid, return to Step 3 with fix instructions
...
```

### 示例：内容流水线

```markdown
## Newsletter Pipeline (cascading validation)

### Step 1: Research
- Output: research-notes.md
- Validation: must contain ≥ 3 sources, each with URL and date
- Failure: "Research incomplete — need 3+ sourced items. Currently have {n}. Add more."

### Step 2: Draft
- Input: validated research-notes.md
- Pre-check: verify research-notes.md passes Step 1 validation (don't trust upstream)
- Output: draft.md
- Validation: 400-800 words, includes all research items, no placeholder text
- Failure: "Draft {issue}. Fix and resubmit. Do not proceed to editing."

### Step 3: Edit
- Input: validated draft.md
- Pre-check: verify draft.md passes Step 2 validation
- Output: final.md
- Validation: grammar check passes, links resolve, formatting correct
- Failure: "Edit issues found: {list}. Return to editing. Do not publish."

### Step 4: Publish
- Input: validated final.md
- Pre-check: verify final.md passes Step 3 validation
- Gate: HUMAN APPROVAL REQUIRED before publish
```

### 关键规则：永不信任上游

即使第 1 步"通过了"，第 2 步在继续之前也应当重新验证第 1 步的输出。这能捕获：
- 竞态条件（输出在步骤之间被修改）
- 静默损坏（文件已写入但内容错误）
- 上游验证漏洞（第 1 步的验证器存在缺口）

### 实现

```python
def cascading_step(input_path, input_validator, processor, output_validator, max_retries=3):
    """Each step validates its input AND its output."""
    # Validate input (don't trust upstream)
    input_valid, input_errors = input_validator(input_path)
    if not input_valid:
        return {"status": "BLOCKED", "reason": f"Input validation failed: {input_errors}"}

    for attempt in range(max_retries):
        output = processor(input_path)
        output_valid, output_errors = output_validator(output)
        if output_valid:
            return {"status": "DONE", "output": output, "attempts": attempt + 1}
        # Loop back with fix instructions
        processor = make_fix_processor(processor, output_errors)

    return {"status": "FAILED", "reason": f"Failed after {max_retries} attempts", "last_errors": output_errors}
```

---

## 4. 咨询模式层级

**原则：** 并非所有动作都承载相同的风险。将代理能力划分为具有不同自主级别和审批要求的层级。

人们常犯的错误是二元化：要么代理什么都能做，要么什么都不能做。层级让你在安全的地方授予自主权，在不安全的地方要求审批。

### 四个层级

| 层级 | 风险 | 试用期 | 升级方式 | 示例 |
|------|------|-----------|------------|---------|
| **Low** | 可逆、仅限内部 | 3 天 | 干净记录后自我晋升 | 读取文件、搜索、摘要 |
| **Medium** | 用户可见、可恢复 | 2 周 | 由人类批准晋升 | 创建文件、编辑代码、运行测试 |
| **High** | 对他人可见、难以逆转 | 至少 2 周 | 永不完全无监督 | Git push、创建 PR、发布到 Slack |
| **Restricted** | 不可逆或存在冒名风险 | 永久 | 始终仅限草稿 | 从用户账户发送邮件、删除数据、金融交易 |

### 关键规则：邮件 = Restricted

从用户账户发送邮件**始终属于 Restricted 层级**。没有例外。没有升级。始终仅限草稿，由人类发送。

原因：邮件即身份。AI 以"你的名义"发送邮件会带来法律、职业和信任风险，再多的测试也无法消除。

```markdown
## Advisory Mode Configuration (AGENTS.md)

### Tier: Low (auto-approve after 3-day probation)
- Read any file in workspace
- Search codebase
- Generate summaries to memory files
- Run read-only API calls

### Tier: Medium (human approves after 2-week probation)
- Create/edit files in workspace
- Run test suites
- Generate reports
- Schedule cron jobs (read-only actions only)

### Tier: High (2-week probation, never fully autonomous)
- Git commit and push
- Create pull requests
- Post to Slack channels
- Modify cron jobs

### Tier: Restricted (always draft-only, human executes)
- Send email from user's account
- Delete files/data outside workspace
- Financial transactions (invoice, payment)
- Modify access controls or permissions
- Post to social media as user
```

### 试用期协议

```markdown
## Probation Rules

1. New capability starts at its tier's probation period
2. During probation: agent proposes action, human approves/denies
3. Clean streak = no denials or corrections for full probation period
4. After clean streak:
   - Low: auto-promotes, agent logs the promotion
   - Medium: agent requests promotion, human approves
   - High: agent requests promotion, human approves, but spot-checks continue
   - Restricted: never promotes — always draft-only
5. Any denial during probation resets the probation clock
6. Graduated capability can be demoted if quality degrades
```

---

## 5. 完成契约

**原则：** 每一个自动化工作流都需要二元的完成标准、可观察的证据、分阶段的审批以及超时边界。不存在"大概完成了"——要么完成，要么没有。

### 契约模板

```markdown
## Completion Contract: {workflow name}

### Done Criteria (all must be true)
- [ ] {criterion 1} — verified by: {method}
- [ ] {criterion 2} — verified by: {method}
- [ ] {criterion 3} — verified by: {method}

### Evidence Required
- {artifact 1}: {location/format}
- {artifact 2}: {location/format}

### Approval Stages
1. Automated validation passes (criteria above)
2. Agent self-review (checklist)
3. Human approval (if tier requires it)

### Timeout
- Maximum duration: {time}
- On timeout: {action — alert human, retry once, abort}
- Escalation: {who gets notified}

### Rollback
- Revert procedure: {steps}
- Rollback trigger: {conditions}
```

### 示例：部署契约

```markdown
## Completion Contract: Production Deploy

### Done Criteria
- [ ] All tests pass on deploy branch — verified by: CI green check
- [ ] Docker image builds successfully — verified by: image SHA in registry
- [ ] Health check returns 200 — verified by: curl to /health within 60s
- [ ] No error spike in first 5 minutes — verified by: error rate < 0.1%

### Evidence Required
- CI run URL with green status
- Docker image SHA256
- Health check response (timestamp + status code)
- Error rate dashboard screenshot at T+5min

### Approval Stages
1. CI passes automatically
2. Agent verifies health check and error rate
3. Human confirms "deploy complete" in Slack

### Timeout
- Maximum duration: 15 minutes from deploy start
- On timeout: auto-rollback to previous version, alert #ops channel
- Escalation: page on-call engineer if rollback also fails

### Rollback
- Revert: deploy previous Docker image SHA
- Trigger: health check fails OR error rate > 0.5% OR human says "rollback"
```

---

## 6. 交叉验证

**原则：** 用一个模型生成，用另一个模型审查。不同的架构能捕捉不同的盲点。

单一模型的流水线具有相关的失败模式。如果 Claude 臆造了一个事实，那么 Claude 审查自己的工作时往往会确认这个臆造。一个不同的模型（或人类）会带来不相关的错误。

### 子代理质检工作流

```
Produce (Sonnet) → Review (Sam) → Cross-check (GPT) → Incorporate → Deliver
```

这无关哪个模型"更好"。它关乎错误去相关化。每个审查者都能捕捉到其他人遗漏的东西。

### 实现

```markdown
## Cross-Validation Protocol

### Step 1: Produce (Primary Model)
- Model: Claude Sonnet (fast, cost-effective for drafts)
- Output: first draft with citations

### Step 2: Review (Human)
- Reviewer: Sam
- Focus: factual accuracy, tone, strategic alignment
- Output: annotated draft with corrections

### Step 3: Cross-Check (Secondary Model)
- Model: GPT-4 or different Claude variant
- Prompt: "Review this document for factual errors, logical inconsistencies,
  and unsupported claims. Do not rewrite — only flag issues with explanations."
- Focus: catch blind spots the primary model and human missed
- Output: issue list with severity ratings

### Step 4: Incorporate
- Primary model incorporates human + cross-check feedback
- Changes tracked and justified

### Step 5: Deliver
- Final version with revision history
- Confidence rating based on number of issues found and fixed
```

### 交叉验证最重要的场景

- **法律或合规内容** —— 不同模型对法规的解读各异
- **金融计算** —— 算术错误是模型特定的
- **事实性陈述** —— 臆造模式在不同架构间各不相同
- **安全审查** —— 不同模型捕捉不同类别的漏洞

### 何时属于过度

- 无人会阅读的内部笔记
- 临时性内容（每日日志、草稿工作）
- 速度比正确性更重要的任务
- 带有自动验证（测试、linter）能机械捕获错误的输出

---

## 7. 规则升级阶梯

**原则：** 规则从散文开始。如果被违反，它升级为加载规则。如果再次被违反，它变成脚本门禁。关键规则则完全跳过阶梯。

散文规则的问题在于执行。代理"知道"规则，但在压力下（长上下文、相互竞争的指令、模糊情境）仍会违反它。升级阶梯为重要规则添加了机械化执行。

### 三个层级

```
Level 1: Prose Rule (in AGENTS.md)
  "Don't send emails without approval"
  → Relies on agent reading and following the rule
  → Appropriate for: new rules, low-risk guidelines

Level 2: Loaded Rule (in decisions.md, checked at session start)
  "EMAIL_SENDING: RESTRICTED — always draft-only, never auto-send"
  → Agent must load and acknowledge before acting
  → Appropriate for: rules violated once, medium-risk operations

Level 3: Script Gate (mechanical enforcement)
  Pre-send hook checks for human approval token
  → Agent literally cannot bypass the rule
  → Appropriate for: rules violated twice, high-risk operations, critical rules
```

### 升级协议

```markdown
## Rule Escalation (AGENTS.md)

### Escalation Triggers
- First violation of a prose rule → add to decisions.md as loaded rule
- Second violation (now a loaded rule) → implement as script gate
- Any violation of a critical rule → skip to script gate immediately

### Critical Rules (always script-gated)
- Sending email from user's account
- Deleting files outside workspace
- Financial transactions
- Modifying access controls
- Publishing to external platforms

### Currently Loaded Rules (decisions.md)
- See decisions.md for the current set — these are checked every session start
```

### 脚本门禁示例

```bash
#!/bin/bash
# scripts/gate-email-send.sh — mechanical enforcement of email restriction

APPROVAL_TOKEN_FILE="/tmp/.email-approval-$(date +%Y%m%d)"

if [ ! -f "$APPROVAL_TOKEN_FILE" ]; then
  echo "BLOCKED: Email sending requires human approval."
  echo "Human: run 'echo APPROVED > $APPROVAL_TOKEN_FILE' to authorize."
  exit 1
fi

APPROVAL=$(cat "$APPROVAL_TOKEN_FILE")
if [ "$APPROVAL" != "APPROVED" ]; then
  echo "BLOCKED: Approval token invalid."
  exit 1
fi

echo "GATE PASSED: Email send authorized for today."
# Proceed with email send
"$@"

# Consume the token (one-time use)
rm "$APPROVAL_TOKEN_FILE"
```

---

## 8. 心跳协议

**原则：** 将周期性的健康检查批量打包在一起。上下文监控、系统健康、内存维护——全部在一次定时脉冲中完成，而不是分散在各个独立的 cron 中。

### 心跳 vs. Cron 决策

| 何时使用心跳 | 何时使用独立 Cron |
|---|---|
| 检查很轻量（< 30 秒） | 任务很重（数分钟） |
| 多项检查共享上下文 | 任务完全独立 |
| 一项检查的失败应告知其他检查 | 任务有自己的重试/错误处理 |
| 你想要单一的"系统状态"视图 | 任务需要自己的调度（不对齐） |

### 心跳结构

```markdown
## Heartbeat Protocol (runs every 4 hours)

### Phase 1: Context Monitor (5 seconds)
- Check MEMORY.md size (warn if > 200 lines)
- Check daily note exists for today
- Verify SOUL.md and AGENTS.md haven't been modified unexpectedly

### Phase 2: System Health (10 seconds)
- Disk space check (warn if < 10% free)
- Check if critical services are running (by PID file)
- Verify cron jobs are registered and last-ran within expected windows

### Phase 3: Memory Maintenance (15 seconds)
- Scan for contradictions (see Pattern 9)
- Archive daily notes older than 7 days
- Update system-health.json with current status

### Output
- Write to HEARTBEAT.md: timestamp, all-clear or issues found
- If issues found: list them with severity and suggested fix
- If critical issue: alert human immediately (don't wait for next heartbeat)
```

### 实现

```bash
#!/bin/bash
# scripts/heartbeat.sh

HEARTBEAT_FILE="HEARTBEAT.md"
TIMESTAMP=$(date -u +"%Y-%m-%dT%H:%M:%SZ")
STATUS="ALL CLEAR"
ISSUES=""

# Phase 1: Context Monitor
MEMORY_LINES=$(wc -l < MEMORY.md 2>/dev/null || echo "0")
if [ "$MEMORY_LINES" -gt 200 ]; then
  ISSUES="$ISSUES\n- WARN: MEMORY.md is $MEMORY_LINES lines (limit: 200)"
  STATUS="ISSUES FOUND"
fi

if [ ! -f "memory/$(date +%Y-%m-%d).md" ]; then
  ISSUES="$ISSUES\n- INFO: No daily note for today"
fi

# Phase 2: System Health
DISK_FREE=$(df -h . | tail -1 | awk '{print $5}' | tr -d '%')
if [ "$DISK_FREE" -gt 90 ]; then
  ISSUES="$ISSUES\n- CRITICAL: Disk usage at ${DISK_FREE}%"
  STATUS="CRITICAL"
fi

# Phase 3: Memory Maintenance
# (Contradiction detection delegated to agent — see Pattern 9)

# Write heartbeat
cat > "$HEARTBEAT_FILE" << EOF
# Heartbeat
Last check: $TIMESTAMP
Status: $STATUS
$(if [ -n "$ISSUES" ]; then echo -e "\n## Issues\n$ISSUES"; fi)
EOF

echo "Heartbeat complete: $STATUS"
```

---

## 9. 矛盾检测

**原则：** 主动扫描内存条目之间、内存与 SOUL 之间的冲突、过时事实以及决策反转。不要等到矛盾引发错误——在维护期间就找出它们。

### 矛盾类型

| 类型 | 描述 | 示例 |
|------|-------------|---------|
| **Memory-Memory** | 两条内存条目陈述相反的内容 | "Client prefers email" vs "Client prefers Slack" |
| **Memory-SOUL** | 内存与核心身份/规则相矛盾 | SOUL 说 "never auto-send email"，但内存说 "auto-send enabled for digest" |
| **Stale Facts** | 内存条目已过时 | "API endpoint: api.v1.example.com"，而 v1 已被弃用 |
| **Decision Reversal** | decisions.md 与早先决策相矛盾却未注明变更 | 先 "Use PostgreSQL" 后 "Use SQLite"，无迁移说明 |

### 扫描协议

```markdown
## Contradiction Detection (run during heartbeat Phase 3)

### Scan Checklist
1. Load all memory entries with type=project and type=reference
2. For each pair, check for semantic conflicts:
   - Same topic, different conclusions
   - Same entity, different attributes
   - Same process, different steps
3. Load SOUL.md rules and check memory entries against each rule
4. Check decisions.md for entries that reverse previous decisions without rationale
5. Flag entries older than 30 days for staleness review

### Output Format
- If contradictions found: write to memory/contradictions-{date}.md
- Each entry: the two conflicting sources, the conflict, suggested resolution
- Critical contradictions (SOUL violations): alert immediately

### Resolution
- Human reviews contradictions list
- For each: keep A, keep B, merge, or delete both
- Update affected files
- Log resolution in decisions.md
```

### 矛盾报告示例

```markdown
# Contradictions Found — 2026-03-15

## CRITICAL: Memory-SOUL Conflict
- **SOUL.md line 23:** "Never auto-send email from user's account"
- **memory/gmail-daily-summary.md:** "Auto-send daily digest at 7am"
- **Resolution needed:** Either update SOUL or disable auto-send
- **Severity:** CRITICAL — active violation of core rule

## WARN: Memory-Memory Conflict
- **memory/wallets-onchain-identity.md:** "Primary wallet: 0xABC..."
- **memory/2026-03-12.md:** "Migrated primary wallet to 0xDEF..."
- **Resolution needed:** Update wallets file with new primary address
- **Severity:** MEDIUM — stale reference may cause wrong wallet usage

## INFO: Stale Entry
- **memory/starred-repos.md:** Last updated 45 days ago
- **Suggestion:** Review and refresh or archive
- **Severity:** LOW
```

---

## 10. 紧约束框架原则

**原则：** 当约束框架（harness）足够紧时，自主性才变得有用。不要兜售代理——兜售约束框架。没有约束框架的代理是一种负债。没有代理的约束框架只是一个脚本。

### 五个约束框架组件

每一个自主代理操作都需要全部五个：

| 组件 | 问题 | 示例 |
|-----------|----------|---------|
| **客观指标** | 我们如何知道它成功了？ | "测试套件通过" 而非 "代码看起来不错" |
| **有界范围** | 它能触碰什么？ | "仅限 /src/api/ 中的文件" 而非 "任何文件" |
| **时间预算** | 它何时停止？ | "最多 15 分钟" 而非 "做完为止" |
| **可逆性** | 我们能撤销它吗？ | "Git 分支，而非直接提交到 main" |
| **可观察性** | 我们能看到它做了什么吗？ | "完整命令日志" 而非 "相信我" |

### 关键洞察

大多数代理失败并非能力失败——而是约束框架失败。代理本可以完成任务，但是：
- 没人客观地定义"完成"（无指标）
- 它修改了不该修改的文件（无范围边界）
- 它运行了 3 小时烧 token（无时间预算）
- 它直接推送到 main（无可逆性）
- 没人能说清它做了什么（无可观察性）

### 约束框架配置示例

```markdown
## Harness: Automated PR Review Agent

### Objective Metric
- All review comments reference specific code lines
- No false positive rate > 10% (tracked over 2-week window)
- Review completed within 5 minutes of PR open

### Bounded Scope
- READ: any file in the repository
- WRITE: only PR comments via GitHub API
- CANNOT: approve PRs, merge PRs, modify code, close PRs

### Time Budget
- Maximum 5 minutes per PR
- Maximum 20 PRs per day
- On budget exceeded: skip PR, log reason, alert human

### Reversibility
- All comments can be deleted
- No permanent actions taken
- Human can dismiss any comment

### Observability
- Every review logged to reviews/{date}-{pr-number}.md
- Includes: files reviewed, issues found, comments posted, time taken
- Weekly accuracy report generated automatically
```

### 兜售约束框架，而非代理

当有人问"你的代理能做 X 吗？"——正确的回答是"这里是让 X 变得安全的约束框架"：

```
BAD:  "Yes, our agent can deploy to production!"
GOOD: "Yes, with this harness: deploys only to staging first, requires health
       check pass, auto-rollback on error spike, human approval for prod
       promotion, full audit log, 15-minute timeout."
```

约束框架本身才是产品。代理只是其中的引擎。

---

## 快速参考：模式选择指南

| 情境 | 模式 |
|-----------|---------|
| "这个代理应该存在吗？" | 消费者优先设计 (#1) |
| "代理说它完成了，但我不信" | 工作量证明 (#2) |
| "多步流水线总是产出垃圾" | 级联验证 (#3) |
| "这个代理应该拥有多少自主权？" | 咨询模式层级 (#4) |
| "这个工作流到底什么时候算完成？" | 完成契约 (#5) |
| "代理总是犯同一类错误" | 交叉验证 (#6) |
| "代理总是违反某条规则" | 规则升级阶梯 (#7) |
| "我如何监控代理健康状况？" | 心跳协议 (#8) |
| "代理的内存不一致" | 矛盾检测 (#9) |
| "我如何让自主性变得安全？" | 紧约束框架原则 (#10) |

---

## 组合模式

这些模式是可组合的。一个生产代理通常会同时使用其中几个：

```
Consumer-First Design    → Does this agent need to exist?
  ↓ yes
Advisory Mode Tiers      → What can it do autonomously?
  ↓ configured
Completion Contracts     → How do we know each task is done?
  ↓ defined
Cascading Validation     → How do multi-step tasks flow?
  ↓ piped
Proof-of-Work            → How do we verify claims?
  ↓ enforced
Cross-Validation         → How do we catch blind spots?
  ↓ reviewed
Rule Escalation Ladder   → How do we handle violations?
  ↓ gated
Heartbeat Protocol       → How do we monitor ongoing health?
  ↓ pulsing
Contradiction Detection  → How do we keep memory consistent?
  ↓ clean
Tight Harness            → How do we keep all of this safe?
```

从 #1（这个代理需要存在吗？）和 #10（约束框架够紧吗？）开始。随着复杂度的提升再添加其他模式。