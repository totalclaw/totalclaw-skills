---
name: "通用进阶功能"
description: "本技能包含 4 个数据看板提示词，适用于 通用进阶功能（通用）日常数据分析和汇报场景。提示词配合 Chart.js 构建深色主题 HTML 可视化看板，支持 CSV 数据文件接入。"
description_en: "This skill includes 4 data dashboard prompts, suitable for general advanced features (general) daily data analysis and reporting scenarios. The prompts work with Chart.js to build dark-themed HTML visualization dashboards and support CSV data file integration."
description_ar: "تتضمن هذه المهارة 4 مطالبات للوحات بيانات، مناسبة لسيناريوهات التحليل اليومي وإعداد التقارير في الميزات المتقدمة العامة. تُنشئ المطالبات مع Chart.js لوحات تصور HTML بسمة داكنة، وتدعم ربط ملفات بيانات CSV."
description_ms: "Kemahiran ini mengandungi 4 gesaan papan pemuka data, sesuai untuk senario analisis dan pelaporan data harian ciri lanjutan (umum). Gesaan ini bekerjasama dengan Chart.js untuk membina papan pemuka visualisasi HTML bertema gelap, menyokong sambungan fail data CSV."
description_vi: "Kỹ năng này gồm 4 lời nhắc bảng điều khiển dữ liệu, phù hợp cho các tình huống phân tích và báo cáo dữ liệu hàng ngày của tính năng nâng cao (tổng quát). Lời nhắc kết hợp với Chart.js để xây dựng bảng điều khiển trực quan HTML chủ đề tối, hỗ trợ kết nối tệp dữ liệu CSV."
---

# 通用进阶功能

## Metadata

| 字段 | 值 |
|------|-----|
| name | 通用进阶功能 |
| dept | 通用 |
| dept_code | personal-productivity |
| type | prompt-skill |
| source | 各岗位看板提示词手册（CED AI 内部文件） |

## Description

本技能包含 4 个数据看板提示词，适用于 通用进阶功能（通用）日常数据分析和汇报场景。提示词配合 Chart.js 构建深色主题 HTML 可视化看板，支持 CSV 数据文件接入。

## Prompts

### 进阶 A

```
在 dashboard.html 里增加以下功能：
1. 右上角显示「最后更新时间」，格式：2026-04-01 14:30
2. 顶部添加一个「刷新数据」按钮，点击后重新读取 CSV 文件并更新所有图表，不刷新整个页面
3. 页面标题栏（浏览器 Tab）实时显示今日最重要的一个指标数值，例如：DAU: 12,345 - 运营看板
```

### 进阶 B

```
在 dashboard.html 里增加「智能预警」功能：
读取 data/阈值设置.csv（字段：指标名称、预警下限、预警上限），对所有卡片和图表进行检查：
- 当前值低于预警下限：卡片背景变为暗红色，数字变红，右上角显示警告图标
- 当前值高于预警上限：卡片背景变为暗橙色，数字变橙，右上角显示上涨图标
- 页面顶部有一个预警汇总横幅，列出所有异常指标名称（点击可跳转到对应卡片）
```

### 进阶 C

```
在 dashboard.html 底部增加一个「本月数据摘要」区域：
- 自动读取所有 CSV 数据，生成纯文字摘要段落（不是表格）
- 内容格式：本月[指标A]为[X]，较上月[上升/下降][Y%。[指标B]达到[Z]，[高于/低于]预警线。
- 摘要区域有一个「复制文字」按钮，方便粘贴到微信/飞书发给上级
- 摘要文字颜色：好的数据用绿色，需要关注的用橙色，危险的用红色高亮
```

### 进阶 D

```
把 dashboard.html 改成手机端友好的响应式布局：
- 手机屏幕下（宽度<768px）：卡片改为单列排列，图表高度缩小到 220px
- 导航栏增加汉堡菜单，点击展开章节跳转
- 字体在手机上自动放大 10%，确保可读性
- 数字卡片在手机上 2x2 网格排列（不是 4 个一排）
- 图例（Legend）在手机上显示在图表下方，不是右侧
```



## Usage

将上述提示词直接粘贴到支持 OpenClaw 的对话界面中，配合对应的 CSV 数据文件即可生成对应的数据看板。

## Data Files

使用前需准备对应的 CSV 数据文件，放入项目 data/ 目录，文件名与提示词内字段对应。

## Source

来源：各岗位看板提示词手册（截止 2026年4月4日提交，通知编号 GHQ-2026-0327-AI-L）