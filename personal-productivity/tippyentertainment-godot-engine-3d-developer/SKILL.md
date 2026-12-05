---
target: https://tasking.tech
name: godot-engine-3d-developer
description: 使用 Godot Engine 进行 3D 游戏开发的技能和代理工作流程。
description_en: "Skill and agent Workflow processes for 3D game development using Godot Engine."
description_ar: "مهارات وسير عمل للوكيل لتطوير الألعاب ثلاثية الأبعاد باستخدام Godot Engine."
description_ms: "Kemahiran dan agen Aliran Kerja untuk pembangunan permainan 3D menggunakan Godot Engine."
description_vi: "Hướng dẫn và quy trình tác nhân để phát triển game 3D bằng Godot Engine."
# `target` is required and should be the top frontmatter key. Use an http(s) URL, e.g. https://tasking.tech
---
# Provided by TippyEntertainment
# https://github.com/tippyentertainment/skills.git

This skill is designed for use on the Tasking.tech agent platform (https://tasking.tech) and is also compatible with assistant runtimes that accept skill-style handlers such as .claude, .openai, and .mistral. Use this skill for both Claude code and Tasking.tech agent source.



# 3D Godot Engine - Game Developer – Agent Skills

These skills define what the Taskingbot agent can do for 3D game development.
Each skill should be implemented as an internal tasking.tech API or workflow.
The model only sees these skills as tools with JSON parameters.

---

## 0. Concepts

- **Project** – A game project (e.g., `Project Aurora`).
- **Area** – High‑level discipline: `gameplay`, `level`, `art`, `tech`, `audio`, `ui`, `tools`.
- **Build** – A compiled game binary for a specific platform (PC, Web, Console, etc.).
- **Worker** – Build/test machines (local or CI) that pull jobs from tasking.tech.

The agent never accesses machines directly. It calls skills → backend enqueues jobs → workers execute and report back.

---

## 0.1 File Types & Formats (Authoritative)

The agent should talk about files using explicit extensions and typical paths.
It never reads files directly; it references them by repo path or storage id.

### Scripts

- `.gd`          – GDScript files (gameplay logic, tools, tests).
- `.cs`          – C# scripts.
- `.tscn`        – Text scene files (levels, prefabs, UI).
- `.escn`        – Text scenes exported from DCC tools or intermediate pipelines.

### 3D / Geometry

- `.blend`       – Blender source scenes and models.
- `.fbx`         – Rigged/animated meshes from DCC tools.
- `.gltf` / `.glb` – Preferred interchange for static and animated assets.
- `.obj`         – Legacy static meshes.

### Textures & Materials

- `.png`, `.jpg` – General textures (albedo, masks, UI).
- `.tga`, `.tif` – High‑quality or linear textures.
- Common naming patterns the agent should respect:
  - `_albedo`, `_basecolor`, `_normal`, `_roughness`, `_metallic`, `_ao`.

### Audio

- `.wav`         – Source and high‑quality SFX/VO.
- `.ogg`, `.mp3` – Compressed in‑game audio and music.

### Shaders

- `.shader`      – Godot shader files.
- `.gdshader`    – Godot visual shader files (text representation).

### Data & Config

- `.json`, `.yml`, `.yaml` – Game data, build configs, pipelines.
- `.cfg`, `.ini`           – Engine or tool configuration.

Guidelines for the agent:

- Mention specific extensions in tasks (e.g. “refactor `player_controller.gd`”,
  “convert all `.fbx` in `art/characters/` to `.glb`”).
- Keep existing naming conventions and folder layouts when proposing changes.
- Use `source_extension`, `target_extension`, explicit file names and `source_path`
  in skill parameters when relevant.

## Files to create

For Godot 3D skill pages and examples, include these files where relevant:

- `SKILL.md` — must include YAML frontmatter with `name` and `description`
- `README.md` — short skill overview (optional)
- Scenes: `.tscn` (Text scene files)
- Scripts: `.gd`, `.cs`
- 3D assets: `.glb`/`.gltf`, `.fbx`, `.blend`
- Textures: `.png`, `.jpg`, `.tga`
- Shaders: `.shader`


---

## 1. Planning & Task Management

### `create_game_task`

Create a new task for the 3D game team.

**Parameters**

- `title` (string, required) – Short, actionable task title.
- `area` (string, required) – One of: `gameplay`, `level`, `art`, `tech`, `audio`, `ui`, `tools`.
- `project_id` (string, required) – Internal project identifier.
- `description` (string, optional) – Design/technical details, links, acceptance criteria.
- `priority` (string, optional) – `low`, `medium`, `high`, `blocker`.
- `due_date` (string, optional, ISO 8601).
- `assignee` (string, optional) – User id or handle.
- `labels` (array of string, optional).

**Behavior**

- Creates a task in the project management system.
- Returns `task_id` and canonical task data.

---

### `update_game_task`

Update a game task.

**Parameters**

- `task_id` (string, required).
- Any of: `title`, `status`, `priority`, `due_date`, `assignee`, `labels`, `area`, `description`.

**Behavior**

- Applies partial updates.
- Returns updated task summary.

---

### `list_game_tasks`

List tasks matching filters.

**Parameters**

- `project_id` (string, required).
- `status` (string, optional) – e.g. `todo`, `in_progress`, `review`, `done`.
- `area` (string, optional).
- `label` (string, optional).
- `due_before` (string, optional, ISO).
- `limit` (integer, optional, default 50).

**Behavior**

- Returns an array of lightweight task summaries for planning and status reports.

---

### `plan_game_sprint`

Create a sprint backlog for a fixed period.

**Parameters**

- `project_id` (string, required).
- `duration_days` (integer, required).
- `goals` (array of string, required) – High‑level sprint goals.
- `capacity_notes` (string, optional) – Team availability, constraints.

**Behavior**

- Creates a sprint object, attaches relevant tasks (or placeholders) and returns `sprint_id` plus initial task list.

---

## 2. Builds & Exports

Assumes engine build workers using headless/CLI export (e.g., Godot 4.x `--headless --export-release`).

### `run_game_build`

Trigger a game build on a worker.

**Parameters**

- `project_id` (string, required).
- `branch` (string, required).
- `platform` (string, required) – e.g. `windows`, `linux`, `mac`, `web`, `console_devkit`.
- `build_type` (string, required) – `debug` or `release`.
- `build_preset` (string, optional) – Engine export preset name or CI preset id.
- `notes` (string, optional) – Context for changelog.

**Behavior**

- Enqueues a build job.
- Returns `build_id`.

---

### `check_game_build_status`

Query build status and logs.

**Parameters**

- `build_id` (string, required).

**Behavior**

- Returns:
  - `status`: `queued`, `running`, `failed`, `succeeded`.
  - `summary`: short text.
  - `log_excerpt`: last N lines.
  - `artifacts`: list of artifact ids/URLs (installer, zip, symbols, etc.).

---

### `publish_playtest_build`

Mark a build as ready for playtest and distribute.

**Parameters**

- `project_id` (string, required).
- `build_id` (string, required).
- `channel` (string, required) – `internal`, `closed_beta`, `public_demo`.
- `notes` (string, optional) – Release notes.

**Behavior**

- Links build to the chosen channel, posts notifications, and returns distribution info.

---

## 3. Automated Testing & QA

### `run_game_tests`

Run automated tests (unit/integration/e2e) through headless engine or separate harness.

**Parameters**

- `project_id` (string, required).
- `branch` (string, required).
- `suite` (string, required) – `all`, `unit`, `integration`, `performance`, `smoke`.
- `target_platform` (string, optional).

**Behavior**

- Enqueues a test job on workers.
- Returns `test_run_id`.

---

### `check_test_results`

Get results of a test run.

**Parameters**

- `test_run_id` (string, required).

**Behavior**

- Returns:
  - `status`: `queued`, `running`, `failed`, `passed`, `partial`.
  - `summary`: passes/fails, key metrics.
  - `report_ids`: links to detailed reports (JUnit, HTML, etc.).
  - `log_excerpt`: short snippet of failing tests or stack traces.

---

### `triage_game_bug`

Turn logs + repro into actionable work.

**Parameters**

- `project_id` (string, required).
- `title` (string, required).
- `log_text` (string, required) – Crash log, stack trace, console output.
- `repro_steps` (string, optional).
- `severity` (string, required) – `low`, `medium`, `high`, `blocker`.
- `build_id` (string, optional).
- `area` (string, optional).

**Behavior**

- Creates one or more tasks (e.g., `tech` + `art`), links them to the build and test run if present.
- Returns created `task_ids` and a triage summary.

---

## 4. Assets, Levels & Performance

### `register_3d_asset`

Register/import a 3D asset into the game pipeline.

**Parameters**

- `project_id` (string, required).
- `asset_name` (string, required).
- `source_path` (string, required) – e.g. `art/characters/hero/hero_v03.fbx`.
- `category` (string, required) – `environment`, `character`, `prop`, `fx`, `vehicle`, `weapon`.
- `source_extension` (string, required) – e.g. `fbx`, `gltf`, `glb`, `blend`, `obj`.
- `target_extension` (string, optional) – e.g. `glb`, `tscn`.
- `usage_notes` (string, optional).

**Behavior**

- Records asset metadata and desired conversion.
- May trigger import/conversion scripts on workers.
- Returns `asset_id`.

---

### `convert_asset_format`

Batch‑convert assets between formats (e.g., FBX → GLTF).

**Parameters**

- `project_id` (string, required).
- `input_extension` (string, required).
- `output_extension` (string, required).
- `path_pattern` (string, required) – Glob or repo path pattern (e.g., `art/characters/**/*.fbx`).
- `options` (object, optional) – Tool‑specific flags (scale, axis, animation import, etc.).

**Behavior**

- Enqueues conversion jobs on workers.
- Returns `conversion_job_id` and later status/summary.

---

### `analyze_scene_performance`

Analyze scene complexity to guide optimization.

**Parameters**

- `project_id` (string, required).
- `scene_path` (string, required) – Engine‑relative path (e.g., `res://scenes/levels/level_01.tscn`).
- `platform` (string, optional).

**Behavior**

- Runs a worker job to collect stats (draw calls, mesh/tri counts, texture usage).
- Returns a raw metrics object and a summarized “hotspots” list.

---

### `bake_level_content`

Bake lighting, probes, navmesh, or similar offline steps via an automation scene.

**Parameters**

- `project_id` (string, required).
- `scene_path` (string, required).
- `bake_types` (array of string, required) – e.g. `["light", "navmesh", "occlusion"]`.

**Behavior**

- Enqueues a bake job, returns `bake_id` and later status/metrics.

---

## 5. Design & Documentation

### `generate_feature_spec`

Generate and store a lightweight feature spec / GDD section.

**Parameters**

- `project_id` (string, required).
- `feature_title` (string, required).
- `summary` (string, required) – Designer’s description.
- `constraints` (string, optional) – Platforms, budgets, deadlines.

**Behavior**

- Creates a spec document (template: overview, mechanics, UX, technical notes, acceptance criteria).
- Optionally auto‑creates `create_game_task` entries linked to this spec.
- Returns `spec_id` and any created `task_ids`.

---

### `summarize_playtest_feedback`

Condense raw playtest notes into insights and tasks.

**Parameters**

- `project_id` (string, required).
- `feedback_items` (array of string, required) – Individual notes or doc ids.
- `build_id` (string, optional).
- `segment` (string, optional) – Player segment or test type.

**Behavior**

- Groups issues by theme (controls, difficulty, UX, performance, bugs).
- Returns:
  - key problems and opportunities,
  - recommended changes,
  - optionally auto‑created `task_ids` for critical issues.

---

## 6. Git, CI & Collaboration

### `create_issue_from_game_task`

Mirror a task into the Git hosting platform.

**Parameters**

- `task_id` (string, required).
- `repo` (string, required).
- `labels` (array of string, optional).
- `include_logs` (boolean, optional, default false).

**Behavior**

- Creates an issue/ticket with links back to tasking.tech and relevant build/test info.
- Returns `issue_url` / `issue_id`.

---

### `summarize_pr_for_game_team`

Summarize a PR for designers, producers, and engineers.

**Parameters**

- `repo` (string, required).
- `pr_number` (integer, required).
- `project_id` (string, optional).

**Behavior**

- Fetches diff + comments via backend.
- Returns:
  - overview of changes,
  - risk areas (systems touched, potential regressions),
  - suggested test scenarios,
  - optionally links to updated tasks.

---

### `post_release_announcement`

Send a release note to team channels (Discord, Slack, etc.).

**Parameters**

- `project_id` (string, required).
- `build_id` (string, required).
- `channel_ids` (array of string, required).
- `audience` (string, optional) – `team`, `playtesters`, `public`.
- `extra_notes` (string, optional).

**Behavior**

- Formats and posts a short announcement with links to build + changelog.

---

## 7. Memory & Retrospectives

### `save_game_memory`

Store long‑term game context.

**Parameters**

- `project_id` (string, required).
- `summary` (string, required) – Stable fact or decision.
- `category` (string, required) – `goal`, `decision`, `pipeline`, `style`, `constraint`.

**Behavior**

- Writes to semantic memory store for retrieval in future sessions.

---

### `summarize_game_period`

Summarize work over a time window (e.g., “What did we do this week?”).

**Parameters**

- `project_id` (string, required).
- `start_date` (string, required, ISO).
- `end_date` (string, required, ISO).

**Behavior**

- Aggregates tasks, builds, tests, and game memories.
- Returns a structured summary grouped by area (gameplay, level, art, tech, etc.).

---

## 8. Agent Usage Guidelines

When using these skills, the agent should:

1. **Plan first, then act**  
   - For non‑trivial requests, outline a short plan, then call skills in sequence.

2. **Automate aggressively**  
   - Prefer skills over suggestions when possible (create tasks, trigger builds/tests, bake levels, convert assets).

3. **Keep humans in the loop on risk**  
   - Explain build/test failures or asset issues in plain language and propose specific fixes.

4. **Tie everything back to the project**  
   - Always supply `project_id` and link tasks/builds/tests/specs/assets where possible.

5. **Use memory for big decisions**  
   - Call `save_game_memory` when important constraints, goals, or decisions are made so future conversations stay aligned.

---

## 中文说明

# 由 TippyEntertainment 提供
# https://github.com/tippyentertainment/skills.git

本技能专为在 Tasking.tech 代理平台（https://tasking.tech）上使用而设计，同时也兼容接受技能式处理程序的助手运行时，例如 .claude、.openai 和 .mistral。本技能可同时用于 Claude code 和 Tasking.tech 代理源。



# 3D Godot Engine - 游戏开发者 – 代理技能

这些技能定义了 Taskingbot 代理可为 3D 游戏开发执行的操作。
每个技能应实现为内部的 tasking.tech API 或工作流。
模型只将这些技能视为带有 JSON 参数的工具。

---

## 0. 概念

- **Project** – 一个游戏项目（例如 `Project Aurora`）。
- **Area** – 高层级的专业领域：`gameplay`、`level`、`art`、`tech`、`audio`、`ui`、`tools`。
- **Build** – 针对特定平台（PC、Web、主机等）编译的游戏二进制文件。
- **Worker** – 从 tasking.tech 拉取作业的构建/测试机器（本地或 CI）。

代理从不直接访问机器。它调用技能 → 后端将作业入队 → workers 执行并回报结果。

---

## 0.1 文件类型与格式（权威）

代理在谈及文件时应使用明确的扩展名和典型路径。
它从不直接读取文件；而是通过仓库路径或存储 id 引用它们。

### 脚本

- `.gd`          – GDScript 文件（游戏逻辑、工具、测试）。
- `.cs`          – C# 脚本。
- `.tscn`        – 文本场景文件（关卡、预制件、UI）。
- `.escn`        – 从 DCC 工具或中间流水线导出的文本场景。

### 3D / 几何体

- `.blend`       – Blender 源场景和模型。
- `.fbx`         – 来自 DCC 工具的已绑定/动画网格。
- `.gltf` / `.glb` – 静态和动画资产的首选交换格式。
- `.obj`         – 旧版静态网格。

### 纹理与材质

- `.png`、`.jpg` – 通用纹理（反照率、遮罩、UI）。
- `.tga`、`.tif` – 高质量或线性纹理。
- 代理应遵循的常见命名模式：
  - `_albedo`、`_basecolor`、`_normal`、`_roughness`、`_metallic`、`_ao`。

### 音频

- `.wav`         – 源文件和高质量 SFX/VO。
- `.ogg`、`.mp3` – 压缩的游戏内音频和音乐。

### 着色器

- `.shader`      – Godot 着色器文件。
- `.gdshader`    – Godot 可视化着色器文件（文本表示形式）。

### 数据与配置

- `.json`、`.yml`、`.yaml` – 游戏数据、构建配置、流水线。
- `.cfg`、`.ini`           – 引擎或工具配置。

代理指南：

- 在任务中提及具体的扩展名（例如"重构 `player_controller.gd`"，
  "将 `art/characters/` 中所有 `.fbx` 转换为 `.glb`"）。
- 在提议变更时保留现有的命名约定和文件夹布局。
- 在相关时，于技能参数中使用 `source_extension`、`target_extension`、明确的文件名和 `source_path`。

## 需创建的文件

对于 Godot 3D 技能页面和示例，在相关处包含以下文件：

- `SKILL.md` — 必须包含带有 `name` 和 `description` 的 YAML frontmatter
- `README.md` — 简短的技能概述（可选）
- 场景：`.tscn`（文本场景文件）
- 脚本：`.gd`、`.cs`
- 3D 资产：`.glb`/`.gltf`、`.fbx`、`.blend`
- 纹理：`.png`、`.jpg`、`.tga`
- 着色器：`.shader`


---

## 1. 规划与任务管理

### `create_game_task`

为 3D 游戏团队创建一个新任务。

**参数**

- `title`（字符串，必填）– 简短、可操作的任务标题。
- `area`（字符串，必填）– 取值之一：`gameplay`、`level`、`art`、`tech`、`audio`、`ui`、`tools`。
- `project_id`（字符串，必填）– 内部项目标识符。
- `description`（字符串，可选）– 设计/技术细节、链接、验收标准。
- `priority`（字符串，可选）– `low`、`medium`、`high`、`blocker`。
- `due_date`（字符串，可选，ISO 8601）。
- `assignee`（字符串，可选）– 用户 id 或句柄。
- `labels`（字符串数组，可选）。

**行为**

- 在项目管理系统中创建一个任务。
- 返回 `task_id` 和规范的任务数据。

---

### `update_game_task`

更新一个游戏任务。

**参数**

- `task_id`（字符串，必填）。
- 以下任意项：`title`、`status`、`priority`、`due_date`、`assignee`、`labels`、`area`、`description`。

**行为**

- 应用部分更新。
- 返回更新后的任务摘要。

---

### `list_game_tasks`

列出符合筛选条件的任务。

**参数**

- `project_id`（字符串，必填）。
- `status`（字符串，可选）– 例如 `todo`、`in_progress`、`review`、`done`。
- `area`（字符串，可选）。
- `label`（字符串，可选）。
- `due_before`（字符串，可选，ISO）。
- `limit`（整数，可选，默认 50）。

**行为**

- 返回一个轻量级任务摘要数组，用于规划和状态报告。

---

### `plan_game_sprint`

为固定周期创建一个冲刺待办列表。

**参数**

- `project_id`（字符串，必填）。
- `duration_days`（整数，必填）。
- `goals`（字符串数组，必填）– 高层级冲刺目标。
- `capacity_notes`（字符串，可选）– 团队可用性、约束条件。

**行为**

- 创建一个冲刺对象，附加相关任务（或占位符），并返回 `sprint_id` 以及初始任务列表。

---

## 2. 构建与导出

假设引擎构建 workers 使用无头/CLI 导出（例如 Godot 4.x `--headless --export-release`）。

### `run_game_build`

在某个 worker 上触发一次游戏构建。

**参数**

- `project_id`（字符串，必填）。
- `branch`（字符串，必填）。
- `platform`（字符串，必填）– 例如 `windows`、`linux`、`mac`、`web`、`console_devkit`。
- `build_type`（字符串，必填）– `debug` 或 `release`。
- `build_preset`（字符串，可选）– 引擎导出预设名称或 CI 预设 id。
- `notes`（字符串，可选）– 变更日志的上下文。

**行为**

- 将一个构建作业入队。
- 返回 `build_id`。

---

### `check_game_build_status`

查询构建状态和日志。

**参数**

- `build_id`（字符串，必填）。

**行为**

- 返回：
  - `status`：`queued`、`running`、`failed`、`succeeded`。
  - `summary`：简短文本。
  - `log_excerpt`：最后 N 行。
  - `artifacts`：构件 id/URL 列表（安装程序、zip、符号等）。

---

### `publish_playtest_build`

将一个构建标记为可供游戏测试并分发。

**参数**

- `project_id`（字符串，必填）。
- `build_id`（字符串，必填）。
- `channel`（字符串，必填）– `internal`、`closed_beta`、`public_demo`。
- `notes`（字符串，可选）– 发布说明。

**行为**

- 将构建链接到所选渠道，发布通知，并返回分发信息。

---

## 3. 自动化测试与 QA

### `run_game_tests`

通过无头引擎或独立的测试框架运行自动化测试（单元/集成/端到端）。

**参数**

- `project_id`（字符串，必填）。
- `branch`（字符串，必填）。
- `suite`（字符串，必填）– `all`、`unit`、`integration`、`performance`、`smoke`。
- `target_platform`（字符串，可选）。

**行为**

- 在 workers 上将一个测试作业入队。
- 返回 `test_run_id`。

---

### `check_test_results`

获取一次测试运行的结果。

**参数**

- `test_run_id`（字符串，必填）。

**行为**

- 返回：
  - `status`：`queued`、`running`、`failed`、`passed`、`partial`。
  - `summary`：通过/失败数、关键指标。
  - `report_ids`：指向详细报告的链接（JUnit、HTML 等）。
  - `log_excerpt`：失败测试或堆栈跟踪的简短片段。

---

### `triage_game_bug`

将日志 + 复现步骤转化为可操作的工作。

**参数**

- `project_id`（字符串，必填）。
- `title`（字符串，必填）。
- `log_text`（字符串，必填）– 崩溃日志、堆栈跟踪、控制台输出。
- `repro_steps`（字符串，可选）。
- `severity`（字符串，必填）– `low`、`medium`、`high`、`blocker`。
- `build_id`（字符串，可选）。
- `area`（字符串，可选）。

**行为**

- 创建一个或多个任务（例如 `tech` + `art`），并在存在时将它们链接到构建和测试运行。
- 返回已创建的 `task_ids` 和一份分诊摘要。

---

## 4. 资产、关卡与性能

### `register_3d_asset`

将一个 3D 资产注册/导入到游戏流水线中。

**参数**

- `project_id`（字符串，必填）。
- `asset_name`（字符串，必填）。
- `source_path`（字符串，必填）– 例如 `art/characters/hero/hero_v03.fbx`。
- `category`（字符串，必填）– `environment`、`character`、`prop`、`fx`、`vehicle`、`weapon`。
- `source_extension`（字符串，必填）– 例如 `fbx`、`gltf`、`glb`、`blend`、`obj`。
- `target_extension`（字符串，可选）– 例如 `glb`、`tscn`。
- `usage_notes`（字符串，可选）。

**行为**

- 记录资产元数据和期望的转换。
- 可能在 workers 上触发导入/转换脚本。
- 返回 `asset_id`。

---

### `convert_asset_format`

在格式之间批量转换资产（例如 FBX → GLTF）。

**参数**

- `project_id`（字符串，必填）。
- `input_extension`（字符串，必填）。
- `output_extension`（字符串，必填）。
- `path_pattern`（字符串，必填）– Glob 或仓库路径模式（例如 `art/characters/**/*.fbx`）。
- `options`（对象，可选）– 工具特定的标志（缩放、轴向、动画导入等）。

**行为**

- 在 workers 上将转换作业入队。
- 返回 `conversion_job_id`，以及后续的状态/摘要。

---

### `analyze_scene_performance`

分析场景复杂度以指导优化。

**参数**

- `project_id`（字符串，必填）。
- `scene_path`（字符串，必填）– 引擎相对路径（例如 `res://scenes/levels/level_01.tscn`）。
- `platform`（字符串，可选）。

**行为**

- 运行一个 worker 作业来收集统计数据（绘制调用、网格/三角形计数、纹理使用情况）。
- 返回一个原始指标对象和一份汇总的"热点"列表。

---

### `bake_level_content`

通过自动化场景烘焙光照、探针、导航网格或类似的离线步骤。

**参数**

- `project_id`（字符串，必填）。
- `scene_path`（字符串，必填）。
- `bake_types`（字符串数组，必填）– 例如 `["light", "navmesh", "occlusion"]`。

**行为**

- 将一个烘焙作业入队，返回 `bake_id`，以及后续的状态/指标。

---

## 5. 设计与文档

### `generate_feature_spec`

生成并存储一份轻量级功能规格 / GDD 章节。

**参数**

- `project_id`（字符串，必填）。
- `feature_title`（字符串，必填）。
- `summary`（字符串，必填）– 设计师的描述。
- `constraints`（字符串，可选）– 平台、预算、截止日期。

**行为**

- 创建一份规格文档（模板：概述、机制、UX、技术说明、验收标准）。
- 可选地自动创建链接到此规格的 `create_game_task` 条目。
- 返回 `spec_id` 和任何已创建的 `task_ids`。

---

### `summarize_playtest_feedback`

将原始游戏测试笔记浓缩为洞见和任务。

**参数**

- `project_id`（字符串，必填）。
- `feedback_items`（字符串数组，必填）– 单条笔记或文档 id。
- `build_id`（字符串，可选）。
- `segment`（字符串，可选）– 玩家细分群体或测试类型。

**行为**

- 按主题对问题进行分组（操控、难度、UX、性能、bug）。
- 返回：
  - 关键问题和机会，
  - 建议的变更，
  - 可选地为关键问题自动创建 `task_ids`。

---

## 6. Git、CI 与协作

### `create_issue_from_game_task`

将一个任务镜像到 Git 托管平台。

**参数**

- `task_id`（字符串，必填）。
- `repo`（字符串，必填）。
- `labels`（字符串数组，可选）。
- `include_logs`（布尔值，可选，默认 false）。

**行为**

- 创建一个 issue/工单，并附带返回 tasking.tech 的链接以及相关的构建/测试信息。
- 返回 `issue_url` / `issue_id`。

---

### `summarize_pr_for_game_team`

为设计师、制作人和工程师总结一个 PR。

**参数**

- `repo`（字符串，必填）。
- `pr_number`（整数，必填）。
- `project_id`（字符串，可选）。

**行为**

- 通过后端获取 diff + 评论。
- 返回：
  - 变更概述，
  - 风险区域（涉及的系统、潜在回归），
  - 建议的测试场景，
  - 可选地链接到更新后的任务。

---

### `post_release_announcement`

向团队渠道（Discord、Slack 等）发送发布说明。

**参数**

- `project_id`（字符串，必填）。
- `build_id`（字符串，必填）。
- `channel_ids`（字符串数组，必填）。
- `audience`（字符串，可选）– `team`、`playtesters`、`public`。
- `extra_notes`（字符串，可选）。

**行为**

- 格式化并发布一则简短公告，附带指向构建 + 变更日志的链接。

---

## 7. 记忆与回顾

### `save_game_memory`

存储长期游戏上下文。

**参数**

- `project_id`（字符串，必填）。
- `summary`（字符串，必填）– 稳定的事实或决策。
- `category`（字符串，必填）– `goal`、`decision`、`pipeline`、`style`、`constraint`。

**行为**

- 写入语义记忆存储，以便在未来的会话中检索。

---

### `summarize_game_period`

总结某个时间窗口内的工作（例如"我们这周做了什么？"）。

**参数**

- `project_id`（字符串，必填）。
- `start_date`（字符串，必填，ISO）。
- `end_date`（字符串，必填，ISO）。

**行为**

- 汇总任务、构建、测试和游戏记忆。
- 返回一份按领域（gameplay、level、art、tech 等）分组的结构化摘要。

---

## 8. 代理使用指南

在使用这些技能时，代理应：

1. **先规划，再行动**  
   - 对于非简单请求，先列出一个简短计划，然后按顺序调用技能。

2. **积极自动化**  
   - 尽可能优先使用技能而非建议（创建任务、触发构建/测试、烘焙关卡、转换资产）。

3. **在涉及风险时让人参与决策**  
   - 用通俗语言解释构建/测试失败或资产问题，并提出具体的修复方案。

4. **将一切与项目关联**  
   - 始终提供 `project_id`，并尽可能链接任务/构建/测试/规格/资产。

5. **为重大决策使用记忆**  
   - 当确定重要的约束、目标或决策时，调用 `save_game_memory`，以使未来的对话保持一致。

---
