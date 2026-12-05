---
name: "campaign-analytics"
description: 通过多点触控归因、漏斗转化分析和投资回报率计算来分析营销活动绩效，以实现营销优化。在分析营销活动、广告效果、归因模型、转化率或跨渠道计算营销投资回报率、广告支出回报率、每次转化费用和活动指标时使用。
description_en: "Analyze campaign performance with multi-touch attribution, funnel conversion analysis, and ROI calculations for marketing optimization. Use when analyzing campaigns, ad performance, attribution models, conversion rates or calculating marketing ROI, ROAS, CPA and campaign metrics across channels."
description_ar: "قم بتحليل أداء الحملة باستخدام إسناد اللمس المتعدد، وتحليل تحويل المسار، وحسابات عائد الاستثمار لتحسين التسويق. يُستخدم عند تحليل الحملات أو أداء الإعلان أو نماذج الإسناد أو معدلات التحويل أو حساب عائد الاستثمار التسويقي وعائد النفقات الإعلانية وتكلفة الاكتساب ومقاييس الحملة عبر القنوات."
description_ms: "Analisis prestasi kempen pemasaran melalui atribusi berbilang sentuhan, analisis penukaran funnel dan pengiraan pulangan pelaburan untuk pengoptimuman pemasaran. Gunakan apabila menganalisis kempen pemasaran, keberkesanan iklan, model atribusi, kadar penukaran atau mengira ROI pemasaran merentas saluran, ROAS, kos setiap penukaran dan metrik kempen."
description_vi: "Phân tích hiệu suất chiến dịch tiếp thị thông qua phân bổ đa điểm chạm, phân tích chuyển đổi phễu và tính toán lợi tức đầu tư để tối ưu hóa tiếp thị. Sử dụng khi phân tích chiến dịch tiếp thị, hiệu quả quảng cáo, mô hình phân bổ, tỷ lệ chuyển đổi hoặc tính toán lợi tức đầu tư tiếp thị đa kênh, lợi tức chi tiêu quảng cáo, chi phí mỗi chuyển đổi và chỉ số chiến dịch."
license: MIT
metadata:
  version: 1.0.0
  author: Alireza Rezvani
  category: marketing
  domain: campaign-analytics
  updated: 2026-02-06
  python-tools: attribution_analyzer.py, funnel_analyzer.py, campaign_roi_calculator.py
  tech-stack: marketing-analytics, attribution-modeling
---

# Campaign Analytics

Production-grade campaign performance analysis with multi-touch attribution modeling, funnel conversion analysis, and ROI calculation. Three Python CLI tools provide deterministic, repeatable analytics using standard library only -- no external dependencies, no API calls, no ML models.

---

## Input Requirements

All scripts accept a JSON file as positional input argument. See `assets/sample_campaign_data.json` for complete examples.

### Attribution Analyzer

```json
{
  "journeys": [
    {
      "journey_id": "j1",
      "touchpoints": [
        {"channel": "organic_search", "timestamp": "2025-10-01T10:00:00", "interaction": "click"},
        {"channel": "email", "timestamp": "2025-10-05T14:30:00", "interaction": "open"},
        {"channel": "paid_search", "timestamp": "2025-10-08T09:15:00", "interaction": "click"}
      ],
      "converted": true,
      "revenue": 500.00
    }
  ]
}
```

### Funnel Analyzer

```json
{
  "funnel": {
    "stages": ["Awareness", "Interest", "Consideration", "Intent", "Purchase"],
    "counts": [10000, 5200, 2800, 1400, 420]
  }
}
```

### Campaign ROI Calculator

```json
{
  "campaigns": [
    {
      "name": "Spring Email Campaign",
      "channel": "email",
      "spend": 5000.00,
      "revenue": 25000.00,
      "impressions": 50000,
      "clicks": 2500,
      "leads": 300,
      "customers": 45
    }
  ]
}
```

### Input Validation

Before running scripts, verify your JSON is valid and matches the expected schema. Common errors:

- **Missing required keys** (e.g., `journeys`, `funnel.stages`, `campaigns`) → script exits with a descriptive `KeyError`
- **Mismatched array lengths** in funnel data (`stages` and `counts` must be the same length) → raises `ValueError`
- **Non-numeric monetary values** in ROI data → raises `TypeError`

Use `python -m json.tool your_file.json` to validate JSON syntax before passing it to any script.

---

## Output Formats

All scripts support two output formats via the `--format` flag:

- `--format text` (default): Human-readable tables and summaries for review
- `--format json`: Machine-readable JSON for integrations and pipelines

---

## Typical Analysis Workflow

For a complete campaign review, run the three scripts in sequence:

```bash
# Step 1 — Attribution: understand which channels drive conversions
python scripts/attribution_analyzer.py campaign_data.json --model time-decay

# Step 2 — Funnel: identify where prospects drop off on the path to conversion
python scripts/funnel_analyzer.py funnel_data.json

# Step 3 — ROI: calculate profitability and benchmark against industry standards
python scripts/campaign_roi_calculator.py campaign_data.json
```

Use attribution results to identify top-performing channels, then focus funnel analysis on those channels' segments, and finally validate ROI metrics to prioritize budget reallocation.

---

## How to Use

### Attribution Analysis

```bash
# Run all 5 attribution models
python scripts/attribution_analyzer.py campaign_data.json

# Run a specific model
python scripts/attribution_analyzer.py campaign_data.json --model time-decay

# JSON output for pipeline integration
python scripts/attribution_analyzer.py campaign_data.json --format json

# Custom time-decay half-life (default: 7 days)
python scripts/attribution_analyzer.py campaign_data.json --model time-decay --half-life 14
```

### Funnel Analysis

```bash
# Basic funnel analysis
python scripts/funnel_analyzer.py funnel_data.json

# JSON output
python scripts/funnel_analyzer.py funnel_data.json --format json
```

### Campaign ROI Calculation

```bash
# Calculate ROI metrics for all campaigns
python scripts/campaign_roi_calculator.py campaign_data.json

# JSON output
python scripts/campaign_roi_calculator.py campaign_data.json --format json
```

---

## Scripts

### 1. attribution_analyzer.py

Implements five industry-standard attribution models to allocate conversion credit across marketing channels:

| Model | Description | Best For |
|-------|-------------|----------|
| First-Touch | 100% credit to first interaction | Brand awareness campaigns |
| Last-Touch | 100% credit to last interaction | Direct response campaigns |
| Linear | Equal credit to all touchpoints | Balanced multi-channel evaluation |
| Time-Decay | More credit to recent touchpoints | Short sales cycles |
| Position-Based | 40/20/40 split (first/middle/last) | Full-funnel marketing |

### 2. funnel_analyzer.py

Analyzes conversion funnels to identify bottlenecks and optimization opportunities:

- Stage-to-stage conversion rates and drop-off percentages
- Automatic bottleneck identification (largest absolute and relative drops)
- Overall funnel conversion rate
- Segment comparison when multiple segments are provided

### 3. campaign_roi_calculator.py

Calculates comprehensive ROI metrics with industry benchmarking:

- **ROI**: Return on investment percentage
- **ROAS**: Return on ad spend ratio
- **CPA**: Cost per acquisition
- **CPL**: Cost per lead
- **CAC**: Customer acquisition cost
- **CTR**: Click-through rate
- **CVR**: Conversion rate (leads to customers)
- Flags underperforming campaigns against industry benchmarks

---

## Reference Guides

| Guide | Location | Purpose |
|-------|----------|---------|
| Attribution Models Guide | `references/attribution-models-guide.md` | Deep dive into 5 models with formulas, pros/cons, selection criteria |
| Campaign Metrics Benchmarks | `references/campaign-metrics-benchmarks.md` | Industry benchmarks by channel and vertical for CTR, CPC, CPM, CPA, ROAS |
| Funnel Optimization Framework | `references/funnel-optimization-framework.md` | Stage-by-stage optimization strategies, common bottlenecks, best practices |

---

## Best Practices

1. **Use multiple attribution models** -- Compare at least 3 models to triangulate channel value; no single model tells the full story.
2. **Set appropriate lookback windows** -- Match your time-decay half-life to your average sales cycle length.
3. **Segment your funnels** -- Compare segments (channel, cohort, geography) to identify performance drivers.
4. **Benchmark against your own history first** -- Industry benchmarks provide context, but historical data is the most relevant comparison.
5. **Run ROI analysis at regular intervals** -- Weekly for active campaigns, monthly for strategic review.
6. **Include all costs** -- Factor in creative, tooling, and labor costs alongside media spend for accurate ROI.
7. **Document A/B tests rigorously** -- Use the provided template to ensure statistical validity and clear decision criteria.

---

## Limitations

- **No statistical significance testing** -- Scripts provide descriptive metrics only; p-value calculations require external tools.
- **Standard library only** -- No advanced statistical libraries. Suitable for most campaign sizes but not optimized for datasets exceeding 100K journeys.
- **Offline analysis** -- Scripts analyze static JSON snapshots; no real-time data connections or API integrations.
- **Single-currency** -- All monetary values assumed to be in the same currency; no currency conversion support.
- **Simplified time-decay** -- Exponential decay based on configurable half-life; does not account for weekday/weekend or seasonal patterns.
- **No cross-device tracking** -- Attribution operates on provided journey data as-is; cross-device identity resolution must be handled upstream.

## Related Skills

- **analytics-tracking**: For setting up tracking. NOT for analyzing data (that's this skill).
- **ab-test-setup**: For designing experiments to test what analytics reveals.
- **marketing-ops**: For routing insights to the right execution skill.
- **paid-ads**: For optimizing ad spend based on analytics findings.

---

## 中文说明

# 营销活动分析（Campaign Analytics）

生产级的营销活动绩效分析，具备多点触控归因建模、漏斗转化分析和投资回报率计算能力。三个 Python 命令行工具仅使用标准库提供确定性、可复现的分析——无外部依赖、无 API 调用、无 ML 模型。

---

## 输入要求

所有脚本都接受一个 JSON 文件作为位置输入参数。完整示例见 `assets/sample_campaign_data.json`。

### 归因分析器（Attribution Analyzer）

```json
{
  "journeys": [
    {
      "journey_id": "j1",
      "touchpoints": [
        {"channel": "organic_search", "timestamp": "2025-10-01T10:00:00", "interaction": "click"},
        {"channel": "email", "timestamp": "2025-10-05T14:30:00", "interaction": "open"},
        {"channel": "paid_search", "timestamp": "2025-10-08T09:15:00", "interaction": "click"}
      ],
      "converted": true,
      "revenue": 500.00
    }
  ]
}
```

### 漏斗分析器（Funnel Analyzer）

```json
{
  "funnel": {
    "stages": ["Awareness", "Interest", "Consideration", "Intent", "Purchase"],
    "counts": [10000, 5200, 2800, 1400, 420]
  }
}
```

### 营销活动 ROI 计算器（Campaign ROI Calculator）

```json
{
  "campaigns": [
    {
      "name": "Spring Email Campaign",
      "channel": "email",
      "spend": 5000.00,
      "revenue": 25000.00,
      "impressions": 50000,
      "clicks": 2500,
      "leads": 300,
      "customers": 45
    }
  ]
}
```

### 输入校验

在运行脚本之前，请确认你的 JSON 有效且符合预期结构。常见错误：

- **缺少必需的键**（例如 `journeys`、`funnel.stages`、`campaigns`）→ 脚本以描述性的 `KeyError` 退出
- 漏斗数据中**数组长度不匹配**（`stages` 和 `counts` 必须长度相同）→ 抛出 `ValueError`
- ROI 数据中**货币值非数字** → 抛出 `TypeError`

在将 JSON 传给任何脚本之前，使用 `python -m json.tool your_file.json` 来校验其语法。

---

## 输出格式

所有脚本都通过 `--format` 标志支持两种输出格式：

- `--format text`（默认）：供查阅的人类可读表格和摘要
- `--format json`：供集成和流水线使用的机器可读 JSON

---

## 典型分析工作流

要进行一次完整的营销活动复盘，请按顺序运行这三个脚本：

```bash
# Step 1 — Attribution: understand which channels drive conversions
python scripts/attribution_analyzer.py campaign_data.json --model time-decay

# Step 2 — Funnel: identify where prospects drop off on the path to conversion
python scripts/funnel_analyzer.py funnel_data.json

# Step 3 — ROI: calculate profitability and benchmark against industry standards
python scripts/campaign_roi_calculator.py campaign_data.json
```

用归因结果识别表现最佳的渠道，然后将漏斗分析聚焦于这些渠道的细分，最后校验 ROI 指标以优先安排预算的重新分配。

---

## 如何使用

### 归因分析

```bash
# Run all 5 attribution models
python scripts/attribution_analyzer.py campaign_data.json

# Run a specific model
python scripts/attribution_analyzer.py campaign_data.json --model time-decay

# JSON output for pipeline integration
python scripts/attribution_analyzer.py campaign_data.json --format json

# Custom time-decay half-life (default: 7 days)
python scripts/attribution_analyzer.py campaign_data.json --model time-decay --half-life 14
```

### 漏斗分析

```bash
# Basic funnel analysis
python scripts/funnel_analyzer.py funnel_data.json

# JSON output
python scripts/funnel_analyzer.py funnel_data.json --format json
```

### 营销活动 ROI 计算

```bash
# Calculate ROI metrics for all campaigns
python scripts/campaign_roi_calculator.py campaign_data.json

# JSON output
python scripts/campaign_roi_calculator.py campaign_data.json --format json
```

---

## 脚本

### 1. attribution_analyzer.py

实现五种业界标准的归因模型，将转化的功劳分配到各个营销渠道：

| 模型 | 描述 | 最适合 |
|-------|-------------|----------|
| First-Touch | 首次互动获得 100% 功劳 | 品牌认知营销活动 |
| Last-Touch | 最后一次互动获得 100% 功劳 | 直接响应营销活动 |
| Linear | 所有触点平均分配功劳 | 均衡的多渠道评估 |
| Time-Decay | 越近的触点功劳越多 | 短销售周期 |
| Position-Based | 40/20/40 分配（首/中/末） | 全漏斗营销 |

### 2. funnel_analyzer.py

分析转化漏斗，识别瓶颈和优化机会：

- 阶段间转化率和流失百分比
- 自动识别瓶颈（最大的绝对和相对降幅）
- 整体漏斗转化率
- 提供多个细分时进行细分对比

### 3. campaign_roi_calculator.py

计算全面的 ROI 指标并进行行业基准对标：

- **ROI**：投资回报率百分比
- **ROAS**：广告支出回报率
- **CPA**：每次获取成本
- **CPL**：每条线索成本
- **CAC**：客户获取成本
- **CTR**：点击率
- **CVR**：转化率（线索到客户）
- 对照行业基准标记表现不佳的营销活动

---

## 参考指南

| 指南 | 位置 | 用途 |
|-------|----------|---------|
| Attribution Models Guide | `references/attribution-models-guide.md` | 深入讲解 5 种模型的公式、优缺点、选择标准 |
| Campaign Metrics Benchmarks | `references/campaign-metrics-benchmarks.md` | 按渠道和垂直行业划分的 CTR、CPC、CPM、CPA、ROAS 行业基准 |
| Funnel Optimization Framework | `references/funnel-optimization-framework.md` | 逐阶段的优化策略、常见瓶颈、最佳实践 |

---

## 最佳实践

1. **使用多个归因模型** —— 至少对比 3 种模型来三角验证渠道价值；没有单一模型能讲完整个故事。
2. **设置合适的回溯窗口** —— 让你的 time-decay 半衰期与平均销售周期长度相匹配。
3. **对漏斗进行细分** —— 对比各细分（渠道、同期群、地域），以识别绩效驱动因素。
4. **先与自己的历史对标** —— 行业基准提供背景参照，但历史数据才是最相关的比较对象。
5. **定期运行 ROI 分析** —— 进行中的营销活动每周一次，战略复盘每月一次。
6. **计入所有成本** —— 在媒体支出之外，连同创意、工具和人力成本一并计入，以得到准确的 ROI。
7. **严谨记录 A/B 测试** —— 使用提供的模板，以确保统计有效性和清晰的决策标准。

---

## 局限性

- **无统计显著性检验** —— 脚本仅提供描述性指标；p 值计算需要外部工具。
- **仅标准库** —— 没有高级统计库。适用于大多数活动规模，但未针对超过 10 万条旅程的数据集做优化。
- **离线分析** —— 脚本分析静态的 JSON 快照；无实时数据连接或 API 集成。
- **单一币种** —— 所有货币值都假定为同一币种；不支持货币换算。
- **简化的 time-decay** —— 基于可配置半衰期的指数衰减；不考虑工作日/周末或季节性模式。
- **无跨设备追踪** —— 归因按所提供的旅程数据原样运作；跨设备身份解析必须在上游处理。

## 相关技能

- **analytics-tracking**：用于搭建追踪。不用于分析数据（那是本技能的职责）。
- **ab-test-setup**：用于设计实验，以检验分析所揭示的内容。
- **marketing-ops**：用于将洞察路由到正确的执行技能。
- **paid-ads**：用于基于分析发现优化广告支出。
