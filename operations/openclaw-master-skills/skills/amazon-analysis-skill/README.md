# APIClaw Analysis Skill

> Find winning Amazon products with 14 battle-tested selection strategies & 6-dimension risk assessment. Backed by 200M+ product database. Powered by [APIClaw API](https://apiclaw.io).

## What It Does

Gives AI agents the ability to perform real-time Amazon product research:

- 🔍 **Market Validation** — Category size, concentration, new product rate
- 🎯 **Product Selection** — 14 built-in filter presets (beginner, fast-movers, emerging, etc.)
- 📊 **Competitor Analysis** — Brand/seller landscape, Chinese seller cases
- ⚠️ **Risk Assessment** — 6-dimension risk matrix with compliance alerts
- 💰 **Pricing Strategy** — Price band analysis, profit estimation
- ✍️ **Listing Optimization** — Competitor listing analysis, copy generation, diagnosis
- 📈 **Daily Operations** — Market monitoring, alert signals

## Structure

```
apiclaw-analysis-skill/
├── SKILL.md                  # Main entry — intent routing, usage, evaluation criteria
├── references/
│   ├── reference.md            # API endpoints, fields, filters, scoring criteria
│   ├── scenarios-composite.md  # Comprehensive recommendations & Chinese seller cases
│   ├── scenarios-eval.md       # Product evaluation, risk, review analysis
│   ├── scenarios-pricing.md    # Pricing strategy, profit estimation, listing
│   ├── scenarios-ops.md        # Market monitoring, anomaly alerts
│   ├── scenarios-expand.md     # Expansion, trends, discontinuation
│   └── scenarios-listing.md   # Listing writing, optimization, diagnosis
└── scripts/
    └── apiclaw.py            # CLI script — 8 subcommands, 14 preset modes
```

## Installation

### Option 1: ClawHub (recommended for OpenClaw users)

```bash
npx clawhub install Amazon-analysis-skill
```

This installs the skill into `./skills/Amazon-analysis-skill/` under your current directory.

**For OpenClaw:** Run this command in your OpenClaw workspace directory (usually `~/.openclaw/workspace`). The skill will be automatically loaded in your next session — no extra setup needed.

**For other AI agents (Claude Code, etc.):** After install, point your agent to the `SKILL.md` file in the installed directory.

### Option 2: Manual Install

Clone this repo or download the files directly into your agent's skill directory.

## Setup

1. Get an API Key at [apiclaw.io/api-keys](https://apiclaw.io/api-keys) (format: `hms_live_xxx`)
2. Configure your key (choose one):
   - **Environment variable (recommended):** `export APICLAW_API_KEY='hms_live_xxx'`
   - **Config file:** Tell your AI agent your key — it saves to `config.json` automatically

## Script Commands

| Command | Description |
|---------|-------------|
| `categories` | Query Amazon category tree |
| `market` | Market-level aggregate data |
| `products` | Product search with filters (14 preset modes) |
| `competitors` | Competitor lookup by keyword/brand/ASIN |
| `product` | Real-time single ASIN details |
| `report` | Full market report (composite workflow) |
| `opportunity` | Product opportunity discovery (composite workflow) |
| `check` | API connectivity self-check |

## Product Selection Modes

14 built-in presets for `products --mode`:

`beginner` · `fast-movers` · `emerging` · `high-demand-low-barrier` · `single-variant` · `long-tail` · `underserved` · `new-release` · `fbm-friendly` · `low-price` · `broad-catalog` · `selective-catalog` · `speculative` · `top-bsr`

## Requirements

- Python 3.8+ (stdlib only, no pip dependencies)
- APIClaw API Key ([get one here](https://apiclaw.io/api-keys))

## API Coverage

| Endpoint | Description |
|----------|-------------|
| `categories` | Amazon category tree navigation |
| `markets/search` | Market-level metrics (concentration, brand count, etc.) |
| `products/search` | Product search with 20+ filter parameters |
| `products/competitor-lookup` | Competitor discovery by keyword/brand/ASIN |
| `realtime/product` | Real-time product details (reviews, features, variants) |

## License

MIT

---

## 中文说明

# APIClaw Analysis Skill

> 以 14 套久经实战的选品策略 & 6 维度风险评估，找到致胜的亚马逊产品。背靠 2 亿+ 产品数据库。由 [APIClaw API](https://apiclaw.io) 提供支持。

## 它能做什么

赋予 AI 智能体执行实时亚马逊产品调研的能力：

- 🔍 **市场验证** —— 类目规模、集中度、新品率
- 🎯 **产品选品** —— 14 个内置筛选预设（新手、快速动销、新兴等）
- 📊 **竞品分析** —— 品牌/卖家格局、中国卖家案例
- ⚠️ **风险评估** —— 含合规预警的 6 维度风险矩阵
- 💰 **定价策略** —— 价格带分析、利润估算
- ✍️ **Listing 优化** —— 竞品 listing 分析、文案生成、诊断
- 📈 **日常运营** —— 市场监控、预警信号

## 结构

```
apiclaw-analysis-skill/
├── SKILL.md                  # Main entry — intent routing, usage, evaluation criteria
├── references/
│   ├── reference.md            # API endpoints, fields, filters, scoring criteria
│   ├── scenarios-composite.md  # Comprehensive recommendations & Chinese seller cases
│   ├── scenarios-eval.md       # Product evaluation, risk, review analysis
│   ├── scenarios-pricing.md    # Pricing strategy, profit estimation, listing
│   ├── scenarios-ops.md        # Market monitoring, anomaly alerts
│   ├── scenarios-expand.md     # Expansion, trends, discontinuation
│   └── scenarios-listing.md   # Listing writing, optimization, diagnosis
└── scripts/
    └── apiclaw.py            # CLI script — 8 subcommands, 14 preset modes
```

## 安装

### 选项 1：ClawHub（推荐 OpenClaw 用户使用）

```bash
npx clawhub install Amazon-analysis-skill
```

这会把技能安装到你当前目录下的 `./skills/Amazon-analysis-skill/`。

**对于 OpenClaw：** 在你的 OpenClaw 工作区目录（通常是 `~/.openclaw/workspace`）中运行此命令。该技能会在你下次会话中自动加载 —— 无需额外设置。

**对于其他 AI 智能体（Claude Code 等）：** 安装后，将你的智能体指向已安装目录中的 `SKILL.md` 文件。

### 选项 2：手动安装

克隆此仓库，或将文件直接下载到你智能体的技能目录。

## 设置

1. 在 [apiclaw.io/api-keys](https://apiclaw.io/api-keys) 获取一个 API Key（格式：`hms_live_xxx`）
2. 配置你的 key（任选其一）：
   - **环境变量（推荐）：** `export APICLAW_API_KEY='hms_live_xxx'`
   - **配置文件：** 把你的 key 告诉 AI 智能体 —— 它会自动保存到 `config.json`

## 脚本命令

| 命令 | 说明 |
|---------|-------------|
| `categories` | 查询亚马逊类目树 |
| `market` | 市场级聚合数据 |
| `products` | 带筛选的产品搜索（14 个预设模式） |
| `competitors` | 按关键词/品牌/ASIN 查找竞品 |
| `product` | 实时单 ASIN 详情 |
| `report` | 完整市场报告（组合工作流） |
| `opportunity` | 产品机会发现（组合工作流） |
| `check` | API 连通性自检 |

## 选品模式

`products --mode` 的 14 个内置预设：

`beginner` · `fast-movers` · `emerging` · `high-demand-low-barrier` · `single-variant` · `long-tail` · `underserved` · `new-release` · `fbm-friendly` · `low-price` · `broad-catalog` · `selective-catalog` · `speculative` · `top-bsr`

## 环境要求

- Python 3.8+（仅标准库，无 pip 依赖）
- APIClaw API Key（[在此获取](https://apiclaw.io/api-keys)）

## API 覆盖

| 端点 | 说明 |
|----------|-------------|
| `categories` | 亚马逊类目树导航 |
| `markets/search` | 市场级指标（集中度、品牌数等） |
| `products/search` | 带 20+ 筛选参数的产品搜索 |
| `products/competitor-lookup` | 按关键词/品牌/ASIN 发现竞品 |
| `realtime/product` | 实时产品详情（评论、卖点、变体） |

## 许可

MIT
