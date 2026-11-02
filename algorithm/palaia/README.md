# Palaia — The Knowledge OS for OpenClaw Agent Teams

**Crash-safe. Local-first. Zero-cloud. The memory system that makes your agents smarter over time.**

[![CI](https://github.com/iret77/palaia/actions/workflows/ci.yml/badge.svg)](https://github.com/iret77/palaia/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/palaia)](https://pypi.org/project/palaia/)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![OpenClaw Plugin](https://img.shields.io/badge/OpenClaw-Plugin-blueviolet)](https://openclaw.ai)

---

## Install

### Recommended (OpenClaw)

Paste this prompt into your OpenClaw agent:

> Install or update the Palaia memory skill from ClawHub to the latest version (even if already present). Read the SKILL.md completely and follow it step by step. Run `palaia init`, then `palaia doctor --fix` and resolve all warnings — don't stop until the doctor report is clean. Set up completely.

That's it. The agent handles everything: installation, plugin setup, configuration, and verification.

### Manual / Expert Setup

> **Note:** Manual installation must achieve the same result as the prompt above. Follow all steps — skipping any will leave you with a partial setup.

1. Install CLI and plugin:
```bash
pip install "palaia[fastembed]"
npm install -g @byte5ai/palaia@latest
```

2. Configure OpenClaw plugin (read-then-append, never overwrite existing arrays):
```bash
PALAIA_PATH="$(npm root -g)/@byte5ai/palaia"
```
Add to your `openclaw.json`:
```json
{
  "plugins": {
    "load": { "paths": ["<PALAIA_PATH>"] },
    "allow": ["..existing..", "palaia"],
    "slots": { "memory": "palaia" },
    "entries": { "palaia": { "enabled": true } }
  }
}
```

3. Initialize and verify:
```bash
openclaw gateway restart
palaia init
palaia doctor --fix        # Resolve ALL warnings
palaia warmup
```

4. Read the SKILL.md bundled with the plugin — it contains the complete usage guide, onboarding flow, and agent field guide that the recommended prompt would walk through automatically.

**Upgrading from v1.x?** Run `palaia doctor --fix` to get the new optimized defaults.

## Quick Start

```bash
palaia init                                         # Initialize store
palaia write "API rate limit is 100 req/min" \
  --type memory --tags api,limits                   # Save knowledge
palaia query "what's the rate limit"                # Find it by meaning
```

---

## Why Palaia?

### WAL-Backed Crash Safety
Every write goes through a write-ahead log before touching storage. Power loss mid-write? Palaia recovers automatically on next startup. No data loss. No corruption. No "oops."

### Intelligent Tiering
Memories automatically organize by usage: HOT (active), WARM (recent), COLD (archived). Frequently accessed entries stay fast. Nothing gets deleted — old memories fade to background storage.

### Structured Entry Types
Not all knowledge is equal. Classify entries as `memory` (facts, decisions), `process` (workflows, checklists), or `task` (action items with status, priority, assignee). Query by type for focused results.

### Multi-Agent Collaboration
Multiple agents share one store with scope-based access control. Private entries stay private. Team entries are shared. Projects group related knowledge. Inter-agent memos enable async communication.

### Zero-Cloud Architecture
Everything runs on your machine. No API keys required for core functionality. No database server. No cloud dependency. Your data never leaves your infrastructure.

### Adaptive Nudging
Palaia teaches agents good habits through CLI output hints — then stops once they learn. The graduation system tracks consecutive successes and retires nudges when agents demonstrate independence. Regression detection re-activates nudges if habits slip.

### OpenClaw-Native
Built as a first-class OpenClaw plugin. Auto-capture of significant exchanges. Query-based contextual recall before each prompt. LLM-powered knowledge extraction. Configurable capture levels from conservative to aggressive.

---

## Features

| Feature | Details |
|---------|---------|
| **Semantic Search** | Find by meaning, not keywords. Providers: fastembed, sentence-transformers, OpenAI, Gemini, Ollama, BM25 |
| **Crash-Safe Writes** | WAL-backed — survives power loss, kills, OOM |
| **Auto-Capture** | OpenClaw plugin captures significant exchanges automatically |
| **Structured Types** | memory, process, task — with status, priority, assignee fields |
| **Multi-Agent** | Shared store, scopes (private/team/public), agent aliases, inter-agent memos |
| **Smart Tiering** | HOT → WARM → COLD rotation based on access patterns |
| **Garbage Collection** | Automatic tier rotation, WAL cleanup, stale entry management |
| **OpenClaw Plugin** | Drop-in replacement for built-in memory — query-based recall, auto-capture, LLM extraction |
| **Embedding Server** | Long-lived subprocess keeps the model loaded — queries in ~0.5s instead of 6-16s |
| **Projects** | Group entries by project with default scopes and ownership |
| **Document Ingestion** | Index PDFs, HTML, Markdown for RAG search |
| **Adaptive Nudging** | Teaches agents best practices, graduates when they learn |

---

## Comparison

| Feature | Palaia | Stock Memory | Mem0 | Engram |
|---------|--------|-------------|------|--------|
| Local-first | Yes | Yes | No (cloud) | Yes |
| Crash-safe (WAL) | Yes | No | N/A | No |
| Auto-Capture | Yes (plugin) | No | Yes | No |
| Structured Types | Yes (memory/process/task) | No | No | No |
| Multi-Agent Scopes | Yes (private/team/public) | No | Per-user | No |
| Smart Tiering | Yes (HOT/WARM/COLD) | No | No | No |
| Garbage Collection | Yes (automatic) | Manual | Managed | Manual |
| OpenClaw Plugin | Native | Built-in | No | No |
| Semantic Search | Hybrid (embedding + BM25) | None | Embedding | Embedding |
| Zero-Cloud | Yes | Yes | No | Yes |

---

## Configuration

### Plugin Config (OpenClaw)

Set in `openclaw.json` under `plugins.entries.palaia.config`:

| Key | Default | Description |
|-----|---------|-------------|
| `memoryInject` | `true` | Inject relevant memories into agent context |
| `maxInjectedChars` | `8000` | Max characters for injected memory context |
| `autoCapture` | `true` | Capture significant exchanges automatically |
| `captureFrequency` | `"significant"` | `"every"` or `"significant"` |
| `captureMinTurns` | `2` | Minimum turns before capture |
| `captureModel` | auto | Model for LLM extraction (e.g. `"anthropic/claude-haiku-3"`) |
| `recallMode` | `"query"` | `"list"` (tier-based) or `"query"` (semantic) |
| `recallTypeWeight` | `{process:1.5, task:1.2, memory:1.0}` | Type-aware result weighting |
| `embeddingServer` | `true` | Keep embedding model loaded in a long-lived subprocess for fast queries (~0.5s vs ~6s). Falls back to CLI on failure. |

### Capture Levels

Configure via `palaia init --capture-level`:

| Level | autoCapture | Frequency | Min Turns |
|-------|-------------|-----------|-----------|
| `off` | false | — | — |
| `sparsam` | true | significant | 5 |
| `normal` | true | significant | 2 |
| `aggressiv` | true | every | 1 |

---

## Agent Alias System

Multiple agent identities can share entries through aliases. An alias maps one agent name to another, so queries and scope checks match both.

```bash
# Set alias: "default" is treated as "HAL"
palaia alias set default HAL

# List aliases
palaia alias list

# Remove alias
palaia alias remove default
```

When agent "HAL" queries, entries owned by "default" (and vice versa) are included. Useful when agents run under different names in different contexts but should share the same memory.

## Project Locking

Advisory locks prevent multiple agents from working on the same project simultaneously. Locks have a configurable TTL (default: 30 min) and auto-expire.

```bash
# Lock a project
palaia project lock myproject --agent CyberClaw --reason "refactoring"

# Check lock status
palaia project lock-status myproject

# Release lock
palaia project unlock myproject

# Force-break a stuck lock
palaia project break-lock myproject

# List all active locks
palaia project locks
```

Locks are advisory — they don't prevent writes, but agents should check before starting work on a project.

---

## CLI Reference

```
palaia init [--agent NAME] [--capture-level LEVEL]   Initialize store
palaia write "text" [--type TYPE] [--tags a,b]       Save a memory
palaia query "search" [--type TYPE] [--project P]    Search by meaning
palaia get <id>                                       Read specific entry
palaia list [--tier T] [--type T] [--status S]       List entries
palaia edit <id> [--status done]                      Edit entry
palaia status                                         System health
palaia doctor [--fix]                                 Diagnose + fix
palaia project create|list|show|query|delete          Manage projects
palaia memo send|inbox|ack|broadcast                  Inter-agent messaging
palaia ingest <source> [--project P]                  Index documents (RAG)
palaia detect                                         Available providers
palaia warmup                                         Pre-build search index
palaia migrate [--suggest]                            Import / suggest types
```

All commands support `--json` for machine-readable output.

---

## Development

```bash
git clone https://github.com/iret77/palaia.git
cd palaia
pip install -e ".[dev]"
pytest
```

640+ tests. Contributions welcome.

## Links

- [GitHub](https://github.com/iret77/palaia) — Source + Issues
- [PyPI](https://pypi.org/project/palaia/) — Package registry
- [ClawHub](https://clawhub.com/skills/palaia) — Install via agent skill
- [OpenClaw](https://openclaw.ai) — The agent platform Palaia is built for
- [CHANGELOG](CHANGELOG.md) — Release history

---

MIT — (c) 2026 [byte5 GmbH](https://byte5.de)

---

## 中文说明

# Palaia — 面向 OpenClaw 代理团队的知识操作系统

**崩溃安全。本地优先。零云依赖。让你的代理随时间变得更聪明的记忆系统。**

[![CI](https://github.com/iret77/palaia/actions/workflows/ci.yml/badge.svg)](https://github.com/iret77/palaia/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/palaia)](https://pypi.org/project/palaia/)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![OpenClaw Plugin](https://img.shields.io/badge/OpenClaw-Plugin-blueviolet)](https://openclaw.ai)

---

## 安装

### 推荐方式（OpenClaw）

将此提示词粘贴到你的 OpenClaw 代理中：

> Install or update the Palaia memory skill from ClawHub to the latest version (even if already present). Read the SKILL.md completely and follow it step by step. Run `palaia init`, then `palaia doctor --fix` and resolve all warnings — don't stop until the doctor report is clean. Set up completely.

就这样。代理会处理一切：安装、插件设置、配置和验证。

### 手动 / 专家设置

> **注意：** 手动安装必须达到与上述提示词相同的结果。遵循所有步骤——跳过任何一步都会让你得到一个不完整的设置。

1. 安装 CLI 和插件：
```bash
pip install "palaia[fastembed]"
npm install -g @byte5ai/palaia@latest
```

2. 配置 OpenClaw 插件（先读后追加，绝不覆盖已有数组）：
```bash
PALAIA_PATH="$(npm root -g)/@byte5ai/palaia"
```
添加到你的 `openclaw.json`：
```json
{
  "plugins": {
    "load": { "paths": ["<PALAIA_PATH>"] },
    "allow": ["..existing..", "palaia"],
    "slots": { "memory": "palaia" },
    "entries": { "palaia": { "enabled": true } }
  }
}
```

3. 初始化并验证：
```bash
openclaw gateway restart
palaia init
palaia doctor --fix        # Resolve ALL warnings
palaia warmup
```

4. 阅读随插件捆绑的 SKILL.md——它包含完整的使用指南、上手流程，以及推荐提示词本会自动引导你完成的代理实战指南。

**从 v1.x 升级？** 运行 `palaia doctor --fix` 以获取新的优化默认值。

## 快速开始

```bash
palaia init                                         # Initialize store
palaia write "API rate limit is 100 req/min" \
  --type memory --tags api,limits                   # Save knowledge
palaia query "what's the rate limit"                # Find it by meaning
```

---

## 为什么选择 Palaia？

### WAL 支持的崩溃安全
每次写入都先经过预写日志，然后才触及存储。写入中途断电？Palaia 在下次启动时自动恢复。无数据丢失。无损坏。无"糟糕"。

### 智能分层
记忆按使用情况自动组织：HOT（活跃）、WARM（近期）、COLD（归档）。频繁访问的条目保持快速。没有任何内容被删除——旧记忆淡入后台存储。

### 结构化条目类型
并非所有知识都相同。将条目分类为 `memory`（事实、决策）、`process`（工作流、清单）或 `task`（带状态、优先级、负责人的行动项）。按类型查询以获得聚焦的结果。

### 多代理协作
多个代理共享一个存储，并具有基于作用域的访问控制。私有条目保持私有。团队条目被共享。项目对相关知识进行分组。代理间备忘录支持异步通信。

### 零云架构
一切都在你的机器上运行。核心功能无需 API 密钥。无数据库服务器。无云依赖。你的数据永不离开你的基础设施。

### 自适应提醒
Palaia 通过 CLI 输出提示教代理养成良好习惯——一旦它们学会就停止。毕业系统跟踪连续成功，并在代理表现出独立性时退役提醒。回归检测会在习惯滑坡时重新激活提醒。

### OpenClaw 原生
作为一等的 OpenClaw 插件构建。自动捕获重要交流。在每个提示前进行基于查询的上下文回忆。LLM 驱动的知识提取。可配置的捕获级别，从保守到激进。

---

## 功能

| 功能 | 详情 |
|---------|---------|
| **语义搜索** | 按含义而非关键词查找。提供商：fastembed、sentence-transformers、OpenAI、Gemini、Ollama、BM25 |
| **崩溃安全写入** | WAL 支持——可在断电、终止、OOM 中存活 |
| **自动捕获** | OpenClaw 插件自动捕获重要交流 |
| **结构化类型** | memory、process、task——带状态、优先级、负责人字段 |
| **多代理** | 共享存储，作用域（private/team/public），代理别名，代理间备忘录 |
| **智能分层** | 基于访问模式的 HOT → WARM → COLD 轮转 |
| **垃圾回收** | 自动分层轮转、WAL 清理、过期条目管理 |
| **OpenClaw 插件** | 内置记忆的即插即用替代品——基于查询的回忆、自动捕获、LLM 提取 |
| **嵌入服务器** | 长期运行的子进程保持模型加载——查询耗时约 0.5s 而非 6-16s |
| **项目** | 按项目分组条目，带默认作用域和所有权 |
| **文档摄取** | 索引 PDF、HTML、Markdown 以进行 RAG 搜索 |
| **自适应提醒** | 教代理最佳实践，在它们学会时毕业 |

---

## 对比

| 功能 | Palaia | Stock Memory | Mem0 | Engram |
|---------|--------|-------------|------|--------|
| 本地优先 | 是 | 是 | 否（云） | 是 |
| 崩溃安全（WAL） | 是 | 否 | 不适用 | 否 |
| 自动捕获 | 是（插件） | 否 | 是 | 否 |
| 结构化类型 | 是（memory/process/task） | 否 | 否 | 否 |
| 多代理作用域 | 是（private/team/public） | 否 | 按用户 | 否 |
| 智能分层 | 是（HOT/WARM/COLD） | 否 | 否 | 否 |
| 垃圾回收 | 是（自动） | 手动 | 托管 | 手动 |
| OpenClaw 插件 | 原生 | 内置 | 否 | 否 |
| 语义搜索 | 混合（嵌入 + BM25） | 无 | 嵌入 | 嵌入 |
| 零云依赖 | 是 | 是 | 否 | 是 |

---

## 配置

### 插件配置（OpenClaw）

在 `openclaw.json` 的 `plugins.entries.palaia.config` 下设置：

| 键 | 默认值 | 说明 |
|-----|---------|-------------|
| `memoryInject` | `true` | 将相关记忆注入代理上下文 |
| `maxInjectedChars` | `8000` | 注入记忆上下文的最大字符数 |
| `autoCapture` | `true` | 自动捕获重要交流 |
| `captureFrequency` | `"significant"` | `"every"` 或 `"significant"` |
| `captureMinTurns` | `2` | 捕获前的最小轮次 |
| `captureModel` | auto | 用于 LLM 提取的模型（例如 `"anthropic/claude-haiku-3"`） |
| `recallMode` | `"query"` | `"list"`（基于分层）或 `"query"`（语义） |
| `recallTypeWeight` | `{process:1.5, task:1.2, memory:1.0}` | 类型感知的结果加权 |
| `embeddingServer` | `true` | 将嵌入模型保持在长期运行的子进程中加载，以实现快速查询（约 0.5s vs 约 6s）。失败时回退到 CLI。 |

### 捕获级别

通过 `palaia init --capture-level` 配置：

| 级别 | autoCapture | 频率 | 最小轮次 |
|-------|-------------|-----------|-----------|
| `off` | false | — | — |
| `sparsam` | true | significant | 5 |
| `normal` | true | significant | 2 |
| `aggressiv` | true | every | 1 |

---

## 代理别名系统

多个代理身份可以通过别名共享条目。别名将一个代理名称映射到另一个，因此查询和作用域检查会同时匹配两者。

```bash
# Set alias: "default" is treated as "HAL"
palaia alias set default HAL

# List aliases
palaia alias list

# Remove alias
palaia alias remove default
```

当代理 "HAL" 查询时，归 "default" 所有的条目（反之亦然）会被包含进来。这在代理于不同上下文中以不同名称运行但应共享同一记忆时很有用。

## 项目锁定

咨询性锁防止多个代理同时处理同一项目。锁具有可配置的 TTL（默认：30 分钟）并自动过期。

```bash
# Lock a project
palaia project lock myproject --agent CyberClaw --reason "refactoring"

# Check lock status
palaia project lock-status myproject

# Release lock
palaia project unlock myproject

# Force-break a stuck lock
palaia project break-lock myproject

# List all active locks
palaia project locks
```

锁是咨询性的——它们不阻止写入，但代理应在开始处理某个项目之前进行检查。

---

## CLI 参考

```
palaia init [--agent NAME] [--capture-level LEVEL]   Initialize store
palaia write "text" [--type TYPE] [--tags a,b]       Save a memory
palaia query "search" [--type TYPE] [--project P]    Search by meaning
palaia get <id>                                       Read specific entry
palaia list [--tier T] [--type T] [--status S]       List entries
palaia edit <id> [--status done]                      Edit entry
palaia status                                         System health
palaia doctor [--fix]                                 Diagnose + fix
palaia project create|list|show|query|delete          Manage projects
palaia memo send|inbox|ack|broadcast                  Inter-agent messaging
palaia ingest <source> [--project P]                  Index documents (RAG)
palaia detect                                         Available providers
palaia warmup                                         Pre-build search index
palaia migrate [--suggest]                            Import / suggest types
```

所有命令均支持 `--json` 以获得机器可读的输出。

---

## 开发

```bash
git clone https://github.com/iret77/palaia.git
cd palaia
pip install -e ".[dev]"
pytest
```

640+ 个测试。欢迎贡献。

## 链接

- [GitHub](https://github.com/iret77/palaia) — 源码 + Issues
- [PyPI](https://pypi.org/project/palaia/) — 包注册表
- [ClawHub](https://clawhub.com/skills/palaia) — 通过代理技能安装
- [OpenClaw](https://openclaw.ai) — Palaia 为之构建的代理平台
- [CHANGELOG](CHANGELOG.md) — 发布历史

---

MIT — (c) 2026 [byte5 GmbH](https://byte5.de)
