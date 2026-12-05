---
name: math-worksheets
description: |
  生成 PDF 格式的专业数学练习工作表和完整答案。使用 tectonic 将 LaTeX 编译为 PDF（免费,无需帐户）。支持从小学到高中的任何数学主题（初级代数、代数 1/2、几何、初级计算）。处理坐标平面网格、几何图形、表格和多部分问题。当用户请求数学工作表、练习题、作业帮助表或任何 K-12 数学主题的答案时使用。
description_en: "Generate professional math practice worksheets and complete answer keys in PDF format. Compile LaTeX to PDF using tectonic (free, no account required). Supports any math topic from elementary through high school (pre-algebra, Algebra 1/2, geometry, basic arithmetic). Handles coordinate plane grids, geometric figures, tables, and multi-part problems. Use when users request math worksheets, practice exercises, homework help sheets, or answer keys for any K-12 math topic."
description_ar: "أنشئ أوراق عمل رياضية احترافية بصيغة PDF مع إجابات كاملة. استخدم tectonic لتجميع LaTeX إلى PDF (مجاني، دون حساب). يدعم أي موضوع رياضي من المرحلة الابتدائية إلى الثانوية (الجبر التمهيدي، الجبر 1/2، الهندسة، الحساب التمهيدي). يتعامل مع شبكات المستوى الإحداثي والأشكال الهندسية والجداول والمسائل متعددة الأجزاء. استخدمه عندما يطلب المستخدم أوراق عمل رياضية أو أوراق تدريب أو أوراق مساعدة في الواجبات أو إجابات لأي موضوع رياضي من K-12."
description_ms: "Hasilkan lembaran kerja latihan matematik profesional dalam format PDF dan jawapan lengkap. Gunakan tectonic untuk menyusun LaTeX kepada PDF (percuma, tanpa akaun). Menyokong sebarang topik matematik dari sekolah rendah hingga menengah (pra-algebra, algebra 1/2, geometri, aritmetik asas). Mengendalikan grid satah koordinat, bentuk geometri, jadual dan soalan berbilang bahagian. Digunakan apabila pengguna meminta lembaran kerja matematik, soalan latihan, lembaran bantuan kerja rumah atau jawapan untuk sebarang topik matematik K-12."
description_vi: "Tạo bảng bài tập toán chuyên nghiệp định dạng PDF kèm đáp án đầy đủ. Dùng tectonic để biên dịch LaTeX thành PDF (miễn phí, không cần tài khoản). Hỗ trợ mọi chủ đề toán từ tiểu học đến trung học phổ thông (đại số sơ cấp, đại số 1/2, hình học, số học cơ bản). Xử lý lưới mặt phẳng tọa độ, hình hình học, bảng và bài toán nhiều phần. Dùng khi người dùng yêu cầu bảng bài tập toán, bài tập luyện tập, bảng trợ giúp bài tập về nhà hoặc đáp án cho bất kỳ chủ đề toán K-12 nào."

---

# Math Worksheet Generator

Generate a student worksheet PDF + full step-by-step answer key PDF for any K-12 math topic. Compiles LaTeX with `tectonic` (no TeX installation required — it auto-downloads packages).

## Model Selection (Automatic)

This skill auto-detects the best available reasoning model and uses it for problem generation. Reasoning models (o1, o3, DeepSeek R1, Gemini DeepThink) work through math step-by-step and make significantly fewer errors than standard models.

Model rankings are kept fresh via a three-layer fallback:
1. **Hosted JSON** (fetched from GitHub, 7-day cache) — updated by maintainers as models ship
2. **Bundled JSON** (`references/model-rankings.json`) — updated with each skill release on ClawhHub
3. **Hardcoded defaults** in the script — last-resort, never stale enough to cause failures

To update rankings without waiting for a skill release: edit the hosted JSON at the GitHub URL in `references/model-rankings.md`. The skill picks it up within 7 days.

**Step 0 — run model detection before anything else:**

```bash
SKILL_DIR="$(dirname "$0")"
result=$(bash "$SKILL_DIR/scripts/check_reasoning_model.sh")
status=$(echo "$result" | awk '{print $1}')   # FOUND, FALLBACK, or NONE
model_alias=$(echo "$result" | awk '{print $2}')
model_full=$(echo "$result" | awk '{print $3}')
```

Then branch on the status:

**`FOUND_REASONING`** (o3, o1, DeepThink, DeepSeek R1) — best case, use for problem generation:
```
sessions_spawn(task="<problem generation prompt>", model=model_alias)
```
No warning needed. Sub-agent writes the .tex files + verify script, announces completion.

**`FOUND_STRONG`** (Claude Opus) — excellent quality, use it without alarming the user:
```
sessions_spawn(task="<generation prompt>", model=model_alias)
```
Optionally add a quiet note: *"Using Opus — solid math accuracy and excellent LaTeX. For the hardest Algebra 2 problems, a reasoning model (DeepThink/o1) would be marginally better."*

**`NONE`** — standard model only; proceed but surface a clear recommendation:
```
⚠️ No reasoning model or Opus detected. Worksheet generated with [current model].
For best accuracy, especially on multi-step problems, configure one of:
  • Gemini 2.5 Pro DeepThink  — google.generativeai.com (free tier available)
  • o1 / o3                   — platform.openai.com
  • DeepSeek R1               — platform.deepseek.com (very affordable)
  • Claude Opus               — console.anthropic.com
SymPy verification will catch most errors regardless.
```

| Status | Model examples | Action |
|---|---|---|
| `FOUND_REASONING` | DeepThink, o1, o3, R1 | Spawn silently, no warning |
| `FOUND_STRONG` | Claude Opus 4.x | Spawn silently, optional quiet note |
| `NONE` | Sonnet, Flash, GPT-4o | Use current model + show recommendation |

## Prerequisites

```bash
brew install tectonic   # macOS/Linux — downloads packages on demand
```

Output directory (create if needed): `~/Documents/Worksheets/`

## Workflow

### 1. Gather requirements

Ask (or infer from context):
- **Student**: name, grade, course (e.g. "8th grade, Pre-Algebra")
- **Topic**: e.g. "factoring trinomials", "solving two-step equations"
- **Problem count**: default 10 if not specified
- **Format preference**: timed quiz, homework practice, mixed difficulty, or topic drill

**Photo input shortcut**: If the user sends a photo of homework or a textbook page, use the `image` tool to extract problem types, format, and difficulty — then mirror that style exactly.

### 2. Design problems

Design problems appropriate to the student's level. Increase difficulty gradually across the set. Every problem must be mathematically correct — verify your own solutions.

See `references/problem-library.md` for topic-specific problem type menus.

### 3. Write LaTeX source

Write **three** `.tex` files to `/tmp/`:
- `ws_TOPIC_DATE.tex` — student worksheet (blank work areas)
- `ak_TOPIC_DATE.tex` — answer key (full step-by-step solutions)
- `ss_TOPIC_DATE.tex` — skills summary / study guide (cheat sheet)

The **skills summary** is a 1–2 page reference card the student can use while working through the worksheet or when studying. It contains:
- One section per distinct skill tested (2–5 sections typical)
- A **formula/rule box** (blue) per skill — the key facts and formulas
- A **mini worked example** (green) per skill — brief pattern demonstration, simpler than worksheet problems
- An optional **watch-out box** (orange) — common mistakes worth flagging
- Optional **key vocabulary** section at the bottom

See `references/latex-templates.md` → "Skills Summary / Study Guide Template" for the full shell and box macros.

See `references/latex-templates.md` for document templates, coordinate planes, tables, geometric figures, and answer key patterns.

**Required packages** (include in every document):
```latex
\usepackage[margin=1in, top=0.75in, bottom=0.75in]{geometry}
\usepackage{amsmath, amssymb}
\usepackage{tikz, pgfplots}
\usepackage{enumitem, fancyhdr, multicol, array, booktabs}
\pgfplotsset{compat=1.18}
```

**Work space defaults**: `\vspace{5cm}` per problem; `8cm` for multi-step; `10cm+` for graphs.

### 4. Write and run the verification file

Before compiling, write `/tmp/verify_TOPIC_DATE.json` — a structured data file describing each problem and its expected answer. The bundled `scripts/verify.py` evaluates this using SymPy. No generated code is ever executed.

```bash
bash "$SKILL_DIR/scripts/run_verify.sh" /tmp/verify_TOPIC_DATE.json
```

**JSON format:**
```json
{
  "topic": "graphing polynomials",
  "problems": [
    {"id": 1, "type": "solve",  "expr": "x**2 - 5*x + 6",      "expected": [2, 3]},
    {"id": 2, "type": "factor", "expr": "x**2 - 7*x + 12",     "expected": "(x-3)*(x-4)"},
    {"id": 3, "type": "eval",   "expr": "(x-1)*(x+2)", "at": {"x": 0}, "expected": -2},
    {"id": 4, "type": "zeros",  "expr": "x*(x-3)**2",           "expected": [0, 3]},
    {"id": 5, "type": "expand", "expr": "(x+2)**2",             "expected": "x**2 + 4*x + 4"},
    {"id": 6, "type": "manual", "desc": "Graph sketch — verify visually"}
  ]
}
```

**Type reference:**

| Type | Verifiable? | What it checks |
|---|---|---|
| `solve` | ✅ | Roots of expr=0 match expected list |
| `factor` | ✅ | Factored form matches expected |
| `expand` | ✅ | Expanded form matches expected |
| `eval` | ✅ | expr evaluated at given values matches expected |
| `zeros` | ✅ | Zeros of expr match expected list |
| `manual` | 👁 | Flagged for human review — never fails automatically |

Use `manual` for: graph sketches, sign charts, word problem setups, proofs.

**If verification fails (exit 1):** fix the LaTeX answer key and re-run. Do not compile until the answer key is correct.

### 5. Compile

```bash
SKILL_DIR="$(dirname "$0")"
bash "$SKILL_DIR/scripts/compile.sh" /tmp/ws_TOPIC_DATE.tex ~/Documents/Worksheets/
bash "$SKILL_DIR/scripts/compile.sh" /tmp/ak_TOPIC_DATE.tex ~/Documents/Worksheets/
bash "$SKILL_DIR/scripts/compile.sh" /tmp/ss_TOPIC_DATE.tex ~/Documents/Worksheets/
```

### 5. Deliver

Send all three PDFs via the same channel the request came from:
- **Telegram** → `message` tool with `filePath` (copy to `~/.openclaw/media/outbound/` first)
- **iMessage/SMS** → `imsg` skill
- **Email** → `gog` skill (send all three as attachments)

Suggested send order: skills summary first (study guide), then worksheet, then answer key.

**Printing**: Do NOT print unless explicitly asked. If asked, print worksheet + skills summary (not answer key, unless requested). Use `lpr -P <printer_name>`.

## Quality Checklist

Before compiling, verify each problem:
- [ ] Mathematically correct (you checked the solution)
- [ ] Unambiguous problem statement
- [ ] Appropriate difficulty for the student's level
- [ ] Sufficient work space
- [ ] Diagrams/graphs/tables included where needed
- [ ] Problems vary across the set (not all the same sub-type)

## File Naming

```
ws_algebra2_factoring_2026-02-22.pdf   ← worksheet
ak_algebra2_factoring_2026-02-22.pdf   ← answer key
ss_algebra2_factoring_2026-02-22.pdf   ← skills summary / study guide
```

Prefix with student name when known: `leo_ws_...`, `leo_ak_...`, `leo_ss_...`

## Troubleshooting

| Problem | Fix |
|---|---|
| `tectonic` not found | `brew install tectonic` |
| Slow first compile | Downloading packages from CTAN — wait 30–60s, faster after |
| LaTeX error on line N | Check paired `$...$`, matching `\begin{}/\end{}` |
| pgfplots not rendering | Ensure `\pgfplotsset{compat=1.18}` is in preamble |
| PDF not created | Read full tectonic output for the specific error |

---

## 中文说明

# Math Worksheet Generator

为任何 K-12 数学主题生成学生练习工作表 PDF + 完整的逐步答案 PDF。使用 `tectonic` 编译 LaTeX（无需安装 TeX — 它会自动下载所需的包）。

## 模型选择（自动）

本 skill 会自动检测可用的最佳推理模型并用于题目生成。推理模型（o1、o3、DeepSeek R1、Gemini DeepThink）会逐步推演数学过程，比标准模型出错明显更少。

模型排名通过三层回退机制保持更新：
1. **托管 JSON**（从 GitHub 获取，缓存 7 天）— 由维护者随模型发布而更新
2. **内置 JSON**（`references/model-rankings.json`）— 随每次在 ClawhHub 上的 skill 发布而更新
3. **脚本中的硬编码默认值** — 最后的兜底，绝不会陈旧到导致失败

无需等待 skill 发布即可更新排名：编辑 `references/model-rankings.md` 中 GitHub URL 处的托管 JSON。本 skill 会在 7 天内采用。

**第 0 步 — 在做任何事之前先运行模型检测：**

```bash
SKILL_DIR="$(dirname "$0")"
result=$(bash "$SKILL_DIR/scripts/check_reasoning_model.sh")
status=$(echo "$result" | awk '{print $1}')   # FOUND, FALLBACK, or NONE
model_alias=$(echo "$result" | awk '{print $2}')
model_full=$(echo "$result" | awk '{print $3}')
```

然后根据状态分支处理：

**`FOUND_REASONING`**（o3、o1、DeepThink、DeepSeek R1）— 最佳情况，用于题目生成：
```
sessions_spawn(task="<problem generation prompt>", model=model_alias)
```
无需警告。子代理写出 .tex 文件 + 验证脚本，并宣告完成。

**`FOUND_STRONG`**（Claude Opus）— 质量出色，使用它而不必惊动用户：
```
sessions_spawn(task="<generation prompt>", model=model_alias)
```
可选地附上一条低调的说明：*"Using Opus — solid math accuracy and excellent LaTeX. For the hardest Algebra 2 problems, a reasoning model (DeepThink/o1) would be marginally better."*

**`NONE`** — 仅有标准模型；继续进行但给出明确建议：
```
⚠️ No reasoning model or Opus detected. Worksheet generated with [current model].
For best accuracy, especially on multi-step problems, configure one of:
  • Gemini 2.5 Pro DeepThink  — google.generativeai.com (free tier available)
  • o1 / o3                   — platform.openai.com
  • DeepSeek R1               — platform.deepseek.com (very affordable)
  • Claude Opus               — console.anthropic.com
SymPy verification will catch most errors regardless.
```

| 状态 | 模型示例 | 操作 |
|---|---|---|
| `FOUND_REASONING` | DeepThink, o1, o3, R1 | 静默启动，无警告 |
| `FOUND_STRONG` | Claude Opus 4.x | 静默启动，可选低调说明 |
| `NONE` | Sonnet, Flash, GPT-4o | 使用当前模型 + 显示建议 |

## 前置条件

```bash
brew install tectonic   # macOS/Linux — downloads packages on demand
```

输出目录（如不存在则创建）：`~/Documents/Worksheets/`

## 工作流

### 1. 收集需求

询问（或从上下文推断）：
- **Student**：姓名、年级、课程（例如 "8th grade, Pre-Algebra"）
- **Topic**：例如 "factoring trinomials"、"solving two-step equations"
- **Problem count**：未指定时默认 10
- **Format preference**：限时测验、家庭作业练习、混合难度或单主题强化训练

**照片输入快捷方式**：如果用户发来作业或课本页面的照片，使用 `image` 工具提取题型、格式和难度 — 然后完全照搬该风格。

### 2. 设计题目

设计适合学生水平的题目。在整套题中逐步提升难度。每道题必须在数学上正确 — 验证你自己的解答。

针对具体主题的题型菜单见 `references/problem-library.md`。

### 3. 编写 LaTeX 源文件

向 `/tmp/` 写入**三个** `.tex` 文件：
- `ws_TOPIC_DATE.tex` — 学生工作表（空白答题区）
- `ak_TOPIC_DATE.tex` — 答案（完整的逐步解答）
- `ss_TOPIC_DATE.tex` — 技能总结 / 学习指南（速查表）

**技能总结**是一张 1–2 页的参考卡，学生在做工作表或复习时可以使用。它包含：
- 每个被考查的独立技能一节（通常 2–5 节）
- 每个技能一个**公式/规则框**（蓝色）— 关键事实与公式
- 每个技能一个**迷你示例**（绿色）— 简短的模式演示，比工作表题目更简单
- 一个可选的**注意事项框**（橙色）— 值得提醒的常见错误
- 底部可选的**关键词汇**一节

完整外壳与框宏见 `references/latex-templates.md` → "Skills Summary / Study Guide Template"。

文档模板、坐标平面、表格、几何图形和答案模式见 `references/latex-templates.md`。

**必需的包**（包含在每个文档中）：
```latex
\usepackage[margin=1in, top=0.75in, bottom=0.75in]{geometry}
\usepackage{amsmath, amssymb}
\usepackage{tikz, pgfplots}
\usepackage{enumitem, fancyhdr, multicol, array, booktabs}
\pgfplotsset{compat=1.18}
```

**答题空间默认值**：每题 `\vspace{5cm}`；多步题 `8cm`；图形 `10cm+`。

### 4. 编写并运行验证文件

编译前，写入 `/tmp/verify_TOPIC_DATE.json` — 一个描述每道题及其预期答案的结构化数据文件。内置的 `scripts/verify.py` 使用 SymPy 对其求值。绝不执行任何生成的代码。

```bash
bash "$SKILL_DIR/scripts/run_verify.sh" /tmp/verify_TOPIC_DATE.json
```

**JSON 格式：**
```json
{
  "topic": "graphing polynomials",
  "problems": [
    {"id": 1, "type": "solve",  "expr": "x**2 - 5*x + 6",      "expected": [2, 3]},
    {"id": 2, "type": "factor", "expr": "x**2 - 7*x + 12",     "expected": "(x-3)*(x-4)"},
    {"id": 3, "type": "eval",   "expr": "(x-1)*(x+2)", "at": {"x": 0}, "expected": -2},
    {"id": 4, "type": "zeros",  "expr": "x*(x-3)**2",           "expected": [0, 3]},
    {"id": 5, "type": "expand", "expr": "(x+2)**2",             "expected": "x**2 + 4*x + 4"},
    {"id": 6, "type": "manual", "desc": "Graph sketch — verify visually"}
  ]
}
```

**类型参考：**

| 类型 | 可验证？ | 检查内容 |
|---|---|---|
| `solve` | ✅ | expr=0 的根与预期列表匹配 |
| `factor` | ✅ | 因式分解形式与预期匹配 |
| `expand` | ✅ | 展开形式与预期匹配 |
| `eval` | ✅ | expr 在给定值处求值与预期匹配 |
| `zeros` | ✅ | expr 的零点与预期列表匹配 |
| `manual` | 👁 | 标记供人工审阅 — 绝不自动失败 |

`manual` 用于：图形草图、符号表、应用题设置、证明。

**如果验证失败（exit 1）：** 修正 LaTeX 答案并重新运行。答案正确之前不要编译。

### 5. 编译

```bash
SKILL_DIR="$(dirname "$0")"
bash "$SKILL_DIR/scripts/compile.sh" /tmp/ws_TOPIC_DATE.tex ~/Documents/Worksheets/
bash "$SKILL_DIR/scripts/compile.sh" /tmp/ak_TOPIC_DATE.tex ~/Documents/Worksheets/
bash "$SKILL_DIR/scripts/compile.sh" /tmp/ss_TOPIC_DATE.tex ~/Documents/Worksheets/
```

### 5. 交付

通过请求发来的同一渠道发送全部三个 PDF：
- **Telegram** → 带 `filePath` 的 `message` 工具（先复制到 `~/.openclaw/media/outbound/`）
- **iMessage/SMS** → `imsg` skill
- **Email** → `gog` skill（将三个文件全部作为附件发送）

建议的发送顺序：先发技能总结（学习指南），然后工作表，最后答案。

**打印**：除非明确要求，否则不要打印。如被要求，打印工作表 + 技能总结（不打印答案，除非有请求）。使用 `lpr -P <printer_name>`。

## 质量检查清单

编译前，逐题核对：
- [ ] 数学上正确（你已检查解答）
- [ ] 题面无歧义
- [ ] 难度适合学生水平
- [ ] 答题空间充足
- [ ] 在需要处包含图表/图形/表格
- [ ] 整套题有变化（并非全是同一子类型）

## 文件命名

```
ws_algebra2_factoring_2026-02-22.pdf   ← worksheet
ak_algebra2_factoring_2026-02-22.pdf   ← answer key
ss_algebra2_factoring_2026-02-22.pdf   ← skills summary / study guide
```

已知学生姓名时加前缀：`leo_ws_...`、`leo_ak_...`、`leo_ss_...`

## 故障排查

| 问题 | 解决方法 |
|---|---|
| 找不到 `tectonic` | `brew install tectonic` |
| 首次编译缓慢 | 正在从 CTAN 下载包 — 等待 30–60 秒，之后更快 |
| 第 N 行 LaTeX 错误 | 检查成对的 `$...$`、匹配的 `\begin{}/\end{}` |
| pgfplots 未渲染 | 确保前导部分包含 `\pgfplotsset{compat=1.18}` |
| 未生成 PDF | 阅读完整的 tectonic 输出以了解具体错误 |
