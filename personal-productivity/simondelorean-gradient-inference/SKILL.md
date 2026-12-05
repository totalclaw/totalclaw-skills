---
name: gradient-inference
description: |
  DigitalOcean Gradient AI 无服务器推理的社区技能（非官方）。
  发现可用的模型和定价，运行聊天完成或响应 API
  带有提示缓存，并生成图像。兼容 OpenAI。
description_en: "Community skill (unofficial) for DigitalOcean Gradient AI serverless inference. Discover available models and pricing, run chat completions or responses with API with prompt caching, and generate images. Compatible with OpenAI."
description_ar: "مهارة مجتمعية (غير رسمية) لاستدلال DigitalOcean Gradient AI بدون خادم. اكتشف النماذج والأسعار المتاحة، وشغّل إكمال المحادثة أو استجابات API مع التخزين المؤقت للمطالبات، وأنشئ الصور. متوافقة مع OpenAI."
description_ms: "Kemahiran komuniti untuk inferens tanpa pelayan DigitalOcean Gradient AI (tidak rasmi). Temui model dan harga yang tersedia, jalankan penyiapan sembang atau respons API dengan cache gesaan, dan jana imej. Serasi dengan OpenAI."
description_vi: "Kỹ năng cộng đồng (không chính thức) cho suy luận không máy chủ DigitalOcean Gradient AI. Khám phá các mô hình và giá khả dụng, chạy hoàn thành trò chuyện hoặc phản hồi API với bộ nhớ đệm gợi ý, và tạo hình ảnh. Tương thích OpenAI."
files: ["scripts/*"]
homepage: https://github.com/Rogue-Iteration/TheBigClaw
metadata:
  clawdbot:
    emoji: "🧠"
    primaryEnv: GRADIENT_API_KEY
    requires:
      env:
        - GRADIENT_API_KEY
      bins:
        - python3
      pip:
        - requests>=2.31.0
        - beautifulsoup4>=4.12.0
  author: Rogue Iteration
  version: "0.1.3"
  tags: ["digitalocean", "gradient-ai", "inferencing", "llm", "chat-completions", "image-generation"]
---

# 🦞 Gradient AI — Serverless Inference

> ⚠️ **This is an unofficial community skill**, not maintained by DigitalOcean. Use at your own risk.

> *"Why manage GPUs when the ocean provides?" — ancient lobster proverb*

Use DigitalOcean's [Gradient Serverless Inference](https://docs.digitalocean.com/products/gradient-ai-platform/how-to/use-serverless-inference/) to call large language models without managing infrastructure. The API is **OpenAI-compatible**, so standard SDKs and patterns work — just point at `https://inference.do-ai.run/v1` and swim.

## Authentication

All requests need a **Model Access Key** in the `Authorization: Bearer` header.

```bash
export GRADIENT_API_KEY="your-model-access-key"
```

**Where to get one:** [DigitalOcean Console](https://cloud.digitalocean.com) → Gradient AI → Model Access Keys → Create Key.

📖 *[Full auth docs](https://docs.digitalocean.com/products/gradient-ai-platform/how-to/use-serverless-inference/#create-a-model-access-key)*

---

## Tools

### 🔍 List Available Models

Window-shop for LLMs before you swipe the card.

```bash
python3 gradient_models.py                    # Pretty table
python3 gradient_models.py --json             # Machine-readable
python3 gradient_models.py --filter "llama"   # Search by name
```

Use this before hardcoding model IDs — models are added and deprecated over time.

**Direct API call:**
```bash
curl -s https://inference.do-ai.run/v1/models \
  -H "Authorization: Bearer $GRADIENT_API_KEY" | python3 -m json.tool
```

📖 *[Models reference](https://docs.digitalocean.com/products/gradient-ai-platform/details/models/)*

---

### 💬 Chat Completions

The classic. Send structured messages (system/user/assistant roles), get a response. OpenAI-compatible, so you probably already know how this works.

```bash
python3 gradient_chat.py \
  --model "openai-gpt-oss-120b" \
  --system "You are a helpful assistant." \
  --prompt "Explain serverless inference in one paragraph."

# Different model
python3 gradient_chat.py \
  --model "llama3.3-70b-instruct" \
  --prompt "Write a haiku about cloud computing."
```

**Direct API call:**
```bash
curl -s https://inference.do-ai.run/v1/chat/completions \
  -H "Authorization: Bearer $GRADIENT_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "openai-gpt-oss-120b",
    "messages": [
      {"role": "system", "content": "You are a helpful assistant."},
      {"role": "user", "content": "Hello!"}
    ],
    "temperature": 0.7,
    "max_tokens": 1000
  }'
```

📖 *[Chat Completions docs](https://docs.digitalocean.com/products/gradient-ai-platform/how-to/use-serverless-inference/#chat-completions)*

---

### ⚡ Responses API (Recommended)

DigitalOcean's [recommended endpoint](https://docs.digitalocean.com/products/gradient-ai-platform/how-to/use-serverless-inference/#responses-api) for new integrations. Simpler request format and supports **prompt caching** — a.k.a. "stop paying twice for the same context."

```bash
# Basic usage
python3 gradient_chat.py \
  --model "openai-gpt-oss-120b" \
  --prompt "Summarize this earnings report." \
  --responses-api

# With prompt caching (saves cost on follow-up queries)
python3 gradient_chat.py \
  --model "openai-gpt-oss-120b" \
  --prompt "Now compare it to last quarter." \
  --responses-api --cache
```

**Direct API call:**
```bash
curl -s https://inference.do-ai.run/v1/responses \
  -H "Authorization: Bearer $GRADIENT_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "openai-gpt-oss-120b",
    "input": "Explain prompt caching.",
    "store": true
  }'
```

**When to use which:**
| | Chat Completions | Responses API |
|---|---|---|
| **Request format** | Array of messages with roles | Single `input` string |
| **Prompt caching** | ❌ | ✅ via `store: true` |
| **Multi-step tool use** | Manual | Built-in |
| **Best for** | Structured conversations | Simple queries, cost savings |

📖 *[Responses API docs](https://docs.digitalocean.com/products/gradient-ai-platform/how-to/use-serverless-inference/#responses-api)*

---

### 🖼️ Generate Images

Turn text prompts into images. Because sometimes a chart isn't enough.

```bash
python3 gradient_image.py --prompt "A lobster trading stocks on Wall Street"
python3 gradient_image.py --prompt "Sunset over the NYSE" --output sunset.png
python3 gradient_image.py --prompt "Fintech logo" --json
```

**Direct API call:**
```bash
curl -s https://inference.do-ai.run/v1/images/generations \
  -H "Authorization: Bearer $GRADIENT_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "dall-e-3",
    "prompt": "A lobster analyzing candlestick charts",
    "n": 1
  }'
```

📖 *[Image generation docs](https://docs.digitalocean.com/products/gradient-ai-platform/how-to/use-serverless-inference/#image-generation)*

---

## 🧠 Model Selection Guide

Not all models are created equal. Choose wisely, young crustacean:

| Model | Best For | Speed | Quality | Context |
|-------|----------|-------|---------|---------|
| `openai-gpt-oss-120b` | Complex reasoning, analysis, writing | Medium | ★★★★★ | 128K |
| `llama3.3-70b-instruct` | General tasks, instruction following | Fast | ★★★★ | 128K |
| `deepseek-r1-distill-llama-70b` | Math, code, step-by-step reasoning | Slow | ★★★★★ | 128K |
| `qwen3-32b` | Quick triage, short tasks | Fastest | ★★★ | 32K |

> **🦞 Pro tip: Cost-aware routing.** Use a fast model (e.g., `qwen3-32b`) to score or triage, then only escalate to a strong model (e.g., `openai-gpt-oss-120b`) when depth is needed. Enable prompt caching for repeated context.

Always run `python3 gradient_models.py` to check what's currently available — the menu changes.

📖 *[Available models](https://docs.digitalocean.com/products/gradient-ai-platform/details/models/)*

---

### 💰 Model Pricing Lookup

Check what models cost *before* you rack up a bill. Scrapes the official [DigitalOcean pricing page](https://docs.digitalocean.com/products/gradient-ai-platform/details/pricing/) — no API key needed.

```bash
python3 gradient_pricing.py                    # Pretty table
python3 gradient_pricing.py --json             # Machine-readable
python3 gradient_pricing.py --model "llama"    # Filter by model name
python3 gradient_pricing.py --no-cache         # Skip cache, fetch live
```

**How it works:**
- Fetches live pricing from DigitalOcean's docs (public page, no auth)
- Caches results for 24 hours in `/tmp/gradient_pricing_cache.json`
- Falls back to a bundled snapshot if the live fetch fails

> **🦞 Pro tip:** Run `python3 gradient_pricing.py --model "gpt-oss"` before choosing a model to see the cost difference between `gpt-oss-120b` ($0.10/$0.70) and `gpt-oss-20b` ($0.05/$0.45) per 1M tokens.

📖 *[Pricing docs](https://docs.digitalocean.com/products/gradient-ai-platform/details/pricing/)*

---

## CLI Reference

All scripts accept `--json` for machine-readable output.

```
gradient_models.py   [--json] [--filter QUERY]
gradient_chat.py     --prompt TEXT [--model ID] [--system TEXT]
                     [--responses-api] [--cache] [--temperature F]
                     [--max-tokens N] [--json]
gradient_image.py    --prompt TEXT [--model ID] [--output PATH]
                     [--size WxH] [--json]
gradient_pricing.py  [--json] [--model QUERY] [--no-cache]
```

## External Endpoints

| Endpoint | Purpose |
|----------|---------|
| `https://inference.do-ai.run/v1/models` | List available models |
| `https://inference.do-ai.run/v1/chat/completions` | Chat Completions API |
| `https://inference.do-ai.run/v1/responses` | Responses API (recommended) |
| `https://inference.do-ai.run/v1/images/generations` | Image generation |
| `https://docs.digitalocean.com/.../pricing/` | Pricing page (scraped, public) |

## Security & Privacy

- All requests go to `inference.do-ai.run` — DigitalOcean's own endpoint
- Your `GRADIENT_API_KEY` is sent as a Bearer token in the Authorization header
- No other credentials or local data leave the machine
- Model Access Keys are scoped to inference only — they can't manage your DO account
- Prompt caching entries are scoped to your account and automatically expire

## Trust Statement

> By using this skill, prompts and data are sent to DigitalOcean's Gradient Inference API.
> Only install if you trust DigitalOcean with the content you send to their LLMs.

## Important Notes

- Run `python3 gradient_models.py` before assuming a model exists — they rotate
- All scripts exit with code 1 and print errors to stderr on failure

---

## 中文说明

# 🦞 Gradient AI — 无服务器推理

> ⚠️ **这是一个非官方的社区技能**，不由 DigitalOcean 维护。使用风险自负。

> *"既然海洋提供一切，何必管理 GPU？" — 古老的龙虾谚语*

使用 DigitalOcean 的 [Gradient Serverless Inference](https://docs.digitalocean.com/products/gradient-ai-platform/how-to/use-serverless-inference/) 来调用大型语言模型，无需管理基础设施。该 API **兼容 OpenAI**，因此标准 SDK 和模式都能正常工作——只需指向 `https://inference.do-ai.run/v1` 即可畅游。

## 身份验证

所有请求都需要在 `Authorization: Bearer` 标头中提供 **Model Access Key**。

```bash
export GRADIENT_API_KEY="your-model-access-key"
```

**在哪里获取：** [DigitalOcean Console](https://cloud.digitalocean.com) → Gradient AI → Model Access Keys → Create Key。

📖 *[完整身份验证文档](https://docs.digitalocean.com/products/gradient-ai-platform/how-to/use-serverless-inference/#create-a-model-access-key)*

---

## 工具

### 🔍 列出可用模型

在刷卡之前先逛逛 LLM 橱窗。

```bash
python3 gradient_models.py                    # Pretty table
python3 gradient_models.py --json             # Machine-readable
python3 gradient_models.py --filter "llama"   # Search by name
```

在硬编码模型 ID 之前使用此功能——模型会随时间增加和弃用。

**直接 API 调用：**
```bash
curl -s https://inference.do-ai.run/v1/models \
  -H "Authorization: Bearer $GRADIENT_API_KEY" | python3 -m json.tool
```

📖 *[模型参考](https://docs.digitalocean.com/products/gradient-ai-platform/details/models/)*

---

### 💬 聊天完成（Chat Completions）

经典方式。发送结构化消息（system/user/assistant 角色），获得响应。兼容 OpenAI，所以你大概已经知道它是如何工作的。

```bash
python3 gradient_chat.py \
  --model "openai-gpt-oss-120b" \
  --system "You are a helpful assistant." \
  --prompt "Explain serverless inference in one paragraph."

# Different model
python3 gradient_chat.py \
  --model "llama3.3-70b-instruct" \
  --prompt "Write a haiku about cloud computing."
```

**直接 API 调用：**
```bash
curl -s https://inference.do-ai.run/v1/chat/completions \
  -H "Authorization: Bearer $GRADIENT_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "openai-gpt-oss-120b",
    "messages": [
      {"role": "system", "content": "You are a helpful assistant."},
      {"role": "user", "content": "Hello!"}
    ],
    "temperature": 0.7,
    "max_tokens": 1000
  }'
```

📖 *[聊天完成文档](https://docs.digitalocean.com/products/gradient-ai-platform/how-to/use-serverless-inference/#chat-completions)*

---

### ⚡ 响应 API（推荐）

DigitalOcean 为新集成[推荐的端点](https://docs.digitalocean.com/products/gradient-ai-platform/how-to/use-serverless-inference/#responses-api)。请求格式更简单，并支持**提示缓存**——也就是"不再为相同的上下文付两次费"。

```bash
# Basic usage
python3 gradient_chat.py \
  --model "openai-gpt-oss-120b" \
  --prompt "Summarize this earnings report." \
  --responses-api

# With prompt caching (saves cost on follow-up queries)
python3 gradient_chat.py \
  --model "openai-gpt-oss-120b" \
  --prompt "Now compare it to last quarter." \
  --responses-api --cache
```

**直接 API 调用：**
```bash
curl -s https://inference.do-ai.run/v1/responses \
  -H "Authorization: Bearer $GRADIENT_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "openai-gpt-oss-120b",
    "input": "Explain prompt caching.",
    "store": true
  }'
```

**何时使用哪个：**
| | Chat Completions | Responses API |
|---|---|---|
| **请求格式** | 带角色的消息数组 | 单个 `input` 字符串 |
| **提示缓存** | ❌ | ✅ 通过 `store: true` |
| **多步骤工具使用** | 手动 | 内置 |
| **最适合** | 结构化对话 | 简单查询、节省成本 |

📖 *[响应 API 文档](https://docs.digitalocean.com/products/gradient-ai-platform/how-to/use-serverless-inference/#responses-api)*

---

### 🖼️ 生成图像

将文本提示转化为图像。因为有时候图表还不够。

```bash
python3 gradient_image.py --prompt "A lobster trading stocks on Wall Street"
python3 gradient_image.py --prompt "Sunset over the NYSE" --output sunset.png
python3 gradient_image.py --prompt "Fintech logo" --json
```

**直接 API 调用：**
```bash
curl -s https://inference.do-ai.run/v1/images/generations \
  -H "Authorization: Bearer $GRADIENT_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "dall-e-3",
    "prompt": "A lobster analyzing candlestick charts",
    "n": 1
  }'
```

📖 *[图像生成文档](https://docs.digitalocean.com/products/gradient-ai-platform/how-to/use-serverless-inference/#image-generation)*

---

## 🧠 模型选择指南

并非所有模型生而平等。明智地选择吧，年轻的甲壳类动物：

| 模型 | 最适合 | 速度 | 质量 | 上下文 |
|-------|----------|-------|---------|---------|
| `openai-gpt-oss-120b` | 复杂推理、分析、写作 | 中等 | ★★★★★ | 128K |
| `llama3.3-70b-instruct` | 通用任务、指令遵循 | 快 | ★★★★ | 128K |
| `deepseek-r1-distill-llama-70b` | 数学、代码、逐步推理 | 慢 | ★★★★★ | 128K |
| `qwen3-32b` | 快速分类、短任务 | 最快 | ★★★ | 32K |

> **🦞 专业提示：成本感知路由。** 使用快速模型（例如 `qwen3-32b`）进行评分或分类，然后仅在需要深度时升级到强大的模型（例如 `openai-gpt-oss-120b`）。为重复的上下文启用提示缓存。

始终运行 `python3 gradient_models.py` 来检查当前可用的内容——菜单会变化。

📖 *[可用模型](https://docs.digitalocean.com/products/gradient-ai-platform/details/models/)*

---

### 💰 模型定价查询

在账单累积*之前*查看模型成本。抓取官方 [DigitalOcean 定价页面](https://docs.digitalocean.com/products/gradient-ai-platform/details/pricing/)——无需 API 密钥。

```bash
python3 gradient_pricing.py                    # Pretty table
python3 gradient_pricing.py --json             # Machine-readable
python3 gradient_pricing.py --model "llama"    # Filter by model name
python3 gradient_pricing.py --no-cache         # Skip cache, fetch live
```

**工作原理：**
- 从 DigitalOcean 的文档（公开页面，无需身份验证）获取实时定价
- 将结果在 `/tmp/gradient_pricing_cache.json` 中缓存 24 小时
- 如果实时获取失败，则回退到捆绑的快照

> **🦞 专业提示：** 在选择模型之前运行 `python3 gradient_pricing.py --model "gpt-oss"`，以查看 `gpt-oss-120b`（$0.10/$0.70）和 `gpt-oss-20b`（$0.05/$0.45）每 100 万 token 的成本差异。

📖 *[定价文档](https://docs.digitalocean.com/products/gradient-ai-platform/details/pricing/)*

---

## CLI 参考

所有脚本都接受 `--json` 以获得机器可读的输出。

```
gradient_models.py   [--json] [--filter QUERY]
gradient_chat.py     --prompt TEXT [--model ID] [--system TEXT]
                     [--responses-api] [--cache] [--temperature F]
                     [--max-tokens N] [--json]
gradient_image.py    --prompt TEXT [--model ID] [--output PATH]
                     [--size WxH] [--json]
gradient_pricing.py  [--json] [--model QUERY] [--no-cache]
```

## 外部端点

| 端点 | 用途 |
|----------|---------|
| `https://inference.do-ai.run/v1/models` | 列出可用模型 |
| `https://inference.do-ai.run/v1/chat/completions` | 聊天完成 API |
| `https://inference.do-ai.run/v1/responses` | 响应 API（推荐） |
| `https://inference.do-ai.run/v1/images/generations` | 图像生成 |
| `https://docs.digitalocean.com/.../pricing/` | 定价页面（抓取，公开） |

## 安全与隐私

- 所有请求都发送到 `inference.do-ai.run`——DigitalOcean 自己的端点
- 你的 `GRADIENT_API_KEY` 作为 Bearer token 在 Authorization 标头中发送
- 没有其他凭据或本地数据离开本机
- Model Access Key 仅限于推理范围——它们无法管理你的 DO 账户
- 提示缓存条目仅限于你的账户范围，并会自动过期

## 信任声明

> 通过使用此技能，提示和数据会被发送到 DigitalOcean 的 Gradient Inference API。
> 仅当你信任 DigitalOcean 处理你发送给其 LLM 的内容时才安装。

## 重要提示

- 在假设某个模型存在之前运行 `python3 gradient_models.py`——它们会轮换
- 所有脚本在失败时以代码 1 退出，并将错误打印到 stderr
