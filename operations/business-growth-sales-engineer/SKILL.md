---
name: "sales-engineer"
description: |
  分析 RFP/RFI 响应以找出覆盖范围差距，构建有竞争力的功能比较矩阵，并计划售前工程的概念验证 (POC) 活动。在响应 RFP、投标或提案请求时使用；将产品功能与竞争对手进行比较；规划或评分客户 POC 或销售演示；准备技术方案；或进行赢/输竞争对手分析。处理描述为“RFP 响应”、“出价响应”、“提案响应”、“竞争对手比较”、“功能矩阵”、“POC 规划”、“销售演示准备”或“售前工程”的任务。
description_en: >-
  Analyze RFP/RFI responses to find coverage gaps, build competitive feature comparison matrices, and plan proof-of-concept (POC) activities for pre-sales engineering. Use when responding to RFPs, bids, or proposal requests; comparing product features against competitors; planning or scoring customer POCs or sales demos; preparing technical proposals; or conducting win/loss competitor analysis. Handles tasks described as "RFP response", "bid response", "proposal response", "competitor comparison", "feature matrix", "POC planning", "sales demo preparation", or "pre-sales engineering".
description_ar: >-
  تحليل ردود RFP/RFI لتحديد فجوات التغطية، وبناء مصفوفة مقارنة ميزات تنافسية، وتخطيط أنشطة إثبات المفهوم (POC) لهندسة ما قبل البيع. يُستخدم عند الرد على RFP أو مناقصة أو طلب عرض؛ مقارنة ميزات المنتج بالمنافسين؛ تخطيط أو تقييم POC العميل أو العروض التجريبية؛ إعداد الحلول التقنية؛ أو إجراء تحليل المنافسين للفوز/الخسارة. يتعامل مع المهام الموصوفة بـ "رد RFP" أو "رد المناقصة" أو "رد العرض" أو "مقارنة المنافسين" أو "مصفوفة الميزات" أو "تخطيط POC" أو "إعداد العرض التجريبي" أو "هندسة ما قبل البيع".
description_ms: "Analisis respons RFP/RFI untuk mengenal pasti jurang liputan, bina matriks perbandingan ciri yang berdaya saing, dan rancang aktiviti proof of concept (POC) kejuruteraan pra-jualan. Gunakan semasa membalas RFP, tender atau permintaan cadangan; membandingkan ciri produk dengan pesaing; merancang atau menilai POC pelanggan atau demo jualan; menyediakan Penyelesaian teknikal; atau menjalankan analisis pesaing menang/kalah. Kendalikan tugasan yang diterangkan sebagai 'respons RFP', 'respons tender', 'respons cadangan', 'perbandingan pesaing', 'matriks ciri', 'perancangan POC', 'persediaan demo jualan' atau 'kejuruteraan pra-jualan'."
description_vi: >-
  Phân tích phản hồi RFP/RFI để tìm khoảng trống phạm vi bao phủ, xây dựng ma trận so sánh tính năng cạnh tranh và lập kế hoạch hoạt động chứng minh khái niệm (POC) cho kỹ thuật tiền bán hàng. Sử dụng khi phản hồi RFP, đấu thầu hoặc yêu cầu đề xuất; so sánh tính năng sản phẩm với đối thủ cạnh tranh; lập kế hoạch hoặc chấm điểm POC của khách hàng hoặc bản demo bán hàng; chuẩn bị Giải pháp kỹ thuật; hoặc phân tích đối thủ thắng/thua. Xử lý các tác vụ được mô tả là "phản hồi RFP", "phản hồi đấu thầu", "phản hồi đề xuất", "so sánh đối thủ", "ma trận tính năng", "lập kế hoạch POC", "chuẩn bị demo bán hàng" hoặc "kỹ thuật tiền bán hàng".

---

# Sales Engineer Skill

## 5-Phase Workflow

### Phase 1: Discovery & Research

**Objective:** Understand customer requirements, technical environment, and business drivers.

**Checklist:**
- [ ] Conduct technical discovery calls with stakeholders
- [ ] Map customer's current architecture and pain points
- [ ] Identify integration requirements and constraints
- [ ] Document security and compliance requirements
- [ ] Assess competitive landscape for this opportunity

**Tools:** Run `rfp_response_analyzer.py` to score initial requirement alignment.

```bash
python scripts/rfp_response_analyzer.py assets/sample_rfp_data.json --format json > phase1_rfp_results.json
```

**Output:** Technical discovery document, requirement map, initial coverage assessment.

**Validation checkpoint:** Coverage score must be >50% and must-have gaps ≤3 before proceeding to Phase 2. Check with:
```bash
python scripts/rfp_response_analyzer.py assets/sample_rfp_data.json --format json | python -c "import sys,json; r=json.load(sys.stdin); print('PROCEED' if r['coverage_score']>50 and r['must_have_gaps']<=3 else 'REVIEW')"
```

---

### Phase 2: Solution Design

**Objective:** Design a solution architecture that addresses customer requirements.

**Checklist:**
- [ ] Map product capabilities to customer requirements
- [ ] Design integration architecture
- [ ] Identify customization needs and development effort
- [ ] Build competitive differentiation strategy
- [ ] Create solution architecture diagrams

**Tools:** Run `competitive_matrix_builder.py` using Phase 1 data to identify differentiators and vulnerabilities.

```bash
python scripts/competitive_matrix_builder.py competitive_data.json --format json > phase2_competitive.json

python -c "import json; d=json.load(open('phase2_competitive.json')); print('Differentiators:', d['differentiators']); print('Vulnerabilities:', d['vulnerabilities'])"
```

**Output:** Solution architecture, competitive positioning, technical differentiation strategy.

**Validation checkpoint:** Confirm at least one strong differentiator exists per customer priority before proceeding to Phase 3. If no differentiators found, escalate to Product Team (see Integration Points).

---

### Phase 3: Demo Preparation & Delivery

**Objective:** Deliver compelling technical demonstrations tailored to stakeholder priorities.

**Checklist:**
- [ ] Build demo environment matching customer's use case
- [ ] Create demo script with talking points per stakeholder role
- [ ] Prepare objection handling responses
- [ ] Rehearse failure scenarios and recovery paths
- [ ] Collect feedback and adjust approach

**Templates:** Use `assets/demo_script_template.md` for structured demo preparation.

**Output:** Customized demo, stakeholder-specific talking points, feedback capture.

**Validation checkpoint:** Demo script must cover every must-have requirement flagged in `phase1_rfp_results.json` before delivery. Cross-reference with:
```bash
python -c "import json; rfp=json.load(open('phase1_rfp_results.json')); [print('UNCOVERED:', r) for r in rfp['must_have_requirements'] if r['coverage']=='Gap']"
```

---

### Phase 4: POC & Evaluation

**Objective:** Execute a structured proof-of-concept that validates the solution.

**Checklist:**
- [ ] Define POC scope, success criteria, and timeline
- [ ] Allocate resources and set up environment
- [ ] Execute phased testing (core, advanced, edge cases)
- [ ] Track progress against success criteria
- [ ] Generate evaluation scorecard

**Tools:** Run `poc_planner.py` to generate the complete POC plan.

```bash
python scripts/poc_planner.py poc_data.json --format json > phase4_poc_plan.json

python -c "import json; p=json.load(open('phase4_poc_plan.json')); print('Go/No-Go:', p['recommendation'])"
```

**Templates:** Use `assets/poc_scorecard_template.md` for evaluation tracking.

**Output:** POC plan, evaluation scorecard, go/no-go recommendation.

**Validation checkpoint:** POC conversion requires scorecard score >60% across all evaluation dimensions (functionality, performance, integration, usability, support). If score <60%, document gaps and loop back to Phase 2 for solution redesign.

---

### Phase 5: Proposal & Closing

**Objective:** Deliver a technical proposal that supports the commercial close.

**Checklist:**
- [ ] Compile POC results and success metrics
- [ ] Create technical proposal with implementation plan
- [ ] Address outstanding objections with evidence
- [ ] Support pricing and packaging discussions
- [ ] Conduct win/loss analysis post-decision

**Templates:** Use `assets/technical_proposal_template.md` for the proposal document.

**Output:** Technical proposal, implementation timeline, risk mitigation plan.

---

## Python Automation Tools

### 1. RFP Response Analyzer

**Script:** `scripts/rfp_response_analyzer.py`

**Purpose:** Parse RFP/RFI requirements, score coverage, identify gaps, and generate bid/no-bid recommendations.

**Coverage Categories:** Full (100%), Partial (50%), Planned (25%), Gap (0%).  
**Priority Weighting:** Must-Have 3×, Should-Have 2×, Nice-to-Have 1×.

**Bid/No-Bid Logic:**
- **Bid:** Coverage >70% AND must-have gaps ≤3
- **Conditional Bid:** Coverage 50–70% OR must-have gaps 2–3
- **No-Bid:** Coverage <50% OR must-have gaps >3

**Usage:**
```bash
python scripts/rfp_response_analyzer.py assets/sample_rfp_data.json            # human-readable
python scripts/rfp_response_analyzer.py assets/sample_rfp_data.json --format json  # JSON output
python scripts/rfp_response_analyzer.py --help
```

**Input Format:** See `assets/sample_rfp_data.json` for the complete schema.

---

### 2. Competitive Matrix Builder

**Script:** `scripts/competitive_matrix_builder.py`

**Purpose:** Generate feature comparison matrices, calculate competitive scores, identify differentiators and vulnerabilities.

**Feature Scoring:** Full (3), Partial (2), Limited (1), None (0).

**Usage:**
```bash
python scripts/competitive_matrix_builder.py competitive_data.json              # human-readable
python scripts/competitive_matrix_builder.py competitive_data.json --format json  # JSON output
```

**Output Includes:** Feature comparison matrix, weighted competitive scores, differentiators, vulnerabilities, and win themes.

---

### 3. POC Planner

**Script:** `scripts/poc_planner.py`

**Purpose:** Generate structured POC plans with timeline, resource allocation, success criteria, and evaluation scorecards.

**Default Phase Breakdown:**
- **Week 1:** Setup — environment provisioning, data migration, configuration
- **Weeks 2–3:** Core Testing — primary use cases, integration testing
- **Week 4:** Advanced Testing — edge cases, performance, security
- **Week 5:** Evaluation — scorecard completion, stakeholder review, go/no-go

**Usage:**
```bash
python scripts/poc_planner.py poc_data.json              # human-readable
python scripts/poc_planner.py poc_data.json --format json  # JSON output
```

**Output Includes:** Phased POC plan, resource allocation, success criteria, evaluation scorecard, risk register, and go/no-go recommendation framework.

---

## Reference Knowledge Bases

| Reference | Description |
|-----------|-------------|
| `references/rfp-response-guide.md` | RFP/RFI response best practices, compliance matrix, bid/no-bid framework |
| `references/competitive-positioning-framework.md` | Competitive analysis methodology, battlecard creation, objection handling |
| `references/poc-best-practices.md` | POC planning methodology, success criteria, evaluation frameworks |

## Asset Templates

| Template | Purpose |
|----------|---------|
| `assets/technical_proposal_template.md` | Technical proposal with executive summary, solution architecture, implementation plan |
| `assets/demo_script_template.md` | Demo script with agenda, talking points, objection handling |
| `assets/poc_scorecard_template.md` | POC evaluation scorecard with weighted scoring |
| `assets/sample_rfp_data.json` | Sample RFP data for testing the analyzer |
| `assets/expected_output.json` | Expected output from rfp_response_analyzer.py |

## Integration Points

- **Marketing Skills** - Leverage competitive intelligence and messaging frameworks from `../../marketing-skill/`
- **Product Team** - Coordinate on roadmap items flagged as "Planned" in RFP analysis from `../../product-team/`
- **C-Level Advisory** - Escalate strategic deals requiring executive engagement from `../../c-level-advisor/`
- **Customer Success** - Hand off POC results and success criteria to CSM from `../customer-success-manager/`

---

**Last Updated:** February 2026
**Status:** Production-ready
**Tools:** 3 Python automation scripts
**References:** 3 knowledge base documents
**Templates:** 5 asset files

---

## 中文说明

# 售前工程师技能（Sales Engineer Skill）

## 5 阶段工作流

### 阶段 1：发现与调研

**目标：** 理解客户需求、技术环境和业务驱动因素。

**清单：**
- [ ] 与利益相关者进行技术发现通话
- [ ] 梳理客户当前的架构和痛点
- [ ] 识别集成需求和约束条件
- [ ] 记录安全与合规要求
- [ ] 评估本次机会的竞争格局

**工具：** 运行 `rfp_response_analyzer.py` 来对初始需求匹配度评分。

```bash
python scripts/rfp_response_analyzer.py assets/sample_rfp_data.json --format json > phase1_rfp_results.json
```

**输出：** 技术发现文档、需求映射、初始覆盖评估。

**验证检查点：** 在进入阶段 2 之前，覆盖分数必须 >50% 且必备项缺口 ≤3。用以下命令检查：
```bash
python scripts/rfp_response_analyzer.py assets/sample_rfp_data.json --format json | python -c "import sys,json; r=json.load(sys.stdin); print('PROCEED' if r['coverage_score']>50 and r['must_have_gaps']<=3 else 'REVIEW')"
```

---

### 阶段 2：方案设计

**目标：** 设计一套能满足客户需求的解决方案架构。

**清单：**
- [ ] 将产品能力映射到客户需求
- [ ] 设计集成架构
- [ ] 识别定制化需求和开发工作量
- [ ] 构建竞争差异化策略
- [ ] 创建解决方案架构图

**工具：** 使用阶段 1 的数据运行 `competitive_matrix_builder.py`，以识别差异化点和薄弱点。

```bash
python scripts/competitive_matrix_builder.py competitive_data.json --format json > phase2_competitive.json

python -c "import json; d=json.load(open('phase2_competitive.json')); print('Differentiators:', d['differentiators']); print('Vulnerabilities:', d['vulnerabilities'])"
```

**输出：** 解决方案架构、竞争定位、技术差异化策略。

**验证检查点：** 在进入阶段 3 之前，确认每个客户优先级至少有一个强差异化点。如果未发现差异化点，则上报给产品团队（见集成接点）。

---

### 阶段 3：演示准备与交付

**目标：** 交付针对利益相关者优先级量身定制、有说服力的技术演示。

**清单：**
- [ ] 搭建与客户用例匹配的演示环境
- [ ] 为每个利益相关者角色编写带要点的演示脚本
- [ ] 准备异议处理的应答
- [ ] 演练失败场景和恢复路径
- [ ] 收集反馈并调整方法

**模板：** 使用 `assets/demo_script_template.md` 进行结构化的演示准备。

**输出：** 定制化演示、针对各利益相关者的要点、反馈捕获。

**验证检查点：** 在交付之前，演示脚本必须覆盖 `phase1_rfp_results.json` 中标记的每一项必备需求。用以下命令交叉核对：
```bash
python -c "import json; rfp=json.load(open('phase1_rfp_results.json')); [print('UNCOVERED:', r) for r in rfp['must_have_requirements'] if r['coverage']=='Gap']"
```

---

### 阶段 4：POC 与评估

**目标：** 执行结构化的概念验证（POC）以验证解决方案。

**清单：**
- [ ] 定义 POC 范围、成功标准和时间线
- [ ] 分配资源并搭建环境
- [ ] 执行分阶段测试（核心、进阶、边界情况）
- [ ] 对照成功标准跟踪进度
- [ ] 生成评估记分卡

**工具：** 运行 `poc_planner.py` 生成完整的 POC 计划。

```bash
python scripts/poc_planner.py poc_data.json --format json > phase4_poc_plan.json

python -c "import json; p=json.load(open('phase4_poc_plan.json')); print('Go/No-Go:', p['recommendation'])"
```

**模板：** 使用 `assets/poc_scorecard_template.md` 进行评估跟踪。

**输出：** POC 计划、评估记分卡、go/no-go 建议。

**验证检查点：** POC 通过需要记分卡在所有评估维度（功能、性能、集成、易用性、支持）上的分数 >60%。如果分数 <60%，则记录缺口并回到阶段 2 重新设计解决方案。

---

### 阶段 5：提案与成交

**目标：** 交付一份支撑商务成交的技术提案。

**清单：**
- [ ] 汇总 POC 结果和成功指标
- [ ] 创建带实施计划的技术提案
- [ ] 用证据应对尚未解决的异议
- [ ] 支持定价与打包方案的讨论
- [ ] 决策后进行赢/输分析

**模板：** 使用 `assets/technical_proposal_template.md` 编写提案文档。

**输出：** 技术提案、实施时间线、风险缓解计划。

---

## Python 自动化工具

### 1. RFP 响应分析器（RFP Response Analyzer）

**脚本：** `scripts/rfp_response_analyzer.py`

**用途：** 解析 RFP/RFI 需求，对覆盖度评分，识别缺口，并生成投标/不投标建议。

**覆盖类别：** Full（100%）、Partial（50%）、Planned（25%）、Gap（0%）。  
**优先级权重：** Must-Have 3×、Should-Have 2×、Nice-to-Have 1×。

**投标/不投标逻辑：**
- **投标（Bid）：** 覆盖 >70% 且必备项缺口 ≤3
- **有条件投标（Conditional Bid）：** 覆盖 50–70% 或必备项缺口 2–3
- **不投标（No-Bid）：** 覆盖 <50% 或必备项缺口 >3

**用法：**
```bash
python scripts/rfp_response_analyzer.py assets/sample_rfp_data.json            # human-readable
python scripts/rfp_response_analyzer.py assets/sample_rfp_data.json --format json  # JSON output
python scripts/rfp_response_analyzer.py --help
```

**输入格式：** 完整结构见 `assets/sample_rfp_data.json`。

---

### 2. 竞争矩阵构建器（Competitive Matrix Builder）

**脚本：** `scripts/competitive_matrix_builder.py`

**用途：** 生成功能对比矩阵，计算竞争分数，识别差异化点和薄弱点。

**功能评分：** Full（3）、Partial（2）、Limited（1）、None（0）。

**用法：**
```bash
python scripts/competitive_matrix_builder.py competitive_data.json              # human-readable
python scripts/competitive_matrix_builder.py competitive_data.json --format json  # JSON output
```

**输出包含：** 功能对比矩阵、加权竞争分数、差异化点、薄弱点和赢单主题。

---

### 3. POC 规划器（POC Planner）

**脚本：** `scripts/poc_planner.py`

**用途：** 生成结构化的 POC 计划，包含时间线、资源分配、成功标准和评估记分卡。

**默认阶段划分：**
- **第 1 周：** 搭建 —— 环境置备、数据迁移、配置
- **第 2–3 周：** 核心测试 —— 主要用例、集成测试
- **第 4 周：** 进阶测试 —— 边界情况、性能、安全
- **第 5 周：** 评估 —— 完成记分卡、利益相关者评审、go/no-go

**用法：**
```bash
python scripts/poc_planner.py poc_data.json              # human-readable
python scripts/poc_planner.py poc_data.json --format json  # JSON output
```

**输出包含：** 分阶段的 POC 计划、资源分配、成功标准、评估记分卡、风险登记册，以及 go/no-go 建议框架。

---

## 参考知识库

| 参考 | 描述 |
|-----------|-------------|
| `references/rfp-response-guide.md` | RFP/RFI 响应最佳实践、合规矩阵、投标/不投标框架 |
| `references/competitive-positioning-framework.md` | 竞争分析方法论、战卡（battlecard）制作、异议处理 |
| `references/poc-best-practices.md` | POC 规划方法论、成功标准、评估框架 |

## 资产模板

| 模板 | 用途 |
|----------|---------|
| `assets/technical_proposal_template.md` | 含执行摘要、解决方案架构、实施计划的技术提案 |
| `assets/demo_script_template.md` | 含议程、要点、异议处理的演示脚本 |
| `assets/poc_scorecard_template.md` | 带加权评分的 POC 评估记分卡 |
| `assets/sample_rfp_data.json` | 用于测试分析器的示例 RFP 数据 |
| `assets/expected_output.json` | rfp_response_analyzer.py 的预期输出 |

## 集成接点

- **营销技能（Marketing Skills）** —— 利用来自 `../../marketing-skill/` 的竞争情报和消息传递框架
- **产品团队（Product Team）** —— 就 RFP 分析中标记为 “Planned” 的路线图项与 `../../product-team/` 协调
- **C 级顾问（C-Level Advisory）** —— 将需要高管参与的战略交易上报给 `../../c-level-advisor/`
- **客户成功（Customer Success）** —— 将 POC 结果和成功标准移交给来自 `../customer-success-manager/` 的 CSM

---

**最后更新：** 2026 年 2 月
**状态：** 可投入生产
**工具：** 3 个 Python 自动化脚本
**参考：** 3 份知识库文档
**模板：** 5 个资产文件
