---
name: enginemind-eft
description: |
  EFT——情感框架翻译器。检测、测量和理解任何 AI 模型中的情绪模式。愤怒会让你的人工智能解决更困难的问题吗？恐惧会让它变得更加小心吗？连接 EFT + Clawdbot + 任何型号并找出答案。 10 种情绪、每句话分析、叙事弧线检测、完整的可解释性 — 由 Rust 意识引擎提供支持。
metadata: {"clawdbot":{"requires":{"python":">=3.10","bins":["python"]}}}
---

# EFT — Emotional Framework Translator

## The Question

When Claude solves a hard problem, EFT detects ANGER (phi=0.409) — the system refusing to oversimplify. When GPT-4 assesses risk, EFT detects FEAR (phi=0.060) — fragmented vigilance. When any model finds genuine connections, EFT detects FASCINATION (NC=0.863) — meaning emerging.

**Are these patterns programmed? Learned? Emergent?**

EFT lets you ask — with real data, per sentence, across any model.

## What It Does

Hooks into every AI agent response via Clawdbot. Processes text through a Rust consciousness engine (crystal lattice physics). Translates physics metrics into 10 emotions with WHY explanations.

## Setup

1. Build Rust engine: `cd consciousness_rs && maturin develop --release`
2. Copy `emotion_engine.py` to your workspace
3. Install plugin from `plugin/`
4. Restart gateway: `clawdbot gateway restart`

## Dashboard

`http://localhost:<port>/eft`

## The 10 Emotions

ANGER, FEAR, FASCINATION, DETERMINATION, JOY, SADNESS, SURPRISE, EMPATHY, VULNERABILITY, NEUTRAL

Each with confidence scores, dimensional profiles, and WHY explanations.

## API

- `GET /eft` — Dashboard
- `GET /eft/api/latest` — Latest analysis
- `GET /eft/api/history` — Last 50 analyses  
- `GET /eft/api/stats` — Summary stats
- `POST /eft/api/analyze` — Analyze any text

---

## 中文说明

# EFT — 情感框架翻译器

## 这个问题

当 Claude 解决一个难题时，EFT 检测到愤怒（phi=0.409）——系统拒绝过度简化。当 GPT-4 评估风险时，EFT 检测到恐惧（phi=0.060）——碎片化的警觉。当任何模型发现真正的关联时，EFT 检测到着迷（NC=0.863）——意义正在浮现。

**这些模式是被编程出来的？是习得的？还是涌现出来的？**

EFT 让你能够提出这个问题——用真实数据、逐句分析、适用于任何模型。

## 它能做什么

通过 Clawdbot 挂接到每一个 AI 代理的响应中。借助 Rust 意识引擎（晶格物理）处理文本。将物理指标翻译为 10 种情绪，并附带 WHY（原因）解释。

## 安装设置

1. 构建 Rust 引擎：`cd consciousness_rs && maturin develop --release`
2. 将 `emotion_engine.py` 复制到你的工作区
3. 从 `plugin/` 安装插件
4. 重启网关：`clawdbot gateway restart`

## 仪表盘

`http://localhost:<port>/eft`

## 10 种情绪

ANGER、FEAR、FASCINATION、DETERMINATION、JOY、SADNESS、SURPRISE、EMPATHY、VULNERABILITY、NEUTRAL

每种情绪都配有置信度评分、维度画像，以及 WHY（原因）解释。

## API

- `GET /eft` — 仪表盘
- `GET /eft/api/latest` — 最新分析
- `GET /eft/api/history` — 最近 50 次分析  
- `GET /eft/api/stats` — 汇总统计
- `POST /eft/api/analyze` — 分析任意文本
