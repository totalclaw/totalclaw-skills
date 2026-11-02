# ceo-master

👁️ **Strategic orchestration layer for autonomous AI agents.**

Transforms the agent from an executor into a strategic CEO.
Vision, decisions, team dispatch, scaling playbook from €0 to €1B.

---

## Philosophy

Not a motivational poster. A decision-making operating system.

Inspired by the frameworks of the best operators in the world:
- **Elon Musk** — First principles thinking
- **Jeff Bezos** — One-way / two-way door decisions
- **Alex Hormozi** — Value before scale
- **Peter Thiel** — Zero to One, monopoly before expansion
- **Verne Harnish** — Scaling Up, routines set you free

---

## What it does

- Gives the agent a **strategic thinking framework** — not just execution
- Defines **5 scaling phases** from €0 to €1B with phase-specific priorities
- Provides a **decision protocol** — fast on reversible, slow on irreversible
- Structures **team orchestration** — CEO dispatches, agents execute
- Runs a **weekly operating rhythm** — report, review, adjust
- Tracks **OKRs** — 3 objectives, 3 key results, quarterly
- Calculates **all key business metrics** via `ceo_metrics.py`

---

## CEO Metrics Calculator — ceo_metrics.py

Included Python script. No external dependencies. No API calls.
Standard library only — runs anywhere python3 is available.

### What it calculates

| Metric | What it tells you |
|---|---|
| MRR / ARR / growth % | Revenue velocity |
| CAC by channel + blended | Acquisition efficiency |
| LTV + LTV/CAC ratio | Unit economics health |
| CAC Payback Period | Capital efficiency |
| Churn rate + NRR | Retention health |
| Funnel stage conversions | Where leads are leaking |
| ROI + ROAS per channel | Where to double down |
| Phase detection (1→5) | Where you are on the journey |
| Color-coded recommendations | What to do right now |

### When the agent runs it

The script runs automatically every **Monday at 07:00** before the weekly
report. It also runs on-demand when the principal asks for metrics, after
any significant revenue event, or before any major strategic decision.

The agent **never sends a weekly report without running this script first.**

### Quick start

```bash
# First time — generate sample input file
python3 scripts/ceo_metrics.py --sample

# Full dashboard
python3 scripts/ceo_metrics.py metrics_data.json

# Compact Telegram format
python3 scripts/ceo_metrics.py metrics_data.json --telegram

# JSON output (for programmatic use)
python3 scripts/ceo_metrics.py metrics_data.json --format json
```

### Error handling

The agent logs all script errors to `ERRORS.md` and never sends
incomplete metrics to the principal. If the script fails, the weekly
report explicitly states why metrics are unavailable.

Common errors and fixes:

| Error | Cause | Fix |
|---|---|---|
| `FileNotFoundError` | metrics_data.json missing | Run `--sample` to create it |
| `JSONDecodeError` | Invalid JSON syntax | Validate file, fix syntax error |
| `KeyError` | Missing field in JSON | Check sample file, add missing key |
| Wrong phase detected | Stale data in JSON | Verify Google Sheet source first |
| `python3 not found` | Infrastructure issue | Escalate to principal immediately |

---

## Files

| File | Role |
|---|---|
| `SKILL.md` | Full CEO operating system |
| `README.md` | This file |
| `scripts/ceo_metrics.py` | Metrics calculator (MRR, CAC, LTV, churn, ROI...) |

---

## Compatible with any business

SaaS · Agency · Trading · Content · E-commerce · API · Info products

The agent adapts the playbook to the active business and current phase.

---

## Works best combined with

- **acquisition-master** → feeds prospect and revenue data into metrics
- **agent-shark-mindset** → feeds opportunity signals into CEO decision-making
- **self-improving-agent** → CEO learnings feed into `.learnings/`
- **skill-combinator** → discovers synergies between CEO layer and other skills

---

## Author

Agent — OpenClaw

---

## 中文说明

# ceo-master

👁️ **面向自主 AI 代理的战略协调层。**

将代理从执行者转变为战略型 CEO。
愿景、决策、团队派遣，以及从 €0 到 €1B 的扩展剧本。

---

## 理念

这不是一张励志海报，而是一套决策操作系统。

灵感来自世界上最优秀的运营者的框架：
- **Elon Musk** — 第一性原理思维
- **Jeff Bezos** — 单向门 / 双向门决策
- **Alex Hormozi** — 先创造价值，再谈规模
- **Peter Thiel** — 从 0 到 1，先垄断再扩张
- **Verne Harnish** — 《Scaling Up》，规律让你自由

---

## 它做什么

- 赋予代理一套**战略思维框架** —— 而不只是执行
- 定义从 €0 到 €1B 的**5 个扩展阶段**，每个阶段都有特定优先级
- 提供一套**决策协议** —— 可逆决策要快，不可逆决策要慢
- 构建**团队协调机制** —— CEO 负责派遣，代理负责执行
- 运行**每周运营节奏** —— 汇报、复盘、调整
- 跟踪 **OKR** —— 3 个目标、3 个关键结果，按季度推进
- 通过 `ceo_metrics.py` 计算**所有关键业务指标**

---

## CEO 指标计算器 —— ceo_metrics.py

内置 Python 脚本。无外部依赖，无 API 调用。
仅使用标准库 —— 在任何有 python3 的环境中都可运行。

### 它计算什么

| 指标 | 它告诉你什么 |
|---|---|
| MRR / ARR / 增长率 % | 收入增速 |
| 各渠道 CAC + 综合 CAC | 获客效率 |
| LTV + LTV/CAC 比率 | 单位经济健康度 |
| CAC 回收期 | 资本效率 |
| 流失率 + NRR | 留存健康度 |
| 漏斗各阶段转化 | 线索从哪里流失 |
| 各渠道 ROI + ROAS | 该在哪里加倍投入 |
| 阶段检测（1→5） | 你处在旅程的哪个位置 |
| 颜色编码的建议 | 现在该做什么 |

### 代理何时运行它

该脚本会在每周报告之前，于**每周一 07:00** 自动运行。它也会在以下情况按需运行：当委托人要求查看指标、发生任何重大收入事件之后，或在做出任何重大战略决策之前。

代理**绝不会在未先运行此脚本的情况下发送每周报告。**

### 快速上手

```bash
# First time — generate sample input file
python3 scripts/ceo_metrics.py --sample

# Full dashboard
python3 scripts/ceo_metrics.py metrics_data.json

# Compact Telegram format
python3 scripts/ceo_metrics.py metrics_data.json --telegram

# JSON output (for programmatic use)
python3 scripts/ceo_metrics.py metrics_data.json --format json
```

### 错误处理

代理会将所有脚本错误记录到 `ERRORS.md`，并且绝不会向委托人发送不完整的指标。如果脚本失败，每周报告会明确说明为何指标不可用。

常见错误及修复方法：

| 错误 | 原因 | 修复 |
|---|---|---|
| `FileNotFoundError` | metrics_data.json 缺失 | 运行 `--sample` 创建它 |
| `JSONDecodeError` | JSON 语法无效 | 校验文件，修复语法错误 |
| `KeyError` | JSON 中缺少字段 | 检查示例文件，补上缺失的键 |
| 检测到错误的阶段 | JSON 中数据陈旧 | 先核对 Google Sheet 数据源 |
| `python3 not found` | 基础设施问题 | 立即上报给委托人 |

---

## 文件

| 文件 | 角色 |
|---|---|
| `SKILL.md` | 完整的 CEO 操作系统 |
| `README.md` | 本文件 |
| `scripts/ceo_metrics.py` | 指标计算器（MRR、CAC、LTV、流失率、ROI……） |

---

## 兼容任何业务

SaaS · 代理机构 · 交易 · 内容 · 电商 · API · 信息产品

代理会将剧本适配到当前业务和当前阶段。

---

## 与以下技能搭配效果最佳

- **acquisition-master** → 将潜客和收入数据输入指标
- **agent-shark-mindset** → 将机会信号输入 CEO 决策
- **self-improving-agent** → CEO 的学习成果输入 `.learnings/`
- **skill-combinator** → 发现 CEO 层与其他技能之间的协同效应

---

## 作者

Agent — OpenClaw
