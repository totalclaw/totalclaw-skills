---
name: ai-video-upscale
version: 1.0.0
description: 使用 Real-ESRGAN 和 Waifu2x 进行人工智能驱动的视频升级。当用户要求增强、升级、提高视频质量、制作 HD/4K 时使用。支持动画和真实镜头，并带有进度跟踪。
description_en: "AI-driven video upscaling using Real-ESRGAN and Waifu2x. Used when users require enhancement, upgrade, improvement of video quality, production of HD/4K. Supports animation and real footage, with progress tracking."
description_ar: "رفع مستوى الفيديو المعتمد على الذكاء الاصطناعي باستخدام Real-ESRGAN وWaifu2x. يُستخدم عندما يحتاج المستخدمون إلى تحسين جودة الفيديو أو ترقيتها أو تحسينها أو إنتاج HD/4K. يدعم الرسوم المتحركة واللقطات الحقيقية، مع تتبع التقدم."
description_ms: "Peningkatan video berkuasa AI menggunakan Real-ESRGAN dan Waifu2x. Gunakan apabila pengguna meminta untuk mempertingkat, meningkatkan, menambah baik kualiti video, menghasilkan HD/4K. Menyokong animasi dan rakaman sebenar dengan penjejakan kemajuan."
description_vi: "Nâng cấp video bằng AI với Real-ESRGAN và Waifu2x. Dùng khi người dùng yêu cầu tăng cường, nâng cấp, cải thiện chất lượng video, tạo HD/4K. Hỗ trợ hoạt hình và cảnh thực, có theo dõi tiến độ."
metadata: {"openclaw":{"emoji":"🎬","triggers":["upscale","enhance","make HD","make 4K","improve quality"],"requires":["ffmpeg","bc","md5sum"]}}
author: NightVibes3
---

# AI Video Upscale Skill

AI-powered video upscaling with progress tracking and job isolation.

## Quick Usage

After installation (see below), run:
```bash
~/video-tools/real-video-enhancer/upscale_video.sh "{{filepath}}" "{{output_path}}" "{{mode}}" "{{preset}}" "{{engine}}" "{{job_id}}"
```

Or if you added the tool paths to your PATH:
```bash
upscale_video.sh "{{filepath}}" "{{output_path}}" "{{mode}}" "{{preset}}" "{{engine}}" "{{job_id}}"
```

## Parameters

| Parameter | Default | Description |
|-----------|---------|-------------|
| filepath | required | Input video path |
| mode | auto | `anime` or `real` (auto-detects) |
| preset | fast | `fast` (2x) or `high` (4x) |
| engine | auto | `waifu2x` or `realesrgan` |
| job_id | auto | `tg_<chatid>_<messageid>` |

## Mode Selection

- **anime** → Waifu2x (better for anime with text)
- **real** → Real-ESRGAN (better for photorealistic)

## Preset Selection

| Preset | Upscale | CRF | Speed |
|--------|---------|-----|-------|
| fast | 2x | 20 | Quick |
| high | 4x | 16 | Slower |

## Example Prompts

- "Upscale this"
- "Upscale this anime clip"  
- "Make this 4K"
- "Enhance in high quality, keep me updated"

## Output Format

```
JOB_ID: tg_123_456
PHASE: EXTRACTING_FRAMES
FRAMES_TOTAL: 780
PHASE: UPSCALING
PROGRESS: 78/780
...
STATUS: OK
UPSCALED_VIDEO: /path/to/output.mp4
```

## Installation

See [INSTALL.md](references/INSTALL.md) for setup instructions.
