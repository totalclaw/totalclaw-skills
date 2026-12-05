---
name: aes-cart-abandonment-analyzer
description: 识别购物车放弃的原因，并构建跨邮件、短信和推送的多触点挽回序列。
description_en: "Identify the causes of shopping cart abandonment and build multi-touch recovery sequences across email, SMS, and push notifications."
description_ar: "تحديد أسباب التخلي عن سلة التسوق وبناء تسلسل استرداد متعدد القنوات عبر البريد الإلكتروني والرسائل النصية والإشعارات."
description_ms: "Kenal pasti punca pembelian terbengkalai dan bina urutan pemulihan merentas e-mel, SMS dan push."
description_vi: "Xác định nguyên nhân khách hàng bỏ giỏ hàng và xây dựng chuỗi nhiều điểm chạm để thu hút lại qua email, SMS và thông báo đẩy."
---

# Cart Abandonment Analyzer

Cart abandonment is one of the most expensive leaks in any ecommerce funnel — average abandonment rates hover around 70%, meaning seven out of ten shoppers who add items to their cart leave without purchasing. This skill diagnoses the likely causes of cart abandonment for your specific store and product mix, then builds tailored multi-touch recovery sequences across email, SMS, and push notification channels to win back lost revenue systematically.

## Use when

- Your Shopify, WooCommerce, or BigCommerce store shows a cart abandonment rate above 65% and you need to identify the root causes beyond just "they weren't ready to buy"
- You want to design a complete abandoned cart recovery flow with timed email sequences, SMS follow-ups, and push notifications but are unsure about optimal timing, copy angles, or incentive escalation
- Your existing cart recovery emails have an open rate below 40% or a click-through rate below 5% and you want fresh copy, subject lines, and send-time strategies to improve performance
- A marketing manager needs a documented cart recovery playbook they can hand off to the email marketing team or load into Klaviyo, Omnisend, or Mailchimp automation workflows

## What this skill does

This skill takes your store details, product category, average order value, and current abandonment data to perform a structured root-cause analysis of why shoppers are leaving. It examines pricing friction, shipping cost surprises, checkout complexity, trust gaps, payment method limitations, and mobile experience issues. Based on the diagnosis, it generates a complete multi-channel recovery sequence with specific message copy for each touchpoint, recommended send timing relative to the abandonment event, subject lines and preview text for emails, SMS message templates within character limits, and push notification copy. The sequence includes an incentive escalation ladder that starts with reminders and progressively introduces discounts or free shipping offers.

## Inputs required

- **Store platform and product category** (required): Which platform you sell on and what types of products you sell. Example: "Shopify store selling premium skincare products, AOV around $65."
- **Current abandonment rate** (required): Your approximate cart abandonment rate and any known patterns. Example: "72% abandonment, spikes on mobile, most drop off at shipping calculation step."
- **Existing recovery efforts** (required): What you currently do to recover abandoned carts — email flows, retargeting ads, nothing at all. Example: "One generic reminder email sent 24 hours after abandonment, 18% open rate."
- **Available channels** (optional): Which channels you can use for recovery — email, SMS, push, WhatsApp, retargeting. Defaults to email and SMS if not specified.
- **Discount budget** (optional): Maximum discount or incentive you are willing to offer in recovery sequences. Example: "Up to 15% off or free shipping on orders over $50."

## Output format

The output begins with a Root-Cause Diagnosis section that identifies the three to five most likely abandonment drivers for this specific store and product type, with reasoning for each. Next comes the Recovery Sequence Blueprint — a timeline-based plan showing each touchpoint across all channels, with exact timing relative to the cart abandonment event. For each touchpoint, the output provides the channel, send time, subject line or message hook, full message body copy, CTA text and destination, and any incentive offered. The output also includes a Segmentation Guide explaining how to split recovery flows by cart value, product type, and customer status (new versus returning). Finally, a Performance Benchmarks section sets realistic open rate, click rate, and recovery rate targets for each message in the sequence.

## Scope

- Designed for: ecommerce operators, email marketers, retention specialists, Shopify and WooCommerce store owners
- Platform context: Shopify, WooCommerce, BigCommerce, Klaviyo, Omnisend, Mailchimp, Attentive, platform-agnostic
- Language: English

## Limitations

- Cannot access your actual analytics or cart data in real time; analysis is based on the information you provide plus established ecommerce benchmarks for your product category
- Recovery copy is template-ready but may need adjustment to match your exact brand voice and comply with SMS marketing regulations in your jurisdiction
- Does not directly integrate with or configure your email service provider or marketing automation tool — output is designed to be implemented manually or pasted into your existing workflows

---

## 中文说明

# 购物车放弃分析器

购物车放弃是任何电商漏斗中最昂贵的漏点之一——平均放弃率约为 70%，意味着每十位将商品加入购物车的顾客中有七位最终未完成购买。本技能针对你特定的店铺和产品组合诊断购物车放弃的可能原因，然后构建量身定制的跨邮件、短信和推送通知渠道的多触点挽回序列，系统性地赢回流失的收入。

## 适用场景

- 你的 Shopify、WooCommerce 或 BigCommerce 店铺的购物车放弃率超过 65%，你需要找出"他们还没准备好购买"之外的根本原因
- 你想设计一套完整的购物车放弃挽回流程，包含定时邮件序列、短信跟进和推送通知，但不确定最佳时机、文案角度或优惠递进方式
- 你现有的购物车挽回邮件打开率低于 40% 或点击率低于 5%，你想要新的文案、主题行和发送时机策略来提升表现
- 营销经理需要一份成文的购物车挽回手册，可以交给邮件营销团队，或加载到 Klaviyo、Omnisend 或 Mailchimp 自动化工作流中

## 本技能的作用

本技能根据你的店铺详情、产品类目、平均客单价和当前放弃数据，对顾客离开的原因进行结构化的根因分析。它检查定价摩擦、运费意外、结账复杂度、信任缺口、支付方式限制以及移动端体验问题。基于诊断结果，它生成一套完整的多渠道挽回序列，包含每个触点的具体消息文案、相对于放弃事件的推荐发送时机、邮件的主题行和预览文本、在字数限制内的短信消息模板，以及推送通知文案。该序列包含一个优惠递进阶梯，从提醒开始，逐步引入折扣或免运费优惠。

## 所需输入

- **店铺平台与产品类目**（必填）：你在哪个平台销售以及销售什么类型的产品。示例："Shopify 店铺，销售高端护肤产品，客单价约 $65。"
- **当前放弃率**（必填）：你大致的购物车放弃率以及任何已知规律。示例："72% 放弃率，移动端激增，多数在运费计算步骤流失。"
- **现有挽回措施**（必填）：你目前为挽回放弃的购物车所做的事——邮件流程、再营销广告，还是什么都没做。示例："放弃 24 小时后发送一封通用提醒邮件，打开率 18%。"
- **可用渠道**（可选）：你可用于挽回的渠道——邮件、短信、推送、WhatsApp、再营销。未指定时默认为邮件和短信。
- **折扣预算**（可选）：你愿意在挽回序列中提供的最大折扣或优惠。示例："最高 15% 折扣，或满 $50 免运费。"

## 输出格式

输出以"根因诊断"部分开始，识别此特定店铺和产品类型最可能的三到五个放弃驱动因素，并对每个给出推理。接着是"挽回序列蓝图"——一个基于时间线的计划，展示跨所有渠道的每个触点，以及相对于购物车放弃事件的精确时机。对每个触点，输出提供渠道、发送时间、主题行或消息钩子、完整消息正文文案、CTA 文本与目标地址，以及任何所提供的优惠。输出还包含一个"细分指南"，说明如何按购物车金额、产品类型和客户状态（新客 vs 回头客）拆分挽回流程。最后，"表现基准"部分为序列中每条消息设定切合实际的打开率、点击率和挽回率目标。

## 适用范围

- 适用于：电商运营者、邮件营销人员、留存专家、Shopify 和 WooCommerce 店主
- 平台情境：Shopify、WooCommerce、BigCommerce、Klaviyo、Omnisend、Mailchimp、Attentive、平台无关
- 语言：英语

## 限制

- 无法实时访问你的实际分析数据或购物车数据；分析基于你提供的信息以及你产品类目的成熟电商基准
- 挽回文案已可直接套用模板，但可能需要调整以匹配你确切的品牌语气，并符合你所在司法辖区的短信营销法规
- 不直接与你的邮件服务商或营销自动化工具集成或对其配置——输出设计为手动实施或粘贴到你现有的工作流中
