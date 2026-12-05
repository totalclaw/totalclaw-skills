---
name: volcengine-image-generate
description: 使用volcengine image_generate.py脚本生成镜像，需要提供清晰具体的“提示”。
description_en: >-
  When using the volcengine image_generate.py script to generate an image, you need to provide clear and specific "tips".
description_ar: >-
  عند استخدام البرنامج النصي volcengine image_generate.py لإنشاء صورة، فإنك تحتاج إلى تقديم "نصائح" واضحة ومحددة.
description_ms: >-
  Gunakan skrip volcengine image_generate.py untuk menjana imej; anda perlu memberikan "prompt" yang jelas dan khusus.
description_vi: >-
  Sử dụng script volcengine image_generate.py để tạo hình ảnh, cần cung cấp "gợi ý" rõ ràng và cụ thể.
license: Complete terms in LICENSE.txt
---

# Image Generate

## Scenarios

When you need to generate an image based on a text description, use this skill to call the `image_generate` function.

## Steps

1. Prepare a clear and specific `prompt`.
2. Run the script `python scripts/image_generate.py "<prompt>"`. Before running, navigate to the corresponding directory.
3. The script will return the generated image URL.

## Authentication and Credentials

- First, it will try to read the `MODEL_IMAGE_API_KEY` or `ARK_API_KEY` environment variables.
- If not configured, it will try to use `VOLCENGINE_ACCESS_KEY` and `VOLCENGINE_SECRET_KEY` to get the Ark API Key.

## Output Format

- The console will output the generated image URL.
- If the call fails, it will print the error information.

## Examples

```bash
python scripts/image_generate.py "a cute cat"
```
