---
name: ad-ready
description: |
  根据产品 URL + 品牌档案自动生成广告图片。
  
  ✅ 适用场景：
  - 用户提供了产品 URL（电商链接）
  - 需要自动抓取产品 + 生成图片
  - 有可应用的品牌档案（提供 70+ 品牌）
  - 需要按漏斗阶段定向（认知/考虑/转化）
  - 希望 AI 根据品牌自动选择模特、场景、灯光
  
  ❌ 不适用场景：
  - 用户提供本地产品图片文件 → 使用 morpheus-fashion-design
  - 图片中不需要人物 → 使用 nano-banana-pro
  - 想手动控制模特、场景、素材包 → 使用 morpheus-fashion-design
  - 已有主图，需要生成变体 → 使用 multishot-ugc
  - 需要视频输出 → 生成图片后使用 veed-ugc
  
  输入：产品 URL + 品牌名称（可选）+ 漏斗阶段（可选）
  输出：包含产品 + 模特的 PNG 广告图片
description_en: "Automatically generate ad images from a product URL plus a brand profile. ✅ When to use: - The user provides a product URL (e-commerce link) - You need to automatically scrape the product and generate images - A brand profile is available to apply (70+ brands provided) - You need targeting by funnel stage (awareness/consideration/conversion) - You want AI to auto-select models, scenes, and lighting based on the brand ❌ When not to use: - The user provides a local product image file → use morpheus-fashion-design - No people needed in the image → use nano-banana-pro - You want manual control over models, scenes, and asset packs → use morpheus-fashion-design - A hero image already exists and you need variants → use multishot-ugc - You need video output → generate images first, then use veed-ugc Input: product URL + brand name (optional) + funnel stage (optional) Output: PNG ad image containing the product and a model"
description_ar: "ينشئ صوراً إعلانية تلقائياً من رابط المنتج + ملف العلامة التجارية. ✅ حالات الاستخدام: - قدّم المستخدم رابط منتج (رابط تجارة إلكترونية) - الحاجة إلى جلب المنتج تلقائياً + إنشاء الصور - وجود ملف علامة تجارية قابل للتطبيق (يتوفر أكثر من 70 علامة) - الحاجة إلى استهداف حسب مرحلة القمع (الوعي/التفكير/التحويل) - الرغبة في أن يختار الذكاء الاصطناعي العارضين والمشاهد والإضاءة تلقائياً حسب العلامة ❌ حالات غير مناسبة: - قدّم المستخدم ملف صورة منتج محلياً → استخدم morpheus-fashion-design - لا حاجة إلى أشخاص في الصورة → استخدم nano-banana-pro - الرغبة في التحكم اليدوي بالعارضين والمشاهد وحزم المواد → استخدم morpheus-fashion-design - وجود صورة رئيسية بالفعل والحاجة إلى إنشاء نسخ مختلفة → استخدم multishot-ugc - الحاجة إلى مخرجات فيديو → استخدم veed-ugc بعد إنشاء الصور المدخلات: رابط المنتج + اسم العلامة التجارية (اختياري) + مرحلة القمع (اختياري) المخرجات: صورة إعلانية PNG تتضمن المنتج + العارض"
description_ms: "Jana imej iklan secara automatik berdasarkan URL produk + profil jenama. ✅ Sesuai digunakan apabila: - Pengguna memberikan URL produk (pautan e-dagang) - Perlu mengekstrak produk secara automatik + menjana imej - Ada profil jenama yang boleh digunakan (menyediakan 70+ jenama) - Perlu penyasaran mengikut peringkat funnel (kesedaran/pertimbangan/penukaran) - Mahu AI memilih model, senario dan pencahayaan secara automatik mengikut jenama ❌ Tidak sesuai apabila: - Pengguna memberikan fail imej produk tempatan → gunakan morpheus-fashion-design - Imej tidak memerlukan figura manusia → gunakan nano-banana-pro - Mahu mengawal model, senario dan pek bahan secara manual → gunakan morpheus-fashion-design - Sudah ada imej utama, perlu menjana variasi → gunakan multishot-ugc - Perlu output video → gunakan veed-ugc selepas menjana imej Input: URL produk + nama jenama (pilihan) + peringkat funnel (pilihan) Output: imej iklan PNG yang mengandungi produk + model"
description_vi: "Tự động tạo ảnh quảng cáo từ URL sản phẩm + hồ sơ thương hiệu. ✅ Phù hợp khi: - Người dùng cung cấp URL sản phẩm (liên kết thương mại điện tử) - Cần tự động thu thập sản phẩm + tạo ảnh - Có hồ sơ thương hiệu áp dụng được (cung cấp hơn 70 thương hiệu) - Cần nhắm mục tiêu theo giai đoạn phễu (nhận biết/cân nhắc/chuyển đổi) - Muốn AI tự chọn người mẫu, bối cảnh, ánh sáng theo thương hiệu ❌ Không phù hợp khi: - Người dùng cung cấp tệp ảnh sản phẩm cục bộ → dùng morpheus-fashion-design - Ảnh không cần người → dùng nano-banana-pro - Muốn kiểm soát thủ công người mẫu, bối cảnh, bộ tài nguyên → dùng morpheus-fashion-design - Đã có ảnh chính, cần tạo biến thể → dùng multishot-ugc - Cần đầu ra video → dùng veed-ugc sau khi tạo ảnh Đầu vào: URL sản phẩm + tên thương hiệu (tùy chọn) + giai đoạn phễu (tùy chọn) Đầu ra: ảnh quảng cáo PNG gồm sản phẩm + người mẫu"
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

# Ad-Ready：AI 广告图片生成器

通过 ComfyDeploy 上的 4 阶段 AI 流水线，从产品 URL 生成专业广告图片。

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

### 第 2 阶段：活动简报（创意大脑）

简报生成器是最关键的中间步骤。它扮演"资深艺术总监"的角色，使用 10 点框架将原始数据转化为可执行的创意方向：

1. **战略目标** — 此活动存在的原因（认知/定位/上市）
2. **核心信息** — 无需文字即可感知的单一理念
3. **视觉语气** — 基调：平静/活力/亲密/宏大
4. **产品角色** — 主角 vs 共同主角 vs 隐性存在
5. **视觉语言与品牌一致性** — 不可妥协的品牌准则
6. **摄影师与器材** — 将摄影作为概念，而非执行
7. **延展艺术指导** — 造型、选角、姿势、发型/妆容、版式
8. **环境与情境** — 在何处以及为何（概念性，绝非装饰）
9. **质感、材质与产品渲染** — 表面如何被感知
10. **最终图像签名** — 成片质感、颗粒感、时代定位

没有简报，主提示词只能猜测创意策略。有了它，主提示词只需执行。

简报提示词模板位于 `{baseDir}/configs/Brief_Generator/brief_prompt.json`。

### 第 3 阶段：主提示词（8 个漏斗阶段）

每个漏斗阶段都有一个专门的主提示词，用于生成可投产的 JSON 蓝图。它们共享相同的内部模拟：

- **ROUND -1：品牌识别取证**（stages 03+）— 统一品牌风格手册
- **ROUND 0：保真锁定** — 产品几何形态与人物身份不可变更
- **ROUND 1：阶段策略** — 针对漏斗位置的特定战略方法
- **ROUND 2：平面设计** — UI、排版、CTA 设计

蓝图 JSON 涵盖：场景制作、人物锁定、镜头视角、主体动作/姿势/服装、灯光、产品约束、版式架构、排版、CTA 设计以及品牌素材布局。

主提示词文件位于 `{baseDir}/configs/Product_to_Ads/`。

### 参考分析器

参考图片（`referencia`）是**可选的**，且**默认关闭**。流水线会从品牌识别 + 活动简报内部生成创意方向。仅当用户明确要求克隆某个特定广告的风格时才使用参考图。

使用时，会针对姿势、摄影风格和场景线索分析参考图。

---

## ⚠️ 关键：必填输入清单

在运行任何广告生成之前，请确保已提供以下内容：

| 输入 | 是否必填？ | 如何获取 |
|-------|-----------|---------------|
| `--product-url` | ✅ 始终 | 用户提供产品页面 URL |
| `--product-image` | ✅ 始终 | 从产品页面下载，或由用户提供 |
| `--brand-profile` | ✅ 绝不留空 | 从目录中选取或先运行 brand-analyzer。已知品牌时绝不留为 "No Brand" |
| `--prompt-profile` | ✅ 始终 | 根据活动目标选择 |
| `--aspect-ratio` | 默认：4:5 | 如平台需要可更改 |
| `--model` | 🔶 可选 | 模特/人物面孔。含人物的广告表现更好。留空 = 仅产品广告（无人物）。使用时从 `~/clawd/models-catalog/catalog/images/` 选取（提供 114 个模特） |
| `--logo` | 🔶 可选 | 尝试查找。质量好且容易获取时使用。低分辨率或难以找到则跳过。留空 = 绕过 |
| `--reference` | 🔶 可选（关闭） | 仅当用户明确要求克隆某个参考广告时使用。留空 = 绕过 |
| `--creative-brief` | 🔶 按需 | 仅当用户给出明确创意方向时使用。省略则让流水线根据品牌档案自动生成 |
| `--language` | 🔶 按需 | 仅当用户要求特定语言时使用。省略则使用默认（es） |

### 🚨 绝不跳过这些步骤：

1. **产品图片** — 从产品 URL 下载主产品照片。抓取器较脆弱；务必显式提供产品图片。
2. **品牌档案** — 如果目录中不存在该品牌，先运行 `brand-analyzer` 技能生成。已知品牌时绝不以 "No Brand" 提交。
3. **品牌 Logo** — 尝试查找（Clearbit、logo.dev、品牌官网）。质量好则使用。未找到或低分辨率则跳过——该变量接受空字符串（服务端绕过）。
4. **参考图** — 默认不搜索参考图。仅当用户明确要求克隆某个特定广告或说"找一个好广告来克隆"时才提供。

---

## 自动准备工作流

当用户要求生成广告时：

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

### 带参考图（仅在明确要求时）：
```bash
COMFY_DEPLOY_API_KEY="$KEY" uv run {baseDir}/scripts/generate.py \
  --product-url "https://shop.example.com/product" \
  --product-image "/tmp/product-photo.jpg" \
  --reference "/tmp/reference-ad.jpg" \
  --brand-profile "Nike" \
  --prompt-profile "Master_prompt_01_Awareness" \
  --output "ad-output.png"
```

### 自动获取模式（自动下载产品图片和 Logo）：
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

**Endpoint：** `https://api.comfydeploy.com/api/run/deployment/queue`
**Deployment ID：** `e37318e6-ef21-4aab-bc90-8fb29624cd15`

### ComfyDeploy 输入变量

| 变量 | 类型 | 说明 |
|----------|------|-------------|
| `product_url` | string | 待抓取的产品页面 URL |
| `producto` | image URL | 产品图片（上传至 ComfyDeploy） |
| `model` | image URL | 模特/人物面孔参考。**可选**——留空 = 无人物的仅产品广告。使用时从模特目录选取（`~/clawd/models-catalog/catalog/images/model_XX.jpg`，提供 114 个） |
| `referencia` | image URL | 风格参考广告——可选，留空 = 绕过。仅当用户要求克隆参考时使用 |
| `marca` | image URL | 品牌 Logo——可选，留空 = 绕过。如能轻松获取高质量版本则使用 |
| `brand_profile` | enum | 目录中的品牌名称（70+ 品牌） |
| `prompt_profile` | enum | 漏斗阶段主提示词 |
| `aspect_ratio` | enum | 输出格式（1:1、4:5、5:4、9:16 等） |
| `language` | string | **仅按需。** 广告文案/CTA 的输出语言。默认：`es`。仅当用户明确要求不同语言时发送。否则请勿包含此参数——让流水线使用其默认值。 |
| `creative_brief` | string | **仅按需。** 自由文本创意方向覆盖。仅当用户明确要求特定创意方向、场景、情绪或概念时使用。否则请勿包含此参数——让流水线根据品牌识别档案自动生成其简报。 |

---

## 漏斗阶段——战略详解

### 01 — 认知（Awareness）
**目标：** 阻止滑动、引发好奇、品牌介绍
**摒弃：** 通用的"桌上产品"概念
**策略：** 动态镜头角度、世界构建式环境、高概念创意
**CTA：** 柔和或可选
**视觉层级：** 人物 → 产品 → 可选 CTA

### 02 — 兴趣（Interest）
**目标：** 持续关注、引入价值主张
**摒弃：** 掩盖产品的抽象视觉
**策略：** 一个清晰的视觉理念、暗示使用场景的可信微世界
**CTA：** 了解更多、探索、查看详情
**视觉层级：** 人物 → 产品 → 标题 → CTA

### 03 — 考虑（Consideration）
**目标：** 知情评估、降低不确定性
**摒弃：** 纯情绪叙事、模糊的情感内容
**策略：** 传达产品的功能、一个核心差异点、一个佐证线索
**CTA：** 对比、查看详情、探索
**视觉层级：** 人物 → 产品 → 关键利益 → 佐证线索 → CTA
**新增：** 在蓝图 JSON 中加入品牌识别手册

### 04 — 评估（Evaluation）
**目标：** 验证购买决策、佐证与信任
**摒弃：** 纯情绪、无法佐证的声明、视觉杂乱
**策略：** 一个信任锚点（质量/正当性/权威）、一个佐证线索（评价/认证）
**CTA：** 查看评价、品质认证、了解更多
**视觉层级：** 信任锚点 → 佐证线索 → 产品 → 人物 → CTA

### 05 — 转化（Conversion）
**目标：** 触发决定性行动、消除阻力
**摒弃：** 引发新犹豫的信息、复杂构图
**策略：** 一个主角（产品）、一个行动、可选的微保证
**CTA：** 立即购买、马上拥有、完成下单（主要视觉元素）
**视觉层级：** 产品 → CTA → 可选保证 → 品牌 → 人物

### 06 — 留存（Retention）
**目标：** 购后信心、降低流失
**摒弃：** 硬性推销、紧迫感、价格话术
**策略：** "你做了正确的选择" + "下一步在这里"
**CTA：** 开始、设置、学习、追踪（引导，而非购买）
**视觉层级：** 确认 → 下一步 → 产品 → 人物

### 07 — 忠诚（Loyalty）
**目标：** 随时间加强情感纽带
**摒弃：** 销售版式、说教语气、激进 CTA
**策略：** "此品牌是你的一部分"——习惯性互动
**CTA：** 可选：探索、成为一员、继续
**视觉层级：** 品牌世界/情绪 → 人物（身份镜像）→ 产品 → 品牌

### 08 — 拥护（Advocacy）
**目标：** 将客户转化为自愿的品牌大使
**摒弃：** 销售话术、说教语气、强制性证言
**策略：** 传递归属感、创造值得分享的图像、促成自然传播
**CTA：** 可选或不设：加入运动、成为我们的一员
**视觉层级：** 情绪 → 人物（身份代理）→ 产品（象征）→ 品牌

### 09 — Morfeo Creative 🎨（默认）
**目标：** 最大视觉冲击、叙事丰富、电影级品质
**摒弃：** 白色背景、棚拍、"桌上产品"、通用姿势、无菌构图
**策略：** 构建沉浸式世界，而非背景。人物是有情感和行动的角色。微妙的超现实/魔幻元素提升平凡。想象电影剧照 + 魔幻现实主义 + 高级时装。
**CTA：** 存在但融入场景美学
**视觉层级：** 场景 → 人物（作为角色）→ 产品（自然融入场景）→ CTA
**创意理念：**
- 绝不使用白色背景或棚拍
- 每张图都有景深（前景/中景/背景层次）
- 灯光具叙事性（黄金时刻、实景光源、彩色氛围）
- 每个场景一个微妙的超现实元素（不可能的美、梦境逻辑细节）
- 服装是戏服设计，而非"简单的衣服"
- 镜头有个性（特定胶片、刻意的瑕疵）

---

## 创建新广告类型

要创建新的漏斗阶段或专门的广告类型：

1. 从 `{baseDir}/configs/Product_to_Ads/` **复制**最接近的现有主提示词
2. 用新的战略目标**重新定义 ROUND 1**
3. 相应地**调整 ROUND 2** 的 UI 层级
4. **转换**人物/产品的叙事角色
5. **修改** CTA 理念与文案语气
6. **保持** JSON 输出结构一致，以兼容流水线
7. **维持**保真锁定（ROUND 0）——产品和人物始终不可变更
8. **保存**为 `Master_prompt_XX_NewStage.json`——节点会自动发现新档案

### 各阶段的关键演进模式：

| 方面 | 早期（01-02） | 中期（03-05） | 后期（06-08） | Morfeo（09） |
|--------|--------------|-------------|--------------|-------------|
| 人物角色 | 注意力锚点 | 可信度锚点 | 身份镜像 | 故事中的角色 |
| 产品角色 | 次要主角 | 评估主角 | 熟悉的象征 | 自然融入世界 |
| CTA | 柔和/探索 | 佐证导向 → 决定性 | 引导 → 可选 | 融入/美学 |
| 文案语气 | 引人入胜 | 清晰、佐证、行动 | 支持 → 自豪 | 唤起/诗意 |
| 视觉密度 | 高概念 | 结构化、易扫读 | 编辑式、宽松 | 电影级/分层 |
| 环境 | 世界构建 | 情境丰富 | 生活方式 | 沉浸 + 超现实 |
| 环境 | 世界构建 | 情境丰富 | 生活方式、亲密 |

---

## 图片输入类型

### 绑定图片（严格保真——不可变更）
- **talent**：面孔/身体锁定，面部结构、种族、比例不允许偏差
- **product_1-4**：形状、标签文字、材质、比例 1:1 保留
- **brand_logo**：UI/按钮风格源自 Logo 几何形态

### 软参考（可选，默认关闭）
参考图片输入（`referencia`）是可选的。提供时，会针对以下方面分析：
- **POSE_REF** → 身体姿态、四肢、重心、视线、微动作
- **PHOTO_STYLE_REF** → 镜头、焦段、灯光、调色、颗粒
- **LOCATION_REF** → 场景、材质、色彩、情绪

留空时（默认），创意方向仅来自品牌识别 + 活动简报。

---

## 品牌档案

### 目录（70+ 品牌）：
```bash
ls ~/clawd/ad-ready/configs/Brands/*.json | sed 's/.*\///' | sed 's/\.json//'
```

### 创建新品牌档案：
使用 `brand-analyzer` 技能：
```bash
GEMINI_API_KEY="$KEY" uv run ~/.clawdbot/skills/brand-analyzer/scripts/analyze.py \
  --brand "Brand Name" --auto-save
```

品牌分析器采用 3 阶段方法论：
1. **第 1 阶段：** 通过 Google 搜索进行官方研究（权威数据：名称、创立、定位、愿景、使命、口号）
2. **第 1.1 阶段：** 独立活动研究（通过 Google Images/Pinterest 获取 10+ 个不同活动）
3. **第 2-3 阶段：** 视觉分析 → 遵循标准模板的 JSON 档案

输出涵盖：brand_info、brand_values、target_audience、tone_of_voice、visual_identity、photography、campaign_guidelines、brand_behavior、channel_expression、compliance。

---

## 宽高比

| 比例 | 使用场景 |
|-------|----------|
| `4:5` | **默认。** Instagram 信息流、Facebook |
| `9:16` | Stories、Reels、TikTok |
| `1:1` | 方形帖子 |
| `16:9` | YouTube、横向横幅 |
| `5:4` | 备选横向 |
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

1. **产品图片抓取较脆弱** — 务必手动提供产品图片
2. **部分网站屏蔽抓取** — 抓取失败时手动提供产品数据
3. **Gemini 幻觉** — 复杂推理步骤偶有问题
4. **无法编辑简报** — 简报自动生成；暂不支持手动覆盖
5. **Logo 与参考图为可选** — 两者均使用服务端绕过；空字符串 = 不使用。Logo：质量好则使用。参考图：仅在明确要求时

---

## Ad-Ready 与 Morpheus 对比

| 特性 | Ad-Ready | Morpheus |
|---------|----------|----------|
| 输入 | 产品 URL（自动抓取） | 手动产品图片 |
| 品牌智能 | 70+ 品牌档案 | 无 |
| 漏斗定向 | 8 个漏斗阶段 | 无 |
| 简报生成 | 自动（10 点创意方向） | 无 |
| 创意方向 | 目标驱动（简报 → 蓝图） | 基于素材包（镜头、焦段、灯光） |
| 最适合 | 产品广告活动 | 时尚/生活方式编辑摄影 |
| 控制级别 | 高层（策略优先） | 精细（每个视觉参数） |

---

## API 密钥

使用 ComfyDeploy API 密钥。通过 `COMFY_DEPLOY_API_KEY` 环境变量设置。

## 源代码仓库

- GitHub：[PauldeLavallaz/ads_SV](https://github.com/PauldeLavallaz/ads_SV)
- 架构：包含 3 个节点的 ComfyUI 自定义节点包：
  - `ProductToAds_Manual` — 完全手动控制，单一格式
  - `ProductToAds_Auto` — 自动下载图片，生成 4 种格式
  - `BrandIdentityAnalyzer` — 通过 Gemini + Google 搜索分析品牌
