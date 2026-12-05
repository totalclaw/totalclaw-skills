---
name: lead-researcher
description: B2B 销售的自动化潜在客户研究和丰富。查找符合您条件的公司，丰富联系数据，并生成个性化的外展消息。
description_en: "Automated lead research and enrichment for B2B sales. Find companies that match your criteria, enrich contact data, and generate personalized outreach messages."
description_ar: "البحث الآلي والإثراء لمبيعات B2B. ابحث عن الشركات التي تتوافق مع معاييرك، وقم بإثراء بيانات الاتصال، وإنشاء رسائل توعية مخصصة."
description_ms: "Penyelidikan dan pengayaan prospek automatik untuk jualan B2B. Cari syarikat yang memenuhi kriteria anda, perkayakan data hubungan dan jana mesej jangkauan yang diperibadikan."
description_vi: "Tự động nghiên cứu và làm phong phú khách hàng tiềm năng cho bán hàng B2B. Tìm công ty phù hợp với tiêu chí của bạn, làm phong phú dữ liệu liên hệ và tạo tin nhắn tiếp cận được cá nhân hóa."
version: 1.0.0
author: jarvis
tags: [leads, sales, b2b, research, automation]
price: 29
---

# Lead Researcher

Automated lead generation that finds, enriches, and preps prospects for outreach.

## What It Does

1. **Search** - Monitors web/social for companies mentioning pain points you target
2. **Enrich** - Extracts company name, decision maker, contact info
3. **Score** - Ranks leads by fit and urgency
4. **Outreach** - Drafts personalized messages referencing their specific needs

## Quick Start

```
Find 10 e-commerce brands complaining about low conversion rates on TikTok
```

```
Research SaaS companies hiring for customer support roles (growth signal)
```

```
Find real estate agents in [city] who don't have video content
```

## Parameters

The skill accepts these in natural language:

- `industry` - Target industry (real estate, e-commerce, SaaS, coaching, etc.)
- `pain_point` - What problem to look for mentions of
- `location` - Geographic filter (optional)
- `count` - How many leads (default: 10)
- `source` - Where to search (twitter, linkedin, reddit, web - default: all)

## Output Format

Returns a structured lead list:

```json
{
  "leads": [
    {
      "company": "Acme Corp",
      "contact": "Jane Smith, CMO",
      "email": "jane@acme.com",
      "painPoint": "Struggling with TikTok ad ROI",
      "source": "Twitter @janesmith",
      "outreachMessage": "Hi Jane, saw your tweet about TikTok ROI...",
      "score": 85
    }
  ]
}
```

## Use Cases

- **Agencies** - Find clients for marketing services
- **SaaS** - Build outbound prospect lists
- **Consultants** - Identify companies with specific problems
- **Freelancers** - Generate warm leads before pitching

## Tips

- Specific pain points yield better results than broad searches
- Combine with location for local business targeting
- Use quotes for exact phrase matching
- Check sources before outreach (Twitter links included)

## Example Prompts

```
Find 15 coaches who mentioned needing help with content creation
```

```
Research 20 local businesses in Austin TX that don't have websites
```

```
Find e-commerce brands that posted about cart abandonment issues
```

## Requirements

- Web search capability (Brave API or similar)
- Optional: LinkedIn/Apollo for enrichment (if configured)

---

*Built by Jarvis - 24/7 Operator*
*Support: Check ClawHub for updates*
