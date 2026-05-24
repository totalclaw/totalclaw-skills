---
name: engineering-as-marketing
description: |
  构建免费工具来推动自然搜索流量并将访问者转化为客户——“工程即营销”增长战略。当用户想要以零广告预算开发产品，询问“免费工具 SEO 策略”、“构建流量工具”、“营销工程”、“利用免费工具进行有机增长”、“程序化免费工具”、“低竞争关键字工具”，或者想要规划、构建和优化在 Google 上排名并将用户引导到付费产品的免费实用程序页面时使用。不适用于：一般 SEO 审核（请参阅 seo 审核）、内容写作（请参阅文案写作）或付费广告策略。

---

# Engineering as Marketing

Grow a product by building free tools that rank for low-competition keywords and convert visitors into paying customers. Zero ad spend required.

## Strategy Overview

1. Find low-competition keywords (KD < 15, volume > 500) with tool-intent modifiers (generator, checker, converter, validator, calculator)
2. Build simple, single-purpose free tools targeting each keyword
3. Host on your product domain (`/tools/[slug]`) to inherit domain authority
4. Add contextual CTAs linking each tool to your main product
5. Scale: use the first tool as a template, create new tools in minutes with AI

**Proven benchmark:** 50+ tools → 50K monthly visitors → $13K MRR, $0 marketing budget.

## Workflow

### Phase 1: Keyword Discovery

Find opportunities with high volume and low competition:

```
Seed terms: words related to your product domain
Modifiers: generator, checker, converter, validator, calculator, tester, maker, builder, finder
Formula: [seed] + [modifier] → check KD + volume → prioritize by volume/KD ratio
```

Filter: **KD ≤ 15**, **volume ≥ 500**, **relevant to your audience**.

For detailed keyword research process, tool comparison, and API automation options → read [references/strategy-playbook.md](references/strategy-playbook.md) sections 2 and 6.

### Phase 2: Tool Design & Build

Four proven patterns:

| Pattern | Example | Effort | Volume |
|---------|---------|--------|--------|
| Converter/Generator | PDF→Markdown, color palette | Low | High |
| Checker/Validator | SSL checker, sitemap validator | Medium | High |
| Calculator/Estimator | ROI calculator, pricing estimator | Low | Medium |
| AI-Powered Generator | Meta description writer, FAQ generator | Medium | High |

**Build process:**
1. Create first tool manually (this is your template)
2. For each new keyword: give AI the template + target keyword → generates tool in < 5 min
3. Deploy at `/tools/[keyword-slug]` on product domain

For tool page anatomy, SEO checklist, and tech stack recommendations → read [references/strategy-playbook.md](references/strategy-playbook.md) sections 3 and 5.

### Phase 3: Convert & Measure

Each tool page needs a **contextual CTA** connecting to your product:

- Converter → "Need to convert at scale? Try [Product]"
- Checker → "Found issues? [Product] monitors automatically"
- Generator → "[Product] does this + 10x more"

**Target funnel:** Tool visitors → 3-5% click CTA → 25-40% trial-to-paid conversion.

For full conversion funnel architecture and KPI tracking → read [references/strategy-playbook.md](references/strategy-playbook.md) sections 4 and 7.

## Quick Start Checklist

- [ ] List 5-10 seed terms from your product domain
- [ ] Generate keyword candidates: seed × modifiers
- [ ] Filter: KD ≤ 15, volume ≥ 500, audience-relevant
- [ ] Prioritize top 5 by volume/KD ratio
- [ ] Build first tool (this is your template)
- [ ] Deploy on product domain at `/tools/[slug]`
- [ ] Add contextual CTA, FAQ section, schema markup
- [ ] Submit to Google Search Console
- [ ] Replicate: create 4 more tools from template
- [ ] Track: rankings, traffic, CTR, conversions monthly
