---
name: liuren
description: 中国传统的“小六壬”占卜基于当前农历时间。
description_en: >-
  The traditional Chinese "Xiao Liuren" divination is based on the current lunar time.
description_ar: >-
  تعتمد العرافة الصينية التقليدية "Xiao Liuren" على الوقت القمري الحالي.
description_ms: >-
  Ramalan tradisional "Xiao Liu Ren" China berdasarkan masa kalendar lunar semasa.
description_vi: >-
  Bói "Tiểu Lục Nhâm" truyền thống Trung Quốc dựa trên thời gian âm lịch hiện tại.
metadata: {"clawdbot":{"emoji":"⛩️","always":true,"requires":{"bins":["node"]}}}
---

# 小六壬 (Liu Ren) ⛩️

基于当前农历时间（月、日、时）的快速起卦工具。

## Usage

Ask the agent to perform a divination:
- "起一卦"
- "算算现在运势"
- "小六壬"

The skill runs a Node.js script to calculate the lunar date and the corresponding "Liu Ren" sign.

## Script
The logic resides in `liuren.js`.
