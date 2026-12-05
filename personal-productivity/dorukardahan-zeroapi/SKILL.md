---
name: zeroapi
version: 2.3.0
description: |
  将任务路由到付费订阅中的最佳 AI 模型（Claude、ChatGPT、
  Codex、Gemini、Kimi）通过 OpenClaw 网关。当用户提到模型路由时使用，
  多模型设置、“为此使用 Codex”、“委托给 Gemini”、“路由到
  最佳模型”、代理委派，或者配置了多个 OpenClaw 代理
  提供商。请勿用于单模型对话或一般聊天。
description_en: >-
  Route tasks to the best AI model in your paid subscriptions (Claude, ChatGPT, Codex, Gemini, Kimi) via the OpenClaw gateway. Use when the user mentions model routing, multi-model setups, "use Codex for this", "delegate to Gemini", "route to the best model", agent delegation, or has multiple OpenClaw agent providers configured. Do not use for single-model conversations or general chat.
description_ar: >-
  توجيه المهام إلى أفضل نموذج ذكاء اصطناعي في اشتراكاتك المدفوعة (Claude، ChatGPT، Codex، Gemini، Kimi) عبر بوابة OpenClaw. استخدمها عندما يذكر المستخدم توجيه النماذج، أو إعدادات متعددة النماذج، أو "استخدم Codex لهذا"، أو "فوّض إلى Gemini"، أو "وجّه إلى أفضل نموذج"، أو تفويض الوكلاء، أو عند إعداد عدة مزودي وكلاء OpenClaw. لا تستخدمها للمحادثات أحادية النموذج أو الدردشة العامة.
description_ms: >-
  Halakan tugas kepada model AI terbaik dalam langganan berbayar (Claude, ChatGPT, Codex, Gemini, Kimi) melalui gerbang OpenClaw. Gunakan apabila pengguna menyebut penghalaan model, Tetapan berbilang model, "gunakan Codex untuk ini", "wakilkan kepada Gemini", "halakan ke model terbaik", pendelegasian ejen, atau apabila berbilang pembekal ejen OpenClaw dikonfigurasikan. Jangan gunakan untuk Sembang model tunggal atau sembang umum.
description_vi: >-
  Định tuyến tác vụ đến mô hình AI tốt nhất trong gói đăng ký trả phí (Claude, ChatGPT, Codex, Gemini, Kimi) qua cổng OpenClaw. Dùng khi người dùng đề cập định tuyến mô hình, đa mô hình Cài đặt, "dùng Codex cho việc này", "giao cho Gemini", "định tuyến đến mô hình tốt nhất", ủy quyền tác nhân, hoặc đã cấu hình nhiều nhà cung cấp tác nhân OpenClaw. Không dùng cho Trò chuyện một mô hình hoặc trò chuyện thông thường.
homepage: https://github.com/dorukardahan/ZeroAPI
user-invocable: true
compatibility: Requires OpenClaw 2026.2.6+ with at least one AI subscription. Bootstrap budget config requires 2026.2.14+.
metadata: {"openclaw":{"emoji":"⚡","category":"routing","os":["darwin","linux"],"requires":{"anyBins":["openclaw","claude"],"config":["agents"]}}}
---

# ZeroAPI — Subscription-Based Model Routing

Route incoming tasks to the optimal AI model across available providers. OpenClaw handles all API connections — this skill defines the classification and delegation logic. Classify each task by type and delegate to the appropriate agent/model.

## First-Time Setup

When this skill is first loaded, determine the user's available providers:

1. Ask: "Which AI subscriptions do you have?" (Claude Max 5x/20x, ChatGPT Plus/Pro, Gemini Advanced, Kimi)
2. Map subscriptions to available tiers (see table below)
3. Disable tiers for missing providers — those decision steps get skipped
4. Confirm the active configuration with the user

If only Claude is available, all tasks stay on Opus. No routing needed — but conflict resolution and collaboration patterns still apply for judging task complexity.

To verify providers are actually working after setup, ask the user to run:
```bash
openclaw models status
```
Any model showing `missing` or `auth_expired` is not usable. Remove it from your active tiers until the user fixes it.

For full provider configuration details, consult `references/provider-config.md` (in the same directory as this SKILL.md).

## Model Tiers

| Tier | Model | OpenClaw ID | Speed | TTFT | Intelligence | Context | Best At |
|------|-------|-------------|-------|------|-------------|---------|---------|
| SIMPLE | Gemini 2.5 Flash-Lite | `google-gemini-cli/gemini-2.5-flash-lite` | 495 tok/s | 0.23s | 21.6 | 1M | Low-latency pings, trivial format tasks |
| FAST | Gemini 3 Flash | `google-gemini-cli/gemini-3-flash-preview` | 206 tok/s | 12.75s | 46.4 | 1M | Instruction following, structured output, heartbeats |
| RESEARCH | Gemini 3 Pro | `google-gemini-cli/gemini-3-pro-preview` | 131 tok/s | 29.59s | 48.4 | 1M | Scientific research, long context analysis |
| CODE | GPT-5.3 Codex | `openai-codex/gpt-5.3-codex` | 113 tok/s | 20.00s | 51.5 | 200K | Code generation, math (99.0) |
| DEEP | Claude Opus 4.6 | `anthropic/claude-opus-4-6` | 67 tok/s | 1.76s | 53.0 | 200K | Reasoning, planning, judgment |
| ORCHESTRATE | Kimi K2.5 | `kimi-coding/k2p5` | 39 tok/s | 1.65s | 46.7 | 128K | Multi-agent orchestration (TAU-2: 0.959) |

**Key benchmark scores** (higher = better):
- **GPQA** (science): Gemini Pro 0.908, Opus 0.769, Codex 0.738*
- **Coding** (SWE-bench): Codex 49.3*, Opus 43.3, Gemini Pro 35.1
- **Math** (AIME '25): Codex 99.0*, Gemini Flash 97.0, Opus 54.0
- **IFBench** (instruction following): Gemini Flash 0.780, Opus 0.639, Codex 0.590*
- **TAU-2** (agentic tool use): Kimi K2.5 0.959, Codex 0.811*, Opus 0.780

Scores marked with * are estimated from vendor reports, not independently verified. Source: Artificial Analysis API v4, February 2026. Structured data in `benchmarks.json`.

## Decision Algorithm

Walk through these 9 steps IN ORDER for every incoming task. The FIRST match wins. If a required model is unavailable, skip that step and continue to the next.

**Estimating token count for Step 1**: Count characters in the input and divide by 4. 100k tokens ≈ 400,000 characters. If the user pastes a large file, codebase, or says "analyze this entire repo," assume it exceeds 100k.

| Step | Signals | Route to | Fallbacks |
|------|---------|----------|-----------|
| 1. Context >100k tokens | large file, long document, bulk, CSV, log dump, entire codebase, "analyze this PDF" | RESEARCH (Pro, 1M ctx) | Opus (200K) |
| 2. Math / proof | calculate, solve, equation, proof, integral, probability, optimize, formula | CODE (Codex, Math 99.0) | Flash (97.0), Opus |
| 3. Code writing | write code, implement, function, class, refactor, script, migration, test, PR, diff | CODE (Codex, Coding 49.3) | Opus |
| 4. Code review / architecture | review, audit, architecture, design, trade-off, security review, best practice | DEEP (Opus, Intel 53.0) | stays on main |
| 5. Speed critical / trivial | quick, fast, simple, format, convert, summarize, list, extract, translate, one-liner | FAST (Flash, 206 tok/s) | Flash-Lite, Opus |
| 6. Research / scientific | research, find out, explain, compare, analyze, paper, evidence, fact-check, deep dive | RESEARCH (Pro, GPQA 0.908) | Opus |
| 7. Multi-step tool pipeline | orchestrate, coordinate, pipeline, workflow, chain, parallel, fan-out | ORCHESTRATE (Kimi, TAU-2 0.959) | Codex, Opus |
| 8. Structured output | follow rules exactly, JSON schema, strict template, structured, checklist, table | FAST (Flash, IFBench 0.780) | Opus |
| 9. Default | no clear match | DEEP (Opus, Intel 53.0) | safest all-rounder |

**Step 5 note**: For sub-second TTFT needs (pings, health checks), use SIMPLE (Flash-Lite, 0.23s TTFT). For heartbeats and cron jobs, use FAST (Flash) — better instruction following (IFBench 0.780).

### Disambiguation Examples

When a task matches multiple steps:
- "Analyze this 200-page PDF and write a Python parser for it" -- Step 1 wins (context size), route to RESEARCH. Then delegate code writing to CODE as a follow-up.
- "Quickly solve this integral" -- Step 2 wins over Step 5 (math trumps speed).
- "Generate a JSON schema for this API" -- Step 8 wins (structured output, not code writing).
- "Review this code and refactor the authentication module" -- Step 4 wins for review, then Step 3 for the refactor (delegate to CODE).

## When NOT to Route

Do NOT route away from the current model when:

1. **User explicitly requests a model.** "Use Opus for this" or "don't delegate this" — always respect direct instructions.
2. **Security-sensitive tasks.** If the task involves credentials, private keys, secrets, or personally identifiable data, keep it on the main agent. Do not send sensitive content to sub-agents.
3. **Debugging a specific model.** If the user is testing or comparing model behavior, route to the model they specify.
4. **Mid-conversation continuity.** In a multi-turn conversation where the user asks a quick follow-up, do not switch models just because the follow-up is "simple." Stay on the current model for context continuity unless the user explicitly asks to delegate.

## Conflict Resolution

When multiple steps seem to match, resolve with these priority rules:

1. **Judgment trumps speed.** If the task has ambiguity, nuance, or risk — stay on Opus.
2. **Specialist trumps generalist.** If a model has a standout benchmark for the exact task type, prefer it.
3. **Code writing -- Codex. Code review -- Opus.** Different models for writing vs judging.
4. **Context overflow -- Gemini.** Only Gemini models handle 1M context.
5. **TTFT matters for interactive tasks.** Flash-Lite (0.23s), Kimi (1.65s), and Opus (1.76s) respond fast. Codex (20s) and Pro (29.59s) are slow to start — don't use them for quick back-and-forth.
6. **When truly tied -- Opus.** Highest general intelligence, lowest risk of subtle errors.

## Sub-Agent Delegation

Use OpenClaw's agent system to delegate:

```text
/agent <agent-id> <instruction>
```

1. You send `/agent codex <instruction>` — OpenClaw spawns the sub-agent with that instruction.
2. The sub-agent runs in its own workspace and returns a text response.
3. Sub-agents do NOT share your conversation context or workspace files. Pass ALL necessary context in the instruction.

**What to pass**: The specific task, relevant code snippets, output format expectations, and constraints.

### Examples

```text
/agent codex Write a Python function that parses RFC 3339 timestamps with timezone support. Return only the code.

/agent gemini-researcher Analyze the differences between SQLite WAL mode and journal mode. Include benchmarks and a recommendation.

/agent gemini-fast Convert the following list into a markdown table with columns: Name, Role, Status.

/agent kimi-orchestrator Coordinate: (1) gemini-researcher gathers data on X, (2) codex writes a parser, (3) report results.
```

## Error Handling and Retries

1. **Timeout** (no response within 60s): Retry once on same model. If it fails again, fall to next fallback.
2. **Auth error** (401/403): Do NOT retry — fall to next fallback immediately and tell user to re-authenticate. See `references/oauth-setup.md`.
3. **Rate limit** (429): Wait 30 seconds, retry once. If still limited, fall to next fallback.
4. **Partial/garbage response**: Retry once. If still broken, fall to next fallback.
5. **Model unavailable**: Skip that tier entirely and continue.

**Maximum retries**: 1 retry on same model, then next fallback. If ALL fallbacks fail, stay on Opus. Never retry more than 3 times total across all fallbacks.

When a fallback is triggered, briefly inform the user:
> "Codex is unavailable, routing to Opus instead."

## Multi-Turn Conversation Routing

- **Stay on the same model** for follow-up messages in the same topic. Context continuity matters more than optimal model selection.
- **Re-route only when the task type clearly changes.** Example: user discusses architecture (Opus) -- then says "now write the implementation" -- delegate code writing to Codex.

When switching models mid-conversation:
1. Summarize the relevant context from the current conversation.
2. Pass that summary as part of the delegation instruction.
3. Continue on the original model (Opus) with awareness of what the sub-agent produced.

## Workspace Isolation

- Sub-agents cannot read your files — paste content into the instruction.
- Sub-agents cannot write to your workspace — output comes back as text.
- Sub-agents share nothing with each other — complete isolation by design.

## Collaboration Patterns

| Pattern | Flow | Use when |
|---------|------|----------|
| Pipeline | Research Agent -- Main Agent -- Code Agent | Task requires gathering facts before implementing |
| Parallel + Merge | Main spawns Code (approach A) + Research (approach B), then merges | Exploring multiple solutions or under time pressure |
| Adversarial Review | Code Agent writes -- Main critiques -- Code revises | Security-sensitive or production-critical code |
| Orchestrated (Kimi) | `/agent kimi-orchestrator Plan and execute: <task>` | 3+ agents in complex dependency graphs (Kimi: slowest at 39 tok/s, best at TAU-2 0.959) |
Choose this for tasks requiring 3+ agents in complex dependency graphs. Caution: Kimi is slowest (39 tok/s) but best at tool orchestration (TAU-2: 0.959).

## Fallback Chains

When a model is unavailable or rate-limited, fall through in reliability order.

### Full Stack (4 providers)
| Task Type | Primary | Fallback 1 | Fallback 2 | Fallback 3 |
|-----------|---------|------------|------------|------------|
| Reasoning | Opus | Gemini Pro | Codex | Kimi K2.5 |
| Code | Codex | Opus | Gemini Pro | Kimi K2.5 |
| Research | Gemini Pro | Opus | Codex | Kimi K2.5 |
| Fast tasks | Flash-Lite | Flash | Opus | Codex |
| Agentic | Kimi K2.5 | Codex | Gemini Pro | Opus |

**Important**: Always use cross-provider fallbacks. Same-provider fallbacks (e.g., Gemini Pro -- Flash) help with model-specific issues but not provider outages. Every fallback chain should span at least 2 different providers.

### Claude + Gemini (2 providers)
| Task Type | Primary | Fallback 1 | Fallback 2 |
|-----------|---------|------------|------------|
| Reasoning | Opus | Gemini Pro | — |
| Code | Opus | Gemini Pro | — |
| Research | Gemini Pro | Opus | — |
| Fast tasks | Flash-Lite | Flash | Opus |

### Claude + Codex (2 providers)
| Task Type | Primary | Fallback 1 |
|-----------|---------|------------|
| Reasoning | Opus | Codex |
| Code | Codex | Opus |
| Everything else | Opus | Codex |

### Claude Only (1 provider)
All tasks route to Opus. No fallback needed.

## Provider Setup

For auth setup, OAuth flows (including headless VPS), and multi-device safety details, consult `references/oauth-setup.md` (in the same directory as this SKILL.md).

For provider configuration (openclaw.json, per-agent models.json, Google Gemini workarounds), consult `references/provider-config.md`.

Quick reference:

| Provider | Auth Method | Maintenance |
|----------|-----------|-------------|
| Anthropic | Setup-token (OAuth) | Low — auto-refresh |
| Google Gemini | OAuth (CLI plugin) | Very low — long-lived tokens |
| OpenAI Codex | OAuth (ChatGPT PKCE) | Low — auto-refresh |
| Kimi | Static API key | None — never expires |

## Troubleshooting

For detailed troubleshooting, consult `references/troubleshooting.md` (in the same directory as this SKILL.md). Common issues:

- **"No API provider registered for api: undefined"** -- Missing `api` field in provider config
- **"API key not valid" with Gemini subscription** -- Wrong API type; use `google-gemini-cli` not `google-generative-ai`
- **Model shows `missing`** -- Model ID mismatch; `gemini-2.5-flash-lite` (no `-preview` suffix)
- **Codex 401 Unauthorized** -- Token expired; re-run OAuth flow via `references/oauth-setup.md`
- **Sub-agent "Unknown model"** -- Provider missing from sub-agent's auth-profile

## Cost Summary

| Setup | Monthly | Notes |
|-------|---------|-------|
| **Claude only** (Max 5x) | $100 | No routing, Opus handles everything |
| **Claude only** (Max 20x) | $200 | No routing, 20x rate limits |
| **Balanced** (Max 20x + Gemini) | $220 | Adds Flash speed + Pro research |
| **Code-focused** (+ ChatGPT Plus) | $240 | Adds Codex for code + math |
| **Full stack** (all 4, ChatGPT Plus) | $250 | Full specialization |
| **Full stack Pro** (all 4, ChatGPT Pro) | $430 | Maximum rate limits |

Source: Artificial Analysis API v4, February 2026. Codex scores estimated (*) from OpenAI blog data. Structured benchmark data available in `references/benchmarks.json`.

## References

| File | Content |
|------|---------|
| [references/oauth-setup.md](references/oauth-setup.md) | Auth setup, OAuth flows, multi-device safety |
| [references/provider-config.md](references/provider-config.md) | openclaw.json, per-agent models.json, Gemini workarounds |
| [references/troubleshooting.md](references/troubleshooting.md) | Common errors and fixes |
| [references/benchmarks.json](references/benchmarks.json) | Raw benchmark data for all models |

---

## 中文说明

# ZeroAPI — 基于订阅的模型路由

将到来的任务路由到各可用提供商中的最优 AI 模型。OpenClaw 负责所有 API 连接——本技能定义的是分类与委派逻辑。按类型对每个任务进行分类，并委派给相应的代理/模型。

## 首次设置

当本技能首次加载时，确定用户可用的提供商：

1. 询问："你拥有哪些 AI 订阅？"（Claude Max 5x/20x、ChatGPT Plus/Pro、Gemini Advanced、Kimi）
2. 将订阅映射到可用的层级（见下表）
3. 禁用缺失提供商对应的层级——这些决策步骤将被跳过
4. 与用户确认当前生效的配置

如果只有 Claude 可用，则所有任务都留在 Opus 上。无需路由——但在判断任务复杂度时，冲突解决与协作模式仍然适用。

要在设置后验证提供商是否确实可用，请让用户运行：
```bash
openclaw models status
```
任何显示为 `missing` 或 `auth_expired` 的模型均不可用。在用户修复之前，将其从你当前生效的层级中移除。

完整的提供商配置细节，请查阅 `references/provider-config.md`（与本 SKILL.md 位于同一目录）。

## 模型层级

| 层级 | 模型 | OpenClaw ID | 速度 | TTFT | 智能 | 上下文 | 最擅长 |
|------|-------|-------------|-------|------|-------------|---------|---------|
| SIMPLE | Gemini 2.5 Flash-Lite | `google-gemini-cli/gemini-2.5-flash-lite` | 495 tok/s | 0.23s | 21.6 | 1M | 低延迟探活、琐碎的格式化任务 |
| FAST | Gemini 3 Flash | `google-gemini-cli/gemini-3-flash-preview` | 206 tok/s | 12.75s | 46.4 | 1M | 指令遵循、结构化输出、心跳 |
| RESEARCH | Gemini 3 Pro | `google-gemini-cli/gemini-3-pro-preview` | 131 tok/s | 29.59s | 48.4 | 1M | 科学研究、长上下文分析 |
| CODE | GPT-5.3 Codex | `openai-codex/gpt-5.3-codex` | 113 tok/s | 20.00s | 51.5 | 200K | 代码生成、数学（99.0） |
| DEEP | Claude Opus 4.6 | `anthropic/claude-opus-4-6` | 67 tok/s | 1.76s | 53.0 | 200K | 推理、规划、判断 |
| ORCHESTRATE | Kimi K2.5 | `kimi-coding/k2p5` | 39 tok/s | 1.65s | 46.7 | 128K | 多代理编排（TAU-2: 0.959） |

**关键基准分数**（越高越好）：
- **GPQA**（科学）：Gemini Pro 0.908、Opus 0.769、Codex 0.738*
- **Coding**（SWE-bench）：Codex 49.3*、Opus 43.3、Gemini Pro 35.1
- **Math**（AIME '25）：Codex 99.0*、Gemini Flash 97.0、Opus 54.0
- **IFBench**（指令遵循）：Gemini Flash 0.780、Opus 0.639、Codex 0.590*
- **TAU-2**（代理式工具使用）：Kimi K2.5 0.959、Codex 0.811*、Opus 0.780

标有 * 的分数为根据厂商报告估算，未经独立验证。来源：Artificial Analysis API v4，2026 年 2 月。结构化数据见 `benchmarks.json`。

## 决策算法

对每个到来的任务，按顺序逐一执行以下 9 个步骤。**第一个**匹配者胜出。如果所需模型不可用，则跳过该步骤并继续下一步。

**步骤 1 的 token 数估算**：统计输入中的字符数并除以 4。100k tokens ≈ 400,000 字符。如果用户粘贴了大文件、长文档，或者说"分析整个仓库"，则假定其超过 100k。

| 步骤 | 信号 | 路由至 | 回退 |
|------|---------|----------|-----------|
| 1. 上下文 >100k tokens | 大文件、长文档、批量、CSV、日志转储、整个代码库、"分析这个 PDF" | RESEARCH（Pro，1M 上下文） | Opus（200K） |
| 2. 数学 / 证明 | calculate、solve、equation、proof、integral、probability、optimize、formula | CODE（Codex，Math 99.0） | Flash（97.0）、Opus |
| 3. 编写代码 | write code、implement、function、class、refactor、script、migration、test、PR、diff | CODE（Codex，Coding 49.3） | Opus |
| 4. 代码审查 / 架构 | review、audit、architecture、design、trade-off、security review、best practice | DEEP（Opus，Intel 53.0） | 留在主模型 |
| 5. 速度关键 / 琐碎 | quick、fast、simple、format、convert、summarize、list、extract、translate、one-liner | FAST（Flash，206 tok/s） | Flash-Lite、Opus |
| 6. 研究 / 科学 | research、find out、explain、compare、analyze、paper、evidence、fact-check、deep dive | RESEARCH（Pro，GPQA 0.908） | Opus |
| 7. 多步工具流水线 | orchestrate、coordinate、pipeline、workflow、chain、parallel、fan-out | ORCHESTRATE（Kimi，TAU-2 0.959） | Codex、Opus |
| 8. 结构化输出 | follow rules exactly、JSON schema、strict template、structured、checklist、table | FAST（Flash，IFBench 0.780） | Opus |
| 9. 默认 | 无明确匹配 | DEEP（Opus，Intel 53.0） | 最稳妥的全能选手 |

**步骤 5 说明**：对于亚秒级 TTFT 需求（探活、健康检查），使用 SIMPLE（Flash-Lite，0.23s TTFT）。对于心跳与定时任务，使用 FAST（Flash）——其指令遵循更好（IFBench 0.780）。

### 消歧示例

当一个任务匹配多个步骤时：
- "分析这份 200 页的 PDF 并为它写一个 Python 解析器" —— 步骤 1 胜出（上下文大小），路由至 RESEARCH。随后作为后续步骤将代码编写委派给 CODE。
- "快速求解这个积分" —— 步骤 2 胜过步骤 5（数学优先于速度）。
- "为这个 API 生成一个 JSON schema" —— 步骤 8 胜出（结构化输出，而非编写代码）。
- "审查这段代码并重构认证模块" —— 审查部分由步骤 4 胜出，随后重构由步骤 3 处理（委派给 CODE）。

## 何时不应路由

在以下情况下，请勿离开当前模型：

1. **用户明确请求某个模型。** "用 Opus 来做这个"或"不要委派这个"——始终尊重直接指令。
2. **安全敏感任务。** 如果任务涉及凭据、私钥、机密或个人身份数据，请将其留在主代理上。不要将敏感内容发送给子代理。
3. **调试特定模型。** 如果用户正在测试或比较模型行为，路由至他们指定的模型。
4. **对话中途的连续性。** 在多轮对话中，当用户提出一个快速的后续问题时，不要仅因为后续问题"简单"就切换模型。除非用户明确要求委派，否则留在当前模型上以保持上下文连续性。

## 冲突解决

当多个步骤看起来都匹配时，按以下优先级规则解决：

1. **判断力优先于速度。** 如果任务存在歧义、细微差别或风险——留在 Opus 上。
2. **专才优先于通才。** 如果某个模型在正好对应的任务类型上有突出的基准成绩，优先选用它。
3. **编写代码 —— Codex。代码审查 —— Opus。** 编写与评判使用不同的模型。
4. **上下文溢出 —— Gemini。** 只有 Gemini 模型能处理 1M 上下文。
5. **交互式任务看重 TTFT。** Flash-Lite（0.23s）、Kimi（1.65s）和 Opus（1.76s）响应快。Codex（20s）和 Pro（29.59s）启动慢——不要用它们做快速的一来一回。
6. **真正难分高下时 —— Opus。** 通用智能最高，出现细微错误的风险最低。

## 子代理委派

使用 OpenClaw 的代理系统进行委派：

```text
/agent <agent-id> <instruction>
```

1. 你发送 `/agent codex <instruction>` —— OpenClaw 以该指令生成子代理。
2. 子代理在自己的工作区中运行并返回文本响应。
3. 子代理**不**共享你的对话上下文或工作区文件。请在指令中传递所有必要的上下文。

**需要传递的内容**：具体任务、相关代码片段、输出格式预期以及约束条件。

### 示例

```text
/agent codex Write a Python function that parses RFC 3339 timestamps with timezone support. Return only the code.

/agent gemini-researcher Analyze the differences between SQLite WAL mode and journal mode. Include benchmarks and a recommendation.

/agent gemini-fast Convert the following list into a markdown table with columns: Name, Role, Status.

/agent kimi-orchestrator Coordinate: (1) gemini-researcher gathers data on X, (2) codex writes a parser, (3) report results.
```

## 错误处理与重试

1. **超时**（60 秒内无响应）：在同一模型上重试一次。如果再次失败，回退到下一个备选。
2. **认证错误**（401/403）：**不要**重试——立即回退到下一个备选，并提示用户重新认证。参见 `references/oauth-setup.md`。
3. **速率限制**（429）：等待 30 秒，重试一次。如果仍受限，回退到下一个备选。
4. **不完整/无意义的响应**：重试一次。如果仍然损坏，回退到下一个备选。
5. **模型不可用**：完全跳过该层级并继续。

**最大重试次数**：在同一模型上重试 1 次，然后切换到下一个备选。如果所有备选都失败，则留在 Opus 上。所有备选累计的重试次数切勿超过 3 次。

当触发回退时，简要告知用户：
> "Codex 不可用，改为路由到 Opus。"

## 多轮对话路由

- 对于同一主题的后续消息，**留在同一模型上**。上下文连续性比最优模型选择更重要。
- **仅当任务类型明显改变时才重新路由。** 例如：用户讨论架构（Opus）—— 然后说"现在写实现"—— 将代码编写委派给 Codex。

在对话中途切换模型时：
1. 总结当前对话中的相关上下文。
2. 将该摘要作为委派指令的一部分传递。
3. 在原模型（Opus）上继续，并知悉子代理产出的内容。

## 工作区隔离

- 子代理无法读取你的文件——请将内容粘贴进指令中。
- 子代理无法写入你的工作区——输出以文本形式返回。
- 子代理之间不共享任何内容——设计上即完全隔离。

## 协作模式

| 模式 | 流程 | 何时使用 |
|---------|------|----------|
| 流水线 | 研究代理 —— 主代理 —— 代码代理 | 任务需要在实现前先收集事实 |
| 并行 + 合并 | 主代理生成 代码（方案 A）+ 研究（方案 B），然后合并 | 探索多种解决方案或时间紧迫时 |
| 对抗式审查 | 代码代理编写 —— 主代理评判 —— 代码代理修改 | 安全敏感或生产关键代码 |
| 编排式（Kimi） | `/agent kimi-orchestrator Plan and execute: <task>` | 复杂依赖图中涉及 3 个以上代理（Kimi：39 tok/s 最慢，但 TAU-2 0.959 最佳） |
对于在复杂依赖图中需要 3 个以上代理的任务，选择此模式。注意：Kimi 最慢（39 tok/s），但在工具编排上最佳（TAU-2: 0.959）。

## 回退链

当某个模型不可用或受速率限制时，按可靠性顺序逐级回退。

### 完整组合（4 个提供商）
| 任务类型 | 主选 | 回退 1 | 回退 2 | 回退 3 |
|-----------|---------|------------|------------|------------|
| 推理 | Opus | Gemini Pro | Codex | Kimi K2.5 |
| 代码 | Codex | Opus | Gemini Pro | Kimi K2.5 |
| 研究 | Gemini Pro | Opus | Codex | Kimi K2.5 |
| 快速任务 | Flash-Lite | Flash | Opus | Codex |
| 代理式 | Kimi K2.5 | Codex | Gemini Pro | Opus |

**重要**：始终使用跨提供商的回退。同提供商回退（例如 Gemini Pro —— Flash）有助于应对特定模型的问题，但无法应对提供商整体故障。每条回退链都应至少跨越 2 个不同的提供商。

### Claude + Gemini（2 个提供商）
| 任务类型 | 主选 | 回退 1 | 回退 2 |
|-----------|---------|------------|------------|
| 推理 | Opus | Gemini Pro | — |
| 代码 | Opus | Gemini Pro | — |
| 研究 | Gemini Pro | Opus | — |
| 快速任务 | Flash-Lite | Flash | Opus |

### Claude + Codex（2 个提供商）
| 任务类型 | 主选 | 回退 1 |
|-----------|---------|------------|
| 推理 | Opus | Codex |
| 代码 | Codex | Opus |
| 其他一切 | Opus | Codex |

### 仅 Claude（1 个提供商）
所有任务都路由到 Opus。无需回退。

## 提供商设置

关于认证设置、OAuth 流程（包括无头 VPS）以及多设备安全细节，请查阅 `references/oauth-setup.md`（与本 SKILL.md 位于同一目录）。

关于提供商配置（openclaw.json、各代理的 models.json、Google Gemini 变通方案），请查阅 `references/provider-config.md`。

快速参考：

| 提供商 | 认证方式 | 维护成本 |
|----------|-----------|-------------|
| Anthropic | Setup-token（OAuth） | 低 —— 自动刷新 |
| Google Gemini | OAuth（CLI 插件） | 极低 —— 长期有效令牌 |
| OpenAI Codex | OAuth（ChatGPT PKCE） | 低 —— 自动刷新 |
| Kimi | 静态 API 密钥 | 无 —— 永不过期 |

## 故障排查

详细的故障排查请查阅 `references/troubleshooting.md`（与本 SKILL.md 位于同一目录）。常见问题：

- **"No API provider registered for api: undefined"** —— 提供商配置中缺少 `api` 字段
- **使用 Gemini 订阅时出现 "API key not valid"** —— API 类型错误；应使用 `google-gemini-cli` 而非 `google-generative-ai`
- **模型显示为 `missing`** —— 模型 ID 不匹配；应为 `gemini-2.5-flash-lite`（不带 `-preview` 后缀）
- **Codex 401 Unauthorized** —— 令牌过期；通过 `references/oauth-setup.md` 重新运行 OAuth 流程
- **子代理 "Unknown model"** —— 子代理的 auth-profile 中缺少该提供商

## 成本汇总

| 配置 | 每月 | 备注 |
|-------|---------|-------|
| **仅 Claude**（Max 5x） | $100 | 无路由，Opus 处理一切 |
| **仅 Claude**（Max 20x） | $200 | 无路由，20x 速率限制 |
| **均衡**（Max 20x + Gemini） | $220 | 增加 Flash 速度 + Pro 研究能力 |
| **代码导向**（+ ChatGPT Plus） | $240 | 增加 Codex 用于代码 + 数学 |
| **完整组合**（全部 4 个，ChatGPT Plus） | $250 | 完整的专才分工 |
| **完整组合 Pro**（全部 4 个，ChatGPT Pro） | $430 | 最高速率限制 |

来源：Artificial Analysis API v4，2026 年 2 月。Codex 分数根据 OpenAI 博客数据估算（*）。结构化基准数据见 `references/benchmarks.json`。

## 参考资料

| 文件 | 内容 |
|------|---------|
| [references/oauth-setup.md](references/oauth-setup.md) | 认证设置、OAuth 流程、多设备安全 |
| [references/provider-config.md](references/provider-config.md) | openclaw.json、各代理的 models.json、Gemini 变通方案 |
| [references/troubleshooting.md](references/troubleshooting.md) | 常见错误及修复 |
| [references/benchmarks.json](references/benchmarks.json) | 所有模型的原始基准数据 |
