---
name: research-reprompter
description: |
  将粗略的研究问题转化为可执行的 USACF 研究提示。
  当用户说“研究”、“研究这个”、“调查”、“深入研究”时使用
  “研究员”，或粘贴研究主题。生成完整的多智能体群
  具有算法选择、claude-flow 命令和对抗性审查的配置。
description_en: >-
  Turn rough research questions into executable USACF research prompts. Use when the user says "research", "research this", "investigate", "deep dive", "researcher", or pastes a research topic. Generates a complete multi-agent swarm configuration with algorithm selection, claude-flow commands, and adversarial review.
description_ar: >-
  حوّل أسئلة البحث الأولية إلى مطالبات بحث USACF قابلة للتنفيذ. استخدمه عندما يقول المستخدم "ابحث"، "ابحث في هذا"، "حقّق"، "تعمّق في البحث"، أو يلصق موضوع بحث. أنشئ حشدًا كاملًا متعدد الوكلاء مع اختيار الخوارزمية وأوامر claude-flow ومراجعة عدائية.
description_ms: >-
  Tukar soalan penyelidikan kasar kepada gesaan penyelidikan USACF yang boleh dilaksanakan. Gunakan "Penyelidik" apabila pengguna menyebut "selidik", "selidik ini", "siasat", "selidik secara mendalam", atau tampal topik penyelidikan. Jana konfigurasi kumpulan berbilang ejen lengkap dengan pemilihan algoritma, arahan claude-flow dan semakan adversarial.
description_vi: >-
  Chuyển câu hỏi nghiên cứu sơ lược thành lời nhắc nghiên cứu USACF có thể thực thi. Dùng "nhà nghiên cứu" khi người dùng nói "nghiên cứu", "nghiên cứu cái này", "điều tra", "tìm hiểu sâu", hoặc dán chủ đề nghiên cứu. Tạo cấu hình nhóm đa tác nhân đầy đủ với lựa chọn thuật toán, lệnh claude-flow và đánh giá đối kháng.
compatibility: |
  Full features require Claude Code with claude-flow installed (npx claude-flow@alpha).
  Core prompt generation works on all Claude surfaces.
metadata:
  version: 2.0.0
---

# Researcher v2.0 (USACF Research Generator)

> **Voice-to-research engineering for Claude Code. Transform rough questions into executable USACF swarm configurations.**

## Changelog

| Version | Changes |
|---------|---------|
| **v2.0** | Full USACF integration: algorithm selection, claude-flow commands, adversarial review, fact-checking, memory namespaces |
| v1.0 | Initial version based on Reprompter v4.1 |

## Purpose

Turn your rough research questions into complete, executable multi-agent research prompts using the USACF framework.

**The Problem:**
- Research questions are often vague and unstructured
- Manual setup of research swarms is tedious
- Missing adversarial review leads to blind spots
- No systematic algorithm selection

**The Solution:**
Smart interview → USACF super-prompt with all phases, agents, and commands.

---

## Process (4 steps)

### Step 1: Receive raw input
Accept the user's rough research question (dictated, typed messily, or incomplete).

**Trigger words:** `research`, `investigate`, `deep dive`, `analyze`, `research this`

### Step 2: Complexity detection
**Auto-detect complexity to select algorithm:**
- Simple (< 20 words, single topic) → CoT, 1-3 agents
- Medium (branching, comparison) → ToT, 4-8 agents
- Complex (comprehensive, multi-domain) → GoT, 9-15 agents

### Step 3: Smart interview (gather user input)
Gather:
1. **Research Title** - Name for this research
2. **Subject** - What we're researching
3. **Subject Type** - Product / Software / Business / Process / Organization
4. **Research Type** - Competitive / Gap / Technical / Due Diligence / Market
5. **Objectives** - What to find out (1-20, one per line)
6. **Constraints** - Focus areas, limitations (optional)
7. **Depth** - CoT / ToT / GoT
8. **Output** - Brief / Full Report / Action Plan / Raw

### Step 4: Generate USACF super-prompt + score
Generate complete executable configuration with:
- Initialization commands
- All phase agents (Discovery, Analysis, Adversarial, Synthesis)
- Memory operations
- Final report generator
- Quality score comparison

---

## CRITICAL: MUST GENERATE COMPLETE SUPER-PROMPT

**After interview completes, you MUST immediately:**

1. **Select algorithm** (CoT/ToT/GoT) based on complexity
2. **Generate full USACF super-prompt** with ALL phases
3. **Include claude-flow commands** for every operation
4. **Add adversarial review agents** (red-team, fact-checker)
5. **Show quality score** (before/after comparison)
6. **Offer to execute or copy**

```text
WRONG: Generate simple prompt without agents
RIGHT: Generate full USACF config with all phases, agents, memory ops
```

---

## Algorithm selection matrix

| Complexity | Algorithm | Topology | Agents | When to Use |
|------------|-----------|----------|--------|-------------|
| Simple | Chain-of-Thought (CoT) | Star | 1-3 | "What is X?" Single topic |
| Medium | Tree-of-Thought (ToT) | Hierarchical | 4-8 | "Compare X vs Y" Branching |
| Complex | Graph-of-Thought (GoT) | Mesh/Hive | 9-15+ | "Comprehensive analysis" |

**Complexity Indicators:**
- Simple: Single topic, factual question, < 20 words
- Medium: "compare", "vs", "evaluate", "options"
- Complex: "comprehensive", "gaps and opportunities", multiple domains

---

## USACF phases (all required for complex research)

### Phase 0: Initialization
```bash
npx claude-flow@alpha init --force
npx claude-flow@alpha swarm init --topology {topology} --max-agents {N}
npx claude-flow@alpha memory store "session/config" '{...}' --namespace search
```

### Phase 0.5: Meta-analysis
- Step-back prompting (principles, criteria)
- Self-ask decomposition (15-20 questions)
- Research planning (ReWOO)

### Phase 1: Discovery (Parallel)
- component-identifier
- hierarchy-analyzer
- interface-mapper
- flow-tracer

### Phase 2: Analysis (Parallel)
- 6 gap hunters (quality, performance, security, structural, capability, UX)
- 4 risk analysts (FMEA, edge cases, vulnerabilities, reliability)

### Phase 2.5: Adversarial review (critical)
- **red-team-reviewer**: Challenge ALL findings
- **fact-checker**: RAG verification with web_search
- **coordinator**: Integrate feedback, update confidence

### Phase 3: Synthesis (Parallel)
- quick-win-generator (0-3 months)
- strategic-generator (3-12 months)
- transformational-generator (12-36 months)
- pareto-optimizer (multi-objective portfolios)

### Phase 4: Final report
- Ultra-brief (3 sentences)
- Executive summary
- Top 10 findings with confidence
- Recommended actions by horizon
- Limitations & uncertainties

---

## Memory namespace convention

All agents store to namespaced memory:

```bash
# Session
session/config          # Research configuration

# Meta
meta/principles         # Core principles
meta/questions          # Decomposed questions
meta/research-plan      # Planned tasks

# Discovery
discovery/components    # Identified components
discovery/hierarchy     # Structural map
discovery/interfaces    # APIs/contracts
discovery/flows         # Data/control flows

# Gaps
gaps/quality            # Quality gaps
gaps/performance        # Performance gaps
gaps/security           # Security gaps

# Risks
risks/fmea              # Failure mode analysis
risks/edge-cases        # Edge cases
risks/vulnerabilities   # Security vulnerabilities

# Adversarial
adversarial/critiques   # Red team challenges
adversarial/fact-check  # Verified claims

# Opportunities
opportunities/quick-wins        # 0-3 month wins
opportunities/strategic         # 3-12 month plays
opportunities/transformational  # 12-36 month bets
opportunities/pareto-recommendation  # Optimal portfolio

# Output
output/final-report     # Comprehensive report
```

---

## Quality scoring

**Always show before/after metrics:**

| Dimension | Before | After | Change |
|-----------|--------|-------|--------|
| Clarity | X/10 | X/10 | +X% |
| Algorithm Selection | 0/10 | 10/10 | +∞ |
| Agent Design | 0/10 | 9/10 | +∞ |
| Memory Ops | 0/10 | 10/10 | +∞ |
| Adversarial | 0/10 | 9/10 | +∞ |
| Fact Checking | 0/10 | 8/10 | +∞ |
| **Overall** | **X/10** | **9+/10** | **+2000%+** |

---

## Example

**Before (rough input):**
> "look into what solana is doing with AI and how we compare"

**After (USACF super-prompt):**

```markdown
# USACF Research: Solana AI Competitive Analysis

## Configuration
- Algorithm: ToT (medium complexity - comparison)
- Topology: Hierarchical
- Agents: 8
- Output: Executive Brief

## Phase 0: Initialization
[claude-flow init commands]

## Phase 1: Discovery
[4 parallel agents with memory stores]

## Phase 2: Analysis
[Gap hunters + risk analysts]

## Phase 2.5: Adversarial
[Red team + fact checker]

## Phase 3: Synthesis
[Opportunity generators + pareto optimizer]

## Phase 4: Report
[Final report generator]

Quality: 1.2/10 → 9.3/10 (+675%)
```

---

## Tips for best results

- **Be specific about competitors** - Name them in the input
- **Mention constraints early** - "focus on Q1", "executive-level"
- **State objectives** - Even rough ones help
- **Say "expand"** - For full interview on simple queries
- **Say "quick"** - To skip interview for simple research

---

## Comparison: Reprompter vs Researcher

| Aspect | Reprompter | Researcher |
|--------|------------|------------|
| **Trigger** | "reprompt" | "research" / "researcher" |
| **Purpose** | General prompts | Research prompts |
| **Output** | Structured prompt | USACF swarm config |
| **Agents** | None | 8-15 parallel agents |
| **Memory** | No | Full namespace system |
| **Adversarial** | No | Red team + fact checker |
| **Algorithm** | No | CoT/ToT/GoT selection |

---

## 中文说明

# Researcher v2.0（USACF 研究生成器）

> **面向 Claude Code 的语音转研究工程。将粗略的问题转化为可执行的 USACF 群组配置。**

## 更新日志

| 版本 | 变更 |
|---------|---------|
| **v2.0** | 完整 USACF 集成：算法选择、claude-flow 命令、对抗性审查、事实核查、内存命名空间 |
| v1.0 | 基于 Reprompter v4.1 的初始版本 |

## 目的

使用 USACF 框架，将你粗略的研究问题转化为完整、可执行的多智能体研究提示。

**问题所在：**
- 研究问题往往含糊不清、缺乏结构
- 手动搭建研究群组繁琐乏味
- 缺少对抗性审查会导致盲区
- 没有系统化的算法选择

**解决方案：**
智能访谈 → 包含所有阶段、智能体和命令的 USACF 超级提示。

---

## 流程（4 个步骤）

### 步骤 1：接收原始输入
接受用户粗略的研究问题（口述、随意输入或不完整）。

**触发词：** `research`、`investigate`、`deep dive`、`analyze`、`research this`

### 步骤 2：复杂度检测
**自动检测复杂度以选择算法：**
- 简单（< 20 个词，单一主题）→ CoT，1-3 个智能体
- 中等（分支、比较）→ ToT，4-8 个智能体
- 复杂（综合、多领域）→ GoT，9-15 个智能体

### 步骤 3：智能访谈（收集用户输入）
收集：
1. **研究标题** - 本次研究的名称
2. **主题** - 我们正在研究什么
3. **主题类型** - 产品 / 软件 / 业务 / 流程 / 组织
4. **研究类型** - 竞品 / 差距 / 技术 / 尽职调查 / 市场
5. **目标** - 要查明什么（1-20 条，每行一条）
6. **约束** - 关注领域、限制（可选）
7. **深度** - CoT / ToT / GoT
8. **输出** - 简报 / 完整报告 / 行动计划 / 原始数据

### 步骤 4：生成 USACF 超级提示 + 评分
生成完整的可执行配置，包含：
- 初始化命令
- 所有阶段的智能体（发现、分析、对抗、综合）
- 内存操作
- 最终报告生成器
- 质量评分对比

---

## 关键：必须生成完整的超级提示

**访谈完成后，你必须立即：**

1. 根据复杂度**选择算法**（CoT/ToT/GoT）
2. **生成完整的 USACF 超级提示**，包含所有阶段
3. 为每个操作**包含 claude-flow 命令**
4. **添加对抗性审查智能体**（红队、事实核查员）
5. **展示质量评分**（前后对比）
6. **提供执行或复制选项**

```text
WRONG: Generate simple prompt without agents
RIGHT: Generate full USACF config with all phases, agents, memory ops
```

---

## 算法选择矩阵

| 复杂度 | 算法 | 拓扑 | 智能体数 | 何时使用 |
|------------|-----------|----------|--------|-------------|
| 简单 | Chain-of-Thought (CoT) | 星形 | 1-3 | "X 是什么？" 单一主题 |
| 中等 | Tree-of-Thought (ToT) | 层级 | 4-8 | "比较 X 与 Y" 分支 |
| 复杂 | Graph-of-Thought (GoT) | 网格/蜂巢 | 9-15+ | "综合分析" |

**复杂度指标：**
- 简单：单一主题、事实性问题、< 20 个词
- 中等："比较"、"对比"、"评估"、"选项"
- 复杂："综合"、"差距与机会"、多个领域

---

## USACF 阶段（复杂研究全部必需）

### 阶段 0：初始化
```bash
npx claude-flow@alpha init --force
npx claude-flow@alpha swarm init --topology {topology} --max-agents {N}
npx claude-flow@alpha memory store "session/config" '{...}' --namespace search
```

### 阶段 0.5：元分析
- 回退式提示（原则、标准）
- 自问式分解（15-20 个问题）
- 研究规划（ReWOO）

### 阶段 1：发现（并行）
- component-identifier
- hierarchy-analyzer
- interface-mapper
- flow-tracer

### 阶段 2：分析（并行）
- 6 个差距猎手（质量、性能、安全、结构、能力、用户体验）
- 4 个风险分析师（FMEA、边界情况、漏洞、可靠性）

### 阶段 2.5：对抗性审查（关键）
- **red-team-reviewer**：质疑所有发现
- **fact-checker**：使用 web_search 进行 RAG 验证
- **coordinator**：整合反馈，更新置信度

### 阶段 3：综合（并行）
- quick-win-generator（0-3 个月）
- strategic-generator（3-12 个月）
- transformational-generator（12-36 个月）
- pareto-optimizer（多目标组合）

### 阶段 4：最终报告
- 超简版（3 句话）
- 执行摘要
- 带置信度的十大发现
- 按时间跨度的推荐行动
- 局限性与不确定性

---

## 内存命名空间约定

所有智能体存储到命名空间化的内存：

```bash
# Session
session/config          # Research configuration

# Meta
meta/principles         # Core principles
meta/questions          # Decomposed questions
meta/research-plan      # Planned tasks

# Discovery
discovery/components    # Identified components
discovery/hierarchy     # Structural map
discovery/interfaces    # APIs/contracts
discovery/flows         # Data/control flows

# Gaps
gaps/quality            # Quality gaps
gaps/performance        # Performance gaps
gaps/security           # Security gaps

# Risks
risks/fmea              # Failure mode analysis
risks/edge-cases        # Edge cases
risks/vulnerabilities   # Security vulnerabilities

# Adversarial
adversarial/critiques   # Red team challenges
adversarial/fact-check  # Verified claims

# Opportunities
opportunities/quick-wins        # 0-3 month wins
opportunities/strategic         # 3-12 month plays
opportunities/transformational  # 12-36 month bets
opportunities/pareto-recommendation  # Optimal portfolio

# Output
output/final-report     # Comprehensive report
```

---

## 质量评分

**始终展示前后指标：**

| 维度 | 之前 | 之后 | 变化 |
|-----------|--------|-------|--------|
| 清晰度 | X/10 | X/10 | +X% |
| 算法选择 | 0/10 | 10/10 | +∞ |
| 智能体设计 | 0/10 | 9/10 | +∞ |
| 内存操作 | 0/10 | 10/10 | +∞ |
| 对抗性 | 0/10 | 9/10 | +∞ |
| 事实核查 | 0/10 | 8/10 | +∞ |
| **总体** | **X/10** | **9+/10** | **+2000%+** |

---

## 示例

**之前（粗略输入）：**
> "look into what solana is doing with AI and how we compare"

**之后（USACF 超级提示）：**

```markdown
# USACF Research: Solana AI Competitive Analysis

## Configuration
- Algorithm: ToT (medium complexity - comparison)
- Topology: Hierarchical
- Agents: 8
- Output: Executive Brief

## Phase 0: Initialization
[claude-flow init commands]

## Phase 1: Discovery
[4 parallel agents with memory stores]

## Phase 2: Analysis
[Gap hunters + risk analysts]

## Phase 2.5: Adversarial
[Red team + fact checker]

## Phase 3: Synthesis
[Opportunity generators + pareto optimizer]

## Phase 4: Report
[Final report generator]

Quality: 1.2/10 → 9.3/10 (+675%)
```

---

## 获得最佳结果的技巧

- **明确指出竞争对手** - 在输入中点名它们
- **尽早提及约束** - "聚焦 Q1"、"高管层级"
- **陈述目标** - 即使是粗略的也有帮助
- **说 "expand"** - 对简单查询进行完整访谈
- **说 "quick"** - 跳过访谈进行简单研究

---

## 对比：Reprompter 与 Researcher

| 方面 | Reprompter | Researcher |
|--------|------------|------------|
| **触发词** | "reprompt" | "research" / "researcher" |
| **目的** | 通用提示 | 研究提示 |
| **输出** | 结构化提示 | USACF 群组配置 |
| **智能体** | 无 | 8-15 个并行智能体 |
| **内存** | 无 | 完整命名空间系统 |
| **对抗性** | 无 | 红队 + 事实核查员 |
| **算法** | 无 | CoT/ToT/GoT 选择 |
