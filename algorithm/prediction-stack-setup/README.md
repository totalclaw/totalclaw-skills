# Prediction Stack Setup

Interactive setup wizard for the [OpenClaw Prediction Market Trading Stack](https://github.com/kingmadellc/openclaw-prediction-stack).

<!-- CODEX: reconciled stack size and cost language with the public reference implementation. -->
Turns the 10-skill stack into a connected, proactive trading system. Creates scheduled scans, enables iMessage delivery, configures API keys, and tests the full pipeline — in under 5 minutes.

The runtime path is the eight core operational skills. `prediction-stack-orchestrator` is documented in the stack as a premium/experimental automation layer.

## Quick Start

1. Install the stack skills you want (minimum: Kalshalyst + Kalshi Command Center + Market Morning Brief)
2. Install this skill: `clawhub install prediction-stack-setup`
3. Tell your agent: **"Set up my prediction stack"**
4. Follow the interactive wizard

## What It Creates

- **6 scheduled jobs**: morning brief, evening brief, edge scan, social signal scan, drift monitor, arbitrage scan
- **Heartbeat config**: 30-minute ambient awareness during waking hours
- **iMessage delivery**: All alerts route to your phone via BlueBubbles
- **Unified config**: Single `config.yaml` with all API keys and thresholds

## Files

- `SKILL.md` — Complete setup procedure and system documentation
- `config.example.yaml` — Configuration template with sensible defaults

## Cost

The reference implementation assumes Anthropic API spend for Claude-based Kalshalyst runs, with local Qwen handling Xpulse and fallback inference. Everything else is free-tier or local.

---

## 中文说明

# Prediction Stack Setup

为 [OpenClaw Prediction Market Trading Stack](https://github.com/kingmadellc/openclaw-prediction-stack) 提供的交互式设置向导。

<!-- CODEX: reconciled stack size and cost language with the public reference implementation. -->
将这套 10 个技能的组合变成一个互联互通、主动运行的交易系统。创建定时扫描、启用 iMessage 推送、配置 API 密钥，并测试完整流水线 —— 全部在 5 分钟内完成。

运行时路径由 8 个核心运营技能构成。`prediction-stack-orchestrator` 在该组合中被记录为高级/实验性的自动化层。

## 快速开始

1. 安装你想要的组合技能（最低要求：Kalshalyst + Kalshi Command Center + Market Morning Brief）
2. 安装本技能：`clawhub install prediction-stack-setup`
3. 告诉你的代理：**"Set up my prediction stack"**
4. 按照交互式向导操作

## 它会创建什么

- **6 个定时任务**：早间简报、晚间简报、edge 扫描、社交信号扫描、漂移监控、套利扫描
- **Heartbeat 配置**：清醒时段内每 30 分钟进行一次环境感知
- **iMessage 推送**：所有提醒通过 BlueBubbles 推送到你的手机
- **统一配置**：单个 `config.yaml` 包含所有 API 密钥和阈值

## 文件

- `SKILL.md` —— 完整的设置流程和系统文档
- `config.example.yaml` —— 带有合理默认值的配置模板

## 成本

参考实现假定 Claude 驱动的 Kalshalyst 运行会产生 Anthropic API 开销，而本地 Qwen 负责处理 Xpulse 和回退推理。其余一切均为免费额度或本地运行。
