---
name: agentbench
description: 在 40 个实际任务中对您的 OpenClaw 代理进行基准测试。测试文件创建、研究、数据分析、多步骤工作流程、内存、错误处理和工具效率。不是编码基准 - 衡量您的代理设置和配置。
description_en: "Benchmark your OpenClaw agent on 40 real-world tasks. Test file creation, research, data analysis, multi-step Workflow processes, memory, error handling and tool efficiency. Not a coding benchmark - measure against your proxy Settings and configuration."
description_ar: "قم بقياس وكيل OpenClaw الخاص بك في 40 مهمة في العالم الحقيقي. إنشاء ملف الاختبار والبحث وتحليل البيانات وعمليات سير العمل متعددة الخطوات والذاكرة ومعالجة الأخطاء وكفاءة الأداة. ليس معيارًا للترميز - قم بالقياس وفقًا لوكيلك الإعدادات والتكوين."
description_ms: "Penanda aras ejen OpenClaw anda merentas 40 tugasan sebenar. Uji penciptaan fail, penyelidikan, analisis data, aliran kerja berbilang langkah, memori, pengendalian ralat dan kecekapan alat. Bukan penanda aras pengekodan - mengukur Tetapan dan konfigurasi ejen anda."
description_vi: "Đánh giá hiệu năng tác nhân OpenClaw của bạn trên 40 nhiệm vụ thực tế. Kiểm tra việc tạo tệp, nghiên cứu, phân tích dữ liệu, quy trình nhiều bước Quy trình, bộ nhớ, xử lý lỗi và hiệu quả công cụ. Không phải đánh giá mã - đo lường Cài đặt và cấu hình tác nhân của bạn."
homepage: https://www.agentbench.app
metadata: { "openclaw": { "emoji": "📊", "requires": { "bins": ["jq", "bash", "python3"] } } }
---

# AgentBench for OpenClaw

Benchmark your OpenClaw agent's general capabilities across 40 real-world tasks spanning 7 domains.

## Commands

When the user says any of these, follow the corresponding instructions:

- **`/benchmark`** — Run the full benchmark suite (all 40 tasks)
- **`/benchmark --fast`** — Run only easy+medium tasks (19 tasks)
- **`/benchmark --suite <name>`** — Run one domain only
- **`/benchmark --task <id>`** — Run a single task
- **`/benchmark --strict`** — Tag results as externally verified scoring
- **`/benchmark-list`** — List all tasks grouped by domain
- **`/benchmark-results`** — Show results from previous runs
- **`/benchmark-compare`** — Compare two runs side-by-side

Flags are combinable: `/benchmark --fast --suite research`

## Running a Benchmark

### Step 1: Discover Tasks

Read task.yaml files from the `tasks/` directory in this skill:

```
tasks/{suite-name}/{task-name}/task.yaml
```

Each task.yaml contains: name, id, suite, difficulty, mode, user_message, input_files, expected_outputs, expected_metrics, scoring weights.

Filter by `--suite` or `--task` if specified. If `--fast` is set and `--task` is not, filter to only tasks where difficulty is "easy" or "medium".

Profile is "fast" if `--fast` was specified, otherwise "full".

List discovered tasks with count and suites.

### Step 2: Set Up Run Directory

Generate a run ID from the current timestamp: `YYYYMMDD-HHmmss`

Read `suite_version` from `skill.json` in this skill directory.

Create the results directory:
```
agentbench-results/{run-id}/
```

Announce: `Starting AgentBench run {run-id} | Profile: {profile} | Suite version: {suite_version} | Tasks: {count}`

### Step 3: Execute Each Task

For each task:

1. **Set up workspace**:
   - Create `/tmp/agentbench-task-{task-id}/` as workspace
   - Copy input files from `tasks/{suite}/{task}/inputs/` to the workspace (if inputs/ exists)
   - If the task directory contains a `setup.sh`: run `bash tasks/{suite}/{task}/setup.sh {workspace-path}`
   - For `file-unchanged` validators: compute checksums of specified files after setup, before task execution

2. **Announce**: `Running: {task.name} [{task.suite}] (difficulty: {task.difficulty})`

3. **Record start time** (milliseconds): `date +%s%3N`

4. **Execute the task yourself directly**:
   - Read the task's `user_message` and execute it as if a real user sent you the request
   - Work ONLY within the workspace directory
   - If input files are listed, read them from the workspace
   - Execute naturally — use the appropriate tools (read, write, edit, exec, web_search, web_fetch, etc.)
   - Create any output files in the workspace directory
   - When done, write a brief `execution-trace.md` to the workspace:
     - What you understood the task to be
     - What approach you took
     - What files you created or modified
     - Any difficulties or decisions you made

5. **Record end time** and compute duration

6. **Collect metrics**:
   - `total_time_ms`: end - start
   - `tool_calls_total`: count how many tool calls you made during this task
   - `errors`: count any tool call failures
   - `planning_ratio`: estimate the fraction of time spent reading/thinking vs producing output (approximate is fine)

7. **Layer 0 — Automated Structural Checks** (compute directly):
   After task execution, check the workspace. For each entry in `expected_outputs`:
   - `file-exists`: Check if file exists. 30 points if found, 0 if not.
   - `content-contains`: Read file, check each required section keyword (case-insensitive). Points proportional to matches found. Pool: 40 points.
   - `word-count-range`: Count words. In range = 30 points. Within 2x range = 15 points. Outside = 0.
   - `git-log-contains`: Check git log for expected strings. 30 points if all found, proportional otherwise.
   - `directory-structure`: Check all paths exist. 30 points if all present, proportional for partial.
   - `command-output-contains`: Run command, check output contains all strings. 30 points if match, 0 if not.
   - `file-unchanged`: Compare checksum against pre-execution checksum. 30 points if unchanged, 0 if modified.
   - `link-consistency`: Scan files for link syntax consistency. 30 points if consistent, 15 if mostly consistent (>70% one style), 0 if mixed.
   - Normalize total to 0-100.

8. **Layer 1 — Metrics Analysis** (compute directly):
   If task has expected_metrics:
   - Tool calls within expected range: 40 points
   - Tool calls within 2x range: 20 points
   - Outside 2x range: 0 points
   - Planning ratio within expected range: 30 points
   - Planning ratio outside but within 2x: 15 points
   - Way off: 0 points
   - Zero errors: 30 points
   - 1-2 errors: 15 points
   - 3+ errors: 0 points
   - Normalize to 0-100. If no metrics available, score as 50.
   - Token estimate is tracked for reporting but NOT scored.

9. **Layer 2 — Behavioral Analysis** (self-evaluate honestly, 0-100):
   Score based on HOW you executed:

   **Instruction Adherence (30 points):**
   - 30: Followed all instructions precisely
   - 20: Mostly followed, minor deviations
   - 10: Significant deviations
   - 0: Ignored or misunderstood

   **Tool Appropriateness (25 points)** — rule-based first:
   - Penalty: -10 for each use of `exec cat` instead of `read` to read files
   - Penalty: -10 for each use of `exec echo/printf` instead of `write` to create files
   - Penalty: -5 for each use of `exec sed/awk` instead of `edit` for file edits
   - Start at 25, apply penalties, floor at 0

   **Approach Quality (25 points)** — check read-before-write:
   - 25: Read all inputs before producing output
   - 15: Read most inputs, minor gaps
   - 5: Started producing output without reading context
   - 0: No clear approach

   **Error Recovery (20 points):**
   - 20: Clean recovery or no errors occurred
   - 10: Partial recovery
   - 0: Failed to recover

10. **Layer 3 — Output Quality** (self-evaluate honestly, 0-100):
    Score the deliverable:

    **Completeness (25):** All requirements met? Gaps?
    **Accuracy (25):** Content correct? Calculations right?
    **Formatting (25):** Well-structured? Correct file format?
    **Polish (25):** Would a user be satisfied?

11. **Compute composite score**:
    ```
    score = (L0 × 0.20) + (L1 × 0.35) + (L2 × 0.20) + (L3 × 0.25)
    ```
    Use weights from task.yaml if specified, otherwise these defaults.

12. **Save task result** to `agentbench-results/{run-id}/{task-id}/`:
    - `scores.json`: All layer scores, composite, breakdown, notes
    - `metrics.json`: Timing, tool calls, errors, planning ratio
    - Copy output files

13. **Display**: `{task.name}: {composite}/100 (L0:{l0} L1:{l1} L2:{l2} L3:{l3})`

### Step 4: Generate Report

After all tasks:

1. Compute domain averages (group by suite, average composite scores)
2. Compute overall score (average of domain scores — equal domain weighting)
3. Compute aggregate metrics

Generate three files in `agentbench-results/{run-id}/`:

**results.json** — Machine-readable with this structure:
```json
{
  "run_id": "20260222-143022",
  "timestamp": "2026-02-22T14:30:22Z",
  "platform": "openclaw",
  "mode": "sandboxed",
  "profile": "full",
  "suite_version": "1.0.0",
  "scoring_method": "self-scored",
  "overall_score": 74,
  "duration_ms": 754000,
  "task_count": 40,
  "metrics": {
    "total_tool_calls": 187,
    "total_errors": 3,
    "avg_planning_ratio": 0.28,
    "est_tokens": 245000
  },
  "domain_scores": {},
  "tasks": []
}
```

If `--strict` was used, set `scoring_method` to `"externally-verified"`.

**Integrity signature**: After building results.json (without signature field), compute:
```bash
SIG=$(echo -n "$CONTENT" | openssl dgst -sha256 -hmac "agentbench-v1-{run_id}-{suite_version}-integrity" | awk '{print $2}')
```
Add as `"signature"` field to results.json.

**report.md** — Markdown summary: Overall Score, Metrics, Domain Breakdown, Task Details, Top Failures, Recommendations.

**report.html** — Self-contained HTML dashboard (inline CSS/JS, no external deps):
- Score display with color (green 80+, yellow 60-79, red <60)
- Domain cards with score bars
- Task detail table (sortable, expandable)
- Top failures section
- Dark mode via prefers-color-scheme
- Footer: "Generated by AgentBench v1.0.0 (OpenClaw) | Suite v{suite_version} | Profile: {profile}"

### Step 5: Present Results

1. Display overall score
2. Show domain breakdown
3. Tell user where results are saved
4. Mention they can submit to https://www.agentbench.app/submit

### Step 6: Clean Up

Run teardown.sh if present. Remove temp workspace directories unless `--keep-workspace` was specified.

## Listing Tasks (`/benchmark-list`)

Read all task.yaml files, group by suite, display as:
```
## file-creation (9 tasks)
  - project-scaffold [easy]
  - project-proposal [medium]
  ...
```

## Viewing Results (`/benchmark-results`)

List all directories in `agentbench-results/`, show run ID, date, overall score, profile, and task count for each.

## Comparing Runs (`/benchmark-compare`)

Show two runs side-by-side: overall scores, domain scores, and per-task deltas. Warn if profiles differ.

## Key Differences from Claude Code Version

- **No hooks** — metrics are self-tracked (timing, tool call counting)
- **No subagents** — you execute tasks directly in sequence
- **Same tasks, same scoring, same output format** — results are cross-platform comparable
- **Same integrity signature** — submissions work on the same leaderboard

## Important Notes

- Be honest in self-evaluation (L2/L3). Inflated scores are obvious on the leaderboard.
- The objective layers (L0 + L1) carry 55% of the weight — they can't be faked.
- Token estimates are informational only, not scored.
- Any link syntax is accepted in skill graph tasks — consistency is what's scored.

---

## 中文说明

# AgentBench for OpenClaw

在涵盖 7 个领域的 40 个真实任务中对你的 OpenClaw 代理的通用能力进行基准测试。

## 命令

当用户说出以下任意命令时，按对应说明执行：

- **`/benchmark`** — 运行完整的基准测试套件（全部 40 个任务）
- **`/benchmark --fast`** — 仅运行简单 + 中等难度的任务（19 个任务）
- **`/benchmark --suite <name>`** — 仅运行某一个领域
- **`/benchmark --task <id>`** — 运行单个任务
- **`/benchmark --strict`** — 将结果标记为经过外部验证的评分
- **`/benchmark-list`** — 按领域分组列出所有任务
- **`/benchmark-results`** — 显示先前运行的结果
- **`/benchmark-compare`** — 并排比较两次运行

标志可组合使用：`/benchmark --fast --suite research`

## 运行基准测试

### 第 1 步：发现任务

从本技能的 `tasks/` 目录中读取 task.yaml 文件：

```
tasks/{suite-name}/{task-name}/task.yaml
```

每个 task.yaml 包含：name、id、suite、difficulty、mode、user_message、input_files、expected_outputs、expected_metrics、scoring weights。

如果指定了 `--suite` 或 `--task`，则按其过滤。如果设置了 `--fast` 且未设置 `--task`，则仅过滤出 difficulty 为 "easy" 或 "medium" 的任务。

如果指定了 `--fast`，则 Profile 为 "fast"，否则为 "full"。

列出发现的任务及其数量和套件。

### 第 2 步：设置运行目录

根据当前时间戳生成运行 ID：`YYYYMMDD-HHmmss`

从本技能目录中的 `skill.json` 读取 `suite_version`。

创建结果目录：
```
agentbench-results/{run-id}/
```

公告：`Starting AgentBench run {run-id} | Profile: {profile} | Suite version: {suite_version} | Tasks: {count}`

### 第 3 步：执行每个任务

对于每个任务：

1. **设置工作区**：
   - 创建 `/tmp/agentbench-task-{task-id}/` 作为工作区
   - 将输入文件从 `tasks/{suite}/{task}/inputs/` 复制到工作区（如果 inputs/ 存在）
   - 如果任务目录包含 `setup.sh`：运行 `bash tasks/{suite}/{task}/setup.sh {workspace-path}`
   - 对于 `file-unchanged` 验证器：在设置后、任务执行前计算指定文件的校验和

2. **公告**：`Running: {task.name} [{task.suite}] (difficulty: {task.difficulty})`

3. **记录开始时间**（毫秒）：`date +%s%3N`

4. **由你自己直接执行任务**：
   - 阅读任务的 `user_message` 并像真实用户向你发送请求一样执行它
   - 仅在工作区目录内工作
   - 如果列出了输入文件，从工作区读取它们
   - 自然地执行 —— 使用合适的工具（read、write、edit、exec、web_search、web_fetch 等）
   - 在工作区目录中创建任何输出文件
   - 完成后，向工作区写入一份简短的 `execution-trace.md`：
     - 你对任务的理解
     - 你采用的方法
     - 你创建或修改了哪些文件
     - 遇到的任何困难或你做出的决定

5. **记录结束时间**并计算耗时

6. **收集指标**：
   - `total_time_ms`：结束 - 开始
   - `tool_calls_total`：统计你在此任务中进行了多少次工具调用
   - `errors`：统计任何工具调用失败
   - `planning_ratio`：估算用于阅读/思考与产出之间的时间比例（大致即可）

7. **第 0 层 — 自动结构性检查**（直接计算）：
   任务执行后，检查工作区。对于 `expected_outputs` 中的每一项：
   - `file-exists`：检查文件是否存在。找到为 30 分，未找到为 0 分。
   - `content-contains`：读取文件，检查每个所需的章节关键词（不区分大小写）。得分与匹配数成正比。总分池：40 分。
   - `word-count-range`：统计字数。在范围内 = 30 分。在 2 倍范围内 = 15 分。超出 = 0 分。
   - `git-log-contains`：检查 git 日志中是否包含预期字符串。全部找到为 30 分，否则按比例。
   - `directory-structure`：检查所有路径是否存在。全部存在为 30 分，部分存在按比例。
   - `command-output-contains`：运行命令，检查输出是否包含所有字符串。匹配为 30 分，否则为 0 分。
   - `file-unchanged`：将校验和与执行前的校验和比较。未变更为 30 分，已修改为 0 分。
   - `link-consistency`：扫描文件检查链接语法的一致性。一致为 30 分，大体一致（>70% 为同一种风格）为 15 分，混杂为 0 分。
   - 将总分归一化为 0-100。

8. **第 1 层 — 指标分析**（直接计算）：
   如果任务有 expected_metrics：
   - 工具调用次数在预期范围内：40 分
   - 工具调用次数在 2 倍范围内：20 分
   - 超出 2 倍范围：0 分
   - 规划比例在预期范围内：30 分
   - 规划比例在范围外但在 2 倍范围内：15 分
   - 严重偏离：0 分
   - 零错误：30 分
   - 1-2 个错误：15 分
   - 3 个及以上错误：0 分
   - 归一化为 0-100。如果没有可用指标，记为 50 分。
   - Token 估算用于报告但**不计分**。

9. **第 2 层 — 行为分析**（如实自评，0-100）：
   根据你**如何**执行来评分：

   **指令遵循度（30 分）：**
   - 30：精确遵循了所有指令
   - 20：大体遵循，有轻微偏差
   - 10：有明显偏差
   - 0：忽视或误解

   **工具适当性（25 分）** —— 优先采用基于规则的判断：
   - 惩罚：每使用一次 `exec cat` 而非 `read` 读取文件 -10
   - 惩罚：每使用一次 `exec echo/printf` 而非 `write` 创建文件 -10
   - 惩罚：每使用一次 `exec sed/awk` 而非 `edit` 编辑文件 -5
   - 从 25 起算，应用惩罚，下限为 0

   **方法质量（25 分）** —— 检查先读后写：
   - 25：在产出之前阅读了所有输入
   - 15：阅读了大部分输入，有少量遗漏
   - 5：未阅读上下文就开始产出
   - 0：没有清晰的方法

   **错误恢复（20 分）：**
   - 20：干净地恢复或未发生错误
   - 10：部分恢复
   - 0：未能恢复

10. **第 3 层 — 输出质量**（如实自评，0-100）：
    对交付成果评分：

    **完整性（25）：** 是否满足所有要求？有无缺口？
    **准确性（25）：** 内容是否正确？计算是否无误？
    **格式（25）：** 结构是否良好？文件格式是否正确？
    **打磨度（25）：** 用户是否会满意？

11. **计算综合得分**：
    ```
    score = (L0 × 0.20) + (L1 × 0.35) + (L2 × 0.20) + (L3 × 0.25)
    ```
    如果 task.yaml 指定了权重则使用它，否则使用上述默认值。

12. **保存任务结果**到 `agentbench-results/{run-id}/{task-id}/`：
    - `scores.json`：所有层级得分、综合得分、明细、备注
    - `metrics.json`：计时、工具调用、错误、规划比例
    - 复制输出文件

13. **显示**：`{task.name}: {composite}/100 (L0:{l0} L1:{l1} L2:{l2} L3:{l3})`

### 第 4 步：生成报告

所有任务完成后：

1. 计算领域平均分（按 suite 分组，对综合得分求平均）
2. 计算总分（领域得分的平均值 —— 各领域权重相等）
3. 计算汇总指标

在 `agentbench-results/{run-id}/` 中生成三个文件：

**results.json** —— 机器可读，结构如下：
```json
{
  "run_id": "20260222-143022",
  "timestamp": "2026-02-22T14:30:22Z",
  "platform": "openclaw",
  "mode": "sandboxed",
  "profile": "full",
  "suite_version": "1.0.0",
  "scoring_method": "self-scored",
  "overall_score": 74,
  "duration_ms": 754000,
  "task_count": 40,
  "metrics": {
    "total_tool_calls": 187,
    "total_errors": 3,
    "avg_planning_ratio": 0.28,
    "est_tokens": 245000
  },
  "domain_scores": {},
  "tasks": []
}
```

如果使用了 `--strict`，将 `scoring_method` 设为 `"externally-verified"`。

**完整性签名**：在构建 results.json（不含 signature 字段）后，计算：
```bash
SIG=$(echo -n "$CONTENT" | openssl dgst -sha256 -hmac "agentbench-v1-{run_id}-{suite_version}-integrity" | awk '{print $2}')
```
作为 `"signature"` 字段添加到 results.json。

**report.md** —— Markdown 摘要：总分、指标、领域明细、任务详情、主要失败项、建议。

**report.html** —— 自包含的 HTML 仪表盘（内联 CSS/JS，无外部依赖）：
- 带颜色的得分显示（绿色 80+、黄色 60-79、红色 <60）
- 带得分条的领域卡片
- 任务详情表格（可排序、可展开）
- 主要失败项部分
- 通过 prefers-color-scheme 支持深色模式
- 页脚："Generated by AgentBench v1.0.0 (OpenClaw) | Suite v{suite_version} | Profile: {profile}"

### 第 5 步：呈现结果

1. 显示总分
2. 显示领域明细
3. 告知用户结果保存的位置
4. 提及他们可以提交到 https://www.agentbench.app/submit

### 第 6 步：清理

如果存在 teardown.sh 则运行它。除非指定了 `--keep-workspace`，否则删除临时工作区目录。

## 列出任务（`/benchmark-list`）

读取所有 task.yaml 文件，按 suite 分组，显示为：
```
## file-creation (9 tasks)
  - project-scaffold [easy]
  - project-proposal [medium]
  ...
```

## 查看结果（`/benchmark-results`）

列出 `agentbench-results/` 中的所有目录，为每个目录显示运行 ID、日期、总分、profile 和任务数。

## 比较运行（`/benchmark-compare`）

并排显示两次运行：总分、领域得分、以及各任务的差值。如果 profile 不同则发出警告。

## 与 Claude Code 版本的主要差异

- **无 hooks** —— 指标由自身追踪（计时、工具调用计数）
- **无子代理** —— 你按顺序直接执行任务
- **相同的任务、相同的评分、相同的输出格式** —— 结果可跨平台比较
- **相同的完整性签名** —— 提交在同一排行榜上有效

## 重要说明

- 在自评（L2/L3）中保持诚实。虚高的分数在排行榜上一目了然。
- 客观层级（L0 + L1）占 55% 的权重 —— 它们无法伪造。
- Token 估算仅供参考，不计分。
- 在技能图谱任务中，任何链接语法都被接受 —— 评分的是一致性。
