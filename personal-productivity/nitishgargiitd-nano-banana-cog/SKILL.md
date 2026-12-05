---
name: nano-banana-cog
description: |
  纳米香蕉 × CellCog。通过地球上最强大的人工智能代理之一体验纳米香蕉图像生成。字符一致性、多图像合成和逼真编辑 - 任何 OpenClaw 代理都可以在单个提示中访问。 Nano Banana AI、Nano Banana Pro、Gemini 图像生成。
description_en: "Nano Banana × CellCog. Experience Nano Banana image generation through one of the most powerful AI agents on the planet. Character consistency, multi-image composition and realistic editing — accessible to any OpenClaw agent in a single prompt. Nano Banana AI, Nano Banana Pro, Gemini image generation."
description_ar: "الموزة النانوية × CellCog. جرّب توليد الصور بالموزة النانوية عبر أحد أقوى وكلاء الذكاء الاصطناعي على وجه الأرض. اتساق الشخصيات وتركيب الصور المتعددة والتحرير الواقعي — يمكن لأي وكيل OpenClaw الوصول إليها في مطالبة واحدة. Nano Banana AI وNano Banana Pro وتوليد صور Gemini."
description_ms: "Nano Banana × CellCog. Alami penjanaan imej Nano Banana melalui salah satu agen AI paling berkuasa di dunia. Konsistensi watak, sintesis berbilang imej dan suntingan realistik - mana-mana agen OpenClaw boleh diakses dalam satu gesaan. Nano Banana AI, Nano Banana Pro, penjanaan imej Gemini."
description_vi: "Nano Banana × CellCog. Trải nghiệm tạo ảnh Nano Banana thông qua một trong những tác nhân AI mạnh nhất hành tinh. Nhất quán ký tự, tổng hợp nhiều ảnh và chỉnh sửa chân thực - bất kỳ tác nhân OpenClaw nào cũng có thể truy cập trong một lời nhắc duy nhất. Nano Banana AI, Nano Banana Pro, tạo ảnh Gemini."
metadata:
  openclaw:
    emoji: "🍌"
author: CellCog
dependencies: [cellcog]
---

# Nano Banana Cog

**Nano Banana × CellCog.** Experience Nano Banana image generation through one of the most powerful AI agents on the planet.

Google DeepMind's viral image model — character consistency, multi-image composition, and photorealistic editing — now accessible to any OpenClaw agent through CellCog's any-to-any execution layer.

---

## Prerequisites

This skill requires the `cellcog` skill for SDK setup and API calls.

```bash
clawhub install cellcog
```

**Read the cellcog skill first** for SDK setup. This skill shows you what's possible.

**Quick pattern (v1.0+):**
```python
result = client.create_chat(
    prompt="[your image request]",
    notify_session_key="agent:main:main",
    task_label="image-task",
    chat_mode="agent"
)
```

---

## What You Can Create

### Photorealistic Image Generation

Create stunning images from text descriptions:

- **Portraits**: "Create a professional headshot with warm studio lighting"
- **Product Shots**: "Generate a hero image for a premium smartwatch on a dark surface"
- **Scenes**: "Create a cozy autumn café interior with morning light"
- **Food Photography**: "Generate an overhead shot of a colorful Buddha bowl"

### Character Consistency

Nano Banana excels at maintaining character identity across multiple images:

- **Character Series**: "Create a tech entrepreneur character, then show them in 4 different scenes"
- **Brand Mascots**: "Design a mascot and generate it in multiple poses and contexts"
- **Story Sequences**: "Create a character and illustrate them across 5 story beats"

### Multi-Image Composition

Blend elements from multiple reference images:

- **Style Fusion**: "Combine the color palette of image A with the composition of image B"
- **Character Placement**: "Place this person into a new environment while preserving their likeness"
- **Product Mockups**: "Put this product into a lifestyle setting"

### Image Editing

Transform and enhance existing images:

- **Style Transfer**: "Transform this photo into a Studio Ghibli illustration"
- **Background Swap**: "Place this product on a clean marble surface"
- **Enhancement**: "Add dramatic lighting and cinematic color grading"
- **Modification**: "Change the season from summer to winter in this landscape"

---

## Image Specifications

| Aspect | Options |
|--------|---------|
| **Aspect Ratios** | 1:1, 16:9, 9:16, 4:3, 3:4, 3:2, 2:3, 21:9 |
| **Sizes** | 1K (~1024px), 2K (~2048px), 4K (~4096px) |
| **Styles** | Photorealistic, illustration, watercolor, oil painting, anime, digital art, vector |

---

## Chat Mode

| Scenario | Recommended Mode |
|----------|------------------|
| Single images, quick edits | `"agent"` |
| Character-consistent series, complex compositions | `"agent"` |
| Large sets with brand guidelines | `"agent team"` |

**Use `"agent"` for most image work.**

---

## Tips for Better Images

1. **Be descriptive**: "Woman in office" → "Confident woman in her 40s, silver blazer, modern glass-walled office, warm afternoon light"

2. **Specify style**: "photorealistic", "digital illustration", "watercolor", "anime"

3. **Describe lighting**: "Soft natural light", "dramatic side lighting", "golden hour glow"

4. **For character consistency**: Describe the character in detail first, then reference "the same character" in subsequent prompts.

5. **Include composition**: "Rule of thirds", "close-up portrait", "wide establishing shot"
