---
name: multishot-ugc
description: |
  从单个图像生成 10 个视角/角度变化，用于多镜头 UGC 视频。
  ✅ 使用时间：
  - 拥有英雄形象并需要相机角度变化
  - 创建多场景UGC视频（需要不同的镜头）
  - 想要来自一个来源的特写镜头、广角镜头、侧角镜头
  - 构建带有场景变化的视频
  ❌ 不要在以下情况下使用：
  - 还没有英雄形象 → 首先使用 morpheus-fashion-design
  - 需要完全不同的场景/地点→多次使用Morpheus
  - 只需要一张图片 → 跳过此步骤
  - 想要手动编辑图像 → 使用 nano-banana-pro
  输入：单张图像（拿着产品的人）
  输出：10 个具有不同视角的 PNG 变体
  典型流程：Morpheus → multishot-ugc → 选择最佳 4 个 → veed-ugc every → 远程编辑
description_en: "Generate 10 viewpoint/angle variations from a single image for multi-shot UGC videos. ✅ Use when: - You have a hero image and need camera angle variations - Creating multi-scene UGC videos (need different shots) - Want close-up, wide, and side-angle shots from one source - Building videos with scene changes ❌ Do not use when: - You don't have a hero image yet → use morpheus-fashion-design first - You need completely different scenes/locations → use Morpheus multiple times - You only need one image → skip this step - You want to manually edit images → use nano-banana-pro Input: a single image (person holding a product) Output: 10 PNG variants with different viewpoints Typical flow: Morpheus → multishot-ugc → pick the best 4 → veed-ugc every → remote edit"
description_ar: "إنشاء 10 تنويعات منظور/زاوية من صورة واحدة لفيديو UGC متعدد اللقطات. ✅ متى تستخدم: - لديك صورة بطل وتحتاج إلى تنويعات زوايا الكاميرا - إنشاء فيديو UGC متعدد المشاهد (يتطلب لقطات مختلفة) - تريد لقطات قريبة وزوايا واسعة وزوايا جانبية من مصدر واحد - بناء فيديو مع تغييرات المشهد ❌ لا تستخدم في: - لا توجد صورة بطل بعد → استخدم morpheus-fashion-design أولاً - تحتاج إلى مشاهد/مواقع مختلفة تمامًا → استخدم Morpheus عدة مرات - تحتاج إلى صورة واحدة فقط → تخطَّ هذه الخطوة - تريد تحرير الصور يدويًا → استخدم nano-banana-pro المدخل: صورة واحدة (شخص يحمل المنتج) المخرج: 10 نسخ PNG بزوايا مختلفة التدفق النموذجي: Morpheus → multishot-ugc → اختر أفضل 4 → veed-ugc every → تحرير عن بُعد"
description_ms: "Hasilkan 10 variasi sudut pandangan/angle daripada satu imej untuk video UGC berbilang syot. ✅ Bila untuk guna: - Ada imej hero dan perlukan variasi sudut kamera - Cipta video UGC berbilang babak (perlukan syot berbeza) - Mahu syot dekat, sudut lebar, sudut sisi daripada satu sumber - Bina video dengan perubahan babak ❌ Jangan guna apabila: - Belum ada imej hero → guna morpheus-fashion-design dahulu - Perlukan babak/lokasi yang sama sekali berbeza → guna Morpheus berulang kali - Hanya perlukan satu imej → langkau langkah ini - Mahu edit imej secara manual → guna nano-banana-pro Input: satu imej (orang memegang produk) Output: 10 variasi PNG dengan sudut pandangan berbeza Aliran biasa: Morpheus → multishot-ugc → pilih 4 terbaik → veed-ugc every → suntingan jauh"
description_vi: "Tạo 10 biến thể góc nhìn/góc máy từ một hình ảnh duy nhất, dùng cho video UGC nhiều cảnh. ✅ Khi nào dùng: - Đã có hình ảnh nhân vật chính và cần thay đổi góc máy - Tạo video UGC nhiều cảnh (cần các cảnh quay khác nhau) - Muốn có cảnh cận, cảnh rộng, cảnh góc nghiêng từ một nguồn - Xây dựng video có thay đổi cảnh ❌ Không dùng khi: - Chưa có hình ảnh nhân vật chính → trước tiên dùng morpheus-fashion-design - Cần cảnh/bối cảnh hoàn toàn khác → dùng Morpheus nhiều lần - Chỉ cần một hình ảnh → bỏ qua bước này - Muốn chỉnh sửa hình ảnh thủ công → dùng nano-banana-pro Đầu vào: một hình ảnh (người cầm sản phẩm) Đầu ra: 10 biến thể PNG với các góc nhìn khác nhau Quy trình điển hình: Morpheus → multishot-ugc → chọn 4 ảnh tốt nhất → veed-ugc every → chỉnh sửa từ xa"

---

# Multishot-UGC

Generate 10 perspective variations of an image using ComfyDeploy's MULTISHOT-UGC workflow.

## Overview

Multishot-UGC takes a single image and generates 10 different variations exploring different perspectives, angles, and compositions. These variations are designed to be used in VEED lip-sync workflows to create dynamic UGC-style promotional videos with varied camera shots.

## API Details

**Endpoint:** `https://api.comfydeploy.com/api/run/deployment/queue`
**Deployment ID:** `9ccbb29a-d982-48cc-a465-bae916f2c7fd`

## Required Inputs

| Input | Description | Default |
|-------|-------------|---------|
| `input_image` | URL or path to the source image | Required |
| `text` | Description for exploration | "Explora distintas perspectivas de esta escena" |
| `resolution` | Output resolution | "2K" |
| `aspect_ratio` | Output aspect ratio | "9:16" |

## Usage

```bash
uv run ~/.clawdbot/skills/multishot-ugc/scripts/generate.py \
  --image "./person-with-product.png" \
  --output-dir "./multishot-output" \
  [--text "Custom exploration prompt"] \
  [--resolution 1K|2K|4K] \
  [--aspect-ratio 9:16|16:9|1:1|4:3|3:4]
```

### With URL:
```bash
uv run ~/.clawdbot/skills/multishot-ugc/scripts/generate.py \
  --image "https://example.com/image.png" \
  --output-dir "./variations"
```

## Output

The workflow generates 10 PNG images with variations:
- `1_00001_.png` through `10_00001_.png`

Each image explores a different perspective/angle of the original scene while maintaining subject identity and composition coherence.

## Workflow Integration

### Typical Pipeline

1. **Generate hero image with Morpheus/Ad-Ready**
   ```bash
   uv run morpheus... --output hero.png
   ```

2. **Create 10 angle variations**
   ```bash
   uv run multishot-ugc... --image hero.png --output-dir ./shots
   ```

3. **Select best variations for VEED lip-sync**
   ```bash
   # Review shots, then generate videos for chosen ones
   uv run veed-ugc... --image ./shots/3_00001_.png --brief "..."
   ```

## Notes

- Source image should be high quality (at least 1K resolution)
- Works best with images containing a clear subject/person
- Generation takes ~2-3 minutes for 10 variations
- All variations maintain the original aspect ratio unless specified
