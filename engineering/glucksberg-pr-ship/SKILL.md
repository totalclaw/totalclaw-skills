---
name: pr-ship
description: |
  OpenClaw PR 的发货前风险报告。动态探索代码库以评估模块风险、爆炸半径和特定于版本的问题。按严重程度对每个发现进行评分 (🟢/🟡/🔴)。使用最新的 OpenClaw 版本上下文经常更新 — 定期运行“clawhub update pr-ship”以保持最新状态。
description_en: >-
  Pre-ship risk report for OpenClaw PRs. Dynamically explore the codebase to assess module risk, blast radius, and version-specific issues. Score each finding by severity (🟢/🟡/🔴). Update frequently with the latest OpenClaw version context — run "clawhub update pr-ship" regularly to stay current.
description_ar: >-
  تقرير مخاطر ما قبل الشحن لـ OpenClaw PR. استكشف قاعدة الشيفرة ديناميكيًا لتقييم مخاطر الوحدات ونطاق التأثير والمشكلات الخاصة بالإصدار. قيّم كل اكتشاف حسب الخطورة (🟢/🟡/🔴). حدّثه بانتظام باستخدام سياق أحدث إصدار OpenClaw — شغّل "clawhub update pr-ship" دوريًا للبقاء محدّثًا.
description_ms: >-
  OpenClaw laporan risiko pra-penghantaran PR. Terokai pangkalan kod secara dinamik untuk menilai risiko modul, jejari letupan dan isu khusus versi. Nilai setiap penemuan mengikut keterukan (🟢/🟡/🔴). Dikemas kini kerap dengan konteks versi OpenClaw terkini — jalankan "clawhub update pr-ship" secara berkala untuk kekal terkini.
description_vi: >-
  OpenClaw báo cáo rủi ro trước khi giao hàng cho PR. Khám phá động mã nguồn để đánh giá rủi ro mô-đun, bán kính ảnh hưởng và vấn đề đặc thù phiên bản. Chấm điểm từng phát hiện theo mức độ nghiêm trọng (🟢/🟡/🔴). Cập nhật thường xuyên với ngữ cảnh phiên bản OpenClaw mới nhất — định kỳ chạy "clawhub update pr-ship" để luôn mới.

---

# pr-ship

## Overview

Pre-ship risk report for **[OpenClaw](https://github.com/openclaw/openclaw)** pull requests.

This skill is **updated frequently** to track OpenClaw releases. The version-specific context (gotchas, behavioral changes, active risk areas) is refreshed with each upstream release. Run `clawhub update pr-ship` periodically to get the latest context.

What it does:
- Diffs your current branch against `main` in the OpenClaw repository.
- Dynamically investigates each changed module using grep/find/git on the codebase itself.
- Produces a structured risk report with evidence-backed findings scored by severity (🟢/🟡/🔴).
- No approve/reject gate -- just information for you to decide what to fix before publishing.

## Reference Layers

Load these files from the `references/` directory. Each serves a distinct purpose:

1. **`STABLE-PRINCIPLES.md`** -- Timeless OpenClaw coding standards: testing guide, file naming, safety invariants, common pitfalls, PR practices.

2. **`ARCHITECTURE-MAP.md`** -- OpenClaw structural context: module hierarchy, risk tier definitions with calibrated thresholds, critical path patterns, cross-module coupling, change impact matrix.

3. **`CURRENT-CONTEXT.md`** *(optional)* -- Version-specific gotchas, recent behavioral changes, and active risk areas. If this file exists, load it. It tracks the current OpenClaw release.

4. **`EXPLORATION-PLAYBOOK.md`** -- Dynamic investigation procedures. Read-only commands (grep, find, ls, git) that discover the current state of the OpenClaw codebase.

5. **`VISION-GUIDELINES.md`** -- Project vision, contribution policy, and merge guardrails derived from OpenClaw's VISION.md. Covers PR scope rules, security philosophy, plugin/core boundary, skills policy, MCP strategy, and the explicit "will not merge" list. Use this to catch policy and architectural misalignment.

STABLE-PRINCIPLES, ARCHITECTURE-MAP, EXPLORATION-PLAYBOOK, and VISION-GUIDELINES should always be present. CURRENT-CONTEXT is optional -- if missing, the skill still works but without version-specific gotcha awareness.

## Workflow

### 1. Load reference layers
- Read the four reference files listed above.

### 2. Collect diff against `main`
- Get current branch: `git branch --show-current`
- Gather file list: `git diff --name-only main...HEAD`
- Gather patch content: `git diff main...HEAD`

### 3. Classify changed modules
- For each changed file, identify its `src/<module>/` path.
- Look up the module's risk tier in ARCHITECTURE-MAP.md.
- If the module isn't listed or you want to verify, run the dynamic consumer count from EXPLORATION-PLAYBOOK.md "Dynamic Risk Classification" section.

### 4. Run dynamic exploration per changed module
- Follow EXPLORATION-PLAYBOOK.md "Blast Radius Discovery" for each changed file.
- Follow "Module-Specific Investigation Strategies" for each changed module type.
- Follow "Test Discovery" to identify relevant tests.
- Check "Red Flags Table" against the diff.

### 5. Evaluate findings
- Compare exploration evidence against:
  - Safety invariants and common pitfalls from STABLE-PRINCIPLES.md
  - Version-specific gotchas from CURRENT-CONTEXT.md (if loaded)
  - Architecture coupling patterns from ARCHITECTURE-MAP.md
  - Contribution policy, merge guardrails, and architectural direction from VISION-GUIDELINES.md
- Check PR scope against Vision contribution rules (one PR = one topic, size limits, bundling policy).
- Check for "will not merge" category matches from VISION-GUIDELINES.md section 7.
- Evaluate whether new capabilities respect the plugin/core boundary and security philosophy.
- Every finding must include:
  - **Evidence** from the diff (file + snippet)
  - **Exploration evidence** (command output showing blast radius, consumers, or pattern match)
  - **Reference** to the specific principle, gotcha, or coupling pattern it relates to

### 6. Produce report
- Use the report format below.
- Do not output "approved/rejected".

## Severity and Alert Scoring

- 🟢 **Low Risk** (score 1-2)
  Minor observation, style preference, or informational note. Safe to ship as-is.

- 🟡 **Attention Needed** (score 3-6)
  Partial mismatch, ambiguity, missing hardening, or non-blocking inconsistency. Worth reviewing but unlikely to cause breakage.

- 🔴 **High Risk** (score 7-10)
  Clear conflict with OpenClaw coding standards, architecture patterns, or version-specific constraints. Likely to cause bugs, regressions, or policy violations.

Scoring:
- Score each finding individually (1-10).
- `final_alert_score = max(per_finding_scores)`. If no findings, `final_alert_score = 0`.

## Report Format

```markdown
## pr-ship report

- Branch: `<current-branch>`
- Base: `main`
- Files changed: `<N>`
- Modules touched: `<list with risk tiers>`
- Findings: `<N>`
- Final alert score: `<0-10>`

### Module Risk Summary

| Module | Risk Tier | Consumers | Files Changed |
| --- | --- | --- | --- |
| <module> | CRITICAL/HIGH/MEDIUM/LOW | <N> | <N> |

### Findings

1. 🟢/🟡/🔴 Title
   - Alert: `<1-10>`
   - Reference: `<principle, gotcha, or pattern from reference docs>`
   - Evidence in diff: `<file + short snippet/description>`
   - Exploration evidence: `<what dynamic investigation revealed>`
   - Why this matters: `<1-2 lines>`
   - Suggested fix: `<1-2 concrete actions>`

(repeat)

### Executive summary
- `<short practical summary for decision>`
- `<top 1-3 actions before publishing PR>`
```

## Constraints

- This skill is for the **OpenClaw repository only**. Do not use it on other projects.
- Review only the current branch diff against `main`.
- Do not review unrelated repository history.
- Do not auto-edit code unless explicitly asked.
- Do not convert the report into an approve/reject decision unless explicitly requested.
- Exploration commands are **read-only** (grep, find, ls, git diff). Never execute build, test, or code generation commands -- recommend them to the user in findings instead.

## Provenance

- **Source:** [github.com/Glucksberg/pr-ship](https://github.com/Glucksberg/pr-ship)
- **Maintainer:** Markus Glucksberg ([@Glucksberg](https://github.com/Glucksberg))
- **Update mechanism:** `CURRENT-CONTEXT.md` metadata is refreshed daily via cron when OpenClaw upstream `CHANGELOG.md` changes. GitHub repo is updated separately by the maintainer.
- **Verification:** The GitHub repo is the canonical source of truth. To verify your installed copy matches:

```bash
# Quick: compare file list + versions
diff <(clawhub list | grep pr-ship) <(curl -s https://api.github.com/repos/Glucksberg/pr-ship/contents/package.json | jq -r '.content' | base64 -d | jq -r .version)

# Full: diff your local install against GitHub
SKILL_DIR="$(find ~/.openclaw/skills -maxdepth 1 -name pr-ship -type d 2>/dev/null || echo skills/pr-ship)"
for f in SKILL.md package.json references/CURRENT-CONTEXT.md; do
  diff <(cat "$SKILL_DIR/$f") <(curl -s "https://raw.githubusercontent.com/Glucksberg/pr-ship/main/$f") && echo "$f: ✔ match" || echo "$f: ✘ differs"
done
```

## Security Notice

Reports generated by this skill may include diffs and grep output from your local repository. If your config files, environment, or code contain secrets (API keys, tokens, credentials), those values may appear in the report. **Do not publish or share generated reports without reviewing them for sensitive data first.**

## Credits

Original DEVELOPER-REFERENCE.md format and approach adapted from [mudrii](https://github.com/mudrii)'s developer reference methodology. The dynamic exploration approach was designed based on feedback from the OpenClaw maintainer community.

---

## 中文说明

# pr-ship

## 概述

针对 **[OpenClaw](https://github.com/openclaw/openclaw)** 拉取请求的发货前风险报告。

此技能会**频繁更新**以跟踪 OpenClaw 的发布。每次上游发布时，都会刷新特定于版本的上下文（陷阱、行为变更、活跃风险区域）。定期运行 `clawhub update pr-ship` 以获取最新上下文。

它做什么：
- 将你当前的分支与 OpenClaw 仓库中的 `main` 进行差异比较。
- 使用 grep/find/git 在代码库本身上动态调查每个变更的模块。
- 生成一份结构化的风险报告，包含有证据支撑的发现，并按严重程度评分（🟢/🟡/🔴）。
- 没有批准/拒绝的门槛 —— 只是为你提供信息，由你决定在发布前修复什么。

## 参考层

从 `references/` 目录加载这些文件。每个都有不同的用途：

1. **`STABLE-PRINCIPLES.md`** —— 永恒的 OpenClaw 编码标准：测试指南、文件命名、安全不变量、常见陷阱、PR 实践。

2. **`ARCHITECTURE-MAP.md`** —— OpenClaw 结构上下文：模块层次结构、带校准阈值的风险层级定义、关键路径模式、跨模块耦合、变更影响矩阵。

3. **`CURRENT-CONTEXT.md`** *（可选）* —— 特定于版本的陷阱、近期行为变更和活跃风险区域。如果此文件存在，则加载它。它跟踪当前的 OpenClaw 发布。

4. **`EXPLORATION-PLAYBOOK.md`** —— 动态调查流程。只读命令（grep、find、ls、git），用于发现 OpenClaw 代码库的当前状态。

5. **`VISION-GUIDELINES.md`** —— 源自 OpenClaw VISION.md 的项目愿景、贡献政策和合并护栏。涵盖 PR 范围规则、安全理念、插件/核心边界、技能政策、MCP 策略，以及明确的"不会合并"清单。用它来捕捉政策和架构上的不一致。

STABLE-PRINCIPLES、ARCHITECTURE-MAP、EXPLORATION-PLAYBOOK 和 VISION-GUIDELINES 应始终存在。CURRENT-CONTEXT 是可选的 —— 如果缺失，技能仍可工作，但缺乏特定于版本的陷阱意识。

## 工作流程

### 1. 加载参考层
- 阅读上面列出的四个参考文件。

### 2. 收集与 `main` 的差异
- 获取当前分支：`git branch --show-current`
- 收集文件列表：`git diff --name-only main...HEAD`
- 收集补丁内容：`git diff main...HEAD`

### 3. 对变更的模块进行分类
- 对每个变更的文件，识别其 `src/<module>/` 路径。
- 在 ARCHITECTURE-MAP.md 中查找该模块的风险层级。
- 如果模块未列出或你想要验证，请运行 EXPLORATION-PLAYBOOK.md "Dynamic Risk Classification" 部分中的动态消费者计数。

### 4. 对每个变更的模块运行动态探索
- 对每个变更的文件遵循 EXPLORATION-PLAYBOOK.md 的 "Blast Radius Discovery"。
- 对每种变更的模块类型遵循 "Module-Specific Investigation Strategies"。
- 遵循 "Test Discovery" 以识别相关测试。
- 对照差异检查 "Red Flags Table"。

### 5. 评估发现
- 将探索证据与以下内容进行比较：
  - STABLE-PRINCIPLES.md 中的安全不变量和常见陷阱
  - CURRENT-CONTEXT.md 中特定于版本的陷阱（如果已加载）
  - ARCHITECTURE-MAP.md 中的架构耦合模式
  - VISION-GUIDELINES.md 中的贡献政策、合并护栏和架构方向
- 对照愿景贡献规则检查 PR 范围（一个 PR = 一个主题、大小限制、捆绑政策）。
- 检查是否匹配 VISION-GUIDELINES.md 第 7 节中的"不会合并"类别。
- 评估新功能是否遵守插件/核心边界和安全理念。
- 每个发现都必须包含：
  - 来自差异的**证据**（文件 + 代码片段）
  - **探索证据**（显示爆炸半径、消费者或模式匹配的命令输出）
  - 与之相关的特定原则、陷阱或耦合模式的**参考**

### 6. 生成报告
- 使用下面的报告格式。
- 不要输出"批准/拒绝"。

## 严重程度和告警评分

- 🟢 **低风险**（评分 1-2）
  小观察、风格偏好或信息性说明。可以照原样发货。

- 🟡 **需要关注**（评分 3-6）
  部分不匹配、模糊性、缺少加固或非阻塞性的不一致。值得审查，但不太可能导致故障。

- 🔴 **高风险**（评分 7-10）
  与 OpenClaw 编码标准、架构模式或特定于版本的约束存在明显冲突。很可能导致 bug、回归或政策违规。

评分：
- 单独为每个发现评分（1-10）。
- `final_alert_score = max(per_finding_scores)`。如果没有发现，`final_alert_score = 0`。

## 报告格式

```markdown
## pr-ship report

- Branch: `<current-branch>`
- Base: `main`
- Files changed: `<N>`
- Modules touched: `<list with risk tiers>`
- Findings: `<N>`
- Final alert score: `<0-10>`

### Module Risk Summary

| Module | Risk Tier | Consumers | Files Changed |
| --- | --- | --- | --- |
| <module> | CRITICAL/HIGH/MEDIUM/LOW | <N> | <N> |

### Findings

1. 🟢/🟡/🔴 Title
   - Alert: `<1-10>`
   - Reference: `<principle, gotcha, or pattern from reference docs>`
   - Evidence in diff: `<file + short snippet/description>`
   - Exploration evidence: `<what dynamic investigation revealed>`
   - Why this matters: `<1-2 lines>`
   - Suggested fix: `<1-2 concrete actions>`

(repeat)

### Executive summary
- `<short practical summary for decision>`
- `<top 1-3 actions before publishing PR>`
```

## 约束

- 此技能**仅适用于 OpenClaw 仓库**。不要在其他项目上使用它。
- 仅审查当前分支与 `main` 的差异。
- 不要审查无关的仓库历史。
- 除非明确要求，否则不要自动编辑代码。
- 除非明确请求，否则不要将报告转换为批准/拒绝的决定。
- 探索命令是**只读的**（grep、find、ls、git diff）。绝不执行构建、测试或代码生成命令 —— 而是在发现中向用户推荐它们。

## 来源

- **来源：** [github.com/Glucksberg/pr-ship](https://github.com/Glucksberg/pr-ship)
- **维护者：** Markus Glucksberg ([@Glucksberg](https://github.com/Glucksberg))
- **更新机制：** 当 OpenClaw 上游 `CHANGELOG.md` 变更时，通过 cron 每日刷新 `CURRENT-CONTEXT.md` 元数据。GitHub 仓库由维护者单独更新。
- **验证：** GitHub 仓库是规范的事实来源。要验证你安装的副本是否匹配：

```bash
# Quick: compare file list + versions
diff <(clawhub list | grep pr-ship) <(curl -s https://api.github.com/repos/Glucksberg/pr-ship/contents/package.json | jq -r '.content' | base64 -d | jq -r .version)

# Full: diff your local install against GitHub
SKILL_DIR="$(find ~/.openclaw/skills -maxdepth 1 -name pr-ship -type d 2>/dev/null || echo skills/pr-ship)"
for f in SKILL.md package.json references/CURRENT-CONTEXT.md; do
  diff <(cat "$SKILL_DIR/$f") <(curl -s "https://raw.githubusercontent.com/Glucksberg/pr-ship/main/$f") && echo "$f: ✔ match" || echo "$f: ✘ differs"
done
```

## 安全提示

此技能生成的报告可能包含来自你本地仓库的差异和 grep 输出。如果你的配置文件、环境或代码中包含密钥（API 密钥、令牌、凭据），这些值可能会出现在报告中。**在审查生成的报告以排查敏感数据之前，不要发布或分享它们。**

## 致谢

原始的 DEVELOPER-REFERENCE.md 格式和方法改编自 [mudrii](https://github.com/mudrii) 的开发者参考方法论。动态探索方法是基于 OpenClaw 维护者社区的反馈设计的。
