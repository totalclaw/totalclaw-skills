---
name: eachlabs-video-generation
description: 使用 EachLabs AI 模型根据文本提示、图像或参考输入生成新视频。支持文本转视频、图像转视频、转场、动作控制、头部说话和头像生成。当用户想要创建新的视频内容时使用。要编辑现有视频，请参阅eachlabs-video-edit。
description_en: "Use EachLabs AI models to generate new videos based on text prompts, images, or reference input. Supports text-to-video, image-to-video, transitions, motion control, head talking and avatar generation. Used when the user wants to create new video content. To edit an existing video, see eachlabs-video-edit."
description_ar: "استخدم نماذج EachLabs AI لإنشاء مقاطع فيديو جديدة بناءً على المطالبات النصية أو الصور أو الإدخال المرجعي. يدعم تحويل النص إلى فيديو، والصورة إلى الفيديو، والانتقالات، والتحكم في الحركة، والتحدث بالرأس وتوليد الصورة الرمزية. يستخدم عندما يريد المستخدم إنشاء محتوى فيديو جديد. لتحرير مقطع فيديو موجود، راجع everylabs-video-edit."
description_ms: "Jana video baharu daripada gesaan teks, imej atau input rujukan menggunakan model EachLabs AI. Menyokong teks-ke-video, imej-ke-video, peralihan, kawalan gerakan, kepala bercakap dan penjanaan avatar. Gunakan apabila pengguna ingin mencipta kandungan video baharu. Untuk mengedit video sedia ada, rujuk eachlabs-video-edit."
description_vi: "Tạo video mới từ lời nhắc văn bản, hình ảnh hoặc đầu vào tham chiếu bằng mô hình EachLabs AI. Hỗ trợ văn bản thành video, hình ảnh thành video, chuyển cảnh, điều khiển chuyển động, đầu nói và tạo hình đại diện. Dùng khi người dùng muốn tạo nội dung video mới. Để chỉnh sửa video hiện có, hãy xem eachlabs-video-edit."
metadata:
  author: eachlabs
  version: "1.0"
---

# EachLabs Video Generation

Generate new videos from text prompts, images, or reference inputs using 165+ AI models via the EachLabs Predictions API. For editing existing videos (upscaling, lip sync, extension, subtitles), see the `eachlabs-video-edit` skill.

## Authentication

```
Header: X-API-Key: <your-api-key>
```

Set the `EACHLABS_API_KEY` environment variable or pass it directly. Get your key at [eachlabs.ai](https://eachlabs.ai).

## Quick Start

### 1. Create a Prediction

```bash
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "pixverse-v5-6-text-to-video",
    "version": "0.0.1",
    "input": {
      "prompt": "A golden retriever running through a meadow at sunset, cinematic slow motion",
      "resolution": "720p",
      "duration": "5",
      "aspect_ratio": "16:9"
    }
  }'
```

### 2. Poll for Result

```bash
curl https://api.eachlabs.ai/v1/prediction/{prediction_id} \
  -H "X-API-Key: $EACHLABS_API_KEY"
```

Poll until `status` is `"success"` or `"failed"`. The output video URL is in the response.

## Model Selection Guide

### Text-to-Video

| Model | Slug | Best For |
|-------|------|----------|
| Pixverse v5.6 | `pixverse-v5-6-text-to-video` | General purpose, audio generation |
| XAI Grok Imagine | `xai-grok-imagine-text-to-video` | Fast creative |
| Kandinsky 5 Pro | `kandinsky5-pro-text-to-video` | Artistic, high quality |
| Seedance v1.5 Pro | `seedance-v1-5-pro-text-to-video` | Cinematic quality |
| Wan v2.6 | `wan-v2-6-text-to-video` | Long/narrative content |
| Kling v2.6 Pro | `kling-v2-6-pro-text-to-video` | Motion control |
| Pika v2.2 | `pika-v2-2-text-to-video` | Stylized, effects |
| Minimax Hailuo V2.3 Pro | `minimax-hailuo-v2-3-pro-text-to-video` | High fidelity |
| Sora 2 Pro | `sora-2-text-to-video-pro` | Premium quality |
| Veo 3 | `veo-3` | Google's best quality |
| Veo 3.1 | `veo3-1-text-to-video` | Latest Google model |
| LTX v2 Fast | `ltx-v-2-text-to-video-fast` | Fastest generation |
| Moonvalley Marey | `moonvalley-marey-text-to-video` | Cinematic style |
| Ovi | `ovi-text-to-video` | General purpose |

### Image-to-Video

| Model | Slug | Best For |
|-------|------|----------|
| Pixverse v5.6 | `pixverse-v5-6-image-to-video` | General purpose |
| XAI Grok Imagine | `xai-grok-imagine-image-to-video` | Creative edits |
| Wan v2.6 Flash | `wan-v2-6-image-to-video-flash` | Fastest |
| Wan v2.6 | `wan-v2-6-image-to-video` | High quality |
| Seedance v1.5 Pro | `seedance-v1-5-pro-image-to-video` | Cinematic |
| Kandinsky 5 Pro | `kandinsky5-pro-image-to-video` | Artistic |
| Kling v2.6 Pro I2V | `kling-v2-6-pro-image-to-video` | Best Kling quality |
| Kling O1 | `kling-o1-image-to-video` | Latest Kling model |
| Pika v2.2 I2V | `pika-v2-2-image-to-video` | Effects, PikaScenes |
| Minimax Hailuo V2.3 Pro | `minimax-hailuo-v2-3-pro-image-to-video` | High fidelity |
| Sora 2 I2V | `sora-2-image-to-video` | Premium quality |
| Veo 3.1 I2V | `veo3-1-image-to-video` | Google's latest |
| Runway Gen4 Turbo | `gen4-turbo` | Fast, film quality |
| Veed Fabric 1.0 | `veed-fabric-1-0` | Social media |

### Transitions & Effects

| Model | Slug | Best For |
|-------|------|----------|
| Pixverse v5.6 Transition | `pixverse-v5-6-transition` | Smooth transitions |
| Pika v2.2 PikaScenes | `pika-v2-2-pikascenes` | Scene effects |
| Pixverse v4.5 Effect | `pixverse-v4-5-effect` | Video effects |
| Veo 3.1 First Last Frame | `veo3-1-first-last-frame-to-video` | Interpolation |

### Motion Control & Animation

| Model | Slug | Best For |
|-------|------|----------|
| Kling v2.6 Pro Motion | `kling-v2-6-pro-motion-control` | Pro motion control |
| Kling v2.6 Standard Motion | `kling-v2-6-standard-motion-control` | Standard motion |
| Motion Fast | `motion-fast` | Fast motion transfer |
| Motion Video 14B | `motion-video-14b` | High quality motion |
| Wan v2.6 R2V | `wan-v2-6-reference-to-video` | Reference-based |
| Kling O1 Reference I2V | `kling-o1-reference-image-to-video` | Reference-based |

### Talking Head & Lip Sync

| Model | Slug | Best For |
|-------|------|----------|
| Bytedance Omnihuman v1.5 | `bytedance-omnihuman-v1-5` | Full body animation |
| Creatify Aurora | `creatify-aurora` | Audio-driven avatar |
| Infinitalk I2V | `infinitalk-image-to-video` | Image talking head |
| Infinitalk V2V | `infinitalk-video-to-video` | Video talking head |
| Sync Lipsync v2 Pro | `sync-lipsync-v2-pro` | Lip sync |
| Kling Avatar v2 Pro | `kling-avatar-v2-pro` | Pro avatar |
| Kling Avatar v2 Standard | `kling-avatar-v2-standard` | Standard avatar |
| Echomimic V3 | `echomimic-v3` | Face animation |
| Stable Avatar | `stable-avatar` | Stable talking head |

## Prediction Flow

1. **Check model** `GET https://api.eachlabs.ai/v1/model?slug=<slug>` — validates the model exists and returns the `request_schema` with exact input parameters. Always do this before creating a prediction to ensure correct inputs.
2. **POST** `https://api.eachlabs.ai/v1/prediction` with model slug, version `"0.0.1"`, and input parameters matching the schema
3. **Poll** `GET https://api.eachlabs.ai/v1/prediction/{id}` until status is `"success"` or `"failed"`
4. **Extract** the output video URL from the response

## Examples

### Image-to-Video with Wan v2.6 Flash

```bash
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "wan-v2-6-image-to-video-flash",
    "version": "0.0.1",
    "input": {
      "image_url": "https://example.com/photo.jpg",
      "prompt": "The person turns to face the camera and smiles",
      "duration": "5",
      "resolution": "1080p"
    }
  }'
```

### Video Transition with Pixverse

```bash
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "pixverse-v5-6-transition",
    "version": "0.0.1",
    "input": {
      "prompt": "Smooth morphing transition between the two images",
      "first_image_url": "https://example.com/start.jpg",
      "end_image_url": "https://example.com/end.jpg",
      "duration": "5",
      "resolution": "720p"
    }
  }'
```

### Motion Control with Kling v2.6

```bash
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "kling-v2-6-pro-motion-control",
    "version": "0.0.1",
    "input": {
      "image_url": "https://example.com/character.jpg",
      "video_url": "https://example.com/dance-reference.mp4",
      "character_orientation": "video"
    }
  }'
```

### Talking Head with Omnihuman

```bash
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "bytedance-omnihuman-v1-5",
    "version": "0.0.1",
    "input": {
      "image_url": "https://example.com/portrait.jpg",
      "audio_url": "https://example.com/speech.mp3",
      "resolution": "1080p"
    }
  }'
```

## Prompt Tips

- Be specific about motion: "camera slowly pans left" rather than "nice camera movement"
- Include style keywords: "cinematic", "anime", "3D animation", "cyberpunk"
- Describe timing: "slow motion", "time-lapse", "fast-paced"
- For image-to-video, describe what should change from the static image
- Use negative prompts to avoid unwanted elements (where supported)

## Parameter Reference

See [references/MODELS.md](references/MODELS.md) for complete parameter details for each model.

---

## 中文说明

# EachLabs 视频生成

通过 EachLabs Predictions API，使用 165+ 个 AI 模型从文本提示、图像或参考输入生成新视频。要编辑现有视频（放大、口型同步、延长、字幕），请参阅 `eachlabs-video-edit` 技能。

## 身份验证

```
Header: X-API-Key: <your-api-key>
```

设置 `EACHLABS_API_KEY` 环境变量或直接传入。前往 [eachlabs.ai](https://eachlabs.ai) 获取你的密钥。

## 快速开始

### 1. 创建一个预测

```bash
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "pixverse-v5-6-text-to-video",
    "version": "0.0.1",
    "input": {
      "prompt": "A golden retriever running through a meadow at sunset, cinematic slow motion",
      "resolution": "720p",
      "duration": "5",
      "aspect_ratio": "16:9"
    }
  }'
```

### 2. 轮询获取结果

```bash
curl https://api.eachlabs.ai/v1/prediction/{prediction_id} \
  -H "X-API-Key: $EACHLABS_API_KEY"
```

持续轮询直到 `status` 为 `"success"` 或 `"failed"`。输出视频 URL 包含在响应中。

## 模型选择指南

### 文本转视频

| Model | Slug | Best For |
|-------|------|----------|
| Pixverse v5.6 | `pixverse-v5-6-text-to-video` | 通用，音频生成 |
| XAI Grok Imagine | `xai-grok-imagine-text-to-video` | 快速创意 |
| Kandinsky 5 Pro | `kandinsky5-pro-text-to-video` | 艺术性、高质量 |
| Seedance v1.5 Pro | `seedance-v1-5-pro-text-to-video` | 电影级质量 |
| Wan v2.6 | `wan-v2-6-text-to-video` | 长篇/叙事内容 |
| Kling v2.6 Pro | `kling-v2-6-pro-text-to-video` | 动作控制 |
| Pika v2.2 | `pika-v2-2-text-to-video` | 风格化、特效 |
| Minimax Hailuo V2.3 Pro | `minimax-hailuo-v2-3-pro-text-to-video` | 高保真 |
| Sora 2 Pro | `sora-2-text-to-video-pro` | 顶级质量 |
| Veo 3 | `veo-3` | Google 最佳质量 |
| Veo 3.1 | `veo3-1-text-to-video` | 最新 Google 模型 |
| LTX v2 Fast | `ltx-v-2-text-to-video-fast` | 最快生成 |
| Moonvalley Marey | `moonvalley-marey-text-to-video` | 电影风格 |
| Ovi | `ovi-text-to-video` | 通用 |

### 图像转视频

| Model | Slug | Best For |
|-------|------|----------|
| Pixverse v5.6 | `pixverse-v5-6-image-to-video` | 通用 |
| XAI Grok Imagine | `xai-grok-imagine-image-to-video` | 创意编辑 |
| Wan v2.6 Flash | `wan-v2-6-image-to-video-flash` | 最快 |
| Wan v2.6 | `wan-v2-6-image-to-video` | 高质量 |
| Seedance v1.5 Pro | `seedance-v1-5-pro-image-to-video` | 电影级 |
| Kandinsky 5 Pro | `kandinsky5-pro-image-to-video` | 艺术性 |
| Kling v2.6 Pro I2V | `kling-v2-6-pro-image-to-video` | 最佳 Kling 质量 |
| Kling O1 | `kling-o1-image-to-video` | 最新 Kling 模型 |
| Pika v2.2 I2V | `pika-v2-2-image-to-video` | 特效、PikaScenes |
| Minimax Hailuo V2.3 Pro | `minimax-hailuo-v2-3-pro-image-to-video` | 高保真 |
| Sora 2 I2V | `sora-2-image-to-video` | 顶级质量 |
| Veo 3.1 I2V | `veo3-1-image-to-video` | Google 最新 |
| Runway Gen4 Turbo | `gen4-turbo` | 快速、电影级质量 |
| Veed Fabric 1.0 | `veed-fabric-1-0` | 社交媒体 |

### 转场与特效

| Model | Slug | Best For |
|-------|------|----------|
| Pixverse v5.6 Transition | `pixverse-v5-6-transition` | 平滑转场 |
| Pika v2.2 PikaScenes | `pika-v2-2-pikascenes` | 场景特效 |
| Pixverse v4.5 Effect | `pixverse-v4-5-effect` | 视频特效 |
| Veo 3.1 First Last Frame | `veo3-1-first-last-frame-to-video` | 插值 |

### 动作控制与动画

| Model | Slug | Best For |
|-------|------|----------|
| Kling v2.6 Pro Motion | `kling-v2-6-pro-motion-control` | 专业动作控制 |
| Kling v2.6 Standard Motion | `kling-v2-6-standard-motion-control` | 标准动作 |
| Motion Fast | `motion-fast` | 快速动作迁移 |
| Motion Video 14B | `motion-video-14b` | 高质量动作 |
| Wan v2.6 R2V | `wan-v2-6-reference-to-video` | 基于参考 |
| Kling O1 Reference I2V | `kling-o1-reference-image-to-video` | 基于参考 |

### 头部说话与口型同步

| Model | Slug | Best For |
|-------|------|----------|
| Bytedance Omnihuman v1.5 | `bytedance-omnihuman-v1-5` | 全身动画 |
| Creatify Aurora | `creatify-aurora` | 音频驱动头像 |
| Infinitalk I2V | `infinitalk-image-to-video` | 图像说话头像 |
| Infinitalk V2V | `infinitalk-video-to-video` | 视频说话头像 |
| Sync Lipsync v2 Pro | `sync-lipsync-v2-pro` | 口型同步 |
| Kling Avatar v2 Pro | `kling-avatar-v2-pro` | 专业头像 |
| Kling Avatar v2 Standard | `kling-avatar-v2-standard` | 标准头像 |
| Echomimic V3 | `echomimic-v3` | 面部动画 |
| Stable Avatar | `stable-avatar` | 稳定说话头像 |

## 预测流程

1. **检查模型** `GET https://api.eachlabs.ai/v1/model?slug=<slug>` —— 验证模型是否存在，并返回包含确切输入参数的 `request_schema`。在创建预测之前务必执行此步骤，以确保输入正确。
2. **POST** `https://api.eachlabs.ai/v1/prediction`，附带模型 slug、版本 `"0.0.1"` 以及与 schema 匹配的输入参数
3. **轮询** `GET https://api.eachlabs.ai/v1/prediction/{id}`，直到状态为 `"success"` 或 `"failed"`
4. **提取**响应中的输出视频 URL

## 示例

### 使用 Wan v2.6 Flash 进行图像转视频

```bash
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "wan-v2-6-image-to-video-flash",
    "version": "0.0.1",
    "input": {
      "image_url": "https://example.com/photo.jpg",
      "prompt": "The person turns to face the camera and smiles",
      "duration": "5",
      "resolution": "1080p"
    }
  }'
```

### 使用 Pixverse 进行视频转场

```bash
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "pixverse-v5-6-transition",
    "version": "0.0.1",
    "input": {
      "prompt": "Smooth morphing transition between the two images",
      "first_image_url": "https://example.com/start.jpg",
      "end_image_url": "https://example.com/end.jpg",
      "duration": "5",
      "resolution": "720p"
    }
  }'
```

### 使用 Kling v2.6 进行动作控制

```bash
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "kling-v2-6-pro-motion-control",
    "version": "0.0.1",
    "input": {
      "image_url": "https://example.com/character.jpg",
      "video_url": "https://example.com/dance-reference.mp4",
      "character_orientation": "video"
    }
  }'
```

### 使用 Omnihuman 制作说话头像

```bash
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "bytedance-omnihuman-v1-5",
    "version": "0.0.1",
    "input": {
      "image_url": "https://example.com/portrait.jpg",
      "audio_url": "https://example.com/speech.mp3",
      "resolution": "1080p"
    }
  }'
```

## 提示词技巧

- 对动作要具体："camera slowly pans left" 而非 "nice camera movement"
- 包含风格关键词："cinematic"、"anime"、"3D animation"、"cyberpunk"
- 描述节奏："slow motion"、"time-lapse"、"fast-paced"
- 对于图像转视频，描述相对于静态图像应发生哪些变化
- 使用负向提示词来避免不需要的元素（在受支持的情况下）

## 参数参考

有关每个模型的完整参数详情，请参阅 [references/MODELS.md](references/MODELS.md)。
