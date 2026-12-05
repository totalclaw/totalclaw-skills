---
name: adwhiz
description: |
  通过 AI 编码工具管理 Google Ads 和 Meta (Facebook) 广告。 99 MCP
  使用自然语言审核、创建和优化广告帐户的工具。
description_en: "Manage Google Ads and Meta (Facebook) ads with AI coding tools. 99 MCP tools to audit, create and optimize ad accounts using natural language."
description_ar: "إدارة إعلانات Google Ads وMeta (Facebook) عبر أدوات الترميز بالذكاء الاصطناعي. 99 MCP لتدقيق وإنشاء وتحسين حسابات الإعلانات باللغة الطبيعية."
description_ms: "Urus iklan Google Ads dan Meta (Facebook) melalui alat pengekodan AI. 99 MCP alat untuk menyemak, mencipta dan mengoptimumkan akaun iklan menggunakan bahasa semula jadi."
description_vi: "Quản lý quảng cáo Google Ads và Meta (Facebook) bằng công cụ mã hóa AI. 99 MCP công cụ để xem xét, tạo và tối ưu hóa tài khoản quảng cáo bằng ngôn ngữ tự nhiên."
metadata:
  openclaw:
    primaryEnv: "ADWHIZ_API_KEY"
    requires:
      env:
        - "ADWHIZ_API_KEY"
    homepage: "https://adwhiz.ai"
    source: "https://github.com/iamzifei/adwhiz"
    license: "MIT"
---

# AdWhiz — Google Ads & Meta Ads MCP Server

AdWhiz is a hosted MCP server that connects your AI coding tool to the
Google Ads API and Meta (Facebook) Graph API through a secure, authenticated
proxy. It exposes **99 tools** across 7 categories so you can audit, create,
and manage ad campaigns across both platforms using plain English.

All API calls are authenticated via your personal `ADWHIZ_API_KEY` and routed
through the AdWhiz server at `mcp.adwhiz.ai`. No Google or Meta credentials
are stored by the skill — authentication is handled entirely server-side
after you link your ad accounts at https://adwhiz.ai/connect.

## Security & Permissions Model

- **OAuth 2.0**: User authenticates with Google and/or Meta via AdWhiz's web
  UI. Refresh tokens (Google) and long-lived access tokens (Meta) are encrypted
  at rest (AES-256-GCM) and never exposed to the agent.
- **API key scoping**: Each `ADWHIZ_API_KEY` is bound to a single user's
  connected accounts. Cross-user access is not possible.
- **Write safety**: All Google Ads write tools create entities in **PAUSED**
  status by default. Meta write tools require explicit status parameters.
- **Mutation logging**: Every mutation is recorded in the `get_operation_log`
  tool for full auditability.
- **Read-only by default**: 36 of 99 tools are strictly read-only and cannot
  modify your accounts.
- **Confirmation required**: Write tools require user confirmation before
  executing via the agent's standard permission flow.
- **No arbitrary code execution**: The MCP server is a hosted HTTP service.
  No code is downloaded or executed on the user's machine beyond the thin
  MCP client wrapper.

## Google Ads Tools (70)

### Account (2 tools) — Read-only
| Tool | Description |
|------|-------------|
| `list_accounts` | List all accessible Google Ads accounts (auto-expands MCC child accounts) |
| `get_account_info` | Get account details (currency, timezone, optimization score) |

### Read (20 tools) — Read-only
| Tool | Description |
|------|-------------|
| `list_campaigns` | List campaigns with status, type, budget, bidding strategy |
| `get_campaign_performance` | Campaign metrics: cost, clicks, conversions, CTR, CPA, ROAS |
| `list_ad_groups` | List ad groups with bids, filtered by campaign |
| `list_ads` | List ads with headlines, descriptions, final URLs |
| `list_keywords` | Keywords with match types, bids, quality scores |
| `get_search_terms` | Search terms report (actual queries triggering ads) |
| `list_negative_keywords` | Negative keywords at campaign, ad group, or account level |
| `list_assets` | Sitelinks, callouts, structured snippets |
| `list_conversion_actions` | Conversion actions with status, type, category |
| `list_budgets` | Campaign budgets with associated campaigns |
| `list_bidding_strategies` | Portfolio bidding strategies |
| `list_audience_segments` | Audience targeting criteria |
| `list_user_lists` | Remarketing/audience lists for targeting |
| `get_operation_log` | Recent mutations performed via AdWhiz |
| `list_recommendations` | Google Ads recommendations (add keywords, raise bids, fix ad strength) |
| `get_change_history` | Change audit log: who changed what and when |
| `list_geo_targets` | Geographic location targeting on campaigns |
| `list_ad_schedules` | Ad schedule (dayparting) criteria on campaigns |
| `list_labels` | Labels for organizing campaigns, ad groups, ads, keywords |
| `generate_keyword_ideas` | Keyword ideas with search volume, competition, bid ranges |

### Write (45 tools) — Requires user confirmation
| Tool | Description |
|------|-------------|
| `create_campaign` | Create Search, Display, PMax, or Video campaign (starts PAUSED) |
| `update_campaign` | Update campaign name |
| `set_campaign_status` | Pause, enable, or remove a campaign |
| `create_ad_group` | Create an ad group in a campaign |
| `update_ad_group` | Update ad group name or CPC bid |
| `set_ad_group_status` | Pause, enable, or remove an ad group |
| `create_responsive_search_ad` | Create RSA with headlines + descriptions (starts PAUSED) |
| `set_ad_status` | Pause, enable, or remove an ad |
| `add_keywords` | Add keywords with match types and bids |
| `update_keyword_bid` | Change a keyword's CPC bid |
| `set_keyword_status` | Pause, enable, or remove a keyword |
| `add_negative_keyword` | Add negative keyword at campaign or ad group level |
| `remove_negative_keyword` | Remove a negative keyword |
| `create_shared_negative_list` | Create a shared negative keyword list |
| `add_to_shared_list` | Add keywords to a shared negative list |
| `attach_shared_list` | Attach shared list to a campaign |
| `create_sitelink` | Create a sitelink asset |
| `create_callout` | Create a callout asset |
| `create_structured_snippet` | Create a structured snippet asset |
| `create_price_extension` | Create a price extension asset |
| `link_asset_to_campaign` | Link asset to a campaign |
| `unlink_asset_from_campaign` | Unlink asset from a campaign |
| `create_conversion_action` | Create a conversion tracking action |
| `update_conversion_action` | Update conversion action name or status |
| `create_budget` | Create a campaign budget |
| `update_budget` | Update budget amount or name |
| `create_bidding_strategy` | Create a portfolio bidding strategy |
| `add_audience_to_campaign` | Add audience targeting to a campaign |
| `update_responsive_search_ad` | Update RSA headlines, descriptions, or URLs |
| `link_asset_to_ad_group` | Link asset to an ad group |
| `unlink_asset_from_ad_group` | Remove asset-to-ad-group linkage |
| `upload_click_conversions` | Upload offline click conversions (gclid-based) |
| `upload_customer_list` | Upload hashed PII to Customer Match user list |
| `apply_recommendation` | Apply a Google Ads recommendation |
| `dismiss_recommendation` | Dismiss a Google Ads recommendation |
| `add_geo_targeting` | Add geographic location targeting to a campaign |
| `remove_geo_targeting` | Remove geographic location target from a campaign |
| `add_ad_schedule` | Add ad schedule (dayparting) to a campaign |
| `remove_ad_schedule` | Remove ad schedule criterion from a campaign |
| `set_device_bid_adjustment` | Set device bid adjustment (mobile, desktop, tablet) |
| `set_demographic_targeting` | Set demographic targeting (age, gender, income) |
| `create_label` | Create a label for organizing entities |
| `apply_label` | Apply a label to a campaign, ad group, or ad |
| `remove_label` | Remove a label from a campaign, ad group, or ad |
| `create_asset_group` | Create an asset group for Performance Max campaigns |

### Audit (2 tools) — Read-only analysis
| Tool | Description |
|------|-------------|
| `run_mini_audit` | Quick 3-metric audit: wasted spend, best/worst CPA, projected savings |
| `run_full_audit` | Comprehensive audit: campaigns, keywords, search terms, issues, recommendations |

### Query (1 tool) — Read-only, bounded
| Tool | Description |
|------|-------------|
| `run_gaql_query` | Execute a read-only GAQL query against your account (max 1,000 rows, SELECT only) |

## Meta (Facebook) Ads Tools (29)

### Meta Read (13 tools) — Read-only
| Tool | Description |
|------|-------------|
| `meta_list_ad_accounts` | List all connected Meta ad accounts |
| `meta_list_campaigns` | List campaigns with status, objective, budget |
| `meta_get_campaign_insights` | Per-campaign metrics: spend, clicks, CTR, CPA, frequency (with optional breakdowns) |
| `meta_list_ad_sets` | List ad sets with targeting, status, budget |
| `meta_list_ads` | List ads with creative details (title, body, image URL) |
| `meta_get_account_insights` | Account-level aggregated metrics with daily breakdown |
| `meta_get_ad_set_insights` | Per-ad-set performance metrics: spend, clicks, CPA, frequency |
| `meta_get_ad_insights` | Per-ad performance metrics: spend, clicks, conversions, CPA |
| `meta_get_ad_creatives` | List ad creatives or get creative for a specific ad |
| `meta_search_interests` | Search targetable interest audiences by keyword |
| `meta_search_geo_locations` | Search geographic locations for targeting |
| `meta_estimate_audience_size` | Estimate reach of a targeting spec |
| `meta_get_account_pages` | List Facebook pages available for running ads |

### Meta Write (15 tools) — Requires user confirmation
| Tool | Description |
|------|-------------|
| `meta_set_campaign_status` | Pause or activate a Meta campaign |
| `meta_update_campaign_budget` | Update a Meta campaign's daily or lifetime budget |
| `meta_set_ad_set_status` | Pause or activate a Meta ad set |
| `meta_set_ad_status` | Pause or activate a Meta ad |
| `meta_create_campaign` | Create a new Meta campaign with objective and budget |
| `meta_create_ad_set` | Create an ad set with targeting, budget, optimization goal |
| `meta_create_ad_creative` | Create ad creative with image/video, link, CTA |
| `meta_create_ad` | Create an ad linking an ad set to a creative |
| `meta_update_campaign` | Update campaign name, budget, end time, spend cap |
| `meta_update_ad_set` | Update ad set name, budget, targeting, schedule |
| `meta_update_ad` | Update ad name, creative, or status |
| `meta_create_custom_audience` | Create custom audience from customer lists or website visitors |
| `meta_create_lookalike_audience` | Create lookalike audience from source audience |
| `meta_upload_ad_image` | Upload image from URL for ad creatives |
| `meta_duplicate_campaign` | Duplicate campaign with all ad sets and ads |

### Meta Audit (1 tool) — Read-only analysis
| Tool | Description |
|------|-------------|
| `meta_run_mini_audit` | Quick health audit: score (0-100) across wasted spend, CPA efficiency, budget utilization, creative fatigue |

## MCP Server Configuration

AdWhiz uses **HTTP transport** to connect to the hosted MCP server. No npm
packages are downloaded or executed at runtime.

```json
{
  "mcpServers": {
    "adwhiz": {
      "transport": "http",
      "url": "https://mcp.adwhiz.ai/mcp",
      "headers": {
        "Authorization": "Bearer ${ADWHIZ_API_KEY}"
      }
    }
  }
}
```

## REST API (Alternative to MCP)

For platforms that cannot use the MCP protocol (GPT Actions, Dify, Coze, or
any HTTP-based workflow), AdWhiz also exposes all 99 tools as a standard
REST API with an OpenAPI 3.1.0 spec:

- **OpenAPI spec**: https://mcp.adwhiz.ai/api/v1/openapi.json
- **Tool listing**: https://mcp.adwhiz.ai/api/v1/tools
- **Tool execution**: `POST https://mcp.adwhiz.ai/api/v1/tools/{tool_name}`

```bash
# Example: list campaigns via REST API
curl -X POST https://mcp.adwhiz.ai/api/v1/tools/list_campaigns \
  -H "Authorization: Bearer $ADWHIZ_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"customer_id": "1234567890"}'
```

Import the OpenAPI spec URL into any platform that supports OpenAPI actions
to auto-discover all 99 tools.

## Quick Install

```bash
clawhub install adwhiz
```

This adds the MCP server configuration above to your settings. You will be
prompted to provide your `ADWHIZ_API_KEY`.

## Getting Your API Key

1. Sign up at https://adwhiz.ai
2. Connect your Google Ads and/or Meta Ads account via OAuth
3. Copy your API key from the dashboard settings page

## Example Prompts

### Google Ads
- "Audit my Google Ads account and show the top 5 waste areas"
- "Pause all campaigns with CPA above $150"
- "Add these negative keywords to my Search campaigns: [list]"
- "Create a new Search campaign targeting lawyers in New York with $100/day budget"
- "Show me search terms wasting money and suggest negatives"
- "What is my account's average Quality Score this month?"

### Meta Ads
- "Audit my Meta Ads account and show the health score"
- "List all active Meta campaigns with their spend and CTR"
- "Pause the Meta campaign with the highest frequency"
- "Show me daily spend trends for my Meta account over the last 30 days"
- "Which Meta ad sets have the worst CPA?"

## Data Handling

- AdWhiz only accesses the ad accounts you explicitly linked
- No campaign data is stored beyond the duration of each API request
- Mutation logs are retained for 30 days for auditability
- You can revoke access at any time from https://adwhiz.ai/connect

## Documentation

Full documentation: https://adwhiz.ai/docs

---

## 中文说明

# AdWhiz — Google Ads 与 Meta Ads MCP 服务器

AdWhiz 是一个托管的 MCP 服务器，它通过一个安全、经过身份验证的代理，将你的 AI 编码工具连接到 Google Ads API 和 Meta (Facebook) Graph API。它在 7 个类别中提供 **99 个工具**，让你可以使用纯英文跨两个平台审核、创建和管理广告系列。

所有 API 调用都通过你的个人 `ADWHIZ_API_KEY` 进行身份验证，并通过位于 `mcp.adwhiz.ai` 的 AdWhiz 服务器路由。该 skill 不会存储任何 Google 或 Meta 凭据——在你于 https://adwhiz.ai/connect 关联广告账户后，身份验证完全在服务器端处理。

## 安全与权限模型

- **OAuth 2.0**：用户通过 AdWhiz 的 Web UI 使用 Google 和/或 Meta 进行身份验证。刷新令牌 (Google) 和长期访问令牌 (Meta) 在静态存储时被加密 (AES-256-GCM)，且永不暴露给代理。
- **API 密钥范围限定**：每个 `ADWHIZ_API_KEY` 都绑定到单个用户已连接的账户。无法进行跨用户访问。
- **写入安全**：所有 Google Ads 写入工具默认以 **PAUSED**（暂停）状态创建实体。Meta 写入工具需要显式的状态参数。
- **变更日志**：每次变更都记录在 `get_operation_log` 工具中，可完整审计。
- **默认只读**：99 个工具中有 36 个是严格只读的，无法修改你的账户。
- **需要确认**：写入工具在执行前需要通过代理的标准权限流程获得用户确认。
- **不执行任意代码**：MCP 服务器是一个托管的 HTTP 服务。除了轻量的 MCP 客户端包装器外，不会在用户机器上下载或执行任何代码。

## Google Ads 工具 (70)

### 账户 (2 个工具) — 只读
| 工具 | 描述 |
|------|-------------|
| `list_accounts` | 列出所有可访问的 Google Ads 账户（自动展开 MCC 子账户） |
| `get_account_info` | 获取账户详情（货币、时区、优化得分） |

### 读取 (20 个工具) — 只读
| 工具 | 描述 |
|------|-------------|
| `list_campaigns` | 列出广告系列及其状态、类型、预算、出价策略 |
| `get_campaign_performance` | 广告系列指标：成本、点击、转化、CTR、CPA、ROAS |
| `list_ad_groups` | 列出广告组及其出价，按广告系列筛选 |
| `list_ads` | 列出广告及其标题、描述、最终 URL |
| `list_keywords` | 关键字及其匹配类型、出价、质量得分 |
| `get_search_terms` | 搜索字词报告（触发广告的实际查询） |
| `list_negative_keywords` | 广告系列、广告组或账户级别的否定关键字 |
| `list_assets` | 附加链接、宣传信息、结构化摘要 |
| `list_conversion_actions` | 转化操作及其状态、类型、类别 |
| `list_budgets` | 广告系列预算及关联的广告系列 |
| `list_bidding_strategies` | 组合出价策略 |
| `list_audience_segments` | 受众定位条件 |
| `list_user_lists` | 用于定位的再营销/受众列表 |
| `get_operation_log` | 通过 AdWhiz 执行的近期变更 |
| `list_recommendations` | Google Ads 建议（添加关键字、提高出价、修复广告强度） |
| `get_change_history` | 变更审计日志：谁在何时更改了什么 |
| `list_geo_targets` | 广告系列上的地理位置定位 |
| `list_ad_schedules` | 广告系列上的广告排期（时段定位）条件 |
| `list_labels` | 用于组织广告系列、广告组、广告、关键字的标签 |
| `generate_keyword_ideas` | 关键字创意及其搜索量、竞争度、出价范围 |

### 写入 (45 个工具) — 需要用户确认
| 工具 | 描述 |
|------|-------------|
| `create_campaign` | 创建搜索、展示、PMax 或视频广告系列（以 PAUSED 状态启动） |
| `update_campaign` | 更新广告系列名称 |
| `set_campaign_status` | 暂停、启用或移除广告系列 |
| `create_ad_group` | 在广告系列中创建广告组 |
| `update_ad_group` | 更新广告组名称或 CPC 出价 |
| `set_ad_group_status` | 暂停、启用或移除广告组 |
| `create_responsive_search_ad` | 创建带标题和描述的 RSA（以 PAUSED 状态启动） |
| `set_ad_status` | 暂停、启用或移除广告 |
| `add_keywords` | 添加带匹配类型和出价的关键字 |
| `update_keyword_bid` | 更改关键字的 CPC 出价 |
| `set_keyword_status` | 暂停、启用或移除关键字 |
| `add_negative_keyword` | 在广告系列或广告组级别添加否定关键字 |
| `remove_negative_keyword` | 移除否定关键字 |
| `create_shared_negative_list` | 创建共享否定关键字列表 |
| `add_to_shared_list` | 向共享否定列表添加关键字 |
| `attach_shared_list` | 将共享列表附加到广告系列 |
| `create_sitelink` | 创建附加链接素材 |
| `create_callout` | 创建宣传信息素材 |
| `create_structured_snippet` | 创建结构化摘要素材 |
| `create_price_extension` | 创建价格附加信息素材 |
| `link_asset_to_campaign` | 将素材关联到广告系列 |
| `unlink_asset_from_campaign` | 取消素材与广告系列的关联 |
| `create_conversion_action` | 创建转化跟踪操作 |
| `update_conversion_action` | 更新转化操作名称或状态 |
| `create_budget` | 创建广告系列预算 |
| `update_budget` | 更新预算金额或名称 |
| `create_bidding_strategy` | 创建组合出价策略 |
| `add_audience_to_campaign` | 向广告系列添加受众定位 |
| `update_responsive_search_ad` | 更新 RSA 的标题、描述或 URL |
| `link_asset_to_ad_group` | 将素材关联到广告组 |
| `unlink_asset_from_ad_group` | 移除素材与广告组的关联 |
| `upload_click_conversions` | 上传离线点击转化（基于 gclid） |
| `upload_customer_list` | 将哈希后的 PII 上传到客户匹配用户列表 |
| `apply_recommendation` | 应用 Google Ads 建议 |
| `dismiss_recommendation` | 忽略 Google Ads 建议 |
| `add_geo_targeting` | 向广告系列添加地理位置定位 |
| `remove_geo_targeting` | 从广告系列移除地理位置定位 |
| `add_ad_schedule` | 向广告系列添加广告排期（时段定位） |
| `remove_ad_schedule` | 从广告系列移除广告排期条件 |
| `set_device_bid_adjustment` | 设置设备出价调整（移动、桌面、平板） |
| `set_demographic_targeting` | 设置人口统计定位（年龄、性别、收入） |
| `create_label` | 创建用于组织实体的标签 |
| `apply_label` | 将标签应用于广告系列、广告组或广告 |
| `remove_label` | 从广告系列、广告组或广告移除标签 |
| `create_asset_group` | 为 Performance Max 广告系列创建素材资源组 |

### 审核 (2 个工具) — 只读分析
| 工具 | 描述 |
|------|-------------|
| `run_mini_audit` | 快速 3 指标审核：浪费的支出、最佳/最差 CPA、预计节省 |
| `run_full_audit` | 全面审核：广告系列、关键字、搜索字词、问题、建议 |

### 查询 (1 个工具) — 只读、有界限
| 工具 | 描述 |
|------|-------------|
| `run_gaql_query` | 对你的账户执行只读 GAQL 查询（最多 1,000 行，仅限 SELECT） |

## Meta (Facebook) Ads 工具 (29)

### Meta 读取 (13 个工具) — 只读
| 工具 | 描述 |
|------|-------------|
| `meta_list_ad_accounts` | 列出所有已连接的 Meta 广告账户 |
| `meta_list_campaigns` | 列出广告系列及其状态、目标、预算 |
| `meta_get_campaign_insights` | 单广告系列指标：支出、点击、CTR、CPA、频次（可选细分） |
| `meta_list_ad_sets` | 列出广告组及其定位、状态、预算 |
| `meta_list_ads` | 列出广告及其素材详情（标题、正文、图片 URL） |
| `meta_get_account_insights` | 账户级别聚合指标，含每日细分 |
| `meta_get_ad_set_insights` | 单广告组效果指标：支出、点击、CPA、频次 |
| `meta_get_ad_insights` | 单广告效果指标：支出、点击、转化、CPA |
| `meta_get_ad_creatives` | 列出广告素材或获取特定广告的素材 |
| `meta_search_interests` | 按关键字搜索可定位的兴趣受众 |
| `meta_search_geo_locations` | 搜索用于定位的地理位置 |
| `meta_estimate_audience_size` | 估算定位规格的覆盖人数 |
| `meta_get_account_pages` | 列出可用于投放广告的 Facebook 主页 |

### Meta 写入 (15 个工具) — 需要用户确认
| 工具 | 描述 |
|------|-------------|
| `meta_set_campaign_status` | 暂停或激活 Meta 广告系列 |
| `meta_update_campaign_budget` | 更新 Meta 广告系列的每日或总预算 |
| `meta_set_ad_set_status` | 暂停或激活 Meta 广告组 |
| `meta_set_ad_status` | 暂停或激活 Meta 广告 |
| `meta_create_campaign` | 创建带目标和预算的新 Meta 广告系列 |
| `meta_create_ad_set` | 创建带定位、预算、优化目标的广告组 |
| `meta_create_ad_creative` | 创建带图片/视频、链接、CTA 的广告素材 |
| `meta_create_ad` | 创建将广告组关联到素材的广告 |
| `meta_update_campaign` | 更新广告系列名称、预算、结束时间、支出上限 |
| `meta_update_ad_set` | 更新广告组名称、预算、定位、排期 |
| `meta_update_ad` | 更新广告名称、素材或状态 |
| `meta_create_custom_audience` | 从客户列表或网站访客创建自定义受众 |
| `meta_create_lookalike_audience` | 从源受众创建相似受众 |
| `meta_upload_ad_image` | 从 URL 上传用于广告素材的图片 |
| `meta_duplicate_campaign` | 复制广告系列及其所有广告组和广告 |

### Meta 审核 (1 个工具) — 只读分析
| 工具 | 描述 |
|------|-------------|
| `meta_run_mini_audit` | 快速健康审核：跨浪费支出、CPA 效率、预算利用率、素材疲劳的评分 (0-100) |

## MCP 服务器配置

AdWhiz 使用 **HTTP 传输**连接到托管的 MCP 服务器。运行时不会下载或执行任何 npm 包。

```json
{
  "mcpServers": {
    "adwhiz": {
      "transport": "http",
      "url": "https://mcp.adwhiz.ai/mcp",
      "headers": {
        "Authorization": "Bearer ${ADWHIZ_API_KEY}"
      }
    }
  }
}
```

## REST API（MCP 的替代方案）

对于无法使用 MCP 协议的平台（GPT Actions、Dify、Coze 或任何基于 HTTP 的工作流），AdWhiz 还将全部 99 个工具作为带 OpenAPI 3.1.0 规范的标准 REST API 提供：

- **OpenAPI 规范**：https://mcp.adwhiz.ai/api/v1/openapi.json
- **工具列表**：https://mcp.adwhiz.ai/api/v1/tools
- **工具执行**：`POST https://mcp.adwhiz.ai/api/v1/tools/{tool_name}`

```bash
# Example: list campaigns via REST API
curl -X POST https://mcp.adwhiz.ai/api/v1/tools/list_campaigns \
  -H "Authorization: Bearer $ADWHIZ_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"customer_id": "1234567890"}'
```

将 OpenAPI 规范 URL 导入任何支持 OpenAPI actions 的平台，即可自动发现全部 99 个工具。

## 快速安装

```bash
clawhub install adwhiz
```

这会将上述 MCP 服务器配置添加到你的设置中。系统会提示你提供 `ADWHIZ_API_KEY`。

## 获取你的 API 密钥

1. 在 https://adwhiz.ai 注册
2. 通过 OAuth 连接你的 Google Ads 和/或 Meta Ads 账户
3. 从仪表板设置页面复制你的 API 密钥

## 示例提示

### Google Ads
- "审核我的 Google Ads 账户并显示前 5 个浪费区域"
- "暂停所有 CPA 高于 $150 的广告系列"
- "将这些否定关键字添加到我的搜索广告系列：[列表]"
- "创建一个新的搜索广告系列，定位纽约的律师，每日预算 $100"
- "向我展示浪费金钱的搜索字词并建议否定关键字"
- "我账户本月的平均质量得分是多少？"

### Meta Ads
- "审核我的 Meta Ads 账户并显示健康得分"
- "列出所有活跃的 Meta 广告系列及其支出和 CTR"
- "暂停频次最高的 Meta 广告系列"
- "向我展示过去 30 天我 Meta 账户的每日支出趋势"
- "哪些 Meta 广告组的 CPA 最差？"

## 数据处理

- AdWhiz 仅访问你明确关联的广告账户
- 除每次 API 请求期间外，不存储任何广告系列数据
- 变更日志保留 30 天以供审计
- 你可随时从 https://adwhiz.ai/connect 撤销访问权限

## 文档

完整文档：https://adwhiz.ai/docs
