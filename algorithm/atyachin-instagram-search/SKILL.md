---
name: instagram-search
description: Instagram 搜索 — 搜索超过 4 亿个 Instagram 帖子、视频和个人资料。查找影响者、跟踪主题标签、分析参与度并导出数据。无需 Instagram API 或 Meta 开发者帐户 - 通过 Xpoz MCP 工作。
description_en: "Instagram Search — Search over 400 million Instagram posts, videos, and profiles. Find influencers, track hashtags, analyze engagement and export data. No Instagram API or Meta developer account required - works via Xpoz MCP."
description_ar: "بحث Instagram - ابحث في أكثر من 400 مليون منشور ومقاطع فيديو وملفات شخصية على Instagram. ابحث عن الأشخاص المؤثرين، وتتبع علامات التصنيف، وقم بتحليل التفاعل وتصدير البيانات. لا يلزم وجود حساب Instagram API أو Meta Developer - يعمل عبر Xpoz MCP."
description_ms: "Carian Instagram — cari lebih 400 juta siaran, video dan profil Instagram. Temui pempengaruh, ikuti hashtag, analisis penglibatan dan eksport data. Tidak perlu akaun Instagram API atau pembangun Meta - berfungsi melalui Xpoz MCP."
description_vi: "Tìm kiếm Instagram — tìm hơn 400 triệu bài đăng, video và hồ sơ Instagram. Tìm người có ảnh hưởng, theo dõi hashtag, phân tích mức độ tương tác và xuất dữ liệu. Không cần tài khoản Instagram API hoặc nhà phát triển Meta - hoạt động qua Xpoz MCP"
homepage: https://xpoz.ai
metadata:
  {
    "openclaw":
      {
        "requires": { "bins": ["mcporter"], "skills": ["xpoz-setup"], "network": ["mcp.xpoz.ai"], "credentials": "Xpoz account (free tier) — auth via xpoz-setup skill (OAuth 2.1)" },
        "install": [{"id": "node", "kind": "node", "package": "mcporter", "bins": ["mcporter"], "label": "Install mcporter (npm)"}],
      },
  }
tags:
  - instagram
  - instagram-search
  - instagram-api
  - reels
  - influencer
  - hashtag
  - social-media
  - mcp
  - xpoz
  - research
  - discovery
---

# Instagram Search

**Search 400M+ Instagram posts and reels — captions AND video subtitles.**

Find influencers, track hashtags, discover content trends, and export results. No Meta developer account, no Instagram Graph API setup, no app review process.

---

## ⚡ Setup

👉 **Follow [`xpoz-setup`](https://clawhub.ai/skills/xpoz-setup)** — handles auth automatically.

---

## Setup

Run `xpoz-setup` skill. Verify: `mcporter call xpoz.checkAccessKeyStatus`

## What You Can Search

| Tool | What It Does |
|------|-------------|
| `getInstagramPostsByKeywords` | Search posts & reels by keywords |
| `getInstagramUsersByKeywords` | Find users posting about a topic |
| `getInstagramUser` | Look up a specific profile |
| `searchInstagramUsers` | Find accounts by display name |
| `getInstagramPostsByAuthor` | Get a user's post history |

---

## Quick Examples

### Search Posts & Reels

```bash
mcporter call xpoz.getInstagramPostsByKeywords \
  query="sustainable fashion" \
  startDate=2026-01-01 \
  limit=100

# Poll for results:
mcporter call xpoz.checkOperationStatus operationId=op_abc123
```

Xpoz indexes both **captions** and **video subtitles** — so you can find reels by what people *say*, not just what they type.

### Find Influencers by Topic

```bash
mcporter call xpoz.getInstagramUsersByKeywords \
  query="fitness transformation OR workout routine" \
  limit=200
```

### Look Up a Profile

```bash
mcporter call xpoz.getInstagramUser \
  identifier=natgeo \
  identifierType=username
```

### Search by Display Name

```bash
mcporter call xpoz.searchInstagramUsers query="National Geographic" limit=20
```

---

## Boolean Queries

```bash
mcporter call xpoz.getInstagramPostsByKeywords \
  query="(vegan OR plant-based) AND recipe NOT sponsored"
```

---

## CSV Export

Every search generates a full export. Poll the `dataDumpExportOperationId` for a CSV download URL (up to 64K rows).

---

## Why Not Use the Instagram API Directly?

| | Instagram Graph API | Xpoz Instagram Search |
|--|-------------------|----------------------|
| **Setup** | Meta developer account + app review | One-click Xpoz auth |
| **Keyword search** | ❌ Not available | ✅ Full-text + subtitles |
| **Find influencers** | Only if you know their username | Search by topic/content |
| **Reels content** | Metadata only | Captions + spoken words |
| **Export** | Manual pagination | One-click CSV |
| **Cost** | Free but painful setup | Free tier available |

The Instagram Graph API doesn't support keyword search at all. Xpoz fills that gap.

---

## Related Skills

- **[xpoz-social-search](https://clawhub.ai/skills/xpoz-social-search)** — Cross-platform (Twitter + Instagram + Reddit)
- **[expert-finder](https://clawhub.ai/skills/expert-finder)** — Find domain experts
- **[social-lead-gen](https://clawhub.ai/skills/social-lead-gen)** — Find potential customers

---

**Website:** [xpoz.ai](https://xpoz.ai) • **Free tier available** • No Meta developer account needed

Built for ClawHub • 2026

---

## 中文说明

# Instagram 搜索

**搜索超过 4 亿条 Instagram 帖子和视频 — 包括文案以及视频字幕。**

查找影响者、跟踪主题标签、发现内容趋势并导出结果。无需 Meta 开发者帐户，无需配置 Instagram Graph API，也无需经历应用审核流程。

---

## ⚡ 配置

👉 **请参照 [`xpoz-setup`](https://clawhub.ai/skills/xpoz-setup)** — 自动处理身份验证。

---

## 配置

运行 `xpoz-setup` 技能。验证：`mcporter call xpoz.checkAccessKeyStatus`

## 你可以搜索什么

| 工具 | 功能 |
|------|-------------|
| `getInstagramPostsByKeywords` | 按关键词搜索帖子和视频 |
| `getInstagramUsersByKeywords` | 查找发布某主题内容的用户 |
| `getInstagramUser` | 查询特定个人资料 |
| `searchInstagramUsers` | 按显示名称查找账户 |
| `getInstagramPostsByAuthor` | 获取某用户的发帖历史 |

---

## 快速示例

### 搜索帖子和视频

```bash
mcporter call xpoz.getInstagramPostsByKeywords \
  query="sustainable fashion" \
  startDate=2026-01-01 \
  limit=100

# Poll for results:
mcporter call xpoz.checkOperationStatus operationId=op_abc123
```

Xpoz 同时索引**文案**和**视频字幕** — 因此你可以根据人们*所说*的内容来查找视频，而不仅仅是他们输入的文字。

### 按主题查找影响者

```bash
mcporter call xpoz.getInstagramUsersByKeywords \
  query="fitness transformation OR workout routine" \
  limit=200
```

### 查询个人资料

```bash
mcporter call xpoz.getInstagramUser \
  identifier=natgeo \
  identifierType=username
```

### 按显示名称搜索

```bash
mcporter call xpoz.searchInstagramUsers query="National Geographic" limit=20
```

---

## 布尔查询

```bash
mcporter call xpoz.getInstagramPostsByKeywords \
  query="(vegan OR plant-based) AND recipe NOT sponsored"
```

---

## CSV 导出

每次搜索都会生成完整导出。轮询 `dataDumpExportOperationId` 即可获取 CSV 下载链接（最多 64K 行）。

---

## 为什么不直接使用 Instagram API？

| | Instagram Graph API | Xpoz Instagram 搜索 |
|--|-------------------|----------------------|
| **配置** | Meta 开发者帐户 + 应用审核 | 一键 Xpoz 授权 |
| **关键词搜索** | ❌ 不可用 | ✅ 全文 + 字幕 |
| **查找影响者** | 仅当已知其用户名时 | 按主题/内容搜索 |
| **视频内容** | 仅元数据 | 文案 + 语音内容 |
| **导出** | 手动分页 | 一键 CSV |
| **费用** | 免费但配置繁琐 | 提供免费套餐 |

Instagram Graph API 根本不支持关键词搜索。Xpoz 填补了这一空白。

---

## 相关技能

- **[xpoz-social-search](https://clawhub.ai/skills/xpoz-social-search)** — 跨平台（Twitter + Instagram + Reddit）
- **[expert-finder](https://clawhub.ai/skills/expert-finder)** — 查找领域专家
- **[social-lead-gen](https://clawhub.ai/skills/social-lead-gen)** — 查找潜在客户

---

**网站：** [xpoz.ai](https://xpoz.ai) • **提供免费套餐** • 无需 Meta 开发者帐户

为 ClawHub 构建 • 2026
