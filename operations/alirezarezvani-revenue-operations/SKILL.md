---
name: "revenue-operations"
description: |
  分析销售渠道健康状况、收入预测准确性和上市效率指标，以优化 SaaS 收入。在分析销售渠道覆盖范围、预测收入、评估上市绩效、审查销售指标、评估渠道分析、使用 MAPE 跟踪预测准确性、计算 GTM 效率或衡量 SaaS 团队的销售效率和单位经济效益时使用。
description_en: "Analyze sales pipeline health, revenue forecast accuracy, and go-to-market efficiency metrics to optimize SaaS revenue. Use when analyzing pipeline coverage, forecasting revenue, assessing go-to-market performance, reviewing sales metrics, evaluating pipeline analytics, tracking forecast accuracy with MAPE, calculating GTM efficiency, or measuring sales efficiency and unit economics for SaaS teams."
description_ar: "تحليل صحة خط أنابيب المبيعات ودقة توقعات الإيرادات ومقاييس كفاءة الذهاب إلى السوق لتحسين إيرادات SaaS. يُستخدم عند تحليل تغطية خط أنابيب المبيعات أو توقع الإيرادات أو تقييم أداء الذهاب إلى السوق أو مراجعة مقاييس المبيعات أو تقييم تحليل خط الأنابيب أو تتبع دقة التوقعات باستخدام MAPE أو حساب كفاءة GTM أو قياس كفاءة المبيعات والاقتصاد الوحدوي لفرق SaaS."
description_ms: "Analisis kesihatan saluran jualan, ketepatan ramalan hasil dan metrik kecekapan pasaran untuk mengoptimumkan hasil SaaS. Gunakan semasa menganalisis liputan saluran jualan, meramal hasil, menilai prestasi pasaran, menyemak metrik jualan, menilai analisis saluran, menjejak ketepatan ramalan dengan MAPE, mengira kecekapan GTM atau mengukur kecekapan jualan dan ekonomi unit pasukan SaaS."
description_vi: "Phân tích tình trạng kênh bán hàng, độ chính xác dự báo doanh thu và các chỉ số hiệu quả tiếp cận thị trường để tối ưu hóa doanh thu SaaS. Sử dụng khi phân tích phạm vi bao phủ kênh bán hàng, dự báo doanh thu, đánh giá hiệu suất tiếp cận thị trường, xem xét chỉ số bán hàng, đánh giá phân tích kênh, theo dõi độ chính xác dự báo bằng MAPE, tính toán hiệu quả GTM hoặc đo lường hiệu quả bán hàng và kinh tế đơn vị của đội ngũ SaaS."

---

# Revenue Operations

Pipeline analysis, forecast accuracy tracking, and GTM efficiency measurement for SaaS revenue teams.

> **Output formats:** All scripts support `--format text` (human-readable) and `--format json` (dashboards/integrations).

---

## Quick Start

```bash
# Analyze pipeline health and coverage
python scripts/pipeline_analyzer.py --input assets/sample_pipeline_data.json --format text

# Track forecast accuracy over multiple periods
python scripts/forecast_accuracy_tracker.py assets/sample_forecast_data.json --format text

# Calculate GTM efficiency metrics
python scripts/gtm_efficiency_calculator.py assets/sample_gtm_data.json --format text
```

---

## Tools Overview

### 1. Pipeline Analyzer

Analyzes sales pipeline health including coverage ratios, stage conversion rates, deal velocity, aging risks, and concentration risks.

**Input:** JSON file with deals, quota, and stage configuration
**Output:** Coverage ratios, conversion rates, velocity metrics, aging flags, risk assessment

**Usage:**

```bash
python scripts/pipeline_analyzer.py --input pipeline.json --format text
```

**Key Metrics Calculated:**
- **Pipeline Coverage Ratio** -- Total pipeline value / quota target (healthy: 3-4x)
- **Stage Conversion Rates** -- Stage-to-stage progression rates
- **Sales Velocity** -- (Opportunities x Avg Deal Size x Win Rate) / Avg Sales Cycle
- **Deal Aging** -- Flags deals exceeding 2x average cycle time per stage
- **Concentration Risk** -- Warns when >40% of pipeline is in a single deal
- **Coverage Gap Analysis** -- Identifies quarters with insufficient pipeline

**Input Schema:**

```json
{
  "quota": 500000,
  "stages": ["Discovery", "Qualification", "Proposal", "Negotiation", "Closed Won"],
  "average_cycle_days": 45,
  "deals": [
    {
      "id": "D001",
      "name": "Acme Corp",
      "stage": "Proposal",
      "value": 85000,
      "age_days": 32,
      "close_date": "2025-03-15",
      "owner": "rep_1"
    }
  ]
}
```

### 2. Forecast Accuracy Tracker

Tracks forecast accuracy over time using MAPE, detects systematic bias, analyzes trends, and provides category-level breakdowns.

**Input:** JSON file with forecast periods and optional category breakdowns
**Output:** MAPE score, bias analysis, trends, category breakdown, accuracy rating

**Usage:**

```bash
python scripts/forecast_accuracy_tracker.py forecast_data.json --format text
```

**Key Metrics Calculated:**
- **MAPE** -- mean(|actual - forecast| / |actual|) x 100
- **Forecast Bias** -- Over-forecasting (positive) vs under-forecasting (negative) tendency
- **Weighted Accuracy** -- MAPE weighted by deal value for materiality
- **Period Trends** -- Improving, stable, or declining accuracy over time
- **Category Breakdown** -- Accuracy by rep, product, segment, or any custom dimension

**Accuracy Ratings:**
| Rating | MAPE Range | Interpretation |
|--------|-----------|----------------|
| Excellent | <10% | Highly predictable, data-driven process |
| Good | 10-15% | Reliable forecasting with minor variance |
| Fair | 15-25% | Needs process improvement |
| Poor | >25% | Significant forecasting methodology gaps |

**Input Schema:**

```json
{
  "forecast_periods": [
    {"period": "2025-Q1", "forecast": 480000, "actual": 520000},
    {"period": "2025-Q2", "forecast": 550000, "actual": 510000}
  ],
  "category_breakdowns": {
    "by_rep": [
      {"category": "Rep A", "forecast": 200000, "actual": 210000},
      {"category": "Rep B", "forecast": 280000, "actual": 310000}
    ]
  }
}
```

### 3. GTM Efficiency Calculator

Calculates core SaaS GTM efficiency metrics with industry benchmarking, ratings, and improvement recommendations.

**Input:** JSON file with revenue, cost, and customer metrics
**Output:** Magic Number, LTV:CAC, CAC Payback, Burn Multiple, Rule of 40, NDR with ratings

**Usage:**

```bash
python scripts/gtm_efficiency_calculator.py gtm_data.json --format text
```

**Key Metrics Calculated:**

| Metric | Formula | Target |
|--------|---------|--------|
| Magic Number | Net New ARR / Prior Period S&M Spend | >0.75 |
| LTV:CAC | (ARPA x Gross Margin / Churn Rate) / CAC | >3:1 |
| CAC Payback | CAC / (ARPA x Gross Margin) months | <18 months |
| Burn Multiple | Net Burn / Net New ARR | <2x |
| Rule of 40 | Revenue Growth % + FCF Margin % | >40% |
| Net Dollar Retention | (Begin ARR + Expansion - Contraction - Churn) / Begin ARR | >110% |

**Input Schema:**

```json
{
  "revenue": {
    "current_arr": 5000000,
    "prior_arr": 3800000,
    "net_new_arr": 1200000,
    "arpa_monthly": 2500,
    "revenue_growth_pct": 31.6
  },
  "costs": {
    "sales_marketing_spend": 1800000,
    "cac": 18000,
    "gross_margin_pct": 78,
    "total_operating_expense": 6500000,
    "net_burn": 1500000,
    "fcf_margin_pct": 8.4
  },
  "customers": {
    "beginning_arr": 3800000,
    "expansion_arr": 600000,
    "contraction_arr": 100000,
    "churned_arr": 300000,
    "annual_churn_rate_pct": 8
  }
}
```

---

## Revenue Operations Workflows

### Weekly Pipeline Review

Use this workflow for your weekly pipeline inspection cadence.

1. **Verify input data:** Confirm pipeline export is current and all required fields (stage, value, close_date, owner) are populated before proceeding.

2. **Generate pipeline report:**
   ```bash
   python scripts/pipeline_analyzer.py --input current_pipeline.json --format text
   ```

3. **Cross-check output totals** against your CRM source system to confirm data integrity.

4. **Review key indicators:**
   - Pipeline coverage ratio (is it above 3x quota?)
   - Deals aging beyond threshold (which deals need intervention?)
   - Concentration risk (are we over-reliant on a few large deals?)
   - Stage distribution (is there a healthy funnel shape?)

5. **Document using template:** Use `assets/pipeline_review_template.md`

6. **Action items:** Address aging deals, redistribute pipeline concentration, fill coverage gaps

### Forecast Accuracy Review

Use monthly or quarterly to evaluate and improve forecasting discipline.

1. **Verify input data:** Confirm all forecast periods have corresponding actuals and no periods are missing before running.

2. **Generate accuracy report:**
   ```bash
   python scripts/forecast_accuracy_tracker.py forecast_history.json --format text
   ```

3. **Cross-check actuals** against closed-won records in your CRM before drawing conclusions.

4. **Analyze patterns:**
   - Is MAPE trending down (improving)?
   - Which reps or segments have the highest error rates?
   - Is there systematic over- or under-forecasting?

5. **Document using template:** Use `assets/forecast_report_template.md`

6. **Improvement actions:** Coach high-bias reps, adjust methodology, improve data hygiene

### GTM Efficiency Audit

Use quarterly or during board prep to evaluate go-to-market efficiency.

1. **Verify input data:** Confirm revenue, cost, and customer figures reconcile with finance records before running.

2. **Calculate efficiency metrics:**
   ```bash
   python scripts/gtm_efficiency_calculator.py quarterly_data.json --format text
   ```

3. **Cross-check computed ARR and spend totals** against your finance system before sharing results.

4. **Benchmark against targets:**
   - Magic Number (>0.75)
   - LTV:CAC (>3:1)
   - CAC Payback (<18 months)
   - Rule of 40 (>40%)

5. **Document using template:** Use `assets/gtm_dashboard_template.md`

6. **Strategic decisions:** Adjust spend allocation, optimize channels, improve retention

### Quarterly Business Review

Combine all three tools for a comprehensive QBR analysis.

1. Run pipeline analyzer for forward-looking coverage
2. Run forecast tracker for backward-looking accuracy
3. Run GTM calculator for efficiency benchmarks
4. Cross-reference pipeline health with forecast accuracy
5. Align GTM efficiency metrics with growth targets

---

## Reference Documentation

| Reference | Description |
|-----------|-------------|
| [RevOps Metrics Guide](references/revops-metrics-guide.md) | Complete metrics hierarchy, definitions, formulas, and interpretation |
| [Pipeline Management Framework](references/pipeline-management-framework.md) | Pipeline best practices, stage definitions, conversion benchmarks |
| [GTM Efficiency Benchmarks](references/gtm-efficiency-benchmarks.md) | SaaS benchmarks by stage, industry standards, improvement strategies |

---

## Templates

| Template | Use Case |
|----------|----------|
| [Pipeline Review Template](assets/pipeline_review_template.md) | Weekly/monthly pipeline inspection documentation |
| [Forecast Report Template](assets/forecast_report_template.md) | Forecast accuracy reporting and trend analysis |
| [GTM Dashboard Template](assets/gtm_dashboard_template.md) | GTM efficiency dashboard for leadership review |
| [Sample Pipeline Data](assets/sample_pipeline_data.json) | Example input for pipeline_analyzer.py |
| [Expected Output](assets/expected_output.json) | Reference output from pipeline_analyzer.py |

---

## 中文说明

# Revenue Operations

面向 SaaS 收入团队的销售渠道分析、预测准确性跟踪和 GTM 效率衡量。

> **输出格式：** 所有脚本均支持 `--format text`（人类可读）和 `--format json`（仪表盘/集成）。

---

## Quick Start

```bash
# Analyze pipeline health and coverage
python scripts/pipeline_analyzer.py --input assets/sample_pipeline_data.json --format text

# Track forecast accuracy over multiple periods
python scripts/forecast_accuracy_tracker.py assets/sample_forecast_data.json --format text

# Calculate GTM efficiency metrics
python scripts/gtm_efficiency_calculator.py assets/sample_gtm_data.json --format text
```

---

## 工具概览

### 1. Pipeline Analyzer

分析销售渠道健康状况，包括覆盖率、阶段转化率、成交速度、老化风险和集中度风险。

**输入：** 包含交易、配额和阶段配置的 JSON 文件
**输出：** 覆盖率、转化率、速度指标、老化标记、风险评估

**用法：**

```bash
python scripts/pipeline_analyzer.py --input pipeline.json --format text
```

**计算的关键指标：**
- **Pipeline Coverage Ratio** —— 销售渠道总价值 / 配额目标（健康值：3-4 倍）
- **Stage Conversion Rates** —— 各阶段之间的推进率
- **Sales Velocity** —— (Opportunities x Avg Deal Size x Win Rate) / Avg Sales Cycle
- **Deal Aging** —— 标记超过单阶段平均周期 2 倍的交易
- **Concentration Risk** —— 当单笔交易占销售渠道 >40% 时发出警告
- **Coverage Gap Analysis** —— 识别销售渠道储备不足的季度

**输入 Schema：**

```json
{
  "quota": 500000,
  "stages": ["Discovery", "Qualification", "Proposal", "Negotiation", "Closed Won"],
  "average_cycle_days": 45,
  "deals": [
    {
      "id": "D001",
      "name": "Acme Corp",
      "stage": "Proposal",
      "value": 85000,
      "age_days": 32,
      "close_date": "2025-03-15",
      "owner": "rep_1"
    }
  ]
}
```

### 2. Forecast Accuracy Tracker

使用 MAPE 跟踪预测准确性随时间的变化，检测系统性偏差，分析趋势，并提供分类别细分。

**输入：** 包含预测周期及可选类别细分的 JSON 文件
**输出：** MAPE 分数、偏差分析、趋势、类别细分、准确性评级

**用法：**

```bash
python scripts/forecast_accuracy_tracker.py forecast_data.json --format text
```

**计算的关键指标：**
- **MAPE** —— mean(|actual - forecast| / |actual|) x 100
- **Forecast Bias** —— 高估（正值）vs 低估（负值）倾向
- **Weighted Accuracy** —— 按交易价值加权的 MAPE，体现重要性
- **Period Trends** —— 准确性随时间改善、稳定或下降
- **Category Breakdown** —— 按销售代表、产品、细分市场或任意自定义维度的准确性

**准确性评级：**
| 评级 | MAPE 区间 | 解读 |
|--------|-----------|----------------|
| Excellent | <10% | 高度可预测、数据驱动的流程 |
| Good | 10-15% | 可靠的预测，方差较小 |
| Fair | 15-25% | 需要改进流程 |
| Poor | >25% | 预测方法存在重大缺陷 |

**输入 Schema：**

```json
{
  "forecast_periods": [
    {"period": "2025-Q1", "forecast": 480000, "actual": 520000},
    {"period": "2025-Q2", "forecast": 550000, "actual": 510000}
  ],
  "category_breakdowns": {
    "by_rep": [
      {"category": "Rep A", "forecast": 200000, "actual": 210000},
      {"category": "Rep B", "forecast": 280000, "actual": 310000}
    ]
  }
}
```

### 3. GTM Efficiency Calculator

计算核心 SaaS GTM 效率指标，并提供行业基准对标、评级和改进建议。

**输入：** 包含收入、成本和客户指标的 JSON 文件
**输出：** Magic Number、LTV:CAC、CAC Payback、Burn Multiple、Rule of 40、NDR 及其评级

**用法：**

```bash
python scripts/gtm_efficiency_calculator.py gtm_data.json --format text
```

**计算的关键指标：**

| 指标 | 公式 | 目标 |
|--------|---------|--------|
| Magic Number | Net New ARR / Prior Period S&M Spend | >0.75 |
| LTV:CAC | (ARPA x Gross Margin / Churn Rate) / CAC | >3:1 |
| CAC Payback | CAC / (ARPA x Gross Margin) months | <18 months |
| Burn Multiple | Net Burn / Net New ARR | <2x |
| Rule of 40 | Revenue Growth % + FCF Margin % | >40% |
| Net Dollar Retention | (Begin ARR + Expansion - Contraction - Churn) / Begin ARR | >110% |

**输入 Schema：**

```json
{
  "revenue": {
    "current_arr": 5000000,
    "prior_arr": 3800000,
    "net_new_arr": 1200000,
    "arpa_monthly": 2500,
    "revenue_growth_pct": 31.6
  },
  "costs": {
    "sales_marketing_spend": 1800000,
    "cac": 18000,
    "gross_margin_pct": 78,
    "total_operating_expense": 6500000,
    "net_burn": 1500000,
    "fcf_margin_pct": 8.4
  },
  "customers": {
    "beginning_arr": 3800000,
    "expansion_arr": 600000,
    "contraction_arr": 100000,
    "churned_arr": 300000,
    "annual_churn_rate_pct": 8
  }
}
```

---

## Revenue Operations 工作流

### 每周销售渠道复盘

将此工作流用于每周的销售渠道检查节奏。

1. **核对输入数据：** 在继续之前，确认销售渠道导出数据是最新的，且所有必填字段（stage、value、close_date、owner）都已填充。

2. **生成销售渠道报告：**
   ```bash
   python scripts/pipeline_analyzer.py --input current_pipeline.json --format text
   ```

3. **将输出总量与你的 CRM 源系统交叉核对**，以确认数据完整性。

4. **审查关键指标：**
   - 销售渠道覆盖率（是否超过配额的 3 倍？）
   - 老化超过阈值的交易（哪些交易需要干预？）
   - 集中度风险（是否过度依赖少数几笔大交易？）
   - 阶段分布（漏斗形态是否健康？）

5. **使用模板记录：** 使用 `assets/pipeline_review_template.md`

6. **行动项：** 处理老化交易，重新分散销售渠道集中度，填补覆盖缺口

### 预测准确性复盘

每月或每季度使用，以评估和改进预测纪律。

1. **核对输入数据：** 在运行前，确认所有预测周期都有对应的实际值，且没有缺失周期。

2. **生成准确性报告：**
   ```bash
   python scripts/forecast_accuracy_tracker.py forecast_history.json --format text
   ```

3. **将实际值与 CRM 中的赢单记录交叉核对**，再得出结论。

4. **分析模式：**
   - MAPE 是否呈下降趋势（改善）？
   - 哪些销售代表或细分市场的误差率最高？
   - 是否存在系统性的高估或低估？

5. **使用模板记录：** 使用 `assets/forecast_report_template.md`

6. **改进行动：** 辅导高偏差的销售代表，调整方法，改善数据卫生

### GTM 效率审计

每季度或在董事会准备期间使用，以评估上市效率。

1. **核对输入数据：** 在运行前，确认收入、成本和客户数据与财务记录一致。

2. **计算效率指标：**
   ```bash
   python scripts/gtm_efficiency_calculator.py quarterly_data.json --format text
   ```

3. **将计算出的 ARR 和支出总量与你的财务系统交叉核对**，再分享结果。

4. **对标目标：**
   - Magic Number (>0.75)
   - LTV:CAC (>3:1)
   - CAC Payback (<18 months)
   - Rule of 40 (>40%)

5. **使用模板记录：** 使用 `assets/gtm_dashboard_template.md`

6. **战略决策：** 调整支出分配，优化渠道，改善留存

### 季度业务回顾

将这三个工具结合起来，进行全面的 QBR 分析。

1. 运行 pipeline analyzer 进行前瞻性的覆盖分析
2. 运行 forecast tracker 进行回溯性的准确性分析
3. 运行 GTM calculator 进行效率基准对标
4. 将销售渠道健康状况与预测准确性交叉参照
5. 将 GTM 效率指标与增长目标对齐

---

## 参考文档

| 参考 | 描述 |
|-----------|-------------|
| [RevOps Metrics Guide](references/revops-metrics-guide.md) | 完整的指标层级、定义、公式和解读 |
| [Pipeline Management Framework](references/pipeline-management-framework.md) | 销售渠道最佳实践、阶段定义、转化基准 |
| [GTM Efficiency Benchmarks](references/gtm-efficiency-benchmarks.md) | 按阶段的 SaaS 基准、行业标准、改进策略 |

---

## 模板

| 模板 | 使用场景 |
|----------|----------|
| [Pipeline Review Template](assets/pipeline_review_template.md) | 每周/每月销售渠道检查文档 |
| [Forecast Report Template](assets/forecast_report_template.md) | 预测准确性报告与趋势分析 |
| [GTM Dashboard Template](assets/gtm_dashboard_template.md) | 供管理层审阅的 GTM 效率仪表盘 |
| [Sample Pipeline Data](assets/sample_pipeline_data.json) | pipeline_analyzer.py 的示例输入 |
| [Expected Output](assets/expected_output.json) | pipeline_analyzer.py 的参考输出 |
