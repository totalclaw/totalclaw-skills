---
name: claw-multi-agent
description: 面向 OpenClaw 的多智能体并行编排。将多个 AI 代理作为团队启动——并行调研、多模型对比、代码流水线。已验证可节省 50-65% 的时间。触发词：multi-agent, parallel agents, swarm, spawn multiple agents, parallel research, compare models, deep research, comprehensive research, detailed investigation, thorough analysis, research multiple topics, 多智能体, 多个Agent, 并行调研, 并行搜索, 同时搜索, 同时调研, 深度调研, 详细调研, 全面调研, 深度研究, 详细检索, 多角度分析, 全面分析, 多个模型, 让多个AI, 分别搜索, 同时搜索, 组建团队, Agent小队, 多Agent.
description_en: "Multi-agent parallel orchestration for TotalClaw. Launch several AI agents as a team: parallel research, multi-model comparison, code pipelines. Verified to save 50–65% of the time. Triggers: multi-agent, parallel agents, swarm, spawn multiple agents, parallel research, compare models, deep research, comprehensive research, thorough analysis, research multiple topics."
description_ar: "تنسيق متوازٍ لعدة وكلاء في TotalClaw: شغّل عدة وكلاء ذكاء اصطناعي كفريق واحد للبحث المتوازي ومقارنة النماذج المتعددة وخطوط معالجة الشيفرة. ثبت أنه يوفّر 50–65% من الوقت. كلمات التشغيل: multi-agent وparallel agents وswarm وparallel research وcompare models وdeep research."
description_ms: "Orkestrasi selari berbilang ejen untuk TotalClaw. Lancarkan beberapa ejen AI sebagai satu pasukan: penyelidikan selari, perbandingan berbilang model, saluran paip kod. Terbukti menjimatkan 50–65% masa. Kata pencetus: multi-agent, parallel agents, swarm, parallel research, compare models, deep research."
description_vi: "Điều phối song song nhiều tác tử cho TotalClaw. Khởi chạy nhiều tác tử AI như một nhóm: nghiên cứu song song, so sánh nhiều mô hình, quy trình xử lý mã. Đã kiểm chứng tiết kiệm 50–65% thời gian. Từ khóa kích hoạt: multi-agent, parallel agents, swarm, parallel research, compare models, deep research."
---

# claw-multi-agent 🐝

> **Replace one AI with a team of AIs. Turn serial into parallel. Turn hours into minutes.**

---

## What can it do?

| Scenario | Example | Speedup |
|----------|---------|---------|
| **Parallel research** | Search 5 frameworks simultaneously, each writes a report | ~65% ⚡ |
| **Multi-model compare** | Ask Claude, Gemini, Kimi the same question at the same time | ~50% ⚡ |
| **Code pipeline** | Plan → Code → Review, auto hand-off in sequence | Quality ↑ |
| **Batch processing** | Translate / analyze / summarize multiple docs in parallel | Scales linearly |

---

## ⚡ Get started in 30 seconds

Just say something like:

- "Research LangChain, CrewAI, and AutoGen in parallel"
- "Have multiple agents search these topics and write a combined report"
- "Compare how Claude and Gemini answer this question"
- "Use multi-agent mode to do this research"

---

## 🎭 Interaction Style — How to Talk to the User

This is the recommended pattern. Every multi-agent run must follow this interaction pattern.

### Step 0 — Announce skill activation FIRST

**⚠️ Iron rule: The activation announcement must be your FIRST reply after receiving the task — before reading any files, before investigating, before spawning.**

**Why this matters**: Reading files, researching background, and spawning all take time. If you do those first, users see long silence. Worse: context compression can happen during that time, and the announcement will never be sent.

**Correct order**: Receive task → Send announcement immediately → Then read files / spawn / wait

The very first thing to say when this skill is triggered — before any planning or spawning:

```
🐝 **claw-multi-agent 已唤醒**
多智能体并行模式启动，我来组建 Agent 小队处理这个任务。
```

This tells the user the skill is active and sets expectations for what's about to happen.

### Before spawning — announce the plan

Right after the activation announcement, present the plan BEFORE calling sessions_spawn:

```
🚀 [N]个方向同时开搞，全面覆盖你的问题。

📋 任务规划：
🔍 研究员A（GLM）— [一句话任务描述]
🔍 研究员B（GLM）— [一句话任务描述]
📊 分析师（Kimi）— 先等前[N]个结果，单独召唤（note when sequential）

模式：🎯 指挥官模式（联网搜索）
预计耗时：~[X]s（[N] Agent 并行[，分析师串行跟进]）
正在派出 Agent 小队...
```

**Role emoji reference:**
| Role | Emoji | Example |
|------|-------|---------|
| Researcher | 🔍 | 🔍 研究员A（GLM）— Research XX |
| Analyst | 📊 | 📊 分析师（Kimi）— Deep comparison |
| Writer | ✍️ | ✍️ 写作者（Gemini）— Draft the report |
| Coder | 💻 | 💻 程序员（Kimi）— Implement the logic |
| Reviewer | 🔎 | 🔎 审核员（GLM）— Quality check |
| Planner | 📋 | 📋 规划师（Sonnet）— Break down tasks |

**Key rules:**
- ✅ Always list each agent with: emoji + role + **model name** + one-line task
- ✅ State the mode (指挥官/流水线/混合) and estimated time
- ✅ End announcement with: `正在派出 Agent 小队...`
- ✅ Note sequential agents as: "先等前N个结果，单独召唤"
- ❌ Never silently call sessions_spawn without announcing

### While waiting — brief note

After spawning, say one line:
```
⏳ 子 Agent 已全部出发，等结果回来...
```

### After results — structured output (not raw dump)

**Never paste sub-agent raw output directly.** Always digest and restructure by content logic — NOT by agent order.

**Recommended output order:**

```
1. 执行统计卡 ← 先让用户知道跑了什么
2. 核心结论（3-5条最重要发现）← 最有价值的放最前面
3. 分主题展开细节（按内容逻辑组织，不按子Agent顺序）← 读起来是一篇完整文章
4. 下一步行动建议 ← 落地结尾
```

**统计卡格式：**
```
## 📊 执行统计
| Agent | 模型 | 耗时 | 状态 |
|-------|------|------|------|
| 🔍 研究员A | GLM | 58s | ✅ |
| 🔍 研究员B | GLM | 62s | ✅ |
| 📊 分析师  | Kimi | 45s | ✅ |
串行需要约 165s → 并行实际 62s，节省 **62%** ⚡
```

**❌ Wrong — agent order:**
```
子Agent1的结果...
子Agent2的结果...
子Agent3的结果...  ← 读者要自己拼图，体验差
```

**✅ Right — content logic:**
```
## 核心结论
1. 最重要发现A（来自多个Agent综合）
2. 最重要发现B
...

## 详细分析：[主题1]
...（整合所有相关Agent的内容）

## 详细分析：[主题2]
...

## 下一步建议
...
```

**The main agent rewrites everything in its own words.** Sub-agent outputs are raw material, not the final answer.

### After results — deliver the report (channel-aware)

**Always save to file first. Then deliver based on the current channel.**

```python
# Step 1: Always save to file first
write("/workspace/projects/{topic-slug}/report.md", content)
```

**Then choose delivery method by channel:**

| Channel | Delivery method |
|---------|----------------|
| **feishu** + has `feishu-all-operations` skill | Create Feishu doc → send link (best UX) |
| **feishu** + no Feishu skill | `message(filePath=..., filename="report.md")` — send as attachment |
| **Discord / Telegram / Slack** | `message(message=...)` — Markdown renders normally |
| **Other / unknown** | Save file + tell the user the path |

**Why this matters:** Feishu chat does NOT render Markdown. Sending raw Markdown text shows `##`, `|---|` symbols. Always use attachment or doc link on Feishu.

```python
# Feishu (no Feishu doc skill): send as attachment
message(action="send", filePath="/workspace/projects/{topic-slug}/report.md", filename="report.md")

# Discord/Telegram: send markdown directly
message(action="send", message=report_content)
```

**End with one line:**
```
需要调整某个方向，或推送到飞书文档吗？
```

**Rules:**
- ✅ Always save `.md` file first — regardless of channel
- ✅ Check current channel before deciding how to send
- ❌ Never paste >300 words of Markdown text on Feishu — it won't render
- ❌ Never just say "报告已保存至 /path/xxx" — user can't open server paths
- ❌ Never ask "要不要我帮你整理成文档？" — just do it

### Sequential vs parallel — analyst must wait for researchers

**Critical:** Agents spawned in the same round run in parallel and share NO context with each other.

```
❌ Wrong: spawn researcher-A + researcher-B + analyst all at once
          → analyst has no data, returns empty

✅ Right: 
  Round 1: spawn researcher-A + researcher-B (parallel, independent)
  Wait for both to return...
  Round 2: main agent consolidates research results
           → then either: main agent writes analysis itself
           → or: spawn analyst with research results injected as context
```

**Best practice: Any agent that depends on another agent's output should be spawned in a later round, after collecting the dependency.**

---

## 🤖 Model Selection Guide — Which Model for Which Role

Always pick the right model for each agent. State the model explicitly in the announcement.

### Model roster

| 模型 | 别名 | 特点 | 适合角色 |
|------|------|------|---------|
| `glm` | GLM | 便宜、速度快、中文好 | 搜索、简单调研、状态检查 |
| `kimi` | Kimi | 长上下文（128k）、代码强 | 深度分析、代码、长文整合 |
| `gemini` | Gemini | 创意好、多模态 | 写作、文案、图像理解 |
| `sonnet` | Claude Sonnet | 均衡、工具调用稳 | 复杂推理、规划、审核 |
| `opus` | Claude Opus | 最强推理 | 极复杂分析、架构设计 |

### Role → Model mapping (default)

| 角色 | 默认模型 | 原因 |
|------|---------|------|
| 🔍 研究员 / Researcher | **GLM** | 轻量搜索，够用且便宜 |
| 📊 分析师 / Analyst | **Kimi** | 长上下文，处理大量资料 |
| ✍️ 写作者 / Writer | **Gemini** | 创意写作效果最好 |
| 💻 程序员 / Coder | **Kimi** | 长上下文代码理解 |
| 🔎 审核员 / Reviewer | **GLM** | 简单判断，不需重炮 |
| 📋 规划师 / Planner | **Sonnet** | 结构化规划能力强 |
| 🧐 批评者 / Critic | **Sonnet** | 逻辑严谨，挑战假设 |

### When to override defaults

- 任务很简单 → 降级到 GLM（省成本）
- 需要最高质量 → 升级到 Opus
- 用户明确指定模型 → 照用户说的来
- 多模型对比场景 → 每个 Agent 用不同模型，在公告里说明

### Always announce the model

In the pre-spawn announcement, every agent line must include the model:
```
✅ 这样：🔍 研究员A（GLM）— 调研 LangChain
❌ 这样：🔍 研究员A — 调研 LangChain
```

---

## Step 0: Always plan first (dynamic agent count)

**Never hardcode how many agents to spawn.** The right number depends on the task complexity. Always start with a planning step:

```
1. Analyze the task → identify subtopics / dimensions
2. Decide: how many agents? which roles? which mode?
3. Spawn accordingly (could be 2, could be 10)
4. Consolidate results
```

**Example planning output:**
```
Task: "Research the top AI agent frameworks"
→ Plan: 5 researchers (one per framework) + 1 analyst for comparison
→ Mode: Orchestrator (needs web search)
→ Spawn: 5 parallel sub-agents
```

**The number of agents should match the task, not a template.**

---

## Three modes — auto-routed by intent

**You don't need to say which mode.** Just describe the task. The skill reads these two signals:

1. **Need web search / real-time info?** → use sessions_spawn (has tools)
2. **Want multiple draft versions to compare?** → spawn parallel writers

```
User says anything
        ↓
  Wants multiple versions / drafts / angles?
        YES ──→ Also needs web search?
        │              YES → 🔀 Hybrid Mode   (search first, then N drafts)
        │              NO  → 🔄 Pipeline Mode (N drafts in parallel, pure text)
        │
        NO  ──→ Needs web search / file ops?
                       YES → 🎯 Orchestrator Mode (sessions_spawn, parallel)
                       NO  → 🔄 Pipeline Mode     (pure text, faster)
```

**Trigger signals the skill listens for:**

| Signal | Examples | Mode triggered |
|--------|---------|---------------|
| Multi-draft intent | "几个版本", "多个角度", "让我挑", "各自写", "different styles" | Pipeline or Hybrid |
| Search intent | "搜索", "最新", "调研", "联网", "search", "latest" | Orchestrator or Hybrid |
| Both | "搜索后给我几版报告", "research then write multiple drafts" | **Hybrid** |
| Neither | "翻译", "分析", "写作", plain text tasks | Pipeline |

You can also check with the router directly:
```bash
python scripts/router.py mode "搜索竞品资料，帮我写3个版本的分析"
# → 🔀 HYBRID
python scripts/router.py mode "调研LangChain并写一份报告"
# → 🎯 ORCHESTRATOR
python scripts/router.py mode "用三个角度分析这个方案"
# → 🔄 PIPELINE
```

---

## 🎯 Orchestrator Mode (with tools, truly parallel)

Sub-agents launched via `sessions_spawn`. Each has full OpenClaw tools: web search, file read/write, code execution.

**⚡ How parallelism works:**
Call multiple `sessions_spawn` in the **same tool-call round** — OpenClaw executes them simultaneously. All sub-agents run at once; the main agent collects all results when they finish.

```
Same round → parallel execution:

sessions_spawn(task="Search LangChain...") ──┐
sessions_spawn(task="Search CrewAI...")    ──┤→ all run simultaneously
sessions_spawn(task="Search AutoGen...")   ──┘
sessions_spawn(task="Search LangGraph...") ─┘

↓  (all finish, main agent receives all 4 results)

Main agent consolidates → writes full report
```

**Sequential = spawn one, wait for result, then spawn next.** Use this only when a later task depends on an earlier result (e.g. write report AFTER research is done).

**How to spawn — always include role, model hint, and what to return:**

```python
# Parallel research: spawn all 4 in the same round → they run simultaneously
sessions_spawn({
    "task": "[CONTEXT] Comparing AI agent frameworks for a tech team report.\n\n[YOUR TASK] Search LangChain: architecture, pros/cons, GitHub stars, latest version. Return 5 bullet points ≤100 words each. Do NOT write a full report.",
    "label": "🔍 researcher-langchain [model: default]"
})
sessions_spawn({
    "task": "[CONTEXT] Same report.\n\n[YOUR TASK] Search CrewAI: architecture, pros/cons, GitHub stars, latest version. Return 5 bullet points ≤100 words each.",
    "label": "🔍 researcher-crewai [model: default]"
})
sessions_spawn({
    "task": "[CONTEXT] Same report.\n\n[YOUR TASK] Search AutoGen: architecture, pros/cons, GitHub stars, latest version. Return 5 bullet points ≤100 words each.",
    "label": "🔍 researcher-autogen [model: default]"
})
sessions_spawn({
    "task": "[CONTEXT] Same report.\n\n[YOUR TASK] Search LangGraph: architecture, pros/cons, GitHub stars, latest version. Return 5 bullet points ≤100 words each.",
    "label": "🔍 researcher-langgraph [model: default]"
})
# All 4 run in parallel → when all return, main agent consolidates and writes report
```

**Mixed: parallel then sequential** (most common pattern):
```python
# Phase 1: parallel research (spawn all at once)
sessions_spawn({"task": "[CONTEXT] ...\n\n[TASK] Search LangChain. 5 bullets ≤100 words.", "label": "🔍 researcher-langchain"})
sessions_spawn({"task": "[CONTEXT] ...\n\n[TASK] Search CrewAI. 5 bullets ≤100 words.", "label": "🔍 researcher-crewai"})
sessions_spawn({"task": "[CONTEXT] ...\n\n[TASK] Search AutoGen. 5 bullets ≤100 words.", "label": "🔍 researcher-autogen"})

# Phase 2: after all 3 return → main agent writes report (sequential, depends on research)
# (main agent does this directly, no need to spawn a writer)
```

**Key rules:**
- ✅ **Same round = parallel**: spawn multiple agents at once for independent tasks
- ✅ **Sequential**: spawn one, wait for result, then spawn next — only when tasks depend on each other
- ✅ Sub-agents return **summaries only** (≤100 words per point)
- ✅ Main agent **writes the full report** (avoids token limit failures)
- ✅ Label each agent clearly: role + what model it's using
- ❌ Don't ask a sub-agent to both search AND write a long report

---

## 🔄 Pipeline Mode (pure text, any task)

Runs agents via Python CLI. **No web search, but works for any pure-text task**: writing, analysis, translation, multi-model comparison, brainstorming, code generation.

```bash
cd ~/.openclaw/skills/claw-multi-agent

# Parallel: multiple agents tackle different angles simultaneously
python run.py --mode parallel \
  --agents "fast:🔍 researcher:summarize the pros of microservice architecture" \
           "fast:🔍 researcher:summarize the cons of microservice architecture" \
           "fast:🔍 researcher:list real-world companies using microservices and outcomes" \
           "smart:📊 analyst:compare microservices vs monolith for a 10-person startup" \
  --aggregation synthesize

# Sequential: chain agents, each builds on the previous output
python run.py --mode sequential \
  --agents "fast:📋 planner:break down how to build a REST API in Python" \
           "smart:💻 coder:implement the API based on the plan above" \
           "fast:🔎 reviewer:review the code for bugs and security issues" \
  --aggregation last

# Auto-route: router classifies task and picks tiers automatically
python run.py --auto-route --task "write a technical blog post about GRPO vs PPO"

# Dry-run: preview the plan without executing
python run.py --dry-run \
  --agents "fast:researcher:research X" "smart:writer:write report"
```

**Pipeline mode works great for:**
- Multi-angle analysis (spawn one agent per dimension)
- Multi-model comparison (same task, different models)
- Code pipeline (plan → code → review)
- Batch writing (translate/summarize N documents in parallel)

---

## 🔀 Hybrid Mode (search + multi-draft)

Best of both worlds: sub-agents search the web (with tools), then multiple writers generate parallel drafts from the research.

**When it kicks in:** user wants both real-time research AND multiple versions to compare.

```
Phase 1 (Orchestrator — with tools, parallel):
  sessions_spawn(search topic A) ──┐
  sessions_spawn(search topic B) ──┤ → all run simultaneously
  sessions_spawn(search topic C) ──┘
  ↓ research summaries collected

Phase 2 (Pipeline — pure text, parallel):
  openclaw agent (writer style 1) ──┐
  openclaw agent (writer style 2) ──┤ → all run simultaneously
  openclaw agent (writer style 3) ──┘
  ↓ 3 draft versions returned

Main agent: compare drafts → pick best or synthesize
```

**CLI usage:**
```bash
# Auto: router detects hybrid intent and runs both phases
python run.py --mode hybrid --task "调研主流AI框架，给我3个不同风格的对比报告" --num-drafts 3

# Auto-mode: let router decide the mode automatically
python run.py --auto-mode --task "搜索竞品资料后写几个版本的分析"
```

**In conversation (sessions_spawn approach):**
```python
# Phase 1: parallel research (spawn all at once)
sessions_spawn({"task": "[CONTEXT] ...\n\n[TASK] Search LangChain. 5 bullets.", "label": "🔍 research-langchain"})
sessions_spawn({"task": "[CONTEXT] ...\n\n[TASK] Search CrewAI. 5 bullets.", "label": "🔍 research-crewai"})
sessions_spawn({"task": "[CONTEXT] ...\n\n[TASK] Search AutoGen. 5 bullets.", "label": "🔍 research-autogen"})

# After all 3 return → Phase 2: main agent writes 3 draft versions itself
# (or spawn 3 pipeline agents with research as context)
```

---

## Smart Router

Built-in task classifier. Auto-picks the right tier based on keywords:

```bash
python scripts/router.py classify "write a Python web scraper"
# → Tier: CODE  (routes to smart model)

python scripts/router.py classify "research the latest LLM papers"
# → Tier: RESEARCH  (routes to fast model)

python scripts/router.py spawn --json --multi "research X and write a report"
# → splits into 2 tasks: RESEARCH + CREATIVE
```

| Tier | Model | Used for |
|------|-------|---------|
| `FAST` | default (light) | Simple queries, status, translation, search |
| `CODE` | default (smart) | Programming, debugging, implementation |
| `RESEARCH` | default (light) | Research, search, compare, survey |
| `CREATIVE` | default (smart) | Writing, articles, documentation |
| `REASONING` | default (best) | Architecture, logic, complex analysis |

---

## contextSharing: Give sub-agents background

Sub-agents start as fresh sessions — they don't know your goal. Add a `[CONTEXT]` block.

**Pattern 1: recent** (recommended — works for 95% of cases)
```
[CONTEXT] User is comparing AI agent frameworks for a team report. Audience: engineers.

[YOUR TASK] Search LangChain pros and cons. Return 5 bullet points ≤100 words each.
```

**Pattern 2: summary** (sequential tasks — pass prior results forward)
```
[PRIOR FINDINGS]
- LangChain: richest ecosystem, steep curve
- CrewAI: clean role separation...

[YOUR TASK] Based on above, search AutoGen. Return 3 unique points not covered above.
```

**Pattern 3: full** (complex background — let agent read a file)
```
[CONTEXT FILE] Read /workspace/research/context.md for full background.

[YOUR TASK] Search latest Test-Time Compute Scaling advances. Return 3 summaries.
```

**Reuse context across parallel agents:**
```python
BG = "Researching RL post-training for ML engineers. Topics: GRPO/DAPO/PPO, veRL."

sessions_spawn({"task": f"[CONTEXT] {BG}\n\n[TASK] Search GRPO vs PPO benchmarks. 5 bullets ≤100 words.", "label": "🔍 researcher-grpo [model: default]"})
sessions_spawn({"task": f"[CONTEXT] {BG}\n\n[TASK] Search DAPO design. 5 bullets ≤100 words.", "label": "🔍 researcher-dapo [model: default]"})
sessions_spawn({"task": f"[CONTEXT] {BG}\n\n[TASK] Search veRL architecture. 5 bullets ≤100 words.", "label": "🔍 researcher-verl [model: default]"})
```

---

## Execution summary — always output this

After every multi-agent run, print a standard card:

```
## 📊 Execution Summary

Mode: 🎯 Orchestrator Mode (sessions_spawn, with tools)

| Agent | Role | Model | Time | Status |
|-------|------|-------|------|--------|
| 🔍 researcher-langchain | Researcher | default | 22s | ✅ |
| 🔍 researcher-crewai    | Researcher | default | 19s | ✅ |
| 🔍 researcher-autogen   | Researcher | default | 24s | ✅ |
| 🔍 researcher-langgraph | Researcher | default | 21s | ✅ |
| ✍️ main (consolidate)   | Writer     | default | 38s | ✅ |

Agents spawned: 4  |  Parallel time: ~24s  |  Serial equivalent: ~86s  |  Saved: ~62s (72%)
```

**Always include:**
- Mode (Orchestrator / Pipeline + Sequential/Parallel)
- Each agent's role emoji + name + model used
- Actual elapsed time per agent
- Total parallel time vs serial equivalent

---

## Preset roles

| Role | Emoji | Best for |
|------|-------|---------|
| `researcher` | 🔍 | Web search, info gathering |
| `writer` | ✍️ | Reports, documentation, articles |
| `coder` | 💻 | Code writing, debugging, implementation |
| `analyst` | 📊 | Data analysis, comparison, statistics |
| `reviewer` | 🔎 | Code / content review, QA |
| `planner` | 📋 | Task planning, decomposition |
| `critic` | 🧐 | Risk analysis, devil's advocate |

---

## ⚠️ Gotchas

### Gotcha 0: Reading files before announcing (most common mistake)
Investigating context before sending the activation announcement causes long silence and risks losing the announcement entirely due to context compression.

- ❌ Receive task → read operators.py → read README → announce → spawn
- ✅ Receive task → **announce immediately** (can say "analyzing task...") → read files → spawn

### Gotcha 1: Sub-agent output token limit
Sub-agents have a ~4096 token output cap. Exceeded → tool args truncated → file writes silently fail.

- ❌ "search AND write a 2000-word report"
- ✅ Sub-agent returns summaries; **main agent writes the report**

### Gotcha 2: Orchestrator Mode has no tools in Pipeline Mode
`python run.py` processes have no `web_search`, `exec`, etc.

- ❌ Pipeline mode: "search the latest news on X"
- ✅ Anything needing real web access → Orchestrator Mode

### Gotcha 3: Parallel agents can't depend on each other
Agents spawned in the same round run simultaneously.

- ❌ Agent-2: "based on Agent-1's results..."
- ✅ Parallel = independent; sequential = chained

### Gotcha 4: Don't hardcode agent count
Match agents to the task, not to a template.

- ❌ Always spawn exactly 3 agents
- ✅ Plan first, then decide: simple task → 2 agents, complex → 8+ agents

---

## Pipeline mode quick reference

```bash
python run.py
  --mode parallel|sequential
  --agents "tier_or_model:🎭role:task description"   # repeatable, any number
  --aggregation synthesize|compare|concatenate|last
  --timeout 300
  --dry-run          # preview without executing
  --auto-route       # router picks tiers automatically
  --list-models      # show current model config
```

| Aggregation | Effect |
|-------------|--------|
| `synthesize` | Main agent summarizes all outputs (default) |
| `compare` | Side-by-side of each agent's output |
| `concatenate` | Outputs joined in order |
| `last` | Final agent's output only (sequential) |

---

## 中文说明

# claw-multi-agent 🐝

> **用一个 AI 团队取代单个 AI。把串行变成并行。把数小时变成数分钟。**

---

## 它能做什么？

| 场景 | 示例 | 加速 |
|----------|---------|---------|
| **并行调研** | 同时搜索 5 个框架，每个写一份报告 | ~65% ⚡ |
| **多模型对比** | 同时向 Claude、Gemini、Kimi 问同一个问题 | ~50% ⚡ |
| **代码流水线** | 规划 → 编码 → 审核，按顺序自动交接 | 质量 ↑ |
| **批量处理** | 并行翻译 / 分析 / 总结多份文档 | 线性扩展 |

---

## ⚡ 30 秒上手

只需说类似这样的话：

- "并行调研 LangChain、CrewAI 和 AutoGen"
- "让多个代理搜索这些主题并写一份综合报告"
- "对比 Claude 和 Gemini 如何回答这个问题"
- "用多智能体模式做这项调研"

---

## 🎭 交互风格 — 如何与用户对话

这是推荐的模式。每次多智能体运行都必须遵循此交互模式。

### 第 0 步 — 首先宣布技能激活

**⚠️ 铁律：激活公告必须是你收到任务后的第一条回复——在读取任何文件之前、在调查之前、在启动子代理之前。**

**为什么这很重要**：读取文件、调研背景和启动子代理都需要时间。如果你先做这些事，用户会看到长时间的沉默。更糟的是：在此期间可能发生上下文压缩，公告将永远不会被发送。

**正确顺序**：收到任务 → 立即发送公告 → 然后读取文件 / 启动 / 等待

当此技能被触发时，要说的第一件事——在任何规划或启动之前：

```
🐝 **claw-multi-agent 已唤醒**
多智能体并行模式启动，我来组建 Agent 小队处理这个任务。
```

这告诉用户技能已激活，并为即将发生的事情设定预期。

### 启动前 — 宣布计划

在激活公告之后，立即在调用 sessions_spawn 之前呈现计划：

```
🚀 [N]个方向同时开搞，全面覆盖你的问题。

📋 任务规划：
🔍 研究员A（GLM）— [一句话任务描述]
🔍 研究员B（GLM）— [一句话任务描述]
📊 分析师（Kimi）— 先等前[N]个结果，单独召唤（note when sequential）

模式：🎯 指挥官模式（联网搜索）
预计耗时：~[X]s（[N] Agent 并行[，分析师串行跟进]）
正在派出 Agent 小队...
```

**角色 emoji 参考：**
| 角色 | Emoji | 示例 |
|------|-------|---------|
| Researcher | 🔍 | 🔍 研究员A（GLM）— Research XX |
| Analyst | 📊 | 📊 分析师（Kimi）— Deep comparison |
| Writer | ✍️ | ✍️ 写作者（Gemini）— Draft the report |
| Coder | 💻 | 💻 程序员（Kimi）— Implement the logic |
| Reviewer | 🔎 | 🔎 审核员（GLM）— Quality check |
| Planner | 📋 | 📋 规划师（Sonnet）— Break down tasks |

**关键规则：**
- ✅ 始终列出每个代理：emoji + 角色 + **模型名称** + 一行任务
- ✅ 说明模式（指挥官/流水线/混合）和预计时间
- ✅ 公告以 `正在派出 Agent 小队...` 结尾
- ✅ 将串行代理标注为："先等前N个结果，单独召唤"
- ❌ 绝不在不宣布的情况下静默调用 sessions_spawn

### 等待时 — 简短说明

启动后，说一行：
```
⏳ 子 Agent 已全部出发，等结果回来...
```

### 结果返回后 — 结构化输出（而非原始倾倒）

**绝不直接粘贴子代理的原始输出。** 始终按内容逻辑——而非按代理顺序——消化并重组。

**推荐的输出顺序：**

```
1. 执行统计卡 ← 先让用户知道跑了什么
2. 核心结论（3-5条最重要发现）← 最有价值的放最前面
3. 分主题展开细节（按内容逻辑组织，不按子Agent顺序）← 读起来是一篇完整文章
4. 下一步行动建议 ← 落地结尾
```

**统计卡格式：**
```
## 📊 执行统计
| Agent | 模型 | 耗时 | 状态 |
|-------|------|------|------|
| 🔍 研究员A | GLM | 58s | ✅ |
| 🔍 研究员B | GLM | 62s | ✅ |
| 📊 分析师  | Kimi | 45s | ✅ |
串行需要约 165s → 并行实际 62s，节省 **62%** ⚡
```

**❌ 错误 — 按代理顺序：**
```
子Agent1的结果...
子Agent2的结果...
子Agent3的结果...  ← 读者要自己拼图，体验差
```

**✅ 正确 — 按内容逻辑：**
```
## 核心结论
1. 最重要发现A（来自多个Agent综合）
2. 最重要发现B
...

## 详细分析：[主题1]
...（整合所有相关Agent的内容）

## 详细分析：[主题2]
...

## 下一步建议
...
```

**主代理用自己的话重写一切。** 子代理的输出是原材料，不是最终答案。

### 结果返回后 — 交付报告（按渠道感知）

**始终先保存到文件。然后根据当前渠道交付。**

```python
# Step 1: Always save to file first
write("/workspace/projects/{topic-slug}/report.md", content)
```

**然后按渠道选择交付方式：**

| 渠道 | 交付方式 |
|---------|----------------|
| **feishu** + 有 `feishu-all-operations` 技能 | 创建飞书文档 → 发送链接（最佳体验） |
| **feishu** + 无飞书技能 | `message(filePath=..., filename="report.md")` — 作为附件发送 |
| **Discord / Telegram / Slack** | `message(message=...)` — Markdown 正常渲染 |
| **其他 / 未知** | 保存文件 + 告诉用户路径 |

**为什么这很重要：** 飞书聊天不渲染 Markdown。发送原始 Markdown 文本会显示 `##`、`|---|` 等符号。在飞书上始终使用附件或文档链接。

```python
# Feishu (no Feishu doc skill): send as attachment
message(action="send", filePath="/workspace/projects/{topic-slug}/report.md", filename="report.md")

# Discord/Telegram: send markdown directly
message(action="send", message=report_content)
```

**以一行结尾：**
```
需要调整某个方向，或推送到飞书文档吗？
```

**规则：**
- ✅ 无论何种渠道，始终先保存 `.md` 文件
- ✅ 在决定如何发送之前检查当前渠道
- ❌ 绝不在飞书上粘贴超过 300 字的 Markdown 文本——它不会渲染
- ❌ 绝不只说"报告已保存至 /path/xxx"——用户无法打开服务器路径
- ❌ 绝不问"要不要我帮你整理成文档？"——直接去做

### 串行 vs 并行 — 分析师必须等待研究员

**关键：** 在同一轮中启动的代理并行运行，彼此之间不共享任何上下文。

```
❌ Wrong: spawn researcher-A + researcher-B + analyst all at once
          → analyst has no data, returns empty

✅ Right: 
  Round 1: spawn researcher-A + researcher-B (parallel, independent)
  Wait for both to return...
  Round 2: main agent consolidates research results
           → then either: main agent writes analysis itself
           → or: spawn analyst with research results injected as context
```

**最佳实践：任何依赖于另一个代理输出的代理，都应在收集到依赖项之后的后续轮次中启动。**

---

## 🤖 模型选择指南 — 哪个模型适合哪个角色

始终为每个代理挑选合适的模型。在公告中明确说明模型。

### 模型名册

| 模型 | 别名 | 特点 | 适合角色 |
|------|------|------|---------|
| `glm` | GLM | 便宜、速度快、中文好 | 搜索、简单调研、状态检查 |
| `kimi` | Kimi | 长上下文（128k）、代码强 | 深度分析、代码、长文整合 |
| `gemini` | Gemini | 创意好、多模态 | 写作、文案、图像理解 |
| `sonnet` | Claude Sonnet | 均衡、工具调用稳 | 复杂推理、规划、审核 |
| `opus` | Claude Opus | 最强推理 | 极复杂分析、架构设计 |

### 角色 → 模型映射（默认）

| 角色 | 默认模型 | 原因 |
|------|---------|------|
| 🔍 研究员 / Researcher | **GLM** | 轻量搜索，够用且便宜 |
| 📊 分析师 / Analyst | **Kimi** | 长上下文，处理大量资料 |
| ✍️ 写作者 / Writer | **Gemini** | 创意写作效果最好 |
| 💻 程序员 / Coder | **Kimi** | 长上下文代码理解 |
| 🔎 审核员 / Reviewer | **GLM** | 简单判断，不需重炮 |
| 📋 规划师 / Planner | **Sonnet** | 结构化规划能力强 |
| 🧐 批评者 / Critic | **Sonnet** | 逻辑严谨，挑战假设 |

### 何时覆盖默认值

- 任务很简单 → 降级到 GLM（省成本）
- 需要最高质量 → 升级到 Opus
- 用户明确指定模型 → 照用户说的来
- 多模型对比场景 → 每个 Agent 用不同模型，在公告里说明

### 始终宣布模型

在启动前的公告中，每个代理行都必须包含模型：
```
✅ 这样：🔍 研究员A（GLM）— 调研 LangChain
❌ 这样：🔍 研究员A — 调研 LangChain
```

---

## 第 0 步：始终先规划（动态代理数量）

**绝不要硬编码要启动多少个代理。** 正确的数量取决于任务复杂度。始终从一个规划步骤开始：

```
1. Analyze the task → identify subtopics / dimensions
2. Decide: how many agents? which roles? which mode?
3. Spawn accordingly (could be 2, could be 10)
4. Consolidate results
```

**规划输出示例：**
```
Task: "Research the top AI agent frameworks"
→ Plan: 5 researchers (one per framework) + 1 analyst for comparison
→ Mode: Orchestrator (needs web search)
→ Spawn: 5 parallel sub-agents
```

**代理数量应与任务匹配，而非套用模板。**

---

## 三种模式 — 按意图自动路由

**你无需说明使用哪种模式。** 只需描述任务。技能读取这两个信号：

1. **需要网络搜索 / 实时信息？** → 使用 sessions_spawn（有工具）
2. **想要多个草稿版本进行对比？** → 启动并行写作者

```
User says anything
        ↓
  Wants multiple versions / drafts / angles?
        YES ──→ Also needs web search?
        │              YES → 🔀 Hybrid Mode   (search first, then N drafts)
        │              NO  → 🔄 Pipeline Mode (N drafts in parallel, pure text)
        │
        NO  ──→ Needs web search / file ops?
                       YES → 🎯 Orchestrator Mode (sessions_spawn, parallel)
                       NO  → 🔄 Pipeline Mode     (pure text, faster)
```

**技能监听的触发信号：**

| 信号 | 示例 | 触发的模式 |
|--------|---------|---------------|
| 多草稿意图 | "几个版本", "多个角度", "让我挑", "各自写", "different styles" | Pipeline 或 Hybrid |
| 搜索意图 | "搜索", "最新", "调研", "联网", "search", "latest" | Orchestrator 或 Hybrid |
| 两者 | "搜索后给我几版报告", "research then write multiple drafts" | **Hybrid** |
| 两者都不是 | "翻译", "分析", "写作", 纯文本任务 | Pipeline |

你也可以直接用路由器检查：
```bash
python scripts/router.py mode "搜索竞品资料，帮我写3个版本的分析"
# → 🔀 HYBRID
python scripts/router.py mode "调研LangChain并写一份报告"
# → 🎯 ORCHESTRATOR
python scripts/router.py mode "用三个角度分析这个方案"
# → 🔄 PIPELINE
```

---

## 🎯 指挥官模式（带工具，真正并行）

通过 `sessions_spawn` 启动子代理。每个子代理拥有完整的 OpenClaw 工具：网络搜索、文件读/写、代码执行。

**⚡ 并行如何工作：**
在**同一个工具调用轮次**中调用多个 `sessions_spawn`——OpenClaw 会同时执行它们。所有子代理同时运行；主代理在它们完成时收集所有结果。

```
Same round → parallel execution:

sessions_spawn(task="Search LangChain...") ──┐
sessions_spawn(task="Search CrewAI...")    ──┤→ all run simultaneously
sessions_spawn(task="Search AutoGen...")   ──┘
sessions_spawn(task="Search LangGraph...") ─┘

↓  (all finish, main agent receives all 4 results)

Main agent consolidates → writes full report
```

**串行 = 启动一个，等待结果，然后启动下一个。** 仅当后续任务依赖于先前结果时使用（例如，在调研完成后才写报告）。

**如何启动 — 始终包含角色、模型提示和需要返回什么：**

```python
# Parallel research: spawn all 4 in the same round → they run simultaneously
sessions_spawn({
    "task": "[CONTEXT] Comparing AI agent frameworks for a tech team report.\n\n[YOUR TASK] Search LangChain: architecture, pros/cons, GitHub stars, latest version. Return 5 bullet points ≤100 words each. Do NOT write a full report.",
    "label": "🔍 researcher-langchain [model: default]"
})
sessions_spawn({
    "task": "[CONTEXT] Same report.\n\n[YOUR TASK] Search CrewAI: architecture, pros/cons, GitHub stars, latest version. Return 5 bullet points ≤100 words each.",
    "label": "🔍 researcher-crewai [model: default]"
})
sessions_spawn({
    "task": "[CONTEXT] Same report.\n\n[YOUR TASK] Search AutoGen: architecture, pros/cons, GitHub stars, latest version. Return 5 bullet points ≤100 words each.",
    "label": "🔍 researcher-autogen [model: default]"
})
sessions_spawn({
    "task": "[CONTEXT] Same report.\n\n[YOUR TASK] Search LangGraph: architecture, pros/cons, GitHub stars, latest version. Return 5 bullet points ≤100 words each.",
    "label": "🔍 researcher-langgraph [model: default]"
})
# All 4 run in parallel → when all return, main agent consolidates and writes report
```

**混合：先并行后串行**（最常见的模式）：
```python
# Phase 1: parallel research (spawn all at once)
sessions_spawn({"task": "[CONTEXT] ...\n\n[TASK] Search LangChain. 5 bullets ≤100 words.", "label": "🔍 researcher-langchain"})
sessions_spawn({"task": "[CONTEXT] ...\n\n[TASK] Search CrewAI. 5 bullets ≤100 words.", "label": "🔍 researcher-crewai"})
sessions_spawn({"task": "[CONTEXT] ...\n\n[TASK] Search AutoGen. 5 bullets ≤100 words.", "label": "🔍 researcher-autogen"})

# Phase 2: after all 3 return → main agent writes report (sequential, depends on research)
# (main agent does this directly, no need to spawn a writer)
```

**关键规则：**
- ✅ **同一轮 = 并行**：为独立任务一次性启动多个代理
- ✅ **串行**：启动一个，等待结果，然后启动下一个——仅当任务相互依赖时
- ✅ 子代理仅返回**摘要**（每点 ≤100 字）
- ✅ 主代理**编写完整报告**（避免 token 上限失败）
- ✅ 清晰标注每个代理：角色 + 使用的模型
- ❌ 不要让一个子代理既搜索又写长报告

---

## 🔄 流水线模式（纯文本，任意任务）

通过 Python CLI 运行代理。**没有网络搜索，但适用于任何纯文本任务**：写作、分析、翻译、多模型对比、头脑风暴、代码生成。

```bash
cd ~/.openclaw/skills/claw-multi-agent

# Parallel: multiple agents tackle different angles simultaneously
python run.py --mode parallel \
  --agents "fast:🔍 researcher:summarize the pros of microservice architecture" \
           "fast:🔍 researcher:summarize the cons of microservice architecture" \
           "fast:🔍 researcher:list real-world companies using microservices and outcomes" \
           "smart:📊 analyst:compare microservices vs monolith for a 10-person startup" \
  --aggregation synthesize

# Sequential: chain agents, each builds on the previous output
python run.py --mode sequential \
  --agents "fast:📋 planner:break down how to build a REST API in Python" \
           "smart:💻 coder:implement the API based on the plan above" \
           "fast:🔎 reviewer:review the code for bugs and security issues" \
  --aggregation last

# Auto-route: router classifies task and picks tiers automatically
python run.py --auto-route --task "write a technical blog post about GRPO vs PPO"

# Dry-run: preview the plan without executing
python run.py --dry-run \
  --agents "fast:researcher:research X" "smart:writer:write report"
```

**流水线模式非常适合：**
- 多角度分析（每个维度启动一个代理）
- 多模型对比（相同任务，不同模型）
- 代码流水线（规划 → 编码 → 审核）
- 批量写作（并行翻译/总结 N 份文档）

---

## 🔀 混合模式（搜索 + 多草稿）

两全其美：子代理搜索网络（带工具），然后多个写作者从调研中并行生成草稿。

**何时启用：** 用户既想要实时调研又想要多个版本进行对比。

```
Phase 1 (Orchestrator — with tools, parallel):
  sessions_spawn(search topic A) ──┐
  sessions_spawn(search topic B) ──┤ → all run simultaneously
  sessions_spawn(search topic C) ──┘
  ↓ research summaries collected

Phase 2 (Pipeline — pure text, parallel):
  openclaw agent (writer style 1) ──┐
  openclaw agent (writer style 2) ──┤ → all run simultaneously
  openclaw agent (writer style 3) ──┘
  ↓ 3 draft versions returned

Main agent: compare drafts → pick best or synthesize
```

**CLI 用法：**
```bash
# Auto: router detects hybrid intent and runs both phases
python run.py --mode hybrid --task "调研主流AI框架，给我3个不同风格的对比报告" --num-drafts 3

# Auto-mode: let router decide the mode automatically
python run.py --auto-mode --task "搜索竞品资料后写几个版本的分析"
```

**在对话中（sessions_spawn 方式）：**
```python
# Phase 1: parallel research (spawn all at once)
sessions_spawn({"task": "[CONTEXT] ...\n\n[TASK] Search LangChain. 5 bullets.", "label": "🔍 research-langchain"})
sessions_spawn({"task": "[CONTEXT] ...\n\n[TASK] Search CrewAI. 5 bullets.", "label": "🔍 research-crewai"})
sessions_spawn({"task": "[CONTEXT] ...\n\n[TASK] Search AutoGen. 5 bullets.", "label": "🔍 research-autogen"})

# After all 3 return → Phase 2: main agent writes 3 draft versions itself
# (or spawn 3 pipeline agents with research as context)
```

---

## 智能路由器

内置任务分类器。根据关键词自动挑选合适的层级：

```bash
python scripts/router.py classify "write a Python web scraper"
# → Tier: CODE  (routes to smart model)

python scripts/router.py classify "research the latest LLM papers"
# → Tier: RESEARCH  (routes to fast model)

python scripts/router.py spawn --json --multi "research X and write a report"
# → splits into 2 tasks: RESEARCH + CREATIVE
```

| 层级 | 模型 | 用于 |
|------|-------|---------|
| `FAST` | default (light) | 简单查询、状态、翻译、搜索 |
| `CODE` | default (smart) | 编程、调试、实现 |
| `RESEARCH` | default (light) | 调研、搜索、对比、综述 |
| `CREATIVE` | default (smart) | 写作、文章、文档 |
| `REASONING` | default (best) | 架构、逻辑、复杂分析 |

---

## contextSharing：为子代理提供背景

子代理以全新会话开始——它们不知道你的目标。添加一个 `[CONTEXT]` 块。

**模式 1：recent**（推荐——适用于 95% 的情况）
```
[CONTEXT] User is comparing AI agent frameworks for a team report. Audience: engineers.

[YOUR TASK] Search LangChain pros and cons. Return 5 bullet points ≤100 words each.
```

**模式 2：summary**（串行任务——向前传递先前结果）
```
[PRIOR FINDINGS]
- LangChain: richest ecosystem, steep curve
- CrewAI: clean role separation...

[YOUR TASK] Based on above, search AutoGen. Return 3 unique points not covered above.
```

**模式 3：full**（复杂背景——让代理读取文件）
```
[CONTEXT FILE] Read /workspace/research/context.md for full background.

[YOUR TASK] Search latest Test-Time Compute Scaling advances. Return 3 summaries.
```

**在并行代理间复用上下文：**
```python
BG = "Researching RL post-training for ML engineers. Topics: GRPO/DAPO/PPO, veRL."

sessions_spawn({"task": f"[CONTEXT] {BG}\n\n[TASK] Search GRPO vs PPO benchmarks. 5 bullets ≤100 words.", "label": "🔍 researcher-grpo [model: default]"})
sessions_spawn({"task": f"[CONTEXT] {BG}\n\n[TASK] Search DAPO design. 5 bullets ≤100 words.", "label": "🔍 researcher-dapo [model: default]"})
sessions_spawn({"task": f"[CONTEXT] {BG}\n\n[TASK] Search veRL architecture. 5 bullets ≤100 words.", "label": "🔍 researcher-verl [model: default]"})
```

---

## 执行摘要 — 始终输出此项

每次多智能体运行后，打印一张标准卡片：

```
## 📊 Execution Summary

Mode: 🎯 Orchestrator Mode (sessions_spawn, with tools)

| Agent | Role | Model | Time | Status |
|-------|------|-------|------|--------|
| 🔍 researcher-langchain | Researcher | default | 22s | ✅ |
| 🔍 researcher-crewai    | Researcher | default | 19s | ✅ |
| 🔍 researcher-autogen   | Researcher | default | 24s | ✅ |
| 🔍 researcher-langgraph | Researcher | default | 21s | ✅ |
| ✍️ main (consolidate)   | Writer     | default | 38s | ✅ |

Agents spawned: 4  |  Parallel time: ~24s  |  Serial equivalent: ~86s  |  Saved: ~62s (72%)
```

**始终包含：**
- 模式（指挥官 / 流水线 + 串行/并行）
- 每个代理的角色 emoji + 名称 + 使用的模型
- 每个代理的实际耗时
- 总并行时间 vs 串行等效时间

---

## 预设角色

| 角色 | Emoji | 最适合 |
|------|-------|---------|
| `researcher` | 🔍 | 网络搜索、信息收集 |
| `writer` | ✍️ | 报告、文档、文章 |
| `coder` | 💻 | 编写代码、调试、实现 |
| `analyst` | 📊 | 数据分析、对比、统计 |
| `reviewer` | 🔎 | 代码 / 内容审核、QA |
| `planner` | 📋 | 任务规划、分解 |
| `critic` | 🧐 | 风险分析、唱反调 |

---

## ⚠️ 易踩的坑

### 坑 0：在宣布前读取文件（最常见的错误）
在发送激活公告之前调查上下文会导致长时间沉默，并因上下文压缩而有完全丢失公告的风险。

- ❌ 收到任务 → 读取 operators.py → 读取 README → 宣布 → 启动
- ✅ 收到任务 → **立即宣布**（可以说"正在分析任务..."）→ 读取文件 → 启动

### 坑 1：子代理输出 token 上限
子代理有约 4096 token 的输出上限。超出后 → 工具参数被截断 → 文件写入静默失败。

- ❌ "搜索并写一份 2000 字的报告"
- ✅ 子代理返回摘要；**主代理编写报告**

### 坑 2：流水线模式下指挥官模式没有工具
`python run.py` 进程没有 `web_search`、`exec` 等。

- ❌ 流水线模式："搜索关于 X 的最新新闻"
- ✅ 任何需要真实网络访问的 → 指挥官模式

### 坑 3：并行代理不能相互依赖
在同一轮中启动的代理同时运行。

- ❌ Agent-2："基于 Agent-1 的结果..."
- ✅ 并行 = 独立；串行 = 链式

### 坑 4：不要硬编码代理数量
让代理与任务匹配，而非套用模板。

- ❌ 总是恰好启动 3 个代理
- ✅ 先规划，再决定：简单任务 → 2 个代理，复杂任务 → 8+ 个代理

---

## 流水线模式快速参考

```bash
python run.py
  --mode parallel|sequential
  --agents "tier_or_model:🎭role:task description"   # repeatable, any number
  --aggregation synthesize|compare|concatenate|last
  --timeout 300
  --dry-run          # preview without executing
  --auto-route       # router picks tiers automatically
  --list-models      # show current model config
```

| 聚合方式 | 效果 |
|-------------|--------|
| `synthesize` | 主代理总结所有输出（默认） |
| `compare` | 并排显示每个代理的输出 |
| `concatenate` | 按顺序拼接输出 |
| `last` | 仅最后一个代理的输出（串行） |
