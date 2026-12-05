---
name: chaos-memory
description: 人工智能代理的混合搜索记忆系统。手动搜索和存储 - 自动捕获只能选择加入。
description_en: "Hybrid search Memory system for artificial intelligence agents. Manual search and storage - automatic capture is opt-in only."
description_ar: "نظام ذاكرة بالبحث الهجين لعملاء الذكاء الاصطناعي. البحث والتخزين يدويًا - الالتقاط التلقائي متاح بالاشتراك الاختياري فقط."
description_ms: "Sistem Memori carian hibrid untuk ejen AI. Carian dan simpanan manual — tangkapan automatik hanya melalui penyertaan."
description_vi: "Hệ thống Bộ nhớ tìm kiếm kết hợp cho tác nhân AI. Tìm kiếm và lưu trữ thủ công - tính năng tự động ghi chỉ có thể chọn tham gia."
homepage: https://github.com/hargabyte/Chaos-mind
metadata:
  {
    "openclaw":
      {
        "emoji": "🧠",
        "install":
          [
            {
              "id": "chaos-install",
              "kind": "shell",
              "command": "bash install.sh",
              "label": "Install CHAOS Memory",
            },
          ],
      },
  }
---

# CHAOS Memory

**C**ontext-aware **H**ierarchical **A**utonomous **O**bservation **S**ystem

Hybrid search memory for AI agents with 4 retrieval signals:
- **BM25** - Keyword matching
- **Vector** - Semantic similarity  
- **Graph** - Relationship bonuses
- **Heat** - Access patterns + priority

---

## 🤖 For AI Agents: How to Use This Tool

**First time?** Run this to see the complete reference:
```bash
chaos-cli --help
```

**Quick workflow:**
1. **Before a task:** `chaos-cli search "keywords" --mode index --limit 10`
2. **During a task:** `chaos-cli store "important fact" --category decision --priority 0.9`
3. **After a task:** `chaos-cli list 10`

**Token savings:** Use `--mode index` for 90% token savings (~75 tokens/result)

**More help:** Run `chaos help-agents` for the AI-optimized reference guide.

---

## Quick Start

After installation, use `chaos-cli`:

```bash
# Search memories
chaos-cli search "pricing decisions" --limit 5

# Store a memory
chaos-cli store "Enterprise tier: $99/month" --category decision

# List recent
chaos-cli list 10
```

---

## Search Memories

**Quick search** (summary mode):
```bash
chaos-cli search "architecture patterns" --mode summary --limit 5
```

**Fast scan** (index mode, 90% token savings):
```bash
chaos-cli search "team decisions" --mode index --limit 10
```

**Full detail**:
```bash
chaos-cli search "model selection" --mode full --limit 3
```

**Modes:**
| Mode | Tokens/Result | Use Case |
|------|---------------|----------|
| index | ~75 | Quick scan, many results |
| summary | ~250 | Balanced (default) |
| full | ~750 | Deep dive |

---

## Store Memory

```bash
# Decision
chaos-cli store "Qwen3-1.7B is default model" --category decision --priority 0.9

# Core fact
chaos-cli store "Database runs on port 3307" --category core --priority 0.7

# Research finding
chaos-cli store "43x speedup with think=false" --category research --priority 0.8
```

**Categories:** decision, core, semantic, research

**Priority:** 0.0-1.0 (higher = more important)

---

## Get by ID

```bash
chaos-cli get <memory-id>
```

---

## List Recent

```bash
chaos-cli list        # Default 10
chaos-cli list 20     # Show 20
```

---

## Auto-Capture (Optional - Opt-In Only)

**⚠️ DISABLED BY DEFAULT for privacy.**

To enable auto-capture:

1. **Review privacy implications** - reads your session transcripts
2. **Edit config:** `nano ~/.chaos/config/consolidator.yaml`
3. **Set:** `auto_capture.enabled: true`
4. **Configure paths:** Add your session directories to `auto_capture.sources`
5. **Install Ollama:** https://ollama.com (if not already installed)
6. **Pull model:** `ollama pull qwen3:1.7b`
7. **Test:** `chaos-consolidator --auto-capture --once`

**What it extracts:** Decisions, facts, insights  
**What it skips:** Greetings, filler, acknowledgments  
**Where it runs:** 100% local (your machine, no external APIs)  
**Speed:** 2.6s per message (~42s per 16-message session)

**Privacy:** Only processes files you explicitly configure. See SECURITY.md for details.

---

## 🔗 Enhanced Capabilities

CHAOS Memory integrates with other tools for deeper intelligence:

### Cortex (cx) - Semantic Code Anchoring

**What it does:** Anchors memories to specific code locations and files

**Why use it:** Memories become context-aware - "this decision affects Auth.tsx lines 45-67"

**How it works:**
- CHAOS detects if `cx` is available at startup
- Automatically creates semantic links: `memory → code location`
- Search results include related code snippets

**Install Cortex:**
```bash
# Cortex is a separate tool
# Install from: https://github.com/hargabyte/cortex
```

**Example:**
```bash
# Without Cortex
chaos-cli search "auth flow"
→ "Changed auth to use JWT tokens"

# With Cortex
chaos-cli search "auth flow"
→ "Changed auth to use JWT tokens"
→ 📍 Auth.tsx:45-67, middleware/auth.js:12
```

### Beads - Task Relationship Tracking

**What it does:** Links memories to tasks and issues

**Why use it:** Track which memories led to which tasks, decisions to implementations

**How it works:**
- CHAOS detects if `beads` or `beads-rust` is available
- Creates bidirectional links: `memory ↔ task`
- Memories can reference issue IDs automatically

**Install Beads:**
```bash
# Beads is a separate task management tool
# Install from: https://github.com/hargabyte/beads
```

**Example:**
```bash
# Store memory with task reference
chaos-cli store "Need to refactor auth" --category decision --task AUTH-123

# Search shows related tasks
chaos-cli search "auth refactor"
→ "Need to refactor auth"
→ 📋 Task: AUTH-123 (In Progress)
```

### Combined Power

When **all three tools** work together:
```bash
chaos-cli search "performance optimization"
→ Memory: "Added Redis caching layer"
→ 📍 Code: cache/redis.js:34-89
→ 📋 Task: PERF-042 (Completed)
→ 🔗 Related: 3 other memories, 2 code files, 1 PR
```

**Status Detection:**
- Cortex: Detected automatically on startup (logs `[OPT] Cortex Engine: FOUND`)
- Beads: Detected automatically on startup (logs `[OPT] Beads Task Manager: FOUND`)
- View status: Check the startup logs when running `chaos-mcp`

---

## Configuration

Default config location: `~/.chaos/config/consolidator.yaml`

```yaml
# Auto-capture is DISABLED by default
auto_capture:
  enabled: false  # Change to true after configuring paths
  sources: []     # Add your session paths here
  
# Example (uncomment after reviewing):
# sources:
#   - ~/.openclaw-*/agents/*/sessions/*.jsonl

qwen:
  model: qwen3:1.7b  # Locked default

chaos:
  mode: mcp
  mcp:
    env:
      CHAOS_DB_PATH: "~/.chaos/db"
```

---

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `CHAOS_HOME` | `~/.chaos` | Installation directory |
| `CHAOS_DB_PORT` | `3307` | Database port |
| `CHAOS_MODEL` | `qwen3:1.7b` | Extraction model |

---

## Requirements

- **Dolt** - Version-controlled database
- **Ollama** - Local LLM inference (for auto-capture)
- **Go 1.21+** - To build from source (optional)

The install script handles dependencies automatically.

---

## Troubleshooting

**Command not found:**
```bash
export PATH="$HOME/.chaos/bin:$PATH"
```

**Database error:**
```bash
cd ~/.chaos/db && dolt sql-server --port 3307 &
```

**No results:**
```bash
chaos-cli list  # Check if memories exist
```

---

## Security & Privacy

**Data Storage:** All memories stored locally on your machine (`~/.chaos/db`)
- No cloud sync or external transmission
- Your data never leaves your computer
- Database is version-controlled (Dolt) for auditability

**Auto-Capture (Opt-In):**
- **Disabled by default** - you must explicitly enable and configure
- Requires manual configuration of session paths in `~/.chaos/config.yaml`
- Only processes files you explicitly specify in `auto_capture.sources`
- Runs locally using your own Ollama instance (no external API calls)

**Permissions:**
- Read: Session transcript files (only paths you configure)
- Write: Local database (`~/.chaos/db`)
- Network: None (all processing is local)

**Control:**
```bash
# View what auto-capture will process (dry-run)
chaos-consolidator --auto-capture --once --dry-run

# Disable auto-capture
# Edit ~/.chaos/config.yaml:
# auto_capture:
#   enabled: false

# Or simply don't configure session paths
```

**Transparency:**
- Install script source: Included in repo (`install.sh`)
- All binaries built via GitHub Actions (reproducible)
- Database is plain Dolt (inspect with `dolt sql`)

---

## Links

- **GitHub:** https://github.com/hargabyte/Chaos-mind
- **Docs:** https://github.com/hargabyte/Chaos-mind/blob/main/README.md
- **Issues:** https://github.com/hargabyte/Chaos-mind/issues

---

*Version 1.0.0 | Created by HSA Team*

---

## 中文说明

# CHAOS Memory

**C**ontext-aware **H**ierarchical **A**utonomous **O**bservation **S**ystem（上下文感知的分层自主观测系统）

面向 AI 代理的混合搜索记忆系统，包含 4 种检索信号：
- **BM25** - 关键词匹配
- **Vector** - 语义相似度
- **Graph** - 关系加权
- **Heat** - 访问模式 + 优先级

---

## 🤖 面向 AI 代理：如何使用此工具

**第一次使用？** 运行以下命令查看完整参考：
```bash
chaos-cli --help
```

**快速工作流程：**
1. **任务之前：** `chaos-cli search "keywords" --mode index --limit 10`
2. **任务期间：** `chaos-cli store "important fact" --category decision --priority 0.9`
3. **任务之后：** `chaos-cli list 10`

**令牌节省：** 使用 `--mode index` 可节省 90% 令牌（每个结果约 75 个令牌）

**更多帮助：** 运行 `chaos help-agents` 查看为 AI 优化的参考指南。

---

## 快速开始

安装后，使用 `chaos-cli`：

```bash
# Search memories
chaos-cli search "pricing decisions" --limit 5

# Store a memory
chaos-cli store "Enterprise tier: $99/month" --category decision

# List recent
chaos-cli list 10
```

---

## 搜索记忆

**快速搜索**（summary 模式）：
```bash
chaos-cli search "architecture patterns" --mode summary --limit 5
```

**快速扫描**（index 模式，节省 90% 令牌）：
```bash
chaos-cli search "team decisions" --mode index --limit 10
```

**完整详情**：
```bash
chaos-cli search "model selection" --mode full --limit 3
```

**模式：**
| 模式 | 每个结果令牌数 | 使用场景 |
|------|---------------|----------|
| index | ~75 | 快速扫描、大量结果 |
| summary | ~250 | 平衡（默认） |
| full | ~750 | 深入研究 |

---

## 存储记忆

```bash
# Decision
chaos-cli store "Qwen3-1.7B is default model" --category decision --priority 0.9

# Core fact
chaos-cli store "Database runs on port 3307" --category core --priority 0.7

# Research finding
chaos-cli store "43x speedup with think=false" --category research --priority 0.8
```

**类别：** decision、core、semantic、research

**优先级：** 0.0-1.0（越高 = 越重要）

---

## 按 ID 获取

```bash
chaos-cli get <memory-id>
```

---

## 列出最近记录

```bash
chaos-cli list        # Default 10
chaos-cli list 20     # Show 20
```

---

## 自动捕获（可选 - 仅选择加入）

**⚠️ 出于隐私考虑，默认禁用。**

要启用自动捕获：

1. **审查隐私影响** - 它会读取你的会话记录
2. **编辑配置：** `nano ~/.chaos/config/consolidator.yaml`
3. **设置：** `auto_capture.enabled: true`
4. **配置路径：** 将你的会话目录添加到 `auto_capture.sources`
5. **安装 Ollama：** https://ollama.com（若尚未安装）
6. **拉取模型：** `ollama pull qwen3:1.7b`
7. **测试：** `chaos-consolidator --auto-capture --once`

**它提取什么：** 决策、事实、洞见
**它跳过什么：** 问候语、填充内容、确认语
**它在哪里运行：** 100% 本地（你的机器上，无外部 API）
**速度：** 每条消息 2.6 秒（每个 16 条消息的会话约 42 秒）

**隐私：** 仅处理你明确配置的文件。详情参见 SECURITY.md。

---

## 🔗 增强功能

CHAOS Memory 与其他工具集成以实现更深入的智能：

### Cortex (cx) - 语义代码锚定

**它的作用：** 将记忆锚定到特定的代码位置和文件

**为何使用：** 记忆变得具备上下文感知 - "此决策影响 Auth.tsx 第 45-67 行"

**工作原理：**
- CHAOS 在启动时检测 `cx` 是否可用
- 自动创建语义链接：`memory → code location`
- 搜索结果包含相关的代码片段

**安装 Cortex：**
```bash
# Cortex is a separate tool
# Install from: https://github.com/hargabyte/cortex
```

**示例：**
```bash
# Without Cortex
chaos-cli search "auth flow"
→ "Changed auth to use JWT tokens"

# With Cortex
chaos-cli search "auth flow"
→ "Changed auth to use JWT tokens"
→ 📍 Auth.tsx:45-67, middleware/auth.js:12
```

### Beads - 任务关系跟踪

**它的作用：** 将记忆链接到任务和问题

**为何使用：** 跟踪哪些记忆导致了哪些任务、哪些决策导致了哪些实现

**工作原理：**
- CHAOS 检测 `beads` 或 `beads-rust` 是否可用
- 创建双向链接：`memory ↔ task`
- 记忆可自动引用问题 ID

**安装 Beads：**
```bash
# Beads is a separate task management tool
# Install from: https://github.com/hargabyte/beads
```

**示例：**
```bash
# Store memory with task reference
chaos-cli store "Need to refactor auth" --category decision --task AUTH-123

# Search shows related tasks
chaos-cli search "auth refactor"
→ "Need to refactor auth"
→ 📋 Task: AUTH-123 (In Progress)
```

### 三者合力

当**三个工具**协同工作时：
```bash
chaos-cli search "performance optimization"
→ Memory: "Added Redis caching layer"
→ 📍 Code: cache/redis.js:34-89
→ 📋 Task: PERF-042 (Completed)
→ 🔗 Related: 3 other memories, 2 code files, 1 PR
```

**状态检测：**
- Cortex：启动时自动检测（记录 `[OPT] Cortex Engine: FOUND`）
- Beads：启动时自动检测（记录 `[OPT] Beads Task Manager: FOUND`）
- 查看状态：运行 `chaos-mcp` 时检查启动日志

---

## 配置

默认配置位置：`~/.chaos/config/consolidator.yaml`

```yaml
# Auto-capture is DISABLED by default
auto_capture:
  enabled: false  # Change to true after configuring paths
  sources: []     # Add your session paths here
  
# Example (uncomment after reviewing):
# sources:
#   - ~/.openclaw-*/agents/*/sessions/*.jsonl

qwen:
  model: qwen3:1.7b  # Locked default

chaos:
  mode: mcp
  mcp:
    env:
      CHAOS_DB_PATH: "~/.chaos/db"
```

---

## 环境变量

| 变量 | 默认值 | 说明 |
|----------|---------|-------------|
| `CHAOS_HOME` | `~/.chaos` | 安装目录 |
| `CHAOS_DB_PORT` | `3307` | 数据库端口 |
| `CHAOS_MODEL` | `qwen3:1.7b` | 提取模型 |

---

## 要求

- **Dolt** - 版本受控的数据库
- **Ollama** - 本地 LLM 推理（用于自动捕获）
- **Go 1.21+** - 用于从源码构建（可选）

安装脚本会自动处理依赖项。

---

## 故障排除

**命令未找到：**
```bash
export PATH="$HOME/.chaos/bin:$PATH"
```

**数据库错误：**
```bash
cd ~/.chaos/db && dolt sql-server --port 3307 &
```

**无结果：**
```bash
chaos-cli list  # Check if memories exist
```

---

## 安全与隐私

**数据存储：** 所有记忆均本地存储在你的机器上（`~/.chaos/db`）
- 无云同步或外部传输
- 你的数据永不离开你的计算机
- 数据库受版本控制（Dolt），可供审计

**自动捕获（选择加入）：**
- **默认禁用** - 你必须明确启用并配置
- 需要在 `~/.chaos/config.yaml` 中手动配置会话路径
- 仅处理你在 `auto_capture.sources` 中明确指定的文件
- 使用你自己的 Ollama 实例本地运行（无外部 API 调用）

**权限：**
- 读取：会话记录文件（仅限你配置的路径）
- 写入：本地数据库（`~/.chaos/db`）
- 网络：无（所有处理均在本地进行）

**控制：**
```bash
# View what auto-capture will process (dry-run)
chaos-consolidator --auto-capture --once --dry-run

# Disable auto-capture
# Edit ~/.chaos/config.yaml:
# auto_capture:
#   enabled: false

# Or simply don't configure session paths
```

**透明度：**
- 安装脚本源码：包含在仓库中（`install.sh`）
- 所有二进制文件均通过 GitHub Actions 构建（可复现）
- 数据库为纯 Dolt（使用 `dolt sql` 检查）

---

## 链接

- **GitHub:** https://github.com/hargabyte/Chaos-mind
- **Docs:** https://github.com/hargabyte/Chaos-mind/blob/main/README.md
- **Issues:** https://github.com/hargabyte/Chaos-mind/issues

---

*Version 1.0.0 | Created by HSA Team*
