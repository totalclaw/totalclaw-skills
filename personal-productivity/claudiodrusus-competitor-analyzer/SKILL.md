---
name: "claudiodrusus-competitor-analyzer"
description: "Analyze any company's competitive position in minutes. Takes a company name or URL and produces a structured report covering what they do, pricing, social presence, and recent news."
description_zh: "在几分钟内分析任何公司的竞争地位。输入公司名称或 URL，即可生成结构化报告，涵盖其业务、定价、社交媒体表现和近期新闻。"
description_ar: "حلّل المركز التنافسي لأي شركة في دقائق. يأخذ اسم شركة أو رابطًا وينتج تقريرًا منظمًا يغطي ما تفعله والتسعير والحضور الاجتماعي والأخبار الأخيرة."
description_ms: "Analisis kedudukan kompetitif mana-mana syarikat dalam beberapa minit. Mengambil nama syarikat atau URL dan menghasilkan laporan berstruktur yang merangkumi apa yang mereka lakukan, harga, kehadiran sosial dan berita terkini."
description_vi: "Phân tích vị thế cạnh tranh của bất kỳ công ty nào trong vài phút. Nhận tên công ty hoặc URL và tạo báo cáo có cấu trúc bao gồm họ làm gì, giá cả, hiện diện mạng xã hội và tin tức gần đây."
---

# Competitor Analyzer

Analyze any company's competitive position in minutes. Takes a company name or URL and produces a structured report covering what they do, pricing, social presence, and recent news.

## Usage

```
./analyze.sh <company_name_or_url>
```

### Example
```
./analyze.sh "Notion"
./analyze.sh "https://linear.app"
```

## Output

A structured competitive analysis report with:
- **Company Overview** — What they do, market position
- **Pricing Analysis** — Plans, tiers, free tier details
- **Social Presence** — Twitter, LinkedIn, GitHub activity
- **Recent News** — Latest announcements, funding, launches
- **Strengths & Weaknesses** — Quick SWOT-lite summary

## Requirements

- `curl` (standard)
- Internet access for web searches
- Works best when run by an AI agent with `web_search` tool access

## How It Works

The script uses web search queries to gather intel, then formats results into a clean markdown report. When run by an OpenClaw agent, it leverages the `web_search` tool for richer results. Standalone mode uses curl + DuckDuckGo.

---

## 中文说明

# Competitor Analyzer

在几分钟内分析任何公司的竞争地位。输入公司名称或 URL，即可生成一份结构化报告，涵盖他们做什么、定价、社交媒体表现以及近期新闻。

## 用法

```
./analyze.sh <company_name_or_url>
```

### 示例
```
./analyze.sh "Notion"
./analyze.sh "https://linear.app"
```

## 输出

一份结构化的竞争分析报告，包含：
- **公司概览** — 他们做什么、市场定位
- **定价分析** — 套餐、层级、免费层级详情
- **社交媒体表现** — Twitter、LinkedIn、GitHub 活跃度
- **近期新闻** — 最新公告、融资、产品发布
- **优势与劣势** — 简版 SWOT 摘要

## 要求

- `curl`（标准工具）
- 用于网络搜索的互联网访问
- 由具备 `web_search` 工具访问权限的 AI 代理运行时效果最佳

## 工作原理

该脚本使用网络搜索查询来收集情报，然后将结果格式化为一份清晰的 markdown 报告。当由 OpenClaw 代理运行时，它会利用 `web_search` 工具以获得更丰富的结果。独立模式则使用 curl + DuckDuckGo。
