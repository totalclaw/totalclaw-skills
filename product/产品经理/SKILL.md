---
name: "产品经理"
description: "本技能包含 1 个数据看板提示词，适用于 产品经理（产品）日常数据分析和汇报场景。提示词配合 Chart.js 构建深色主题 HTML 可视化看板，支持 CSV 数据文件接入。"
description_en: "This skill includes 1 data dashboard prompt, suitable for product manager (product) daily data analysis and reporting scenarios. The prompt works with Chart.js to build dark-themed HTML visualization dashboards and supports CSV data file integration."
description_ar: "تتضمن هذه المهارة موجّهًا واحدًا للوحة معلومات بيانات، مناسب لسيناريوهات التحليل اليومي وإعداد التقارير لدى مديري المنتجات. يستخدم الموجّه Chart.js لبناء لوحة معلومات مرئية HTML بسمة داكنة، ويدعم ربط ملفات بيانات CSV."
description_ms: "Kemahiran ini mengandungi 1 gesaan papan pemuka data, sesuai untuk senario analisis data dan pelaporan harian pengurus produk (produk). Gesaan ini bekerjasama dengan Chart.js untuk membina papan pemuka visualisasi HTML bertema gelap, menyokong penyambungan fail data CSV."
description_vi: "Kỹ năng này gồm 1 prompt bảng điều khiển dữ liệu, phù hợp cho các tình huống phân tích và báo cáo dữ liệu hàng ngày của quản lý sản phẩm (sản phẩm). Prompt kết hợp với Chart.js để xây dựng bảng điều khiển trực quan HTML chủ đề tối, hỗ trợ kết nối tệp dữ liệu CSV."
---

# 产品经理

## Metadata

| 字段 | 值 |
|------|-----|
| name | 产品经理 |
| dept | 产品 |
| dept_code | product |
| type | prompt-skill |
| source | 各岗位看板提示词手册（CED AI 内部文件） |

## Description

本技能包含 1 个数据看板提示词，适用于 产品经理（产品）日常数据分析和汇报场景。提示词配合 Chart.js 构建深色主题 HTML 可视化看板，支持 CSV 数据文件接入。

## Prompts

### 提示词

```
我是产品经理，请用 data/产品数据.csv 帮我开发一个产品迭代看板，保存为 dashboard.html。

字段说明：需求名称、优先级（P0/P1/P2）、计划上线日期、实际上线日期、状态（待开发/开发中/已上线/已延期）、新功能30天使用率(%)。

模块要求：
1. 顶部卡片：本月已上线功能数、延期功能数、当前开发中功能数、Backlog积压数
2. 甘特图（用 HTML 表格模拟）：展示近 3 个月各功能的计划 vs 实际上线时间，延期的显示红色
3. 柱状图：各优先级需求的按时完成率（P0/P1/P2 分开展示）
4. 气泡图：新功能「重要性 vs 使用率」矩阵，使用率<10% 的功能标注「复盘」
5. 表格：当前开发中的功能列表，显示进度、负责人、预计上线日期

风格：深色主题，主色调粉紫（#EC4899），Chart.js。
```



## Usage

将上述提示词直接粘贴到支持 OpenClaw 的对话界面中，配合对应的 CSV 数据文件即可生成对应的数据看板。

## Data Files

使用前需准备对应的 CSV 数据文件，放入项目 data/ 目录，文件名与提示词内字段对应。

## Source

来源：各岗位看板提示词手册（截止 2026年4月4日提交，通知编号 GHQ-2026-0327-AI-L）