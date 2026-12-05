---
name: grok-imagine-video
description: |
  xAI Grok Imagine API 集成，用于图像生成、文本转视频、图像转视频以及通过自然语言进行编辑。当您需要根据文本提示生成图像或视频、编辑现有图像、将静态图像动画化为视频或使用自然语言指令编辑现有视频时使用。支持跨消息传递平台的对话生成，具有异步轮询、进度更新和自动交付。
description_en: "xAI Grok Imagine API integration for image generation, text-to-video, image-to-video, and editing via natural language. Use when you need to generate images or videos from text prompts, edit existing images, animate still images into videos, or edit existing videos with natural language instructions. Supports conversational generation across messaging platforms with async polling, progress updates, and automatic delivery."
description_ar: "تكامل xAI Grok Imagine API لتوليد الصور وتحويل النص إلى فيديو وتحويل الصورة إلى فيديو والتحرير عبر اللغة الطبيعية. يُستخدم عندما تحتاج إلى توليد صورة أو فيديو من موجه نصي، أو تحرير صورة موجودة، أو تحريك صورة ثابتة إلى فيديو، أو تحرير فيديو موجود بتعليمات لغوية طبيعية. يدعم التوليد الحواري عبر منصات المراسلة، مع استطلاع غير متزامن وتحديثات تقدم وتسليم تلقائي."
description_ms: "Integrasi xAI Grok Imagine API untuk penjanaan imej, teks ke video, imej ke video dan penyuntingan melalui bahasa semula jadi. Gunakan apabila anda perlu menjana imej atau video daripada gesaan teks, menyunting imej sedia ada, menganimasikan imej pegun menjadi video atau menyunting video sedia ada dengan arahan bahasa semula jadi. Menyokong penjanaan Sembang merentas platform pemesejan, dengan pengundian tak segerak, kemas kini kemajuan dan penghantaran automatik."
description_vi: "Tích hợp xAI Grok Imagine API, dùng để tạo hình ảnh, chuyển văn bản thành video, chuyển hình ảnh thành video và chỉnh sửa bằng ngôn ngữ tự nhiên. Dùng khi bạn cần tạo hình ảnh hoặc video từ lời nhắc văn bản, chỉnh sửa hình ảnh hiện có, tạo hoạt ảnh cho hình ảnh tĩnh thành video hoặc chỉnh sửa video hiện có bằng lệnh ngôn ngữ tự nhiên. Hỗ trợ tạo Trò chuyện trên các nền tảng nhắn tin, với thăm dò không đồng bộ, cập nhật tiến độ và giao hàng tự động."
metadata: {"openclaw": {"requires": {"env": ["XAI_API_KEY"]}, "primaryEnv": "XAI_API_KEY"}}
---

# Grok Imagine Video

Generate videos using xAI's Grok Imagine API directly from your messaging interface.

## Setup

**Important:** You need your own xAI API key. Get it from https://console.x.ai/

For full installation instructions, see [README.md](README.md)

Quick setup:
```bash
# Set your xAI API key (YOUR key, not pre-configured)
export XAI_API_KEY="your-api-key-here"
```

## Capabilities

- **Text-to-image**: Generate images from text descriptions (up to 10 variations)
- **Image editing**: Modify images using natural language
- **Text-to-video**: Create videos from text descriptions
- **Image-to-video**: Animate static images into motion
- **Video editing**: Modify videos using natural language
- **Async generation**: Handles long-running video jobs with polling
- **Auto-delivery**: Downloads and delivers images/videos via chat

## Workflow

### 1. Image Generation

User says: "Create an image of a cyberpunk cityscape at night"

```bash
python3 - << 'EOF'
import os
import sys
sys.path.insert(0, 'scripts')
from grok_video_api import GrokImagineVideoClient

client = GrokImagineVideoClient(os.getenv("XAI_API_KEY"))
result = client.generate_image("A cyberpunk cityscape at night, neon lights reflecting on wet streets")
print(f"Image URL: {result}")
EOF
```

Images are generated instantly (no polling needed). Download promptly as URLs are temporary.

### 1b. Image Editing

User says: "Edit this image — make it look like a watercolor"

```bash
python3 - << 'EOF'
import os
import sys
sys.path.insert(0, 'scripts')
from grok_video_api import GrokImagineVideoClient

client = GrokImagineVideoClient(os.getenv("XAI_API_KEY"))
result = client.edit_image(
    image_url="https://example.com/photo.jpg",
    prompt="Make it look like a watercolor painting"
)
print(f"Edited image: {result}")
EOF
```

### 2. Text-to-Video

User says: "Generate a video of a sunset over the ocean"

```bash
# Use the Python client
python3 - << 'EOF'
import os
import sys
sys.path.insert(0, 'scripts')
from grok_video_api import GrokImagineVideoClient

client = GrokImagineVideoClient(os.getenv("XAI_API_KEY"))
result = client.text_to_video("A beautiful sunset over the ocean", duration=10)
print(f"Job started: {result['job_id']}")
EOF
```

### 3. Wait for Video Completion

Video generation takes 1-3 minutes. Poll with progress:

```bash
python3 - << 'EOF'
import os
import sys
sys.path.insert(0, 'scripts')
from grok_video_api import GrokImagineVideoClient

client = GrokImagineVideoClient(os.getenv("XAI_API_KEY"))

def progress(response):
    print(f"Polling... {'Done!' if 'video' in response else 'Pending'}")

final = client.wait_for_completion("request-id-here", progress_callback=progress)
print(f"Video ready: {final['video']['url']}")
EOF
```

### 4. Download and Deliver

Download the completed video to the workspace:

```bash
python3 - << 'EOF'
import os
import sys
sys.path.insert(0, 'scripts')
from grok_video_api import GrokImagineVideoClient

client = GrokImagineVideoClient(os.getenv("XAI_API_KEY"))
output = "/data/workspace/videos/sunset.mp4"
client.download_video(final, output)  # pass the full response dict
print(f"Downloaded: {output}")
EOF
```

## Image-to-Video

Animate an image:

```python
from grok_video_api import GrokImagineVideoClient

client = GrokImagineVideoClient(api_key)
result = client.image_to_video(
    image_url="https://example.com/photo.jpg",
    prompt="Make the clouds move slowly",
    duration=10
)
```

## Video Editing

Edit an existing video:

```python
result = client.edit_video(
    video_url="https://example.com/source.mp4",
    edit_prompt="Add a warm sunset filter and slow down to 50% speed"
)
```

## Configuration

**Important:** Get your own API key from https://console.x.ai/ - do NOT use pre-configured keys.

```bash
export XAI_API_KEY="sk-..."
```

For OpenClaw integration, add to workspace `.env` or manage via gateway config.

See [README.md](README.md) for complete setup instructions.

## Error Handling

Common errors and responses:

- **Unauthorized / API key not set**: → Get your key from https://console.x.ai/ and set `export XAI_API_KEY="your-key"` - See README.md for details
- **Rate limit**: "Too many requests" → Wait and retry
- **Content policy**: "Prompt violates content policies" → Rephrase prompt
- **Timeout**: Job took too long → Reduce duration or complexity

Always wrap API calls in try/except and provide user-friendly messages.

## Best Practices

**Prompt engineering (images):**
- Be descriptive: "A collage of London landmarks in a stenciled street-art style"
- Specify style: "Watercolor painting of a mountain lake at dawn"
- Use multiple variations (`n=4`) to explore interpretations

**Prompt engineering (videos):**
- Be specific: "A golden retriever running through a sunny meadow"
- Include camera movement: "Slow pan from left to right"
- Specify lighting: "Warm golden hour lighting"

**Performance:**
- Images generate instantly — no polling needed
- Use 480p for faster video generation, 720p for higher quality
- Keep videos under 10 seconds unless essential
- Start with text-to-video, then edit if needed

**User experience:**
- Images: deliver immediately after generation
- Videos: send progress updates: "Generating video... 45% complete"
- Estimate time for videos: "This takes about 2-3 minutes"
- Confirm delivery: "Here's your image/video!"

## Limits

- Images per request: 1-10
- Video duration: 1-15 seconds
- Video resolution: 480p (default) or 720p
- Rate limit: 60 requests/minute
- Max concurrent jobs: 15

See [references/api_reference.md](references/api_reference.md) for full API documentation.

## Integration with Other Skills

- Combine with `ffmpeg-video-editor` for post-processing (trimming, concatenation, filters)
- Use `fal-ai` for additional video effects
- Integrate with `image-generation` skills for source images

## Troubleshooting

**Job stuck in "pending"**: Check API key and quota

**Video generation slow**: Try 720p instead of 1080p

**Failed jobs**: Check error_code in response; see API reference

**Download errors**: Verify video_url is accessible and has not expired

---

## 中文说明

# Grok Imagine Video

直接从你的消息界面使用 xAI 的 Grok Imagine API 生成视频。

## 设置

**重要：** 你需要自己的 xAI API 密钥。从 https://console.x.ai/ 获取。

完整安装说明请参见 [README.md](README.md)

快速设置：
```bash
# Set your xAI API key (YOUR key, not pre-configured)
export XAI_API_KEY="your-api-key-here"
```

## 能力

- **文本转图像**：根据文本描述生成图像（最多 10 个变体）
- **图像编辑**：使用自然语言修改图像
- **文本转视频**：根据文本描述创建视频
- **图像转视频**：将静态图像动画化为动态影像
- **视频编辑**：使用自然语言修改视频
- **异步生成**：通过轮询处理长时间运行的视频任务
- **自动交付**：通过聊天下载并交付图像/视频

## 工作流

### 1. 图像生成

用户说：“Create an image of a cyberpunk cityscape at night”

```bash
python3 - << 'EOF'
import os
import sys
sys.path.insert(0, 'scripts')
from grok_video_api import GrokImagineVideoClient

client = GrokImagineVideoClient(os.getenv("XAI_API_KEY"))
result = client.generate_image("A cyberpunk cityscape at night, neon lights reflecting on wet streets")
print(f"Image URL: {result}")
EOF
```

图像即时生成（无需轮询）。请及时下载，因为 URL 是临时的。

### 1b. 图像编辑

用户说：“Edit this image — make it look like a watercolor”

```bash
python3 - << 'EOF'
import os
import sys
sys.path.insert(0, 'scripts')
from grok_video_api import GrokImagineVideoClient

client = GrokImagineVideoClient(os.getenv("XAI_API_KEY"))
result = client.edit_image(
    image_url="https://example.com/photo.jpg",
    prompt="Make it look like a watercolor painting"
)
print(f"Edited image: {result}")
EOF
```

### 2. 文本转视频

用户说：“Generate a video of a sunset over the ocean”

```bash
# Use the Python client
python3 - << 'EOF'
import os
import sys
sys.path.insert(0, 'scripts')
from grok_video_api import GrokImagineVideoClient

client = GrokImagineVideoClient(os.getenv("XAI_API_KEY"))
result = client.text_to_video("A beautiful sunset over the ocean", duration=10)
print(f"Job started: {result['job_id']}")
EOF
```

### 3. 等待视频完成

视频生成需要 1-3 分钟。带进度轮询：

```bash
python3 - << 'EOF'
import os
import sys
sys.path.insert(0, 'scripts')
from grok_video_api import GrokImagineVideoClient

client = GrokImagineVideoClient(os.getenv("XAI_API_KEY"))

def progress(response):
    print(f"Polling... {'Done!' if 'video' in response else 'Pending'}")

final = client.wait_for_completion("request-id-here", progress_callback=progress)
print(f"Video ready: {final['video']['url']}")
EOF
```

### 4. 下载与交付

将完成的视频下载到工作区：

```bash
python3 - << 'EOF'
import os
import sys
sys.path.insert(0, 'scripts')
from grok_video_api import GrokImagineVideoClient

client = GrokImagineVideoClient(os.getenv("XAI_API_KEY"))
output = "/data/workspace/videos/sunset.mp4"
client.download_video(final, output)  # pass the full response dict
print(f"Downloaded: {output}")
EOF
```

## 图像转视频

将图像动画化：

```python
from grok_video_api import GrokImagineVideoClient

client = GrokImagineVideoClient(api_key)
result = client.image_to_video(
    image_url="https://example.com/photo.jpg",
    prompt="Make the clouds move slowly",
    duration=10
)
```

## 视频编辑

编辑现有视频：

```python
result = client.edit_video(
    video_url="https://example.com/source.mp4",
    edit_prompt="Add a warm sunset filter and slow down to 50% speed"
)
```

## 配置

**重要：** 从 https://console.x.ai/ 获取你自己的 API 密钥——请勿使用预配置的密钥。

```bash
export XAI_API_KEY="sk-..."
```

对于 OpenClaw 集成，请添加到工作区的 `.env` 中，或通过网关配置进行管理。

完整设置说明请参见 [README.md](README.md)。

## 错误处理

常见错误及响应：

- **未授权 / API 密钥未设置**：→ 从 https://console.x.ai/ 获取你的密钥并设置 `export XAI_API_KEY="your-key"` - 详见 README.md
- **速率限制**："Too many requests" → 等待后重试
- **内容策略**："Prompt violates content policies" → 重新措辞提示
- **超时**：任务耗时过长 → 减少时长或复杂度

务必将 API 调用包裹在 try/except 中，并提供用户友好的消息。

## 最佳实践

**提示词工程（图像）：**
- 描述要详尽："A collage of London landmarks in a stenciled street-art style"
- 指定风格："Watercolor painting of a mountain lake at dawn"
- 使用多个变体（`n=4`）以探索不同诠释

**提示词工程（视频）：**
- 要具体："A golden retriever running through a sunny meadow"
- 包含镜头运动："Slow pan from left to right"
- 指定光照："Warm golden hour lighting"

**性能：**
- 图像即时生成——无需轮询
- 使用 480p 加快视频生成，使用 720p 获得更高质量
- 除非必要，否则将视频时长控制在 10 秒以内
- 从文本转视频开始，然后按需编辑

**用户体验：**
- 图像：生成后立即交付
- 视频：发送进度更新："Generating video... 45% complete"
- 估算视频时间："This takes about 2-3 minutes"
- 确认交付："Here's your image/video!"

## 限制

- 每次请求的图像数：1-10
- 视频时长：1-15 秒
- 视频分辨率：480p（默认）或 720p
- 速率限制：60 次请求/分钟
- 最大并发任务数：15

完整 API 文档请参见 [references/api_reference.md](references/api_reference.md)。

## 与其他技能的集成

- 与 `ffmpeg-video-editor` 结合用于后期处理（剪裁、拼接、滤镜）
- 使用 `fal-ai` 添加额外的视频效果
- 与 `image-generation` 技能集成以获取源图像

## 故障排查

**任务卡在 "pending"**：检查 API 密钥和配额

**视频生成缓慢**：尝试用 720p 替代 1080p

**任务失败**：检查响应中的 error_code；参见 API 参考

**下载错误**：确认 video_url 可访问且未过期
