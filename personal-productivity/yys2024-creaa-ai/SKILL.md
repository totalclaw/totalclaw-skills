---
name: creaa-ai
description: Creaa AI - 生成和编辑图像，并通过 Creaa.ai API 生成视频。文本转图像、图像编辑、文本转视频、图像转视频，具有多种 AI 模型。
description_en: "Creaa AI - Generate and edit images and generate videos with Creaa.ai API. Text to image, image editing, text to video, image to video, with multiple AI models."
description_ar: "Creaa AI - إنشاء وتحرير الصور وإنشاء مقاطع الفيديو باستخدام Creaa.ai API. تحويل النص إلى صورة، تحرير الصور، تحويل النص إلى فيديو، تحويل الصورة إلى فيديو، باستخدام نماذج الذكاء الاصطناعي المتعددة."
description_ms: "Creaa AI - jana dan edit imej, serta jana video melalui Creaa.ai API. Teks ke imej, suntingan imej, teks ke video, imej ke video, dengan pelbagai model AI."
description_vi: "Creaa AI - Tạo và chỉnh sửa hình ảnh, đồng thời tạo video qua API Creaa.ai. Văn bản thành hình ảnh, chỉnh sửa hình ảnh, văn bản thành video, hình ảnh thành video, với nhiều mô hình AI."
user-invocable: true
homepage: https://creaa.ai
---
metadata: {"openclaw":{"requires":{"env":["CREAA_API_KEY"]},"primaryEnv":"CREAA_API_KEY"}}

# Creaa AI - Image, Edit & Video Generation

Generate and edit AI images, and generate AI videos directly from your terminal using the Creaa API.

Get your API key at: https://creaa.ai/profile -> API Keys
Top up API credits at: https://creaa.ai/pricing

## Available Models

### Image Models

| Model ID | Name | Credits/Image | Free Daily | Default Ratio | Max Ref Images | Capabilities |
|----------|------|--------------|-----------|---------------|----------------|-------------|
| `seedream-5.0` | Seedream 5.0 | 4 | 10 | 1:1 | 4 | text_to_image, image_to_image |
| `nano-banana-2` | Nano Banana 2 | 10 | 5 | auto | 14 | text_to_image, image_to_image, multi_image_edit |
| `nano-banana-pro` | Nano Banana Pro | 20 | 1 | auto | 10 | text_to_image, image_to_image, multi_image_edit |
| `gpt-image-1.5` | GPT Image 1.5 | 15 | 0 | 1:1 | 10 | text_to_image, image_to_image, multi_image_edit |
| `z-image-turbo` | Z-Image Turbo | 1 | - | 1:1 | - | text_to_image |

**Aspect ratio options per model:**
- `seedream-5.0`: auto, 1:1, 3:4, 4:3, 16:9, 9:16, 2:3, 3:2, 21:9
- `nano-banana-2` / `nano-banana-pro`: auto, 1:1, 9:16, 16:9, 3:2, 2:3
- `gpt-image-1.5`: 1:1, 3:2, 2:3
- `z-image-turbo`: 1:1, 9:16, 16:9

### Video Models

| Model ID | Name | Credits/sec | Durations (sec) | Default Duration | Capabilities |
|----------|------|------------|-----------------|-----------------|-------------|
| `veo-3.1` | Veo 3.1 | 22 | 8 | 8 | text_to_video, image_to_video |
| `seedance-2.0` | Seedance 2.0 | 25 | 5, 10, 15 | 5 | text_to_video, image_to_video |
| `sora-2-pro` | Sora 2 Pro | 12 | 4, 8, 12, 16, 20 | 12 | text_to_video, image_to_video |
| `seedance-1.5-pro` | Seedance 1.5 Pro | 12 | 5, 8, 12 | 5 | text_to_video, image_to_video, first_last_frame |
| `kling-3.0` | Kling 3.0 | 25 | 5, 10, 15 | 5 | text_to_video, image_to_video |
| `hailuo-2.3` | Hailuo 2.3 | 25 | 6, 10 | 6 | text_to_video, image_to_video |
| `runway-gen-4.5` | Runway Gen-4.5 | 30 | 5, 10 | 5 | image_to_video |

**Aspect ratio options per model:**
- `veo-3.1`: 16:9, 9:16
- `seedance-2.0`: 9:16, 16:9, 1:1, 3:4, 4:3
- `sora-2-pro`: 9:16, 16:9
- `seedance-1.5-pro`: 9:16, 16:9, 1:1, 3:4, 4:3
- `kling-3.0`: 16:9, 9:16
- `hailuo-2.3`: 9:16, 16:9
- `runway-gen-4.5`: 16:9, 9:16, 1:1, 4:3, 3:4, 21:9

## Available Commands

All generation and edit tasks are asynchronous: submit a task, get a `task_id`, then poll for results.

### Generate Image

**Step 1: Submit task**
```bash
curl -s -X POST "https://creaa.ai/api/open/v1/images/generate" \
  -H "Authorization: Bearer $CREAA_API_KEY" \
  -H "Content-Type: application/json" \
  -H "X-Source: openclaw" \
  -d '{
    "prompt": "<user prompt here>",
    "model": "<model_id>",
    "aspect_ratio": "<ratio>",
    "n": <count>
  }'
```

**Parameters:**
- `prompt` (required): Image description
- `model` (optional): Model ID from the image models table above. Default: `nano-banana-2`
- `aspect_ratio` (optional): Aspect ratio like `1:1`, `16:9`, `9:16`. Must match the model's supported ratios. Default varies by model.
- `n` (optional): Number of images, 1-4. Default 1

**Response:**
```json
{
  "success": true,
  "task_id": "abc123-def456",
  "task_type": "image",
  "model": "nano-banana-2"
}
```

**Step 2: Poll status** (wait 5-10 seconds between polls for images)
```bash
curl -s "https://creaa.ai/api/open/v1/tasks/<task_id>" \
  -H "Authorization: Bearer $CREAA_API_KEY" \
  -H "X-Source: openclaw"
```

**Status Response (completed):**
```json
{
  "success": true,
  "task_id": "abc123-def456",
  "status": "completed",
  "progress": 1.0,
  "result_url": "https://...",
  "result_urls": ["https://...", "https://..."]
}
```

Image generation typically takes 10-60 seconds. Poll every 5 seconds.

### Edit Image

Use this endpoint for:
- Single-image edit: `image_url` or `image_data` (base64)
- Multi-image reference edit / composition: `image_urls` or `image_data_list` (base64)

**Step 1: Submit task (with URL)**
```bash
curl -s -X POST "https://creaa.ai/api/open/v1/images/edit" \
  -H "Authorization: Bearer $CREAA_API_KEY" \
  -H "Content-Type: application/json" \
  -H "X-Source: openclaw" \
  -d '{
    "prompt": "<edit prompt here>",
    "image_url": "https://...",
    "model": "<model_id>",
    "aspect_ratio": "<ratio>",
    "n": <count>
  }'
```

**Step 1: Submit task (with base64 image data)**
```bash
curl -s -X POST "https://creaa.ai/api/open/v1/images/edit" \
  -H "Authorization: Bearer $CREAA_API_KEY" \
  -H "Content-Type: application/json" \
  -H "X-Source: openclaw" \
  -d '{
    "prompt": "<edit prompt here>",
    "image_data": "data:image/png;base64,iVBOR...",
    "model": "<model_id>",
    "aspect_ratio": "<ratio>",
    "n": <count>
  }'
```

**Single-image edit parameters:**
- `prompt` (required): Edit instruction
- `image_url` (option A): Public source image URL
- `image_data` (option B): Base64-encoded image data. Supports `data:image/png;base64,...` prefix or raw base64 string. Max 20MB.
- `model` (optional): Model ID from the image models table above. Default: `nano-banana-2`
- `aspect_ratio` (optional): Must match the model's supported ratios
- `n` (optional): Number of output images, 1-4. Default 1

Provide either `image_url` or `image_data` for single-image edit. If both are provided, `image_url` takes priority.

**Multi-image edit / composition example:**
```bash
curl -s -X POST "https://creaa.ai/api/open/v1/images/edit" \
  -H "Authorization: Bearer $CREAA_API_KEY" \
  -H "Content-Type: application/json" \
  -H "X-Source: openclaw" \
  -d '{
    "prompt": "<combine these references into one result>",
    "image_urls": ["https://...", "https://..."],
    "model": "nano-banana-2",
    "aspect_ratio": "16:9",
    "n": 1
  }'
```

You can also use `image_data_list` with base64 strings instead of `image_urls`.

**Multi-image edit notes:**
- `image_urls` or `image_data_list`: 2-N images, where N depends on the model
- Max reference images by model:
  - `seedream-5.0`: up to 4 input images
  - `nano-banana-2`: up to 14 input images
  - `nano-banana-pro`: up to 10 input images
  - `gpt-image-1.5`: up to 10 input images
- Only models with `multi_image_edit` capability support this mode
- URLs must be public `http(s)` URLs; base64 data is uploaded to storage automatically

**Response:**
```json
{
  "success": true,
  "task_id": "abc123-def456",
  "task_type": "image_edit",
  "model": "nano-banana-2"
}
```

**Step 2: Poll status**
```bash
curl -s "https://creaa.ai/api/open/v1/tasks/<task_id>" \
  -H "Authorization: Bearer $CREAA_API_KEY" \
  -H "X-Source: openclaw"
```

**Status Response (completed):**
```json
{
  "success": true,
  "task_id": "abc123-def456",
  "status": "completed",
  "progress": 1.0,
  "result_url": "https://...",
  "result_urls": ["https://...", "https://..."]
}
```

Image editing typically takes 10-90 seconds. Poll every 5 seconds.

### Generate Video

**Step 1: Submit task**
```bash
curl -s -X POST "https://creaa.ai/api/open/v1/videos/generate" \
  -H "Authorization: Bearer $CREAA_API_KEY" \
  -H "Content-Type: application/json" \
  -H "X-Source: openclaw" \
  -d '{
    "prompt": "<user prompt here>",
    "model": "<model_id>",
    "mode": "<text_to_video|image_to_video>",
    "duration": <seconds>,
    "aspect_ratio": "<ratio>"
  }'
```

**Parameters:**
- `prompt` (required): Video description
- `model` (optional): Model ID from the video models table above. Default: `veo-3.1`
- `mode` (optional): `text_to_video` (default) or `image_to_video`
- `image_url` (option A, required for image_to_video): URL of the source image
- `image_data` (option B, required for image_to_video): Base64-encoded image data. Supports `data:image/png;base64,...` prefix or raw base64 string. Max 20MB.
- `duration` (optional): Duration in seconds, must match the model's supported durations. Default varies by model.
- `aspect_ratio` (optional): e.g. `16:9`, `9:16`, `1:1`. Must match the model's supported ratios.

For `image_to_video` mode, provide either `image_url` or `image_data`. If both are provided, `image_url` takes priority.

**Response:**
```json
{
  "success": true,
  "task_id": "abc123-def456",
  "task_type": "video",
  "model": "veo-3.1"
}
```

**Step 2: Poll status** (wait 15 seconds between polls for videos)
```bash
curl -s "https://creaa.ai/api/open/v1/tasks/<task_id>" \
  -H "Authorization: Bearer $CREAA_API_KEY" \
  -H "X-Source: openclaw"
```

**Status Response (completed):**
```json
{
  "success": true,
  "task_id": "abc123-def456",
  "status": "completed",
  "progress": 1.0,
  "result_url": "https://..."
}
```

Status values: `pending` -> `processing` -> `completed` or `failed`.
Video generation typically takes 60-300 seconds. Poll every 15 seconds.

### Unified Task Status Endpoint
Image generation, image edit, and video tasks all use the same status endpoint:
```bash
curl -s "https://creaa.ai/api/open/v1/tasks/<task_id>" \
  -H "Authorization: Bearer $CREAA_API_KEY" \
  -H "X-Source: openclaw"
```

Keep polling until `status` is `completed` or `failed`.
- For images: poll every 5 seconds
- For videos: poll every 15 seconds

### List Available Models
```bash
curl -s "https://creaa.ai/api/open/v1/models" \
  -H "Authorization: Bearer $CREAA_API_KEY" \
  -H "X-Source: openclaw"
```

Returns full model catalog with pricing, supported aspect ratios/durations, capabilities, and `max_upload_images` for image-edit models.

### Check Usage
```bash
curl -s "https://creaa.ai/api/open/v1/usage" \
  -H "Authorization: Bearer $CREAA_API_KEY" \
  -H "X-Source: openclaw"
```

Usage is tracked against the API key's own credit pool (`api_credits`), not the website account balance.

## Billing Notes

- Open API requests charge the API key credit pool, not the user's main website balance.
- If task submission fails before the job is queued, credits are refunded immediately.
- If a queued task fails, credits are refunded automatically.
- For image generation and image editing, partial success is billed by successful outputs; unused credits are refunded automatically.
- For video generation, successful jobs keep the full charge; failed jobs are refunded in full.

## Model Selection Tips

**Image models:**
- `seedream-5.0` - Best quality, great default choice (10 free daily)
- `nano-banana-2` - Best default for multi-image editing / composition (5 free daily)
- `nano-banana-pro` - Higher quality image editing (1 free daily)
- `gpt-image-1.5` - Strong image editing option via Replicate-backed path
- `z-image-turbo` - Free, fastest generation

**Video models:**
- `veo-3.1` - Highest quality, 8s fixed duration (22 credits/sec)
- `sora-2-pro` - Best value with long durations up to 20s (12 credits/sec)
- `seedance-1.5-pro` - Affordable with first_last_frame support (12 credits/sec)
- `seedance-2.0` - High quality, flexible durations (25 credits/sec)
- `runway-gen-4.5` - Image-to-video only, high quality

## Error Handling

If any API call returns `"success": false`, display the error message to the user. Common errors:
- `invalid_api_key`: The API key is missing or wrong. User should check their key at https://creaa.ai/profile
- `rate_limit_exceeded`: Too many requests per minute. Wait and retry.
- `Insufficient credits`: Not enough credits. User should top up at https://creaa.ai/pricing
- `Only public http(s) image URLs are allowed`: The image URL points to localhost, private network, or a non-http(s) source.
- `Model <id> does not support multi_image_edit`: The requested model can edit a single image but cannot do multi-image composition.

---

## 中文说明

# Creaa AI - 图像、编辑与视频生成

使用 Creaa API 直接从你的终端生成和编辑 AI 图像，并生成 AI 视频。

在以下地址获取你的 API 密钥：https://creaa.ai/profile -> API Keys
在以下地址充值 API 额度：https://creaa.ai/pricing

## 可用模型

### 图像模型

| Model ID | 名称 | 额度/张 | 每日免费 | 默认比例 | 最大参考图数 | 能力 |
|----------|------|--------------|-----------|---------------|----------------|-------------|
| `seedream-5.0` | Seedream 5.0 | 4 | 10 | 1:1 | 4 | text_to_image, image_to_image |
| `nano-banana-2` | Nano Banana 2 | 10 | 5 | auto | 14 | text_to_image, image_to_image, multi_image_edit |
| `nano-banana-pro` | Nano Banana Pro | 20 | 1 | auto | 10 | text_to_image, image_to_image, multi_image_edit |
| `gpt-image-1.5` | GPT Image 1.5 | 15 | 0 | 1:1 | 10 | text_to_image, image_to_image, multi_image_edit |
| `z-image-turbo` | Z-Image Turbo | 1 | - | 1:1 | - | text_to_image |

**各模型的宽高比选项：**
- `seedream-5.0`: auto, 1:1, 3:4, 4:3, 16:9, 9:16, 2:3, 3:2, 21:9
- `nano-banana-2` / `nano-banana-pro`: auto, 1:1, 9:16, 16:9, 3:2, 2:3
- `gpt-image-1.5`: 1:1, 3:2, 2:3
- `z-image-turbo`: 1:1, 9:16, 16:9

### 视频模型

| Model ID | 名称 | 额度/秒 | 时长（秒） | 默认时长 | 能力 |
|----------|------|------------|-----------------|-----------------|-------------|
| `veo-3.1` | Veo 3.1 | 22 | 8 | 8 | text_to_video, image_to_video |
| `seedance-2.0` | Seedance 2.0 | 25 | 5, 10, 15 | 5 | text_to_video, image_to_video |
| `sora-2-pro` | Sora 2 Pro | 12 | 4, 8, 12, 16, 20 | 12 | text_to_video, image_to_video |
| `seedance-1.5-pro` | Seedance 1.5 Pro | 12 | 5, 8, 12 | 5 | text_to_video, image_to_video, first_last_frame |
| `kling-3.0` | Kling 3.0 | 25 | 5, 10, 15 | 5 | text_to_video, image_to_video |
| `hailuo-2.3` | Hailuo 2.3 | 25 | 6, 10 | 6 | text_to_video, image_to_video |
| `runway-gen-4.5` | Runway Gen-4.5 | 30 | 5, 10 | 5 | image_to_video |

**各模型的宽高比选项：**
- `veo-3.1`: 16:9, 9:16
- `seedance-2.0`: 9:16, 16:9, 1:1, 3:4, 4:3
- `sora-2-pro`: 9:16, 16:9
- `seedance-1.5-pro`: 9:16, 16:9, 1:1, 3:4, 4:3
- `kling-3.0`: 16:9, 9:16
- `hailuo-2.3`: 9:16, 16:9
- `runway-gen-4.5`: 16:9, 9:16, 1:1, 4:3, 3:4, 21:9

## 可用命令

所有生成和编辑任务都是异步的：提交任务，获取一个 `task_id`，然后轮询结果。

### 生成图像

**第 1 步：提交任务**
```bash
curl -s -X POST "https://creaa.ai/api/open/v1/images/generate" \
  -H "Authorization: Bearer $CREAA_API_KEY" \
  -H "Content-Type: application/json" \
  -H "X-Source: openclaw" \
  -d '{
    "prompt": "<user prompt here>",
    "model": "<model_id>",
    "aspect_ratio": "<ratio>",
    "n": <count>
  }'
```

**参数：**
- `prompt`（必需）：图像描述
- `model`（可选）：上方图像模型表中的模型 ID。默认：`nano-banana-2`
- `aspect_ratio`（可选）：宽高比，如 `1:1`、`16:9`、`9:16`。必须与模型支持的比例匹配。默认值因模型而异。
- `n`（可选）：图像数量，1-4。默认 1

**响应：**
```json
{
  "success": true,
  "task_id": "abc123-def456",
  "task_type": "image",
  "model": "nano-banana-2"
}
```

**第 2 步：轮询状态**（图像每次轮询间隔等待 5-10 秒）
```bash
curl -s "https://creaa.ai/api/open/v1/tasks/<task_id>" \
  -H "Authorization: Bearer $CREAA_API_KEY" \
  -H "X-Source: openclaw"
```

**状态响应（已完成）：**
```json
{
  "success": true,
  "task_id": "abc123-def456",
  "status": "completed",
  "progress": 1.0,
  "result_url": "https://...",
  "result_urls": ["https://...", "https://..."]
}
```

图像生成通常需要 10-60 秒。每 5 秒轮询一次。

### 编辑图像

将此端点用于：
- 单图编辑：`image_url` 或 `image_data`（base64）
- 多图参考编辑/合成：`image_urls` 或 `image_data_list`（base64）

**第 1 步：提交任务（使用 URL）**
```bash
curl -s -X POST "https://creaa.ai/api/open/v1/images/edit" \
  -H "Authorization: Bearer $CREAA_API_KEY" \
  -H "Content-Type: application/json" \
  -H "X-Source: openclaw" \
  -d '{
    "prompt": "<edit prompt here>",
    "image_url": "https://...",
    "model": "<model_id>",
    "aspect_ratio": "<ratio>",
    "n": <count>
  }'
```

**第 1 步：提交任务（使用 base64 图像数据）**
```bash
curl -s -X POST "https://creaa.ai/api/open/v1/images/edit" \
  -H "Authorization: Bearer $CREAA_API_KEY" \
  -H "Content-Type: application/json" \
  -H "X-Source: openclaw" \
  -d '{
    "prompt": "<edit prompt here>",
    "image_data": "data:image/png;base64,iVBOR...",
    "model": "<model_id>",
    "aspect_ratio": "<ratio>",
    "n": <count>
  }'
```

**单图编辑参数：**
- `prompt`（必需）：编辑指令
- `image_url`（选项 A）：公开的源图像 URL
- `image_data`（选项 B）：Base64 编码的图像数据。支持 `data:image/png;base64,...` 前缀或原始 base64 字符串。最大 20MB。
- `model`（可选）：上方图像模型表中的模型 ID。默认：`nano-banana-2`
- `aspect_ratio`（可选）：必须与模型支持的比例匹配
- `n`（可选）：输出图像数量，1-4。默认 1

单图编辑时提供 `image_url` 或 `image_data` 之一。如果两者都提供，`image_url` 优先。

**多图编辑/合成示例：**
```bash
curl -s -X POST "https://creaa.ai/api/open/v1/images/edit" \
  -H "Authorization: Bearer $CREAA_API_KEY" \
  -H "Content-Type: application/json" \
  -H "X-Source: openclaw" \
  -d '{
    "prompt": "<combine these references into one result>",
    "image_urls": ["https://...", "https://..."],
    "model": "nano-banana-2",
    "aspect_ratio": "16:9",
    "n": 1
  }'
```

你也可以使用带 base64 字符串的 `image_data_list` 来代替 `image_urls`。

**多图编辑说明：**
- `image_urls` 或 `image_data_list`：2-N 张图像，其中 N 取决于模型
- 各模型的最大参考图数：
  - `seedream-5.0`：最多 4 张输入图像
  - `nano-banana-2`：最多 14 张输入图像
  - `nano-banana-pro`：最多 10 张输入图像
  - `gpt-image-1.5`：最多 10 张输入图像
- 只有具备 `multi_image_edit` 能力的模型才支持此模式
- URL 必须是公开的 `http(s)` URL；base64 数据会自动上传到存储

**响应：**
```json
{
  "success": true,
  "task_id": "abc123-def456",
  "task_type": "image_edit",
  "model": "nano-banana-2"
}
```

**第 2 步：轮询状态**
```bash
curl -s "https://creaa.ai/api/open/v1/tasks/<task_id>" \
  -H "Authorization: Bearer $CREAA_API_KEY" \
  -H "X-Source: openclaw"
```

**状态响应（已完成）：**
```json
{
  "success": true,
  "task_id": "abc123-def456",
  "status": "completed",
  "progress": 1.0,
  "result_url": "https://...",
  "result_urls": ["https://...", "https://..."]
}
```

图像编辑通常需要 10-90 秒。每 5 秒轮询一次。

### 生成视频

**第 1 步：提交任务**
```bash
curl -s -X POST "https://creaa.ai/api/open/v1/videos/generate" \
  -H "Authorization: Bearer $CREAA_API_KEY" \
  -H "Content-Type: application/json" \
  -H "X-Source: openclaw" \
  -d '{
    "prompt": "<user prompt here>",
    "model": "<model_id>",
    "mode": "<text_to_video|image_to_video>",
    "duration": <seconds>,
    "aspect_ratio": "<ratio>"
  }'
```

**参数：**
- `prompt`（必需）：视频描述
- `model`（可选）：上方视频模型表中的模型 ID。默认：`veo-3.1`
- `mode`（可选）：`text_to_video`（默认）或 `image_to_video`
- `image_url`（选项 A，image_to_video 必需）：源图像的 URL
- `image_data`（选项 B，image_to_video 必需）：Base64 编码的图像数据。支持 `data:image/png;base64,...` 前缀或原始 base64 字符串。最大 20MB。
- `duration`（可选）：以秒为单位的时长，必须与模型支持的时长匹配。默认值因模型而异。
- `aspect_ratio`（可选）：例如 `16:9`、`9:16`、`1:1`。必须与模型支持的比例匹配。

对于 `image_to_video` 模式，提供 `image_url` 或 `image_data` 之一。如果两者都提供，`image_url` 优先。

**响应：**
```json
{
  "success": true,
  "task_id": "abc123-def456",
  "task_type": "video",
  "model": "veo-3.1"
}
```

**第 2 步：轮询状态**（视频每次轮询间隔等待 15 秒）
```bash
curl -s "https://creaa.ai/api/open/v1/tasks/<task_id>" \
  -H "Authorization: Bearer $CREAA_API_KEY" \
  -H "X-Source: openclaw"
```

**状态响应（已完成）：**
```json
{
  "success": true,
  "task_id": "abc123-def456",
  "status": "completed",
  "progress": 1.0,
  "result_url": "https://..."
}
```

状态值：`pending` -> `processing` -> `completed` 或 `failed`。
视频生成通常需要 60-300 秒。每 15 秒轮询一次。

### 统一任务状态端点
图像生成、图像编辑和视频任务都使用同一个状态端点：
```bash
curl -s "https://creaa.ai/api/open/v1/tasks/<task_id>" \
  -H "Authorization: Bearer $CREAA_API_KEY" \
  -H "X-Source: openclaw"
```

持续轮询直到 `status` 为 `completed` 或 `failed`。
- 对于图像：每 5 秒轮询一次
- 对于视频：每 15 秒轮询一次

### 列出可用模型
```bash
curl -s "https://creaa.ai/api/open/v1/models" \
  -H "Authorization: Bearer $CREAA_API_KEY" \
  -H "X-Source: openclaw"
```

返回完整的模型目录，包含定价、支持的宽高比/时长、能力，以及图像编辑模型的 `max_upload_images`。

### 检查用量
```bash
curl -s "https://creaa.ai/api/open/v1/usage" \
  -H "Authorization: Bearer $CREAA_API_KEY" \
  -H "X-Source: openclaw"
```

用量是针对 API 密钥自身的额度池（`api_credits`）进行追踪的，而非网站账户余额。

## 计费说明

- Open API 请求扣除 API 密钥的额度池，而非用户的主网站余额。
- 如果任务在排队之前提交失败，额度会立即退还。
- 如果排队中的任务失败，额度会自动退还。
- 对于图像生成和图像编辑，部分成功按成功的输出计费；未使用的额度会自动退还。
- 对于视频生成，成功的任务保留全额扣费；失败的任务全额退还。

## 模型选择技巧

**图像模型：**
- `seedream-5.0` - 质量最佳，绝佳的默认选择（每日 10 次免费）
- `nano-banana-2` - 多图编辑/合成的最佳默认选择（每日 5 次免费）
- `nano-banana-pro` - 更高质量的图像编辑（每日 1 次免费）
- `gpt-image-1.5` - 通过 Replicate 支持路径提供的强大图像编辑选项
- `z-image-turbo` - 免费，生成速度最快

**视频模型：**
- `veo-3.1` - 质量最高，固定 8 秒时长（22 额度/秒）
- `sora-2-pro` - 性价比最佳，时长可达 20 秒（12 额度/秒）
- `seedance-1.5-pro` - 价格实惠，支持 first_last_frame（12 额度/秒）
- `seedance-2.0` - 高质量，时长灵活（25 额度/秒）
- `runway-gen-4.5` - 仅图像转视频，高质量

## 错误处理

如果任何 API 调用返回 `"success": false`，向用户显示错误消息。常见错误：
- `invalid_api_key`：API 密钥缺失或错误。用户应在 https://creaa.ai/profile 检查其密钥
- `rate_limit_exceeded`：每分钟请求过多。等待后重试。
- `Insufficient credits`：额度不足。用户应在 https://creaa.ai/pricing 充值
- `Only public http(s) image URLs are allowed`：图像 URL 指向 localhost、私有网络或非 http(s) 来源。
- `Model <id> does not support multi_image_edit`：请求的模型可以编辑单张图像，但不能进行多图合成。
