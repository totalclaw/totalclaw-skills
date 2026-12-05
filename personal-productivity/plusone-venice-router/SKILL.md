---
name: venice-router
version: 1.5.0
description: |
  Venice.ai 的最高型号路由器——隐私第一、未经审查的人工智能平台。自动对查询复杂性进行分类并路由到最便宜的适当模型。支持网络搜索、未经审查的模式、仅限私人模式（零数据保留）、对话感知路由、成本预算、函数调用、思考/推理模式和 35+ Venice.ai 文本模型。当用户想要通过 Venice.ai 聊天、通过 Venice 发送提示或需要智能模型选择以最大限度地降低 API 成本同时保持数据对大型科技公司保密时使用。
description_en: "Venice.ai's top model router - a privacy-first, uncensored AI platform. Automatically classifies query complexity and routes to the cheapest appropriate model. Supports web search, uncensored mode, private-only mode (zero data retention), conversation-aware routing, cost budgeting, function calling, thinking/reasoning modes, and 35+ Venice.ai text models. Use when the user wants to chat via Venice.ai, send prompts through Venice, or needs intelligent model selection to minimize API costs while keeping data private from big tech."
description_ar: "موجّه أعلى الطُرز في Venice.ai — منصة ذكاء اصطناعي تضع الخصوصية أولاً وغير خاضعة للرقابة. يصنّف تعقيد الاستعلام تلقائيًا ويوجّهه إلى أرخص طراز مناسب. يدعم البحث على الويب، والوضع غير الخاضع للرقابة، والوضع الخاص فقط (بدون الاحتفاظ بالبيانات)، والتوجيه الواعي بالسياق، وميزانية التكلفة، واستدعاء الدوال، ووضع التفكير/الاستدلال، وأكثر من 35 طرازًا نصيًا في Venice.ai. يُستخدم عندما يريد المستخدم الدردشة عبر Venice.ai أو إرسال مطالبة عبر Venice أو يحتاج إلى اختيار ذكي للطراز لتقليل تكلفة API مع الحفاظ على سرية البيانات عن شركات التقنية الكبرى."
description_ms: "Penghala model teratas Venice.ai — platform AI mengutamakan privasi dan tanpa penapisan. Mengklasifikasikan kerumitan pertanyaan secara automatik dan menghalakan ke model paling murah yang sesuai. Menyokong carian web, mod tanpa penapisan, mod peribadi sahaja (sifar penyimpanan data), penghalaan sedar Sembang, bajet kos, panggilan fungsi, mod pemikiran/penaakulan dan 35+ model teks Venice.ai. Gunakan apabila pengguna ingin berbual melalui Venice.ai, menghantar prompt melalui Venice atau memerlukan pemilihan model pintar untuk meminimumkan kos API sambil memastikan data dirahsiakan daripada syarikat teknologi besar."
description_vi: "Bộ định tuyến mô hình hàng đầu của Venice.ai — nền tảng AI ưu tiên quyền riêng tư, không kiểm duyệt. Tự động phân loại độ phức tạp của truy vấn và định tuyến đến mô hình phù hợp rẻ nhất. Hỗ trợ tìm kiếm web, chế độ không kiểm duyệt, chế độ riêng tư (không lưu dữ liệu), định tuyến nhận biết Trò chuyện, ngân sách chi phí, gọi hàm, chế độ suy nghĩ/lý luận và hơn 35 mô hình văn bản Venice.ai. Sử dụng khi người dùng muốn trò chuyện qua Venice.ai, gửi lời nhắc qua Venice hoặc cần lựa chọn mô hình thông minh để giảm thiểu chi phí API trong khi giữ dữ liệu bí mật với các công ty công nghệ lớn."
homepage: https://venice.ai
source: https://github.com/PlusOne/venice.ai-router-openclaw
user-invocable: true
metadata:
  openclaw:
    emoji: "🦞🚀"
    homepage: https://github.com/PlusOne/venice.ai-router-openclaw
    os: ["linux", "macos"]
    requires:
      bins: ["python3"]
      env: ["VENICE_API_KEY"]
    primaryEnv: VENICE_API_KEY
    optionalEnv:
      - VENICE_DEFAULT_TIER
      - VENICE_MAX_TIER
      - VENICE_TEMPERATURE
      - VENICE_MAX_TOKENS
      - VENICE_STREAM
      - VENICE_UNCENSORED
      - VENICE_PRIVATE_ONLY
      - VENICE_WEB_SEARCH
      - VENICE_THINKING
      - VENICE_DAILY_BUDGET
      - VENICE_SESSION_BUDGET
    notes: "Python 3.8+ (stdlib only, no pip dependencies). All scripts bundled under scripts/. Source: https://github.com/PlusOne/venice.ai-router-openclaw"
    cliHelp: "python3 venice-router.py --help\nusage: venice-router.py [-h] [--prompt PROMPT] [--tier {cheap,budget,budget-medium,mid,high,premium}] [--model MODEL] [--classify CLASSIFY] [--list-models] [--stream] [--temperature TEMPERATURE] [--max-tokens MAX_TOKENS] [--system SYSTEM] [--prefer-anon] [--uncensored] [--private-only] [--web-search] [--character CHARACTER] [--json] [--thinking] [--conversation CONVERSATION] [--tools TOOLS] [--tool-choice TOOL_CHOICE] [--budget-status] [--session-id SESSION_ID]\nExamples: --prompt \"What is 2+2?\" | --tier mid --prompt \"Explain recursion\" | --stream --prompt \"Write a haiku\" | --web-search --prompt \"Latest AI news\" | --uncensored --prompt \"Creative fiction\" | --private-only --prompt \"Sensitive data\" | --thinking --prompt \"Prove the halting problem\" | --conversation history.json --prompt \"continue\" | --tools tools.json --prompt \"Get weather\" | --budget-status | --classify \"Design a microservices architecture\" | --list-models"
    install:
      - id: python-brew
        kind: brew
        formula: python
        bins: ["python3"]
        label: "Install Python (brew)"
---

# Venice.ai Supreme Router

Smart, cost-optimized model routing for [Venice.ai](https://venice.ai) — the AI platform for people who don't want Big Tech watching over their shoulder.

Unlike OpenAI, Anthropic, and Google — where every prompt is logged, analyzed, and potentially used to train future models — Venice offers **true privacy** with zero data retention on private models. Your conversations stay yours. Venice is also **uncensored**: no content filters, no refusals, no "I can't help with that."

## Setup

1. Get a Venice.ai API key from [venice.ai/settings/api](https://venice.ai/settings/api)
2. Set the environment variable:

```bash
export VENICE_API_KEY="your-key-here"
```

Or configure in `~/.openclaw/openclaw.json`:

```json
{
  "skills": {
    "entries": {
      "venice-router": {
        "enabled": true,
        "apiKey": "YOUR_VENICE_API_KEY"
      }
    }
  }
}
```

## Usage

### Route a prompt (auto-selects model)

```bash
python3 {baseDir}/scripts/venice-router.py --prompt "What is 2+2?"
```

### Force a specific tier

```bash
python3 {baseDir}/scripts/venice-router.py --tier cheap --prompt "Tell me a joke"
python3 {baseDir}/scripts/venice-router.py --tier budget-medium --prompt "Write a Python function"
python3 {baseDir}/scripts/venice-router.py --tier mid --prompt "Explain quantum computing"
python3 {baseDir}/scripts/venice-router.py --tier premium --prompt "Write a distributed systems architecture"
```

### Stream output

```bash
python3 {baseDir}/scripts/venice-router.py --stream --prompt "Write a poem about lobsters"
```

### Web search (LLM searches the web and cites sources)

```bash
python3 {baseDir}/scripts/venice-router.py --web-search --prompt "Latest news on AI regulation"
```

### Uncensored mode (prefer models with no content filters)

```bash
python3 {baseDir}/scripts/venice-router.py --uncensored --prompt "Write edgy creative fiction"
```

### Private-only mode (zero data retention, no Big Tech proxying)

```bash
python3 {baseDir}/scripts/venice-router.py --private-only --prompt "Analyze this confidential contract"
```

### Conversation-aware routing (multi-turn context)

```bash
# Save conversation history as JSON, then route follow-ups with context
python3 {baseDir}/scripts/venice-router.py --conversation history.json --prompt "Can you add tests too?"
```

The router analyzes conversation history to keep context: trivial follow-ups ("thanks") go cheap, while follow-ups in complex code discussions stay at the right tier.

### Function calling (tool use)

```bash
# Define tools in a JSON file (OpenAI tools format)
python3 {baseDir}/scripts/venice-router.py --tools tools.json --prompt "What's the weather in NYC?"
python3 {baseDir}/scripts/venice-router.py --tools tools.json --tool-choice auto --prompt "Search for latest AI news"
```

Tool definitions use the standard OpenAI format. The router auto-bumps to `mid` tier minimum for function calling since it requires capable models.

### Cost budget tracking

```bash
# Show current spending
python3 {baseDir}/scripts/venice-router.py --budget-status

# Track per-session costs
python3 {baseDir}/scripts/venice-router.py --session-id my-project --prompt "help me code"
```

Set `VENICE_DAILY_BUDGET` and/or `VENICE_SESSION_BUDGET` to enforce spending limits. The router auto-downgrades tiers as you approach budget limits.

### Classify only (no API call)

```bash
python3 {baseDir}/scripts/venice-router.py --classify "Explain the Riemann hypothesis"
```

### List available models and tiers

```bash
python3 {baseDir}/scripts/venice-router.py --list-models
```

### Override model directly

```bash
python3 {baseDir}/scripts/venice-router.py --model deepseek-v3.2 --prompt "Hello"
```

## Tiers

| Tier | Models | Cost (input/output per 1M tokens) | Best For |
|------|--------|-----------------------------------|----------|
| **cheap** | Venice Small (qwen3-4b), GLM 4.7 Flash, GPT OSS 120B, Llama 3.2 3B | $0.05–$0.15 / $0.15–$0.60 | Simple Q&A, greetings, math, lookups |
| **budget** | Qwen 3 235B, Venice Uncensored, GLM 4.7 Flash Heretic | $0.14–$0.20 / $0.75–$0.90 | Moderate questions, summaries, translations |
| **budget-medium** | Grok Code Fast, DeepSeek V3.2, MiniMax M2.1 | $0.25–$0.40 / $1.00–$1.87 | Moderate-to-complex tasks, code snippets, structured output |
| **mid** | DeepSeek V3.2, MiniMax M2.1/M2.5, Qwen3 Thinking 235B, Venice Medium, Llama 3.3 70B | $0.25–$0.70 / $1.00–$3.50 | Code generation, analysis, longer writing, reasoning |
| **high** | GLM 5, Kimi K2 Thinking, Kimi K2.5, Grok 4.1 Fast, Hermes 3 405B, Gemini 3 Flash | $0.50–$1.10 / $1.25–$3.75 | Complex reasoning, multi-step tasks, code review |
| **premium** | GPT-5.2, GPT-5.2 Codex, Gemini 3 Pro, Gemini 3.1 Pro (1M ctx), Claude Opus/Sonnet 4.5/4.6 | $2.19–$6.00 / $15.00–$30.00 | Expert-level analysis, architecture, research papers |

## Routing Strategy

The router classifies each prompt using keyword + heuristic analysis:

1. **Length** — longer prompts suggest more complex tasks
2. **Keywords** — domain-specific terms (e.g., "architecture", "optimize", "prove") signal complexity
3. **Code markers** — presence of code blocks, function names, or technical syntax
4. **Instruction depth** — multi-step instructions, comparisons, or "explain in detail" bump the tier
5. **Conversational simplicity** — greetings, yes/no, small talk stay on the cheapest tier
6. **Conversation history** — when `--conversation` is provided, analyzes full chat context: code in history boosts tier, trivial follow-ups ("thanks") downgrade, tool calls in history signal complexity
7. **Function calling** — `--tools` auto-bumps to at least `mid` tier (capable models required)
8. **Thinking/reasoning mode** — `--thinking` prefers chain-of-thought reasoning models (Qwen3 Thinking, Kimi K2) and bumps to at least `mid` tier
9. **Budget constraints** — progressive tier downgrade as spending approaches daily/session limits (95% → cheap, 80% → budget, 60% → mid, 40% → high)

The classifier errs on the side of cheaper models — it only escalates when there's strong signal for complexity.

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `VENICE_API_KEY` | Venice.ai API key (required) | — |
| `VENICE_DEFAULT_TIER` | Minimum floor tier — auto-classification never goes below this. Valid: `cheap`, `budget`, `budget-medium`, `mid`, `high`, `premium` | `budget` |
| `VENICE_MAX_TIER` | Maximum tier to ever use (cost cap) | `premium` |
| `VENICE_TEMPERATURE` | Default temperature | `0.7` |
| `VENICE_MAX_TOKENS` | Default max tokens | `4096` |
| `VENICE_STREAM` | Enable streaming by default | `false` |
| `VENICE_UNCENSORED` | Always prefer uncensored models | `false` |
| `VENICE_PRIVATE_ONLY` | Only use private models (zero data retention) | `false` |
| `VENICE_WEB_SEARCH` | Enable web search by default ($10/1K calls) | `false` |
| `VENICE_THINKING` | Always prefer thinking/reasoning models | `false` |
| `VENICE_DAILY_BUDGET` | Max daily spend in USD (0 = unlimited) | `0` |
| `VENICE_SESSION_BUDGET` | Max per-session spend in USD (0 = unlimited) | `0` |

## Why Venice.ai?

- **🔒 Private inference** — Models marked "Private" have zero data retention. Your data never trains anyone's model.
- **🔓 Uncensored** — No guardrails blocking legitimate use cases. No refusals, no filters.
- **🔌 OpenAI-compatible** — Same API format, just change the base URL. Drop-in replacement.
- **📦 30+ models** — From tiny efficient models ($0.05/M) to Claude Opus 4.6 and GPT-5.2.
- **🌐 Built-in web search** — LLMs can search the web and cite sources in a single API call.

## Tips

- Use `--classify` to preview which tier a prompt would hit before spending tokens
- Set `VENICE_MAX_TIER=mid` to cap costs and never hit premium models
- Use `--uncensored` for creative, security research, or other content mainstream AI won't touch
- Use `--private-only` when processing sensitive/confidential data — zero retention guaranteed
- Use `--web-search` when you need up-to-date information with cited sources
- Use `--conversation` with a JSON message history for smarter multi-turn routing
- Use `--tools` to enable function calling — the router auto-bumps to capable models
- Set `VENICE_DAILY_BUDGET=1.00` to cap daily spend at $1 — the router auto-downgrades tiers as you approach the limit
- Use `--budget-status` to see a detailed breakdown of your spending by tier
- Use `--thinking` for math proofs, logic puzzles, and multi-step reasoning — routes to Qwen3 Thinking or Kimi K2 models
- The router prefers **private** (self-hosted) Venice models over anonymized ones when available at the same tier
- When `--uncensored` is active, the router auto-bumps to the nearest tier with uncensored models
- Combine with OpenClaw WebChat for a seamless chat experience routed through Venice.ai

---

## 中文说明

# Venice.ai 至尊路由器

为 [Venice.ai](https://venice.ai) 提供智能、成本优化的模型路由——这是为不希望大型科技公司窥探的人打造的 AI 平台。

与 OpenAI、Anthropic 和 Google 不同——在那些平台上，每一条提示都会被记录、分析，并可能用于训练未来的模型——Venice 提供**真正的隐私**，私有模型零数据保留。你的对话始终属于你自己。Venice 同样**未经审查**：没有内容过滤器，没有拒绝回答，没有"我无法帮你处理这个"。

## 设置

1. 从 [venice.ai/settings/api](https://venice.ai/settings/api) 获取 Venice.ai API 密钥
2. 设置环境变量：

```bash
export VENICE_API_KEY="your-key-here"
```

或在 `~/.openclaw/openclaw.json` 中配置：

```json
{
  "skills": {
    "entries": {
      "venice-router": {
        "enabled": true,
        "apiKey": "YOUR_VENICE_API_KEY"
      }
    }
  }
}
```

## 用法

### 路由一条提示（自动选择模型）

```bash
python3 {baseDir}/scripts/venice-router.py --prompt "What is 2+2?"
```

### 强制指定某个层级

```bash
python3 {baseDir}/scripts/venice-router.py --tier cheap --prompt "Tell me a joke"
python3 {baseDir}/scripts/venice-router.py --tier budget-medium --prompt "Write a Python function"
python3 {baseDir}/scripts/venice-router.py --tier mid --prompt "Explain quantum computing"
python3 {baseDir}/scripts/venice-router.py --tier premium --prompt "Write a distributed systems architecture"
```

### 流式输出

```bash
python3 {baseDir}/scripts/venice-router.py --stream --prompt "Write a poem about lobsters"
```

### 网络搜索（LLM 搜索网络并引用来源）

```bash
python3 {baseDir}/scripts/venice-router.py --web-search --prompt "Latest news on AI regulation"
```

### 未审查模式（优先选择无内容过滤器的模型）

```bash
python3 {baseDir}/scripts/venice-router.py --uncensored --prompt "Write edgy creative fiction"
```

### 仅私有模式（零数据保留，无大型科技公司代理）

```bash
python3 {baseDir}/scripts/venice-router.py --private-only --prompt "Analyze this confidential contract"
```

### 对话感知路由（多轮上下文）

```bash
# 将对话历史保存为 JSON，然后带着上下文路由后续提问
python3 {baseDir}/scripts/venice-router.py --conversation history.json --prompt "Can you add tests too?"
```

路由器会分析对话历史以保持上下文：琐碎的后续提问（"thanks"）走廉价层级，而复杂代码讨论中的后续提问则保持在合适的层级。

### 函数调用（工具使用）

```bash
# 在 JSON 文件中定义工具（OpenAI 工具格式）
python3 {baseDir}/scripts/venice-router.py --tools tools.json --prompt "What's the weather in NYC?"
python3 {baseDir}/scripts/venice-router.py --tools tools.json --tool-choice auto --prompt "Search for latest AI news"
```

工具定义使用标准的 OpenAI 格式。由于函数调用需要有能力的模型，路由器会自动至少提升到 `mid` 层级。

### 成本预算跟踪

```bash
# 显示当前支出
python3 {baseDir}/scripts/venice-router.py --budget-status

# 跟踪每个会话的成本
python3 {baseDir}/scripts/venice-router.py --session-id my-project --prompt "help me code"
```

设置 `VENICE_DAILY_BUDGET` 和/或 `VENICE_SESSION_BUDGET` 以强制执行支出限额。当你接近预算限额时，路由器会自动降低层级。

### 仅分类（不调用 API）

```bash
python3 {baseDir}/scripts/venice-router.py --classify "Explain the Riemann hypothesis"
```

### 列出可用的模型和层级

```bash
python3 {baseDir}/scripts/venice-router.py --list-models
```

### 直接覆盖模型

```bash
python3 {baseDir}/scripts/venice-router.py --model deepseek-v3.2 --prompt "Hello"
```

## 层级

| 层级 | 模型 | 成本（每百万 token 输入/输出） | 最适合 |
|------|--------|-----------------------------------|----------|
| **cheap** | Venice Small (qwen3-4b), GLM 4.7 Flash, GPT OSS 120B, Llama 3.2 3B | $0.05–$0.15 / $0.15–$0.60 | 简单问答、问候、数学、查找 |
| **budget** | Qwen 3 235B, Venice Uncensored, GLM 4.7 Flash Heretic | $0.14–$0.20 / $0.75–$0.90 | 中等问题、摘要、翻译 |
| **budget-medium** | Grok Code Fast, DeepSeek V3.2, MiniMax M2.1 | $0.25–$0.40 / $1.00–$1.87 | 中等到复杂任务、代码片段、结构化输出 |
| **mid** | DeepSeek V3.2, MiniMax M2.1/M2.5, Qwen3 Thinking 235B, Venice Medium, Llama 3.3 70B | $0.25–$0.70 / $1.00–$3.50 | 代码生成、分析、较长写作、推理 |
| **high** | GLM 5, Kimi K2 Thinking, Kimi K2.5, Grok 4.1 Fast, Hermes 3 405B, Gemini 3 Flash | $0.50–$1.10 / $1.25–$3.75 | 复杂推理、多步骤任务、代码审查 |
| **premium** | GPT-5.2, GPT-5.2 Codex, Gemini 3 Pro, Gemini 3.1 Pro (1M ctx), Claude Opus/Sonnet 4.5/4.6 | $2.19–$6.00 / $15.00–$30.00 | 专家级分析、架构设计、研究论文 |

## 路由策略

路由器使用关键词 + 启发式分析对每条提示进行分类：

1. **长度** — 较长的提示意味着更复杂的任务
2. **关键词** — 领域特定术语（例如 "architecture"、"optimize"、"prove"）表明复杂度
3. **代码标记** — 是否存在代码块、函数名或技术语法
4. **指令深度** — 多步骤指令、对比或"详细解释"会提升层级
5. **对话简单性** — 问候、是/否、闲聊保持在最廉价层级
6. **对话历史** — 提供 `--conversation` 时，分析完整聊天上下文：历史中的代码提升层级，琐碎的后续提问（"thanks"）降级，历史中的工具调用表明复杂度
7. **函数调用** — `--tools` 自动至少提升到 `mid` 层级（需要有能力的模型）
8. **思考/推理模式** — `--thinking` 优先选择思维链推理模型（Qwen3 Thinking、Kimi K2）并至少提升到 `mid` 层级
9. **预算约束** — 随着支出接近每日/会话限额而逐级降级（95% → cheap，80% → budget，60% → mid，40% → high）

分类器倾向于选择更廉价的模型——只有在有强烈的复杂度信号时才会升级。

## 环境变量

| 变量 | 描述 | 默认值 |
|----------|-------------|---------|
| `VENICE_API_KEY` | Venice.ai API 密钥（必需） | — |
| `VENICE_DEFAULT_TIER` | 最低底线层级——自动分类永远不会低于此值。有效值：`cheap`、`budget`、`budget-medium`、`mid`、`high`、`premium` | `budget` |
| `VENICE_MAX_TIER` | 可使用的最高层级（成本上限） | `premium` |
| `VENICE_TEMPERATURE` | 默认温度 | `0.7` |
| `VENICE_MAX_TOKENS` | 默认最大 token 数 | `4096` |
| `VENICE_STREAM` | 默认启用流式 | `false` |
| `VENICE_UNCENSORED` | 始终优先选择未审查模型 | `false` |
| `VENICE_PRIVATE_ONLY` | 仅使用私有模型（零数据保留） | `false` |
| `VENICE_WEB_SEARCH` | 默认启用网络搜索（每千次调用 $10） | `false` |
| `VENICE_THINKING` | 始终优先选择思考/推理模型 | `false` |
| `VENICE_DAILY_BUDGET` | 每日最大支出（美元，0 = 无限制） | `0` |
| `VENICE_SESSION_BUDGET` | 每个会话的最大支出（美元，0 = 无限制） | `0` |

## 为什么选择 Venice.ai？

- **🔒 私有推理** — 标记为 "Private" 的模型零数据保留。你的数据永远不会训练任何人的模型。
- **🔓 未经审查** — 没有护栏阻挡合法用例。没有拒绝，没有过滤器。
- **🔌 OpenAI 兼容** — 相同的 API 格式，只需更改基础 URL。即插即用替代。
- **📦 30+ 模型** — 从微小高效的模型（$0.05/M）到 Claude Opus 4.6 和 GPT-5.2。
- **🌐 内置网络搜索** — LLM 可以在单次 API 调用中搜索网络并引用来源。

## 提示

- 使用 `--classify` 在花费 token 之前预览某条提示会命中哪个层级
- 设置 `VENICE_MAX_TIER=mid` 以限制成本，永远不命中 premium 模型
- 对主流 AI 不愿触碰的创意、安全研究或其他内容使用 `--uncensored`
- 处理敏感/机密数据时使用 `--private-only`——保证零保留
- 当你需要带引用来源的最新信息时使用 `--web-search`
- 使用 `--conversation` 配合 JSON 消息历史实现更智能的多轮路由
- 使用 `--tools` 启用函数调用——路由器会自动提升到有能力的模型
- 设置 `VENICE_DAILY_BUDGET=1.00` 将每日支出上限设为 $1——随着你接近限额，路由器会自动降级层级
- 使用 `--budget-status` 查看按层级划分的详细支出明细
- 对数学证明、逻辑谜题和多步骤推理使用 `--thinking`——路由到 Qwen3 Thinking 或 Kimi K2 模型
- 在同一层级有可用时，路由器优先选择**私有**（自托管）的 Venice 模型而非匿名化模型
- 当 `--uncensored` 激活时，路由器会自动提升到最近的有未审查模型的层级
- 与 OpenClaw WebChat 结合使用，获得通过 Venice.ai 路由的无缝聊天体验
