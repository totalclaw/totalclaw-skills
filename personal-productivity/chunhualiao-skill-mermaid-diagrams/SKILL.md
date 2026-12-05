---
name: skill-mermaid-diagrams
description: |
  为技术内容生成一致的、基于模板的美人鱼图。支持 12 种图表类型（架构、流程图、序列、概念图、径向概念、时间线、比较、比较表、甘特图、思维导图、类图、状态图），具有自动模板选择、LLM 支持的内容生成、语法验证和错误处理。在创建技术插图、系统架构视觉效果、项目时间表、类图、状态机或需要统一样式的文档时使用。触发“美人鱼图”、“生成图”、“创建流程图”、“架构图”、“序列图”、“概念图”、“甘特图”、“思维导图”、“类图”、“UML 图”、“项目时间线”、“状态图”、“技术插图”。
description_en: >-
  Generate consistent, template-based Mermaid diagrams for technical content. Supports 12 diagram types (architecture, flowchart, sequence, concept, radial concept, timeline, comparison, comparison table, Gantt, mind map, class, state), with automatic template selection, LLM-powered content generation, syntax validation, and error handling. Use when creating technical illustrations, system architecture visuals, project timelines, class diagrams, state machines, or documentation that needs a unified style. Triggers: "Mermaid diagram," "generate diagram," "create flowchart," "architecture diagram," "sequence diagram," "concept diagram," "Gantt chart," "mind map," "class diagram," "UML diagram," "project timeline," "state diagram," "technical illustration."
description_ar: >-
  أنشئ مخططات Mermaid متسقة قائمة على القوالب للمحتوى التقني. يدعم 12 نوعًا من المخططات (البنية، المخطط الانسيابي، التسلسل، الخريطة المفاهيمية، الخريطة المفاهيمية الشعاعية، الجدول الزمني، المقارنة، جدول المقارنة، جانت، الخريطة الذهنية، مخطط الفئات، مخطط الحالة)، مع اختيار تلقائي للقوالب، توليد محتوى مدعوم بـ LLM، التحقق من الصياغة ومعالجة الأخطاء. يُستخدم عند إنشاء رسوم توضيحية تقنية، مرئيات بنية النظام، الجداول الزمنية للمشاريع، مخططات الفئات، آلات الحالة أو مستندات تتطلب نمطًا موحدًا. المحفزات "مخطط Mermaid"، "توليد مخطط"، "إنشاء مخطط انسيابي"، "مخطط البنية"، "مخطط التسلسل"، "الخريطة المفاهيمية"، "مخطط جانت"، "الخريطة الذهنية"، "مخطط الفئات"، "مخطط UML"، "الجدول الزمني للمشروع"، "مخطط الحالة"، "رسم توضيحي تقني".
description_ms: >-
  Hasilkan gambar rajah mermaid yang konsisten dan berasaskan templat untuk kandungan teknikal. Menyokong 12 jenis carta (seni bina, carta alir, jujukan, peta konsep, konsep jejari, garis masa, perbandingan, jadual perbandingan, gantt, peta minda, carta kelas, carta keadaan), dengan pemilihan templat automatik, penjanaan kandungan disokong LLM, pengesahan sintaks dan pengendalian ralat. Gunakan semasa mencipta ilustrasi teknikal, visual seni bina sistem, garis masa projek, carta kelas, mesin keadaan atau dokumen yang memerlukan gaya seragam. Pencetus "gambar rajah mermaid", "jana rajah", "cipta carta alir", "rajah seni bina", "rajah jujukan", "peta konsep", "carta gantt", "peta minda", "carta kelas", "rajah UML", "garis masa projek", "carta keadaan", "ilustrasi teknikal".
description_vi: >-
  Tạo sơ đồ Mermaid nhất quán dựa trên mẫu cho nội dung kỹ thuật. Hỗ trợ 12 loại biểu đồ (kiến trúc, lưu đồ, tuần tự, khái niệm, khái niệm hướng tâm, dòng thời gian, so sánh, bảng so sánh, Gantt, sơ đồ tư duy, sơ đồ lớp, sơ đồ trạng thái), với tự động chọn mẫu, tạo nội dung hỗ trợ LLM, xác thực cú pháp và xử lý lỗi. Sử dụng khi tạo minh họa kỹ thuật, hình ảnh kiến trúc hệ thống, dòng thời gian dự án, sơ đồ lớp, máy trạng thái hoặc tài liệu cần phong cách thống nhất. Kích hoạt "sơ đồ Mermaid", "tạo sơ đồ", "tạo lưu đồ", "sơ đồ kiến trúc", "sơ đồ tuần tự", "sơ đồ khái niệm", "sơ đồ Gantt", "sơ đồ tư duy", "sơ đồ lớp", "sơ đồ UML", "dòng thời gian dự án", "sơ đồ trạng thái", "minh họa kỹ thuật".

---

# Mermaid Diagrams

Generate professional, consistently-styled Mermaid diagrams for technical content with automatic template selection, content generation, and quality validation.

## Quick Start

**Subagent Pattern (Recommended):**

When user requests diagram generation, spawn a subagent:

```
Generate 3 Mermaid diagrams for /path/to/chapter-01.md and save to diagrams/chapter-01/
```

The subagent will:
1. Read chapter content
2. Select appropriate templates
3. Generate placeholder content
4. Create content.json
5. Run generation script
6. Validate output

**Manual Pattern:**

```bash
# 1. Create content.json (see assets/example-content.json)
# 2. Render diagrams
node scripts/generate.mjs --content content.json --out diagrams/chapter-01

# 3. Validate
node scripts/validate.mjs --dir diagrams/chapter-01
```

## Prerequisites

### Automated Installation (Recommended)

Run the installation script to automatically install and verify mermaid-cli:

```bash
cd $SKILL_DIR  # Path to skill-mermaid-diagrams directory
./scripts/install-deps.sh
```

The script will:
- Check Node.js version (>= 18.0.0 required)
- Install or upgrade mermaid-cli to latest version
- Verify installation and version compatibility
- Provide troubleshooting guidance if needed

### Manual Installation

Alternatively, install Mermaid CLI globally:

```bash
npm install -g @mermaid-js/mermaid-cli
```

Verify installation:

```bash
mmdc --version  # Should be >= 11.0.0
```

## Usage Patterns

### Subagent Workflow (Primary Pattern)

When a user requests diagram generation, spawn a subagent to handle the complete workflow:

```
Task: Generate 3 Mermaid diagrams for chapter 5

Steps:
1. Read $CONTENT_DIR/chapters/chapter-05.md
2. Analyze content and select 3 appropriate diagram templates from: architecture, flowchart, sequence, concept-map, timeline, comparison
3. For each selected template:
   - Read template from $SKILL_DIR/assets/
   - Extract placeholders ({{PLACEHOLDER_NAME}} format)
   - Generate concise labels (max 8 words each) based on chapter content
4. Create content.json with structure:
   {
     "chapter": "chapter-05.md",
     "diagrams": [
       {
         "template": "architecture",
         "placeholders": { "SYSTEM_NAME": "...", ... }
       },
       ...
     ]
   }
5. Save to $CONTENT_DIR/diagrams/chapter-05/content.json
6. Run: node $SKILL_DIR/scripts/generate.mjs --content content.json --out $CONTENT_DIR/diagrams/chapter-05
7. Validate: node $SKILL_DIR/scripts/validate.mjs --dir $CONTENT_DIR/diagrams/chapter-05
8. Report success with file count

Note: Replace $SKILL_DIR and $CONTENT_DIR with actual paths:
- SKILL_DIR: Path to skill-mermaid-diagrams directory
- CONTENT_DIR: Path to your content/project directory
```

### Manual Content Generation

If generating content.json manually:

```bash
# 1. Create content.json (see assets/example-content.json)
# 2. Render
cd $SKILL_DIR  # Path to skill-mermaid-diagrams directory
node scripts/generate.mjs \
  --content /path/to/content.json \
  --out /path/to/output

# 3. Validate
node scripts/validate.mjs --dir /path/to/output
```

**Parameters:**
- `--content` / `-c`: Content JSON file (required)
- `--out` / `-o`: Output directory (default: `./diagrams`)

### Validate All Generated Diagrams

```bash
for dir in diagrams/chapter-*/; do
  node scripts/validate.mjs --dir "$dir"
done
```

## Available Templates

The skill includes 12 professionally-themed templates with consistent color schemes:

1. **architecture.mmd** - System architecture, component diagrams, tool integration
   - Use for: System components, tool pipelines, agent interactions
   - **Fixed node IDs** (space-safe): Uses C1, C2, C3 internally, only labels are customizable
   
2. **flowchart.mmd** - Decision flows, processes, workflows, debugging steps
   - Use for: Decision trees, process flows, validation workflows
   
3. **sequence.mmd** - Actor interactions, message passing, session patterns
   - Use for: API call sequences, actor communication, message flows
   
4. **concept-map.mmd** - Key concepts, mental models, paradigms, relationships
   - Use for: Hierarchical concepts, mental models, knowledge graphs
   - **Improved version** (graph-based, not mindmap): Full color control, readable text
   
5. **radial-concept.mmd** - Layered concepts radiating from center   - Use for: Progressive summarization, abstraction layers, hierarchical models
   - 4 color-coded levels: green → orange → blue → purple
   
6. **timeline.mmd** - Temporal progression, optimization stages, evolution
   - Use for: Project phases, evolution timelines, staged processes
   
7. **comparison.mmd** - Trade-offs, quadrant analysis (2D plotting)
   - Use for: Cost vs performance, effort vs impact (X/Y coordinate plotting)
   - **Requires X/Y coordinates** for items
   
8. **comparison-table.mmd** - Side-by-side feature comparison
   - Use for: AI vs Script decisions, option comparisons, feature matrices
   - **Alternative to quadrant** when you need simple side-by-side, not 2D plotting

9. **gantt.mmd** - Project timelines, task scheduling   - Use for: Project planning, milestone tracking, task dependencies
   - Supports: Multiple sections, task status (done/active/crit), date ranges

10. **mindmap.mmd** - Organic radial mind maps    - Use for: Brainstorming, organic thought structures, free-form concept mapping
    - **Limitation:** Auto-assigns colors/text (limited theme control)
    - **Alternative:** Use radial-concept.mmd for better color control

11. **class-diagram.mmd** - UML class diagrams
    - Use for: Object models, database schemas, system architecture (OOP)
    - Supports: Attributes, methods, relationships (inheritance, composition, association)

12. **state-diagram.mmd** - State machines, lifecycle diagrams
    - Use for: Process states, object lifecycles, workflow stages
    - Supports: Transitions with labels, notes on states, start/end markers

### Template Placeholder Reference

Each template requires specific placeholders. **All placeholders must be provided** to avoid rendering errors.

| Template | Placeholders | Complexity | Required Fields |
|----------|--------------|------------|-----------------|
| architecture | 10 | Medium | SYSTEM_NAME, COMPONENT_1-3_LABEL, EXTERNAL_1-2_LABEL, FLOW_1-4 |
| flowchart | 11 | Medium | START_LABEL, DECISION_1-2, ACTION_1-4, CHOICE_1-2_YES/NO, END_LABEL |
| sequence | 8 | Medium | ACTOR_1-3, MESSAGE_1-5 |
| concept-map | 15 | High | CENTRAL_CONCEPT, BRANCH_1-4, BRANCH_X_SUB_1-3 |
| radial-concept | 13 | Medium | CENTRAL_CONCEPT, LEVEL_1-4_LABEL, LEVEL_X_NODE_1-3 |
| timeline | 6 | Low | EVENT_1-6, DATE_1-6 |
| comparison | 18 | High | COMPARISON_TITLE, X/Y_AXIS_LOW/HIGH, QUADRANT_1-4_LABEL, ITEM_1-5 + X/Y coords |
| comparison-table | 10 | Low | OPTION_1-2_TITLE, OPTION_X_CRITERION_1-4 |
| gantt | 14 | High | CHART_TITLE, SECTION_1-3_TITLE, TASK_X_Y (name/id/start/duration) |
| mindmap | 13 | Medium | ROOT_CONCEPT, BRANCH_1-4, BRANCH_X_CHILD_1-3 |
| class-diagram | 21 | High | CLASS_1-3_NAME, CLASS_X_ATTR_1-3, CLASS_X_METHOD_1-3, REL_1-3_TYPE/LABEL |
| state-diagram | 18 | Medium | STATE_1-8, TRANSITION_1-7_LABEL, STATE_1/4/7_NOTE |

**Important Notes:**

- **architecture.mmd**: Uses fixed node IDs (C1, C2, C3, E1, E2) internally. Only *_LABEL placeholders are customizable. **Labels can contain spaces** (space-safe).
- **concept-map.mmd**: Improved graph-based version (replaced mindmap). Better color control and readability.
- **comparison.mmd**: QuadrantChart requires X/Y coordinates. Use **comparison-table.mmd** for simple side-by-side comparisons.
- **gantt.mmd**: Task status options: `done`, `active`, `crit`, or blank. Date format: YYYY-MM-DD. Duration: Nd (days) or YYYY-MM-DD.
- **mindmap.mmd**: Limited theme control (auto-colors, auto-text). For controlled colors/text, use **radial-concept.mmd** instead.
- **class-diagram.mmd**: Relationship types: `<|--` (inheritance), `*--` (composition), `o--` (aggregation), `-->` (association), `..>` (dependency).
- **state-diagram.mmd**: Uses `stateDiagram-v2` syntax. States are simple identifiers (no spaces). Notes attach to states 1, 4, and 7.
- **Text length limits**: Generator warns if labels exceed recommended length (25-50 chars depending on template).

**Placeholder Naming Convention:**
- Component labels: `COMPONENT_1_LABEL`, `COMPONENT_2_LABEL`
- Branch hierarchy: `BRANCH_1`, `BRANCH_1_SUB_1`, `BRANCH_1_SUB_2`
- Level-based: `LEVEL_1_LABEL`, `LEVEL_1_NODE_1`

---

## Changelog & Migration Notes

### v2.0 (2026-02-15) - Root Cause Fixes

**Breaking Changes:**

1. **architecture.mmd** - Fixed node ID handling (space-safe)
   - **Before:** Used placeholder values as node IDs → failed when labels contained spaces
   - **After:** Uses fixed node IDs (C1, C2, C3) → labels can contain any characters
   - **Migration:** Remove COMPONENT_1, COMPONENT_2, COMPONENT_3 from content.json (only *_LABEL variants needed)

2. **concept-map.mmd** - Replaced mindmap with graph-based version
   - **Before:** Mindmap syntax with auto-colors, black-on-purple text (unreadable)
   - **After:** Graph LR syntax with explicit styling, white text on dark backgrounds
   - **Result:** +100% contrast improvement (2.6:1 → 5.2:1 on purple nodes)
**New Features:**

- **radial-concept.mmd** - Progressive summarization diagrams with 4 color-coded levels
- **comparison-table.mmd** - Side-by-side feature comparison (alternative to quadrant chart)
- **Validation** - Generator now warns about text length, unresolved placeholders, special characters

**All changes target root causes** (template design flaws, missing validation) rather than surface symptoms.

---

## Color Scheme (Consistent Across All Templates)

- **Primary Blue:** `#4A90E2` - Main components, actions
- **Secondary Purple:** `#7B68EE` - Supporting elements
- **Tertiary Green:** `#90EE90` - External actors, success states
- **Warning Yellow:** `#FFD700` - Decisions, cautions
- **Error Red:** `#FF6B6B` - Failures, critical paths

## Output Structure

After generation, each chapter directory contains:

```
diagrams/chapter-01/
├── diagram-01-architecture.mmd   # Mermaid source
├── diagram-01-architecture.svg   # Vector output
├── diagram-01-architecture.png   # Raster output (1200px wide)
├── diagram-02-flowchart.mmd
├── diagram-02-flowchart.svg
├── diagram-02-flowchart.png
├── diagram-03-concept-map.mmd
├── diagram-03-concept-map.svg
├── diagram-03-concept-map.png
└── summary.json                   # Generation metadata
```

## Error Handling

The generator includes robust error handling:

- **Template Selection Failure:** Falls back to first N templates in order
- **Content Generation Failure:** Skips diagram, continues with next
- **Rendering Failure:** Reports error, saves .mmd source for manual debugging
- **Missing mmdc CLI:** Exits early with installation instructions

## Quality Validation

The validator checks each diagram for:

1. ✅ File readable and valid UTF-8
2. ✅ Theme configuration present
3. ✅ No unresolved placeholders ({{PLACEHOLDER}})
4. ✅ SVG file rendered
5. ✅ PNG file rendered
6. ✅ Syntax valid (can re-render without errors)

**Validation workflow:**

```bash
# Generate diagrams
node scripts/generate.mjs --content content.json --out diagrams/chapter-01

# Validate output
node scripts/validate.mjs --dir diagrams/chapter-01

# Fix any failures and re-run
```

## Cost Analysis

**Per Chapter (3 diagrams):**
- Subagent LLM usage:
  - Chapter reading: ~3000 tokens input
  - Template selection: ~500 tokens output
  - Content generation (3 diagrams): ~1500 tokens output
  - Total: ~5000 tokens (~$0.002)
- Rendering: Free (local mmdc)

**At scale (e.g. 14 chapters × 3 diagrams = 42 diagrams):**
- 14 × $0.002 = **~$0.03 total**

**Comparison to AI image generation (42 images):**
- Mermaid diagrams: ~$0.03
- GLM images: ~$0.63
- DALL-E images: ~$2.52
- **Savings: 95-99% vs AI image generation**

## Customization

### Modify Color Scheme

Edit theme variables in any template file (`assets/*.mmd`):

```mermaid
%%{init: {'theme':'base', 'themeVariables': {
  'primaryColor':'#NEW_COLOR',
  'secondaryColor':'#NEW_COLOR',
  ...
}}}%%
```

### Add New Template

1. Create `assets/new-template.mmd` with theme and placeholders
2. Add entry to `TEMPLATES` object in `scripts/generate.mjs`:

```javascript
const TEMPLATES = {
  ...
  "new-template": "Description of when to use this template",
};
```

3. Test with content:

```bash
node scripts/generate.mjs --content test-content.json --out test-output
```

## Troubleshooting

**"mmdc not found"**
- Install: `npm install -g @mermaid-js/mermaid-cli`
- Verify: `which mmdc`

**"Template not found"**
- Check template name in content.json matches file in assets/ (case-sensitive)
- Available templates: architecture, flowchart, sequence, concept-map, radial-concept, timeline, comparison, comparison-table, gantt, mindmap, class-diagram, state-diagram

**"Rendering failed"**
- Check .mmd file for syntax errors
- Manually test: `mmdc -i diagram.mmd -o test.svg`
- Validate with: `node scripts/validate.mjs --dir output_dir`

**Unresolved placeholders in output ({{PLACEHOLDER}})**
- Subagent didn't generate all required placeholder values
- Check template file to see required placeholders
- Manually add missing values to content.json and re-run generate.mjs

**Subagent failed**
- Check chapter file path is correct
- Verify skill path is accessible from subagent
- Ensure mmdc is installed globally (subagent needs it too)

## Examples

### Generated Architecture Diagram

```mermaid
%%{init: {'theme':'base', ...}}%%
graph TB
    subgraph "Agent System"
        Gateway[Gateway Process]
        Session[Session Manager]
        Tools[Tool Registry]
    end

    User((User))
    Provider((LLM Provider))

    User -->|Request| Gateway
    Gateway -->|Route| Session
    Session -->|Select Tool| Tools
    Tools -->|Execute| Provider
```

**Output:** Clean, consistent, professional diagram with uniform styling across all chapters.

## Best Practices

1. **Consistent counts:** Use same `--max` value for all chapters (e.g., 3)
2. **Review before commit:** Run validator on all outputs before pushing
3. **Version control:** Commit both .mmd source and .svg/.png renders
4. **Iterate templates:** If diagrams look wrong, adjust template then regenerate
5. **Manual touch-ups:** Edit .mmd files directly for fine-tuning, then re-render with `mmdc`

## Testing

### Installation Test
```bash
./scripts/install-deps.sh
```

Verifies that mermaid-cli is installed and meets version requirements.

### Functional Test

1. Create test content: `assets/example-content.json` (already included)
2. Generate diagrams: `node scripts/generate.mjs --content assets/example-content.json --out test-output`
3. Validate output: `node scripts/validate.mjs --dir test-output`
4. Verify all checks pass

## References

### Local Documentation

- **Mermaid Syntax Guide:** `references/mermaid-syntax.md` - Quick reference for diagram syntax, theming, and common patterns
- **Example Content:** `assets/example-content.json` - Real-world content structure example

### External Resources

- **Mermaid Docs:** https://mermaid.js.org/
- **Syntax Reference:** https://mermaid.js.org/intro/syntax-reference.html
- **Theming Guide:** https://mermaid.js.org/config/theming.html
- **CLI Documentation:** https://github.com/mermaid-js/mermaid-cli
- **Live Editor:** https://mermaid.live/ (interactive testing)

---

## 中文说明

# Mermaid Diagrams

为技术内容生成专业、风格一致的 Mermaid 图，具有自动模板选择、内容生成和质量验证功能。

## 快速开始

**子代理模式（推荐）：**

当用户请求生成图表时，派生一个子代理：

```
Generate 3 Mermaid diagrams for /path/to/chapter-01.md and save to diagrams/chapter-01/
```

子代理将：
1. 读取章节内容
2. 选择合适的模板
3. 生成占位符内容
4. 创建 content.json
5. 运行生成脚本
6. 验证输出

**手动模式：**

```bash
# 1. Create content.json (see assets/example-content.json)
# 2. Render diagrams
node scripts/generate.mjs --content content.json --out diagrams/chapter-01

# 3. Validate
node scripts/validate.mjs --dir diagrams/chapter-01
```

## 前置条件

### 自动安装（推荐）

运行安装脚本以自动安装并验证 mermaid-cli：

```bash
cd $SKILL_DIR  # Path to skill-mermaid-diagrams directory
./scripts/install-deps.sh
```

该脚本将：
- 检查 Node.js 版本（需 >= 18.0.0）
- 安装或升级 mermaid-cli 至最新版本
- 验证安装及版本兼容性
- 如有需要提供故障排查指引

### 手动安装

或者，全局安装 Mermaid CLI：

```bash
npm install -g @mermaid-js/mermaid-cli
```

验证安装：

```bash
mmdc --version  # Should be >= 11.0.0
```

## 使用模式

### 子代理工作流（主要模式）

当用户请求生成图表时，派生一个子代理来处理完整的工作流：

```
Task: Generate 3 Mermaid diagrams for chapter 5

Steps:
1. Read $CONTENT_DIR/chapters/chapter-05.md
2. Analyze content and select 3 appropriate diagram templates from: architecture, flowchart, sequence, concept-map, timeline, comparison
3. For each selected template:
   - Read template from $SKILL_DIR/assets/
   - Extract placeholders ({{PLACEHOLDER_NAME}} format)
   - Generate concise labels (max 8 words each) based on chapter content
4. Create content.json with structure:
   {
     "chapter": "chapter-05.md",
     "diagrams": [
       {
         "template": "architecture",
         "placeholders": { "SYSTEM_NAME": "...", ... }
       },
       ...
     ]
   }
5. Save to $CONTENT_DIR/diagrams/chapter-05/content.json
6. Run: node $SKILL_DIR/scripts/generate.mjs --content content.json --out $CONTENT_DIR/diagrams/chapter-05
7. Validate: node $SKILL_DIR/scripts/validate.mjs --dir $CONTENT_DIR/diagrams/chapter-05
8. Report success with file count

Note: Replace $SKILL_DIR and $CONTENT_DIR with actual paths:
- SKILL_DIR: Path to skill-mermaid-diagrams directory
- CONTENT_DIR: Path to your content/project directory
```

### 手动生成内容

如果手动生成 content.json：

```bash
# 1. Create content.json (see assets/example-content.json)
# 2. Render
cd $SKILL_DIR  # Path to skill-mermaid-diagrams directory
node scripts/generate.mjs \
  --content /path/to/content.json \
  --out /path/to/output

# 3. Validate
node scripts/validate.mjs --dir /path/to/output
```

**参数：**
- `--content` / `-c`：内容 JSON 文件（必填）
- `--out` / `-o`：输出目录（默认：`./diagrams`）

### 验证所有已生成的图表

```bash
for dir in diagrams/chapter-*/; do
  node scripts/validate.mjs --dir "$dir"
done
```

## 可用模板

该技能包含 12 个专业主题模板，配色方案一致：

1. **architecture.mmd** - 系统架构、组件图、工具集成
   - 适用于：系统组件、工具管线、代理交互
   - **固定节点 ID**（空格安全）：内部使用 C1、C2、C3，仅标签可自定义
   
2. **flowchart.mmd** - 决策流程、流程、工作流、调试步骤
   - 适用于：决策树、流程图、验证工作流
   
3. **sequence.mmd** - 参与者交互、消息传递、会话模式
   - 适用于：API 调用序列、参与者通信、消息流
   
4. **concept-map.mmd** - 关键概念、心智模型、范式、关系
   - 适用于：层次化概念、心智模型、知识图谱
   - **改进版本**（基于 graph，而非 mindmap）：完全的颜色控制、可读的文本
   
5. **radial-concept.mmd** - 从中心向外辐射的分层概念   - 适用于：渐进式总结、抽象层、层次化模型
   - 4 个颜色编码层级：绿色 → 橙色 → 蓝色 → 紫色
   
6. **timeline.mmd** - 时间推进、优化阶段、演进
   - 适用于：项目阶段、演进时间线、分阶段流程
   
7. **comparison.mmd** - 权衡取舍、象限分析（2D 绘图）
   - 适用于：成本 vs 性能、投入 vs 影响（X/Y 坐标绘图）
   - **需要为各项提供 X/Y 坐标**
   
8. **comparison-table.mmd** - 并排特性比较
   - 适用于：AI vs 脚本决策、选项比较、特性矩阵
   - **当你需要简单的并排比较而非 2D 绘图时**，作为象限图的替代方案

9. **gantt.mmd** - 项目时间线、任务排程   - 适用于：项目规划、里程碑跟踪、任务依赖
   - 支持：多个分区、任务状态（done/active/crit）、日期范围

10. **mindmap.mmd** - 有机的径向思维导图    - 适用于：头脑风暴、有机的思维结构、自由形式的概念映射
    - **局限：** 自动分配颜色/文本（主题控制有限）
    - **替代方案：** 使用 radial-concept.mmd 以获得更好的颜色控制

11. **class-diagram.mmd** - UML 类图
    - 适用于：对象模型、数据库模式、系统架构（OOP）
    - 支持：属性、方法、关系（继承、组合、关联）

12. **state-diagram.mmd** - 状态机、生命周期图
    - 适用于：流程状态、对象生命周期、工作流阶段
    - 支持：带标签的转换、状态上的注释、开始/结束标记

### 模板占位符参考

每个模板都需要特定的占位符。**必须提供所有占位符**以避免渲染错误。

| 模板 | 占位符 | 复杂度 | 必填字段 |
|----------|--------------|------------|-----------------|
| architecture | 10 | 中 | SYSTEM_NAME, COMPONENT_1-3_LABEL, EXTERNAL_1-2_LABEL, FLOW_1-4 |
| flowchart | 11 | 中 | START_LABEL, DECISION_1-2, ACTION_1-4, CHOICE_1-2_YES/NO, END_LABEL |
| sequence | 8 | 中 | ACTOR_1-3, MESSAGE_1-5 |
| concept-map | 15 | 高 | CENTRAL_CONCEPT, BRANCH_1-4, BRANCH_X_SUB_1-3 |
| radial-concept | 13 | 中 | CENTRAL_CONCEPT, LEVEL_1-4_LABEL, LEVEL_X_NODE_1-3 |
| timeline | 6 | 低 | EVENT_1-6, DATE_1-6 |
| comparison | 18 | 高 | COMPARISON_TITLE, X/Y_AXIS_LOW/HIGH, QUADRANT_1-4_LABEL, ITEM_1-5 + X/Y coords |
| comparison-table | 10 | 低 | OPTION_1-2_TITLE, OPTION_X_CRITERION_1-4 |
| gantt | 14 | 高 | CHART_TITLE, SECTION_1-3_TITLE, TASK_X_Y (name/id/start/duration) |
| mindmap | 13 | 中 | ROOT_CONCEPT, BRANCH_1-4, BRANCH_X_CHILD_1-3 |
| class-diagram | 21 | 高 | CLASS_1-3_NAME, CLASS_X_ATTR_1-3, CLASS_X_METHOD_1-3, REL_1-3_TYPE/LABEL |
| state-diagram | 18 | 中 | STATE_1-8, TRANSITION_1-7_LABEL, STATE_1/4/7_NOTE |

**重要说明：**

- **architecture.mmd**：内部使用固定节点 ID（C1、C2、C3、E1、E2）。仅 *_LABEL 占位符可自定义。**标签可以包含空格**（空格安全）。
- **concept-map.mmd**：改进的基于 graph 的版本（替换了 mindmap）。更好的颜色控制和可读性。
- **comparison.mmd**：QuadrantChart 需要 X/Y 坐标。对于简单的并排比较，请使用 **comparison-table.mmd**。
- **gantt.mmd**：任务状态选项：`done`、`active`、`crit` 或留空。日期格式：YYYY-MM-DD。持续时间：Nd（天）或 YYYY-MM-DD。
- **mindmap.mmd**：主题控制有限（自动颜色、自动文本）。要控制颜色/文本，请改用 **radial-concept.mmd**。
- **class-diagram.mmd**：关系类型：`<|--`（继承）、`*--`（组合）、`o--`（聚合）、`-->`（关联）、`..>`（依赖）。
- **state-diagram.mmd**：使用 `stateDiagram-v2` 语法。状态为简单标识符（无空格）。注释附加到状态 1、4 和 7。
- **文本长度限制**：如果标签超过推荐长度（根据模板不同为 25-50 个字符），生成器会发出警告。

**占位符命名约定：**
- 组件标签：`COMPONENT_1_LABEL`、`COMPONENT_2_LABEL`
- 分支层次：`BRANCH_1`、`BRANCH_1_SUB_1`、`BRANCH_1_SUB_2`
- 基于层级：`LEVEL_1_LABEL`、`LEVEL_1_NODE_1`

---

## 变更日志与迁移说明

### v2.0 (2026-02-15) - 根本原因修复

**破坏性变更：**

1. **architecture.mmd** - 修复了节点 ID 处理（空格安全）
   - **之前：** 将占位符值用作节点 ID → 当标签包含空格时失败
   - **之后：** 使用固定节点 ID（C1、C2、C3）→ 标签可包含任意字符
   - **迁移：** 从 content.json 中移除 COMPONENT_1、COMPONENT_2、COMPONENT_3（仅需 *_LABEL 变体）

2. **concept-map.mmd** - 用基于 graph 的版本替换了 mindmap
   - **之前：** Mindmap 语法，自动颜色，紫底黑字文本（不可读）
   - **之后：** Graph LR 语法，显式样式，深色背景上的白色文本
   - **结果：** 对比度提升 +100%（紫色节点上从 2.6:1 → 5.2:1）
**新特性：**

- **radial-concept.mmd** - 带 4 个颜色编码层级的渐进式总结图
- **comparison-table.mmd** - 并排特性比较（象限图的替代方案）
- **验证** - 生成器现在会对文本长度、未解析的占位符、特殊字符发出警告

**所有变更都针对根本原因**（模板设计缺陷、缺失验证），而非表面症状。

---

## 配色方案（所有模板一致）

- **主蓝色：** `#4A90E2` - 主要组件、操作
- **辅助紫色：** `#7B68EE` - 辅助元素
- **第三绿色：** `#90EE90` - 外部参与者、成功状态
- **警告黄色：** `#FFD700` - 决策、注意事项
- **错误红色：** `#FF6B6B` - 失败、关键路径

## 输出结构

生成后，每个章节目录包含：

```
diagrams/chapter-01/
├── diagram-01-architecture.mmd   # Mermaid source
├── diagram-01-architecture.svg   # Vector output
├── diagram-01-architecture.png   # Raster output (1200px wide)
├── diagram-02-flowchart.mmd
├── diagram-02-flowchart.svg
├── diagram-02-flowchart.png
├── diagram-03-concept-map.mmd
├── diagram-03-concept-map.svg
├── diagram-03-concept-map.png
└── summary.json                   # Generation metadata
```

## 错误处理

生成器包含健壮的错误处理：

- **模板选择失败：** 按顺序回退到前 N 个模板
- **内容生成失败：** 跳过该图表，继续处理下一个
- **渲染失败：** 报告错误，保存 .mmd 源文件以供手动调试
- **缺少 mmdc CLI：** 提前退出并给出安装说明

## 质量验证

验证器会检查每个图表是否：

1. ✅ 文件可读且为有效的 UTF-8
2. ✅ 存在主题配置
3. ✅ 没有未解析的占位符（{{PLACEHOLDER}}）
4. ✅ SVG 文件已渲染
5. ✅ PNG 文件已渲染
6. ✅ 语法有效（可无错误地重新渲染）

**验证工作流：**

```bash
# Generate diagrams
node scripts/generate.mjs --content content.json --out diagrams/chapter-01

# Validate output
node scripts/validate.mjs --dir diagrams/chapter-01

# Fix any failures and re-run
```

## 成本分析

**每章（3 个图表）：**
- 子代理 LLM 用量：
  - 章节阅读：约 3000 token 输入
  - 模板选择：约 500 token 输出
  - 内容生成（3 个图表）：约 1500 token 输出
  - 合计：约 5000 token（约 $0.002）
- 渲染：免费（本地 mmdc）

**规模化时（例如 14 章 × 3 个图表 = 42 个图表）：**
- 14 × $0.002 = **总计约 $0.03**

**与 AI 图像生成（42 张图像）相比：**
- Mermaid 图：约 $0.03
- GLM 图像：约 $0.63
- DALL-E 图像：约 $2.52
- **节省：相比 AI 图像生成节省 95-99%**

## 自定义

### 修改配色方案

编辑任意模板文件（`assets/*.mmd`）中的主题变量：

```mermaid
%%{init: {'theme':'base', 'themeVariables': {
  'primaryColor':'#NEW_COLOR',
  'secondaryColor':'#NEW_COLOR',
  ...
}}}%%
```

### 添加新模板

1. 创建带主题和占位符的 `assets/new-template.mmd`
2. 在 `scripts/generate.mjs` 的 `TEMPLATES` 对象中添加条目：

```javascript
const TEMPLATES = {
  ...
  "new-template": "Description of when to use this template",
};
```

3. 用内容进行测试：

```bash
node scripts/generate.mjs --content test-content.json --out test-output
```

## 故障排查

**"mmdc not found"**
- 安装：`npm install -g @mermaid-js/mermaid-cli`
- 验证：`which mmdc`

**"Template not found"**
- 检查 content.json 中的模板名称是否与 assets/ 中的文件匹配（区分大小写）
- 可用模板：architecture, flowchart, sequence, concept-map, radial-concept, timeline, comparison, comparison-table, gantt, mindmap, class-diagram, state-diagram

**"Rendering failed"**
- 检查 .mmd 文件是否有语法错误
- 手动测试：`mmdc -i diagram.mmd -o test.svg`
- 用以下命令验证：`node scripts/validate.mjs --dir output_dir`

**输出中存在未解析的占位符（{{PLACEHOLDER}}）**
- 子代理未生成所有必需的占位符值
- 检查模板文件以查看必需的占位符
- 手动将缺失的值添加到 content.json 并重新运行 generate.mjs

**子代理失败**
- 检查章节文件路径是否正确
- 验证子代理是否可访问技能路径
- 确保 mmdc 已全局安装（子代理也需要它）

## 示例

### 生成的架构图

```mermaid
%%{init: {'theme':'base', ...}}%%
graph TB
    subgraph "Agent System"
        Gateway[Gateway Process]
        Session[Session Manager]
        Tools[Tool Registry]
    end

    User((User))
    Provider((LLM Provider))

    User -->|Request| Gateway
    Gateway -->|Route| Session
    Session -->|Select Tool| Tools
    Tools -->|Execute| Provider
```

**输出：** 干净、一致、专业的图表，所有章节风格统一。

## 最佳实践

1. **数量一致：** 所有章节使用相同的 `--max` 值（例如 3）
2. **提交前审查：** 推送前对所有输出运行验证器
3. **版本控制：** 同时提交 .mmd 源文件和 .svg/.png 渲染结果
4. **迭代模板：** 如果图表看起来不对，调整模板后重新生成
5. **手动微调：** 直接编辑 .mmd 文件进行微调，然后用 `mmdc` 重新渲染

## 测试

### 安装测试
```bash
./scripts/install-deps.sh
```

验证 mermaid-cli 已安装并满足版本要求。

### 功能测试

1. 创建测试内容：`assets/example-content.json`（已包含）
2. 生成图表：`node scripts/generate.mjs --content assets/example-content.json --out test-output`
3. 验证输出：`node scripts/validate.mjs --dir test-output`
4. 验证所有检查通过

## 参考资料

### 本地文档

- **Mermaid 语法指南：** `references/mermaid-syntax.md` - 图表语法、主题与常见模式的快速参考
- **示例内容：** `assets/example-content.json` - 真实世界的内容结构示例

### 外部资源

- **Mermaid 文档：** https://mermaid.js.org/
- **语法参考：** https://mermaid.js.org/intro/syntax-reference.html
- **主题指南：** https://mermaid.js.org/config/theming.html
- **CLI 文档：** https://github.com/mermaid-js/mermaid-cli
- **在线编辑器：** https://mermaid.live/ (interactive testing)
