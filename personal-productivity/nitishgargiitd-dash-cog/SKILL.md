---
name: dash-cog
description: 由 CellCog 提供支持的交互式仪表板和 Web 应用程序。数据可视化、分析仪表板、KPI 跟踪器、图表和图形、交互式 HTML 应用程序、数据浏览器、计算器、游戏。使用 AI 构建 Web 应用程序。实时过滤器，响应式设计。
description_en: "Interactive dashboard and web application powered by CellCog. Data visualization, analytical dashboards, KPI trackers, charts and graphs, interactive HTML applications, data browsers, calculators, games. Build web applications using AI. Live filters, responsive design."
description_ar: "لوحة تحكم تفاعلية وتطبيق ويب مدعوم من CellCog. تصور البيانات، ولوحات المعلومات التحليلية، وتتبع مؤشرات الأداء الرئيسية، والمخططات والرسوم البيانية، وتطبيقات HTML التفاعلية، ومتصفحات البيانات، والآلات الحاسبة، والألعاب. بناء تطبيقات الويب باستخدام الذكاء الاصطناعي. مرشحات حية، تصميم سريع الاستجابة."
description_ms: "Papan pemuka interaktif dan aplikasi web yang dikuasakan oleh CellCog. Visualisasi data, papan pemuka analitik, penjejak KPI, carta dan grafik, aplikasi HTML interaktif, pelayar data, kalkulator, permainan. Bina aplikasi web dengan AI. Penapis masa nyata, reka bentuk responsif."
description_vi: "Bảng điều khiển tương tác và ứng dụng web được cung cấp bởi CellCog. Trực quan hóa dữ liệu, bảng phân tích, trình theo dõi KPI, biểu đồ và đồ thị, ứng dụng HTML tương tác, trình duyệt dữ liệu, máy tính, trò chơi. Xây dựng ứng dụng web bằng AI. Bộ lọc thời gian thực, thiết kế đáp ứng."
metadata:
  openclaw:
    emoji: "📊"
    os: [darwin, linux, windows]
author: CellCog
homepage: https://cellcog.ai
dependencies: [cellcog]
---

# Dash Cog - Interactive Dashboards & Apps Powered by CellCog

Build interactive dashboards, data visualizations, and web apps with AI.

---

## Prerequisites

This skill requires the `cellcog` skill for SDK setup and API calls.

```bash
clawhub install cellcog
```

**Read the cellcog skill first** for SDK setup. This skill shows you what's possible.

**Quick pattern (v1.0+):**
```python
# Fire-and-forget - returns immediately
result = client.create_chat(
    prompt="[your dashboard/app request]",
    notify_session_key="agent:main:main",
    task_label="dashboard-task",
    chat_mode="agent"  # Agent mode handles most dashboards well
)
# Daemon notifies you when complete - do NOT poll
```

---

## What You Can Build

### Analytics Dashboards

Interactive dashboards for data analysis:

- **Sales Dashboard**: "Create an interactive sales analytics dashboard with revenue trends, top products, regional breakdown, and monthly comparisons"
- **Marketing Dashboard**: "Build a marketing performance dashboard showing campaign ROI, channel attribution, and conversion funnels"
- **Financial Dashboard**: "Create a financial overview dashboard with P&L, cash flow, and key financial ratios"
- **HR Dashboard**: "Build an employee analytics dashboard with headcount trends, attrition, and department breakdowns"

### KPI Trackers

Monitor key performance indicators:

- **Business KPIs**: "Create a KPI tracker showing MRR, churn rate, CAC, LTV, and growth metrics"
- **Project KPIs**: "Build a project health dashboard with timeline, budget, resource allocation, and risk indicators"
- **SaaS Metrics**: "Create a SaaS metrics dashboard with activation, retention, and expansion revenue"

### Data Visualizations

Interactive charts and graphs:

- **Time Series**: "Visualize stock price history with interactive zoom and technical indicators"
- **Comparisons**: "Create an interactive bar chart comparing market share across competitors"
- **Geographic**: "Build a map visualization showing sales by region with drill-down"
- **Hierarchical**: "Create a treemap showing budget allocation across departments"
- **Network**: "Visualize relationship data as an interactive network graph"

### Data Explorers

Tools for exploring datasets:

- **Dataset Explorer**: "Create an interactive explorer for this CSV data with filtering, sorting, and charts"
- **Survey Results**: "Build an interactive tool to explore survey responses with cross-tabulation"
- **Log Analyzer**: "Create a log exploration tool with search, filtering, and pattern detection"

### Interactive Apps

Web applications beyond dashboards:

- **Calculators**: "Build an interactive ROI calculator with adjustable inputs and visual output"
- **Configurators**: "Create a product configurator that shows pricing based on selected options"
- **Quizzes**: "Build an interactive quiz app with scoring and result explanations"
- **Timelines**: "Create an interactive timeline of company milestones"

### Games

Simple web-based games:

- **Puzzle Games**: "Create a word puzzle game like Wordle"
- **Memory Games**: "Build a memory matching card game"
- **Trivia**: "Create a trivia game about [topic] with scoring"
- **Arcade Style**: "Build a simple space invaders style game"

---

## Dashboard Features

CellCog dashboards can include:

| Feature | Description |
|---------|-------------|
| **Interactive Charts** | Line, bar, pie, scatter, area, heatmaps, treemaps, and more |
| **Filters** | Date ranges, dropdowns, search, multi-select |
| **KPI Cards** | Key metrics with trends and comparisons |
| **Data Tables** | Sortable, searchable, paginated tables |
| **Drill-Down** | Click to explore deeper levels of data |
| **Responsive Design** | Works on desktop, tablet, and mobile |
| **Dark/Light Themes** | Automatic theme support |

---

## Data Sources

You can provide data via:

1. **Inline data in prompt**: Small datasets described directly
2. **File upload**: CSV, JSON, Excel files via SHOW_FILE
3. **Sample/mock data**: "Generate realistic sample data for a SaaS company"

---

## Chat Mode for Dashboards

Choose based on complexity:

| Scenario | Recommended Mode |
|----------|------------------|
| Standard dashboards, KPI trackers, data visualizations, charts | `"agent"` |
| Complex interactive apps, games, novel data explorers | `"agent team"` |

**Default to `"agent"`** for most dashboard requests. CellCog's agent mode handles charts, tables, filters, and interactivity efficiently.

Reserve `"agent team"` for truly complex applications requiring significant design thinking—like building a novel game mechanic or a highly customized analytical tool with multiple interconnected features.

---

## Example Dashboard Prompts

**Sales analytics dashboard:**
> "Create an interactive sales analytics dashboard with:
> - KPI cards: Total Revenue, Orders, Average Order Value, Growth Rate
> - Line chart: Monthly revenue trend (last 12 months)
> - Bar chart: Revenue by product category
> - Pie chart: Sales by region
> - Data table: Top 10 products by revenue
> 
> Include date range filter. Use this data: [upload CSV or describe data]
> Modern, professional design with blue color scheme."

**Startup metrics dashboard:**
> "Build a SaaS metrics dashboard for a startup showing:
> - MRR and growth rate
> - Customer acquisition funnel (visitors → signups → trials → paid)
> - Churn rate trend
> - LTV:CAC ratio
> - Revenue by plan tier
> 
> Generate realistic sample data for a B2B SaaS company growing from $10K to $100K MRR over 12 months."

**Interactive data explorer:**
> "Create an interactive explorer for this employee dataset [upload CSV]. Include:
> - Searchable, sortable data table
> - Filters for department, location, tenure
> - Charts: headcount by department, salary distribution, tenure histogram
> - Summary statistics panel
> 
> Allow users to download filtered data as CSV."

**Simple game:**
> "Create a Wordle-style word guessing game. 5-letter words, 6 attempts, color feedback (green = correct position, yellow = wrong position, gray = not in word). Include keyboard, game statistics, and share results feature. Clean, modern design."

---

## Tips for Better Dashboards

1. **Prioritize key metrics**: Don't cram everything. Lead with the 3-5 most important KPIs.

2. **Describe the data**: What columns exist? What do they mean? What time period?

3. **Specify chart types**: "Line chart for trends, bar chart for comparisons, pie for composition."

4. **Include interactivity**: "Filter by date range", "Click to drill down", "Hover for details."

5. **Design direction**: "Modern minimal", "Corporate professional", "Playful and colorful", specific color schemes.

6. **Responsive needs**: "Desktop only" vs "Must work on mobile."

---

## 中文说明

# Dash Cog —— 由 CellCog 驱动的交互式仪表板与应用

用 AI 构建交互式仪表板、数据可视化和 Web 应用。

---

## 前置条件

本技能需要 `cellcog` 技能来完成 SDK 设置和 API 调用。

```bash
clawhub install cellcog
```

**请先阅读 cellcog 技能**以了解 SDK 设置。本技能向你展示能做什么。

**快速模式（v1.0+）：**
```python
# Fire-and-forget - returns immediately
result = client.create_chat(
    prompt="[your dashboard/app request]",
    notify_session_key="agent:main:main",
    task_label="dashboard-task",
    chat_mode="agent"  # Agent mode handles most dashboards well
)
# Daemon notifies you when complete - do NOT poll
```

---

## 你能构建什么

### 分析仪表板

用于数据分析的交互式仪表板：

- **销售仪表板**："Create an interactive sales analytics dashboard with revenue trends, top products, regional breakdown, and monthly comparisons"
- **营销仪表板**："Build a marketing performance dashboard showing campaign ROI, channel attribution, and conversion funnels"
- **财务仪表板**："Create a financial overview dashboard with P&L, cash flow, and key financial ratios"
- **HR 仪表板**："Build an employee analytics dashboard with headcount trends, attrition, and department breakdowns"

### KPI 跟踪器

监控关键绩效指标：

- **业务 KPI**："Create a KPI tracker showing MRR, churn rate, CAC, LTV, and growth metrics"
- **项目 KPI**："Build a project health dashboard with timeline, budget, resource allocation, and risk indicators"
- **SaaS 指标**："Create a SaaS metrics dashboard with activation, retention, and expansion revenue"

### 数据可视化

交互式图表和图形：

- **时间序列**："Visualize stock price history with interactive zoom and technical indicators"
- **对比**："Create an interactive bar chart comparing market share across competitors"
- **地理**："Build a map visualization showing sales by region with drill-down"
- **层级**："Create a treemap showing budget allocation across departments"
- **网络**："Visualize relationship data as an interactive network graph"

### 数据浏览器

用于探索数据集的工具：

- **数据集浏览器**："Create an interactive explorer for this CSV data with filtering, sorting, and charts"
- **调查结果**："Build an interactive tool to explore survey responses with cross-tabulation"
- **日志分析器**："Create a log exploration tool with search, filtering, and pattern detection"

### 交互式应用

仪表板之外的 Web 应用：

- **计算器**："Build an interactive ROI calculator with adjustable inputs and visual output"
- **配置器**："Create a product configurator that shows pricing based on selected options"
- **测验**："Build an interactive quiz app with scoring and result explanations"
- **时间线**："Create an interactive timeline of company milestones"

### 游戏

简单的基于 Web 的游戏：

- **益智游戏**："Create a word puzzle game like Wordle"
- **记忆游戏**："Build a memory matching card game"
- **问答**："Create a trivia game about [topic] with scoring"
- **街机风格**："Build a simple space invaders style game"

---

## 仪表板功能

CellCog 仪表板可以包含：

| 功能 | 描述 |
|---------|-------------|
| **交互式图表** | 折线图、柱状图、饼图、散点图、面积图、热力图、矩形树图等等 |
| **过滤器** | 日期范围、下拉菜单、搜索、多选 |
| **KPI 卡片** | 带趋势和对比的关键指标 |
| **数据表** | 可排序、可搜索、分页的表格 |
| **下钻** | 点击以探索更深层的数据 |
| **响应式设计** | 适用于桌面、平板和移动设备 |
| **深色/浅色主题** | 自动主题支持 |

---

## 数据源

你可以通过以下方式提供数据：

1. **提示中的内联数据**：直接描述的小型数据集
2. **文件上传**：通过 SHOW_FILE 上传 CSV、JSON、Excel 文件
3. **样本/模拟数据**："Generate realistic sample data for a SaaS company"

---

## 仪表板的聊天模式

根据复杂度选择：

| 场景 | 推荐模式 |
|----------|------------------|
| 标准仪表板、KPI 跟踪器、数据可视化、图表 | `"agent"` |
| 复杂的交互式应用、游戏、新颖的数据浏览器 | `"agent team"` |

**对大多数仪表板请求，默认使用 `"agent"`。** CellCog 的代理模式能高效处理图表、表格、过滤器和交互性。

将 `"agent team"` 保留给真正复杂、需要大量设计思考的应用 —— 例如构建一种新颖的游戏机制，或一个具有多个互联功能的高度定制化分析工具。

---

## 仪表板提示示例

**销售分析仪表板：**
> "Create an interactive sales analytics dashboard with:
> - KPI cards: Total Revenue, Orders, Average Order Value, Growth Rate
> - Line chart: Monthly revenue trend (last 12 months)
> - Bar chart: Revenue by product category
> - Pie chart: Sales by region
> - Data table: Top 10 products by revenue
> 
> Include date range filter. Use this data: [upload CSV or describe data]
> Modern, professional design with blue color scheme."

**创业公司指标仪表板：**
> "Build a SaaS metrics dashboard for a startup showing:
> - MRR and growth rate
> - Customer acquisition funnel (visitors → signups → trials → paid)
> - Churn rate trend
> - LTV:CAC ratio
> - Revenue by plan tier
> 
> Generate realistic sample data for a B2B SaaS company growing from $10K to $100K MRR over 12 months."

**交互式数据浏览器：**
> "Create an interactive explorer for this employee dataset [upload CSV]. Include:
> - Searchable, sortable data table
> - Filters for department, location, tenure
> - Charts: headcount by department, salary distribution, tenure histogram
> - Summary statistics panel
> 
> Allow users to download filtered data as CSV."

**简单游戏：**
> "Create a Wordle-style word guessing game. 5-letter words, 6 attempts, color feedback (green = correct position, yellow = wrong position, gray = not in word). Include keyboard, game statistics, and share results feature. Clean, modern design."

---

## 打造更好仪表板的提示

1. **优先呈现关键指标**：不要把所有内容塞满。以最重要的 3-5 个 KPI 开头。

2. **描述数据**：存在哪些列？它们的含义是什么？时间范围如何？

3. **指定图表类型**："Line chart for trends, bar chart for comparisons, pie for composition."

4. **加入交互性**："Filter by date range"、"Click to drill down"、"Hover for details."

5. **设计方向**："Modern minimal"、"Corporate professional"、"Playful and colorful"，以及具体的配色方案。

6. **响应式需求**："Desktop only" 还是 "Must work on mobile."
