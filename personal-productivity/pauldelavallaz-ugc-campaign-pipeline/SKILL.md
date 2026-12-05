---
name: ugc-campaign-pipeline
description: |
  完整的 UGC 视频营销流程：产品 → 英雄形象 → 变体 → 视频 → 编辑后的最终版本。
  ✅ 使用时间：
  - 用户说“crear Campaña UGC”或“pipeline completo”
  - 需要端到端的UGC视频制作
  - 从产品图片/URL开始→最终编辑的视频
  - 想要完整的多力多滋式工作流程
  ❌ 不要在以下情况下使用：
  - 只需要一步（使用个人技能）
  - 已经有了最终视频，只需编辑→使用 Remotion
  - 只需要图像，不需要视频 → 仅使用 Morpheus
  输出：编辑后的 ​​MP4 视频，包含多个场景 + 字幕 + 徽标
description_en: >-
  Complete UGC video marketing pipeline: product → hero image → variants → video → edited final version. ✅ When to use: - User says "crear Campaña UGC" or "pipeline completo" - Needs end-to-end UGC video production - Starts from product image/URL → final edited video - Wants the full Doritos-style workflow ❌ Do not use when: - Only one step is needed (use individual skills) - You already have the final video and just need editing → use Remotion - You only need images, not video → use Morpheus only Output: edited MP4 video with multiple scenes + subtitles + logo
description_ar: >-
  خط أنابيب تسويق فيديو UGC كامل: منتج → صورة بطولية → متغيرات → فيديو → نسخة نهائية محررة. ✅ متى تستخدمه: - يقول المستخدم "crear Campaña UGC" أو "pipeline completo" - تحتاج إلى إنتاج فيديو UGC من البداية إلى النهاية - تبدأ من صورة منتج/URL → فيديو نهائي محرر - تريد سير عمل Doritos كاملًا ❌ لا تستخدمه عندما: - تحتاج إلى خطوة واحدة فقط (استخدم المهارة الفردية) - لديك الفيديو النهائي بالفعل وتحتاج فقط إلى التحرير → استخدم Remotion - تحتاج إلى صور فقط دون فيديو → استخدم Morpheus فقط المخرجات: فيديو MP4 محرر يحتوي على مشاهد متعددة + ترجمة + شعار
description_ms: >-
  Aliran pemasaran video UGC lengkap: produk → imej wira → variasi → video → versi akhir yang diedit. ✅ Bila untuk guna: - Pengguna berkata "crear Campaña UGC" atau "pipeline completo" - Perlu penghasilan video UGC hujung ke hujung - Bermula dari imej produk/URL → video akhir yang diedit - Mahu aliran gaya Doritos penuh Aliran Kerja ❌ Jangan guna apabila: - Hanya perlu satu langkah (guna Kemahiran peribadi) - Sudah ada video akhir, hanya perlu edit → guna Remotion - Hanya perlu imej, bukan video → guna Morpheus sahaja Output: video MP4 yang diedit, mengandungi berbilang babak + sari kata + logo
description_vi: >-
  Quy trình tiếp thị video UGC hoàn chỉnh: sản phẩm → hình ảnh anh hùng → biến thể → video → phiên bản cuối đã chỉnh sửa. ✅ Thời điểm sử dụng: - Người dùng nói "crear Campaña UGC" hoặc "pipeline completo" - Cần sản xuất video UGC từ đầu đến cuối - Bắt đầu từ hình ảnh sản phẩm/URL → video đã chỉnh sửa cuối cùng - Muốn quy trình Quy trình kiểu Doritos đầy đủ ❌ Không sử dụng khi: - Chỉ cần một bước (dùng Kỹ năng cá nhân) - Đã có video cuối, chỉ cần chỉnh sửa → dùng Remotion - Chỉ cần hình ảnh, không cần video → chỉ dùng Morpheus Đầu ra: video MP4 đã chỉnh sửa, gồm nhiều cảnh + phụ đề + logo

---

# UGC Campaign Pipeline

Complete workflow for creating UGC-style promotional videos from a product.

## Pipeline Overview

```
┌─────────────────────────────────────────────────────────────────────┐
│                     UGC CAMPAIGN PIPELINE                            │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  STEP 1: HERO IMAGE                                                  │
│  ├─ Input: Product image + model selection                          │
│  ├─ Tool: morpheus-fashion-design                                    │
│  └─ Output: ~/clawd/outputs/{project}/morpheus/hero.png             │
│                                                                      │
│  STEP 2: VARIATIONS                                                  │
│  ├─ Input: Hero image                                                │
│  ├─ Tool: multishot-ugc                                              │
│  └─ Output: ~/clawd/outputs/{project}/multishot/*.png (10 images)   │
│                                                                      │
│  STEP 3: SELECTION                                                   │
│  ├─ Analyze all 11 images                                            │
│  ├─ Criteria: variety, no errors, lip-sync friendly                  │
│  └─ Output: 4 best images selected                                   │
│                                                                      │
│  STEP 4: SCRIPT                                                      │
│  ├─ Write 4-scene dialogue script                                    │
│  ├─ Format: PURE DIALOGUE (no annotations)                           │
│  └─ Output: 4 lines of dialogue                                      │
│                                                                      │
│  STEP 5: UGC VIDEOS                                                  │
│  ├─ Input: 4 images + 4 script lines                                 │
│  ├─ Tool: veed-ugc (run 4 times)                                     │
│  └─ Output: ~/clawd/outputs/{project}/ugc/*.mp4 (4 videos)          │
│                                                                      │
│  STEP 6: FINAL EDIT                                                  │
│  ├─ Input: 4 videos + logo                                           │
│  ├─ Tool: Remotion                                                   │
│  ├─ Add: subtitles, transitions, logo ending                         │
│  └─ Output: ~/clawd/outputs/{project}/final/video.mp4               │
│                                                                      │
└─────────────────────────────────────────────────────────────────────┘
```

## Execution Checklist

### Before Starting
- [ ] Product image received
- [ ] Brand/product name known
- [ ] Target audience understood
- [ ] Tone defined (casual, professional, energetic)

### Step 1: Hero Image (Morpheus)
```bash
# Select model from catalog
cat ~/clawd/models-catalog/catalog/catalog.json | jq '[.talents[] | select(.gender == "male/female") | {id, name, ethnicity}]'

# Generate hero image
COMFY_DEPLOY_API_KEY="..." uv run ~/.clawdbot/skills/morpheus-fashion-design/scripts/generate.py \
  --product "product.jpg" \
  --model "models-catalog/catalog/images/model_XX.jpg" \
  --brief "..." \
  --target "..." \
  --aspect-ratio "9:16" \
  --output "~/clawd/outputs/{project}/morpheus/hero.png"
```

### Step 2: Variations (Multishot)
```bash
COMFY_DEPLOY_API_KEY="..." uv run ~/.clawdbot/skills/multishot-ugc/scripts/generate.py \
  --image "~/clawd/outputs/{project}/morpheus/hero.png" \
  --output-dir "~/clawd/outputs/{project}/multishot" \
  --resolution "2K" \
  --aspect-ratio "9:16"
```

### Step 3: Selection Criteria
Analyze all 11 images for:
- ✅ Face clearly visible (frontal or 3/4)
- ✅ Mouth not obscured
- ✅ No distorted hands/fingers
- ✅ Product visible
- ✅ Different from other selected images

Select 4 images that are:
1. Different angles/perspectives
2. Suitable for lip-sync
3. Error-free

### Step 4: Script Writing
Write 4 lines of pure dialogue:
```
ESCENA 1: [Opening hook - grab attention]
ESCENA 2: [Problem/benefit - relate to audience]  
ESCENA 3: [Feature highlight - specific value]
ESCENA 4: [CTA/brand mention - close strong]
```

**Rules:**
- Pure dialogue only
- NO annotations: [excited], (pause), *smiles*
- NO stage directions
- NO tone indicators
- Just what the person says

### Step 5: Generate Videos (VEED)
```bash
for i in 1 2 3 4; do
  COMFY_DEPLOY_API_KEY="..." uv run ~/.clawdbot/skills/veed-ugc/scripts/generate.py \
    --image "selected_image_$i.png" \
    --script "Script line $i" \
    --output "~/clawd/outputs/{project}/ugc/escena$i.mp4"
done
```

### Step 6: Final Edit (Remotion)
Create Remotion project with:
- All 4 video clips sequenced
- Animated subtitles for each scene
- Logo animation at end
- Render to final MP4

---

## Script Templates by Industry

### Snacks/Food
```
Escena 1: Che, tenés que probar esto.
Escena 2: [Sabor/textura highlight]. Te pega de una.
Escena 3: Y mirá, no es solo [feature], tiene ese gustito que te deja queriendo más.
Escena 4: [Brand + Product]. Una vez que arrancás, no parás.
```

### Tech/Gadgets
```
Escena 1: Mirá lo que me llegó.
Escena 2: Esto cambia todo. [Key feature].
Escena 3: Y lo mejor? [Secondary benefit].
Escena 4: [Brand]. Ya no vuelvo atrás.
```

### Beauty/Skincare
```
Escena 1: Ok, necesito contarte algo.
Escena 2: Este [producto] es increíble. [Result].
Escena 3: Lo uso hace [tiempo] y mirá la diferencia.
Escena 4: [Brand]. Tu piel te lo va a agradecer.
```

### Fashion
```
Escena 1: Encontré mi nueva obsesión.
Escena 2: Mirá este [prenda]. [Quality/style].
Escena 3: Combina con todo y es súper [comfort/style].
Escena 4: [Brand]. Estilo sin esfuerzo.
```

---

## Output Structure

```
~/clawd/outputs/{project}/
├── morpheus/
│   └── hero.png              # Original hero image
├── multishot/
│   ├── 1_00001_.png          # 10 variations
│   ├── 2_00001_.png
│   └── ...
├── ugc/
│   ├── escena1.mp4           # Individual scene videos
│   ├── escena2.mp4
│   ├── escena3.mp4
│   └── escena4.mp4
├── assets/
│   └── logo.png              # Brand logo
└── final/
    └── video.mp4             # Final edited video
```

---

## Quality Checklist (Before Delivery)

- [ ] Hero image: product visible, model looks natural
- [ ] Variations: 4 selected are distinct and lip-sync ready
- [ ] Script: matches brand tone, pure dialogue format
- [ ] Videos: lip-sync quality is good, no artifacts
- [ ] Final: subtitles readable, transitions smooth, logo appears
- [ ] Audio: voice quality clear, timing natural
