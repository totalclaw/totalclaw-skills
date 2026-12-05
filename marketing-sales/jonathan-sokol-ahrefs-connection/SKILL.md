---
name: ahrefs-mcp
description: |
  通过 Ahrefs API 访问 Ahrefs SEO 数据，以进行全面的 SEO 分析、关键词研究、反向链接分析、网站审核和竞争情报。当用户提及以下内容时使用：(1) 有关网站、域或 URL 的 SEO 相关查询，(2) 关键字研究、排名或搜索量数据，(3) 反向链接分析或链接配置文件，(4) 域指标（DR、UR、流量），(5) 竞争对手分析或网站比较，(6) 排名跟踪或 SERP 分析，(7) 内容差距分析，(8) 网站浏览器数据请求。当不确定查询是否与 SEO 相关时，询问是否应该使用 Ahrefs。
description_en: "Access Ahrefs SEO data via Ahrefs API for comprehensive SEO analysis, keyword research, backlink analysis, site audits and competitive intelligence. Use when users mention: (1) SEO-related queries about websites, domains or URL, (2) keyword research, rankings or search volume data, (3) backlink analysis or link profiles, (4) domain metrics (DR, UR, traffic), (5) competitor analysis or site comparison, (6) rank tracking or SERP analysis, (7) content gap analysis, (8) site explorer data requests. When unsure whether a query is SEO-related, ask whether Ahrefs should be used."
description_ar: "الوصول إلى بيانات SEO من Ahrefs عبر Ahrefs API لإجراء تحليل SEO شامل، وبحث الكلمات المفتاحية، وتحليل الروابط الخلفية، وتدقيق المواقع، والاستخبارات التنافسية. استخدمها عندما يذكر المستخدم: (1) استعلامات SEO متعلقة بموقع أو نطاق أو URL، (2) بحث الكلمات المفتاحية أو الترتيب أو بيانات حجم البحث، (3) تحليل الروابط الخلفية أو ملف الروابط، (4) مقاييس النطاق (DR، UR، حركة المرور)، (5) تحليل المنافسين أو مقارنة المواقع، (6) تتبع الترتيب أو تحليل SERP، (7) تحليل فجوات المحتوى، (8) طلبات بيانات مستكشف الموقع. عندما تكون غير متأكد مما إذا كان الاستعلام متعلقًا بـ SEO، اسأل عما إذا كان ينبغي استخدام Ahrefs."
description_ms: "Akses data SEO Ahrefs melalui API Ahrefs untuk analisis SEO menyeluruh, penyelidikan kata kunci, analisis pautan balik, audit laman web dan risikan pesaing. Gunakan apabila pengguna menyebut perkara berikut: (1) pertanyaan berkaitan SEO tentang laman web, domain atau URL, (2) penyelidikan kata kunci, kedudukan atau data volum carian, (3) analisis pautan balik atau profil pautan, (4) metrik domain (DR, UR, trafik), (5) analisis pesaing atau perbandingan laman web, (6) penjejakan kedudukan atau analisis SERP, (7) analisis jurang kandungan, (8) permintaan data pelayar laman web. Apabila tidak pasti sama ada pertanyaan berkaitan SEO, tanya sama ada Ahrefs patut digunakan."
description_vi: "Truy cập dữ liệu SEO Ahrefs qua API Ahrefs để phân tích SEO toàn diện, nghiên cứu từ khóa, phân tích liên kết ngược, kiểm tra trang web và thông tin cạnh tranh. Dùng khi người dùng đề cập: (1) truy vấn liên quan đến SEO về trang web, tên miền hoặc URL, (2) nghiên cứu từ khóa, xếp hạng hoặc dữ liệu lượng tìm kiếm, (3) phân tích liên kết ngược hoặc hồ sơ liên kết, (4) chỉ số tên miền (DR, UR, lưu lượng), (5) phân tích đối thủ hoặc so sánh trang web, (6) theo dõi xếp hạng hoặc phân tích SERP, (7) phân tích khoảng trống nội dung, (8) yêu cầu dữ liệu trình duyệt trang web. Khi không chắc truy vấn có liên quan đến SEO, hãy hỏi xem có nên dùng Ahrefs không."

---

# Ahrefs API

Access real-time Ahrefs SEO data directly through the Ahrefs API to analyze websites, research keywords, track rankings, and make data-driven SEO decisions.

## First-Time Setup

If this is your first time using the Ahrefs API, read [references/setup.md](references/setup.md) for complete setup instructions. You'll need:
- An Ahrefs account (Enterprise plan for full API access, or Lite+ for limited free test queries)
- An API key from your Ahrefs workspace

After setup, return here for usage guidance.

## Core Capabilities

Ahrefs API provides access to:

1. **Site Explorer** - Domain metrics, backlinks, organic traffic, referring domains
2. **Keywords Explorer** - Search volume, keyword difficulty, SERP analysis, related keywords
3. **Rank Tracker** - Position tracking, visibility metrics, competitor rankings (requires pre-configured projects)
4. **Site Audit** - Technical SEO issues, crawl data, site health (requires pre-configured projects)
5. **SERP Overview** - Top 100 SERP results for any keyword
6. **Batch Analysis** - Process up to 100 targets per request
7. **Brand Radar** - Brand performance stats

For detailed capability reference, see [references/capabilities.md](references/capabilities.md).

## Authentication

All API requests require an API key passed via the `Authorization` header:
```bash
Authorization: Bearer YOUR_API_KEY
```

Store your API key securely. Consider using environment variables:
```bash
export AHREFS_API_KEY="your-api-key-here"
```

## Usage Workflow

### 1. Understand the Request

Identify what SEO data is needed:
- **Domain/URL analysis** → Site Explorer endpoints
- **Keyword data** → Keywords Explorer endpoints
- **Position tracking** → Rank Tracker endpoints (requires project)
- **Technical SEO** → Site Audit endpoints (requires project)
- **SERP data** → SERP Overview endpoints

### 2. Make API Requests

Use `curl` or similar tools to call the Ahrefs API. Base URL: `https://api.ahrefs.com/v3`

**Example - Get domain overview:**
```bash
curl -X GET "https://api.ahrefs.com/v3/site-explorer/domain-overview?target=example.com" \
  -H "Authorization: Bearer $AHREFS_API_KEY"
```

**Example - Keyword metrics:**
```bash
curl -X GET "https://api.ahrefs.com/v3/keywords-explorer/overview?keyword=seo+tools&country=us" \
  -H "Authorization: Bearer $AHREFS_API_KEY"
```

### 3. Process and Present Results

- Parse JSON responses
- Extract relevant metrics
- Present data in clear, actionable formats
- Highlight key insights and opportunities
- Suggest next steps based on findings

## Common Workflows

### Keyword Research + Cross-Reference

1. User provides keyword list
2. Make batch API calls to Keywords Explorer
3. Parse and consolidate metrics (volume, difficulty, CPC)
4. Present analysis with prioritization recommendations

See [references/workflows.md](references/workflows.md) for detailed workflow patterns with example API calls.

### Competitive Analysis

1. Identify target domain and competitors
2. Call Site Explorer for each domain
3. Compare metrics (DR, organic traffic, referring domains)
4. Analyze top organic keywords
5. Identify content gaps
6. Provide actionable recommendations

### Site Audit Review

**Note:** Requires pre-configured Site Audit project in Ahrefs web interface.

1. Call Site Audit API for project data
2. Identify critical issues by severity
3. Prioritize fixes by impact
4. Provide technical recommendations

## API Limits & Best Practices

### Rate Limiting
- **60 requests per minute** by default
- API returns HTTP 429 if limit exceeded
- Implement exponential backoff for retries

### API Unit Consumption
- Each request consumes API units from your monthly allowance
- Cost depends on the number of rows returned (minimum 50 units per request)
- Track usage in **Account settings → Limits and usage**
- Enterprise plans include units; additional units can be purchased

### Optimization Tips
- **Batch requests** when possible (up to 100 targets)
- **Limit result rows** using `limit` parameter
- **Select specific columns** with `select` parameter to reduce costs
- **Cache results** when appropriate
- **Use date ranges** to limit historical data

### Plan-Specific Access
- **Enterprise**: Full API access
- **Lite/Standard/Advanced**: Limited free test queries (check your plan for specifics)

## Error Handling

Common HTTP status codes:
- `200 OK` - Success
- `400 Bad Request` - Invalid parameters
- `401 Unauthorized` - Invalid or missing API key
- `403 Forbidden` - Insufficient permissions or plan limits
- `429 Too Many Requests` - Rate limit exceeded
- `500 Internal Server Error` - Ahrefs server issue

Always check response status and handle errors gracefully.

## When API Key is Missing

If the API key is not configured:
1. Provide setup instructions from [references/setup.md](references/setup.md)
2. Guide through API key generation in Ahrefs Account settings
3. Explain how to securely store the key (environment variables recommended)
4. Test the connection with a simple API call

## Resources

- **API Documentation**: https://docs.ahrefs.com/docs/api/reference/introduction
- **API Key Management**: https://app.ahrefs.com/account/api-keys
- **Pricing & Limits**: https://ahrefs.com/pricing
- **Limits & Usage Tracking**: https://app.ahrefs.com/account/limits-and-usage/web