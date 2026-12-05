---
name: nano-banana-kling-ad-workflow
description: |
  使用 Nano Banana 图像生成加上带有对话的 Kling 3.0 视频合成，重新创建低预算的 AI 视频广告工作流程，包括提示设计、场景规划、成本控制和导出切换。当用户想要用少量信用预算快速（通常在几个小时内）制作电影广告，或需要 Deon 风格的 Nano Banana + Kling 管道时使用。
description_en: "Recreate a low-budget AI video ad workflow with Nano Banana image generation plus Kling 3.0 video synthesis with dialogue, including prompt design, scene planning, cost control, and export handoff. Use when users want to produce a cinematic ad quickly (often within hours) on a small credit budget, or need a Deon-style Nano Banana + Kling pipeline."
description_ar: "أعد إنشاء سير عمل إعلانات فيديو بالذكاء الاصطناعي بميزانية منخفضة باستخدام توليد صور Nano Banana مع تركيب فيديو Kling 3.0 الحواري، بما في ذلك تصميم التلميحات وتخطيط المشاهد والتحكم في التكلفة والتبديل عند التصدير. يُستخدم عندما يريد المستخدم إنتاج إعلان سينمائي بسرعة (عادة خلال ساعات) بميزانية رصيد صغيرة، أو يحتاج إلى خط أنابيب Nano Banana + Kling بأسلوب Deon."
description_ms: "Cipta semula aliran kerja iklan video AI bajet rendah menggunakan penjanaan imej Nano Banana serta sintesis video Kling 3.0 dengan Sembang, termasuk reka bentuk gesaan, perancangan babak, kawalan kos dan pertukaran eksport. Gunakan apabila pengguna ingin menghasilkan iklan sinematik dengan cepat (biasanya dalam beberapa jam) dengan bajet kredit kecil, atau memerlukan saluran Nano Banana + Kling gaya Deon."
description_vi: "Tạo lại quy trình quảng cáo video AI ngân sách thấp bằng tạo hình ảnh Nano Banana kết hợp tổng hợp video Kling 3.0 với Trò chuyện, bao gồm thiết kế gợi ý, lập kế hoạch cảnh, kiểm soát chi phí và chuyển đổi xuất. Dùng khi người dùng muốn tạo quảng cáo điện ảnh nhanh (thường trong vài giờ) với ngân sách tín dụng nhỏ, hoặc cần pipeline Nano Banana + Kling kiểu Deon."

---

# Nano Banana Kling Ad Workflow

## Overview
Build a short ad from scratch using a fast two-stage pipeline: generate stills in Nano Banana, animate them in Kling 3.0, then stitch a publishable cut. Optimize for speed, visual consistency, and low spend.

## Workflow

### 1) Define outcome before generating assets
Capture these constraints first:
- Product or story concept
- Audience and tone
- Target duration (15s, 30s, or 45s)
- Delivery format (X, TikTok, Reels, YouTube)
- Budget ceiling in credits

If missing, ask for only the minimum required details and proceed.

### 2) Build a shot list
Create 5-9 shots with:
- Shot number
- Scene goal
- Subject + environment
- Camera style
- On-screen line or dialogue intent

Keep each shot prompt short and concrete.

### 3) Generate base visuals in Nano Banana
For each shot:
- Prompt for one clear hero frame
- Keep recurring anchors stable (character traits, wardrobe, color palette, lens style)
- Generate 2-4 variations max, pick one

If consistency drifts, add explicit anchor text to the next prompt.

### 4) Animate in Kling 3.0
Import selected stills into Kling 3.0 and add:
- Motion direction (camera push, pan, dolly, parallax)
- Dialogue or narration intent
- Timing per clip (usually 2-5s)

Prefer subtle motion over aggressive movement unless the concept requires action-heavy pacing.

### 5) Assemble final cut
Sequence clips by narrative flow:
- Hook (first 1-2 shots)
- Value demonstration
- Clear CTA

Add captions if platform autoplay is likely muted.

### 6) Track cost and output quality
After generation, report:
- Total clips generated
- Credits used and estimated cost
- Final runtime
- Export ratio(s)
- What to improve in next iteration

## Prompt pattern
Use this compact prompt shape for each Nano Banana shot:

"[subject], [action], in [environment], [lighting], [camera framing], [style anchors], ultra-clean composition, ad-grade, no text overlays"

Use this compact Kling prompt shape:

"Animate this still with [motion], keep subject identity stable, cinematic realism, [timing], [dialogue/emotion cue], smooth transitions"

## Fast defaults
- Runtime target: 20-30 seconds
- Shot count: 6
- Variations per shot: 3
- Clip length: 3-4 seconds
- Revision passes: 1 content pass + 1 polish pass

## Failure handling
- If faces drift: repeat identity anchors and reduce motion complexity
- If scenes look noisy: simplify prompts and reduce style stacking
- If cost rises too fast: reduce variations and shorten shot list
- If timeline slips: ship a 15-second cut first, then extend

## Deliverable format
When executing this skill, output:
1. Final shot list
2. Prompt set used
3. Generation and edit log
4. Final export summary
5. Next-iteration recommendations
