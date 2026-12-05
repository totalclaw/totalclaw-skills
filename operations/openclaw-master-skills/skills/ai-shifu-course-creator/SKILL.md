---
name: ai-shifu-course-creator
description: 通过涵盖切分、编排、生成、优化和部署的五阶段流水线，将原始课程素材转换为优化的、可运行的
  MarkdownFlow 教学脚本，并将其部署为实时课程。
description_en: "Convert raw course materials into optimized, runnable MarkdownFlow teaching scripts and deploy them as live courses through a five-phase pipeline covering segmentation, orchestration, generation, optimization, and deployment."
description_ar: "حوّل مواد الدورة الخام إلى نصوص تعليمية MarkdownFlow محسّنة وقابلة للتشغيل، وانشرها كدورات مباشرة عبر خط أنابيب من خمس مراحل يغطي التقسيم والتنسيق والتوليد والتحسين والنشر."
description_ms: "Menukar bahan kursus mentah kepada skrip pengajaran MarkdownFlow yang dioptimumkan dan boleh dijalankan melalui saluran paip lima fasa yang merangkumi pembahagian, orkestrasi, penjanaan, pengoptimuman dan pelancaran, serta melancarkannya sebagai kursus langsung."
description_vi: "Chuyển đổi tài liệu khóa học thô thành các script giảng dạy MarkdownFlow đã tối ưu, có thể chạy được và triển khai chúng thành khóa học trực tiếp qua quy trình năm giai đoạn gồm phân đoạn, điều phối, tạo, tối ưu hóa và triển khai."
---

# Course Creator

Convert raw course material into runnable, optimized MarkdownFlow lesson scripts and deploy them as live AI-Shifu courses.

## Execution Modes

- Standard mode (default): Input quality is sufficient; run requested phases in full.
- Fallback mode: Input is incomplete or low quality; produce coarse outputs, mark uncertainty, and provide focused rerun hints.

## Language Resolution Policy

See `references/language-resolution.md` for the full policy.

Resolve target language with this strict priority:
1. `explicit_output_language_request`
2. `target_language_parameter`
3. `session_language_preference`
4. `prompt_language_detection`
5. `source_material_dominant_language`
6. `default_fallback_language` (`en-US`)

## Authoring Control Inputs

Use these optional controls across all phases:

- `course_profile` (json): audience level, prerequisite level, lesson duration target, lesson count target, and assessment mode.
- `delivery_constraints` (json): interaction density, platform limits, must-cover topics, avoid topics, and non-negotiable source fragments.

See `references/input-contract.md` for recommended object shapes.

## Output Boundary

- Final outputs are learner-facing teaching content only.
- Authoring rules, pipeline notes, and process instructions stay in skill docs and references, not in lesson outputs.
- Internal design notes may appear only in HTML comments when needed.

## Pipeline Overview

```
Phase 1: Segmentation → Phase 2: Orchestration → Phase 3: Generation → Phase 4: Optimization → Phase 5: Deployment
```

## Usage Paths

### Path A: End-to-End

Run all five phases from raw material to a live deployed course.

1. Phase 1: Segment raw material into semantic units.
2. Phase 2: Orchestrate lesson boundaries and generate scripts.
3. Phase 3: Generate per-lesson MarkdownFlow scripts (called internally by Phase 2).
4. Phase 4: Audit and optimize final scripts.
5. Phase 5: Build, import, and publish to the AI-Shifu platform.

### Path B: Author Only

Run Phase 1–4 to produce optimized MDF scripts without deploying. Sub-paths:
- **Segment only**: Phase 1 alone for structured segments and manual review.
- **Generate only**: Phase 3 alone on pre-existing segments to produce lesson scripts.
- **Optimize only**: Phase 4 alone to audit and improve existing MarkdownFlow scripts.

### Path C: Deploy Only

Run Phase 5 alone to deploy pre-existing MDF files to the AI-Shifu platform.

### Path D: Manage Existing

Use Phase 5 management commands (list, show, update, rename, reorder, delete, publish, archive) on courses already on the platform.

---

## Phase 1: Segmentation

Turn messy course source material into a reliable intermediate structure for downstream lesson generation.

### Workflow

1. Remove filler language and duplicated phrasing without changing meaning.
2. Mark immutable blocks: code, images, and tables.
3. Segment by semantic continuity instead of headings alone.
4. Propose lesson boundaries with one core question per lesson.
5. Return source-linked structured segments.

### Segment Schema

Each segment includes:
- `segment_id`
- `segment_type` (`concept`, `example`, `code`, `image`, `exercise`, `transition`)
- `core_point`
- `preserve_block` (`yes` or `no`)
- `source_span`

### Transfer Signals

Capture these fields for downstream teaching quality:
- `learner_hook`: statements that can trigger learner reflection.
- `evidence_type`: one of history, phenomenon, data, mechanism, or conclusion.
- `visual_cue`: fragments suited for SVG/HTML visual support.
- `concept_conflict`: candidate idea conflicts for cognitive contrast.
- `boundary_cue`: clues for validity boundaries.
- `action_cue`: clues that can become immediate or staged actions.
- `density_cue`: high-information chunks that should not be diluted.
- `quote_cue`: original wording worth preserving.
- `visual_text_pair_cue`: clues for "visual first, explanation second" blocks.
- `interaction_intent_cue`: intent labels such as diagnose, branch, calibrate, compare.
- `compare_cue`: candidate prompts for before/after comparison.

### Phase 1 Outputs

- Ordered segment list.
- Lesson boundary candidates.
- One core question per lesson.
- Preservation block index.
- Full transfer-signal package.

See `references/segmentation-rules.md`.

### Phase 1 Validation

- Segment output covers all valid source spans in traceable order.
- Code/image/table blocks keep original placement and format.
- Every lesson candidate resolves to one core question.
- Transfer-signal fields are complete and usable downstream.
- Cleanup does not alter key facts or terminology.

---

## Phase 2: Orchestration

Convert raw course material into runnable lesson-level MarkdownFlow scripts by coordinating segmentation and generation.

### Workflow

1. Normalize source ordering and merge input material.
2. Run Phase 1 for cleanup and semantic segmentation.
3. Generate lesson-cut candidates with one core question each.
4. Run Phase 3 for lesson-level MarkdownFlow scripts.
5. Build course index and global variable table.
6. Recompute only failed lessons through strict gating.

### Mandatory Gates

All gates must pass:
- Code blocks are preserved character-by-character.
- Image links and relative placement are preserved.
- Each lesson resolves one core question.
- Each lesson contains at least one valid MarkdownFlow interaction, max five interactions total.
- Each lesson includes a minimum teaching loop: setup, explanation, interaction, close.
- Lesson language is learner-facing, not pipeline narration.
- Each lesson includes at least one deepening interaction (calibration, boundary check, or counterintuitive prompt).
- Action tasks are either immediately executable or explicitly linked to later modules.
- Variable naming is consistent and traceable.
- No unresolved placeholder variables in learner-facing text.
- Do not wrap full lessons in deterministic blocks (`=== ===` or `!=== !===`).
- Deterministic blocks are reserved for legally or operationally fixed statements only.
- If an image must remain unchanged, use single-line deterministic syntax per image.
- Use `---` between instructional blocks to keep pacing readable.
- Every variable collection step must produce immediate feedback and downstream effect.
- Core knowledge points require visual + textual explanation together.
- Consecutive variable collection cannot exceed three variables.
- Do not recollect the same variable unless explicitly marked as staged comparison.
- Never reference uncollected variables.
- Interaction prompts must be concrete and directly answerable.
- Avoid repetitive interaction semantics across lessons unless comparison intent is explicit.
- `*_viewpoint_check` interactions must branch by option and drive different next steps.
- Every interaction variable must create visible downstream impact.

### Rerun Rules

- Recompute only impacted lessons.
- Recompute dependency-linked lessons when shared variables change.
- Recompute full course only when global source order changes.

### Failure Handling

When source quality is weak:
- Deliver coarse lesson drafts first.
- Mark uncertain spans explicitly.
- Continue with best-effort generation instead of stopping.

### Phase 2 Outputs

- Lesson MarkdownFlow scripts (one file per lesson).
- Course index (lesson id, title, core question, source mapping).
- Global variable table (definition, use, cross-lesson references).

See `references/output-contract.md` and `references/preservation-rules.md`.

### Phase 2 Validation

- Lesson scripts, course index, and variable table are all present.
- Code/image preservation is exact and position-safe.
- One-core-question and interaction cap rules are satisfied per lesson.
- No unresolved variables or no-op interactions remain.
- Fallback outputs include explicit uncertainty markers and rerun hints.

---

## Phase 3: Generation

Generate runnable MarkdownFlow scripts for each lesson.

### Teaching Pattern Baseline

Use these defaults unless lesson content requires a justified variation:

1. Learner-facing language only.
2. Variable collection is distributed, not front-loaded.
3. Build evidence chain from observation to mechanism to conclusion.
4. Use visual-first explanation for abstract concepts, then textual interpretation.
5. Every collected variable must immediately affect downstream content.
6. Include at least one deepening interaction (calibration, boundary check, or misconception correction).
7. Include at least one reusable deliverable.
8. Action steps must be immediately executable or explicitly staged for downstream lessons.
9. Use carryover statements only if cross-lesson dependency is allowed.
10. Avoid exposing internal authoring terms in learner-facing text.
11. Keep interaction prompts concrete and answerable.
12. `*_viewpoint_check` prompts must branch with distinct feedback paths.
13. Repeated interaction patterns are allowed only when framed as staged comparison.

See `references/teaching-patterns.md` and `references/cognitive-techniques.md`.

### Single-Lesson Generation Strategy

Required anchors:
1. Opening objective plus visual cover.
2. Evidence-chain explanation.
3. At least one effective interaction with visible downstream effect.
4. At least one reusable deliverable.
5. Lesson close with summary or decision checkpoint.

Optional modules:
- Viewpoint calibration.
- Misconception correction.
- Dual deliverables (understanding + action).
- Cross-lesson bridge sentence.
- Additional visual-text reinforcement blocks.

### Variable Strategy

- Prefer at most one variable collection per module.
- Max five interactions per lesson (recommended three to four).
- No more than three consecutive variable collections before feedback.
- Reuse global variables when possible; add lesson-local variables only when required.
- Every variable must have downstream utility (branching, depth control, or deliverable variation).
- No unresolved placeholders in learner-facing text.
- Do not recollect the same variable unless explicitly marked as staged comparison.
- Prevent semantic duplicates even when variable names differ.

### Visual-Text Coordination

- Include an SVG cover in each lesson by default.
- Every core concept must include at least one visual-plus-explanation pair.
- Visuals compress structure; text explains mechanism, limits, and pitfalls.
- Replace unstable source images with generated SVG/HTML visuals when needed.

### Interaction Design

- Use no more than one `viewpoint_check` in a lesson unless justified.
- Each `viewpoint_check` must trigger a concrete next action.
- If using a "restate-boundary-counterintuitive" pattern, branch by option with distinct content.

### Phase 3 Outputs

Return per lesson:
- `lesson_id`
- `lesson_title`
- `mdf_script`
- `used_variables`
- `depends_on_lessons`

See `references/lesson-template.md`.

### Phase 3 Validation

- Minimum teaching loop exists (setup, explanation, interaction, close).
- Interaction outcomes visibly alter downstream content.
- Variable safety rules pass (collect before reference, no duplicate recollection).
- Core concepts satisfy visual-plus-text coordination.
- Script remains valid and runnable MarkdownFlow.

---

## Phase 4: Optimization

Audit and improve existing MarkdownFlow teaching prompts. This phase is not for writing from scratch.

### When to Use

- Gap analysis against source material.
- Script quality upgrades without full rewrites.
- Consistent chapter style with lower runtime failure risk.

### Core Method

1. Start with a low-friction entry point (cover visual + one light interaction).
2. Ensure interactions change downstream logic.
3. Keep structure content-driven, not template-driven.
4. Build evidence chain: observation/history -> mechanism/data -> conclusion.
5. Use visuals for abstract structure and text for mechanism + boundaries.
6. Add viewpoint calibration with branching feedback.
7. Include concrete correction actions for major misconceptions.
8. Keep deliverables executable and reusable.
9. Stabilize syntax and variable usage.

See `references/optimization-methodology.md`.

### High-Standard Constraints

- Separate knowledge blocks with `---`.
- Include a lesson cover visual by default.
- Keep max interactions per lesson at five (recommended three to four).
- Place interactions at decision points, not only at lesson start.
- Every interaction must trigger immediate feedback plus downstream effect.
- Limit consecutive variable collection to three.
- No uncollected variables in learner-facing text.
- Spread global variable collection across lessons.
- Do not recollect the same variable unless marked as staged comparison.
- Treat semantic duplicates as duplicates even if variable names differ.
- Use stable input syntax: `?[%{{var}}...prompt]`.
- Keep ending structure lesson-appropriate; interactive endings are optional.
- Every core concept needs visual-plus-text explanation.
- Avoid internal authoring terms in learner-facing copy.
- Keep prompts concrete and answerable.
- `*_viewpoint_check` interactions must branch by option.
- Preserve source information density; do not trade substance for fluency.

### Optimization Workflow

1. Define scope (single lesson vs full course).
2. Build coverage matrix: source points -> script coverage.
3. Label issue classes:
   - `coverage_gap`
   - `meaning_shift`
   - `explanation_clarity`
   - `interaction_no_branching`
   - `visual_constraints_missing`
   - `variable_or_syntax_risk`
4. Apply smallest safe edits first.
5. Run checklist validation before final output.
6. Re-check visual-text pairing for every core concept.
7. Re-check variable lifecycle (collection, reference timing, reuse).
8. Re-check semantic duplication in interaction prompts.
9. Re-check viewpoint branching and downstream action coupling.

See `references/review-checklist.md`.

### Required Output Style

- Present conclusion and risk level first.
- Then provide grouped change list by issue class.
- Use file-level references for traceability.
- If duplicate script versions exist, declare the authoritative one.
- If cross-lesson dependency is disallowed, remove dependency text and unbound carryover variables.

### Common Failure Patterns

- Structural edits without content-depth recovery.
- Over-abstraction that drifts from source meaning.
- Hidden cross-lesson variables causing runtime failures.
- Vague prompts that models cannot execute reliably.
- Viewpoint options that still return identical feedback.
- Repeated semantic questions with different variable names.
- Visual tasks without explanatory text.
- Rigid template consistency at the cost of lesson specificity.

### Phase 4 Validation

- Conclusion and risk level are presented first.
- All issue classes are fully audited.
- `viewpoint_check` interactions branch and trigger distinct next actions.
- Uncollected variable references and semantic duplicate interactions are removed.
- Output remains runnable with no loss of source information density.

---

## Phase 5: Deployment

Deploy optimized MDF lesson scripts to the AI-Shifu platform as live courses.

### Prerequisites

- Python 3 with `requests` and `python-dotenv` packages installed.
- CLI script: `{skillDir}/scripts/shifu-cli.py`

### Authentication

See `references/cli-reference.md` for the full login flow.

When no valid token is available, guide the user through the login process:
1. Ask the user to choose their region (China mainland / non-China-mainland).
2. For China mainland: use the SMS login flow via `shifu-cli.py login`.
3. For non-China-mainland: instruct the user to log in manually and set `SHIFU_TOKEN` in `{skillDir}/.env`.

Always use CLI commands. Never make raw HTTP/API calls directly.

### Course Directory

MDF lesson scripts must be organized in a course directory before deployment. See `references/course-directory-spec.md` for the full specification.

When continuing from Phase 4 (Path A), write optimized scripts into the course directory structure automatically.

### CLI Quick Reference

Core deployment commands:

```bash
build --course-dir ./course-a/                          # Build shifu-import.json (offline)
import --new --json-file ./course-a/shifu-import.json   # Import as new course
publish <shifu_bid>                                      # Make course live
show <shifu_bid>                                         # Verify course structure
```

See `references/cli-reference.md` for the complete command reference and `references/import-json-format.md` for the JSON schema.

### Deployment Workflow

**From pipeline (Path A continuation):**
1. Write Phase 4 outputs into the course directory (`lessons/`, `README.md`, `system-prompt.md`, optional `structure.json`).
2. Run `build --course-dir <dir>` to generate `shifu-import.json`.
3. Run `import --new --json-file <dir>/shifu-import.json` to create the course.
4. Run `publish <shifu_bid>` to make it live.
5. Verify via platform URL.

**Standalone deployment (Path C):**
1. Ensure course directory is ready with MDF files.
2. Run `build`, `import`, `publish` as above.

### Common Management

Use these commands for ongoing course operations (Path D):

```bash
list                                                   # List all courses
show <shifu_bid>                                       # Show course outline
update-meta <shifu_bid> --name "..." --description "..."
update-lesson <shifu_bid> <outline_bid> --mdf-file updated.md
rename-lesson <shifu_bid> <outline_bid> --name "New Name"
reorder <shifu_bid> --order bid1,bid2,bid3
delete-lesson <shifu_bid> <outline_bid>
publish <shifu_bid>
archive <shifu_bid>
```

### Verification

After any deployment or management operation, verify the result:
1. Admin console: `https://app.ai-shifu.cn/shifu/<shifu_bid>` (cn) or `https://app.ai-shifu.com/shifu/<shifu_bid>` (global)
2. Preview: `https://app.ai-shifu.cn/c/<shifu_bid>?preview=true`
3. Check each lesson's MDF content, variable collection, and interaction logic.

### Phase 5 Validation

- Import completes without errors.
- Course is accessible via platform URL.
- Lesson count and structure match the source directory.
- Published course is reachable in preview mode.

---

## MarkdownFlow Syntax (Required)

See `references/markdownflow-spec.md` for the quick reference.

1. Variables:
   - Use `{{var_name}}` for references.
   - Variable names cannot contain spaces.
   - Undefined variables default to `"UNKNOWN"`.

2. Interactions:
   - Single-select: `?[%{{var}} Option A | Option B | Option C]`
   - Multi-select: `?[%{{var}} Option A || Option B || Option C]`
   - Input: `?[%{{var}} ... enter your answer]`
   - Button + input: `?[%{{var}} Option A | Option B | ...Other, please specify]`

3. Segments:
   - Use `---` between segments.
   - Each segment should serve one clear instructional objective.

4. Deterministic output:
   - Single-line fixed text: `===fixed text===`
   - Multi-line fixed text:
   ```md
   !===
   Line 1
   Line 2
   !===
   ```

5. Authoring principle:
   - Script text should guide generation behavior.
   - Do not output full polished learner prose as fixed text.
   - Never lock full lesson bodies inside deterministic blocks.
   - For fixed images, use one deterministic line per image.
   - After each interaction, restate learner selection and reflect it in downstream content.
   - For input prompts, include example phrasing to reduce blank responses.
   - Use stable input syntax: `?[%{{var}}...prompt]`.

## Shared Constraints

### Preservation Rules

See `references/preservation-rules.md`.

Must preserve:
- Code content and fence language.
- Image URLs, alt text, and relative placement.
- Domain terms and factual statements.

Can normalize:
- Speech filler.
- Sentence breaks and punctuation.
- Redundant transitions.

### Variable Rules

- Collect before reference; never use uncollected variables.
- No more than three consecutive variable collections before feedback.
- Max five interactions per lesson (recommended three to four).
- Every variable must produce downstream utility.
- No unresolved placeholders in learner-facing text.
- Do not recollect the same variable unless explicitly marked as staged comparison.
- Prevent semantic duplicates even when variable names differ.
- Reuse global variables when possible.

### Interaction Rules

- Each lesson includes at least one deepening interaction (calibration, boundary check, or misconception correction).
- Interaction prompts must be concrete and directly answerable.
- `*_viewpoint_check` interactions must branch by option and drive different next steps.
- Avoid repetitive interaction semantics across lessons unless comparison intent is explicit.
- Every interaction variable must create visible downstream impact.

## Validation Checkpoints

### Phase 1 (Segmentation)
- Source span traceability and immutable block preservation.
- One core question per lesson candidate.

### Phase 2 (Orchestration)
- All mandatory gates pass.
- Course index, variable table, and lesson scripts are complete.

### Phase 3 (Generation)
- Teaching loop, variable safety, visual-text coordination.
- Script is valid runnable MarkdownFlow.

### Phase 4 (Optimization)
- All issue classes audited.
- Interaction branching and variable lifecycle validated.
- No loss of source information density.

### Phase 5 (Deployment)
- Import completes without errors.
- Course is accessible and lesson structure matches source.
- Published course is reachable in preview mode.

## Report Template

See `references/report-template.md`.

## Examples

- `examples/pipeline-full.md`
- `examples/segmentation-only.md`
- `examples/generation-only.md`
- `examples/optimization-only.md`
- `examples/fallback-mode.md`
- `examples/end-to-end-deploy.md`
- `examples/deploy-only.md`

---

## 中文说明

# 课程创作器（Course Creator）

将原始课程素材转换为可运行、已优化的 MarkdownFlow 课时脚本，并将其部署为实时的 AI-Shifu 课程。

## 执行模式

- 标准模式（默认）：输入质量足够；完整运行所请求的各阶段。
- 降级模式：输入不完整或质量较低；产出粗略输出，标记不确定之处，并提供有针对性的重跑提示。

## 语言判定策略

完整策略参见 `references/language-resolution.md`。

按以下严格优先级判定目标语言：
1. `explicit_output_language_request`
2. `target_language_parameter`
3. `session_language_preference`
4. `prompt_language_detection`
5. `source_material_dominant_language`
6. `default_fallback_language`（`en-US`）

## 创作控制输入

在所有阶段中使用以下可选控制项：

- `course_profile`（json）：受众水平、先修水平、课时时长目标、课时数量目标和测评模式。
- `delivery_constraints`（json）：交互密度、平台限制、必讲主题、回避主题，以及不可更改的源片段。

推荐的对象结构参见 `references/input-contract.md`。

## 输出边界

- 最终输出仅为面向学习者的教学内容。
- 创作规则、流水线注释和流程说明保留在技能文档与参考资料中，不出现在课时输出里。
- 内部设计注释仅在需要时以 HTML 注释形式出现。

## 流水线概览

```
Phase 1: Segmentation → Phase 2: Orchestration → Phase 3: Generation → Phase 4: Optimization → Phase 5: Deployment
```

## 使用路径

### 路径 A：端到端

运行全部五个阶段，从原始素材一直到实时部署的课程。

1. 阶段 1：将原始素材切分为语义单元。
2. 阶段 2：编排课时边界并生成脚本。
3. 阶段 3：生成每个课时的 MarkdownFlow 脚本（由阶段 2 内部调用）。
4. 阶段 4：审核并优化最终脚本。
5. 阶段 5：构建、导入并发布到 AI-Shifu 平台。

### 路径 B：仅创作

运行阶段 1–4 以产出优化的 MDF 脚本，但不部署。子路径：
- **仅切分**：单独运行阶段 1，得到结构化片段供人工审阅。
- **仅生成**：在已有片段上单独运行阶段 3，产出课时脚本。
- **仅优化**：单独运行阶段 4，审核并改进现有的 MarkdownFlow 脚本。

### 路径 C：仅部署

单独运行阶段 5，将已有的 MDF 文件部署到 AI-Shifu 平台。

### 路径 D：管理现有

对平台上已有的课程使用阶段 5 的管理命令（list、show、update、rename、reorder、delete、publish、archive）。

---

## 阶段 1：切分（Segmentation）

将杂乱的课程源素材转化为可靠的中间结构，供下游课时生成使用。

### 工作流

1. 在不改变含义的前提下，去除填充语和重复表述。
2. 标记不可变块：代码、图片和表格。
3. 按语义连贯性切分，而非仅依据标题。
4. 提出课时边界，每个课时配一个核心问题。
5. 返回与源关联的结构化片段。

### 片段 Schema

每个片段包含：
- `segment_id`
- `segment_type`（`concept`、`example`、`code`、`image`、`exercise`、`transition`）
- `core_point`
- `preserve_block`（`yes` 或 `no`）
- `source_span`

### 迁移信号

为下游教学质量捕获以下字段：
- `learner_hook`：能触发学习者反思的陈述。
- `evidence_type`：history、phenomenon、data、mechanism 或 conclusion 之一。
- `visual_cue`：适合 SVG/HTML 视觉支持的片段。
- `concept_conflict`：用于认知对比的候选观点冲突。
- `boundary_cue`：有效性边界的线索。
- `action_cue`：可转化为即时或分阶段行动的线索。
- `density_cue`：不应被稀释的高信息密度块。
- `quote_cue`：值得保留的原始措辞。
- `visual_text_pair_cue`："先视觉、后解释"块的线索。
- `interaction_intent_cue`：意图标签，如 diagnose、branch、calibrate、compare。
- `compare_cue`：前后对比的候选提示词。

### 阶段 1 输出

- 有序片段列表。
- 课时边界候选。
- 每个课时一个核心问题。
- 保留块索引。
- 完整的迁移信号包。

参见 `references/segmentation-rules.md`。

### 阶段 1 校验

- 片段输出以可追溯的顺序覆盖所有有效的源跨度。
- 代码/图片/表格块保持原有位置和格式。
- 每个课时候选都对应一个核心问题。
- 迁移信号字段完整且下游可用。
- 清理不改变关键事实或术语。

---

## 阶段 2：编排（Orchestration）

通过协调切分与生成，将原始课程素材转换为可运行的课时级 MarkdownFlow 脚本。

### 工作流

1. 规范化源顺序并合并输入素材。
2. 运行阶段 1 进行清理和语义切分。
3. 生成课时切分候选，每个配一个核心问题。
4. 运行阶段 3 生成课时级 MarkdownFlow 脚本。
5. 构建课程索引和全局变量表。
6. 通过严格门控仅重算失败的课时。

### 强制门控

所有门控必须通过：
- 代码块逐字符保留。
- 图片链接和相对位置保留。
- 每个课时解决一个核心问题。
- 每个课时至少包含一个有效的 MarkdownFlow 交互，总计最多五个交互。
- 每个课时包含最小教学闭环：铺垫、讲解、交互、收尾。
- 课时语言面向学习者，而非流水线旁白。
- 每个课时至少包含一个深化交互（校准、边界检查或反直觉提示）。
- 行动任务要么可立即执行，要么明确关联到后续模块。
- 变量命名一致且可追溯。
- 面向学习者的文本中无未解析的占位变量。
- 不要将整个课时包裹在确定性块中（`=== ===` 或 `!=== !===`）。
- 确定性块仅保留给法律或操作上固定的陈述。
- 如果某张图片必须保持不变，对每张图片使用单行确定性语法。
- 在教学块之间使用 `---` 以保持节奏可读。
- 每个变量收集步骤必须产生即时反馈和下游影响。
- 核心知识点需要视觉 + 文本解释相结合。
- 连续变量收集不得超过三个变量。
- 不要重复收集同一变量，除非明确标记为分阶段对比。
- 绝不引用未收集的变量。
- 交互提示必须具体且可直接作答。
- 避免课时之间交互语义重复，除非对比意图明确。
- `*_viewpoint_check` 交互必须按选项分支并驱动不同的后续步骤。
- 每个交互变量都必须产生可见的下游影响。

### 重跑规则

- 仅重算受影响的课时。
- 当共享变量变化时，重算依赖关联的课时。
- 仅当全局源顺序变化时，才重算整门课程。

### 失败处理

当源质量较弱时：
- 先交付粗略的课时草稿。
- 明确标记不确定的跨度。
- 以尽力而为的方式继续生成，而非停止。

### 阶段 2 输出

- 课时 MarkdownFlow 脚本（每课时一个文件）。
- 课程索引（课时 id、标题、核心问题、源映射）。
- 全局变量表（定义、使用、跨课时引用）。

参见 `references/output-contract.md` 和 `references/preservation-rules.md`。

### 阶段 2 校验

- 课时脚本、课程索引和变量表全部齐备。
- 代码/图片保留精确且位置安全。
- 每个课时满足单核心问题与交互上限规则。
- 不存在未解析变量或空操作交互。
- 降级输出包含明确的不确定性标记和重跑提示。

---

## 阶段 3：生成（Generation）

为每个课时生成可运行的 MarkdownFlow 脚本。

### 教学模式基线

除非课时内容需要有理由的变体，否则使用以下默认设置：

1. 仅使用面向学习者的语言。
2. 变量收集分散进行，不要前置集中。
3. 构建从观察到机制再到结论的证据链。
4. 对抽象概念采用先视觉后文本的讲解。
5. 每个收集的变量都必须立即影响下游内容。
6. 至少包含一个深化交互（校准、边界检查或误区纠正）。
7. 至少包含一个可复用的交付物。
8. 行动步骤必须可立即执行，或明确分阶段安排到下游课时。
9. 仅当允许跨课时依赖时，才使用承接陈述。
10. 避免在面向学习者的文本中暴露内部创作术语。
11. 保持交互提示具体且可作答。
12. `*_viewpoint_check` 提示必须以不同的反馈路径分支。
13. 仅当作为分阶段对比呈现时，才允许重复的交互模式。

参见 `references/teaching-patterns.md` 和 `references/cognitive-techniques.md`。

### 单课时生成策略

必需锚点：
1. 开篇目标加视觉封面。
2. 证据链讲解。
3. 至少一个具有可见下游效果的有效交互。
4. 至少一个可复用的交付物。
5. 以总结或决策检查点收尾课时。

可选模块：
- 观点校准。
- 误区纠正。
- 双交付物（理解 + 行动）。
- 跨课时衔接句。
- 额外的视觉-文本强化块。

### 变量策略

- 每个模块最多收集一个变量为佳。
- 每个课时最多五个交互（推荐三到四个）。
- 反馈之前连续变量收集不超过三个。
- 尽可能复用全局变量；仅在必要时添加课时局部变量。
- 每个变量都必须具备下游用途（分支、深度控制或交付物变体）。
- 面向学习者的文本中无未解析占位符。
- 不要重复收集同一变量，除非明确标记为分阶段对比。
- 即使变量名不同，也要防止语义重复。

### 视觉-文本协调

- 默认在每个课时中包含一个 SVG 封面。
- 每个核心概念必须至少包含一组视觉加解释配对。
- 视觉压缩结构；文本解释机制、边界和陷阱。
- 必要时用生成的 SVG/HTML 视觉替换不稳定的源图片。

### 交互设计

- 除非有理由，每个课时使用不超过一个 `viewpoint_check`。
- 每个 `viewpoint_check` 必须触发一个具体的后续行动。
- 如果使用"复述-边界-反直觉"模式，按选项分支并配以不同内容。

### 阶段 3 输出

每个课时返回：
- `lesson_id`
- `lesson_title`
- `mdf_script`
- `used_variables`
- `depends_on_lessons`

参见 `references/lesson-template.md`。

### 阶段 3 校验

- 存在最小教学闭环（铺垫、讲解、交互、收尾）。
- 交互结果可见地改变下游内容。
- 变量安全规则通过（先收集后引用、无重复收集）。
- 核心概念满足视觉加文本协调。
- 脚本保持为有效且可运行的 MarkdownFlow。

---

## 阶段 4：优化（Optimization）

审核并改进现有的 MarkdownFlow 教学提示词。本阶段不用于从零撰写。

### 何时使用

- 针对源素材的差距分析。
- 在不全面重写的情况下提升脚本质量。
- 保持章节风格一致并降低运行时失败风险。

### 核心方法

1. 从低摩擦切入点开始（封面视觉 + 一个轻量交互）。
2. 确保交互能改变下游逻辑。
3. 保持结构由内容驱动，而非由模板驱动。
4. 构建证据链：观察/历史 -> 机制/数据 -> 结论。
5. 用视觉表现抽象结构，用文本表现机制与边界。
6. 添加带分支反馈的观点校准。
7. 为重大误区提供具体的纠正行动。
8. 保持交付物可执行且可复用。
9. 稳定语法和变量使用。

参见 `references/optimization-methodology.md`。

### 高标准约束

- 用 `---` 分隔知识块。
- 默认包含课时封面视觉。
- 每个课时交互上限保持为五个（推荐三到四个）。
- 将交互置于决策点，而不仅在课时开头。
- 每个交互都必须触发即时反馈加下游影响。
- 连续变量收集限制为三个。
- 面向学习者的文本中无未收集变量。
- 将全局变量收集分散到各课时。
- 不要重复收集同一变量，除非标记为分阶段对比。
- 即使变量名不同，也将语义重复视为重复。
- 使用稳定的输入语法：`?[%{{var}}...prompt]`。
- 保持收尾结构与课时相称；交互式收尾为可选。
- 每个核心概念都需要视觉加文本解释。
- 避免在面向学习者的文案中使用内部创作术语。
- 保持提示词具体且可作答。
- `*_viewpoint_check` 交互必须按选项分支。
- 保留源信息密度；不要以牺牲实质换取流畅。

### 优化工作流

1. 界定范围（单课时与整门课程）。
2. 构建覆盖矩阵：源要点 -> 脚本覆盖。
3. 标注问题类别：
   - `coverage_gap`
   - `meaning_shift`
   - `explanation_clarity`
   - `interaction_no_branching`
   - `visual_constraints_missing`
   - `variable_or_syntax_risk`
4. 优先应用最小的安全编辑。
5. 在最终输出前运行清单校验。
6. 为每个核心概念重新检查视觉-文本配对。
7. 重新检查变量生命周期（收集、引用时机、复用）。
8. 重新检查交互提示中的语义重复。
9. 重新检查观点分支与下游行动耦合。

参见 `references/review-checklist.md`。

### 必需的输出风格

- 先呈现结论和风险等级。
- 然后按问题类别提供分组的变更列表。
- 使用文件级引用以便追溯。
- 如果存在重复的脚本版本，声明权威版本。
- 如果不允许跨课时依赖，移除依赖文本和未绑定的承接变量。

### 常见失败模式

- 只做结构编辑而未恢复内容深度。
- 过度抽象导致偏离源含义。
- 隐藏的跨课时变量导致运行时失败。
- 模糊的提示词使模型无法可靠执行。
- 观点选项仍返回相同的反馈。
- 用不同变量名重复语义相同的问题。
- 视觉任务缺少解释文本。
- 以牺牲课时特异性为代价的僵化模板一致性。

### 阶段 4 校验

- 先呈现结论和风险等级。
- 所有问题类别都已完整审核。
- `viewpoint_check` 交互能分支并触发不同的后续行动。
- 移除了未收集变量引用和语义重复的交互。
- 输出保持可运行，且不损失源信息密度。

---

## 阶段 5：部署（Deployment）

将优化后的 MDF 课时脚本部署到 AI-Shifu 平台，作为实时课程。

### 前置要求

- 安装了 `requests` 和 `python-dotenv` 包的 Python 3。
- CLI 脚本：`{skillDir}/scripts/shifu-cli.py`

### 认证

完整的登录流程参见 `references/cli-reference.md`。

当没有有效 token 时，引导用户完成登录流程：
1. 让用户选择所在区域（中国大陆 / 非中国大陆）。
2. 中国大陆：通过 `shifu-cli.py login` 使用短信登录流程。
3. 非中国大陆：指导用户手动登录，并在 `{skillDir}/.env` 中设置 `SHIFU_TOKEN`。

始终使用 CLI 命令。绝不直接发起原始 HTTP/API 调用。

### 课程目录

部署前必须将 MDF 课时脚本组织到课程目录中。完整规范参见 `references/course-directory-spec.md`。

当从阶段 4 继续（路径 A）时，自动将优化后的脚本写入课程目录结构。

### CLI 快速参考

核心部署命令：

```bash
build --course-dir ./course-a/                          # Build shifu-import.json (offline)
import --new --json-file ./course-a/shifu-import.json   # Import as new course
publish <shifu_bid>                                      # Make course live
show <shifu_bid>                                         # Verify course structure
```

完整命令参考参见 `references/cli-reference.md`，JSON schema 参见 `references/import-json-format.md`。

### 部署工作流

**从流水线（路径 A 续）：**
1. 将阶段 4 输出写入课程目录（`lessons/`、`README.md`、`system-prompt.md`、可选 `structure.json`）。
2. 运行 `build --course-dir <dir>` 生成 `shifu-import.json`。
3. 运行 `import --new --json-file <dir>/shifu-import.json` 创建课程。
4. 运行 `publish <shifu_bid>` 使其上线。
5. 通过平台 URL 验证。

**独立部署（路径 C）：**
1. 确保课程目录已备好 MDF 文件。
2. 如上运行 `build`、`import`、`publish`。

### 常用管理

使用以下命令进行日常课程操作（路径 D）：

```bash
list                                                   # List all courses
show <shifu_bid>                                       # Show course outline
update-meta <shifu_bid> --name "..." --description "..."
update-lesson <shifu_bid> <outline_bid> --mdf-file updated.md
rename-lesson <shifu_bid> <outline_bid> --name "New Name"
reorder <shifu_bid> --order bid1,bid2,bid3
delete-lesson <shifu_bid> <outline_bid>
publish <shifu_bid>
archive <shifu_bid>
```

### 验证

在任何部署或管理操作后，验证结果：
1. 管理控制台：`https://app.ai-shifu.cn/shifu/<shifu_bid>`（cn）或 `https://app.ai-shifu.com/shifu/<shifu_bid>`（global）
2. 预览：`https://app.ai-shifu.cn/c/<shifu_bid>?preview=true`
3. 检查每个课时的 MDF 内容、变量收集和交互逻辑。

### 阶段 5 校验

- 导入无错误完成。
- 课程可通过平台 URL 访问。
- 课时数量和结构与源目录一致。
- 已发布课程在预览模式下可访问。

---

## MarkdownFlow 语法（必需）

快速参考参见 `references/markdownflow-spec.md`。

1. 变量：
   - 引用使用 `{{var_name}}`。
   - 变量名不能包含空格。
   - 未定义变量默认为 `"UNKNOWN"`。

2. 交互：
   - 单选：`?[%{{var}} Option A | Option B | Option C]`
   - 多选：`?[%{{var}} Option A || Option B || Option C]`
   - 输入：`?[%{{var}} ... enter your answer]`
   - 按钮 + 输入：`?[%{{var}} Option A | Option B | ...Other, please specify]`

3. 片段：
   - 片段之间使用 `---`。
   - 每个片段应服务于一个清晰的教学目标。

4. 确定性输出：
   - 单行固定文本：`===fixed text===`
   - 多行固定文本：
   ```md
   !===
   Line 1
   Line 2
   !===
   ```

5. 创作原则：
   - 脚本文本应引导生成行为。
   - 不要将完整润色好的学习者文案作为固定文本输出。
   - 绝不将整个课时正文锁定在确定性块内。
   - 对于固定图片，每张图片使用一行确定性语句。
   - 每次交互后，复述学习者的选择并在下游内容中反映它。
   - 对于输入提示，包含示例措辞以减少空白回复。
   - 使用稳定的输入语法：`?[%{{var}}...prompt]`。

## 共享约束

### 保留规则

参见 `references/preservation-rules.md`。

必须保留：
- 代码内容和围栏语言。
- 图片 URL、替代文本和相对位置。
- 领域术语和事实陈述。

可以规范化：
- 口语填充语。
- 断句和标点。
- 冗余过渡。

### 变量规则

- 先收集后引用；绝不使用未收集的变量。
- 反馈之前连续变量收集不超过三个。
- 每个课时最多五个交互（推荐三到四个）。
- 每个变量都必须产生下游用途。
- 面向学习者的文本中无未解析占位符。
- 不要重复收集同一变量，除非明确标记为分阶段对比。
- 即使变量名不同，也要防止语义重复。
- 尽可能复用全局变量。

### 交互规则

- 每个课时至少包含一个深化交互（校准、边界检查或误区纠正）。
- 交互提示必须具体且可直接作答。
- `*_viewpoint_check` 交互必须按选项分支并驱动不同的后续步骤。
- 避免课时之间交互语义重复，除非对比意图明确。
- 每个交互变量都必须产生可见的下游影响。

## 校验检查点

### 阶段 1（切分）
- 源跨度可追溯性和不可变块保留。
- 每个课时候选一个核心问题。

### 阶段 2（编排）
- 所有强制门控通过。
- 课程索引、变量表和课时脚本完整。

### 阶段 3（生成）
- 教学闭环、变量安全、视觉-文本协调。
- 脚本为有效可运行的 MarkdownFlow。

### 阶段 4（优化）
- 所有问题类别已审核。
- 交互分支和变量生命周期已校验。
- 不损失源信息密度。

### 阶段 5（部署）
- 导入无错误完成。
- 课程可访问且课时结构与源一致。
- 已发布课程在预览模式下可访问。

## 报告模板

参见 `references/report-template.md`。

## 示例

- `examples/pipeline-full.md`
- `examples/segmentation-only.md`
- `examples/generation-only.md`
- `examples/optimization-only.md`
- `examples/fallback-mode.md`
- `examples/end-to-end-deploy.md`
- `examples/deploy-only.md`
