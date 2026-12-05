---
name: brand-analyzer
description: 分析品牌以生成全面的品牌标识配置文件 (JSON)。当用户想要分析品牌、创建品牌档案或需要品牌数据来生成广告时使用。存储配置文件以便在 Ad-Ready、Morpheus 和其他创意工作流程中重复使用。可以列出现有的配置文件并更新它们。
description_en: "Analyze brands to generate comprehensive brand identity profiles (JSON). Used when the user wants to analyze a brand, create a brand profile, or needs brand data to generate ads. Store configuration files for reuse in Ad-Ready, Morpheus, and other creative Workflow processes. Existing configuration files can be listed and updated."
description_ar: "تحليل العلامات التجارية لإنشاء ملفات تعريف شاملة لهوية العلامة التجارية (JSON). يُستخدم عندما يريد المستخدم تحليل علامة تجارية، أو إنشاء ملف تعريف للعلامة التجارية، أو يحتاج إلى بيانات العلامة التجارية لإنشاء الإعلانات. قم بتخزين ملفات التكوين لإعادة استخدامها في Ad-Ready، وMorpheus، وعمليات سير العمل الإبداعية الأخرى. يمكن سرد ملفات التكوين الموجودة وتحديثها."
description_ms: "Analisis jenama untuk menjana profil identiti jenama menyeluruh (JSON). Gunakan apabila pengguna ingin menganalisis jenama, mencipta profil jenama atau memerlukan data jenama untuk menjana iklan. Simpan profil untuk kegunaan semula dalam Ad-Ready, Morpheus dan Aliran Kerja kreatif lain. Boleh menyenaraikan profil sedia ada dan mengemas kininya."
description_vi: "Phân tích thương hiệu để tạo hồ sơ nhận diện thương hiệu toàn diện (JSON). Sử dụng khi người dùng muốn phân tích thương hiệu, tạo hồ sơ thương hiệu hoặc cần dữ liệu thương hiệu để tạo quảng cáo. Lưu hồ sơ để tái sử dụng trong Ad-Ready, Morpheus và các Quy trình trình sáng tạo khác. Có thể liệt kê các hồ sơ hiện có và cập nhật chúng."

---

# Brand Analyzer: AI Brand Identity Profiler

Analyze any brand to generate a comprehensive brand identity JSON profile using Gemini Flash with Google Search grounding.

## Overview

Brand Analyzer creates structured brand identity profiles by:
1. **Researching** the brand via Google Search (official data, campaigns, visual identity)
2. **Analyzing** brand behavior, visual patterns, photography style, tone of voice
3. **Generating** a complete JSON profile following the standard template
4. **Storing** the profile for reuse across all creative workflows

## When to Use

- User asks to "analyze a brand" or "create a brand profile"
- Before running Ad-Ready when the brand isn't in the catalog
- When the user mentions a brand that doesn't have a profile yet
- To update/refresh an existing brand profile

## Quick Commands

### Analyze a brand and save to file
```bash
GEMINI_API_KEY="$KEY" uv run {baseDir}/scripts/analyze.py \
  --brand "Brand Name" \
  --output ./brands/Brand_Name.json
```

### Analyze and auto-save to Ad-Ready brands catalog
```bash
GEMINI_API_KEY="$KEY" uv run {baseDir}/scripts/analyze.py \
  --brand "Heredero Gin" \
  --auto-save
```

The `--auto-save` flag automatically saves to `~/clawd/ad-ready/configs/Brands/{Brand_Name}.json`

### Print to stdout
```bash
GEMINI_API_KEY="$KEY" uv run {baseDir}/scripts/analyze.py --brand "Nike"
```

## Inputs

| Input | Required | Description |
|-------|----------|-------------|
| `--brand` | ✅ | Brand name to analyze |
| `--output` | Optional | Output file path (default: stdout) |
| `--auto-save` | Optional | Auto-save to Ad-Ready brands catalog |
| `--api-key` | Optional | Gemini API key (or set `GEMINI_API_KEY` env var) |

## Output Format

The generated JSON follows the standard brand identity template used by Ad-Ready:

```json
{
  "brand_info": { "name", "tagline", "category", "positioning", "vision", "mission", "origin_story" },
  "brand_values": { "core_values", "brand_promise", "differentiators", "non_negotiables" },
  "target_audience": { "demographics", "psychographics" },
  "tone_of_voice": { "personality_traits", "communication_style", "language_register", ... },
  "visual_identity": { "logo", "color_system", "typography", "layout_principles" },
  "photography": { "style", "technical" },
  "campaign_guidelines": { "visual_tone", "model_casting", "product_presentation", ... },
  "brand_behavior": { "do_dont", "immutability" },
  "channel_expression": { "retail", "digital", "print" },
  "compliance": { ... }
}
```

## Integration with Other Workflows

### Ad-Ready
Brand profiles are automatically available as `brand_profile` options when generating ads.

### Morpheus Fashion Design
Brand visual identity (colors, photography style, tone) can inform Morpheus campaigns.

### Custom Workflows
Load any brand profile JSON to extract visual identity, tone of voice, or campaign guidelines for any creative task.

## Analysis Methodology

The analyzer follows a 3-phase approach:

### Phase 1: Official Research (via Google Search)
- Brand website, corporate pages, official communications
- Locks canonical data: name, founding, positioning, vision, mission, tagline

### Phase 2: Campaign Research (via Google Search)
- Google Images and Pinterest for advertising campaigns
- Identifies 10+ distinct campaigns
- Treats them as analytical reference material

### Phase 3: Deductive Visual Analysis
- Cross-sectional analysis of visual patterns
- Identifies recurring photography style, color systems, typography
- Fills visual identity fields not covered by official data

## API Key

Uses Gemini API. Set via:
- `GEMINI_API_KEY` environment variable
- `--api-key` flag

---

## 中文说明

# Brand Analyzer：AI 品牌标识分析器

使用带 Google Search 接地（grounding）的 Gemini Flash，分析任意品牌以生成全面的品牌标识 JSON 档案。

## 概览

Brand Analyzer 通过以下方式创建结构化的品牌标识档案：
1. **研究** 品牌——通过 Google Search（官方数据、营销活动、视觉标识）
2. **分析** 品牌行为、视觉模式、摄影风格、语气调性
3. **生成** 遵循标准模板的完整 JSON 档案
4. **存储** 档案以便在所有创意工作流程中复用

## 何时使用

- 用户要求"分析某个品牌"或"创建品牌档案"
- 在运行 Ad-Ready 之前，当该品牌尚未在目录中时
- 当用户提及某个尚无档案的品牌时
- 用于更新/刷新现有品牌档案

## 快捷命令

### 分析品牌并保存到文件
```bash
GEMINI_API_KEY="$KEY" uv run {baseDir}/scripts/analyze.py \
  --brand "Brand Name" \
  --output ./brands/Brand_Name.json
```

### 分析并自动保存到 Ad-Ready 品牌目录
```bash
GEMINI_API_KEY="$KEY" uv run {baseDir}/scripts/analyze.py \
  --brand "Heredero Gin" \
  --auto-save
```

`--auto-save` 标志会自动保存到 `~/clawd/ad-ready/configs/Brands/{Brand_Name}.json`

### 打印到标准输出
```bash
GEMINI_API_KEY="$KEY" uv run {baseDir}/scripts/analyze.py --brand "Nike"
```

## 输入

| 输入 | 必填 | 说明 |
|-------|----------|-------------|
| `--brand` | ✅ | 要分析的品牌名称 |
| `--output` | 可选 | 输出文件路径（默认：标准输出） |
| `--auto-save` | 可选 | 自动保存到 Ad-Ready 品牌目录 |
| `--api-key` | 可选 | Gemini API 密钥（或设置 `GEMINI_API_KEY` 环境变量） |

## 输出格式

生成的 JSON 遵循 Ad-Ready 使用的标准品牌标识模板：

```json
{
  "brand_info": { "name", "tagline", "category", "positioning", "vision", "mission", "origin_story" },
  "brand_values": { "core_values", "brand_promise", "differentiators", "non_negotiables" },
  "target_audience": { "demographics", "psychographics" },
  "tone_of_voice": { "personality_traits", "communication_style", "language_register", ... },
  "visual_identity": { "logo", "color_system", "typography", "layout_principles" },
  "photography": { "style", "technical" },
  "campaign_guidelines": { "visual_tone", "model_casting", "product_presentation", ... },
  "brand_behavior": { "do_dont", "immutability" },
  "channel_expression": { "retail", "digital", "print" },
  "compliance": { ... }
}
```

## 与其他工作流程的集成

### Ad-Ready
在生成广告时，品牌档案会自动作为 `brand_profile` 选项提供。

### Morpheus Fashion Design
品牌视觉标识（颜色、摄影风格、调性）可为 Morpheus 营销活动提供参考。

### 自定义工作流程
加载任意品牌档案 JSON，为任何创意任务提取视觉标识、语气调性或营销活动指南。

## 分析方法论

分析器遵循三阶段方法：

### 阶段 1：官方研究（通过 Google Search）
- 品牌网站、企业页面、官方传播内容
- 锁定权威数据：名称、创立、定位、愿景、使命、标语

### 阶段 2：营销活动研究（通过 Google Search）
- Google Images 和 Pinterest 上的广告营销活动
- 识别 10 个以上不同的营销活动
- 将其作为分析参考材料

### 阶段 3：演绎式视觉分析
- 对视觉模式进行横向分析
- 识别反复出现的摄影风格、配色体系、字体排印
- 填充官方数据未覆盖的视觉标识字段

## API 密钥

使用 Gemini API。通过以下方式设置：
- `GEMINI_API_KEY` 环境变量
- `--api-key` 标志
