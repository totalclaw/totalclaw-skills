---
name: visual-prompt-engine
description: |
  由 Dribbble 和设计平台的真实视觉参考提供支持，生成多样化、非重复的图像提示。使用场景：用户想要图像提示、需要创造性的视觉灵感、要求设计提示、想要避免重复的 AI 图像生成，或者说“生成图像提示”、“给我一个创造性的图像想法”、“让我成为一个独特的视觉提示”。不要在以下情况下使用：用户想要生成图像本身（使用图像生成工具）、想要编辑现有图像或需要纯文本内容。边缘案例：“为我制作图像”→使用图像生成工具，然后可以选择使用此技能作为提示。 ‘改进这个图像提示’→这个技能。 “我不断获得类似的 AI 图像”→ 这项技能（解决重复问题）。
description_en: >-
  Generates diverse, non-repetitive image prompts backed by real visual references from Dribbble and design platforms. Use when: the user wants image prompts, needs creative visual inspiration, asks for design prompts, wants to avoid repetitive AI image generation, or says "generate image prompts", "give me a creative image idea", "make me a unique visual prompt". Do not use when: the user wants to generate the image itself (use an image generation tool), wants to edit an existing image, or needs plain text content. Edge cases: "make me an image" → use an image generation tool, then optionally use this Skill for the prompt. "Improve this image prompt" → this Skill. "I keep getting similar AI images" → this Skill (solves repetition).
description_ar: >-
  توليد مطالبات صور متنوعة وغير متكررة بدعم من مراجع بصرية حقيقية من Dribbble ومنصات التصميم. حالات الاستخدام: يريد المستخدم مطالبات صور، أو يحتاج إلهامًا بصريًا إبداعيًا، أو يطلب مطالبات تصميم، أو يريد تجنب تكرار توليد صور AI، أو يقول "ولّد مطالبات صور" أو "أعطني فكرة صورة إبداعية" أو "اصنع لي مطالبة بصرية فريدة". لا تستخدمها عندما: يريد المستخدم توليد الصورة نفسها (استخدم أداة توليد الصور)، أو يريد تحرير صورة موجودة، أو يحتاج محتوى نصيًا بحتًا. حالات حدّية: "اصنع لي صورة" ← استخدم أداة توليد الصور، ثم يمكنك اختياريًا استخدام هذه المهارة كمطالبة. "حسّن مطالبة الصورة هذه" ← هذه المهارة. "أحصل دائمًا على صور AI متشابهة" ← هذه المهارة (لحل مشكلة التكرار).
description_ms: >-
  Dikuasakan oleh rujukan visual sebenar daripada Dribbble dan platform reka bentuk, jana gesaan imej yang pelbagai dan tidak berulang. Senario penggunaan: pengguna mahukan gesaan imej, memerlukan inspirasi visual kreatif, meminta gesaan reka bentuk, mahu mengelakkan penjanaan imej AI yang berulang, atau berkata "jana gesaan imej", "beri saya idea imej kreatif", "jadikan saya gesaan visual yang unik". Jangan gunakan dalam kes berikut: pengguna mahu menjana imej itu sendiri (gunakan alat penjanaan imej), mahu menyunting imej sedia ada atau memerlukan kandungan teks semata-mata. Kes tepi: "buatkan imej untuk saya"→gunakan alat penjanaan imej, kemudian boleh pilih untuk menggunakan Kemahiran ini sebagai gesaan. 'perbaiki gesaan imej ini'→Kemahiran ini. "Saya terus mendapat imej AI yang serupa"→ Kemahiran ini (selesaikan masalah pengulangan).
description_vi: >-
  Được hỗ trợ bởi các tham chiếu hình ảnh thực tế từ Dribbble và các nền tảng thiết kế, tạo ra các gợi ý hình ảnh đa dạng, không lặp lại. Trường hợp sử dụng: người dùng muốn gợi ý hình ảnh, cần cảm hứng thị giác sáng tạo, yêu cầu gợi ý thiết kế, muốn tránh tạo hình ảnh AI lặp lại, hoặc nói "tạo gợi ý hình ảnh", "cho tôi một ý tưởng hình ảnh sáng tạo", "tạo cho tôi một gợi ý thị giác độc đáo". Không sử dụng trong các trường hợp sau: người dùng muốn tạo chính hình ảnh (sử dụng công cụ tạo hình ảnh), muốn chỉnh sửa hình ảnh hiện có hoặc cần nội dung văn bản thuần túy. Trường hợp biên: "tạo hình ảnh cho tôi" → sử dụng công cụ tạo hình ảnh, sau đó có thể tùy chọn sử dụng Kỹ năng này làm gợi ý. 'Cải thiện gợi ý hình ảnh này' → Kỹ năng này. "Tôi liên tục nhận được các hình ảnh AI tương tự" → Kỹ năng này (giải quyết vấn đề lặp lại).

---

# Visual Prompt Engine

Generate high-quality, diverse image prompts by feeding real visual references into a structured prompt pipeline.

## Problem

AI agents reuse the same visual patterns and clichés when writing image prompts. This skill breaks that cycle by grounding prompts in real, trending design work.

## Architecture

```
Dribbble Scraper → Style Cards → Prompt Generator → Quality Reviewer → Final Prompt
```

## Quick Start

### 1. Collect Visual References

**Recommended: Browser-based collection** (Dribbble blocks automated requests)

Browse `https://dribbble.com/shots/popular` with a browser tool (Camofox, Playwright, etc.), collect shot URLs, titles, and image URLs, then save as JSON:

```bash
python3 scripts/scrape_dribbble.py --method import --import-file manual_shots.json --output data/references.json
```

**Alternative: RSS/HTML** (may be blocked by WAF)

```bash
python3 scripts/scrape_dribbble.py --output data/references.json --count 20
```

The import JSON format: `[{"title": "...", "url": "https://dribbble.com/shots/...", "image_url": "..."}]`

### 2. Build Style Cards

Convert raw references into style cards:

```bash
python3 scripts/style_card.py build --input data/references.json --output data/style_cards.json
```

### 3. Generate Prompts

When the user requests an image prompt:

1. Read `data/style_cards.json` for available visual references
2. Select 1-3 cards relevant to the user's goal
3. Read `references/prompt-patterns.md` for diverse prompt structures
4. Read `references/visual-vocabulary.md` for precise design terminology
5. Compose a prompt combining: user goal + style card elements + varied pattern
6. Check against recent prompts in `data/prompt_history.json` to prevent repetition
7. Append the new prompt to history

### 4. Review and Deliver

Before delivering, verify the prompt:
- Uses specific visual language (not generic adjectives)
- References concrete design elements from the style card
- Follows a pattern different from the last 5 prompts
- Includes composition, lighting, color palette, and mood

## Style Card Schema

See `references/style-card-schema.md` for the full schema. A style card contains:

| Field | Description |
|-------|-------------|
| `palette` | Hex colors extracted from the design |
| `composition` | Layout structure (grid, asymmetric, centered, etc.) |
| `typography` | Font style and weight characteristics |
| `mood` | Emotional tone (bold, minimal, playful, etc.) |
| `textures` | Surface qualities (glass, grain, matte, etc.) |
| `lighting` | Light direction and quality |
| `source_url` | Original Dribbble shot URL |
| `tags` | Design categories |

## Prompt Patterns

See `references/prompt-patterns.md` for 12+ distinct prompt structures that prevent repetition. Rotate through patterns to keep outputs fresh.

## Visual Vocabulary

See `references/visual-vocabulary.md` for precise design terminology covering color, composition, lighting, texture, and typography. Use these terms instead of generic words like "beautiful" or "nice".

## Automation (Optional)

Set up a daily cron to refresh visual references:

```bash
# Run daily to keep references current
python3 scripts/scrape_dribbble.py --output data/references.json --count 20
python3 scripts/style_card.py build --input data/references.json --output data/style_cards.json
```

## Data Directory

The skill stores working data in `data/`:

```
data/
├── references.json      # Raw Dribbble scrape results
├── style_cards.json     # Processed style cards
└── prompt_history.json  # Generated prompts (for deduplication)
```

Create the `data/` directory on first run if it does not exist.

## Dependencies

Python 3.9+ with standard library only. Optional: `requests`, `beautifulsoup4` for live scraping (falls back to Dribbble RSS if not installed).

Install optional dependencies:

```bash
pip install requests beautifulsoup4
```
