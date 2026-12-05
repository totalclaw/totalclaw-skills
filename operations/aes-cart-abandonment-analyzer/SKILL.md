---
name: aes-cart-abandonment-analyzer
description: 确定购物车放弃的原因，并跨电子邮件、短信和推送构建多点触控恢复序列。
description_en: "Determine the reasons for cart abandonment and build multi-touch recovery sequences across email, SMS and push."
description_ar: "حدد أسباب التخلي عن سلة التسوق وقم بإنشاء تسلسلات استرداد متعددة اللمس عبر البريد الإلكتروني والرسائل النصية القصيرة والدفع."
description_ms: "Tentukan sebab troli ditinggalkan dan bina jujukan pemulihan berbilang sentuhan merentas e-mel, SMS dan tolakan."
description_vi: "Xác định lý do bỏ giỏ hàng và xây dựng chuỗi khôi phục đa kênh qua email, SMS và thông báo đẩy."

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

# 购物车放弃分析器（Cart Abandonment Analyzer）

购物车放弃是任何电商漏斗中最昂贵的泄漏之一——平均放弃率徘徊在 70% 左右，意味着每十位将商品加入购物车的购物者中有七位未完成购买就离开。此技能针对你的具体商店和产品组合诊断购物车放弃的可能原因，然后跨电子邮件、短信和推送通知渠道构建量身定制的多点触控恢复序列，系统性地赢回流失的收入。

## 何时使用

- 你的 Shopify、WooCommerce 或 BigCommerce 商店购物车放弃率超过 65%，你需要找出"他们还没准备好购买"之外的根本原因
- 你想设计一套完整的弃购恢复流程，包含定时的电子邮件序列、短信跟进和推送通知，但不确定最佳时机、文案角度或激励升级方式
- 你现有的购物车恢复邮件打开率低于 40% 或点击率低于 5%，你想要全新的文案、主题行和发送时间策略来提升表现
- 营销经理需要一份可移交给邮件营销团队，或可载入 Klaviyo、Omnisend 或 Mailchimp 自动化工作流的成文购物车恢复方案

## 此技能的作用

此技能根据你的商店详情、产品类别、平均订单价值和当前放弃数据，对购物者为何离开进行结构化的根本原因分析。它会检查价格摩擦、运费意外、结账复杂度、信任缺口、支付方式限制以及移动端体验问题。基于诊断，它生成一套完整的多渠道恢复序列，为每个触点提供具体的消息文案、相对于放弃事件的推荐发送时机、电子邮件的主题行和预览文本、在字符限制内的短信消息模板以及推送通知文案。该序列包含一个激励升级阶梯，从提醒开始，逐步引入折扣或免运费优惠。

## 所需输入

- **商店平台和产品类别**（必填）：你在哪个平台销售以及你销售什么类型的产品。示例："Shopify 商店，销售高端护肤产品，AOV 约 $65。"
- **当前放弃率**（必填）：你大致的购物车放弃率和任何已知模式。示例："72% 放弃率，在移动端激增，大多在运费计算步骤流失。"
- **现有恢复举措**（必填）：你目前为恢复弃购所做的工作——邮件流程、再营销广告，或完全没有。示例："放弃后 24 小时发送一封通用提醒邮件，打开率 18%。"
- **可用渠道**（选填）：你可用于恢复的渠道——电子邮件、短信、推送、WhatsApp、再营销。未指定时默认为电子邮件和短信。
- **折扣预算**（选填）：你愿意在恢复序列中提供的最大折扣或激励。示例："最高 15% 折扣，或订单满 $50 免运费。"

## 输出格式

输出以"根本原因诊断"部分开始，识别针对该特定商店和产品类型的三到五个最可能的放弃驱动因素，并对每个给出推理。接着是"恢复序列蓝图"——一个基于时间线的计划，展示跨所有渠道的每个触点，并标明相对于购物车放弃事件的确切时机。对每个触点，输出提供渠道、发送时间、主题行或消息钩子、完整的消息正文文案、CTA 文字和落地页，以及所提供的任何激励。输出还包含一个"分段指南"，说明如何按购物车价值、产品类型和客户状态（新客户对比回头客）拆分恢复流程。最后，"绩效基准"部分为序列中每条消息设定切合实际的打开率、点击率和恢复率目标。

## 适用范围

- 面向对象：电商运营者、邮件营销人员、留存专家、Shopify 和 WooCommerce 店主
- 平台语境：Shopify、WooCommerce、BigCommerce、Klaviyo、Omnisend、Mailchimp、Attentive，平台无关
- 语言：英语

## 局限性

- 无法实时访问你的实际分析或购物车数据；分析基于你提供的信息以及针对你产品类别的成熟电商基准
- 恢复文案已可直接套用为模板，但可能需要调整以契合你确切的品牌语气，并符合你所在司法辖区的短信营销法规
- 不直接与你的邮件服务提供商或营销自动化工具集成或对其进行配置——输出旨在手动实施或粘贴到你现有的工作流中
