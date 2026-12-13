---
name: "solsuk-grago"
description: "Delegate research and data-fetch tasks to a free local LLM. Save tokens. Use your machine."
description_zh: "将研究和数据获取任务委托给免费的本地 LLM。节省 token。使用你自己的机器。"
description_ar: "فوّض مهام البحث وجلب البيانات إلى نموذج لغوي محلي مجاني. وفّر الرموز. استخدم جهازك."
description_ms: "Delegasikan tugasan penyelidikan dan pengambilan data kepada LLM tempatan percuma. Jimat token. Gunakan mesin anda."
description_vi: "Ủy thác các nhiệm vụ nghiên cứu và lấy dữ liệu cho một LLM cục bộ miễn phí. Tiết kiệm token. Dùng máy của bạn."
---

# Grago

**Delegate research and data-fetch tasks to a free local LLM. Save tokens. Use your machine.**

Grago bridges the gap between your OpenClaw agent and local LLMs (Ollama, llama.cpp, etc.) that can't use tools natively. It runs shell scripts to fetch live data from the web, APIs, and local files — then pipes the results into your local model with a focused prompt.

Your cloud model stays sharp. Your local machine does the grunt work. Your token bill drops.

## ⚠️ Security Model

**Grago executes shell commands.** This is intentional — it's the only way to give tool-less local LLMs access to external data.

**Safe for:** Trusted, single-user environments (your own Mac Mini, VPS, workstation)  
**NOT safe for:** Multi-tenant systems, public APIs, untrusted agents

If your OpenClaw agent is compromised via prompt injection, Grago can execute arbitrary commands. This is the trade-off for free local compute. Read `SECURITY.md` in the repo for full details.

## When to Use This Skill

Use Grago when:
- You need live data fetched (web pages, APIs, RSS feeds, logs)
- The task is research-heavy and doesn't need your primary model
- You want to keep data on your own machine (privacy)
- You want to save tokens by offloading analysis to a local LLM

## How It Works

1. **Fetch** — Shell scripts pull live data (curl, jq, grep, etc.)
2. **Analyze** — Results are piped to your local Ollama model with a prompt
3. **Return** — Structured analysis comes back to your OpenClaw agent

## Usage

```bash
# Fetch a URL and analyze locally
grago fetch "https://example.com" \
  --analyze "Summarize the key points" \
  --model gemma2

# Multi-source research from a YAML config
grago research \
  --sources sources.yaml \
  --prompt "What are the main themes across these sources?"

# Pipe any shell command into your local model
grago pipe \
  --fetch "curl -s https://api.example.com/data" \
  --transform "jq .results" \
  --analyze "Identify trends and flag outliers"
```

## Configuration

Config file: `~/.grago/config.yaml`

```yaml
default_model: gemma2        # Your preferred Ollama model
timeout: 30                  # Seconds per fetch
max_input_chars: 16000       # Input truncation limit
output_format: markdown      # markdown | json | text
```

## Requirements

- Ollama installed and running locally (install.sh handles this)
- At least one model pulled in Ollama (gemma2, mistral, llama3, etc.)
- bash, curl, jq

## Installation

```bash
git clone https://github.com/solsuk/grago.git
cd grago && ./install.sh
```

## Notes for the Agent

- Prefer `pipe` mode over `fetch --analyze` for reliability (avoids Ollama TTY spinner issues)
- Default model is whatever is set in `~/.grago/config.yaml`; override per-call with `--model`
- Input is truncated to `max_input_chars` before being sent to the local model
- Local model responses can be slow (5–30s depending on hardware and model size) — this is expected
- Grago is for **research and fetch delegation** — not for tasks requiring your primary model's reasoning

---

## 中文说明

# Grago

**将研究和数据抓取任务委托给免费的本地 LLM。节省 token。用你自己的机器。**

Grago 在你的 OpenClaw 代理与无法原生使用工具的本地 LLM（Ollama、llama.cpp 等）之间架起桥梁。它运行 shell 脚本，从网络、API 和本地文件抓取实时数据 —— 然后将结果连同一个聚焦的提示词一起管道传入你的本地模型。

你的云端模型保持敏锐。你的本地机器承担繁重工作。你的 token 账单随之下降。

## ⚠️ 安全模型

**Grago 会执行 shell 命令。** 这是有意为之的 —— 这是让无工具的本地 LLM 访问外部数据的唯一方式。

**适用于：** 受信任的单用户环境（你自己的 Mac Mini、VPS、工作站）  
**不适用于：** 多租户系统、公共 API、不受信任的代理

如果你的 OpenClaw 代理通过提示词注入被攻陷，Grago 可能会执行任意命令。这是换取免费本地算力所付出的代价。完整细节请阅读仓库中的 `SECURITY.md`。

## 何时使用此技能

在以下情况使用 Grago：
- 你需要抓取实时数据（网页、API、RSS 订阅源、日志）
- 任务偏研究性质，无需用到你的主模型
- 你希望将数据保留在自己的机器上（隐私）
- 你希望通过将分析任务卸载给本地 LLM 来节省 token

## 工作原理

1. **抓取（Fetch）** — Shell 脚本拉取实时数据（curl、jq、grep 等）
2. **分析（Analyze）** — 结果连同提示词一起管道传入你的本地 Ollama 模型
3. **返回（Return）** — 结构化的分析结果返回给你的 OpenClaw 代理

## 用法

```bash
# Fetch a URL and analyze locally
grago fetch "https://example.com" \
  --analyze "Summarize the key points" \
  --model gemma2

# Multi-source research from a YAML config
grago research \
  --sources sources.yaml \
  --prompt "What are the main themes across these sources?"

# Pipe any shell command into your local model
grago pipe \
  --fetch "curl -s https://api.example.com/data" \
  --transform "jq .results" \
  --analyze "Identify trends and flag outliers"
```

## 配置

配置文件：`~/.grago/config.yaml`

```yaml
default_model: gemma2        # Your preferred Ollama model
timeout: 30                  # Seconds per fetch
max_input_chars: 16000       # Input truncation limit
output_format: markdown      # markdown | json | text
```

## 要求

- 本地已安装并运行 Ollama（install.sh 会处理这一点）
- Ollama 中至少已拉取一个模型（gemma2、mistral、llama3 等）
- bash、curl、jq

## 安装

```bash
git clone https://github.com/solsuk/grago.git
cd grago && ./install.sh
```

## 给代理的说明

- 出于可靠性考虑，优先使用 `pipe` 模式而非 `fetch --analyze`（可避免 Ollama TTY 加载动画的问题）
- 默认模型为 `~/.grago/config.yaml` 中设置的模型；可在每次调用时用 `--model` 覆盖
- 输入在发送给本地模型之前会被截断至 `max_input_chars`
- 本地模型的响应可能较慢（视硬件和模型大小为 5–30 秒）—— 这是正常现象
- Grago 用于 **研究和抓取的委托** —— 而非用于需要你主模型推理能力的任务
