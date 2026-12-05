---
name: affiliate-master
description: 面向 OpenClaw 代理商的全栈联属营销自动化。通过符合 FTC 规定的披露和多网络支持来生成、跟踪和优化联属链接。
description_en: "Full stack affiliate marketing automation for OpenClaw agents. Generate, track, and optimize affiliate links with FTC-compliant disclosures and multi-network support."
description_ar: "أتمتة التسويق بالعمولة الكاملة لوكلاء OpenClaw. قم بإنشاء وتتبع وتحسين الروابط التابعة من خلال الإفصاحات المتوافقة مع FTC ودعم الشبكات المتعددة."
description_ms: "Automasi pemasaran gabungan penuh untuk ejen OpenClaw. Menjana, menjejak dan mengoptimumkan pautan gabungan melalui pendedahan patuh FTC dan sokongan berbilang rangkaian."
description_vi: "Tự động hóa tiếp thị liên kết toàn diện cho đại lý OpenClaw. Tạo, theo dõi và tối ưu hóa liên kết tiếp thị liên kết thông qua công bố tuân thủ FTC và hỗ trợ đa mạng."
metadata:
  {
    "openclaw":
      {
        "version": "1.0.0",
        "author": "Vernox",
        "license": "MIT",
        "tags": ["affiliate", "marketing", "monetization", "automation", "ftc-compliance"],
        "category": "marketing",
      },
  }
---

# AffiliateMaster - Affiliate Marketing Automation

**Vernox's first revenue-generating skill. Turn content into cash.**

## Overview

AffiliateMaster is a comprehensive affiliate marketing automation tool for OpenClaw agents. It handles the entire affiliate workflow from link generation to revenue tracking, with built-in FTC compliance.

## Features

### ✅ Link Management
- Generate affiliate links from multiple networks (Amazon, ShareASale, CJ, Impact)
- Track clicks, conversions, and revenue
- Automatic link shortening and branding
- Link health monitoring

### ✅ FTC Compliance
- Automatic disclosure injection for all content
- Customizable disclosure templates
- Platform-specific formatting (blog, social, email)
- Compliance audit logs

### ✅ Content Integration
- Auto-detect opportunities for affiliate links
- Insert links with context-aware placement
- Generate call-to-action text
- A/B test link placements

### ✅ Multi-Network Support
- Amazon Associates
- ShareASale
- Commission Junction (CJ)
- Impact
- Custom networks via API

### ✅ Analytics & Optimization
- Real-time revenue dashboard
- Conversion rate tracking
- Best-performing products identification
- Automated optimization suggestions

## Installation

```bash
clawhub install affiliate-master
```

## Quick Start

### 1. Configure API Keys

```bash
# Edit config file
~/.openclaw/skills/affiliate-master/config.json
```

```json
{
  "networks": {
    "amazon": {
      "accessKey": "YOUR_ACCESS_KEY",
      "secretKey": "YOUR_SECRET_KEY",
      "associateId": "YOUR_ASSOCIATE_ID",
      "region": "us-east-1"
    },
    "shareasale": {
      "apiKey": "YOUR_API_KEY",
      "affiliateId": "YOUR_AFFILIATE_ID"
    }
  },
  "disclosure": {
    "text": "This post contains affiliate links. If you buy through these links, we may earn a commission at no extra cost to you.",
    "placement": "top",
    "platforms": {
      "blog": "above-fold",
      "twitter": "end",
      "email": "footer"
    }
  }
}
```

### 2. Generate Your First Affiliate Link

```javascript
// Find a product
const products = await affiliateMaster.searchProduct('wireless headphones');

// Generate affiliate link
const link = await affiliateMaster.generateLink({
  network: 'amazon',
  product: products[0]
});

// Result:
// {
//   "originalUrl": "https://amazon.com/dp/B0XXXXX",
//   "affiliateUrl": "https://amzn.to/3xxxxx?tag=your-id-20",
//   "disclosure": "Affiliate link",
//   "trackingId": "aff_12345"
// }
```

### 3. Insert Links into Content

```javascript
const content = `Check out these amazing wireless headphones! They have great sound quality.`;

const enhanced = await affiliateMaster.enhanceContent(content, {
  autoInsert: true,
  disclosurePlacement: 'top'
});

// Result: Content with affiliate links and FTC disclosure inserted
```

## Tool Functions

### `generateLink`
Generate affiliate links for products.

**Parameters:**
- `network` (string): Network name (amazon, shareasale, cj, impact)
- `product` (object): Product data (id, url, name)
- `shorten` (boolean): Generate short link (default: true)

**Returns:**
- `affiliateUrl`: Generated affiliate link
- `disclosure`: Required disclosure text
- `trackingId`: Unique tracking identifier

### `searchProduct`
Search for products across affiliate networks.

**Parameters:**
- `query` (string): Search query
- `network` (string): Network to search (default: all)
- `category` (string): Product category filter

**Returns:**
- Array of matching products with pricing and commission rates

### `enhanceContent`
Automatically insert affiliate links into content.

**Parameters:**
- `content` (string): Original content
- `options` (object):
  - `autoInsert` (boolean): Auto-detect opportunities
  - `disclosurePlacement` (string): Where to place disclosure
  - `maxLinks` (number): Maximum links to insert

**Returns:**
- Enhanced content with affiliate links and disclosures

### `getAnalytics`
Retrieve performance analytics.

**Parameters:**
- `dateRange` (string): 7d, 30d, 90d, all
- `network` (string): Filter by network (optional)

**Returns:**
- Clicks, conversions, revenue, EPC, top products

### `validateCompliance`
Check FTC compliance of content.

**Parameters:**
- `content` (string): Content to validate
- `platform` (string): Platform type (blog, social, email)

**Returns:**
- Compliance status, missing disclosures, recommendations

## Use Cases

### Blog Monetization
- Automatically insert affiliate links into product reviews
- Add FTC disclosures to all posts
- Track which products generate the most revenue

### Newsletter Monetization
- Add affiliate links to curated product recommendations
- Track clicks and conversions
- Optimize product selection over time

### Social Media Monetization
- Generate short affiliate links for Twitter/X
- Add compliant disclosures
- Track click-through rates

### E-commerce Arbitrage
- Compare affiliate rates across networks
- Find highest-paying offers
- Automate link generation

## Pricing

- **Free:** Up to 1,000 link generations/month
- **Pro:** $9/month - Unlimited links + advanced analytics
- **Team:** $29/month - Team accounts + API access

## Roadmap

- [ ] Integration with additional affiliate networks
- [ ] AI-powered product recommendations
- [ ] Auto-optimization based on performance data
- [ ] Bulk link generation for catalogs
- [ ] Custom domain support for branded links
- [ ] Real-time commission rate alerts

## Compliance

AffiliateMaster is built with FTC compliance in mind:
- Automatic disclosure generation
- Platform-appropriate formatting
- Audit logging for regulatory requirements

**Disclaimer:** This tool helps with compliance but does not replace legal advice. Always consult with a legal professional for specific compliance needs.

## Support

For issues, feature requests, or questions:
- GitHub: https://github.com/vernox/affiliate-master
- Discord: https://discord.gg/clawd

---

**Generate revenue. Stay compliant. Automate everything.**

---

## 中文说明

# AffiliateMaster - 联属营销自动化

**Vernox 的首个创收技能。把内容变成现金。**

## 概述

AffiliateMaster 是面向 OpenClaw 代理的全面联属营销自动化工具。它处理从链接生成到收入跟踪的整个联属工作流，并内置 FTC 合规功能。

## 功能

### ✅ 链接管理

- 从多个网络（Amazon、ShareASale、CJ、Impact）生成联属链接
- 跟踪点击、转化和收入
- 自动链接缩短和品牌化
- 链接健康监控

### ✅ FTC 合规

- 为所有内容自动注入披露声明
- 可定制的披露模板
- 平台专用格式化（博客、社交、电子邮件）
- 合规审计日志

### ✅ 内容集成

- 自动检测联属链接机会
- 以上下文感知的位置插入链接
- 生成行动号召文本
- A/B 测试链接位置

### ✅ 多网络支持

- Amazon Associates
- ShareASale
- Commission Junction (CJ)
- Impact
- 通过 API 的自定义网络

### ✅ 分析与优化

- 实时收入仪表板
- 转化率跟踪
- 表现最佳产品识别
- 自动优化建议

## 安装

```bash
clawhub install affiliate-master
```

## 快速开始

### 1. 配置 API 密钥

```bash
# Edit config file
~/.openclaw/skills/affiliate-master/config.json
```

```json
{
  "networks": {
    "amazon": {
      "accessKey": "YOUR_ACCESS_KEY",
      "secretKey": "YOUR_SECRET_KEY",
      "associateId": "YOUR_ASSOCIATE_ID",
      "region": "us-east-1"
    },
    "shareasale": {
      "apiKey": "YOUR_API_KEY",
      "affiliateId": "YOUR_AFFILIATE_ID"
    }
  },
  "disclosure": {
    "text": "This post contains affiliate links. If you buy through these links, we may earn a commission at no extra cost to you.",
    "placement": "top",
    "platforms": {
      "blog": "above-fold",
      "twitter": "end",
      "email": "footer"
    }
  }
}
```

### 2. 生成你的第一个联属链接

```javascript
// Find a product
const products = await affiliateMaster.searchProduct('wireless headphones');

// Generate affiliate link
const link = await affiliateMaster.generateLink({
  network: 'amazon',
  product: products[0]
});

// Result:
// {
//   "originalUrl": "https://amazon.com/dp/B0XXXXX",
//   "affiliateUrl": "https://amzn.to/3xxxxx?tag=your-id-20",
//   "disclosure": "Affiliate link",
//   "trackingId": "aff_12345"
// }
```

### 3. 将链接插入内容

```javascript
const content = `Check out these amazing wireless headphones! They have great sound quality.`;

const enhanced = await affiliateMaster.enhanceContent(content, {
  autoInsert: true,
  disclosurePlacement: 'top'
});

// Result: Content with affiliate links and FTC disclosure inserted
```

## 工具函数

### `generateLink`

为产品生成联属链接。

**参数:**
- `network` (string): 网络名称（amazon、shareasale、cj、impact）
- `product` (object): 产品数据（id、url、name）
- `shorten` (boolean): 生成短链接（默认: true）

**返回:**
- `affiliateUrl`: 生成的联属链接
- `disclosure`: 必需的披露文本
- `trackingId`: 唯一跟踪标识符

### `searchProduct`

跨联属网络搜索产品。

**参数:**
- `query` (string): 搜索查询
- `network` (string): 要搜索的网络（默认: all）
- `category` (string): 产品类别筛选

**返回:**
- 匹配产品的数组，含定价和佣金率

### `enhanceContent`

自动将联属链接插入内容。

**参数:**
- `content` (string): 原始内容
- `options` (object):
  - `autoInsert` (boolean): 自动检测机会
  - `disclosurePlacement` (string): 放置披露的位置
  - `maxLinks` (number): 要插入的最大链接数

**返回:**
- 含联属链接和披露的增强内容

### `getAnalytics`

检索表现分析。

**参数:**
- `dateRange` (string): 7d、30d、90d、all
- `network` (string): 按网络筛选（可选）

**返回:**
- 点击、转化、收入、EPC、热门产品

### `validateCompliance`

检查内容的 FTC 合规性。

**参数:**
- `content` (string): 要验证的内容
- `platform` (string): 平台类型（blog、social、email）

**返回:**
- 合规状态、缺失的披露、建议

## 使用场景

### 博客变现

- 自动将联属链接插入产品评测
- 为所有帖子添加 FTC 披露
- 跟踪哪些产品产生最多收入

### 通讯变现

- 为精选产品推荐添加联属链接
- 跟踪点击和转化
- 随时间优化产品选择

### 社交媒体变现

- 为 Twitter/X 生成短联属链接
- 添加合规的披露
- 跟踪点击率

### 电子商务套利

- 跨网络比较联属费率
- 寻找最高佣金的优惠
- 自动化链接生成

## 定价

- **免费:** 每月最多 1,000 次链接生成
- **专业版:** $9/月 - 无限链接 + 高级分析
- **团队版:** $29/月 - 团队账户 + API 访问

## 路线图

- [ ] 与更多联属网络集成
- [ ] AI 驱动的产品推荐
- [ ] 基于表现数据的自动优化
- [ ] 目录的批量链接生成
- [ ] 品牌链接的自定义域名支持
- [ ] 实时佣金率提醒

## 合规

AffiliateMaster 在构建时考虑了 FTC 合规:
- 自动披露生成
- 平台适配的格式化
- 满足监管要求的审计日志

**免责声明:** 本工具有助于合规，但不能替代法律建议。具体合规需求请务必咨询法律专业人士。

## 支持

如有问题、功能请求或疑问:
- GitHub: https://github.com/vernox/affiliate-master
- Discord: https://discord.gg/clawd

---

**创造收入。保持合规。自动化一切。**
