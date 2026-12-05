---
name: lead-generation
description: |
  潜在客户开发——在 Twitter、Instagram 和 Reddit 的实时对话中寻找有意向的买家。自动研究您的产品，生成有针对性的搜索查询，并发现积极寻找您提供的解决方案的人们。社交销售和勘探由 Xpoz MCP 的 1.5B+ 索引帖子提供支持。
description_en: "Lead generation — find intent-rich buyers in live conversations on Twitter, Instagram, and Reddit. Automatically researches your product, generates targeted search queries, and discovers people actively seeking the solutions you offer. Social selling and prospecting powered by Xpoz MCP's 1.5B+ indexed posts."
description_ar: "توليد العملاء المحتملين — العثور على مشترين مهتمين في المحادثات الحية على Twitter وInstagram وReddit. يبحث تلقائياً في منتجك، ويولّد استعلامات بحث مستهدفة، ويكتشف من يبحثون بنشاط عن الحل الذي تقدّمه. البيع الاجتماعي والتنقيب مدعومان بـ Xpoz MCP مع أكثر من 1.5 مليار منشور مفهرس."
description_ms: "Pembangunan prospek — cari pembeli berminat dalam Sembang masa nyata di Twitter, Instagram dan Reddit. Kaji produk anda secara automatik, jana pertanyaan carian bersasar, dan temui orang yang giat mencari penyelesaian Penyelesaian yang anda tawarkan. Jualan sosial dan prospek dikuasakan oleh 1.5B+ catatan terindeks Xpoz MCP."
description_vi: "Phát triển khách hàng tiềm năng — tìm người mua có ý định trong Trò chuyện thời gian thực trên Twitter, Instagram và Reddit. Tự động nghiên cứu sản phẩm của bạn, tạo truy vấn tìm kiếm có mục tiêu và khám phá những người đang tích cực tìm kiếm giải pháp Giải pháp mà bạn cung cấp. Bán hàng qua mạng xã hội và khai thác khách hàng được hỗ trợ bởi chỉ mục hơn 1,5 tỷ bài đăng của Xpoz MCP."
homepage: https://xpoz.ai
metadata:
  {
    "openclaw":
      {
        "requires": {
          "bins": ["mcporter"],
          "skills": ["xpoz-setup"],
          "network": ["mcp.xpoz.ai"],
          "credentials": "Xpoz account (free tier) — auth via xpoz-setup skill (OAuth 2.1)"
        },
        "install": [{"id": "node", "kind": "node", "package": "mcporter", "bins": ["mcporter"], "label": "Install mcporter (npm)"}],
      },
  }
tags:
  - lead-generation
  - sales
  - prospecting
  - social-media
  - twitter
  - instagram
  - reddit
  - find-leads
  - social-selling
  - buyer-intent
  - outreach
  - growth
  - marketing
  - customer-discovery
  - leads
  - mcp
  - xpoz
  - intent
  - discovery
---

# Lead Generation

**Find high-intent buyers from live social conversations.**

Discovers leads expressing problems your product solves, complaining about competitors, or actively seeking solutions across Twitter, Instagram, and Reddit.

## Setup

Run `xpoz-setup` skill. Verify: `mcporter call xpoz.checkAccessKeyStatus`

## 3-Phase Process

### Phase 1: Product Research (One-Time)

Ask for product reference (website/GitHub/description). Use `web_fetch`/`web_search` to research. Build profile: product info, target audience, pain points, competitors, keywords. **Validate with user.**

Generate 12-18 queries across:
1. Pain point queries — people expressing problems
2. Competitor frustration — complaints about alternatives
3. Tool/solution seeking — "recommend..."
4. Industry discussion — target audience

Save to `data/lead-generation/product-profile.json` and `search-queries.json`.

### Phase 2: Lead Discovery (Repeatable)

```bash
mcporter call xpoz.getTwitterPostsByKeywords query="GENERATED_QUERY" startDate="DATE"
mcporter call xpoz.checkOperationStatus operationId="op_..." # Poll every 5s
mcporter call xpoz.getTwitterUsersByKeywords query="..." # Find people
```

Repeat for Instagram/Reddit.

### Phase 3: Scoring & Output

**Score (1-10):**
- Explicitly asking for solution: +3
- Complaining about competitor: +2
- Project blocked by pain: +2
- Active in target community: +1
- High engagement (>10 likes/5 comments): +1
- Recent (<48h): +1
- Profile matches ICP: +1
- Selling competing solution: -3

**Tiers:** 8-10 Hot, 6-7 Warm, 5 Watchlist

Deduplicate via `data/lead-generation/sent-leads.json` (key: `{platform}:{author}:{post_id}`).

**Output:** Username, quote, URL, score, why fit, outreach draft, engagement, timestamp.

**Outreach:**
> "I had the same problem! Ended up using [Product] — it does [capability]. [URL]  
> (Disclosure: I work with [Product])"

## Tips

- Save profile once, reuse daily
- Quality > quantity
- Always disclose affiliations
- Draft only; user reviews/sends
