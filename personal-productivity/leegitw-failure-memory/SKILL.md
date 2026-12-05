---
name: failure-memory
version: 1.5.0
description: 停止犯同样的错误——将失败转变为防止再次发生的模式
description_en: "Stop making the same mistakes – turn failures into patterns that prevent them from happening again"
description_ar: "توقف عن ارتكاب نفس الأخطاء – حوّل الفشل إلى أنماط تمنع حدوثه مرة أخرى"
description_ms: "Hentikan kesilapan yang sama—ubah kegagalan menjadi corak untuk mengelakkannya berulang"
description_vi: "Ngừng mắc lại cùng lỗi — biến thất bại thành mẫu để ngăn tái diễn"
author: Live Neon <contact@liveneon.dev>
homepage: https://github.com/live-neon/skills/tree/main/agentic/failure-memory
repository: leegitw/failure-memory
license: MIT
tags: [agentic, memory, learning, self-improving, error-tracking, observability, patterns, adaptive, feedback]
layer: core
status: active
alias: fm
metadata:
  openclaw:
    requires:
      config:
        - .openclaw/failure-memory.yaml
        - .claude/failure-memory.yaml
      workspace:
        - .learnings/
        - .learnings/observations/
---

# failure-memory (記憶)

Unified skill for failure detection, observation recording, memory search, and pattern convergence.
Consolidates 10 granular skills into a single coherent memory system.

**Trigger**: 失敗発生 (failure occurred)

**Source skills**: failure-tracker, observation-recorder, memory-search, topic-tagger, failure-detector, evidence-tier, effectiveness-metrics, pattern-convergence-detector, positive-framer, contextual-injection

## Installation

```bash
openclaw install leegitw/failure-memory
```

**Dependencies**: `leegitw/context-verifier` (for file change detection)

```bash
# Install with dependencies
openclaw install leegitw/context-verifier
openclaw install leegitw/failure-memory
```

**Standalone usage**: This skill can function independently for basic failure tracking.
For full lifecycle management, install the complete suite (see [Neon Agentic Suite](../README.md)).

**Data handling**: This skill operates within your agent's trust boundary. When triggered,
it uses your agent's configured model for failure detection and pattern recording. No external APIs
or third-party services are called. Results are written to `.learnings/` in your workspace.

## What This Solves

AI systems often make the same mistakes repeatedly — deleting working code, missing edge cases, forgetting context. This skill turns failures into learning by:

1. **Detecting failures** when they happen (not after)
2. **Recording observations** with R/C/D counters (Recurrence/Confirmations/Disconfirmations)
3. **Finding patterns** within the workspace's `.learnings/` directory
4. **Promoting to constraints** when evidence threshold is met

**The insight**: Systems learn better from consequences than instructions. A failure that happened teaches more than a rule that might apply.

> **Scope note**: Pattern detection operates within the current workspace only. Observations
> are stored in `.learnings/` and searched locally. No cross-project data access occurs.

## Usage

```
/fm <sub-command> [arguments]
```

## Sub-Commands

| Command | CJK | Logic | Trigger |
|---------|-----|-------|---------|
| `/fm detect` | 検出 | fail∈{test,user,API}→record | Next Steps (auto) |
| `/fm record` | 記録 | pattern→obs, R++∨C++∨D++ | Next Steps (auto) |
| `/fm search` | 索引 | query(pattern∨tag∨slug)→obs[] | Explicit |
| `/fm classify` | 分類 | obs→tier∈{N=1:弱,N=2:中,N≥3:強} | Explicit |
| `/fm status` | 状態 | eligible:R≥3∧C≥2, recent:30d | Explicit |
| `/fm refactor` | 整理 | obs[]→merge∨split∨restructure | Explicit |
| `/fm converge` | 収束 | pattern[]→detect(similarity≥0.8) | Explicit |

## Arguments

### /fm detect

| Argument | Required | Description |
|----------|----------|-------------|
| type | Yes | Failure type: `test`, `user`, `api`, `error` |
| context | No | Additional context for the failure |

### /fm record

| Argument | Required | Description |
|----------|----------|-------------|
| pattern | Yes | Pattern description or observation ID |
| counter | No | Counter to increment: `R` (default), `C`, or `D` |

### /fm search

| Argument | Required | Description |
|----------|----------|-------------|
| query | Yes | Search pattern, tag, or slug |
| status | No | Filter by status: `pending`, `eligible`, `all` (default) |

### /fm classify

| Argument | Required | Description |
|----------|----------|-------------|
| observation | Yes | Observation ID or pattern |

### /fm status

| Argument | Required | Description |
|----------|----------|-------------|
| --eligible | No | Show only eligible observations (R≥3 ∧ C≥2) |
| --recent | No | Show only observations from last 30 days |

### /fm refactor

| Argument | Required | Description |
|----------|----------|-------------|
| observations | Yes | Comma-separated observation IDs |
| action | Yes | Action: `merge`, `split`, `restructure` |

### /fm converge

| Argument | Required | Description |
|----------|----------|-------------|
| --threshold | No | Similarity threshold (default: 0.8) |

## Detection Triggers

These patterns indicate when `/fm detect` should be invoked (user or orchestrator triggers):

| Pattern | Source | Action |
|---------|--------|--------|
| `test.exit_code != 0` | Tool output | `/fm detect test` |
| "Actually...", "No, that's wrong" | User message | `/fm record correction` |
| "I meant...", "Not X, Y" | User message | `/fm record correction` |
| API 4xx/5xx response | Tool output | `/fm detect api` |
| "error:", "failed", "Exception" | Tool output | `/fm detect error` |
| Deployment rollback | CI/CD output | `/fm detect deployment` |
| Database migration failed | Tool output | `/fm detect migration` |

### Example: API Failure Detection

```
[DETECTED] api failure
Pattern: payment-api-timeout
Context: Payment API returned 504 after 30s
Observation: OBS-20260215-002
R: 1 → 3
Status: Eligible for constraint (R≥3)
```

### Example: Deployment Failure Detection

```
[DETECTED] deployment failure
Pattern: staging-healthcheck-fail
Context: Staging deployment failed health check on /api/health
Observation: OBS-20260215-003
R: 1 → 2
Status: Monitoring (R<3)
```

## Core Logic

### R/C/D Counters

| Counter | Meaning | Updated By |
|---------|---------|------------|
| **R** (Recurrence) | Auto-detected occurrences | `/fm detect`, `/fm record` |
| **C** (Confirmations) | Human-verified true positives | Human via `/fm record C` |
| **D** (Disconfirmations) | Human-verified false positives | Human via `/fm record D` |

### Evidence Tiers

| Tier | Criteria | Meaning |
|------|----------|---------|
| 弱 (weak) | N=1 | Single occurrence, may be noise |
| 中 (emerging) | N=2 | Pattern emerging, monitor |
| 強 (strong) | N≥3 | Established pattern, actionable |

### Slug Taxonomy

Observations are tagged with slugs: `git-*`, `test-*`, `workflow-*`, `security-*`, `docs-*`, `quality-*`

### Metrics

- `prevention_rate`: Failures prevented / Total potential failures
- `false_positive_rate`: D / (C + D)

## Output

### /fm detect output

```
[DETECTED] test failure
Pattern: lint-before-commit
Observation: OBS-20260215-001
R: 1 → 2
Status: Monitoring (R<3)
```

### /fm status output

```
=== Failure Memory Status ===

Eligible for constraint (R≥3 ∧ C≥2):
- OBS-20260210-003: lint-before-commit (R=4, C=2, D=0)
- OBS-20260212-007: test-before-push (R=3, C=3, D=1)

Recent (last 30d): 12 observations
Pending review: 3 observations
```

## Configuration

Configuration is loaded from (in order of precedence):
1. `.openclaw/failure-memory.yaml` (OpenClaw standard)
2. `.claude/failure-memory.yaml` (Claude Code compatibility)
3. Defaults (built-in)

```yaml
# .openclaw/failure-memory.yaml
detection:
  auto_detect: true          # Enable automatic failure detection
  patterns:                   # Custom detection patterns
    - "FATAL:"
    - "CRITICAL:"
thresholds:
  eligibility_R: 3           # Recurrence threshold (default: 3)
  eligibility_C: 2           # Confirmation threshold (default: 2)
  false_positive_max: 0.2    # Max D/(C+D) ratio (default: 0.2)
```

## Integration

- **Layer**: Core
- **Depends on**: context-verifier (for file change detection)
- **Used by**: constraint-engine (for eligibility checks), governance (for state queries)

## Failure Modes

| Condition | Behavior |
|-----------|----------|
| Invalid sub-command | List available sub-commands |
| Missing observation ID | Error with usage example |
| No matches found | "No observations match query" |
| Duplicate detection | Increment R counter, don't create new observation |

## Next Steps

After invoking this skill:

| Condition | Action |
|-----------|--------|
| R incremented | Check eligibility: R≥3 ∧ C≥2 → notify user |
| R≥3 ∧ C≥2 | Suggest `/ce generate` for constraint |
| Pattern recurring | Link with `See Also`, bump priority |
| Always | Update `.learnings/ERRORS.md` or `.learnings/LEARNINGS.md` |

## Workspace Files

This skill reads/writes:

```
.learnings/
├── ERRORS.md        # [ERR-YYYYMMDD-XXX] command failures
├── LEARNINGS.md     # [LRN-YYYYMMDD-XXX] corrections, best practices
└── observations/    # Individual observation files
    └── OBS-YYYYMMDD-XXX.md
```

## Security Considerations

**What this skill accesses:**
- Configuration files in `.openclaw/failure-memory.yaml` and `.claude/failure-memory.yaml`
- Tool output and user messages in the current session (for failure detection)
- Its own workspace directory `.learnings/` (read/write)

**What this skill does NOT access:**
- Files outside declared workspace paths
- System environment variables
- Other projects or sessions (observations are workspace-local)
- Network resources or external APIs

**What this skill does NOT do:**
- Send data to external services
- Access "across sessions and projects" beyond the current workspace
- Execute arbitrary code or run external commands

**Data scope clarification:**
- "Failure detection" scans tool output and user messages within the current agent session
- Observations are stored in `.learnings/` within the current workspace only
- No cross-project or cross-session data access occurs
- Pattern matching is local to the configured workspace

**Detection trigger clarification:**
The "Detection Triggers" table describes patterns that indicate when this skill should be
invoked. The agent can auto-invoke `/fm detect` when these patterns are detected, or users
can invoke manually. This enables true agentic behavior — failures are captured automatically.

**Provenance note:**
This skill is developed by Live Neon (https://github.com/live-neon/skills) and published
to ClawHub under the `leegitw` account. Both refer to the same maintainer.

## Acceptance Criteria

- [ ] `/fm detect` creates or updates observation with R++
- [ ] `/fm record` supports R, C, D counter updates
- [ ] `/fm search` finds observations by pattern, tag, or slug
- [ ] `/fm classify` returns correct tier based on N count
- [ ] `/fm status` shows eligible observations
- [ ] `/fm refactor` merges/splits observations correctly
- [ ] `/fm converge` detects similar patterns (≥0.8 similarity)
- [ ] Detection triggers work for test failures, user corrections, API errors
- [ ] Workspace files follow self-improving-agent format

---

*Consolidated from 10 skills as part of agentic skills consolidation (2026-02-15).*

---

## 中文说明

# failure-memory (記憶)

用于失败检测、观察记录、记忆搜索和模式收敛的统一 skill。
将 10 个细粒度 skill 整合为一个连贯的记忆系统。

**触发器**：失敗発生 (failure occurred)

**来源 skill**：failure-tracker、observation-recorder、memory-search、topic-tagger、failure-detector、evidence-tier、effectiveness-metrics、pattern-convergence-detector、positive-framer、contextual-injection

## 安装

```bash
openclaw install leegitw/failure-memory
```

**依赖**：`leegitw/context-verifier`（用于文件变更检测）

```bash
# Install with dependencies
openclaw install leegitw/context-verifier
openclaw install leegitw/failure-memory
```

**独立使用**：此 skill 可独立运行以进行基本的失败跟踪。
若需完整的生命周期管理，请安装整个套件（参见 [Neon Agentic Suite](../README.md)）。

**数据处理**：此 skill 在你代理的信任边界内运行。被触发时，
它使用你代理配置的模型进行失败检测和模式记录。不会调用任何外部 API
或第三方服务。结果写入你工作区中的 `.learnings/`。

## 它解决了什么

AI 系统常常反复犯同样的错误——删除可用的代码、遗漏边界情况、忘记上下文。此 skill 通过以下方式将失败转化为学习：

1. **检测失败**——在失败发生时（而非事后）
2. **记录观察**——使用 R/C/D 计数器（复现/确认/反驳）
3. **发现模式**——在工作区的 `.learnings/` 目录内
4. **提升为约束**——当达到证据阈值时

**核心洞察**：系统从后果中学习比从指令中学习更好。一个已发生的失败比一条可能适用的规则教会得更多。

> **范围说明**：模式检测仅在当前工作区内运行。观察
> 存储在 `.learnings/` 中并在本地搜索。不发生跨项目数据访问。

## 使用方式

```
/fm <sub-command> [arguments]
```

## 子命令

| 命令 | CJK | 逻辑 | 触发器 |
|---------|-----|-------|---------|
| `/fm detect` | 検出 | fail∈{test,user,API}→record | Next Steps (auto) |
| `/fm record` | 記録 | pattern→obs, R++∨C++∨D++ | Next Steps (auto) |
| `/fm search` | 索引 | query(pattern∨tag∨slug)→obs[] | Explicit |
| `/fm classify` | 分類 | obs→tier∈{N=1:弱,N=2:中,N≥3:強} | Explicit |
| `/fm status` | 状態 | eligible:R≥3∧C≥2, recent:30d | Explicit |
| `/fm refactor` | 整理 | obs[]→merge∨split∨restructure | Explicit |
| `/fm converge` | 収束 | pattern[]→detect(similarity≥0.8) | Explicit |

## 参数

### /fm detect

| 参数 | 必需 | 描述 |
|----------|----------|-------------|
| type | 是 | 失败类型：`test`、`user`、`api`、`error` |
| context | 否 | 失败的额外上下文 |

### /fm record

| 参数 | 必需 | 描述 |
|----------|----------|-------------|
| pattern | 是 | 模式描述或观察 ID |
| counter | 否 | 要递增的计数器：`R`（默认）、`C` 或 `D` |

### /fm search

| 参数 | 必需 | 描述 |
|----------|----------|-------------|
| query | 是 | 搜索模式、标签或 slug |
| status | 否 | 按状态筛选：`pending`、`eligible`、`all`（默认） |

### /fm classify

| 参数 | 必需 | 描述 |
|----------|----------|-------------|
| observation | 是 | 观察 ID 或模式 |

### /fm status

| 参数 | 必需 | 描述 |
|----------|----------|-------------|
| --eligible | 否 | 仅显示符合条件的观察（R≥3 ∧ C≥2） |
| --recent | 否 | 仅显示过去 30 天的观察 |

### /fm refactor

| 参数 | 必需 | 描述 |
|----------|----------|-------------|
| observations | 是 | 逗号分隔的观察 ID |
| action | 是 | 操作：`merge`、`split`、`restructure` |

### /fm converge

| 参数 | 必需 | 描述 |
|----------|----------|-------------|
| --threshold | 否 | 相似度阈值（默认：0.8） |

## 检测触发器

这些模式指示何时应调用 `/fm detect`（由用户或编排器触发）：

| 模式 | 来源 | 操作 |
|---------|--------|--------|
| `test.exit_code != 0` | 工具输出 | `/fm detect test` |
| "Actually...", "No, that's wrong" | 用户消息 | `/fm record correction` |
| "I meant...", "Not X, Y" | 用户消息 | `/fm record correction` |
| API 4xx/5xx 响应 | 工具输出 | `/fm detect api` |
| "error:", "failed", "Exception" | 工具输出 | `/fm detect error` |
| 部署回滚 | CI/CD 输出 | `/fm detect deployment` |
| 数据库迁移失败 | 工具输出 | `/fm detect migration` |

### 示例：API 失败检测

```
[DETECTED] api failure
Pattern: payment-api-timeout
Context: Payment API returned 504 after 30s
Observation: OBS-20260215-002
R: 1 → 3
Status: Eligible for constraint (R≥3)
```

### 示例：部署失败检测

```
[DETECTED] deployment failure
Pattern: staging-healthcheck-fail
Context: Staging deployment failed health check on /api/health
Observation: OBS-20260215-003
R: 1 → 2
Status: Monitoring (R<3)
```

## 核心逻辑

### R/C/D 计数器

| 计数器 | 含义 | 由谁更新 |
|---------|---------|------------|
| **R** (Recurrence，复现) | 自动检测到的发生次数 | `/fm detect`、`/fm record` |
| **C** (Confirmations，确认) | 人工验证的真阳性 | 人工通过 `/fm record C` |
| **D** (Disconfirmations，反驳) | 人工验证的假阳性 | 人工通过 `/fm record D` |

### 证据层级

| 层级 | 标准 | 含义 |
|------|----------|---------|
| 弱 (weak) | N=1 | 单次发生，可能是噪声 |
| 中 (emerging) | N=2 | 模式正在出现，监控 |
| 強 (strong) | N≥3 | 已确立的模式，可采取行动 |

### Slug 分类法

观察用 slug 标记：`git-*`、`test-*`、`workflow-*`、`security-*`、`docs-*`、`quality-*`

### 指标

- `prevention_rate`：已防止的失败 / 潜在失败总数
- `false_positive_rate`：D / (C + D)

## 输出

### /fm detect 输出

```
[DETECTED] test failure
Pattern: lint-before-commit
Observation: OBS-20260215-001
R: 1 → 2
Status: Monitoring (R<3)
```

### /fm status 输出

```
=== Failure Memory Status ===

Eligible for constraint (R≥3 ∧ C≥2):
- OBS-20260210-003: lint-before-commit (R=4, C=2, D=0)
- OBS-20260212-007: test-before-push (R=3, C=3, D=1)

Recent (last 30d): 12 observations
Pending review: 3 observations
```

## 配置

配置按以下优先级顺序加载：
1. `.openclaw/failure-memory.yaml`（OpenClaw 标准）
2. `.claude/failure-memory.yaml`（Claude Code 兼容性）
3. 默认值（内置）

```yaml
# .openclaw/failure-memory.yaml
detection:
  auto_detect: true          # Enable automatic failure detection
  patterns:                   # Custom detection patterns
    - "FATAL:"
    - "CRITICAL:"
thresholds:
  eligibility_R: 3           # Recurrence threshold (default: 3)
  eligibility_C: 2           # Confirmation threshold (default: 2)
  false_positive_max: 0.2    # Max D/(C+D) ratio (default: 0.2)
```

## 集成

- **层级**：Core
- **依赖于**：context-verifier（用于文件变更检测）
- **被以下使用**：constraint-engine（用于符合条件检查）、governance（用于状态查询）

## 失败模式

| 条件 | 行为 |
|-----------|----------|
| 无效的子命令 | 列出可用的子命令 |
| 缺少观察 ID | 报错并附使用示例 |
| 未找到匹配项 | "No observations match query" |
| 重复检测 | 递增 R 计数器，不创建新观察 |

## 后续步骤

调用此 skill 后：

| 条件 | 操作 |
|-----------|--------|
| R 已递增 | 检查符合条件性：R≥3 ∧ C≥2 → 通知用户 |
| R≥3 ∧ C≥2 | 建议 `/ce generate` 以生成约束 |
| 模式反复出现 | 用 `See Also` 链接，提升优先级 |
| 始终 | 更新 `.learnings/ERRORS.md` 或 `.learnings/LEARNINGS.md` |

## 工作区文件

此 skill 读取/写入：

```
.learnings/
├── ERRORS.md        # [ERR-YYYYMMDD-XXX] command failures
├── LEARNINGS.md     # [LRN-YYYYMMDD-XXX] corrections, best practices
└── observations/    # Individual observation files
    └── OBS-YYYYMMDD-XXX.md
```

## 安全考量

**此 skill 访问什么：**
- `.openclaw/failure-memory.yaml` 和 `.claude/failure-memory.yaml` 中的配置文件
- 当前会话中的工具输出和用户消息（用于失败检测）
- 它自己的工作区目录 `.learnings/`（读/写）

**此 skill 不访问什么：**
- 声明的工作区路径之外的文件
- 系统环境变量
- 其他项目或会话（观察是工作区本地的）
- 网络资源或外部 API

**此 skill 不做什么：**
- 向外部服务发送数据
- 在当前工作区之外"跨会话和项目"访问
- 执行任意代码或运行外部命令

**数据范围澄清：**
- "失败检测"扫描当前代理会话内的工具输出和用户消息
- 观察仅存储在当前工作区内的 `.learnings/` 中
- 不发生跨项目或跨会话的数据访问
- 模式匹配局限于配置的工作区

**检测触发器澄清：**
"检测触发器"表格描述了指示何时应调用此 skill 的模式。检测到这些模式时，代理可以自动调用 `/fm detect`，或用户
可以手动调用。这实现了真正的代理式行为——失败被自动捕获。

**来源说明：**
此 skill 由 Live Neon (https://github.com/live-neon/skills) 开发并发布
到 ClawHub 的 `leegitw` 账户下。两者指向同一维护者。

## 验收标准

- [ ] `/fm detect` 创建或更新带 R++ 的观察
- [ ] `/fm record` 支持 R、C、D 计数器更新
- [ ] `/fm search` 按模式、标签或 slug 查找观察
- [ ] `/fm classify` 根据 N 计数返回正确的层级
- [ ] `/fm status` 显示符合条件的观察
- [ ] `/fm refactor` 正确地合并/拆分观察
- [ ] `/fm converge` 检测相似模式（≥0.8 相似度）
- [ ] 检测触发器对测试失败、用户更正、API 错误有效
- [ ] 工作区文件遵循 self-improving-agent 格式

---

*作为代理式 skill 整合的一部分，由 10 个 skill 整合而成 (2026-02-15)。*
