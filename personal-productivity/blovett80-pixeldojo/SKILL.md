---
name: pixeldojo
description: |
  访问 PixelDojo 的 API 以生成 AI 图像和视频。当代理需要创建图像或视频、从实时 PixelDojo 目录中选择模型、检查异步作业状态或下载完成的资源时使用。 PixelDojo 是一个基于订阅的创意平台，通过一个 API 公开多种生成模型，包括通用图像、面向编辑的图像和视频工作流程。
description_en: "Access PixelDojo's API to generate AI images and videos. Use when an agent needs to create images or videos, select models from the live PixelDojo catalog, check async job status, or download finished assets. PixelDojo is a subscription-based creative platform that exposes multiple generation models through a single API, including general-purpose images, editing-oriented images, and video workflows."
description_ar: "يمكن الوصول إلى API في PixelDojo لإنشاء صور وفيديوهات بالذكاء الاصطناعي. يُستخدم عندما يحتاج الوكيل إلى إنشاء صورة أو فيديو، أو اختيار نموذج من كتالوج PixelDojo المباشر، أو التحقق من حالة مهمة غير متزامنة، أو تنزيل مورد مكتمل. PixelDojo منصة إبداعية قائمة على الاشتراك تتيح عبر API واحد عدة نماذج توليدية، تشمل الصور العامة والصور الموجهة للتحرير وسير عمل الفيديو."
description_ms: "Akses API PixelDojo untuk menjana imej dan video AI. Gunakan apabila ejen perlu mencipta imej atau video, memilih model daripada katalog PixelDojo langsung, menyemak status kerja tak segerak atau memuat turun aset siap. PixelDojo ialah platform kreatif berasaskan langganan yang mendedahkan pelbagai model penjanaan melalui satu API, termasuk imej umum, imej berorientasikan penyuntingan dan aliran kerja video Aliran Kerja."
description_vi: "Truy cập API của PixelDojo để tạo hình ảnh và video AI. Sử dụng khi tác nhân cần tạo hình ảnh hoặc video, chọn mô hình từ danh mục PixelDojo trực tiếp, kiểm tra trạng thái tác vụ bất đồng bộ hoặc tải tài nguyên đã hoàn thành. PixelDojo là nền tảng sáng tạo theo đăng ký, công khai nhiều mô hình tạo sinh qua một API, bao gồm hình ảnh phổ thông, hình ảnh hướng biên tập và quy trình video."
metadata:
  author: Brian Lovett
  homepage: https://pixeldojo.ai
  source: https://pixeldojo.ai
  openclaw:
    requires:
      env:
        - PIXELDOJO_API_KEY
      bins:
        - curl
        - jq
        - python3
---

# PixelDojo

Use PixelDojo's async API to generate and download AI images or videos.

## Setup

Runtime requirements:
- Environment variable: `PIXELDOJO_API_KEY`
- Binaries: `curl`, `jq`, `python3`
- Optional override: `PIXELDOJO_API_BASE`

Set the API key before running any helper:

```bash
export PIXELDOJO_API_KEY=your_api_key_here
```

Optional local env file:

```bash
cp ~/.openclaw/skills/pixeldojo/.env.example ~/.openclaw/skills/pixeldojo/.env
```

Default API base: `https://pixeldojo.ai/api/v1`

## Workflow

1. Check the live model catalog first.
2. Pick a model that matches the requested workflow.
3. Submit the job with `generate.sh` or the Nano Banana helper.
4. Poll status until complete, then return the downloaded asset path.

Do not guess model IDs.

## Check the live catalog

```bash
bash ~/.openclaw/skills/pixeldojo/models.sh
```

For a pinned snapshot of known-good model IDs and example picks, read:
- `references/model-catalog.md`

## Generate an image

```bash
bash ~/.openclaw/skills/pixeldojo/generate.sh image "editorial product photo of a silver robot" flux-2-pro --aspect-ratio 16:9
```

Good defaults:
- Best general image quality: `flux-2-max`
- Prompt adherence and typography: `nano-banana-2`
- Editing-oriented image work: `flux-kontext-pro`

## Generate a video

```bash
bash ~/.openclaw/skills/pixeldojo/generate.sh video "cinematic ocean waves at sunset" seedance-1.5 --duration 5
```

Use `--image-url` for image-to-video models:

```bash
bash ~/.openclaw/skills/pixeldojo/generate.sh video "slow camera push-in" wan-2.6-flash --image-url https://example.com/input.png --duration 5
```

## Nano Banana helper

Use this when the user specifically wants Nano Banana 2 or strong prompt adherence:

```bash
python3 ~/.openclaw/skills/pixeldojo/scripts/generate-nano-banana.py "clean ecommerce hero shot of running shoes" --aspect-ratio 16:9 --output ~/Desktop/shoes.png
```

## Check job status

```bash
bash ~/.openclaw/skills/pixeldojo/status.sh job_abc123
```

## Output paths

Default download folders:
- `~/Pictures/AI Generated/images/`
- `~/Pictures/AI Generated/videos/`

Override with:

```bash
--output /path/to/file.png
```

## Notes

- `generate.sh` supports `--aspect-ratio`, `--duration`, `--image-url`, `--output`, `--poll-interval`, and `--max-wait`.
- `generate.sh` covers the shared prompt-based API flow. If a request needs model-specific editing payloads, inspect the live catalog and API behavior before improvising.
- PixelDojo markets full commercial rights for generated output, but the user is still responsible for complying with the service terms and any third-party model restrictions.
