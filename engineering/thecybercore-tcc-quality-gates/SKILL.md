---
name: "thecybercore-tcc-quality-gates"
description: "This skill defines and applies 6 universal quality gateways for typical application projects that include…"
description_zh: "此技能为包含……的典型应用项目定义并应用 6 项通用质量网关。"
description_ar: "تحدد هذه المهارة وتطبّق 6 بوابات جودة عالمية لمشاريع التطبيقات النموذجية التي تشمل…"
description_ms: "Kemahiran ini mentakrifkan dan menggunakan 6 gerbang kualiti universal untuk projek aplikasi biasa yang merangkumi…"
description_vi: "Skill này định nghĩa và áp dụng 6 cổng chất lượng phổ quát cho các dự án ứng dụng điển hình bao gồm…"
---

# openClaw Skill: Quality Gateways (Generic Web + API Applications)

## Purpose
This skill defines and applies **6 universal quality gateways** for typical application projects that include:
- Backend API services (any stack)
- Web frontends (any stack)
- CI/CD pipelines (any provider)

The gateways are written in **LLM-friendly operational language**: how to **check**, **calculate**, **evaluate**, and **document** results consistently.

This skill is **language-agnostic** and can be used on any repository. It relies on a central configuration file:
- `.defs/quality-gateway-definition.json` (MUST be stored in the repository, not the workspace)

## Non-Negotiable Storage Rules (openClaw)
- The gateway definition file MUST be placed in: `REPO_ROOT/.defs/quality-gateway-definition.json`
- Temporary files MUST go to: `REPO_ROOT/.tmp/quality-gates/` (do not create or delete other workspace directories)
- Reports MUST be written to repository paths defined in the JSON config (default suggested below)

## Inputs
- Repository root path (REPO_ROOT)
- Optional CI artifacts path (if provided by the runtime)
- Optional commit range (for PR-focused evaluation)
- Optional environment notes (target load, environments, risk level)

## Outputs
1. A human-readable report (Markdown)
2. A machine-readable report (JSON) containing raw metrics + per-check scores
3. Evidence references (paths, snippets, CI links if available)

Recommended default output paths (override via JSON config):
- `docs/quality/quality-gate-report.md`
- `docs/quality/quality-gate-report.json`
- Evidence directory: `docs/quality/evidence/`

---

# The 6 Quality Gateways

Each gateway produces:
- **Score**: 0–100
- **Status**: PASS / WARN / FAIL
- **Blocking behavior**: some gateways are “blocking” (FAIL blocks release)

All gateway thresholds and weights come from:
- `.defs/quality-gateway-definition.json`

---

## Gateway 1 — Build & Dependency Health
### Goal
Ensure the system can be built and packaged reliably, and dependencies are manageable and safe to ship.

### What to Check (typical checks)
- CI pipeline status (green on default branch / PR)
- Reproducible build or deterministic packaging indicators
- Dependency freshness (stale/outdated dependencies)
- License policy compliance (allowlist/denylist)
- SBOM presence (if required)

### How to Measure / Calculate
- Boolean checks: PASS=100, FAIL=0
- Ratio checks (e.g., “outdated deps %”): scale 0–100 using thresholds
- Policy checks: hard FAIL if a forbidden license is detected (if enabled)

### Evidence to Collect
- CI job summary (or local build logs)
- Dependency list report output (tool-specific, but keep the report file)
- SBOM artifact path (if present)
- License scan output (if used)

### How to Document
In the report, include:
- Build command/pipeline name
- Artifact identifiers / versions
- Summary of dependency deltas and policy results

---

## Gateway 2 — Automated Testing & Coverage
### Goal
Prove correctness through automated tests and prevent regression.

### What to Check
- Unit tests pass
- Integration/API tests pass (or contract tests)
- E2E/smoke tests pass (for web apps)
- Code coverage meets thresholds (overall + critical components)
- Flaky test rate is controlled (if CI provides retries/flakes)

### How to Measure / Calculate
- Test pass: boolean
- Coverage: numeric percentage
  - Score mapping example:
    - >= target: 100
    - between warn and target: linear 70–99
    - below warn: linear 0–69
- Optional “critical path coverage” gets extra weight

### Evidence to Collect
- Test run outputs (JUnit/TRX/etc.)
- Coverage summary files
- List of failed tests (if any) + links

### How to Document
- Test suites executed
- Coverage numbers (overall + key areas)
- Notes on skipped tests (if allowed) and rationale

---

## Gateway 3 — Security & Supply-Chain
### Goal
Prevent known vulnerabilities, secrets leakage, insecure configs, and supply-chain risks.

### What to Check
- Dependency vulnerabilities (Critical/High/Medium counts)
- Secret scanning results (must be zero leaked secrets)
- Basic secure configuration checks (CSP, TLS, auth boundaries) where applicable
- SAST findings severity counts (if tooling exists)
- Container image scan (if containers exist)

### How to Measure / Calculate
- Vulnerability gating (typical):
  - Critical = 0 required (FAIL otherwise)
  - High = 0 required (or <= allowedHigh)
  - Medium allowed up to a budget (WARN if above warn)
- Secrets: any secret finding => FAIL (blocking)
- Score: start at 100 and subtract penalties by severity and count (config-driven)

### Evidence to Collect
- Vulnerability scan report files
- Secret scan output (including file paths and fingerprint IDs, not actual secrets)
- SAST report snippet/summary

### How to Document
- Severity counts and whether exceptions exist
- Any exception MUST include: reason, owner, expiry date (if your org uses waivers)

---

## Gateway 4 — Performance & Efficiency (API + Web)
### Goal
Ensure the system meets baseline performance and user experience targets.

### What to Check
API (typical):
- p95 latency under target
- Error rate under target
- Throughput meets expected load (if known)

Web (typical):
- Core Web Vitals (LCP, CLS, INP) on a reference device/profile
- Bundle size / asset weight thresholds (optional)

### How to Measure / Calculate
- Latency score:
  - p95 <= target: 100
  - between target and warn: linear 70–99
  - > warn: 0–69 (linear), with hard FAIL if beyond “max”
- Error rate:
  - <= target: 100
  - <= warn: 70–99
  - > warn: 0–69, FAIL if beyond max
- Web vitals:
  - Each metric scored independently; weighted into a single web score

### Evidence to Collect
- Load test or benchmark outputs (k6/JMeter/etc.)
- APM snapshots (if available)
- Lighthouse or Web Vitals report exports

### How to Document
- Test conditions: environment, dataset size, concurrency, device profile
- Key p95 / error rate / vitals values
- Notable regressions vs baseline

---

## Gateway 5 — Maintainability & Code Health
### Goal
Keep the codebase understandable, changeable, and reviewable over time.

### What to Check
- Static analysis quality (lint errors, rule violations)
- Complexity thresholds (cyclomatic complexity, large functions/classes)
- Duplication rate
- “Change risk” signals (hotspots: frequent churn + complexity)
- Documentation coverage for public APIs (e.g., endpoint docs, component docs)

### How to Measure / Calculate
- Issue density: findings per KLOC (or per file for smaller repos)
- Complexity score: percentage of units exceeding complexity threshold
- Duplication: % duplicated lines
- Score: weighted average of normalized sub-scores (config-driven)

### Evidence to Collect
- Static analysis summaries
- Complexity and duplication reports (any tool is fine; store outputs)
- List of top hotspots and why (files + metrics)

### How to Document
- Top 10 problems by impact
- Concrete refactoring suggestions only if asked; otherwise just findings

---

## Gateway 6 — Release Readiness & Operability (Observability + Runbooks)
### Goal
Make sure the system can be operated safely in production.

### What to Check
- Health endpoints exist and are meaningful
- Logging is structured and includes correlation IDs
- Metrics and dashboards exist for key signals (latency, error rate, saturation)
- Alerts configured for SLO breaches / error budget burn (if applicable)
- Runbooks for major failure modes exist (deploy rollback, incident triage)
- Versioning and changelog/release notes exist

### How to Measure / Calculate
Mostly “presence + completeness” scoring:
- Each required artifact is a boolean check
- Optional maturity rubric: 0 (missing), 50 (partial), 100 (complete)
- Blocking if “minimum operability” is not met (config-driven)

### Evidence to Collect
- Paths to runbooks, dashboards-as-code, alert configs
- Sample log/metric/tracing docs
- On-call/ops notes (if present)

### How to Document
- List missing operational artifacts
- Minimum go-live checklist status

---

# Standard Evaluation Algorithm (LLM-Executable)

## Step 1: Load configuration
- Read `REPO_ROOT/.defs/quality-gateway-definition.json`
- Validate it against the schema description (see below)
- If fields are missing, use documented defaults from the JSON

## Step 2: Collect metrics per check
For each gate:
- For each check:
  - Identify data source:
    - Prefer CI artifacts if provided
    - Otherwise use repository files and local commands (if allowed by runtime)
  - Produce a metric value (number/boolean/string) and evidence references

## Step 3: Score each check (0–100)
Use the scoring method defined per check:
- `boolean`: pass => 100, fail => 0
- `threshold_range`: linear scoring between warn and target
- `penalty_by_count`: start at 100 and subtract per issue
- `rubric`: map {missing/partial/complete} to {0/50/100}

## Step 4: Score each gateway
- Compute weighted average of its checks
- Determine gateway status using configured thresholds:
  - Score >= passScore => PASS
  - Score >= warnScore => WARN
  - else => FAIL
- If gateway is marked `blockingOnFail=true`, any FAIL blocks release

## Step 5: Produce reports
Write:
1) Markdown report (human)
2) JSON report (machine)
Include:
- per-gateway score/status
- per-check metrics + evidence paths
- overall score and overall status
- explicit “BLOCKERS” list if any

---

# Report Template (Markdown)
Use this outline in `docs/quality/quality-gate-report.md` unless JSON overrides paths:

## Summary
- Overall Score:
- Overall Status:
- Blocking Failures:
- Date/Commit:

## Gateway Results
| Gateway | Score | Status | Key Metrics | Evidence |
|---|---:|---|---|---|

## Details (per Gateway)
### <Gateway Name>
- Score/Status
- Checks:
  - <Check>: metric=..., score=..., evidence=...
- Notes / Exceptions

---

# quality-gateway-definition.json — JSON Schema Description

The configuration file is a normal JSON document with:

## Root
- `schemaVersion` (string) — version of this config layout
- `projectProfile` (object) — context used for defaults
- `scoring` (object) — global pass/warn thresholds and aggregation rules
- `reporting` (object) — output paths and evidence folder
- `gates` (array) — list of gateway definitions (exactly 6 for this skill)

## projectProfile (object)
- `applicationType` (string) — e.g. `"web_api_and_web"`
- `riskLevel` (string) — `"low"|"medium"|"high"`
- `releaseCadence` (string) — e.g. `"daily"|"weekly"|"monthly"`
- `expectedLoad` (object, optional)
  - `apiRps` (number)
  - `concurrency` (number)

## scoring (object)
- `passScore` (number 0–100)
- `warnScore` (number 0–100)
- `overallAggregation` (string) — `"weighted_average"`
- `blockIfAnyBlockingGateFails` (boolean)

## reporting (object)
- `markdownReportPath` (string, repo-relative)
- `jsonReportPath` (string, repo-relative)
- `evidenceDir` (string, repo-relative)
- `tempDir` (string, repo-relative; MUST be inside `.tmp/quality-gates/`)

## gates (array of objects)
Each gate:
- `id` (string) — stable identifier
- `name` (string)
- `description` (string)
- `weight` (number) — relative importance in overall score
- `blockingOnFail` (boolean)
- `checks` (array)

## checks (array of objects)
Each check:
- `id` (string)
- `name` (string)
- `description` (string)
- `weight` (number)
- `metricType` (string) — `"boolean"|"percentage"|"count"|"duration_ms"|"rubric"`
- `scoringMethod` (string) — `"boolean"|"threshold_range"|"penalty_by_count"|"rubric"`
- `thresholds` (object) — depends on scoringMethod:
  - for `threshold_range`:
    - `target` (number)
    - `warn` (number)
    - `max` (number, optional hard-fail)
    - `direction` (string) — `"higher_is_better"|"lower_is_better"`
  - for `penalty_by_count`:
    - `allowed` (number)
    - `warnAbove` (number)
    - `failAbove` (number)
    - `penaltyPerUnit` (number)
- `evidenceHints` (array of strings) — where to find evidence in a generic repo/CI
- `notes` (string, optional)

---

# Operational Notes
- If a metric cannot be measured, do NOT invent numbers.
  - Mark the check as `"unknown"` in the JSON report and score it using the config’s fallback rule (recommended: treat unknown as WARN with score 70 unless the check is security/secrets, where unknown should be FAIL).
- Always include evidence references (paths or CI artifact names).
- Keep all temp work inside `.tmp/quality-gates/`.

# JSON references
- `templ/quality-gateway-definition-template.json` (template settings file. Can be copied to `REPO_ROOT/.defs/quality-gateway-definition.json` if missing)

---

## 中文说明

# openClaw Skill: Quality Gateways (Generic Web + API Applications)

## 目的
本技能为典型的应用项目定义并应用**6 个通用质量门**，这些项目包括：
- 后端 API 服务（任意技术栈）
- Web 前端（任意技术栈）
- CI/CD 流水线（任意提供商）

这些质量门以**对 LLM 友好的操作性语言**编写：如何一致地**检查**、**计算**、**评估**并**记录**结果。

本技能**与语言无关**，可用于任何代码仓库。它依赖一个中央配置文件：
- `.defs/quality-gateway-definition.json`（必须存储在代码仓库中，而非工作区中）

## 不可协商的存储规则（openClaw）
- 质量门定义文件必须放置在：`REPO_ROOT/.defs/quality-gateway-definition.json`
- 临时文件必须放到：`REPO_ROOT/.tmp/quality-gates/`（不要创建或删除其他工作区目录）
- 报告必须写入 JSON 配置中定义的仓库路径（下文给出建议的默认值）

## 输入
- 仓库根路径（REPO_ROOT）
- 可选的 CI 产物路径（如运行时提供）
- 可选的提交范围（用于聚焦于 PR 的评估）
- 可选的环境说明（目标负载、环境、风险等级）

## 输出
1. 人类可读的报告（Markdown）
2. 机器可读的报告（JSON），包含原始指标 + 各项检查的得分
3. 证据引用（路径、片段、CI 链接（如有））

建议的默认输出路径（可通过 JSON 配置覆盖）：
- `docs/quality/quality-gate-report.md`
- `docs/quality/quality-gate-report.json`
- 证据目录：`docs/quality/evidence/`

---

# 6 个质量门

每个质量门产出：
- **得分（Score）**：0–100
- **状态（Status）**：PASS / WARN / FAIL
- **阻塞行为**：某些质量门是“阻塞性的”（FAIL 会阻止发布）

所有质量门的阈值和权重都来自：
- `.defs/quality-gateway-definition.json`

---

## 质量门 1 —— 构建与依赖健康度
### 目标
确保系统能够可靠地构建和打包，且依赖项可管理、可安全交付。

### 需要检查的内容（典型检查）
- CI 流水线状态（默认分支 / PR 上为绿色）
- 可复现的构建或确定性打包指标
- 依赖新鲜度（陈旧/过时的依赖）
- 许可证策略合规性（白名单/黑名单）
- SBOM 是否存在（如有要求）

### 如何度量 / 计算
- 布尔检查：PASS=100，FAIL=0
- 比率检查（例如“过时依赖百分比”）：使用阈值缩放到 0–100
- 策略检查：如检测到禁用许可证则硬性 FAIL（若已启用）

### 需要收集的证据
- CI 任务摘要（或本地构建日志）
- 依赖清单报告输出（视工具而定，但保留报告文件）
- SBOM 产物路径（如有）
- 许可证扫描输出（如使用）

### 如何记录
在报告中包含：
- 构建命令/流水线名称
- 产物标识符 / 版本
- 依赖变更摘要和策略结果

---

## 质量门 2 —— 自动化测试与覆盖率
### 目标
通过自动化测试证明正确性并防止回归。

### 需要检查的内容
- 单元测试通过
- 集成/API 测试通过（或契约测试）
- E2E/冒烟测试通过（针对 Web 应用）
- 代码覆盖率达到阈值（整体 + 关键组件）
- 不稳定测试率受控（若 CI 提供重试/flake 信息）

### 如何度量 / 计算
- 测试通过：布尔值
- 覆盖率：数值百分比
  - 得分映射示例：
    - >= 目标值：100
    - 介于 warn 与目标值之间：线性 70–99
    - 低于 warn：线性 0–69
- 可选的“关键路径覆盖率”获得额外权重

### 需要收集的证据
- 测试运行输出（JUnit/TRX/等）
- 覆盖率摘要文件
- 失败测试列表（如有）+ 链接

### 如何记录
- 已执行的测试套件
- 覆盖率数值（整体 + 关键区域）
- 关于被跳过测试的说明（如允许）及理由

---

## 质量门 3 —— 安全与供应链
### 目标
防止已知漏洞、密钥泄露、不安全配置以及供应链风险。

### 需要检查的内容
- 依赖漏洞（Critical/High/Medium 数量）
- 密钥扫描结果（泄露密钥必须为零）
- 适用时的基本安全配置检查（CSP、TLS、认证边界）
- SAST 发现的严重性数量（如有工具）
- 容器镜像扫描（如存在容器）

### 如何度量 / 计算
- 漏洞门控（典型）：
  - Critical = 0（否则 FAIL）
  - High = 0（或 <= allowedHigh）
  - Medium 允许至预算上限（超过 warn 则 WARN）
- 密钥：任何密钥发现 => FAIL（阻塞性）
- 得分：从 100 开始，按严重性和数量扣分（由配置驱动）

### 需要收集的证据
- 漏洞扫描报告文件
- 密钥扫描输出（包含文件路径和指纹 ID，而非实际密钥）
- SAST 报告片段/摘要

### 如何记录
- 严重性数量以及是否存在例外
- 任何例外都必须包含：原因、负责人、到期日期（如果你的组织使用豁免机制）

---

## 质量门 4 —— 性能与效率（API + Web）
### 目标
确保系统满足基线性能和用户体验目标。

### 需要检查的内容
API（典型）：
- p95 延迟低于目标值
- 错误率低于目标值
- 吞吐量满足预期负载（如已知）

Web（典型）：
- 在参考设备/配置上的核心 Web 指标（LCP、CLS、INP）
- 打包体积 / 资源大小阈值（可选）

### 如何度量 / 计算
- 延迟得分：
  - p95 <= 目标值：100
  - 介于目标值与 warn 之间：线性 70–99
  - > warn：0–69（线性），超过 “max” 则硬性 FAIL
- 错误率：
  - <= 目标值：100
  - <= warn：70–99
  - > warn：0–69，超过 max 则 FAIL
- Web 指标：
  - 每个指标独立评分；加权合成为单一 web 得分

### 需要收集的证据
- 负载测试或基准测试输出（k6/JMeter/等）
- APM 快照（如有）
- Lighthouse 或 Web Vitals 报告导出

### 如何记录
- 测试条件：环境、数据集规模、并发量、设备配置
- 关键的 p95 / 错误率 / 指标值
- 相对基线的显著回归

---

## 质量门 5 —— 可维护性与代码健康度
### 目标
让代码库长期保持可理解、可变更、可审查。

### 需要检查的内容
- 静态分析质量（lint 错误、规则违规）
- 复杂度阈值（圈复杂度、过大的函数/类）
- 重复率
- “变更风险”信号（热点：频繁变动 + 复杂度高）
- 公共 API 的文档覆盖率（例如端点文档、组件文档）

### 如何度量 / 计算
- 问题密度：每 KLOC 的发现数（或较小仓库按每文件计）
- 复杂度得分：超过复杂度阈值的单元百分比
- 重复：重复行百分比
- 得分：归一化子得分的加权平均（由配置驱动）

### 需要收集的证据
- 静态分析摘要
- 复杂度和重复率报告（任何工具均可；保存输出）
- 主要热点列表及原因（文件 + 指标）

### 如何记录
- 按影响排序的前 10 个问题
- 仅在被要求时给出具体的重构建议；否则仅列出发现

---

## 质量门 6 —— 发布就绪度与可运维性（可观测性 + 运行手册）
### 目标
确保系统能够在生产环境中安全运行。

### 需要检查的内容
- 存在且有意义的健康检查端点
- 日志为结构化且包含关联 ID（correlation IDs）
- 针对关键信号（延迟、错误率、饱和度）存在指标和仪表盘
- 针对 SLO 违规 / 错误预算消耗配置了告警（如适用）
- 针对主要故障模式存在运行手册（部署回滚、事故分诊）
- 存在版本管理和变更日志/发布说明

### 如何度量 / 计算
大多采用“存在性 + 完整性”评分：
- 每个必需产物为一项布尔检查
- 可选的成熟度评分标准：0（缺失）、50（部分）、100（完整）
- 若未达到“最低可运维性”则阻塞（由配置驱动）

### 需要收集的证据
- 运行手册、仪表盘即代码、告警配置的路径
- 日志/指标/追踪文档示例
- 值班/运维记录（如有）

### 如何记录
- 列出缺失的运维产物
- 最低上线清单状态

---

# 标准评估算法（LLM 可执行）

## 第 1 步：加载配置
- 读取 `REPO_ROOT/.defs/quality-gateway-definition.json`
- 根据 schema 描述对其进行校验（见下文）
- 如果字段缺失，使用 JSON 中记录的默认值

## 第 2 步：按检查收集指标
对每个质量门：
- 对每项检查：
  - 确定数据来源：
    - 如提供则优先使用 CI 产物
    - 否则使用仓库文件和本地命令（如运行时允许）
  - 产出指标值（数字/布尔/字符串）和证据引用

## 第 3 步：为每项检查评分（0–100）
使用每项检查定义的评分方法：
- `boolean`：pass => 100，fail => 0
- `threshold_range`：在 warn 和 target 之间线性评分
- `penalty_by_count`：从 100 开始，按每个问题扣分
- `rubric`：将 {missing/partial/complete} 映射为 {0/50/100}

## 第 4 步：为每个质量门评分
- 计算其各项检查的加权平均
- 使用配置的阈值确定质量门状态：
  - Score >= passScore => PASS
  - Score >= warnScore => WARN
  - 否则 => FAIL
- 如果质量门标记为 `blockingOnFail=true`，则任何 FAIL 都会阻止发布

## 第 5 步：生成报告
写入：
1) Markdown 报告（人类）
2) JSON 报告（机器）
包含：
- 各质量门的得分/状态
- 各项检查的指标 + 证据路径
- 总体得分和总体状态
- 如有则明确列出 “BLOCKERS” 清单

---

# 报告模板（Markdown）
除非 JSON 覆盖路径，否则在 `docs/quality/quality-gate-report.md` 中使用以下大纲：

## Summary
- Overall Score:
- Overall Status:
- Blocking Failures:
- Date/Commit:

## Gateway Results
| Gateway | Score | Status | Key Metrics | Evidence |
|---|---:|---|---|---|

## Details (per Gateway)
### <Gateway Name>
- Score/Status
- Checks:
  - <Check>: metric=..., score=..., evidence=...
- Notes / Exceptions

---

# quality-gateway-definition.json —— JSON Schema 描述

该配置文件是一个普通 JSON 文档，包含：

## Root
- `schemaVersion` (string) —— 此配置布局的版本
- `projectProfile` (object) —— 用于默认值的上下文
- `scoring` (object) —— 全局 pass/warn 阈值和聚合规则
- `reporting` (object) —— 输出路径和证据文件夹
- `gates` (array) —— 质量门定义列表（本技能恰好为 6 个）

## projectProfile (object)
- `applicationType` (string) —— 例如 `"web_api_and_web"`
- `riskLevel` (string) —— `"low"|"medium"|"high"`
- `releaseCadence` (string) —— 例如 `"daily"|"weekly"|"monthly"`
- `expectedLoad` (object, optional)
  - `apiRps` (number)
  - `concurrency` (number)

## scoring (object)
- `passScore` (number 0–100)
- `warnScore` (number 0–100)
- `overallAggregation` (string) —— `"weighted_average"`
- `blockIfAnyBlockingGateFails` (boolean)

## reporting (object)
- `markdownReportPath` (string, repo-relative)
- `jsonReportPath` (string, repo-relative)
- `evidenceDir` (string, repo-relative)
- `tempDir` (string, repo-relative；必须位于 `.tmp/quality-gates/` 内)

## gates (array of objects)
每个 gate：
- `id` (string) —— 稳定标识符
- `name` (string)
- `description` (string)
- `weight` (number) —— 在总体得分中的相对重要性
- `blockingOnFail` (boolean)
- `checks` (array)

## checks (array of objects)
每项 check：
- `id` (string)
- `name` (string)
- `description` (string)
- `weight` (number)
- `metricType` (string) —— `"boolean"|"percentage"|"count"|"duration_ms"|"rubric"`
- `scoringMethod` (string) —— `"boolean"|"threshold_range"|"penalty_by_count"|"rubric"`
- `thresholds` (object) —— 取决于 scoringMethod：
  - 对于 `threshold_range`：
    - `target` (number)
    - `warn` (number)
    - `max` (number, optional hard-fail)
    - `direction` (string) —— `"higher_is_better"|"lower_is_better"`
  - 对于 `penalty_by_count`：
    - `allowed` (number)
    - `warnAbove` (number)
    - `failAbove` (number)
    - `penaltyPerUnit` (number)
- `evidenceHints` (array of strings) —— 在通用仓库/CI 中何处查找证据
- `notes` (string, optional)

---

# 运维说明
- 如果某项指标无法度量，请勿编造数字。
  - 在 JSON 报告中将该检查标记为 `"unknown"`，并使用配置的回退规则评分（推荐：将 unknown 视为 WARN，得分 70，除非该检查属于安全/密钥类，此时 unknown 应为 FAIL）。
- 始终包含证据引用（路径或 CI 产物名称）。
- 所有临时工作都保留在 `.tmp/quality-gates/` 内。

# JSON 引用
- `templ/quality-gateway-definition-template.json`（模板配置文件。如缺失，可复制到 `REPO_ROOT/.defs/quality-gateway-definition.json`）
