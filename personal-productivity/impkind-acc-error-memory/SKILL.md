---
name: acc-error-memory
description: AI 代理的错误模式跟踪。检测纠正措施，升级重复出现的错误，学习缓解措施。 AI Brain 系列中的“出了问题”探测器。
description_en: >-
  Error pattern tracking for AI agents. Detect corrective actions, escalate recurring errors, and learn mitigations. The "something went wrong" detector from the AI ​​Brain series.
description_ar: >-
  تتبع نمط الخطأ لوكلاء الذكاء الاصطناعي. اكتشاف الإجراءات التصحيحية، وتصعيد الأخطاء المتكررة، والتعرف على وسائل التخفيف. كاشف "حدث خطأ ما" من سلسلة AI Brain.
description_ms: >-
  Penjejakan corak ralat untuk ejen AI. Kesan tindakan pembetulan, naik taraf ralat berulang, pelajari langkah mitigasi. Pengesan "apa yang tidak kena" dalam siri AI Brain.
description_vi: >-
  Theo dõi mẫu lỗi cho tác nhân AI. Phát hiện hành động khắc phục, nâng cấp các lỗi lặp lại, học các biện pháp giảm thiểu. Công cụ phát hiện "có gì đó sai" trong dòng AI Brain.
metadata:
  openclaw:
    emoji: "⚡"
    version: "1.0.0"
    author: "ImpKind"
    repo: "https://github.com/ImpKind/acc-error-memory"
    requires:
      os: ["darwin", "linux"]
      bins: ["python3", "jq"]
    tags: ["memory", "monitoring", "ai-brain", "error-detection"]
---

# Anterior Cingulate Memory ⚡

**Conflict detection and error monitoring for AI agents.** Part of the AI Brain series.

The anterior cingulate cortex (ACC) monitors for errors and conflicts. This skill gives your AI agent the ability to learn from mistakes — tracking error patterns over time and becoming more careful in contexts where it historically fails.

## The Problem

AI agents make mistakes:
- Misunderstand user intent
- Give wrong information
- Use the wrong tone
- Miss context from earlier in conversation

Without tracking, the same mistakes repeat. The ACC detects and logs these errors, building awareness that persists across sessions.

## The Solution

Track error patterns with:
- **Pattern detection** — recurring error types get escalated
- **Severity levels** — normal (1x), warning (2x), critical (3+)
- **Resolution tracking** — patterns clear after 30+ days
- **Watermark system** — incremental processing, no re-analysis

## Configuration

### ACC_MODELS (Model Agnostic)

The LLM screening and calibration scripts are model-agnostic. Set `ACC_MODELS` to use any CLI-accessible model:

```bash
# Default (Anthropic Claude via CLI)
export ACC_MODELS="claude --model haiku -p,claude --model sonnet -p"

# Ollama (local)
export ACC_MODELS="ollama run llama3,ollama run mistral"

# OpenAI
export ACC_MODELS="openai chat -m gpt-4o-mini,openai chat -m gpt-4o"

# Single model (no fallback)
export ACC_MODELS="claude --model haiku -p"
```

**Format:** Comma-separated CLI commands. Each command is invoked with the prompt appended as the final argument. Models are tried in order — if the first fails/times out (45s), the next is used as fallback.

**Scripts that use ACC_MODELS:**
- `haiku-screen.sh` — LLM confirmation of regex-filtered error candidates
- `calibrate-patterns.sh` — Pattern calibration via LLM classification

## Quick Start

### 1. Install

```bash
cd ~/.openclaw/workspace/skills/anterior-cingulate-memory
./install.sh --with-cron
```

This will:
- Create `memory/acc-state.json` with empty patterns
- Generate `ACC_STATE.md` for session context
- Set up cron for analysis 3x daily (4 AM, 12 PM, 8 PM)

### 2. Check current state

```bash
./scripts/load-state.sh
# ⚡ ACC State Loaded:
# Active patterns: 2
# - tone_mismatch: 2x (warning)
# - missed_context: 1x (normal)
```

### 3. Manual error logging

```bash
./scripts/log-error.sh \
  --pattern "factual_error" \
  --context "Stated Python 3.9 was latest when it's 3.12" \
  --mitigation "Always web search for version numbers"
```

### 4. Check for resolved patterns

```bash
./scripts/resolve-check.sh
# Checks patterns not seen in 30+ days
```

## Scripts

| Script | Purpose |
|--------|---------|
| `preprocess-errors.sh` | Extract user+assistant exchanges since watermark |
| `encode-pipeline.sh` | Run full preprocessing pipeline |
| `log-error.sh` | Log an error with pattern, context, mitigation |
| `load-state.sh` | Human-readable state for session context |
| `resolve-check.sh` | Check for patterns ready to resolve (30+ days) |
| `update-watermark.sh` | Update processing watermark |
| `sync-state.sh` | Generate ACC_STATE.md from acc-state.json |
| `log-event.sh` | Log events for brain analytics |

## How It Works

### 1. Preprocessing Pipeline

The `encode-pipeline.sh` extracts exchanges from session transcripts:

```bash
./scripts/encode-pipeline.sh --no-spawn
# ⚡ ACC Encode Pipeline
# Step 1: Extracting exchanges...
# Found 47 exchanges to analyze
```

Output: `pending-errors.json` with user+assistant pairs:
```json
[
  {
    "assistant_text": "The latest Python version is 3.9",
    "user_text": "Actually it's 3.12 now",
    "timestamp": "2026-02-11T10:00:00Z"
  }
]
```

### 2. Error Analysis (via Cron Agent)

An LLM (configured via `ACC_MODELS`) analyzes each exchange for:
- Direct corrections ("no", "wrong", "that's not right")
- Implicit corrections ("actually...", "I meant...")
- Frustration signals ("you're not understanding")
- User confusion caused by the agent

### 3. Pattern Tracking

Errors are logged with pattern names:
```bash
./scripts/log-error.sh --pattern "factual_error" --context "..." --mitigation "..."
```

Patterns escalate with repetition:
- **1x** → normal (noted)
- **2x** → warning (watch for this)
- **3+** → critical (actively avoid!)

### 4. Resolution

Patterns not seen for 30+ days move to resolved:
```bash
./scripts/resolve-check.sh
# ✓ Resolved: version_numbers (32 days clear)
```

## Cron Schedule

Default: 3x daily for faster feedback loop

```bash
# Add to cron
openclaw cron add --name acc-analysis \
  --cron "0 4,12,20 * * *" \
  --session isolated \
  --agent-turn "Run ACC analysis pipeline..."
```

## State File Format

```json
{
  "version": "2.0",
  "lastUpdated": "2026-02-11T12:00:00Z",
  "activePatterns": {
    "factual_error": {
      "count": 3,
      "severity": "critical",
      "firstSeen": "2026-02-01T10:00:00Z",
      "lastSeen": "2026-02-10T15:00:00Z",
      "context": "Stated outdated version numbers",
      "mitigation": "Always verify versions with web search"
    }
  },
  "resolved": {
    "tone_mismatch": {
      "count": 2,
      "resolvedAt": "2026-02-11T04:00:00Z",
      "daysClear": 32
    }
  },
  "stats": {
    "totalErrorsLogged": 15
  }
}
```

## Event Logging

Track ACC activity over time:

```bash
./scripts/log-event.sh analysis errors_found=2 patterns_active=3 patterns_resolved=1
```

Events append to `~/.openclaw/workspace/memory/brain-events.jsonl`:
```json
{"ts":"2026-02-11T12:00:00Z","type":"acc","event":"analysis","errors_found":2,"patterns_active":3}
```

## Integration with OpenClaw

### Add to session startup (AGENTS.md)

```markdown
## Every Session
1. Load hippocampus: `./scripts/load-core.sh`
2. Load emotional state: `./scripts/load-emotion.sh`
3. **Load error patterns:** `~/.openclaw/workspace/skills/anterior-cingulate-memory/scripts/load-state.sh`
```

### Behavior Guidelines

When you see patterns in ACC state:
- 🔴 **Critical (3+)** — actively verify before responding in this area
- ⚠️ **Warning (2x)** — be extra careful
- ✅ **Resolved** — lesson learned, don't repeat

## Future: Amygdala Integration

*Planned:* Connect ACC to amygdala so errors affect emotional state:
- Errors → lower valence, higher alertness
- Clean runs → maintain positive state
- Pattern resolution → sense of accomplishment

## AI Brain Series

| Part | Function | Status |
|------|----------|--------|
| [hippocampus](https://www.clawhub.ai/skills/hippocampus) | Memory formation, decay, reinforcement | ✅ Live |
| [amygdala-memory](https://www.clawhub.ai/skills/amygdala-memory) | Emotional processing | ✅ Live |
| [vta-memory](https://www.clawhub.ai/skills/vta-memory) | Reward and motivation | ✅ Live |
| **anterior-cingulate-memory** | Conflict detection, error monitoring | ✅ Live |
| [basal-ganglia-memory](https://www.clawhub.ai/skills/basal-ganglia-memory) | Habit formation | 🚧 Development |
| [insula-memory](https://www.clawhub.ai/skills/insula-memory) | Internal state awareness | 🚧 Development |

## Philosophy

The ACC in the human brain creates that "something's off" feeling — the pre-conscious awareness that you've made an error. This skill gives AI agents a similar capability: persistent awareness of mistake patterns that influences future behavior.

Mistakes aren't failures. They're data. The ACC turns that data into learning.

---

*Built with ⚡ by the OpenClaw community*

---

## 中文说明

# Anterior Cingulate Memory ⚡

**面向 AI 代理的冲突检测与错误监控。** AI Brain 系列的一部分。

前扣带皮层（ACC）监控错误和冲突。此技能赋予你的 AI 代理从错误中学习的能力——随时间跟踪错误模式，并在其历史上容易失败的情境中变得更加谨慎。

## 问题所在

AI 代理会犯错：
- 误解用户意图
- 给出错误信息
- 使用错误的语气
- 遗漏对话早期的上下文

如果不跟踪，同样的错误会重复发生。ACC 检测并记录这些错误，建立跨会话持久的意识。

## 解决方案

通过以下方式跟踪错误模式：
- **模式检测** — 反复出现的错误类型会被升级
- **严重程度级别** — 正常（1 次）、警告（2 次）、严重（3 次以上）
- **解决跟踪** — 模式在 30 天以上后清除
- **水位标记系统** — 增量处理，无需重新分析

## 配置

### ACC_MODELS（模型无关）

LLM 筛选和校准脚本与模型无关。设置 `ACC_MODELS` 以使用任何可通过 CLI 访问的模型：

```bash
# Default (Anthropic Claude via CLI)
export ACC_MODELS="claude --model haiku -p,claude --model sonnet -p"

# Ollama (local)
export ACC_MODELS="ollama run llama3,ollama run mistral"

# OpenAI
export ACC_MODELS="openai chat -m gpt-4o-mini,openai chat -m gpt-4o"

# Single model (no fallback)
export ACC_MODELS="claude --model haiku -p"
```

**格式：** 逗号分隔的 CLI 命令。每个命令在调用时将提示作为最后一个参数附加。模型按顺序尝试——如果第一个失败/超时（45 秒），则使用下一个作为回退。

**使用 ACC_MODELS 的脚本：**
- `haiku-screen.sh` — 对正则过滤的错误候选进行 LLM 确认
- `calibrate-patterns.sh` — 通过 LLM 分类进行模式校准

## 快速开始

### 1. 安装

```bash
cd ~/.openclaw/workspace/skills/anterior-cingulate-memory
./install.sh --with-cron
```

这将：
- 创建带空模式的 `memory/acc-state.json`
- 生成用于会话上下文的 `ACC_STATE.md`
- 设置每日 3 次的分析定时任务（凌晨 4 点、中午 12 点、晚上 8 点）

### 2. 检查当前状态

```bash
./scripts/load-state.sh
# ⚡ ACC State Loaded:
# Active patterns: 2
# - tone_mismatch: 2x (warning)
# - missed_context: 1x (normal)
```

### 3. 手动记录错误

```bash
./scripts/log-error.sh \
  --pattern "factual_error" \
  --context "Stated Python 3.9 was latest when it's 3.12" \
  --mitigation "Always web search for version numbers"
```

### 4. 检查已解决的模式

```bash
./scripts/resolve-check.sh
# Checks patterns not seen in 30+ days
```

## 脚本

| 脚本 | 用途 |
|--------|---------|
| `preprocess-errors.sh` | 提取自水位标记以来的 用户+助手 交流 |
| `encode-pipeline.sh` | 运行完整的预处理管道 |
| `log-error.sh` | 记录带模式、上下文、缓解措施的错误 |
| `load-state.sh` | 用于会话上下文的可读状态 |
| `resolve-check.sh` | 检查可解决的模式（30 天以上） |
| `update-watermark.sh` | 更新处理水位标记 |
| `sync-state.sh` | 从 acc-state.json 生成 ACC_STATE.md |
| `log-event.sh` | 记录用于大脑分析的事件 |

## 工作原理

### 1. 预处理管道

`encode-pipeline.sh` 从会话记录中提取交流：

```bash
./scripts/encode-pipeline.sh --no-spawn
# ⚡ ACC Encode Pipeline
# Step 1: Extracting exchanges...
# Found 47 exchanges to analyze
```

输出：带 用户+助手 对的 `pending-errors.json`：
```json
[
  {
    "assistant_text": "The latest Python version is 3.9",
    "user_text": "Actually it's 3.12 now",
    "timestamp": "2026-02-11T10:00:00Z"
  }
]
```

### 2. 错误分析（通过 Cron 代理）

一个 LLM（通过 `ACC_MODELS` 配置）分析每次交流，查找：
- 直接纠正（"no"、"wrong"、"that's not right"）
- 隐含纠正（"actually..."、"I meant..."）
- 沮丧信号（"you're not understanding"）
- 代理引起的用户困惑

### 3. 模式跟踪

错误以模式名称记录：
```bash
./scripts/log-error.sh --pattern "factual_error" --context "..." --mitigation "..."
```

模式随重复而升级：
- **1 次** → 正常（已记录）
- **2 次** → 警告（注意此项）
- **3 次以上** → 严重（主动避免！）

### 4. 解决

30 天以上未出现的模式移至已解决：
```bash
./scripts/resolve-check.sh
# ✓ Resolved: version_numbers (32 days clear)
```

## Cron 计划

默认：每日 3 次，以加快反馈循环

```bash
# Add to cron
openclaw cron add --name acc-analysis \
  --cron "0 4,12,20 * * *" \
  --session isolated \
  --agent-turn "Run ACC analysis pipeline..."
```

## 状态文件格式

```json
{
  "version": "2.0",
  "lastUpdated": "2026-02-11T12:00:00Z",
  "activePatterns": {
    "factual_error": {
      "count": 3,
      "severity": "critical",
      "firstSeen": "2026-02-01T10:00:00Z",
      "lastSeen": "2026-02-10T15:00:00Z",
      "context": "Stated outdated version numbers",
      "mitigation": "Always verify versions with web search"
    }
  },
  "resolved": {
    "tone_mismatch": {
      "count": 2,
      "resolvedAt": "2026-02-11T04:00:00Z",
      "daysClear": 32
    }
  },
  "stats": {
    "totalErrorsLogged": 15
  }
}
```

## 事件记录

随时间跟踪 ACC 活动：

```bash
./scripts/log-event.sh analysis errors_found=2 patterns_active=3 patterns_resolved=1
```

事件追加到 `~/.openclaw/workspace/memory/brain-events.jsonl`：
```json
{"ts":"2026-02-11T12:00:00Z","type":"acc","event":"analysis","errors_found":2,"patterns_active":3}
```

## 与 OpenClaw 的集成

### 添加到会话启动（AGENTS.md）

```markdown
## Every Session
1. Load hippocampus: `./scripts/load-core.sh`
2. Load emotional state: `./scripts/load-emotion.sh`
3. **Load error patterns:** `~/.openclaw/workspace/skills/anterior-cingulate-memory/scripts/load-state.sh`
```

### 行为指南

当你在 ACC 状态中看到模式时：
- 🔴 **严重（3 次以上）** — 在此领域回应前主动验证
- ⚠️ **警告（2 次）** — 格外小心
- ✅ **已解决** — 已吸取教训，不要重复

## 未来：杏仁核集成

*计划中：* 将 ACC 连接到杏仁核，使错误影响情绪状态：
- 错误 → 降低效价，提高警觉
- 干净运行 → 维持积极状态
- 模式解决 → 成就感

## AI Brain 系列

| 部分 | 功能 | 状态 |
|------|----------|--------|
| [hippocampus](https://www.clawhub.ai/skills/hippocampus) | 记忆形成、衰减、强化 | ✅ 上线 |
| [amygdala-memory](https://www.clawhub.ai/skills/amygdala-memory) | 情绪处理 | ✅ 上线 |
| [vta-memory](https://www.clawhub.ai/skills/vta-memory) | 奖励与动机 | ✅ 上线 |
| **anterior-cingulate-memory** | 冲突检测、错误监控 | ✅ 上线 |
| [basal-ganglia-memory](https://www.clawhub.ai/skills/basal-ganglia-memory) | 习惯形成 | 🚧 开发中 |
| [insula-memory](https://www.clawhub.ai/skills/insula-memory) | 内部状态感知 | 🚧 开发中 |

## 理念

人脑中的 ACC 创造了那种 "有点不对劲" 的感觉——你犯了错误的前意识察觉。此技能赋予 AI 代理类似的能力：对错误模式的持久察觉，并影响未来行为。

错误不是失败。它们是数据。ACC 将这些数据转化为学习。

---

*由 OpenClaw 社区用 ⚡ 打造*
