---
name: ahrefs-mcp
description: |
  通过模型上下文协议 (MCP) 访问 Ahrefs SEO 数据，以进行全面的 SEO 分析、关键词研究、反向链接分析、网站审核和竞争情报。当用户提及以下内容时使用：(1) 有关网站、域或 URL 的 SEO 相关查询，(2) 关键字研究、排名或搜索量数据，(3) 反向链接分析或链接配置文件，(4) 域指标（DR、UR、流量），(5) 竞争对手分析或网站比较，(6) 排名跟踪或 SERP 分析，(7) 内容差距分析，(8) 网站浏览器数据请求。当不确定查询是否与 SEO 相关时，询问是否应该使用 Ahrefs。
description_en: "Access Ahrefs SEO data through the Model Context Protocol (MCP) for comprehensive SEO analysis, keyword research, backlink analysis, site audits, and competitive intelligence. Use when the user mentions: (1) SEO-related queries about a website, domain, or URL, (2) keyword research, rankings, or search volume data, (3) backlink analysis or link profile, (4) domain metrics (DR, UR, traffic), (5) competitor analysis or site comparison, (6) rank tracking or SERP analysis, (7) content gap analysis, (8) site explorer data requests. When unsure whether a query is SEO-related, ask if Ahrefs should be used."
description_ar: "اتصل ببيانات Ahrefs SEO عبر بروتوكول سياق النموذج (MCP) لتحليل SEO الشامل وبحث الكلمات المفتاحية وتحليل الروابط الخلفية وتدقيق المواقع والاستخبارات التنافسية. استخدمه عندما يذكر المستخدم: (1) استعلامات SEO متعلقة بموقع أو نطاق أو URL، (2) بحث الكلمات المفتاحية أو الترتيب أو بيانات حجم البحث، (3) تحليل الروابط الخلفية أو ملف الروابط، (4) مقاييس النطاق (DR وUR والحركة)، (5) تحليل المنافسين أو مقارنة المواقع، (6) تتبع الترتيب أو تحليل SERP، (7) تحليل فجوة المحتوى، (8) طلبات بيانات مستكشف الموقع. عندما تكون غير متأكد مما إذا كان الاستعلام متعلقًا بـ SEO، اسأل عما إذا كان ينبغي استخدام Ahrefs."
description_ms: "Akses data SEO Ahrefs melalui Protokol Konteks Model (MCP) untuk analisis SEO menyeluruh, penyelidikan kata kunci, analisis pautan balik, audit laman web dan risikan persaingan. Gunakan apabila pengguna menyebut: (1) pertanyaan berkaitan SEO tentang laman web, domain atau URL, (2) penyelidikan kata kunci, kedudukan atau data volum carian, (3) analisis pautan balik atau profil pautan, (4) metrik domain (DR, UR, trafik), (5) analisis pesaing atau perbandingan laman web, (6) penjejakan kedudukan atau analisis SERP, (7) analisis jurang kandungan, (8) permintaan data pelayar laman web. Apabila tidak pasti sama ada pertanyaan berkaitan SEO, tanya sama ada Ahrefs patut digunakan."
description_vi: "Truy cập dữ liệu SEO Ahrefs qua giao thức ngữ cảnh mô hình (MCP) để phân tích SEO toàn diện, nghiên cứu từ khóa, phân tích liên kết ngược, kiểm tra trang web và thông tin cạnh tranh. Dùng khi người dùng đề cập đến: (1) truy vấn liên quan SEO về trang web, tên miền hoặc URL, (2) nghiên cứu từ khóa, xếp hạng hoặc dữ liệu lượng tìm kiếm, (3) phân tích liên kết ngược hoặc hồ sơ liên kết, (4) chỉ số tên miền (DR, UR, lưu lượng), (5) phân tích đối thủ hoặc so sánh trang web, (6) theo dõi xếp hạng hoặc phân tích SERP, (7) phân tích khoảng trống nội dung, (8) yêu cầu dữ liệu trình duyệt trang web. Khi không chắc truy vấn có liên quan SEO không, hãy hỏi có nên dùng Ahrefs không."

---

# Ahrefs MCP

Access real-time Ahrefs SEO data directly through Model Context Protocol to analyze websites, research keywords, track rankings, and make data-driven SEO decisions.

## First-Time Setup

If this is your first time using Ahrefs MCP, read [references/setup.md](references/setup.md) for complete connection instructions. You'll need:
- An Ahrefs account (Lite plan or higher)
- To connect via the remote MCP server URL: `https://api.ahrefs.com/mcp/mcp`

After setup, return here for usage guidance.

## Core Capabilities

Ahrefs MCP provides access to:

1. **Site Explorer** - Domain metrics, backlinks, organic traffic, referring domains
2. **Keywords Explorer** - Search volume, keyword difficulty, SERP analysis, related keywords
3. **Rank Tracker** - Position tracking, visibility metrics, competitor rankings
4. **Site Audit** - Technical SEO issues, crawl data, site health
5. **Content Explorer** - Top performing content, content gaps

For detailed capability reference, see [references/capabilities.md](references/capabilities.md).

## Usage Workflow

### 1. Understand the Request

Identify what SEO data is needed:
- **Domain/URL analysis** → Site Explorer
- **Keyword data** → Keywords Explorer
- **Position tracking** → Rank Tracker
- **Technical SEO** → Site Audit
- **Content ideas** → Content Explorer

### 2. Query Ahrefs

Use natural language to request data. Examples:

```
"Get backlink profile for example.com"
"What's the search volume for 'best running shoes'?"
"Show me keyword difficulty scores for this list: [keywords]"
"Analyze competitor domains for example.com"
"Get current rankings from rank tracker project 'My Website'"
```

### 3. Analyze and Present

- Present data in clear, actionable formats
- Highlight key insights and opportunities
- Suggest next steps based on findings
- Cross-reference multiple data points when relevant

## Common Workflows

### Keyword Research + Cross-Reference

1. User provides keyword list
2. Query Ahrefs for each keyword's metrics (volume, difficulty, CPC)
3. Present consolidated analysis
4. Help prioritize based on criteria (difficulty vs. volume, intent, etc.)

See [references/workflows.md](references/workflows.md) for detailed workflow patterns.

### Competitive Analysis

1. Identify target domain and competitors
2. Compare domain metrics (DR, organic traffic, referring domains)
3. Analyze top organic keywords
4. Identify content gaps
5. Recommend opportunities

### Site Audit Review

1. Access site audit data for domain
2. Identify critical issues by severity
3. Prioritize fixes by impact
4. Provide technical recommendations

## When Ahrefs Connection is Missing

If the MCP connection is not configured:
1. Provide setup instructions from [references/setup.md](references/setup.md)
2. Share the connection URL: `https://api.ahrefs.com/mcp/mcp`
3. Guide through the authorization process
4. Test connection before proceeding

## API Limits Awareness

- Each plan has row limits per request and monthly API unit caps
- Track usage in Account settings → Limits and usage
- Enterprise users can purchase additional units
- Design efficient queries to conserve units

## Best Practices

- **Be specific**: Include target domain, date ranges, or specific metrics needed
- **Batch requests**: When analyzing multiple keywords/domains, request data efficiently
- **Context matters**: Cross-reference data points for deeper insights
- **Actionable output**: Always provide recommendations, not just raw data
- **Verify before expensive queries**: Confirm the scope before running large dataset requests
