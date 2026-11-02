# AdMapix — Ad Intelligence & App Analytics Skill

[中文文档](README_CN.md)

All-in-one ad intelligence assistant. Search ad creatives, analyze apps, explore rankings, track downloads/revenue, and get market insights — all through natural language.

## Features

- **Creative Search** — Search ad creatives by keyword, region, media, creative type, with H5 visual results
- **App Analysis** — Look up any app's details, developer info, and ad creative portfolio
- **Rankings** — App Store / Google Play charts, promotion rankings, download rankings, revenue rankings
- **Download & Revenue** — Track download and revenue trends over time (third-party estimates)
- **Ad Distribution** — Analyze where and how an app advertises (countries, media placements, creative formats)
- **Market Analysis** — Industry-level insights by country, media channel, advertiser, and publisher
- **Deep Dive** — Multi-dimensional reports combining all of the above
- **Deep Research** — AI-powered deep analysis for complex queries (multi-app comparisons, market strategy reports, trend analysis). Automatically triggered for questions requiring 2+ API calls, returns structured HTML reports with key findings

## Install

```bash
npx clawhub install admapix
```

## Setup

1. Go to [www.admapix.com](https://www.admapix.com) to register and get your API Key
2. Configure:

```bash
openclaw config set skills.entries.admapix.apiKey "YOUR_ADMAPIX_API_KEY"
```

## Usage Examples

After setup, just tell your AI assistant:

| Category | Example prompts |
|----------|----------------|
| Creative Search | "Search video ads for puzzle games", "Find casual game creatives in Southeast Asia" |
| App Analysis | "Tell me about Temu", "Who is the developer of TikTok?" |
| Rankings | "App Store free chart US", "Top apps by ad spend this week" |
| Downloads | "How are Temu's downloads trending?", "Compare Temu vs SHEIN downloads" |
| Ad Distribution | "Which countries does Temu advertise in?", "What ad channels does this game use?" |
| Market Analysis | "Which country has the most game ads?", "Who are the top game advertisers?" |
| Deep Dive | "Full ad strategy analysis for Temu", "Compare Temu and SHEIN" |
| Deep Research | "Analyze Temu's ad strategy in Southeast Asia", "Compare top 5 casual games' ad performance" |

Supports both **English** and **Chinese** — the assistant responds in your language.

## Deep Research — AI-Powered Intelligence Reports

For complex analytical queries, AdMapix automatically activates its **Deep Research Framework** — a server-side AI research engine that goes far beyond simple API lookups.

**How it works:**

1. The skill classifies your query by complexity. Simple lookups (single search, single ranking) are handled directly. Anything requiring cross-dimensional analysis is routed to Deep Research.
2. The research engine autonomously plans and executes a multi-step investigation — orchestrating dozens of API calls, cross-referencing data sources, and synthesizing findings.
3. Results are delivered as a structured HTML report with key findings summary, ready for sharing or further analysis.

**What triggers Deep Research:**

- Multi-app comparisons: *"Compare Temu, SHEIN, and Wish's ad strategies"*
- Strategy analysis: *"How is this game acquiring users in Japan?"*
- Market intelligence: *"Southeast Asia casual game ad market overview"*
- Trend interpretation: *"Why did this app's downloads spike last week?"*
- Any question requiring 2+ API calls or cross-entity reasoning

**What you get:**

- Structured HTML report with charts and data tables
- Executive summary with key findings
- Cross-dimensional insights (geo × media × creative × time)
- Actionable recommendations based on competitive data

The framework typically completes in 1–5 minutes depending on query complexity. Reports are hosted and shareable via link.

## Links

- Website: [www.admapix.com](https://www.admapix.com)
- GitHub: [github.com/fly0pants/admapix](https://github.com/fly0pants/admapix)

---

Built by [Miaozhisheng](https://www.admapix.com)

---

## 中文说明

# AdMapix — 广告情报与应用分析技能

[中文文档](README_CN.md)

一体化广告情报助手。搜索广告创意、分析应用、探索榜单、追踪下载量/收入，并获取市场洞察——全部通过自然语言完成。

## 功能特性

- **创意搜索** — 按关键词、地区、媒体、创意类型搜索广告创意，提供 H5 可视化结果
- **应用分析** — 查询任意应用的详情、开发者信息和广告创意组合
- **榜单** — App Store / Google Play 排行榜、推广榜、下载榜、收入榜
- **下载与收入** — 追踪下载量和收入随时间的变化趋势（第三方估算）
- **广告投放分布** — 分析某应用在何处、以何种方式投放广告（国家、媒体位、创意形式）
- **市场分析** — 按国家、媒体渠道、广告主和发行商的行业级洞察
- **深度透视** — 综合上述全部维度的多维报告
- **深度研究** — 针对复杂查询（多应用对比、市场策略报告、趋势分析）的 AI 深度分析。对需要 2 次以上 API 调用的问题自动触发，返回带关键发现的结构化 HTML 报告

## 安装

```bash
npx clawhub install admapix
```

## 配置

1. 前往 [www.admapix.com](https://www.admapix.com) 注册并获取你的 API Key
2. 配置：

```bash
openclaw config set skills.entries.admapix.apiKey "YOUR_ADMAPIX_API_KEY"
```

## 使用示例

配置完成后，只需告诉你的 AI 助手：

| 类别 | 示例提示词 |
|----------|----------------|
| 创意搜索 | "Search video ads for puzzle games"、"Find casual game creatives in Southeast Asia" |
| 应用分析 | "Tell me about Temu"、"Who is the developer of TikTok?" |
| 榜单 | "App Store free chart US"、"Top apps by ad spend this week" |
| 下载量 | "How are Temu's downloads trending?"、"Compare Temu vs SHEIN downloads" |
| 广告投放分布 | "Which countries does Temu advertise in?"、"What ad channels does this game use?" |
| 市场分析 | "Which country has the most game ads?"、"Who are the top game advertisers?" |
| 深度透视 | "Full ad strategy analysis for Temu"、"Compare Temu and SHEIN" |
| 深度研究 | "Analyze Temu's ad strategy in Southeast Asia"、"Compare top 5 casual games' ad performance" |

同时支持**英文**和**中文**——助手会用你的语言回复。

## 深度研究 — AI 驱动的情报报告

对于复杂的分析型查询，AdMapix 会自动启动其**深度研究框架**——一个远超简单 API 查询的服务端 AI 研究引擎。

**工作原理：**

1. 该技能按复杂度对你的查询分类。简单查询（单次搜索、单个榜单）直接处理。任何需要跨维度分析的查询都会被路由到深度研究。
2. 研究引擎自主规划并执行多步骤调查——编排数十次 API 调用、交叉比对数据源、综合各项发现。
3. 结果以结构化 HTML 报告的形式交付，附带关键发现摘要，可直接分享或进一步分析。

**什么会触发深度研究：**

- 多应用对比：*"Compare Temu, SHEIN, and Wish's ad strategies"*
- 策略分析：*"How is this game acquiring users in Japan?"*
- 市场情报：*"Southeast Asia casual game ad market overview"*
- 趋势解读：*"Why did this app's downloads spike last week?"*
- 任何需要 2 次以上 API 调用或跨实体推理的问题

**你将获得：**

- 带图表和数据表的结构化 HTML 报告
- 含关键发现的执行摘要
- 跨维度洞察（地域 × 媒体 × 创意 × 时间）
- 基于竞争数据的可执行建议

该框架通常在 1–5 分钟内完成，具体取决于查询复杂度。报告托管在线，可通过链接分享。

## 链接

- 官网：[www.admapix.com](https://www.admapix.com)
- GitHub：[github.com/fly0pants/admapix](https://github.com/fly0pants/admapix)

---

Built by [Miaozhisheng](https://www.admapix.com)
