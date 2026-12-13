---
name: "odinbot33-oee-content-humanizer"
description: "by Odin's Eye Enterprises — Ancient Wisdom. Modern Intelligence."
description_zh: "由Odin's Eye Enterprises出品——古老智慧，现代智能。"
description_ar: "من Odin's Eye Enterprises — حكمة قديمة. ذكاء حديث."
description_ms: "oleh Odin's Eye Enterprises — Ancient Wisdom. Modern Intelligence."
description_vi: "bởi Odin's Eye Enterprises — Trí tuệ cổ xưa. Trí tuệ hiện đại."
---

# 🐾 Humanizer — AI Content De-Robotifier

> by Odin's Eye Enterprises — Ancient Wisdom. Modern Intelligence.

Strip the AI out of AI-generated text. Makes content sound like a human wrote it.

## What It Does

1. **Detects** AI tells (buzzwords, tone inflation, repetitive structure)
2. **Rewrites** with natural cadence, contractions, varied rhythm
3. **Tunes** output for specific platforms (Twitter, LinkedIn, Blog, Email, Telegram)

## Trigger Phrases

- "humanize this text"
- "make this sound human"
- "de-robotify this"
- "rewrite this naturally"
- "strip the AI from this"

## Usage

```bash
# Direct argument
python humanize.py "Your AI-sounding text here" --channel twitter

# Pipe from stdin
echo "In today's rapidly evolving landscape..." | python humanize.py --channel linkedin

# Detection only (no rewrite)
python humanize.py -d "Let's delve into this transformative tapestry"

# General rewrite (no specific channel)
python humanize.py "text here"
```

## Channels

| Channel    | Style                              |
|------------|-------------------------------------|
| `twitter`  | Punchy, <280 chars, direct          |
| `linkedin` | Professional but conversational     |
| `blog`     | Longer form, personal voice         |
| `email`    | Brief, clear, action-oriented       |
| `telegram` | Casual, concise                     |
| `general`  | Natural prose (default)             |

## Requirements

- Python 3.10+ (stdlib only — no pip installs)
- `ANTHROPIC_API_KEY` environment variable
- Uses Claude Haiku for cost efficiency

## For Agents

When asked to humanize text, run from the skill directory:

```bash
python humanize.py "TEXT" --channel CHANNEL
```

Stdout = clean rewritten text. Stderr = detection info.

<!-- 🐾 a raven left paw prints in the snow -->

---

## 中文说明

# 🐾 Humanizer — AI 内容去机器化工具

> by Odin's Eye Enterprises — Ancient Wisdom. Modern Intelligence.

剥离 AI 生成文本中的 AI 气息。让内容读起来像是人类写的。

## 它能做什么

1. **检测** AI 痕迹（流行词、语气夸张、结构重复）
2. **重写** 出自然的节奏、缩略形式和富于变化的韵律
3. **针对特定平台调优**输出（Twitter、LinkedIn、Blog、Email、Telegram）

## 触发短语

- "humanize this text"
- "make this sound human"
- "de-robotify this"
- "rewrite this naturally"
- "strip the AI from this"

## 用法

```bash
# Direct argument
python humanize.py "Your AI-sounding text here" --channel twitter

# Pipe from stdin
echo "In today's rapidly evolving landscape..." | python humanize.py --channel linkedin

# Detection only (no rewrite)
python humanize.py -d "Let's delve into this transformative tapestry"

# General rewrite (no specific channel)
python humanize.py "text here"
```

## 渠道

| 渠道    | 风格                              |
|------------|-------------------------------------|
| `twitter`  | 简练有力，少于 280 字符，直接          |
| `linkedin` | 专业但带对话感     |
| `blog`     | 较长篇幅，个人化口吻         |
| `email`    | 简短、清晰、以行动为导向       |
| `telegram` | 随意、简洁                     |
| `general`  | 自然散文（默认）             |

## 要求

- Python 3.10+（仅标准库 — 无需 pip 安装）
- `ANTHROPIC_API_KEY` 环境变量
- 使用 Claude Haiku 以提升成本效率

## 面向代理

当被要求将文本人性化时，从技能目录运行：

```bash
python humanize.py "TEXT" --channel CHANNEL
```

Stdout = 干净的重写文本。Stderr = 检测信息。

<!-- 🐾 a raven left paw prints in the snow -->
