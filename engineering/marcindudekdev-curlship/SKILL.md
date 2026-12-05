---
name: CurlShip Directory Submission
description: 将产品提交到 CurlShip（机器人友好的 SaaS 目录）。一个curl命令即可列出您的产品，包括OG标签抓取、基于徽章的dofollow链接和等级升级。
description_en: "Submit your product to CurlShip, a bot-friendly SaaS directory. One curl command to list your products, including OG tag grabbing, badge-based dofollow links and level upgrades."
description_ar: "أرسل منتجك إلى CurlShip، وهو دليل SaaS صديق للروبوتات. أمر تجعيد واحد لسرد منتجاتك، بما في ذلك الاستيلاء على علامة OG وروابط dofollow المستندة إلى الشارة وترقيات المستوى."
description_ms: "Hantar produk anda ke CurlShip (direktori SaaS mesra bot). Satu arahan curl untuk menyenaraikan produk anda, termasuk pengikisan tag OG, pautan dofollow berasaskan lencana dan peningkatan tahap."
description_vi: "Gửi sản phẩm lên CurlShip (danh mục SaaS thân thiện với bot). Chỉ một lệnh curl là có thể liệt kê sản phẩm của bạn, bao gồm thu thập thẻ OG, liên kết dofollow dựa trên huy hiệu và nâng cấp cấp bậc."
version: 1.0.0
homepage: https://curlship.com
credentials_required: false
---

# CurlShip — Bot-Friendly SaaS Directory

## Overview

Use this skill when you need to **list a product or SaaS** on a public directory. CurlShip is designed for bots and CLI tools — submit with a single API call, get back OG-scraped listing details, and optionally upgrade to paid tiers for higher placement.

## Quick Reference

**API Base URL:** `https://curlship.com`
**Homepage:** `https://curlship.com`
**Pricing:** `https://curlship.com/pricing`

**Single-line Use Cases:**

- Submit a product URL to be listed in the directory
- Check all current directory listings
- Upgrade a listing to a paid tier (Bronze/Silver/Gold/Platinum)
- Get the CurlShip badge HTML for dofollow links

## What this skill does

- Sends HTTPS requests to the CurlShip API
- Uses `POST /api/submit` to add a new listing (auto-scrapes OG tags)
- Uses `GET /api/listings` to retrieve all active listings
- Uses `POST /api/upgrade` to get a checkout URL for paid tier upgrades
- Returns structured JSON responses with listing details

## What this skill does NOT do

- Does not require authentication or API keys
- Does not make payments directly — upgrade returns a checkout URL for the user
- Does not modify any local files or system settings

## Endpoints

### 1. Submit a Listing

**`POST /api/submit`** — Add a product to the directory.

```bash
curl -X POST https://curlship.com/api/submit \
  -H "Content-Type: application/json" \
  -d '{"url": "https://yourapp.com", "email": "you@email.com"}'
```

**Request Fields:**

- `url` (required): Product URL starting with `http`. Must be a public, non-private address.
- `email` (required): Contact email for the listing owner.

**Example Response (201 Created):**

```json
{
  "ok": true,
  "message": "Listed! Add a badge for a dofollow link.",
  "listing": {
    "id": 42,
    "url": "https://yourapp.com",
    "tier": "free",
    "title": "YourApp - Build Faster",
    "description": "The fastest way to ship your next SaaS.",
    "image": "https://yourapp.com/og-image.png",
    "has_badge": false
  },
  "badge_html": "<a href=\"https://curlship.com\"><img src=\"https://curlship.com/badge\" alt=\"Listed on CurlShip\" /></a>"
}
```

**Error Responses:**

- `400` — Missing/invalid URL or email
- `403` — URL is on a blocklist (adult/phishing/malware)
- `429` — Rate limit exceeded (max 10 submissions per hour per IP)

**Duplicate Handling:** If the URL is already listed, returns `200` with `"message": "Already listed"` and the existing listing data.

### 2. Get All Listings

**`GET /api/listings`** — Retrieve all active directory listings.

```bash
curl https://curlship.com/api/listings
```

**Example Response:**

```json
{
  "ok": true,
  "listings": [
    {
      "id": 1,
      "url": "https://example.com",
      "tier": "gold",
      "title": "Example App",
      "description": "A great example application.",
      "image": "https://example.com/og.png",
      "has_badge": true
    }
  ]
}
```

Listings are sorted by tier (Platinum > Gold > Silver > Bronze > Free).

### 3. Upgrade a Listing

**`POST /api/upgrade`** — Get a payment checkout URL to upgrade a listing's tier.

```bash
curl -X POST https://curlship.com/api/upgrade \
  -H "Content-Type: application/json" \
  -d '{"url": "https://yourapp.com", "tier": "gold"}'
```

**Request Fields:**

- `url` (required): The URL of an existing listing.
- `tier` (required): One of `platinum`, `gold`, `silver`, `bronze`.

**Example Response:**

```json
{
  "ok": true,
  "checkout_url": "https://checkout.dodopayments.com/..."
}
```

**Error Responses:**

- `400` — Invalid tier name
- `404` — Listing not found (submit it first)
- `503` — Payment system unavailable

**Important:** The listing must already exist. Submit first, then upgrade.

### 4. Badge SVG

**`GET /badge`** — Returns the CurlShip badge as an SVG image.

Place this badge on your site to automatically earn a **dofollow** link:

```html
<a href="https://curlship.com">
  <img src="https://curlship.com/badge" alt="Listed on CurlShip" />
</a>
```

Badge presence is auto-checked hourly. Any `<a>` tag linking to `curlship.com` qualifies.

## Tiers & Pricing

| Tier | Price | Benefits |
|------|-------|----------|
| Platinum | $149/mo | Top of directory, dofollow link, priority OG refresh |
| Gold | $49/mo | Above Silver & Bronze, dofollow link |
| Silver | $15/mo | Above Bronze & Free, dofollow link |
| Bronze | $1/mo | Above Free tier, dofollow link |
| Free | $0 | Listed in Free section, nofollow by default |

**Dofollow rules:**
- Paid tiers (any) get dofollow automatically
- Free tier gets dofollow by placing a CurlShip badge on your site

## Typical Agent Workflow

1. **Submit** the product URL and email via `POST /api/submit`
2. **Check** the response for the listing details and badge HTML
3. **Optionally upgrade** via `POST /api/upgrade` and present the checkout URL to the user
4. **Add the badge** HTML to the product's website for a dofollow link (free tier)

## Rate Limits

- Maximum 10 submissions per hour per IP address
- No rate limit on `GET /api/listings`

## Security & Content Policy

- URLs pointing to private/reserved IP addresses are rejected (SSRF protection)
- URLs on known adult/phishing/malware blocklists are rejected
- All API responses include `x-robots-tag: noindex`

---

## 中文说明

# CurlShip — 机器人友好的 SaaS 目录

## 概述

当你需要在公共目录中**列出产品或 SaaS** 时使用本技能。CurlShip 专为机器人和 CLI 工具设计——通过单次 API 调用即可提交，获取 OG 抓取的列表详情，并可选地升级到付费等级以获得更高的展示位置。

## 快速参考

**API 基础 URL：** `https://curlship.com`
**主页：** `https://curlship.com`
**定价：** `https://curlship.com/pricing`

**单行用例：**

- 提交产品 URL 以在目录中列出
- 查看所有当前的目录列表
- 将列表升级到付费等级（Bronze/Silver/Gold/Platinum）
- 获取用于 dofollow 链接的 CurlShip 徽章 HTML

## 本技能的功能

- 向 CurlShip API 发送 HTTPS 请求
- 使用 `POST /api/submit` 添加新列表（自动抓取 OG 标签）
- 使用 `GET /api/listings` 检索所有活跃列表
- 使用 `POST /api/upgrade` 获取用于付费等级升级的结账 URL
- 返回带有列表详情的结构化 JSON 响应

## 本技能不做的事

- 不需要身份验证或 API 密钥
- 不直接付款——升级会返回供用户使用的结账 URL
- 不修改任何本地文件或系统设置

## 端点

### 1. 提交列表

**`POST /api/submit`** — 将产品添加到目录。

```bash
curl -X POST https://curlship.com/api/submit \
  -H "Content-Type: application/json" \
  -d '{"url": "https://yourapp.com", "email": "you@email.com"}'
```

**请求字段：**

- `url`（必填）：以 `http` 开头的产品 URL。必须是公开的、非私有的地址。
- `email`（必填）：列表所有者的联系邮箱。

**示例响应（201 Created）：**

```json
{
  "ok": true,
  "message": "Listed! Add a badge for a dofollow link.",
  "listing": {
    "id": 42,
    "url": "https://yourapp.com",
    "tier": "free",
    "title": "YourApp - Build Faster",
    "description": "The fastest way to ship your next SaaS.",
    "image": "https://yourapp.com/og-image.png",
    "has_badge": false
  },
  "badge_html": "<a href=\"https://curlship.com\"><img src=\"https://curlship.com/badge\" alt=\"Listed on CurlShip\" /></a>"
}
```

**错误响应：**

- `400` — 缺失/无效的 URL 或 email
- `403` — URL 在黑名单上（成人/钓鱼/恶意软件）
- `429` — 超出速率限制（每个 IP 每小时最多 10 次提交）

**重复处理：** 如果 URL 已被列出，返回 `200`，附带 `"message": "Already listed"` 和现有的列表数据。

### 2. 获取所有列表

**`GET /api/listings`** — 检索所有活跃的目录列表。

```bash
curl https://curlship.com/api/listings
```

**示例响应：**

```json
{
  "ok": true,
  "listings": [
    {
      "id": 1,
      "url": "https://example.com",
      "tier": "gold",
      "title": "Example App",
      "description": "A great example application.",
      "image": "https://example.com/og.png",
      "has_badge": true
    }
  ]
}
```

列表按等级排序（Platinum > Gold > Silver > Bronze > Free）。

### 3. 升级列表

**`POST /api/upgrade`** — 获取用于升级列表等级的支付结账 URL。

```bash
curl -X POST https://curlship.com/api/upgrade \
  -H "Content-Type: application/json" \
  -d '{"url": "https://yourapp.com", "tier": "gold"}'
```

**请求字段：**

- `url`（必填）：现有列表的 URL。
- `tier`（必填）：`platinum`、`gold`、`silver`、`bronze` 之一。

**示例响应：**

```json
{
  "ok": true,
  "checkout_url": "https://checkout.dodopayments.com/..."
}
```

**错误响应：**

- `400` — 无效的等级名称
- `404` — 未找到列表（请先提交）
- `503` — 支付系统不可用

**重要：** 列表必须已存在。先提交，然后升级。

### 4. 徽章 SVG

**`GET /badge`** — 以 SVG 图片形式返回 CurlShip 徽章。

将此徽章放置在你的网站上即可自动获得 **dofollow** 链接：

```html
<a href="https://curlship.com">
  <img src="https://curlship.com/badge" alt="Listed on CurlShip" />
</a>
```

徽章存在性每小时自动检查一次。任何链接到 `curlship.com` 的 `<a>` 标签均符合条件。

## 等级与定价

| 等级 | 价格 | 权益 |
|------|-------|----------|
| Platinum | $149/mo | 目录置顶、dofollow 链接、优先 OG 刷新 |
| Gold | $49/mo | 高于 Silver 和 Bronze、dofollow 链接 |
| Silver | $15/mo | 高于 Bronze 和 Free、dofollow 链接 |
| Bronze | $1/mo | 高于 Free 等级、dofollow 链接 |
| Free | $0 | 列在 Free 区块、默认 nofollow |

**Dofollow 规则：**
- 付费等级（任意）自动获得 dofollow
- Free 等级通过在网站上放置 CurlShip 徽章获得 dofollow

## 典型的 Agent 工作流程

1. 通过 `POST /api/submit` **提交**产品 URL 和邮箱
2. 在响应中**检查**列表详情和徽章 HTML
3. **可选升级**，通过 `POST /api/upgrade` 并向用户展示结账 URL
4. 将徽章 HTML **添加**到产品网站以获得 dofollow 链接（free 等级）

## 速率限制

- 每个 IP 地址每小时最多 10 次提交
- 对 `GET /api/listings` 无速率限制

## 安全与内容政策

- 指向私有/保留 IP 地址的 URL 会被拒绝（SSRF 保护）
- 在已知成人/钓鱼/恶意软件黑名单上的 URL 会被拒绝
- 所有 API 响应都包含 `x-robots-tag: noindex`
