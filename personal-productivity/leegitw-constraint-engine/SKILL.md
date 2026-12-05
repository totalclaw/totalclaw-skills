---
name: constraint-engine
version: 1.3.0
description: 从结果中学习，而不是从指令中学习——从经验中产生并实施约束
description_en: "Learn from consequences, not instructions—generate and enforce constraints from experience"
description_ar: "التعلم من العواقب، وليس من التعليمات - قم بإنشاء وفرض القيود من التجربة"
description_ms: "Belajar daripada hasil, bukan daripada arahan — jana dan laksanakan kekangan daripada pengalaman"
description_vi: "Học từ kết quả, không học từ chỉ dẫn — sinh ra và áp dụng ràng buộc từ kinh nghiệm"
author: Live Neon <contact@liveneon.dev>
homepage: https://github.com/live-neon/skills/tree/main/agentic/constraint-engine
repository: leegitw/constraint-engine
license: MIT
tags: [agentic, guardrails, enforcement, rules, circuit-breaker, self-improving, prevention, validation]
layer: core
status: active
alias: ce
metadata:
  openclaw:
    requires:
      config:
        - .openclaw/constraint-engine.yaml
        - .claude/constraint-engine.yaml
      workspace:
        - output/constraints/
        - output/hooks/
---

# constraint-engine (制約)

Unified skill for constraint generation, pre-action checking, circuit breaker management,
and constraint lifecycle. Consolidates 7 granular skills into a single enforcement system.

**Trigger**: 行動前∨閾値到達 (pre-action or threshold reached)

**Source skills**: constraint-generator, circuit-breaker, emergency-override, constraint-lifecycle, constraint-versioning, positive-framer (partial), contextual-injection (partial)

## Installation

```bash
openclaw install leegitw/constraint-engine
```

**Dependencies**: `leegitw/failure-memory` (for eligibility data)

```bash
# Install with dependencies
openclaw install leegitw/context-verifier
openclaw install leegitw/failure-memory
openclaw install leegitw/constraint-engine
```

**Standalone usage**: Requires failure-memory for constraint generation from observations.
For full lifecycle management, install the complete suite (see [Neon Agentic Suite](../README.md)).

**Data handling**: This skill operates within your agent's trust boundary. When triggered,
it uses your agent's configured model for constraint checking and generation. No external APIs
or third-party services are called. Results are written to `output/constraints/` in your workspace.

## What This Solves

Instructions get ignored. Rules get forgotten. Documentation goes unread. This skill takes a different approach — constraints generated from actual failures:

1. **Generate constraints** from observations that meet the eligibility threshold (`R≥3 ∧ C≥2`)
2. **Enforce constraints** at runtime with a circuit breaker (CLOSED → OPEN → HALF-OPEN)
3. **Manage lifecycle** from proposal through adoption to retirement

**The insight**: A constraint born from "this actually broke" carries more weight than "this might break." Consequences teach better than instructions.

## Usage

```
/ce <sub-command> [arguments]
```

## Sub-Commands

| Command | CJK | Logic | Trigger |
|---------|-----|-------|---------|
| `/ce check` | 検査 | action→constraints[]→pass∨block | Next Steps (auto) |
| `/ce generate` | 生成 | eligible(obs)→constraint | Next Steps (auto) |
| `/ce status` | 状態 | active[], circuit∈{CLOSED,OPEN,HALF} | Explicit |
| `/ce override` | 上書 | constraint→bypass(temp), audit.log++ | Explicit |
| `/ce lifecycle` | 周期 | state∈{draft→active→retiring→retired} | Explicit |
| `/ce version` | 版本 | constraint→v++, history.preserve | Explicit |
| `/ce threshold` | 閾値 | user∨context→custom_threshold | Explicit |

## Arguments

### /ce check

| Argument | Required | Description |
|----------|----------|-------------|
| action | Yes | Action to check against constraints |
| --severity | No | Minimum severity to check: `critical`, `important`, `minor` (default: all) |

### /ce generate

| Argument | Required | Description |
|----------|----------|-------------|
| observation | Yes | Observation ID or pattern to generate constraint from |
| --force | No | Generate even if eligibility criteria not met |

### /ce status

| Argument | Required | Description |
|----------|----------|-------------|
| --circuit | No | Show circuit breaker status only |
| --active | No | Show active constraints only |

### /ce override

| Argument | Required | Description |
|----------|----------|-------------|
| constraint | Yes | Constraint ID to override |
| reason | Yes | Reason for override (logged for audit) |
| --duration | No | Override duration (default: "session") |

### /ce lifecycle

| Argument | Required | Description |
|----------|----------|-------------|
| constraint | Yes | Constraint ID |
| state | Yes | Target state: `draft`, `active`, `retiring`, `retired` |

### /ce version

| Argument | Required | Description |
|----------|----------|-------------|
| constraint | Yes | Constraint ID |
| --bump | No | Version bump type: `major`, `minor`, `patch` (default: minor) |

### /ce threshold

| Argument | Required | Description |
|----------|----------|-------------|
| --R | No | Custom recurrence threshold (default: 3) |
| --C | No | Custom confirmation threshold (default: 2) |
| --reset | No | Reset to default thresholds |

## Configuration

Configuration is loaded from (in order of precedence):
1. `.openclaw/constraint-engine.yaml` (OpenClaw standard)
2. `.claude/constraint-engine.yaml` (Claude Code compatibility)
3. Defaults (built-in)

```yaml
# .openclaw/constraint-engine.yaml
thresholds:
  R: 3                       # Recurrence threshold (default: 3)
  C: 2                       # Confirmation threshold (default: 2)
  false_positive_max: 0.2    # Max D/(C+D) ratio (default: 0.2)
circuit_breaker:
  critical_threshold: 3      # Violations to trip for CRITICAL
  important_threshold: 5     # Violations to trip for IMPORTANT
  minor_threshold: 10        # Violations to trip for MINOR
  window_days: 30            # Violation window (default: 30 days)
lifecycle:
  review_reminder_days: 80   # Days before 90-day review to remind
```

## Core Logic

### Eligibility Criteria

Observation becomes eligible for constraint when:

```
R≥3 ∧ C≥2 ∧ D/(C+D)<0.2 ∧ sources≥2
```

| Criterion | Meaning |
|-----------|---------|
| R≥3 | At least 3 recurrences |
| C≥2 | At least 2 human confirmations |
| D/(C+D)<0.2 | False positive rate under 20% |
| sources≥2 | Observed by at least 2 different sources |

### Positive Reframing

Constraints are automatically reframed positively:

| Negative | Positive |
|----------|----------|
| "Don't commit without tests" | "Always run tests before commit" |
| "Don't push to main directly" | "Always create PR for main changes" |
| "Don't deploy without review" | "Always get code review before deployment" |
| "Don't skip migrations" | "Always run database migrations before release" |

### Example: Code Review Constraint

```
[CHECK BLOCKED] deploy production
Constraint violated: CON-20260212-005
  "Always get code review approval before production deployment"
  Severity: CRITICAL

Action: Request review via /ro twin, then retry deployment.
```

### Example: Deployment Gate Constraint

```
[CHECK PASSED] deploy staging
Active constraints checked: 3
  ✓ CON-20260210-001: Tests pass
  ✓ CON-20260211-002: Staging smoke test
  ✓ CON-20260212-003: Database migration verified
All constraints satisfied. Proceeding to staging.
```

### Circuit Breaker States

| State | Meaning | Behavior |
|-------|---------|----------|
| CLOSED | Normal operation | Constraints enforced |
| OPEN | Circuit tripped | Block all related actions |
| HALF-OPEN | Testing recovery | Allow limited actions |

### Circuit Breaker Thresholds

| Severity | Threshold | Window |
|----------|-----------|--------|
| CRITICAL | 3 violations | 30 days |
| IMPORTANT | 5 violations | 30 days |
| MINOR | 10 violations | 30 days |

### Constraint Lifecycle

```
draft → active → retiring → retired
  │        │         │
  └────────┴─────────┴── 90-day review gates
```

## Output

### /ce check output (pass)

```
[CHECK PASSED] git commit -m "feature"
Active constraints checked: 5
All constraints satisfied.
```

### /ce check output (block)

```
[CHECK BLOCKED] git commit -m "feature"

Constraint violated: CON-20260210-001
  "Always run tests before commit"
  Severity: CRITICAL

Action: Run tests first, then retry commit.
Override: /ce override CON-20260210-001 "emergency hotfix"
```

### /ce status output

```
=== Constraint Engine Status ===

Circuit Breaker: CLOSED (healthy)

Active Constraints (5):
- CON-20260210-001: Always run tests before commit [CRITICAL]
- CON-20260212-003: Always lint before commit [IMPORTANT]
- ...

Draft Constraints (2):
- CON-20260215-001: Pending approval

Violations (30d): 2
```

### /ce generate output

```
[CONSTRAINT GENERATED]

From: OBS-20260210-003 (lint-before-commit)
ID: CON-20260215-001
Text: "Always run lint before commit"
Severity: IMPORTANT
Status: draft

Next: Review and approve with /ce lifecycle CON-20260215-001 active
```

## Integration

- **Layer**: Core
- **Depends on**: failure-memory (for eligibility data)
- **Used by**: governance (for constraint reviews), safety-checks (for enforcement)

## Failure Modes

| Condition | Behavior |
|-----------|----------|
| Invalid sub-command | List available sub-commands |
| Constraint not found | Error with suggestion to search |
| Ineligible observation | Show missing criteria, suggest /fm status |
| Circuit OPEN | Block action, show recovery guidance |
| Override without reason | Require reason for audit trail |

## Next Steps

After invoking this skill:

| Condition | Action |
|-----------|--------|
| Constraint generated | Add to `output/constraints/draft/`, notify user |
| Constraint activated | Move to `output/constraints/active/` |
| Action blocked | Log to `output/hooks/blocked.log`, explain why |
| Circuit OPEN | Surface to user with recovery guidance |
| Override used | Audit log entry, temporary bypass only |

## Workspace Files

This skill reads/writes:

```
output/
├── constraints/
│   ├── draft/           # Pending constraints
│   │   └── CON-YYYYMMDD-XXX.md
│   ├── active/          # Enforced constraints
│   │   └── CON-YYYYMMDD-XXX.md
│   ├── retired/         # Historical constraints
│   │   └── CON-YYYYMMDD-XXX.md
│   └── metadata.json    # VFM scoring data
└── hooks/
    └── blocked.log      # Actions blocked by constraints
```

## Security Considerations

**What this skill accesses:**
- Configuration files in `.openclaw/constraint-engine.yaml` and `.claude/constraint-engine.yaml`
- Observation data from failure-memory (via `.learnings/` directory)
- Its own output directories `output/constraints/` and `output/hooks/`

**What this skill does NOT access:**
- Files outside declared workspace paths
- System environment variables
- Network resources or external APIs

**What this skill does NOT do:**
- Send data to external services
- Execute arbitrary code
- Modify files outside its workspace

**Dependency note:**
This skill reads observation data from `failure-memory` skill's workspace (`.learnings/`).
Install `leegitw/failure-memory` for full constraint generation functionality.
Without failure-memory, constraint generation will have no observation data to process.

**Audit logging:**
Override actions are logged to `output/hooks/blocked.log` for audit purposes.
Logs are stored locally in the workspace only.

## Acceptance Criteria

- [ ] `/ce check` validates action against active constraints
- [ ] `/ce check` blocks when constraint violated, shows reason
- [ ] `/ce generate` creates constraint from eligible observation
- [ ] `/ce generate` applies positive reframing
- [ ] `/ce status` shows circuit breaker state and active constraints
- [ ] `/ce override` creates temporary bypass with audit log
- [ ] `/ce lifecycle` transitions constraint through states
- [ ] `/ce version` increments constraint version preserving history
- [ ] Circuit breaker trips at severity-appropriate thresholds
- [ ] Workspace files follow documented structure

---

*Consolidated from 7 skills as part of agentic skills consolidation (2026-02-15).*

---

## 中文说明

# constraint-engine (制約)

用于约束生成、行动前检查、断路器管理及约束生命周期的统一技能。将 7 个细粒度技能整合为单一的强制执行系统。

**触发**：行動前∨閾値到達（行动前或达到阈值）

**来源技能**：constraint-generator、circuit-breaker、emergency-override、constraint-lifecycle、constraint-versioning、positive-framer（部分）、contextual-injection（部分）

## 安装

```bash
openclaw install leegitw/constraint-engine
```

**依赖**：`leegitw/failure-memory`（用于资格数据）

```bash
# Install with dependencies
openclaw install leegitw/context-verifier
openclaw install leegitw/failure-memory
openclaw install leegitw/constraint-engine
```

**独立使用**：从观察结果生成约束需要 failure-memory。如需完整的生命周期管理，请安装完整套件（参见 [Neon Agentic Suite](../README.md)）。

**数据处理**：本技能在你的智能体信任边界内运行。触发时，它使用智能体配置的模型进行约束检查和生成。不调用任何外部 API 或第三方服务。结果写入你工作区中的 `output/constraints/`。

## 解决了什么问题

指令会被忽略。规则会被遗忘。文档无人阅读。本技能采取一种不同的方式——从实际失败中生成约束：

1. **生成约束**，来自满足资格阈值（`R≥3 ∧ C≥2`）的观察结果
2. **强制执行约束**，在运行时通过断路器（CLOSED → OPEN → HALF-OPEN）执行
3. **管理生命周期**，从提案到采纳再到退役

**洞见**：源于“这确实出了问题”的约束，比“这可能会出问题”更有分量。后果比指令更能教会人。

## 用法

```
/ce <sub-command> [arguments]
```

## 子命令

| 命令 | 中日韩文 | 逻辑 | 触发 |
|---------|-----|-------|---------|
| `/ce check` | 検査 | action→constraints[]→pass∨block | Next Steps (auto) |
| `/ce generate` | 生成 | eligible(obs)→constraint | Next Steps (auto) |
| `/ce status` | 状態 | active[], circuit∈{CLOSED,OPEN,HALF} | Explicit |
| `/ce override` | 上書 | constraint→bypass(temp), audit.log++ | Explicit |
| `/ce lifecycle` | 周期 | state∈{draft→active→retiring→retired} | Explicit |
| `/ce version` | 版本 | constraint→v++, history.preserve | Explicit |
| `/ce threshold` | 閾値 | user∨context→custom_threshold | Explicit |

## 参数

### /ce check

| 参数 | 必填 | 描述 |
|----------|----------|-------------|
| action | 是 | 要对照约束进行检查的行动 |
| --severity | 否 | 检查的最低严重级别：`critical`、`important`、`minor`（默认：全部） |

### /ce generate

| 参数 | 必填 | 描述 |
|----------|----------|-------------|
| observation | 是 | 用于生成约束的观察 ID 或模式 |
| --force | 否 | 即使不满足资格条件也生成 |

### /ce status

| 参数 | 必填 | 描述 |
|----------|----------|-------------|
| --circuit | 否 | 仅显示断路器状态 |
| --active | 否 | 仅显示活跃约束 |

### /ce override

| 参数 | 必填 | 描述 |
|----------|----------|-------------|
| constraint | 是 | 要覆盖的约束 ID |
| reason | 是 | 覆盖原因（记录以供审计） |
| --duration | 否 | 覆盖持续时间（默认："session"） |

### /ce lifecycle

| 参数 | 必填 | 描述 |
|----------|----------|-------------|
| constraint | 是 | 约束 ID |
| state | 是 | 目标状态：`draft`、`active`、`retiring`、`retired` |

### /ce version

| 参数 | 必填 | 描述 |
|----------|----------|-------------|
| constraint | 是 | 约束 ID |
| --bump | 否 | 版本递增类型：`major`、`minor`、`patch`（默认：minor） |

### /ce threshold

| 参数 | 必填 | 描述 |
|----------|----------|-------------|
| --R | 否 | 自定义复现阈值（默认：3） |
| --C | 否 | 自定义确认阈值（默认：2） |
| --reset | 否 | 重置为默认阈值 |

## 配置

配置按以下优先级顺序加载：
1. `.openclaw/constraint-engine.yaml`（OpenClaw 标准）
2. `.claude/constraint-engine.yaml`（Claude Code 兼容）
3. 默认值（内置）

```yaml
# .openclaw/constraint-engine.yaml
thresholds:
  R: 3                       # Recurrence threshold (default: 3)
  C: 2                       # Confirmation threshold (default: 2)
  false_positive_max: 0.2    # Max D/(C+D) ratio (default: 0.2)
circuit_breaker:
  critical_threshold: 3      # Violations to trip for CRITICAL
  important_threshold: 5     # Violations to trip for IMPORTANT
  minor_threshold: 10        # Violations to trip for MINOR
  window_days: 30            # Violation window (default: 30 days)
lifecycle:
  review_reminder_days: 80   # Days before 90-day review to remind
```

## 核心逻辑

### 资格条件

当满足以下条件时，观察结果具备生成约束的资格：

```
R≥3 ∧ C≥2 ∧ D/(C+D)<0.2 ∧ sources≥2
```

| 条件 | 含义 |
|-----------|---------|
| R≥3 | 至少 3 次复现 |
| C≥2 | 至少 2 次人工确认 |
| D/(C+D)<0.2 | 误报率低于 20% |
| sources≥2 | 由至少 2 个不同来源观察到 |

### 正面重构

约束会自动进行正面重构：

| 负面 | 正面 |
|----------|----------|
| "Don't commit without tests" | "Always run tests before commit" |
| "Don't push to main directly" | "Always create PR for main changes" |
| "Don't deploy without review" | "Always get code review before deployment" |
| "Don't skip migrations" | "Always run database migrations before release" |

### 示例：代码审查约束

```
[CHECK BLOCKED] deploy production
Constraint violated: CON-20260212-005
  "Always get code review approval before production deployment"
  Severity: CRITICAL

Action: Request review via /ro twin, then retry deployment.
```

### 示例：部署门禁约束

```
[CHECK PASSED] deploy staging
Active constraints checked: 3
  ✓ CON-20260210-001: Tests pass
  ✓ CON-20260211-002: Staging smoke test
  ✓ CON-20260212-003: Database migration verified
All constraints satisfied. Proceeding to staging.
```

### 断路器状态

| 状态 | 含义 | 行为 |
|-------|---------|----------|
| CLOSED | 正常运行 | 强制执行约束 |
| OPEN | 断路器跳闸 | 阻断所有相关行动 |
| HALF-OPEN | 测试恢复 | 允许有限的行动 |

### 断路器阈值

| 严重级别 | 阈值 | 窗口 |
|----------|-----------|--------|
| CRITICAL | 3 次违规 | 30 天 |
| IMPORTANT | 5 次违规 | 30 天 |
| MINOR | 10 次违规 | 30 天 |

### 约束生命周期

```
draft → active → retiring → retired
  │        │         │
  └────────┴─────────┴── 90-day review gates
```

## 输出

### /ce check 输出（通过）

```
[CHECK PASSED] git commit -m "feature"
Active constraints checked: 5
All constraints satisfied.
```

### /ce check 输出（阻断）

```
[CHECK BLOCKED] git commit -m "feature"

Constraint violated: CON-20260210-001
  "Always run tests before commit"
  Severity: CRITICAL

Action: Run tests first, then retry commit.
Override: /ce override CON-20260210-001 "emergency hotfix"
```

### /ce status 输出

```
=== Constraint Engine Status ===

Circuit Breaker: CLOSED (healthy)

Active Constraints (5):
- CON-20260210-001: Always run tests before commit [CRITICAL]
- CON-20260212-003: Always lint before commit [IMPORTANT]
- ...

Draft Constraints (2):
- CON-20260215-001: Pending approval

Violations (30d): 2
```

### /ce generate 输出

```
[CONSTRAINT GENERATED]

From: OBS-20260210-003 (lint-before-commit)
ID: CON-20260215-001
Text: "Always run lint before commit"
Severity: IMPORTANT
Status: draft

Next: Review and approve with /ce lifecycle CON-20260215-001 active
```

## 集成

- **层级**：Core
- **依赖于**：failure-memory（用于资格数据）
- **被使用于**：governance（用于约束审查）、safety-checks（用于强制执行）

## 失败模式

| 条件 | 行为 |
|-----------|----------|
| 无效的子命令 | 列出可用的子命令 |
| 未找到约束 | 报错并建议进行搜索 |
| 不合格的观察 | 显示缺失的条件，建议使用 /fm status |
| 断路器 OPEN | 阻断行动，显示恢复指引 |
| 覆盖时未给出原因 | 要求提供原因以供审计追踪 |

## 后续步骤

调用本技能后：

| 条件 | 行动 |
|-----------|--------|
| 已生成约束 | 添加到 `output/constraints/draft/`，通知用户 |
| 约束已激活 | 移动到 `output/constraints/active/` |
| 行动被阻断 | 记录到 `output/hooks/blocked.log`，解释原因 |
| 断路器 OPEN | 向用户呈现并提供恢复指引 |
| 使用了覆盖 | 写入审计日志条目，仅临时绕过 |

## 工作区文件

本技能读取/写入：

```
output/
├── constraints/
│   ├── draft/           # Pending constraints
│   │   └── CON-YYYYMMDD-XXX.md
│   ├── active/          # Enforced constraints
│   │   └── CON-YYYYMMDD-XXX.md
│   ├── retired/         # Historical constraints
│   │   └── CON-YYYYMMDD-XXX.md
│   └── metadata.json    # VFM scoring data
└── hooks/
    └── blocked.log      # Actions blocked by constraints
```

## 安全注意事项

**本技能访问的内容：**
- `.openclaw/constraint-engine.yaml` 和 `.claude/constraint-engine.yaml` 中的配置文件
- 来自 failure-memory 的观察数据（通过 `.learnings/` 目录）
- 自身的输出目录 `output/constraints/` 和 `output/hooks/`

**本技能不访问的内容：**
- 声明的工作区路径之外的文件
- 系统环境变量
- 网络资源或外部 API

**本技能不做的事情：**
- 向外部服务发送数据
- 执行任意代码
- 修改其工作区之外的文件

**依赖说明：**
本技能从 `failure-memory` 技能的工作区（`.learnings/`）读取观察数据。
安装 `leegitw/failure-memory` 以获得完整的约束生成功能。
没有 failure-memory，约束生成将没有可处理的观察数据。

**审计日志：**
覆盖操作会记录到 `output/hooks/blocked.log` 以供审计。
日志仅存储在本地工作区中。

## 验收标准

- [ ] `/ce check` 对照活跃约束验证行动
- [ ] `/ce check` 在约束被违反时阻断，并显示原因
- [ ] `/ce generate` 从合格观察创建约束
- [ ] `/ce generate` 应用正面重构
- [ ] `/ce status` 显示断路器状态和活跃约束
- [ ] `/ce override` 创建带审计日志的临时绕过
- [ ] `/ce lifecycle` 在各状态间转换约束
- [ ] `/ce version` 递增约束版本并保留历史
- [ ] 断路器在与严重级别相符的阈值处跳闸
- [ ] 工作区文件遵循文档化的结构

---

*作为智能体技能整合的一部分，从 7 个技能整合而来（2026-02-15）。*
