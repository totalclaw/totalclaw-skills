---
name: image-to-relief-stl
description: 通过将颜色（或灰度）映射到高度，将源图像（或多色蒙版图像）转换为可 3D 打印的浅浮雕 STL。当您拥有来自图像生成技能（nano-banana-pro 等）的图像并希望通过确定性管道获得真实的可打印模型 (STL) 时使用。
description_en: "Convert a source image (or multicolor mask image) into a 3D printable low-relief STL by mapping color (or grayscale) to height. Use when you have images from image generation Skill (nano-banana-pro etc.) and want to get a realistic printable model (STL) via a deterministic pipeline."
description_ar: "قم بتحويل صورة مصدر (أو صورة قناع متعدد الألوان) إلى صورة STL قابلة للطباعة ثلاثية الأبعاد عن طريق تعيين اللون (أو التدرج الرمادي) إلى الارتفاع. استخدمه عندما يكون لديك صور من مهارة إنشاء الصور (nano-banana-pro وما إلى ذلك) وترغب في الحصول على نموذج واقعي قابل للطباعة (STL) عبر مسار محدد."
description_ms: "Tukar imej sumber (atau imej topeng berbilang warna) kepada STL relief cetakan 3D dengan memetakan warna (atau skala kelabu) kepada ketinggian. Gunakan apabila anda mempunyai imej daripada Kemahiran penjanaan imej (nano-banana-pro dsb.) dan ingin mendapatkan model boleh cetak (STL) sebenar melalui saluran deterministik."
description_vi: "Chuyển đổi hình ảnh nguồn (hoặc hình ảnh mặt nạ nhiều màu) thành STL phù điêu nông có thể in 3D bằng cách ánh xạ màu (hoặc thang độ xám) sang độ cao. Sử dụng khi bạn có hình ảnh từ Kỹ năng tạo hình ảnh (nano-banana-pro, v.v.) và muốn có mô hình in được thực sự (STL) thông qua quy trình xác định."
metadata:
  openclaw:
    requires:
      bins: ["python3", "potrace", "mkbitmap"]
    install:
      - id: apt
        kind: apt
        package: potrace
        bins: ["potrace", "mkbitmap"]
        label: Install potrace + mkbitmap (apt)
      - id: brew
        kind: brew
        formula: potrace
        bins: ["potrace", "mkbitmap"]
        label: Install potrace + mkbitmap (brew)
---

# image-to-relief-stl

Generate a **watertight, printable STL** from an input image by mapping colors (or grayscale) to heights.

This is an orchestrator-friendly workflow:
- Use **nano-banana-pro** (or any image model) to generate a **flat-color** image.
- Run this skill to convert it into a **bas-relief** model.

## Practical constraints (to make it work well)

Ask the image model for:
- **exactly N solid colors** (no gradients)
- **no shadows / no antialiasing**
- bold shapes with clear edges

That makes segmentation reliable.

## Quick start (given an image)

```bash
bash scripts/image_to_relief.sh input.png --out out.stl \
  --mode palette \
  --palette '#000000=3.0,#ffffff=0.0' \
  --base 1.5 \
  --pixel 0.4
```

### Grayscale mode

```bash
bash scripts/image_to_relief.sh input.png --out out.stl \
  --mode grayscale \
  --min-height 0.0 \
  --max-height 3.0 \
  --base 1.5 \
  --pixel 0.4
```

## Outputs

- `out.stl` (ASCII STL)
- optional `out-preview.svg` (vector preview via potrace; best-effort)

## Notes

- This v0 uses a **raster heightfield** meshing approach (robust, no heavy CAD deps).
- The `--pixel` parameter controls resolution (smaller = higher detail, bigger STL).
