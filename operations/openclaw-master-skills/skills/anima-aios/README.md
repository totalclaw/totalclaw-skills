# 🌟 Anima-AIOS

**Help your AI Agent grow from "restarting every day" to "evolving every day"**

[🌏 中文版本](README_CN.md) | [English](README.md)

[![Version](https://img.shields.io/badge/version-6.2.0-green.svg)](https://github.com/anima-aios/anima/releases)
[![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](LICENSE)
[![Clawhub](https://img.shields.io/badge/clawhub-anima--aios-orange.svg)](https://clawhub.com/skills/anima-aios)

**Anima** (Latin for "soul") is a cognitive growth engine for OpenClaw Agents.

Your Agent does a lot for you every day, but remembers nothing after restart. Anima changes this — it lets Agents remember experiences, accumulate knowledge, form cognition, and grow continuously. No code changes needed, works out of the box.

## ⚡ Quick Install

```bash
clawhub install anima-aios
pip install watchdog  # optional: enable auto memory sync
```

> 💡 **Note**: LLM mode supported (smart classification/dedup/quality assessment). Auto-fallback to rule-based mode when LLM unavailable.

---

## ✨ Core Features

### 🔄 Native Memory Import (v6.2 New)
- One-click import of existing OpenClaw memory and session history, solves cold-start problem
- Command: `anima import --agent xxx`
- Idempotent safe: no duplicates on multiple runs
- Auto-backup before import, supports rollback

### 🏗️ 5-Layer Memory Architecture

```
Agent daily work (OpenClaw write/edit/memory_write)
       │
       ▼  watchdog listener, zero-intrusion
 L1 Working Memory ── workspace/memory/*.md
       │ Sink
       ▼
 L2 Episodic Memory ── facts/episodic/ (LLM quality assessment)
       │ Distill
       ▼
 L3 Semantic Memory ── facts/semantic/ (LLM dedup + association)
       │ Structure
       ▼
 L4 Knowledge Palace ── palace/rooms/ (LLM classify + debounce)
    Pyramid         ── pyramid/ (instances→rules→patterns→ontology)
       │ Reflect
       ▼
 L5 Meta-Cognition ── 5D profile + EXP + decay + health
```

### 🏛️ Knowledge Palace
- Palace → Floor → Room → Locus → Item, 5-level spatial structure
- LLM-powered classification + deferred debounce scheduler
- Default 4 rooms + _inbox fallback

### 🔺 Pyramid Knowledge Organization
- Instances → Rules → Patterns → Ontology, bottom-up distillation
- Auto-distill when ≥ 3 instances on the same topic

### 📉 Memory Decay Function
- Based on Ebbinghaus forgetting curve + AI adaptation
- Review = Access: each search hit refreshes strength
- Review recommendations + forgetting alerts

### 🔌 Native OpenClaw Integration
- Based on `watchdog` library, auto-detects inotify/FSEvents/WinAPI
- Agent writes memory → Anima syncs automatically, zero friction

### 🤖 LLM-Powered Processing
- Quality assessment / dedup / palace classification all support LLM
- Multi-model config: default uses current Agent model, configurable per task
- Auto-fallback to rule-based when LLM unavailable

### 📊 5-Dimensional Cognitive Profile
- **Internalization** · **Application** · **Creation** · **Metacognition** · **Collaboration**
- Fair normalization algorithm, comparable across Agents

### 🎮 Gamified Growth
- **Level System**: Lv.1 ~ Lv.100
- **Daily Quests**: 3 challenges per day
- **Team Leaderboard**: EXP ranking + real-time competition

### 🏥 Health System (5 modules)
- Hygiene · Correction · Evolution · Abstraction · Manager

---

## 🚀 Quick Start

### Install

```bash
# Via ClawHub
clawhub install anima-aios

# Or manual install
git clone https://github.com/anima-aios/anima.git
cp -r anima/anima-aios ~/.openclaw/skills/anima-aios
```

### Dependencies

```bash
pip install watchdog
```

### Usage

After installation, Anima works automatically:
- Write memory → auto-sync to L2 + earn EXP
- Search memory → auto-refresh decay strength
- Daily 3:00 AM → auto distill + palace classify + pyramid distill

---

## 📁 Project Structure

```
anima-aios/
├── core/                 # Core modules (18)
│   ├── memory_watcher.py     # L1→L2 file watcher
│   ├── fact_store.py         # L2/L3 fact storage
│   ├── distill_engine.py     # L2→L3 LLM distillation
│   ├── palace_index.py       # L4 palace index
│   ├── pyramid_engine.py     # L4 pyramid knowledge org
│   ├── palace_classifier.py  # L4 classifier (debounce)
│   ├── decay_function.py     # L5 memory decay
│   ├── cognitive_profile.py  # 5D cognitive profile
│   ├── exp_tracker.py        # EXP tracking
│   └── ...
├── health/               # Health system (5 modules)
├── tests/                # Tests (unit + integration)
├── scripts/              # Utility scripts
├── config/               # Configuration
├── docs/                 # Documentation
└── assets/               # Screenshots
```

---

## 🧪 Testing

```bash
# Run v6 integration tests (37 checks)
cd anima-aios && python3 tests/test_integration_v6.py
```

---

## 📄 License

[Apache License 2.0](LICENSE)

---

_Architecture can only evolve, never regress._
_Be honest first, then iterate. Code must live up to its promises._

**Version:** v6.2.0 | **Last Updated:** 2026-03-26

---

## 中文说明

# 🌟 Anima-AIOS

**帮助你的 AI Agent 从"每天重启"成长为"每天进化"**

[🌏 中文版本](README_CN.md) | [English](README.md)

[![Version](https://img.shields.io/badge/version-6.2.0-green.svg)](https://github.com/anima-aios/anima/releases)
[![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](LICENSE)
[![Clawhub](https://img.shields.io/badge/clawhub-anima--aios-orange.svg)](https://clawhub.com/skills/anima-aios)

**Anima**（拉丁语意为"灵魂"）是面向 OpenClaw Agent 的认知成长引擎。

你的 Agent 每天为你做很多事，但重启后什么都记不住。Anima 改变了这一点 —— 它让 Agent 记住经验、积累知识、形成认知并持续成长。无需改动代码，开箱即用。

## ⚡ 快速安装

```bash
clawhub install anima-aios
pip install watchdog  # optional: enable auto memory sync
```

> 💡 **注意**：支持 LLM 模式（智能分类/去重/质量评估）。当 LLM 不可用时自动回退到基于规则的模式。

---

## ✨ 核心功能

### 🔄 原生记忆导入（v6.2 新增）
- 一键导入现有的 OpenClaw 记忆和会话历史，解决冷启动问题
- 命令：`anima import --agent xxx`
- 幂等安全：多次运行不产生重复
- 导入前自动备份，支持回滚

### 🏗️ 5 层记忆架构

```
Agent daily work (OpenClaw write/edit/memory_write)
       │
       ▼  watchdog listener, zero-intrusion
 L1 Working Memory ── workspace/memory/*.md
       │ Sink
       ▼
 L2 Episodic Memory ── facts/episodic/ (LLM quality assessment)
       │ Distill
       ▼
 L3 Semantic Memory ── facts/semantic/ (LLM dedup + association)
       │ Structure
       ▼
 L4 Knowledge Palace ── palace/rooms/ (LLM classify + debounce)
    Pyramid         ── pyramid/ (instances→rules→patterns→ontology)
       │ Reflect
       ▼
 L5 Meta-Cognition ── 5D profile + EXP + decay + health
```

### 🏛️ 知识宫殿
- Palace → Floor → Room → Locus → Item，5 级空间结构
- LLM 驱动的分类 + 延迟防抖调度器
- 默认 4 个房间 + _inbox 兜底

### 🔺 金字塔知识组织
- Instances → Rules → Patterns → Ontology，自底向上提炼
- 同一主题 ≥ 3 个实例时自动提炼

### 📉 记忆衰减函数
- 基于艾宾浩斯遗忘曲线 + AI 适配
- 复习 = 访问：每次检索命中都会刷新强度
- 复习推荐 + 遗忘提醒

### 🔌 原生 OpenClaw 集成
- 基于 `watchdog` 库，自动检测 inotify/FSEvents/WinAPI
- Agent 写入记忆 → Anima 自动同步，零摩擦

### 🤖 LLM 驱动的处理
- 质量评估 / 去重 / 宫殿分类全部支持 LLM
- 多模型配置：默认使用当前 Agent 模型，可按任务配置
- LLM 不可用时自动回退到基于规则的模式

### 📊 5 维认知画像
- **Internalization** · **Application** · **Creation** · **Metacognition** · **Collaboration**
- 公平归一化算法，可跨 Agent 比较

### 🎮 游戏化成长
- **等级系统**：Lv.1 ~ Lv.100
- **每日任务**：每天 3 个挑战
- **团队排行榜**：EXP 排名 + 实时竞争

### 🏥 健康系统（5 个模块）
- Hygiene · Correction · Evolution · Abstraction · Manager

---

## 🚀 快速开始

### 安装

```bash
# Via ClawHub
clawhub install anima-aios

# Or manual install
git clone https://github.com/anima-aios/anima.git
cp -r anima/anima-aios ~/.openclaw/skills/anima-aios
```

### 依赖

```bash
pip install watchdog
```

### 用法

安装后，Anima 自动工作：
- 写入记忆 → 自动同步到 L2 + 获得 EXP
- 检索记忆 → 自动刷新衰减强度
- 每天凌晨 3:00 → 自动提炼 + 宫殿分类 + 金字塔提炼

---

## 📁 项目结构

```
anima-aios/
├── core/                 # Core modules (18)
│   ├── memory_watcher.py     # L1→L2 file watcher
│   ├── fact_store.py         # L2/L3 fact storage
│   ├── distill_engine.py     # L2→L3 LLM distillation
│   ├── palace_index.py       # L4 palace index
│   ├── pyramid_engine.py     # L4 pyramid knowledge org
│   ├── palace_classifier.py  # L4 classifier (debounce)
│   ├── decay_function.py     # L5 memory decay
│   ├── cognitive_profile.py  # 5D cognitive profile
│   ├── exp_tracker.py        # EXP tracking
│   └── ...
├── health/               # Health system (5 modules)
├── tests/                # Tests (unit + integration)
├── scripts/              # Utility scripts
├── config/               # Configuration
├── docs/                 # Documentation
└── assets/               # Screenshots
```

---

## 🧪 测试

```bash
# Run v6 integration tests (37 checks)
cd anima-aios && python3 tests/test_integration_v6.py
```

---

## 📄 许可证

[Apache License 2.0](LICENSE)

---

_架构只能进化，绝不退化。_
_先诚实，再迭代。代码必须兑现其承诺。_

**Version:** v6.2.0 | **Last Updated:** 2026-03-26
