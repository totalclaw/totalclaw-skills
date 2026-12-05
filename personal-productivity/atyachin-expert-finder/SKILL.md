---
name: expert-finder
description: 查找任何主题的领域专家、思想领袖和主题权威。在 Twitter 和 Reddit 中搜索在特定领域拥有深厚知识、频繁讨论和高于平均水平的专业知识的人员。专家发现、人才搜寻、研究人员识别和 KOL（关键意见领袖）映射。
description_en: "Find niche, thought leaders, and subject authorities on any topic. Search Twitter and Reddit for people with deep knowledge, frequent discussions, and above-average expertise in a specific field. Expert Discovery, talent sourcing, researcher identification and KOL (key opinion leader) mapping."
description_ar: "ابحث عن المتخصصين وقادة الفكر والسلطات الموضوعية في أي موضوع. ابحث في Twitter وReddit عن الأشخاص ذوي المعرفة العميقة والمناقشات المتكررة والخبرة فوق المتوسطة في مجال معين. خبير الاكتشاف وتحديد مصادر المواهب وتحديد الباحثين ورسم خرائط KOL (قائد الرأي الرئيسي)."
description_ms: "Cari pakar domain Pakar, pemimpin pemikiran dan pihak berkuasa topik bagi mana-mana topik. Cari di Twitter dan Reddit untuk individu yang mempunyai pengetahuan mendalam, perbincangan kerap dan kepakaran melebihi purata dalam bidang tertentu. Penemuan Pakar, pencarian bakat, pengenalpastian penyelidik dan pemetaan KOL (Key Opinion Leader)."
description_vi: "Tìm chuyên gia lĩnh vực Chuyên gia, người có tư tưởng dẫn đầu và chuyên gia chủ đề cho bất kỳ chủ đề nào. Tìm kiếm trên Twitter và Reddit những người có kiến thức sâu rộng, thảo luận thường xuyên và chuyên môn cao hơn mức trung bình trong một lĩnh vực cụ thể. Chuyên gia khám phá, tìm kiếm nhân tài, xác định nhà nghiên cứu và lập bản đồ KOL (người có ảnh hưởng chính)."
homepage: https://xpoz.ai
metadata:
  {
    "openclaw":
      {
        "requires":
          {
            "bins": ["mcporter"],
            "skills": ["xpoz-setup"],
            "tools": ["web_search", "web_fetch"],
            "network": ["mcp.xpoz.ai"],
            "credentials": "Xpoz account (free tier) — auth via xpoz-setup skill (OAuth 2.1)",
          },
        "install": [{"id": "node", "kind": "node", "package": "mcporter", "bins": ["mcporter"], "label": "Install mcporter (npm)"}],
      },
  }
tags:
  - expert-finder
  - domain-expert
  - thought-leader
  - talent-sourcing
  - researcher
  - KOL
  - twitter
  - reddit
  - social-media
  - knowledge
  - authority
  - subject-matter-expert
  - people-search
  - intelligence
  - mcp
  - xpoz
---

# Expert Finder

Find domain experts by analyzing social media activity. Expands topics into search terms, searches Twitter/Reddit, classifies by type, and ranks.

## Setup

Run `xpoz-setup` skill. Verify: `mcporter call xpoz.checkAccessKeyStatus`

## 4-Phase Process

### Phase 1: Query Expansion

Research domain with `web_search`/`web_fetch`. Generate tiered queries:

| Tier | Purpose | Example (RLHF) |
|------|---------|----------------|
| Tier 1: Core | Exact terms | `"RLHF"` |
| Tier 2: Technical | Deep jargon (strongest signal) | `"reward model overfitting"` |
| Tier 3: Adjacent | Related | `"preference optimization"` |
| Tier 4: Discussion | Opinion | `"RLHF vs"` |

### Phase 2: Search & Aggregate

```bash
mcporter call xpoz.getTwitterPostsByKeywords query='"RLHF"' startDate="<6mo>"
mcporter call xpoz.checkOperationStatus operationId="op_..." # Poll every 5s
```

Download CSVs via `dataDumpExportOperationId` (64K rows). Build author frequency: ≥3 posts, ≥2 tiers. Weight Tier 2 highest.

### Phase 3: Classify & Score

Fetch profiles for top 20-30:
```bash
mcporter call xpoz.getTwitterUser identifier="user" identifierType="username"
```

**Types:** 🔬 Deep Expert (uses Tier 2 naturally) | 💡 Thought Leader (trends, large audience) | 🛠️ Practitioner ("I built") | 📣 Evangelist (aggregates) | 🎓 Educator (explains)

**Score (0-100):** Domain depth 30%, consistency 20%, peer recognition 20%, breadth 15%, credentials 15%.

### Phase 4: Report

```markdown
## Expert Report: [Domain] — X,XXX posts analyzed

#### 🥇 @username — 🔬 Deep Expert (92/100)
**Followers:** 12.4K | **Why:** 23 posts on reward optimization, advanced terminology
**Key:** "[quote]" — ❤️ 342
```

## Tips

Narrow > broad | Tier 2 jargon = gold | Reddit comments reveal depth | 6mo window ideal

---

## 中文说明

# Expert Finder

通过分析社交媒体活动来查找领域专家。将主题扩展为搜索词，搜索 Twitter/Reddit，按类型分类并排名。

## 设置

运行 `xpoz-setup` 技能。验证：`mcporter call xpoz.checkAccessKeyStatus`

## 四阶段流程

### 第 1 阶段：查询扩展

使用 `web_search`/`web_fetch` 研究领域。生成分层查询：

| 层级 | 目的 | 示例（RLHF） |
|------|---------|----------------|
| 第 1 层：核心 | 精确术语 | `"RLHF"` |
| 第 2 层：技术 | 深度行话（信号最强） | `"reward model overfitting"` |
| 第 3 层：相邻 | 相关 | `"preference optimization"` |
| 第 4 层：讨论 | 观点 | `"RLHF vs"` |

### 第 2 阶段：搜索与聚合

```bash
mcporter call xpoz.getTwitterPostsByKeywords query='"RLHF"' startDate="<6mo>"
mcporter call xpoz.checkOperationStatus operationId="op_..." # Poll every 5s
```

通过 `dataDumpExportOperationId` 下载 CSV（64K 行）。构建作者频率：≥3 篇帖子，≥2 个层级。第 2 层权重最高。

### 第 3 阶段：分类与评分

为前 20-30 名抓取个人资料：
```bash
mcporter call xpoz.getTwitterUser identifier="user" identifierType="username"
```

**类型：** 🔬 深度专家（自然使用第 2 层术语）| 💡 思想领袖（趋势、受众庞大）| 🛠️ 实践者（"I built"）| 📣 布道者（聚合）| 🎓 教育者（讲解）

**评分（0-100）：** 领域深度 30%，一致性 20%，同行认可 20%，广度 15%，资历 15%。

### 第 4 阶段：报告

```markdown
## Expert Report: [Domain] — X,XXX posts analyzed

#### 🥇 @username — 🔬 Deep Expert (92/100)
**Followers:** 12.4K | **Why:** 23 posts on reward optimization, advanced terminology
**Key:** "[quote]" — ❤️ 342
```

## 提示

窄 > 宽 | 第 2 层行话 = 黄金 | Reddit 评论揭示深度 | 6 个月窗口最理想
