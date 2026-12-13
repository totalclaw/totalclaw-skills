---
name: "业务线主管"
description: "本技能包含 1 个数据看板提示词，适用于 业务线主管（管理层）日常数据分析和汇报场景。提示词配合 Chart.js 构建深色主题 HTML 可视化看板，支持 CSV 数据文件接入。"
description_en: "Contains one data dashboard prompt for business line managers (management) in daily data analysis and reporting. The prompt uses Chart.js to build a dark-themed HTML dashboard and supports CSV data files."
description_ar: "يتضمن تعليمة واحدة للوحة بيانات موجهة لمديري خطوط الأعمال (الإدارة) في تحليل البيانات وإعداد التقارير اليومية. تستخدم التعليمة Chart.js لبناء لوحة HTML بسمة داكنة وتدعم ملفات بيانات CSV."
description_ms: "Mengandungi satu gesaan papan pemuka data untuk pengurus barisan perniagaan (pengurusan) dalam analisis data dan pelaporan harian. Gesaan ini menggunakan Chart.js untuk membina papan pemuka HTML bertema gelap dan menyokong fail data CSV."
description_vi: "Gồm một lời nhắc bảng điều khiển dữ liệu dành cho quản lý mảng kinh doanh (cấp quản lý) trong phân tích dữ liệu và báo cáo hằng ngày. Lời nhắc dùng Chart.js để dựng bảng điều khiển HTML giao diện tối, hỗ trợ tệp dữ liệu CSV."
---

# 业务线主管

## Metadata

| 字段 | 值 |
|------|-----|
| name | 业务线主管 |
| dept | 管理层 |
| dept_code | personal-productivity |
| type | prompt-skill |
| source | 各岗位看板提示词手册（CED AI 内部文件） |

## Description

本技能包含 1 个数据看板提示词，适用于 业务线主管（管理层）日常数据分析和汇报场景。提示词配合 Chart.js 构建深色主题 HTML 可视化看板，支持 CSV 数据文件接入。

## Prompts

### 提示词

```
我是业务线主管，请帮我开发一个集团综合数据大盘，保存为 dashboard.html。

数据来源（多个 CSV 文件）：
- data/收入.csv：字段：月份、公司名称、VIP收入、广告收入
- data/运营.csv：字段：月份、公司名称、MAU、充值率、留存率
- data/人力.csv：字段：月份、公司名称、在职人数、月离职率

模块要求：
1. 最顶部的红绿灯预警面板：读取所有数据，自动判断哪些指标异常（超阈值）用红色标注，正常用绿色，共 12 个核心指标，一眼扫完
2. 7 家子公司本月收入对比柱状图（恒睿/悦达/无极/瑞升/逸品/领航/鼎丰），标注均值线
3. 集团近 6 个月总收入折线图（VIP充值 vs 广告收入叠加）
4. 3x3 卡片网格：显示各业务线关键指标（MAU/充值率/离职率），超过预警值的卡片整体变红
5. OKR 进度条：读取 data/OKR.csv（字段：OKR名称、目标值、当前值），每条 OKR 一个进度条

风格：深色权威感，主色调金色（#D97706），大字体数字，给管理层看的高级感，Chart.js。
```



## Usage

将上述提示词直接粘贴到支持 OpenClaw 的对话界面中，配合对应的 CSV 数据文件即可生成对应的数据看板。

## Data Files

使用前需准备对应的 CSV 数据文件，放入项目 data/ 目录，文件名与提示词内字段对应。

## Source

来源：各岗位看板提示词手册（截止 2026年4月4日提交，通知编号 GHQ-2026-0327-AI-L）