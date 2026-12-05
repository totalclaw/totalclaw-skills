---
name: liblib-ai-gen
description: 通过 LiblibAI API 使用 Seedream4.5 生成图像并使用 Kling 生成视频。当用户要求使用 LiblibAI、Seedream 或 Kling 模型生成/创建图像、图片、插图或视频时使用。
description_en: "Image generation using Seedream4.5 via LiblibAI API and video generation using Kling. Used when users ask to generate/create images, pictures, illustrations or videos using LiblibAI, Seedream or Kling models."
description_ar: "إنشاء الصور باستخدام Seedream4.5 عبر LiblibAI API وإنشاء الفيديو باستخدام Kling. يُستخدم عندما يطلب المستخدمون إنشاء/إنشاء صور أو صور أو رسوم توضيحية أو مقاطع فيديو باستخدام نماذج LiblibAI أو Seedream أو Kling."
description_ms: "Jana imej dengan Seedream4.5 dan jana video dengan Kling melalui LiblibAI API. Digunakan apabila pengguna meminta untuk menjana/mencipta imej, gambar, ilustrasi atau video menggunakan model LiblibAI, Seedream atau Kling."
description_vi: "Tạo hình ảnh bằng Seedream4.5 và tạo video bằng Kling qua LiblibAI API. Dùng khi người dùng yêu cầu tạo/khởi tạo hình ảnh, ảnh, minh họa hoặc video bằng mô hình LiblibAI, Seedream hoặc Kling."

---

# LiblibAI Image & Video Generation

Generate images (Seedream4.5) and videos (Kling) via LiblibAI's API.

## Prerequisites

Environment variables must be set:
- `LIB_ACCESS_KEY` — API access key
- `LIB_SECRET_KEY` — API secret key

## Usage

Run the CLI script at `scripts/liblib_client.py`:

```bash
# Generate image
python3 scripts/liblib_client.py image "a cute cat wearing a hat" --width 2048 --height 2048

# Generate video from text
python3 scripts/liblib_client.py text2video "a rocket launching into space" --model kling-v2-6 --duration 5

# Generate video from image
python3 scripts/liblib_client.py img2video "the cat turns its head" --start-frame https://example.com/cat.jpg

# Check task status
python3 scripts/liblib_client.py status <generateUuid>
```

## Image Generation (Seedream4.5)

- Endpoint: `POST /api/generate/seedreamV4`
- Model: `doubao-seedream-4-5-251128`
- Default size: 2048×2048. For 4.5, min total pixels = 3,686,400 (e.g. 2560×1440)
- Supports reference images (1-14), prompt expansion, and sequential image generation
- Options: `--width`, `--height`, `--count` (1-15), `--ref-images`, `--prompt-magic`

## Video Generation (Kling)

### Text-to-Video
- Endpoint: `POST /api/generate/video/kling/text2video`
- Models: `kling-v2-6` (latest, supports sound), `kling-v2-1-master`, `kling-v2-5-turbo`, etc.
- Options: `--model`, `--aspect` (16:9/9:16/1:1), `--duration` (5/10s), `--mode` (std/pro), `--sound` (on/off)

### Image-to-Video
- Endpoint: `POST /api/generate/video/kling/img2video`
- Provide `--start-frame` image URL; optionally `--end-frame` (v1-6 only)
- For kling-v2-6: uses `images` array instead of startFrame/endFrame

## Async Pattern

All generation tasks are async:
1. Submit task → get `generateUuid`
2. Poll `POST /api/generate/status` with `{ "generateUuid": "..." }`
3. Result contains `images[].imageUrl` or `videos[].videoUrl`

The script auto-polls by default. Use `--no-poll` to submit only.

## Notes

- QPS limit: 1 request/second for task submission
- Max concurrent tasks: 5
- Image URLs in results expire after 7 days
- For kling-v2-5-turbo and kling-v2-6, mode must be "pro" (default)
- Sound generation only supported on kling-v2-6+
