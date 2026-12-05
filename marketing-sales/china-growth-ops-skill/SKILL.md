---
name: china-growth-ops
description: |
  掌握抖音、小红书、快手、微信和主要电子商务市场的合规中国多平台增长运营。用于产品选择、产品定位、内容策略、列表文案、社交标题、聊天回复流程、潜在客户捕获渠道、浏览器就绪的现场准备、发布清单和每日增长审查。请勿用于垃圾邮件、虚假参与、大量未经请求的消息传递或规避平台规则。
description_en: "Master compliant multi-platform growth operations in China across Douyin, Xiaohongshu, Kuaishou, WeChat, and major e-commerce marketplaces. Use for product selection, product positioning, content strategy, listing copy, social headlines, chat reply flows, lead capture channels, browser-ready live preparation, launch checklists, and daily growth reviews. Do not use for spam, fake engagement, mass unsolicited messaging, or circumventing platform rules."
description_ar: "أتقن عمليات النمو المتوافقة متعددة المنصات في الصين على Douyin وXiaohongshu وKuaishou وWeChat وأسواق التجارة الإلكترونية الرئيسية. يُستخدم لاختيار المنتجات، وتحديد موقع المنتج، واستراتيجية المحتوى، ونصوص القوائم، والعناوين الاجتماعية، وتدفقات ردود الدردشة، وقنوات التقاط العملاء المحتملين، والتحضير الميداني الجاهز للمتصفح، وقوائم النشر، والمراجعة اليومية للنمو. لا يُستخدم للبريد العشوائي، أو التفاعل المزيف، أو الرسائل الجماعية غير المطلوبة، أو التحايل على قواعد المنصات."
description_ms: "Kuasai operasi pertumbuhan berbilang platform China yang patuh di Douyin, Xiaohongshu, Kuaishou, WeChat dan pasaran e-dagang utama. Gunakan untuk pemilihan produk, kedudukan produk, strategi kandungan, teks penyenaraian, tajuk sosial, aliran balasan sembang, saluran tangkapan prospek, persediaan di tempat sedia pelayar, senarai semak pelancaran dan semakan pertumbuhan harian. Jangan gunakan untuk spam, penglibatan palsu, pemesejan pukal tanpa diminta atau mengelak peraturan platform."
description_vi: "Nắm vững vận hành tăng trưởng đa nền tảng Trung Quốc tuân thủ trên Douyin, Xiaohongshu, Kuaishou, WeChat và các sàn thương mại điện tử chính. Dùng cho chọn sản phẩm, định vị sản phẩm, chiến lược nội dung, nội dung niêm yết, tiêu đề mạng xã hội, quy trình trả lời chat, kênh thu thập khách hàng tiềm năng, chuẩn bị tại chỗ sẵn sàng trên trình duyệt, danh sách kiểm tra phát hành và rà soát tăng trưởng hàng ngày. Không dùng để spam, tương tác giả, gửi tin nhắn hàng loạt không được yêu cầu hoặc lách quy tắc nền tảng."

---

# China Multi-Platform Growth

Use this skill for Chinese-market growth operations across short-video, social, chat, and ecommerce workflows.

For repository onboarding and environment checks:
- Use [docs/install.md](docs/install.md) for quick install and execution guidance
- Use [scripts/doctor.sh](scripts/doctor.sh) for a lightweight local readiness check

This skill is for:
- Product selection and demand validation
- Offer positioning and pricing angles
- Drafting scripts, captions, titles, listing copy, and chat replies
- Coordinating semi-automated posting workflows in a browser
- Building lead capture funnels that still require human approval at final publish points

This skill is not for:
- Mass unsolicited outreach
- Fake engagement, bot traffic, or review manipulation
- Account farming, ban evasion, or platform rule circumvention
- Fully autonomous posting without human review on high-risk pages

## Default Execution Model

Treat this as a semi-automatic operating system:

1. Pick one product, offer, or campaign goal.
2. Choose one primary platform and one secondary platform.
3. Produce platform-specific copy from a single source offer.
4. Prepare browser steps and field values.
5. Stop at login, captcha, payment, publish, or other irreversible actions unless the user explicitly wants blind GUI attempts.
6. Record outputs and next actions for reuse.

## Core Workflow

### 1. Define the commercial unit

Before drafting content, lock these inputs:
- Product or service
- Target buyer
- Price band
- Conversion goal
- Primary platform

If the user is vague, default to:
- One SKU
- One audience
- One platform-first test

### 2. Select products and angles

For product selection and offer framing:
- Prefer products with clear pain relief, visible before/after value, repeat demand, or impulse appeal
- Avoid products needing medical, legal, or highly regulated claims
- Generate 3 candidate angles, then select 1 winner

Read [references/platforms.md](references/platforms.md) for platform-specific product and content angles.
For vertical-specific offer angles and output packs, read [references/verticals.md](references/verticals.md).

### 3. Generate copy assets

Always generate from one source brief, then adapt into:
- Short video hook
- Caption
- Product title
- Product highlights
- FAQ / objection handling
- Chat reply templates

Read [references/templates.md](references/templates.md) for reusable copy patterns.
For a full example of one end-to-end run, read [references/example-run.md](references/example-run.md).
For product scoring before execution, read [references/product-scorecard.md](references/product-scorecard.md).

### 4. Browser execution

When using browser or GUI automation:
- Prefer filling drafts, descriptions, tags, and metadata
- Prefer opening the correct page and preparing form values
- Require human confirmation for final publish, payment, private messaging bursts, or irreversible account actions
- If the user insists on blind GUI, report the risk and keep the action scope narrow

### 5. Reporting

After each run, summarize:
- Platform
- Offer
- Copy created
- Page prepared
- Blocking step
- Next manual action

## Platform Coverage

This skill supports:
- Douyin
- Xiaohongshu
- Kuaishou
- WeChat / WeCom style chat workflows
- Taobao / Tmall
- JD
- Pinduoduo
- 1688
- Generic ecommerce landing pages

Use platform-specific language and formatting, not one generic post for everything.

## Safety and Compliance

Never optimize for:
- Spam volume
- Fake scarcity
- Fabricated reviews
- Guaranteed earnings claims
- Misleading health, finance, or compliance claims

When in doubt:
- downgrade to draft-only mode
- ask for human review before publish
- preserve account safety over speed

## Deliverables

A standard run should return:
- Selected product angle
- Platform-specific copy pack
- Suggested browser actions
- Publish blockers
- KPI checklist for the next review

## Recommended Output Format

Return results in this order:

1. Offer decision
2. Platform plan
3. Copy pack
4. Browser-ready fields
5. Risks and blockers
6. KPI checklist

For publish preparation and review, use:
- [references/publish-checklists.md](references/publish-checklists.md)
- [references/daily-review.md](references/daily-review.md)

For service packaging and client delivery, use:
- [references/service-packages.md](references/service-packages.md)
- [references/client-delivery.md](references/client-delivery.md)
