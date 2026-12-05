---
name: ad-ready
description: |
  根据产品 URL + 品牌简介自动生成广告图像。
  ✅ 使用时间：
  - 用户提供产品 URL（电子商务链接）
  - 想要自动化产品抓取+图像生成
  - 拥有可供申请的品牌简介（70 多个品牌可供选择）
  - 需要漏斗阶段目标（认知/考虑/转化）
  - 希望AI根据品牌自动选择模型、场景、灯光
  ❌ 不要在以下情况下使用：
  - 用户提供本地产品图片文件 → 使用 morpheus-fashion-design
  - 图像中不需要人 → 使用 nano-banana-pro
  - 想要手动控制模型、场景、包 → 使用 morpheus-fashion-design
  - 已经有英雄图像，需要变化→使用 multishot-ugc
  - 需要视频输出→图像生成后使用veed-ugc
  输入：产品 URL + 品牌名称（可选）+ 漏斗阶段（可选）
  输出：带有产品+模型的PNG广告图像
description_en: "Automatically generate ad images from a product URL + brand profile. ✅ Use when: - User provides a product URL (e-commerce link) - Wants automated product scraping + image generation - Has a brand profile to apply (70+ brands available) - Needs funnel stage targeting (awareness/consideration/conversion) - Wants AI to auto-select model, scene, lighting based on brand ❌ Do NOT use when: - User provides a local product image file → use morpheus-fashion-design - No people needed in the image → use nano-banana-pro - Wants manual control of model, scene, bag → use morpheus-fashion-design - Already has a hero image and needs variations → use multishot-ugc - Needs video output → use veed-ugc after image generation Input: product URL + brand name (optional) + funnel stage (optional) Output: PNG ad image with product + model"
description_ar: "إنشاء صور إعلانية تلقائيًا بناءً على URL المنتج + ملف تعريف العلامة التجارية. ✅ متى يُستخدم: - يقدم المستخدم URL منتجًا (رابط تجارة إلكترونية) - يريد أتمتة استخراج المنتج + توليد الصور - لديه ملف تعريف علامة تجارية متاح للطلب (أكثر من 70 علامة تجارية متاحة) - يحتاج إلى هدف مرحلة القمع (الوعي/الاعتبار/التحويل) - يريد أن يختار الذكاء الاصطناعي العارض والمشهد والإضاءة تلقائيًا حسب العلامة التجارية ❌ لا تستخدمه في الحالات التالية: - يقدم المستخدم ملف صورة منتج محلي → استخدم morpheus-fashion-design - لا حاجة لأشخاص في الصورة → استخدم nano-banana-pro - يريد تحكمًا يدويًا في العارض والمشهد والحقيبة → استخدم morpheus-fashion-design - لديه بالفعل صورة رئيسية ويحتاج إلى تنويعات → استخدم multishot-ugc - يحتاج إلى مخرجات فيديو → استخدم veed-ugc بعد توليد الصور المدخلات: URL المنتج + اسم العلامة التجارية (اختياري) + مرحلة القمع (اختياري) المخرجات: صورة إعلانية PNG مع المنتج + العارض"
description_ms: "Jana imej iklan secara automatik berdasarkan produk URL + ringkasan jenama. ✅ Bila hendak guna: - Pengguna memberikan produk URL (pautan e-dagang) - Ingin mengautomasikan pengikisan produk + penjanaan imej - Mempunyai ringkasan jenama yang tersedia untuk dipohon (lebih 70 jenama tersedia) - Memerlukan sasaran peringkat corong (kesedaran/pertimbangan/penukaran) - Mahu AI memilih model, senario dan pencahayaan secara automatik berdasarkan jenama ❌ Jangan guna dalam keadaan berikut: - Pengguna memberikan fail imej produk tempatan → guna morpheus-fashion-design - Imej tidak memerlukan orang → guna nano-banana-pro - Mahu kawalan manual model, senario, beg → guna morpheus-fashion-design - Sudah mempunyai imej hero dan memerlukan variasi → guna multishot-ugc - Memerlukan output video → guna veed-ugc selepas penjanaan imej Input: produk URL + nama jenama (pilihan) + peringkat corong (pilihan) Output: imej iklan PNG dengan produk + model"
description_vi: "Tự động tạo hình ảnh quảng cáo dựa trên sản phẩm URL + giới thiệu thương hiệu. ✅ Thời điểm sử dụng: - Người dùng cung cấp sản phẩm URL (liên kết thương mại điện tử) - Muốn tự động thu thập sản phẩm + tạo hình ảnh - Có giới thiệu thương hiệu để áp dụng (hơn 70 thương hiệu để lựa chọn) - Cần mục tiêu giai đoạn phễu (nhận biết/cân nhắc/chuyển đổi) - Muốn AI tự động chọn người mẫu, bối cảnh, ánh sáng theo thương hiệu ❌ Không sử dụng trong các trường hợp sau: - Người dùng cung cấp tệp hình ảnh sản phẩm cục bộ → dùng morpheus-fashion-design - Không cần người trong hình ảnh → dùng nano-banana-pro - Muốn kiểm soát thủ công người mẫu, bối cảnh, túi → dùng morpheus-fashion-design - Đã có hình ảnh chủ đạo, cần biến thể → dùng multishot-ugc - Cần đầu ra video → dùng veed-ugc sau khi tạo hình ảnh Đầu vào: sản phẩm URL + tên thương hiệu (tùy chọn) + giai đoạn phễu (tùy chọn) Đầu ra: hình ảnh quảng cáo PNG có sản phẩm + người mẫu"

---

# Ad-Ready: AI Advertising Image Generator

Generate professional advertising images from product URLs using a 4-phase AI pipeline on ComfyDeploy.

**Source:** [github.com/PauldeLavallaz/ads_SV](https://github.com/PauldeLavallaz/ads_SV)

---

## Pipeline Architecture

The pipeline runs as a ComfyUI custom node deployed on ComfyDeploy. A single `ProductToAds_Manual` node executes 4 phases internally:

```
┌─────────────────────────────────────────────────────────────┐
│                  ProductToAds_Manual Node                     │
│                                                             │
│  PHASE 1: Product Scraping (Gemini Flash)                   │
│  ─────────────────────────────────────────                   │
│  Scrapes product URL → extracts title, description,         │
│  features, price, materials, image URLs                      │
│  Also scrapes HTML for high-res product images (≥1000px)    │
│                                                             │
│  PHASE 2: Campaign Brief Generation (Gemini Flash)          │
│  ────────────────────────────────────────────────            │
│  Brand Identity + Product Data + References →                │
│  10-point Campaign Brief (creative direction)                │
│                                                             │
│  PHASE 3: Blueprint Generation (Gemini Flash)               │
│  ──────────────────────────────────────────────              │
│  Master Prompt (funnel stage) + Brief + Keywords →           │
│  Production-Ready JSON Blueprint                             │
│                                                             │
│  PHASE 4: Image Generation (Nano Banana Pro / Imagen 3)     │
│  ──────────────────────────────────────────────────          │
│  Blueprint + all reference images → final ad image           │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### Phase 2: Campaign Brief (The Creative Brain)

The Brief Generator is the most critical intermediate step. It acts as a "Senior Art Director" that translates raw data into actionable creative direction using a 10-point framework:

1. **Strategic Objective** — Why this campaign exists (awareness/positioning/launch)
2. **Central Message** — One idea perceivable without text
3. **Visual Tone of Voice** — Register: calm/energetic/intimate/monumental
4. **Product Role** — Hero vs co-protagonist vs implicit presence
5. **Visual Language & Brand Coherence** — Non-negotiable brand codes
6. **Photographer & Equipment** — Photography as concept, not execution
7. **Extended Art Direction** — Styling, casting, poses, hair/makeup, layout
8. **Environment & Context** — Where and why (conceptual, never decorative)
9. **Texture, Material & Product Render** — How surfaces are perceived
10. **Final Image Signature** — Finish, grain, temporal positioning

Without the brief, the Master Prompt must guess creative strategy. With it, the Master Prompt only executes.

The brief prompt template is included at `{baseDir}/configs/Brief_Generator/brief_prompt.json`.

### Phase 3: Master Prompts (8 Funnel Stages)

Each funnel stage has a specialized Master Prompt that generates a production-ready JSON Blueprint. All share the same internal simulation:

- **ROUND -1: Brand Identity Forensics** (stages 03+) — Unified Brand Style Manifest
- **ROUND 0: Fidelity Lock** — Product geometry & talent identity are IMMUTABLE
- **ROUND 1: Stage Strategy** — Strategic approach specific to funnel position
- **ROUND 2: Graphic Design** — UI, typography, CTA engineering

The Blueprint JSON covers: scene production, talent lock, camera perspective, subject action/pose/wardrobe, lighting, product constraints, layout architecture, typography, CTA engineering, and brand asset placement.

Master prompt files are included at `{baseDir}/configs/Product_to_Ads/`.

### Reference Analyzer

Reference images (`referencia`) are **optional** and **off by default**. The pipeline generates creative direction internally from Brand Identity + Campaign Brief. Only use a reference when the user explicitly asks to clone a specific ad's style.

When used, the reference is analyzed for pose, photographic style, and location cues.

---

## ⚠️ CRITICAL: Required Inputs Checklist

Before running ANY ad generation, ensure these are provided:

| Input | Required? | How to Get It |
|-------|-----------|---------------|
| `--product-url` | ✅ ALWAYS | User provides the product page URL |
| `--product-image` | ✅ ALWAYS | Download from the product page, or user provides |
| `--brand-profile` | ✅ NEVER EMPTY | Pick from catalog or run brand-analyzer first. NEVER leave as "No Brand" if a brand is known |
| `--prompt-profile` | ✅ ALWAYS | Choose based on campaign objective |
| `--aspect-ratio` | Default: 4:5 | Change if needed for platform |
| `--model` | 🔶 OPTIONAL | Model/talent face. Ads with talent perform much better. Empty = product-only ad (no person). When used, pick from `~/clawd/models-catalog/catalog/images/` (114 models available) |
| `--logo` | 🔶 OPTIONAL | Try to find it. Use if good quality & easy to get. Skip if low-res or hard to find. Empty = bypassed |
| `--reference` | 🔶 OPTIONAL (off) | Only when user explicitly asks to clone a reference ad. Empty = bypassed |
| `--creative-brief` | 🔶 ON-DEMAND | Only when user gives explicit creative direction. Omit to let pipeline auto-generate from brand profile |
| `--language` | 🔶 ON-DEMAND | Only when user requests a specific language. Omit to use default (es) |

### 🚨 NEVER Skip These Steps:

1. **Product image** — Download the main product photo from the product URL. The scraper is fragile; always provide a product image explicitly.
2. **Brand profile** — If the brand doesn't exist in the catalog, run `brand-analyzer` skill FIRST to generate one. Never submit with "No Brand" when a brand is known.
3. **Brand logo** — TRY to find it (Clearbit, logo.dev, brand website). Use if good quality. If not found or low-res, skip it — the variable accepts empty string (bypassed server-side).
4. **Reference** — Do NOT search for references by default. Only provide when the user explicitly asks to clone a specific ad or says "find a good ad to clone".

---

## Auto-Preparation Workflow

When the user asks to generate an ad:

```
1. User provides: product URL + brand name + objective

2. CHECK brand profile exists:
   → ls ~/clawd/ad-ready/configs/Brands/ | grep -i "{brand}"
   → If not found: run brand-analyzer skill first

3. DOWNLOAD product image:
   → Visit the product URL or fetch the page
   → Find and download the main product image
   → Save to /tmp/ad-ready-product.jpg

4. DOWNLOAD brand logo:
   → Search "{brand name} logo PNG" or fetch from brand website
   → Download clean logo image
   → Save to /tmp/ad-ready-logo.png

5. SELECT prompt profile based on objective:
   → 🎨 Morfeo_Creative: DEFAULT — cinematic, narrative-rich, slightly surreal. Best visuals.
   → Awareness: brand discovery, dynamic scenes, world-building, scroll-stoppers
   → Interest: sustained attention, micro-world hinting at use-case
   → Consideration: feature communication, proof cues, informative
   → Evaluation: trust, authority, reviews, certifications
   → Conversion: ⚠️ MINIMAL by design — clean, CTA-dominant, white backgrounds
   → Retention: post-purchase confidence, onboarding
   → Loyalty: editorial, lifestyle, emotional bond
   → Advocacy: share-worthy, community, belonging

   DEFAULT SELECTION LOGIC:
   - Generic "generate an ad" → Morfeo_Creative (09)
   - "awareness" / "brand discovery" → Awareness (01)
   - "conversion" / "buy now" / CTA-focused → Conversion (05)
   - "creative" / "original" / "surreal" → Morfeo_Creative (09)
   - "lifestyle" / "editorial" → Loyalty (07)
   - When in doubt → Morfeo_Creative (09), NOT Conversion

5b. SELECT MODEL (optional):
   → If user wants a person in the ad: pick from ~/clawd/models-catalog/catalog/images/model_XX.jpg (114 available)
   → If user wants product-only ad (no person): leave --model empty
   → If user doesn't specify: ASK if they want a model or product-only
   → Catalog preview: catalog.json at ~/clawd/models-catalog/catalog/catalog.json

6. RUN the generation with ALL inputs filled
```

---

## Usage

### Full command (recommended):
```bash
COMFY_DEPLOY_API_KEY="$KEY" uv run {baseDir}/scripts/generate.py \
  --product-url "https://shop.example.com/product" \
  --product-image "/tmp/product-photo.jpg" \
  --logo "/tmp/brand-logo.png" \
  --model "models-catalog/catalog/images/model_15.jpg" \
  --brand-profile "Nike" \
  --prompt-profile "Master_prompt_05_Conversion" \
  --aspect-ratio "4:5" \
  --output "ad-output.png"
```

### With reference (only when explicitly requested):
```bash
COMFY_DEPLOY_API_KEY="$KEY" uv run {baseDir}/scripts/generate.py \
  --product-url "https://shop.example.com/product" \
  --product-image "/tmp/product-photo.jpg" \
  --reference "/tmp/reference-ad.jpg" \
  --brand-profile "Nike" \
  --prompt-profile "Master_prompt_01_Awareness" \
  --output "ad-output.png"
```

### Auto-fetch mode (downloads product image and logo automatically):
```bash
COMFY_DEPLOY_API_KEY="$KEY" uv run {baseDir}/scripts/generate.py \
  --product-url "https://shop.example.com/product" \
  --brand-profile "Nike" \
  --prompt-profile "Master_prompt_05_Conversion" \
  --auto-fetch \
  --output "ad-output.png"
```

### List available brands:
```bash
uv run {baseDir}/scripts/generate.py --list-brands
```

---

## API Details

**Endpoint:** `https://api.comfydeploy.com/api/run/deployment/queue`
**Deployment ID:** `e37318e6-ef21-4aab-bc90-8fb29624cd15`

### ComfyDeploy Input Variables

| Variable | Type | Description |
|----------|------|-------------|
| `product_url` | string | Product page URL to scrape |
| `producto` | image URL | Product image (uploaded to ComfyDeploy) |
| `model` | image URL | Model/talent face reference. **OPTIONAL** — empty = product-only ad without a person. When used, select from models catalog (`~/clawd/models-catalog/catalog/images/model_XX.jpg`, 114 available) |
| `referencia` | image URL | Style reference ad — OPTIONAL, empty = bypassed. Only when user asks to clone a reference |
| `marca` | image URL | Brand logo — OPTIONAL, empty = bypassed. Use if found easily in good quality |
| `brand_profile` | enum | Brand name from catalog (70+ brands) |
| `prompt_profile` | enum | Funnel stage master prompt |
| `aspect_ratio` | enum | Output format (1:1, 4:5, 5:4, 9:16, etc.) |
| `language` | string | **ON-DEMAND ONLY.** Output language for ad copy/CTA. Default: `es`. Only send when the user explicitly requests a different language. Otherwise, DO NOT include this parameter — let the pipeline use its default. |
| `creative_brief` | string | **ON-DEMAND ONLY.** Free-text creative direction override. Only use when the user explicitly asks for a specific creative direction, scene, mood, or concept. Otherwise, DO NOT include this parameter — let the pipeline generate its own brief from the Brand Identity profile automatically. |

---

## Funnel Stages — Strategic Detail

### 01 — Awareness
**Goal:** Scroll-stop, curiosity, brand introduction
**Reject:** Generic "product on table" concepts
**Strategy:** Dynamic camera angles, world-building environments, high-concept creativity
**CTA:** Soft or optional
**Visual Hierarchy:** Talent → Product → Optional CTA

### 02 — Interest
**Goal:** Sustained attention, introduce value proposition
**Reject:** Abstract visuals that hide the product
**Strategy:** One clear visual idea, believable micro-world hinting at use-case
**CTA:** Learn More, Discover, See Details
**Visual Hierarchy:** Talent → Product → Headline → CTA

### 03 — Consideration
**Goal:** Informed evaluation, reduce uncertainty
**Reject:** Pure mood storytelling, vague emotional content
**Strategy:** Communicate WHAT product does, ONE primary differentiator, ONE proof cue
**CTA:** Compare, See Details, Explore
**Visual Hierarchy:** Talent → Product → Key Benefit → Proof Cue → CTA
**New:** Adds Brand Identity Manifest to Blueprint JSON

### 04 — Evaluation
**Goal:** Validate purchase decision, proof & trust
**Reject:** Pure mood, unsupportable claims, visual clutter
**Strategy:** One trust anchor (quality/legitimacy/authority), one proof cue (reviews/certification)
**CTA:** See Reviews, Verified Quality, Learn More
**Visual Hierarchy:** Trust Anchor → Proof Cue → Product → Talent → CTA

### 05 — Conversion
**Goal:** Trigger decisive action, remove friction
**Reject:** New hesitation-inducing info, complex compositions
**Strategy:** One hero (product), one action, optional micro-reassurance
**CTA:** Buy Now, Get Yours, Complete Order (PRIMARY visual element)
**Visual Hierarchy:** Product → CTA → Optional Reassurance → Brand → Talent

### 06 — Retention
**Goal:** Post-purchase confidence, reduce churn
**Reject:** Hard-sell, urgency, price talk
**Strategy:** "You made the right choice" + "Here is the next step"
**CTA:** Start, Set Up, Learn, Track (guidance, not purchase)
**Visual Hierarchy:** Confirmation → Next Step → Product → Talent

### 07 — Loyalty
**Goal:** Strengthen emotional bond over time
**Reject:** Sales layouts, instructional tone, aggressive CTAs
**Strategy:** "This brand is part of who you are" — habitual engagement
**CTA:** Optional: Explore, Be Part Of, Continue
**Visual Hierarchy:** Brand World/Mood → Talent (identity mirror) → Product → Brand

### 08 — Advocacy
**Goal:** Turn customers into voluntary brand ambassadors
**Reject:** Sales language, instructional tone, forced testimonials
**Strategy:** Signal belonging, create share-worthy imagery, enable organic sharing
**CTA:** Optional or absent: Join the Movement, Part of Us
**Visual Hierarchy:** Mood → Talent (identity proxy) → Product (symbol) → Brand

### 09 — Morfeo Creative 🎨 (DEFAULT)
**Goal:** Maximum visual impact, narrative-rich, cinematic quality
**Reject:** White backgrounds, studio shots, "product on table", generic poses, sterile compositions
**Strategy:** Build immersive WORLDS, not backgrounds. Talent is a CHARACTER with emotion and action. Subtle surreal/magical elements elevate the mundane. Think movie stills + magical realism + high fashion.
**CTA:** Present but integrated into scene aesthetics
**Visual Hierarchy:** Scene → Talent (as character) → Product (organic in scene) → CTA
**Creative Philosophy:**
- NEVER a white background or studio
- Every image has depth (foreground/midground/background layers)
- Lighting is narrative (golden hour, practicals, colored atmosphere)
- One subtle surreal element per scene (impossible beauty, dream-logic detail)
- Wardrobe is costume design, not "simple clothes"
- Camera has personality (specific film stocks, intentional imperfections)

---

## Creating New Ad Types

To create a new funnel stage or specialized ad type:

1. **Copy** the closest existing Master Prompt from `{baseDir}/configs/Product_to_Ads/`
2. **Redefine ROUND 1** with the new strategic objective
3. **Adjust ROUND 2** UI hierarchy accordingly
4. **Shift** talent/product narrative roles
5. **Modify** CTA philosophy and copy voice
6. **Keep** the JSON output structure identical for pipeline compatibility
7. **Maintain** the Fidelity Lock (ROUND 0) — product and talent are always immutable
8. **Save** as `Master_prompt_XX_NewStage.json` — the node auto-discovers new profiles

### Key Evolution Pattern Across Stages:

| Aspect | Early (01-02) | Mid (03-05) | Late (06-08) | Morfeo (09) |
|--------|--------------|-------------|--------------|-------------|
| Talent role | Attention anchor | Credibility anchor | Identity mirror | Character in story |
| Product role | Secondary hero | Evaluation hero | Familiar symbol | Organic in world |
| CTA | Soft/exploratory | Proof-led → Decisive | Guidance → Optional | Integrated/aesthetic |
| Copy voice | Intriguing | Clarity, proof, action | Supportive → Proud | Evocative/poetic |
| Visual density | High-concept | Structured, scannable | Editorial, spacious | Cinematic/layered |
| Environment | World-building | Context-rich | Lifestyle | Immersive + surreal |
| Environment | World-building | Context-rich | Lifestyle, intimate |

---

## Image Input Types

### Binding Images (strict fidelity — immutable)
- **talent**: Face/body locked, no deviation in facial structure, ethnicity, proportions
- **product_1-4**: Shape, label text, material, proportions preserved 1:1
- **brand_logo**: UI/button style derived from logo geometry

### Soft References (optional, off by default)
Reference image input (`referencia`) is optional. When provided, it's analyzed for:
- **POSE_REF** → Body position, limbs, weight, gaze, micro-gestures
- **PHOTO_STYLE_REF** → Camera, lens, lighting, grading, grain
- **LOCATION_REF** → Setting, materials, colors, mood

When empty (default), creative direction comes from Brand Identity + Campaign Brief alone.

---

## Brand Profiles

### Catalog (70+ brands):
```bash
ls ~/clawd/ad-ready/configs/Brands/*.json | sed 's/.*\///' | sed 's/\.json//'
```

### Creating new brand profiles:
Use the `brand-analyzer` skill:
```bash
GEMINI_API_KEY="$KEY" uv run ~/.clawdbot/skills/brand-analyzer/scripts/analyze.py \
  --brand "Brand Name" --auto-save
```

The Brand Analyzer uses a 3-phase methodology:
1. **Phase 1:** Official research via Google Search (canonical data: name, founding, positioning, vision, mission, tagline)
2. **Phase 1.1:** Independent campaign research (10+ distinct campaigns via Google Images/Pinterest)
3. **Phase 2-3:** Visual analysis → JSON profile following the standard template

Output covers: brand_info, brand_values, target_audience, tone_of_voice, visual_identity, photography, campaign_guidelines, brand_behavior, channel_expression, compliance.

---

## Aspect Ratios

| Ratio | Use Case |
|-------|----------|
| `4:5` | **Default.** Instagram feed, Facebook |
| `9:16` | Stories, Reels, TikTok |
| `1:1` | Square posts |
| `16:9` | YouTube, landscape banners |
| `5:4` | Alternative landscape |
| `2:3` | Pinterest |
| `3:4` | Portrait |

---

## Config Files Reference

The skill includes reference copies of all pipeline configuration files:

```
{baseDir}/configs/
├── Brief_Generator/
│   └── brief_prompt.json              # 10-point campaign brief framework
├── Product_to_Ads/
│   ├── Master_prompt_01_Awareness.json
│   ├── Master_prompt_02_Interest.json
│   ├── Master_prompt_03_Consideration.json
│   ├── Master_prompt_04_Evaluation.json
│   ├── Master_prompt_05_Conversion.json
│   ├── Master_prompt_06_Retention.json
│   ├── Master_prompt_07_Loyalty.json
│   ├── Master_prompt_08_Advocacy.json
│   └── Master_prompt_09_Morfeo_Creative.json  # 🎨 DEFAULT — cinematic, surreal, narrative
└── Reference_Analyzer/
    └── reference_analysis_prompt.txt   # Pose/style/location analysis prompt
```

These configs are the canonical reference for the pipeline's behavior. The actual live configs are stored in the ComfyUI deployment at `ads_SV/configs/`.

---

## Known Limitations

1. **Product image scraping is fragile** — always provide product images manually
2. **Some websites block scraping** — provide product data manually when scraping fails
3. **Gemini hallucinations** — occasional issues in complex reasoning steps
4. **No brief editing** — brief is generated automatically; manual override not yet supported
5. **Logo & reference are optional** — both use server-side bypass; empty string = not used. Logo: use if good quality. Reference: only on explicit request

---

## Ad-Ready vs Morpheus

| Feature | Ad-Ready | Morpheus |
|---------|----------|----------|
| Input | Product URL (auto-scrapes) | Manual product image |
| Brand intelligence | 70+ brand profiles | None |
| Funnel targeting | 8 funnel stages | None |
| Brief generation | Auto (10-point creative direction) | None |
| Creative direction | Objective-driven (brief → blueprint) | Pack-based (camera, lens, lighting) |
| Best for | Product advertising campaigns | Fashion/lifestyle editorial photography |
| Control level | High-level (strategy-first) | Granular (every visual parameter) |

---

## API Key

Uses ComfyDeploy API key. Set via `COMFY_DEPLOY_API_KEY` environment variable.

## Source Repository

- GitHub: [PauldeLavallaz/ads_SV](https://github.com/PauldeLavallaz/ads_SV)
- Architecture: ComfyUI custom node package with 3 nodes:
  - `ProductToAds_Manual` — Full manual control, single format
  - `ProductToAds_Auto` — Auto-downloads images, generates 4 formats
  - `BrandIdentityAnalyzer` — Analyzes brands via Gemini + Google Search

---

## 中文说明

# Ad-Ready：AI 广告图像生成器

通过 ComfyDeploy 上的 4 阶段 AI 流水线，从产品 URL 生成专业广告图像。

**来源：** [github.com/PauldeLavallaz/ads_SV](https://github.com/PauldeLavallaz/ads_SV)

---

## 流水线架构

该流水线作为部署在 ComfyDeploy 上的 ComfyUI 自定义节点运行。单个 `ProductToAds_Manual` 节点在内部执行 4 个阶段：

```
┌─────────────────────────────────────────────────────────────┐
│                  ProductToAds_Manual Node                     │
│                                                             │
│  PHASE 1: Product Scraping (Gemini Flash)                   │
│  ─────────────────────────────────────────                   │
│  Scrapes product URL → extracts title, description,         │
│  features, price, materials, image URLs                      │
│  Also scrapes HTML for high-res product images (≥1000px)    │
│                                                             │
│  PHASE 2: Campaign Brief Generation (Gemini Flash)          │
│  ────────────────────────────────────────────────            │
│  Brand Identity + Product Data + References →                │
│  10-point Campaign Brief (creative direction)                │
│                                                             │
│  PHASE 3: Blueprint Generation (Gemini Flash)               │
│  ──────────────────────────────────────────────              │
│  Master Prompt (funnel stage) + Brief + Keywords →           │
│  Production-Ready JSON Blueprint                             │
│                                                             │
│  PHASE 4: Image Generation (Nano Banana Pro / Imagen 3)     │
│  ──────────────────────────────────────────────────          │
│  Blueprint + all reference images → final ad image           │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### 阶段 2：营销 Brief（创意大脑）

Brief 生成器是最关键的中间步骤。它扮演"资深艺术总监"的角色，使用一个 10 要点框架将原始数据转化为可执行的创意方向：

1. **战略目标** — 该营销活动存在的原因（认知/定位/上市）
2. **核心信息** — 无需文字即可感知的一个理念
3. **视觉语气** — 风格基调：平静/活力/亲密/宏大
4. **产品角色** — 主角 vs 共同主角 vs 隐性存在
5. **视觉语言与品牌一致性** — 不可妥协的品牌准则
6. **摄影师与器材** — 将摄影作为概念，而非执行
7. **扩展艺术指导** — 造型、选角、姿势、发型/妆容、版式
8. **环境与情境** — 在何处、为何（概念性的，绝非装饰性的）
9. **质感、材质与产品渲染** — 表面如何被感知
10. **最终图像签名** — 成品质感、颗粒、时代定位

没有 brief，主提示词（Master Prompt）就必须猜测创意策略。有了它，主提示词只需执行。

Brief 提示词模板包含在 `{baseDir}/configs/Brief_Generator/brief_prompt.json`。

### 阶段 3：主提示词（8 个漏斗阶段）

每个漏斗阶段都有一个专门的主提示词，用于生成生产就绪的 JSON 蓝图。它们都共享相同的内部模拟：

- **ROUND -1：品牌身份取证**（阶段 03+）— 统一品牌风格清单
- **ROUND 0：保真锁定** — 产品几何形状与代言人身份不可变更
- **ROUND 1：阶段策略** — 针对漏斗位置的具体战略方法
- **ROUND 2：平面设计** — UI、排版、CTA 工程

蓝图 JSON 涵盖：场景制作、代言人锁定、相机视角、主体动作/姿势/服装、灯光、产品约束、版式架构、排版、CTA 工程以及品牌资产摆放。

主提示词文件包含在 `{baseDir}/configs/Product_to_Ads/`。

### 参考图分析器

参考图像（`referencia`）是**可选的**且**默认关闭**。流水线会根据品牌身份 + 营销 Brief 在内部生成创意方向。仅在用户明确要求克隆某个特定广告的风格时才使用参考图。

使用时，参考图会被分析以提取姿势、摄影风格和场地线索。

---

## ⚠️ 关键：必填输入清单

在运行任何广告生成之前，请确保提供以下内容：

| 输入 | 是否必填？ | 如何获取 |
|-------|-----------|---------------|
| `--product-url` | ✅ 始终 | 用户提供产品页面 URL |
| `--product-image` | ✅ 始终 | 从产品页面下载，或由用户提供 |
| `--brand-profile` | ✅ 绝不留空 | 从目录中选择或先运行 brand-analyzer。已知品牌时绝不留为 "No Brand" |
| `--prompt-profile` | ✅ 始终 | 根据营销目标选择 |
| `--aspect-ratio` | 默认：4:5 | 如平台需要可更改 |
| `--model` | 🔶 可选 | 模特/代言人面孔。带代言人的广告效果好得多。留空 = 仅产品广告（无人物）。使用时从 `~/clawd/models-catalog/catalog/images/` 中选择（114 个模特可用） |
| `--logo` | 🔶 可选 | 尽量寻找。质量好且易获取时使用。低分辨率或难找时跳过。留空 = 绕过 |
| `--reference` | 🔶 可选（关闭） | 仅当用户明确要求克隆某参考广告时使用。留空 = 绕过 |
| `--creative-brief` | 🔶 按需 | 仅当用户给出明确创意方向时使用。省略则让流水线根据品牌资料自动生成 |
| `--language` | 🔶 按需 | 仅当用户请求特定语言时使用。省略则使用默认（es） |

### 🚨 绝不跳过这些步骤：

1. **产品图像** — 从产品 URL 下载主产品照片。抓取器很脆弱；始终显式提供产品图像。
2. **品牌资料** — 如果品牌不在目录中，先运行 `brand-analyzer` 技能生成一个。已知品牌时绝不以 "No Brand" 提交。
3. **品牌徽标** — 尝试寻找（Clearbit、logo.dev、品牌官网）。质量好则使用。若找不到或低分辨率，则跳过——该变量接受空字符串（服务端绕过）。
4. **参考图** — 默认不要搜索参考图。仅当用户明确要求克隆某个特定广告或说"找个好广告来克隆"时才提供。

---

## 自动准备工作流

当用户请求生成广告时：

```
1. User provides: product URL + brand name + objective

2. CHECK brand profile exists:
   → ls ~/clawd/ad-ready/configs/Brands/ | grep -i "{brand}"
   → If not found: run brand-analyzer skill first

3. DOWNLOAD product image:
   → Visit the product URL or fetch the page
   → Find and download the main product image
   → Save to /tmp/ad-ready-product.jpg

4. DOWNLOAD brand logo:
   → Search "{brand name} logo PNG" or fetch from brand website
   → Download clean logo image
   → Save to /tmp/ad-ready-logo.png

5. SELECT prompt profile based on objective:
   → 🎨 Morfeo_Creative: DEFAULT — cinematic, narrative-rich, slightly surreal. Best visuals.
   → Awareness: brand discovery, dynamic scenes, world-building, scroll-stoppers
   → Interest: sustained attention, micro-world hinting at use-case
   → Consideration: feature communication, proof cues, informative
   → Evaluation: trust, authority, reviews, certifications
   → Conversion: ⚠️ MINIMAL by design — clean, CTA-dominant, white backgrounds
   → Retention: post-purchase confidence, onboarding
   → Loyalty: editorial, lifestyle, emotional bond
   → Advocacy: share-worthy, community, belonging

   DEFAULT SELECTION LOGIC:
   - Generic "generate an ad" → Morfeo_Creative (09)
   - "awareness" / "brand discovery" → Awareness (01)
   - "conversion" / "buy now" / CTA-focused → Conversion (05)
   - "creative" / "original" / "surreal" → Morfeo_Creative (09)
   - "lifestyle" / "editorial" → Loyalty (07)
   - When in doubt → Morfeo_Creative (09), NOT Conversion

5b. SELECT MODEL (optional):
   → If user wants a person in the ad: pick from ~/clawd/models-catalog/catalog/images/model_XX.jpg (114 available)
   → If user wants product-only ad (no person): leave --model empty
   → If user doesn't specify: ASK if they want a model or product-only
   → Catalog preview: catalog.json at ~/clawd/models-catalog/catalog/catalog.json

6. RUN the generation with ALL inputs filled
```

---

## 用法

### 完整命令（推荐）：
```bash
COMFY_DEPLOY_API_KEY="$KEY" uv run {baseDir}/scripts/generate.py \
  --product-url "https://shop.example.com/product" \
  --product-image "/tmp/product-photo.jpg" \
  --logo "/tmp/brand-logo.png" \
  --model "models-catalog/catalog/images/model_15.jpg" \
  --brand-profile "Nike" \
  --prompt-profile "Master_prompt_05_Conversion" \
  --aspect-ratio "4:5" \
  --output "ad-output.png"
```

### 带参考图（仅在明确请求时）：
```bash
COMFY_DEPLOY_API_KEY="$KEY" uv run {baseDir}/scripts/generate.py \
  --product-url "https://shop.example.com/product" \
  --product-image "/tmp/product-photo.jpg" \
  --reference "/tmp/reference-ad.jpg" \
  --brand-profile "Nike" \
  --prompt-profile "Master_prompt_01_Awareness" \
  --output "ad-output.png"
```

### 自动获取模式（自动下载产品图像和徽标）：
```bash
COMFY_DEPLOY_API_KEY="$KEY" uv run {baseDir}/scripts/generate.py \
  --product-url "https://shop.example.com/product" \
  --brand-profile "Nike" \
  --prompt-profile "Master_prompt_05_Conversion" \
  --auto-fetch \
  --output "ad-output.png"
```

### 列出可用品牌：
```bash
uv run {baseDir}/scripts/generate.py --list-brands
```

---

## API 详情

**端点：** `https://api.comfydeploy.com/api/run/deployment/queue`
**部署 ID：** `e37318e6-ef21-4aab-bc90-8fb29624cd15`

### ComfyDeploy 输入变量

| 变量 | 类型 | 描述 |
|----------|------|-------------|
| `product_url` | string | 要抓取的产品页面 URL |
| `producto` | image URL | 产品图像（上传至 ComfyDeploy） |
| `model` | image URL | 模特/代言人面孔参考。**可选**——留空 = 无人物的仅产品广告。使用时从模特目录中选择（`~/clawd/models-catalog/catalog/images/model_XX.jpg`，114 个可用） |
| `referencia` | image URL | 风格参考广告——可选，留空 = 绕过。仅当用户要求克隆参考图时使用 |
| `marca` | image URL | 品牌徽标——可选，留空 = 绕过。若易于以良好质量找到则使用 |
| `brand_profile` | enum | 来自目录的品牌名称（70+ 品牌） |
| `prompt_profile` | enum | 漏斗阶段主提示词 |
| `aspect_ratio` | enum | 输出格式（1:1、4:5、5:4、9:16 等） |
| `language` | string | **仅按需。** 广告文案/CTA 的输出语言。默认：`es`。仅当用户明确请求不同语言时发送。否则请勿包含此参数——让流水线使用其默认值。 |
| `creative_brief` | string | **仅按需。** 自由文本创意方向覆盖。仅当用户明确要求特定创意方向、场景、氛围或概念时使用。否则请勿包含此参数——让流水线根据品牌身份资料自动生成自己的 brief。 |

---

## 漏斗阶段 — 战略细节

### 01 — 认知（Awareness）
**目标：** 停止滚动、激发好奇、品牌引入
**拒绝：** 通用的"产品放在桌上"概念
**策略：** 动态相机角度、世界构建式环境、高概念创意
**CTA：** 柔和或可选
**视觉层次：** 代言人 → 产品 → 可选 CTA

### 02 — 兴趣（Interest）
**目标：** 持续吸引注意力、引入价值主张
**拒绝：** 掩盖产品的抽象视觉
**策略：** 一个清晰的视觉理念、暗示使用场景的可信微世界
**CTA：** Learn More、Discover、See Details
**视觉层次：** 代言人 → 产品 → 标题 → CTA

### 03 — 考虑（Consideration）
**目标：** 知情评估、减少不确定性
**拒绝：** 纯氛围叙事、模糊的情感内容
**策略：** 传达产品能做什么、一个主要差异化点、一个证明线索
**CTA：** Compare、See Details、Explore
**视觉层次：** 代言人 → 产品 → 核心利益 → 证明线索 → CTA
**新增：** 在蓝图 JSON 中加入品牌身份清单

### 04 — 评估（Evaluation）
**目标：** 验证购买决策、证明与信任
**拒绝：** 纯氛围、无法支撑的主张、视觉杂乱
**策略：** 一个信任锚点（质量/合法性/权威）、一个证明线索（评价/认证）
**CTA：** See Reviews、Verified Quality、Learn More
**视觉层次：** 信任锚点 → 证明线索 → 产品 → 代言人 → CTA

### 05 — 转化（Conversion）
**目标：** 触发决定性行动、消除阻力
**拒绝：** 引发新犹豫的信息、复杂的构图
**策略：** 一个主角（产品）、一个动作、可选的微量安抚
**CTA：** Buy Now、Get Yours、Complete Order（主要视觉元素）
**视觉层次：** 产品 → CTA → 可选安抚 → 品牌 → 代言人

### 06 — 留存（Retention）
**目标：** 购后信心、降低流失
**拒绝：** 硬性推销、紧迫感、谈价格
**策略：** "你做了正确的选择" + "这是下一步"
**CTA：** Start、Set Up、Learn、Track（引导，而非购买）
**视觉层次：** 确认 → 下一步 → 产品 → 代言人

### 07 — 忠诚（Loyalty）
**目标：** 长期强化情感纽带
**拒绝：** 销售版式、说教语气、激进 CTA
**策略：** "这个品牌是你身份的一部分"——习惯性互动
**CTA：** 可选：Explore、Be Part Of、Continue
**视觉层次：** 品牌世界/氛围 → 代言人（身份镜像）→ 产品 → 品牌

### 08 — 倡导（Advocacy）
**目标：** 把客户变成自愿的品牌大使
**拒绝：** 销售语言、说教语气、强行见证
**策略：** 传达归属感、创造值得分享的图像、促成自然分享
**CTA：** 可选或省略：Join the Movement、Part of Us
**视觉层次：** 氛围 → 代言人（身份代理）→ 产品（象征）→ 品牌

### 09 — Morfeo Creative 🎨（默认）
**目标：** 最大视觉冲击、叙事丰富、电影级质感
**拒绝：** 白色背景、影棚拍摄、"产品放在桌上"、通用姿势、无菌构图
**策略：** 构建沉浸式世界，而非背景。代言人是有情感和动作的角色。微妙的超现实/魔幻元素提升平凡。可联想电影定格画面 + 魔幻现实主义 + 高级时装。
**CTA：** 存在但融入场景美学
**视觉层次：** 场景 → 代言人（作为角色）→ 产品（场景中自然融入）→ CTA
**创意哲学：**
- 绝不使用白色背景或影棚
- 每张图都有纵深（前景/中景/背景分层）
- 灯光是叙事性的（黄金时刻、实景光源、彩色氛围）
- 每个场景一个微妙的超现实元素（不可能的美、梦境逻辑细节）
- 服装是戏服设计，而非"简单的衣服"
- 相机有个性（特定胶片、有意为之的瑕疵）

---

## 创建新广告类型

要创建新的漏斗阶段或专门的广告类型：

1. **复制** `{baseDir}/configs/Product_to_Ads/` 中最接近的现有主提示词
2. **重新定义 ROUND 1** 的新战略目标
3. **相应调整 ROUND 2** 的 UI 层次
4. **转换** 代言人/产品的叙事角色
5. **修改** CTA 哲学和文案语气
6. **保持** JSON 输出结构相同，以兼容流水线
7. **维持** 保真锁定（ROUND 0）——产品与代言人始终不可变更
8. **保存** 为 `Master_prompt_XX_NewStage.json`——节点会自动发现新配置

### 各阶段的关键演进模式：

| 方面 | 早期（01-02） | 中期（03-05） | 后期（06-08） | Morfeo（09） |
|--------|--------------|-------------|--------------|-------------|
| 代言人角色 | 注意力锚点 | 可信度锚点 | 身份镜像 | 故事中的角色 |
| 产品角色 | 次要主角 | 评估主角 | 熟悉的象征 | 世界中自然融入 |
| CTA | 柔和/探索性 | 证明导向 → 决定性 | 引导 → 可选 | 融入/美学 |
| 文案语气 | 引人入胜 | 清晰、证明、行动 | 支持性 → 自豪 | 唤起情感/诗意 |
| 视觉密度 | 高概念 | 结构化、易扫读 | 编辑式、留白 | 电影感/分层 |
| 环境 | 世界构建 | 情境丰富 | 生活方式 | 沉浸 + 超现实 |
| 环境 | 世界构建 | 情境丰富 | 生活方式、亲密 |

---

## 图像输入类型

### 绑定图像（严格保真——不可变更）
- **talent**：面部/身体锁定，面部结构、种族、比例不得偏离
- **product_1-4**：形状、标签文字、材质、比例 1:1 保留
- **brand_logo**：UI/按钮风格源自徽标几何形状

### 软参考（可选，默认关闭）
参考图像输入（`referencia`）是可选的。提供时，会被分析以提取：
- **POSE_REF** → 身体位置、四肢、重心、目光、微动作
- **PHOTO_STYLE_REF** → 相机、镜头、灯光、调色、颗粒
- **LOCATION_REF** → 场景、材质、色彩、氛围

留空（默认）时，创意方向仅来自品牌身份 + 营销 Brief。

---

## 品牌资料

### 目录（70+ 品牌）：
```bash
ls ~/clawd/ad-ready/configs/Brands/*.json | sed 's/.*\///' | sed 's/\.json//'
```

### 创建新品牌资料：
使用 `brand-analyzer` 技能：
```bash
GEMINI_API_KEY="$KEY" uv run ~/.clawdbot/skills/brand-analyzer/scripts/analyze.py \
  --brand "Brand Name" --auto-save
```

品牌分析器使用 3 阶段方法论：
1. **阶段 1：** 通过 Google 搜索进行官方研究（权威数据：名称、创立、定位、愿景、使命、标语）
2. **阶段 1.1：** 独立的营销活动研究（通过 Google 图片/Pinterest 获取 10+ 个不同营销活动）
3. **阶段 2-3：** 视觉分析 → 遵循标准模板的 JSON 资料

输出涵盖：brand_info、brand_values、target_audience、tone_of_voice、visual_identity、photography、campaign_guidelines、brand_behavior、channel_expression、compliance。

---

## 宽高比

| 比例 | 使用场景 |
|-------|----------|
| `4:5` | **默认。** Instagram 信息流、Facebook |
| `9:16` | Stories、Reels、TikTok |
| `1:1` | 方形帖子 |
| `16:9` | YouTube、横向横幅 |
| `5:4` | 替代横向 |
| `2:3` | Pinterest |
| `3:4` | 竖向 |

---

## 配置文件参考

该技能包含所有流水线配置文件的参考副本：

```
{baseDir}/configs/
├── Brief_Generator/
│   └── brief_prompt.json              # 10-point campaign brief framework
├── Product_to_Ads/
│   ├── Master_prompt_01_Awareness.json
│   ├── Master_prompt_02_Interest.json
│   ├── Master_prompt_03_Consideration.json
│   ├── Master_prompt_04_Evaluation.json
│   ├── Master_prompt_05_Conversion.json
│   ├── Master_prompt_06_Retention.json
│   ├── Master_prompt_07_Loyalty.json
│   ├── Master_prompt_08_Advocacy.json
│   └── Master_prompt_09_Morfeo_Creative.json  # 🎨 DEFAULT — cinematic, surreal, narrative
└── Reference_Analyzer/
    └── reference_analysis_prompt.txt   # Pose/style/location analysis prompt
```

这些配置是流水线行为的权威参考。实际运行中的配置存储在 ComfyUI 部署的 `ads_SV/configs/` 中。

---

## 已知限制

1. **产品图像抓取很脆弱** — 始终手动提供产品图像
2. **某些网站阻止抓取** — 抓取失败时手动提供产品数据
3. **Gemini 幻觉** — 复杂推理步骤中偶尔出现问题
4. **无 brief 编辑** — brief 自动生成；尚不支持手动覆盖
5. **徽标与参考图可选** — 两者均使用服务端绕过；空字符串 = 不使用。徽标：质量好则用。参考图：仅在明确请求时

---

## Ad-Ready 对比 Morpheus

| 特性 | Ad-Ready | Morpheus |
|---------|----------|----------|
| 输入 | 产品 URL（自动抓取） | 手动产品图像 |
| 品牌智能 | 70+ 品牌资料 | 无 |
| 漏斗定向 | 8 个漏斗阶段 | 无 |
| Brief 生成 | 自动（10 要点创意方向） | 无 |
| 创意方向 | 目标驱动（brief → 蓝图） | 基于包（相机、镜头、灯光） |
| 最适合 | 产品广告营销 | 时尚/生活方式编辑摄影 |
| 控制级别 | 高层（策略优先） | 细粒度（每个视觉参数） |

---

## API 密钥

使用 ComfyDeploy API 密钥。通过 `COMFY_DEPLOY_API_KEY` 环境变量设置。

## 源代码仓库

- GitHub：[PauldeLavallaz/ads_SV](https://github.com/PauldeLavallaz/ads_SV)
- 架构：包含 3 个节点的 ComfyUI 自定义节点包：
  - `ProductToAds_Manual` — 完全手动控制，单一格式
  - `ProductToAds_Auto` — 自动下载图像，生成 4 种格式
  - `BrandIdentityAnalyzer` — 通过 Gemini + Google 搜索分析品牌
