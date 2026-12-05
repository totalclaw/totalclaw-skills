---
name: ahrefs
description: |
  用于 SEO 分析的完整 Ahrefs API 集成。涵盖站点浏览器（域名、反向链接、排名）、关键词浏览器（搜索量、难度、SERP 分析）、排名跟踪器（位置监控）、站点审核（技术 SEO）、SERP 概述、批量分析和品牌雷达。用于任何与 SEO 相关的查询，包括关键词研究、反向链接分析、竞争对手情报、技术审核和排名跟踪。
description_en: "Complete Ahrefs API integration for SEO analysis. Covers Site Explorer (domains, backlinks, rankings), Keywords Explorer (search volume, difficulty, SERP analysis), Rank Tracker (position monitoring), Site Audit (technical SEO), SERP Overview, Batch Analysis, and Brand Radar. Use for any SEO-related query, including keyword research, backlink analysis, competitor intelligence, technical audits, and rank tracking."
description_ar: "تكامل كامل مع Ahrefs API لتحليل SEO. يغطي Site Explorer (النطاقات والروابط الخلفية والترتيب)، وKeywords Explorer (حجم البحث والصعوبة وتحليل SERP)، وRank Tracker (مراقبة المواقع)، وSite Audit (SEO التقني)، وSERP Overview، والتحليل الدفعي، وBrand Radar. يُستخدم لأي استعلام متعلق بـ SEO، بما في ذلك بحث الكلمات المفتاحية وتحليل الروابط الخلفية واستخبارات المنافسين والتدقيق التقني وتتبع الترتيب."
description_ms: "Integrasi Ahrefs API lengkap untuk analisis SEO. Merangkumi Site Explorer (domain, backlink, kedudukan), Keywords Explorer (jumlah carian, kesukaran, analisis SERP), Rank Tracker (pemantauan kedudukan), Site Audit (SEO teknikal), SERP Overview, Batch Analysis dan Brand Radar. Untuk sebarang pertanyaan berkaitan SEO termasuk penyelidikan kata kunci, analisis backlink, risikan pesaing, audit teknikal dan pemantauan kedudukan."
description_vi: "Tích hợp Ahrefs API đầy đủ cho phân tích SEO. Bao gồm Site Explorer (tên miền, backlink, xếp hạng), Keywords Explorer (lượng tìm kiếm, độ khó, phân tích SERP), Rank Tracker (theo dõi vị trí), Site Audit (SEO kỹ thuật), SERP Overview, Batch Analysis và Brand Radar. Dùng cho mọi truy vấn liên quan đến SEO, gồm nghiên cứu từ khóa, phân tích backlink, thông tin đối thủ, kiểm toán kỹ thuật và theo dõi xếp hạng."
version: 1.2.0
---

# Ahrefs SEO Analysis

Query and analyze SEO data using the Ahrefs API for backlinks, keywords, rankings, and competitive intelligence.

## Prerequisites

### API Access
You need an Ahrefs subscription with API access:
- **Lite**: Basic metrics, limited filtering
- **Standard**: More endpoints, some filtering
- **Advanced**: Advanced filtering, more data
- **Enterprise**: Full API access, advanced filtering, high rate limits

### Setup

1. **Get your API token** from [Ahrefs Account Settings](https://ahrefs.com/api)

2. **Configure in OpenClaw**:
   Add to `~/.openclaw/workspace/.env`:
   ```bash
   AHREFS_API_TOKEN=your_api_token_here
   AHREFS_API_PLAN=enterprise  # Options: lite, standard, advanced, enterprise
   ```

3. **Verify setup**:
   ```bash
   grep AHREFS ~/.openclaw/workspace/.env
   ```

## Plan-Specific Features

### All Plans
- Domain Rating & Ahrefs Rank
- Basic backlinks stats (total counts)
- Organic keywords count
- Organic traffic estimates
- Top pages by traffic

### Standard & Above
- Organic keywords with positions (all positions)
- Keywords in positions 1-3 (via `org_keywords_1_3` metric)
- Referring domains list (basic)

### Advanced & Enterprise
- **Advanced filtering**: Filter keywords by position (1-10 for first page)
- **Geographic filtering**: Filter backlinks by country/TLD (e.g., `.au` domains)
- **Detailed keyword data**: Access to `best_position`, `sum_traffic`, `volume`
- **Detailed backlink data**: Full backlinks list with filtering
- **Higher rate limits**: Fetch larger datasets (5000+ records)

## Core Capabilities

### Site Explorer (Domain Analysis)
Get comprehensive SEO metrics for any domain:
- Domain Rating (DR) & URL Rating (UR)
- Organic traffic estimates
- Referring domains & backlinks
- Organic keywords & rankings
- Top pages by traffic
- Historical data & trends
- **[Advanced/Enterprise]** Filter by country/TLD
- **[Advanced/Enterprise]** Position-based filtering (first page only)

### Keywords Explorer (Keyword Research)
Discover and analyze keywords:
- Search volume (global & country-specific)
- Keyword difficulty (KD) score
- Cost per click (CPC) estimates
- SERP analysis & features
- Related keywords & questions
- Keyword ideas & suggestions
- Parent topic analysis
- Traffic potential estimates

### Rank Tracker (Position Monitoring)
Track keyword rankings over time:
- Position tracking & visibility
- Competitor rankings comparison
- SERP feature tracking
- Historical position data
- Share of voice metrics
- **Note:** Requires pre-configured projects in Ahrefs

### Site Audit (Technical SEO)
Identify technical SEO issues:
- Crawl data & site health scores
- On-page issues by severity
- Internal link analysis
- Page performance metrics
- Mobile usability issues
- **Note:** Requires pre-configured projects in Ahrefs

### SERP Overview (Search Results)
Analyze search engine results:
- Top 100 organic results for any keyword
- SERP features present
- Domain metrics for ranking pages
- Keyword difficulty breakdown
- Click-through rate estimates

### Batch Analysis (Bulk Processing)
Process multiple targets efficiently:
- Analyze up to 100 domains/URLs per request
- Bulk keyword metrics
- Batch backlink data
- Cost-effective for large datasets

### Brand Radar (Brand Monitoring)
Track brand performance:
- Brand mention metrics
- Share of voice
- Competitor brand comparison
- Sentiment analysis preparation

### Competitor Analysis
Compare domains and identify opportunities:
- Side-by-side domain comparison
- Content gap analysis
- Keyword overlaps & differences
- Backlink gap analysis
- Traffic comparison
- **[Advanced/Enterprise]** Filtered comparisons (first page keywords, local backlinks)

## API Structure

Ahrefs API base URL: `https://api.ahrefs.com/v3/site-explorer/`

### Authentication
All requests require the API token in the header:
```
Authorization: Bearer {AHREFS_API_TOKEN}
```

**Important:** Use `AHREFS_API_TOKEN`, NOT `AHREFS_MCP_TOKEN`.

### Required Parameters
All API calls require:
- `date`: Current date in format `YYYY-MM-DD`
- `target`: Domain (e.g., `example.com`)

### Common Endpoints

For detailed endpoint documentation and parameters, see [references/api-endpoints.md](references/api-endpoints.md).

## API Unit Management

### Understanding API Units
- Each API request consumes units from your monthly allowance
- Cost depends on rows returned (minimum 50 units per request)
- Enterprise plans include units; additional units can be purchased
- Track usage at: https://app.ahrefs.com/account/limits-and-usage/web

### Cost Optimization Tips
1. **Limit rows returned**: Use `limit` parameter to reduce cost
2. **Select specific columns**: Use `select` parameter for only needed fields
3. **Batch requests**: Process multiple targets in one call (up to 100)
4. **Cache results**: Store frequently accessed data locally
5. **Use date ranges**: Limit historical data when not needed

### Rate Limits
- **60 requests per minute** (default)
- HTTP 429 returned if limit exceeded
- Implement exponential backoff for retries

## Usage Examples

### Site Explorer - Get Backlinks & Referring Domains
```bash
DATE=$(date +%Y-%m-%d)
curl -X GET "https://api.ahrefs.com/v3/site-explorer/backlinks-stats?date=$DATE&target=example.com" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

Returns:
```json
{
  "metrics": {
    "live": 4545,
    "all_time": 25318,
    "live_refdomains": 718,
    "all_time_refdomains": 3272
  }
}
```

### Get Organic Keywords & Traffic
```bash
DATE=$(date +%Y-%m-%d)
curl -X GET "https://api.ahrefs.com/v3/site-explorer/metrics?date=$DATE&target=example.com" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

Returns:
```json
{
  "metrics": {
    "org_keywords": 6925,
    "org_traffic": 38702,
    "org_keywords_1_3": 1560,
    "org_cost": 2372016
  }
}
```

### Get Domain Rating
```bash
DATE=$(date +%Y-%m-%d)
curl -X GET "https://api.ahrefs.com/v3/site-explorer/domain-rating?date=$DATE&target=example.com" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

Returns:
```json
{
  "domain_rating": {
    "domain_rating": 43.0,
    "ahrefs_rank": 1189155
  }
}
```

### Get Top Pages
```bash
DATE=$(date +%Y-%m-%d)
curl -X GET "https://api.ahrefs.com/v3/site-explorer/top-pages?date=$DATE&target=example.com&limit=10&select=url,sum_traffic" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

### Keywords Explorer - Keyword Research
```bash
curl -X GET "https://api.ahrefs.com/v3/keywords-explorer/overview?keyword=seo+tools&country=us" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

Returns:
```json
{
  "keyword": "seo tools",
  "volume": 14000,
  "keyword_difficulty": 75,
  "cpc": 25.50,
  "serp_features": ["featured_snippet", "people_also_ask"],
  "traffic_potential": 18500
}
```

### Keywords Explorer - Related Keywords
```bash
curl -X GET "https://api.ahrefs.com/v3/keywords-explorer/related-keywords?keyword=seo+tools&country=us&limit=50" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

### SERP Overview - Analyze Search Results
```bash
curl -X GET "https://api.ahrefs.com/v3/serp-overview?keyword=seo+tools&country=us" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

Returns top 100 organic results with domain metrics.

### Rank Tracker - Get Project Rankings
**Note:** Requires pre-configured project in Ahrefs web interface.

```bash
curl -X GET "https://api.ahrefs.com/v3/rank-tracker/project?project_id=12345" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

### Site Audit - Get Project Issues
**Note:** Requires pre-configured project in Ahrefs web interface.

```bash
curl -X GET "https://api.ahrefs.com/v3/site-audit/project?project_id=12345" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

### Batch Analysis - Multiple Domains
```bash
curl -X POST "https://api.ahrefs.com/v3/site-explorer/batch/metrics" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "targets": ["example.com", "competitor1.com", "competitor2.com"],
    "date": "2026-02-18"
  }'
```

Returns metrics for all domains in one request.

## Common Workflows

### Keyword Research Workflow
1. Get keyword overview (volume, difficulty, CPC)
2. Fetch related keywords and questions
3. Analyze SERP for top-ranking content
4. Identify keyword difficulty and traffic potential
5. Export prioritized keyword list

### Competitive Analysis Workflow
1. Compare domain metrics (DR, traffic, keywords)
2. Analyze competitor backlink profiles
3. Identify content gaps
4. Find keywords competitors rank for but you don't
5. Discover backlink opportunities

### Technical SEO Audit Workflow
**Requires Site Audit project**
1. Fetch site health overview
2. Identify critical issues by severity
3. Analyze internal linking structure
4. Review page performance metrics
5. Generate prioritized fix list

### Content Strategy Workflow
1. Research target keywords (Keywords Explorer)
2. Analyze top-ranking content (SERP Overview)
3. Identify content gaps vs competitors
4. Plan content based on traffic potential
5. Track rankings over time (Rank Tracker)

### Batch Domain Analysis Workflow
1. Compile list of target domains
2. Make batch API request (up to 100 domains)
3. Compare metrics across all domains
4. Identify patterns and opportunities
5. Export comparative analysis

## Best Practices

1. **Rate Limits**: Respect API rate limits (60 req/min default)
2. **API Units**: Monitor usage and optimize queries (limit rows, select columns)
3. **Caching**: Cache responses for frequently accessed data
4. **Pagination**: Use `limit` and `offset` parameters for large datasets
5. **Batch Requests**: Use batch endpoints when analyzing multiple targets
6. **Error Handling**: Check for 401 (auth), 429 (rate limit), 404 (not found)
7. **Project Requirements**: Rank Tracker and Site Audit require pre-configured projects

## Environment Variables

Load the token from the workspace `.env` file:
```powershell
# PowerShell
$env:AHREFS_API_TOKEN = (Get-Content ~/.openclaw/workspace/.env -Raw | Select-String "AHREFS_API_TOKEN=([^\r\n]+)" | ForEach-Object { $_.Matches.Groups[1].Value })
```

```bash
# Bash
export AHREFS_API_TOKEN=$(grep AHREFS_API_TOKEN ~/.openclaw/workspace/.env | cut -d'=' -f2)
```

## Response Format

API responses vary by endpoint but typically return JSON:

**Stats endpoints** (backlinks-stats, metrics, domain-rating):
```json
{
  "metrics": { /* metric fields */ },
  "domain_rating": { /* rating fields */ }
}
```

**List endpoints** (top-pages, backlinks, etc.):
```json
{
  "pages": [ /* array of results */ ],
  "backlinks": [ /* array of results */ ]
}
```

## Troubleshooting

### Authentication Errors
- Verify token is correctly set in `.env`
- Check token hasn't expired
- Ensure Bearer token format in header

### Rate Limiting
- Implement exponential backoff
- Cache responses where appropriate
- Use batch endpoints when available

### Data Not Found
- Verify domain/URL format
- Check if domain exists in Ahrefs index
- Try alternative target formats (with/without www)

---

## 中文说明

# Ahrefs SEO Analysis

使用 Ahrefs API 查询和分析 SEO 数据，涵盖反向链接、关键词、排名和竞争情报。

## 前置条件

### API 访问

你需要一个带 API 访问权限的 Ahrefs 订阅：
- **Lite**：基础指标，过滤功能有限
- **Standard**：更多端点，部分过滤功能
- **Advanced**：高级过滤，更多数据
- **Enterprise**：完整 API 访问、高级过滤、高速率限制

### 设置

1. **获取你的 API 令牌**，从 [Ahrefs Account Settings](https://ahrefs.com/api)

2. **在 OpenClaw 中配置**：
   添加到 `~/.openclaw/workspace/.env`：
   ```bash
   AHREFS_API_TOKEN=your_api_token_here
   AHREFS_API_PLAN=enterprise  # Options: lite, standard, advanced, enterprise
   ```

3. **验证设置**：
   ```bash
   grep AHREFS ~/.openclaw/workspace/.env
   ```

## 套餐专属功能

### 所有套餐
- Domain Rating 与 Ahrefs Rank
- 基础反向链接统计（总数）
- 自然关键词数量
- 自然流量估算
- 按流量排序的热门页面

### Standard 及以上
- 带位置的自然关键词（所有位置）
- 位于 1-3 名的关键词（通过 `org_keywords_1_3` 指标）
- 引荐域名列表（基础）

### Advanced 与 Enterprise
- **高级过滤**：按位置过滤关键词（首页为 1-10）
- **地理过滤**：按国家/TLD 过滤反向链接（例如 `.au` 域名）
- **详细关键词数据**：访问 `best_position`、`sum_traffic`、`volume`
- **详细反向链接数据**：带过滤的完整反向链接列表
- **更高速率限制**：获取更大的数据集（5000+ 条记录）

## 核心能力

### Site Explorer（域名分析）
获取任意域名的全面 SEO 指标：
- Domain Rating (DR) 与 URL Rating (UR)
- 自然流量估算
- 引荐域名与反向链接
- 自然关键词与排名
- 按流量排序的热门页面
- 历史数据与趋势
- **[Advanced/Enterprise]** 按国家/TLD 过滤
- **[Advanced/Enterprise]** 基于位置的过滤（仅首页）

### Keywords Explorer（关键词研究）
发现并分析关键词：
- 搜索量（全球与特定国家）
- 关键词难度（KD）评分
- 每次点击成本（CPC）估算
- SERP 分析与特性
- 相关关键词与问题
- 关键词创意与建议
- 母主题分析
- 流量潜力估算

### Rank Tracker（位置监控）
随时间跟踪关键词排名：
- 位置跟踪与可见度
- 竞争对手排名对比
- SERP 特性跟踪
- 历史位置数据
- 声量份额（Share of voice）指标
- **注意：** 需要在 Ahrefs 中预先配置项目

### Site Audit（技术 SEO）
识别技术 SEO 问题：
- 抓取数据与站点健康评分
- 按严重程度划分的页面内问题
- 内部链接分析
- 页面性能指标
- 移动端可用性问题
- **注意：** 需要在 Ahrefs 中预先配置项目

### SERP Overview（搜索结果）
分析搜索引擎结果：
- 任意关键词的前 100 个自然结果
- 出现的 SERP 特性
- 排名页面的域名指标
- 关键词难度拆解
- 点击率估算

### Batch Analysis（批量处理）
高效处理多个目标：
- 每次请求分析多达 100 个域名/URL
- 批量关键词指标
- 批量反向链接数据
- 对大型数据集具成本效益

### Brand Radar（品牌监控）
跟踪品牌表现：
- 品牌提及指标
- 声量份额
- 竞争对手品牌对比
- 情感分析准备

### Competitor Analysis（竞争对手分析）
比较域名并识别机会：
- 域名并排对比
- 内容缺口分析
- 关键词重叠与差异
- 反向链接缺口分析
- 流量对比
- **[Advanced/Enterprise]** 过滤后的对比（首页关键词、本地反向链接）

## API 结构

Ahrefs API 基础 URL：`https://api.ahrefs.com/v3/site-explorer/`

### 身份验证
所有请求都需要在请求头中携带 API 令牌：
```
Authorization: Bearer {AHREFS_API_TOKEN}
```

**重要：** 使用 `AHREFS_API_TOKEN`，而非 `AHREFS_MCP_TOKEN`。

### 必需参数
所有 API 调用都需要：
- `date`：当前日期，格式为 `YYYY-MM-DD`
- `target`：域名（例如 `example.com`）

### 常用端点

有关详细的端点文档和参数，请参阅 [references/api-endpoints.md](references/api-endpoints.md)。

## API 单元管理

### 理解 API 单元
- 每个 API 请求都会消耗你每月配额中的单元
- 成本取决于返回的行数（每次请求最少 50 个单元）
- Enterprise 套餐包含单元；可额外购买单元
- 在此跟踪用量：https://app.ahrefs.com/account/limits-and-usage/web

### 成本优化技巧
1. **限制返回行数**：使用 `limit` 参数降低成本
2. **选择特定列**：使用 `select` 参数只取所需字段
3. **批量请求**：在一次调用中处理多个目标（最多 100 个）
4. **缓存结果**：在本地存储频繁访问的数据
5. **使用日期范围**：在不需要时限制历史数据

### 速率限制
- **每分钟 60 个请求**（默认）
- 超出限制时返回 HTTP 429
- 为重试实现指数退避

## 用法示例

### Site Explorer - 获取反向链接与引荐域名
```bash
DATE=$(date +%Y-%m-%d)
curl -X GET "https://api.ahrefs.com/v3/site-explorer/backlinks-stats?date=$DATE&target=example.com" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

返回：
```json
{
  "metrics": {
    "live": 4545,
    "all_time": 25318,
    "live_refdomains": 718,
    "all_time_refdomains": 3272
  }
}
```

### 获取自然关键词与流量
```bash
DATE=$(date +%Y-%m-%d)
curl -X GET "https://api.ahrefs.com/v3/site-explorer/metrics?date=$DATE&target=example.com" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

返回：
```json
{
  "metrics": {
    "org_keywords": 6925,
    "org_traffic": 38702,
    "org_keywords_1_3": 1560,
    "org_cost": 2372016
  }
}
```

### 获取 Domain Rating
```bash
DATE=$(date +%Y-%m-%d)
curl -X GET "https://api.ahrefs.com/v3/site-explorer/domain-rating?date=$DATE&target=example.com" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

返回：
```json
{
  "domain_rating": {
    "domain_rating": 43.0,
    "ahrefs_rank": 1189155
  }
}
```

### 获取热门页面
```bash
DATE=$(date +%Y-%m-%d)
curl -X GET "https://api.ahrefs.com/v3/site-explorer/top-pages?date=$DATE&target=example.com&limit=10&select=url,sum_traffic" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

### Keywords Explorer - 关键词研究
```bash
curl -X GET "https://api.ahrefs.com/v3/keywords-explorer/overview?keyword=seo+tools&country=us" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

返回：
```json
{
  "keyword": "seo tools",
  "volume": 14000,
  "keyword_difficulty": 75,
  "cpc": 25.50,
  "serp_features": ["featured_snippet", "people_also_ask"],
  "traffic_potential": 18500
}
```

### Keywords Explorer - 相关关键词
```bash
curl -X GET "https://api.ahrefs.com/v3/keywords-explorer/related-keywords?keyword=seo+tools&country=us&limit=50" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

### SERP Overview - 分析搜索结果
```bash
curl -X GET "https://api.ahrefs.com/v3/serp-overview?keyword=seo+tools&country=us" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

返回带域名指标的前 100 个自然结果。

### Rank Tracker - 获取项目排名
**注意：** 需要在 Ahrefs 网页界面中预先配置项目。

```bash
curl -X GET "https://api.ahrefs.com/v3/rank-tracker/project?project_id=12345" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

### Site Audit - 获取项目问题
**注意：** 需要在 Ahrefs 网页界面中预先配置项目。

```bash
curl -X GET "https://api.ahrefs.com/v3/site-audit/project?project_id=12345" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN"
```

### Batch Analysis - 多个域名
```bash
curl -X POST "https://api.ahrefs.com/v3/site-explorer/batch/metrics" \
  -H "Authorization: Bearer $AHREFS_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "targets": ["example.com", "competitor1.com", "competitor2.com"],
    "date": "2026-02-18"
  }'
```

在一次请求中返回所有域名的指标。

## 常见工作流程

### 关键词研究工作流程
1. 获取关键词概览（搜索量、难度、CPC）
2. 获取相关关键词和问题
3. 分析排名靠前内容的 SERP
4. 识别关键词难度和流量潜力
5. 导出排好优先级的关键词列表

### 竞争分析工作流程
1. 比较域名指标（DR、流量、关键词）
2. 分析竞争对手的反向链接画像
3. 识别内容缺口
4. 找出竞争对手有排名而你没有的关键词
5. 发现反向链接机会

### 技术 SEO 审核工作流程
**需要 Site Audit 项目**
1. 获取站点健康概览
2. 按严重程度识别关键问题
3. 分析内部链接结构
4. 审查页面性能指标
5. 生成排好优先级的修复列表

### 内容策略工作流程
1. 研究目标关键词（Keywords Explorer）
2. 分析排名靠前的内容（SERP Overview）
3. 识别与竞争对手相比的内容缺口
4. 基于流量潜力规划内容
5. 随时间跟踪排名（Rank Tracker）

### 批量域名分析工作流程
1. 整理目标域名列表
2. 发起批量 API 请求（最多 100 个域名）
3. 跨所有域名比较指标
4. 识别规律与机会
5. 导出对比分析

## 最佳实践

1. **速率限制**：遵守 API 速率限制（默认 60 请求/分钟）
2. **API 单元**：监控用量并优化查询（限制行数、选择列）
3. **缓存**：为频繁访问的数据缓存响应
4. **分页**：对大型数据集使用 `limit` 和 `offset` 参数
5. **批量请求**：分析多个目标时使用批量端点
6. **错误处理**：检查 401（认证）、429（速率限制）、404（未找到）
7. **项目要求**：Rank Tracker 和 Site Audit 需要预先配置的项目

## 环境变量

从工作区的 `.env` 文件加载令牌：
```powershell
# PowerShell
$env:AHREFS_API_TOKEN = (Get-Content ~/.openclaw/workspace/.env -Raw | Select-String "AHREFS_API_TOKEN=([^\r\n]+)" | ForEach-Object { $_.Matches.Groups[1].Value })
```

```bash
# Bash
export AHREFS_API_TOKEN=$(grep AHREFS_API_TOKEN ~/.openclaw/workspace/.env | cut -d'=' -f2)
```

## 响应格式

API 响应因端点而异，但通常返回 JSON：

**统计端点**（backlinks-stats、metrics、domain-rating）：
```json
{
  "metrics": { /* metric fields */ },
  "domain_rating": { /* rating fields */ }
}
```

**列表端点**（top-pages、backlinks 等）：
```json
{
  "pages": [ /* array of results */ ],
  "backlinks": [ /* array of results */ ]
}
```

## 故障排查

### 身份验证错误
- 确认令牌已正确设置在 `.env` 中
- 检查令牌是否已过期
- 确保请求头中为 Bearer 令牌格式

### 速率限制
- 实现指数退避
- 在适当时缓存响应
- 在可用时使用批量端点

### 数据未找到
- 确认域名/URL 格式
- 检查该域名是否存在于 Ahrefs 索引中
- 尝试备用的目标格式（带/不带 www）
