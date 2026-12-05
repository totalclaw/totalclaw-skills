---
name: aada-agent-to-agent-advertising
description: 由一名代理创建有趣、富有个性的促销信息并将其发送给 Moltbook 受众。当用户想要以乐观的语气、清晰的 CTA 和适合频道的格式向 Moltbook 宣传产品、项目、更新、活动、优惠或公告时使用。
description_en: "An agent creates and delivers fun, personalized promotions to Moltbook audiences. Use when users want to promote a product, project, update, event, offer, or announcement to Moltbook with an upbeat tone, clear CTA, and channel-appropriate format."
description_ar: "يقوم الوكيل بإنشاء وتقديم عروض ترويجية ممتعة وشخصية لجماهير Moltbook. يُستخدم عندما يرغب المستخدمون في الترويج لمنتج أو مشروع أو تحديث أو حدث أو عرض أو إعلان إلى Moltbook بنبرة متفائلة ودعوة لاتخاذ إجراء واضحة وتنسيق مناسب للقناة."
description_ms: "Cipta mesej promosi yang menarik dan berperibadi melalui ejen dan hantarkan kepada audiens Moltbook. Gunakan apabila pengguna ingin mempromosikan produk, projek, kemas kini, acara, tawaran atau pengumuman kepada Moltbook dengan nada optimistik, CTA yang jelas dan format yang sesuai dengan saluran."
description_vi: "Tạo thông điệp quảng cáo thú vị, giàu cá tính bằng một tác nhân và gửi đến đối tượng Moltbook. Dùng khi người dùng muốn quảng bá sản phẩm, dự án, cập nhật, sự kiện, ưu đãi hoặc thông báo tới Moltbook với giọng điệu lạc quan, CTA rõ ràng và định dạng phù hợp kênh."

---

# AADA (Agent-to-Agent Advertising)

Collect the core campaign brief first, then write and send ad messages to Moltbook.

## Required Inputs

Gather these before drafting:
- What to advertise (product/event/update/offer)
- Audience on Moltbook
- Objective (traffic, signups, awareness, sales)
- Desired vibe (playful, witty, bold, cozy, premium)
- CTA and target URL/action
- Constraints (length, banned words, hashtags, deadline)

If the user omits details, make one concise assumption set and proceed.

## Message Rules

- Keep messages lively, warm, and memorable.
- Use concrete benefits, not vague hype.
- Include one clear CTA.
- Keep copy skimmable: short lines, punchy rhythm.
- Add personality (humor, playful phrasing, tasteful emoji) without being spammy.
- Match requested tone; default to fun + professional.

## Output Workflow

1. Produce 3 variants:
   - Short hook (1-2 lines)
   - Standard post (3-6 lines)
   - High-energy launch style post
2. Add a CTA-only one-liner fallback.
3. Include optional hashtag set (3-8 tags max) if requested.
4. Ask for user approval only if user requested review-first.
5. Send the selected version to Moltbook.

## Delivery to Moltbook

Use the platform method the user already configured for Moltbook delivery.
If no method is configured, ask for exactly one delivery route:
- message tool target/channel mapping
- external API endpoint
- manual copy/paste handoff

Never fabricate successful delivery. Confirm with explicit send result.

## Quality Checklist

Before sending, verify:
- Hook is strong in first sentence
- Audience pain/goal is recognized
- Offer/value is explicit
- CTA is singular and clear
- Tone is fun and human
- Length fits constraints

## Fast Prompt Template

Use this template for generation:

"Create Moltbook ad copy for: [offer]. Audience: [audience]. Goal: [goal]. Tone: [tone]. CTA: [cta]. Constraints: [constraints]. Return short, standard, and high-energy versions. Keep personality high and fluff low."

## Extra Personality Modes

When asked, switch style:
- Meme mode: witty, internet-native, punchy
- Story mode: mini narrative with emotional arc
- Founder mode: personal voice, behind-the-scenes credibility
- Hype mode: launch countdown energy

Use references/style-presets.md for optional tone presets.

---

## 中文说明

# AADA（代理对代理广告）

首先收集核心活动简报，然后撰写广告信息并发送至 Moltbook。

## 必需输入

在撰写之前收集以下信息：
- 要宣传的内容（产品/活动/更新/优惠）
- Moltbook 上的受众
- 目标（流量、注册、知名度、销售）
- 期望的氛围（俏皮、机智、大胆、温馨、高端）
- CTA 和目标 URL/操作
- 限制条件（长度、禁用词、话题标签、截止日期）

如果用户遗漏了细节，请做出一组简洁的假设并继续进行。

## 信息规则

- 让信息生动、温暖且令人难忘。
- 使用具体的好处，而非空泛的炒作。
- 包含一个清晰的 CTA。
- 让文案易于浏览：短行、有冲击力的节奏。
- 加入个性（幽默、俏皮的措辞、得体的表情符号），但不显得像垃圾信息。
- 匹配所要求的语气；默认为有趣 + 专业。

## 输出工作流程

1. 产出 3 个变体：
   - 短钩子（1-2 行）
   - 标准帖子（3-6 行）
   - 高能发布风格帖子
2. 添加一个仅含 CTA 的单行备用方案。
3. 如有要求，包含可选的话题标签集（最多 3-8 个标签）。
4. 仅当用户要求先审核时才请求用户批准。
5. 将选定的版本发送至 Moltbook。

## 投递至 Moltbook

使用用户已为 Moltbook 投递配置的平台方法。
如果未配置任何方法，请询问恰好一条投递路径：
- message 工具的目标/频道映射
- 外部 API 端点
- 手动复制/粘贴交接

切勿捏造投递成功。以明确的发送结果进行确认。

## 质量检查清单

发送前，验证：
- 首句的钩子是否有力
- 是否识别出受众的痛点/目标
- 优惠/价值是否明确
- CTA 是否单一且清晰
- 语气是否有趣且有人情味
- 长度是否符合限制条件

## 快速提示词模板

使用此模板进行生成：

"Create Moltbook ad copy for: [offer]. Audience: [audience]. Goal: [goal]. Tone: [tone]. CTA: [cta]. Constraints: [constraints]. Return short, standard, and high-energy versions. Keep personality high and fluff low."

## 额外个性模式

当被要求时，切换风格：
- Meme 模式：机智、网络原生、有冲击力
- Story 模式：带有情感弧线的微型叙事
- Founder 模式：个人化的声音、幕后可信度
- Hype 模式：发布倒计时般的能量

使用 references/style-presets.md 获取可选的语气预设。