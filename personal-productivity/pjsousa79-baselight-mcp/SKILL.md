---
description: 连接到 Baselight MCP（模型上下文协议）
  server to discover and query 50+ premium dataset sources including Kaggle,
  OWID, World Bank, Data Commons, Eurostat, FiveThirtyEight, DefiLlama,
  EVM blockchains, Polymarket, NFLverse, Yahoo Finance, FRED, IMF, SEC
  filings, OECD, US Census, CDC, FBI Crime, CIA World Factbook, sports
  (soccer, basketball, fantasy football), weather (Open-Meteo), crypto
  (XrpScan, XRPL, CoinDesk), and education/health statistics. Run live
  SQL queries against structured data from AI tools.
description_en: "Connect to the Baselight MCP (Model Context Protocol) server to discover and query 50+ premium dataset sources including Kaggle, OWID, World Bank, Data Commons, Eurostat, FiveThirtyEight, DefiLlama, EVM blockchains, Polymarket, NFLverse, Yahoo Finance, FRED, IMF, SEC filings, OECD, US Census, CDC, FBI Crime, CIA World Factbook, sports (soccer, basketball, fantasy football), weather (Open-Meteo), crypto (XrpScan, XRPL, CoinDesk), and education/health statistics. Run live SQL queries against structured data from AI tools."
description_ar: "اتصل بخادم Baselight MCP (بروتوكول سياق النموذج) لاكتشاف أكثر من 50 مصدر بيانات متميز والاستعلام عنها، بما في ذلك Kaggle وOWID والبنك الدولي وData Commons وEurostat وFiveThirtyEight وDefiLlama وسلاسل كتل EVM وPolymarket وNFLverse وYahoo Finance وFRED وصندوق النقد الدولي وإيداعات SEC ومنظمة التعاون الاقتصادي والتنمية وتعداد الولايات المتحدة وCDC وجرائم FBI وكتاب حقائق العالم لوكالة المخابرات المركزية والرياضة (كرة القدم وكرة السلة وكرة القدم الخيالية) والطقس (Open-Meteo) والعملات المشفرة (XrpScan وXRPL وCoinDesk) وإحصاءات التعليم والصحة. شغّل استعلامات SQL مباشرة على بيانات منظمة من أدوات الذكاء الاصطناعي."
description_ms: "Menyambung ke pelayan Baselight MCP (Protokol Konteks Model) untuk menemui dan menanyakan lebih 50 sumber set data premium termasuk Kaggle, OWID, World Bank, Data Commons, Eurostat, FiveThirtyEight, DefiLlama, rantaian blok EVM, Polymarket, NFLverse, Yahoo Finance, FRED, IMF, pemfailan SEC, OECD, US Census, CDC, FBI Crime, CIA World Factbook, sukan (bola sepak, bola keranjang, bola sepak fantasi), cuaca (Open-Meteo), kripto (XrpScan, XRPL, CoinDesk) dan statistik pendidikan/kesihatan. Jalankan pertanyaan SQL langsung terhadap data berstruktur daripada alat AI."
description_vi: "Kết nối đến máy chủ Baselight MCP (Giao thức ngữ cảnh mô hình) để khám phá và truy vấn hơn 50 nguồn dữ liệu cao cấp bao gồm Kaggle, OWID, World Bank, Data Commons, Eurostat, FiveThirtyEight, DefiLlama, chuỗi khối EVM, Polymarket, NFLverse, Yahoo Finance, FRED, IMF, hồ sơ SEC, OECD, US Census, CDC, FBI Crime, CIA World Factbook, thể thao (bóng đá, bóng rổ, fantasy football), thời tiết (Open-Meteo), tiền mã hóa (XrpScan, XRPL, CoinDesk) và thống kê giáo dục/sức khỏe. Chạy truy vấn SQL trực tiếp trên dữ liệu có cấu trúc từ các công cụ AI."
homepage: "https://baselight.ai/docs/connecting-to-the-baselight-mcp-server/"
metadata:
  openclaw:
    emoji: 🔌
    requires:
name: baselight-mcp
---

# Baselight MCP

Use Baselight via MCP to browse, discover, and query Baselight datasets
directly from your AI tool or IDE.

MCP Server URL: https://api.baselight.app/mcp

## When to Use This Skill

-   User wants datasets for a topic
-   User wants structured tables
-   User wants SQL analysis
-   User wants verifiable results

## Quick Start

Connect using OAuth or API key depending on client.

### OAuth Clients

-   ChatGPT connectors
-   Claude Web/Desktop

### API Key Clients

-   VS Code
-   Gemini CLI
-   LibreChat

------------------------------------------------------------------------

## Workflow

1.  Understand question
2.  Discover datasets
3.  Inspect schema
4.  Query data
5.  Return results + SQL

------------------------------------------------------------------------

## Query Format

Tables use:

@username.dataset.table

Example:

SELECT \* FROM @user.soccer.matches LIMIT 10;

------------------------------------------------------------------------

## Best Practices

-   Discover first
-   Inspect schema
-   Query iteratively
-   Include SQL
-   Explain assumptions

------------------------------------------------------------------------

## Limitations

-   Requires Baselight account or API key
-   Query limits may apply
-   Dataset freshness varies

------------------------------------------------------------------------

## Troubleshooting

Connection fails: - Verify MCP URL - Reauthenticate or regenerate key

Unauthorized: - Invalid key or expired OAuth

Slow query: - Reduce scope - Add LIMIT

------------------------------------------------------------------------

## Support

Docs: https://baselight.ai/docs/connecting-to-the-baselight-mcp-server/

App: https://baselight.app

---

## 中文说明

# Baselight MCP

通过 MCP 使用 Baselight，直接在你的 AI 工具或 IDE 中浏览、发现和查询 Baselight 数据集。

MCP Server URL: https://api.baselight.app/mcp

## 何时使用此技能

-   用户想要某个主题的数据集
-   用户想要结构化表格
-   用户想要 SQL 分析
-   用户想要可验证的结果

## 快速开始

根据客户端使用 OAuth 或 API 密钥进行连接。

### OAuth 客户端

-   ChatGPT connectors
-   Claude Web/Desktop

### API 密钥客户端

-   VS Code
-   Gemini CLI
-   LibreChat

------------------------------------------------------------------------

## 工作流程

1.  理解问题
2.  发现数据集
3.  检查模式
4.  查询数据
5.  返回结果 + SQL

------------------------------------------------------------------------

## 查询格式

表使用：

@username.dataset.table

示例：

SELECT \* FROM @user.soccer.matches LIMIT 10;

------------------------------------------------------------------------

## 最佳实践

-   先发现
-   检查模式
-   迭代查询
-   包含 SQL
-   解释假设

------------------------------------------------------------------------

## 局限性

-   需要 Baselight 账户或 API 密钥
-   可能存在查询限制
-   数据集的新鲜度各不相同

------------------------------------------------------------------------

## 故障排查

连接失败：- 验证 MCP URL - 重新认证或重新生成密钥

未授权：- 密钥无效或 OAuth 已过期

查询缓慢：- 缩小范围 - 添加 LIMIT

------------------------------------------------------------------------

## 支持

文档：https://baselight.ai/docs/connecting-to-the-baselight-mcp-server/

应用：https://baselight.app
