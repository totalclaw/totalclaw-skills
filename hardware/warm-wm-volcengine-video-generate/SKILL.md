---
name: volcengine-video-generate
description: 使用volcengine video_generate.py脚本生成视频，需要提供文件名和提示，可选提供第一帧图像（URL或本地路径）。
description_en: "Use the volcengine video_generate.py script to generate a video. You need to provide the file name and prompt. You can optionally provide the first frame image (URL or local path)."
description_ar: "استخدم البرنامج النصي volcengine video_generate.py لإنشاء مقطع فيديو. تحتاج إلى تقديم اسم الملف والمطالبة. يمكنك اختياريًا توفير صورة الإطار الأول (URL أو المسار المحلي)."
description_ms: "Gunakan skrip volcengine video_generate.py untuk menjana video; anda perlu memberikan nama fail dan prompt, dan pilihan untuk memberikan imej bingkai pertama (URL atau laluan setempat)."
description_vi: "Sử dụng script volcengine video_generate.py để tạo video, cần cung cấp tên tệp và gợi ý, tùy chọn cung cấp hình ảnh khung đầu tiên (URL hoặc đường dẫn cục bộ)."
license: Complete terms in LICENSE.txt
---

# Volcengine Video Generate

## Scenarios

When you need to generate a video based on a text description, use this skill. It supports controlling the starting frame of the video using a first frame image (either a URL or a local file path).

## Steps

1. Prepare the target filename (e.g., `output.mp4`) and a clear, specific `prompt`.
2. (Optional) Prepare the first frame image, which can be a HTTP URL or a local file path (the script will automatically convert it to Base64).
3. Run the script `python scripts/video_generate.py <filename> "<prompt>" [first_frame]`. Before running, navigate to the corresponding directory.
4. The script will output the video URL to the console and automatically download the video to the specified file.

## Authentication and Credentials

- First, it will try to read the `MODEL_VIDEO_API_KEY` or `ARK_API_KEY` environment variables.
- If not configured, it will try to use `VOLCENGINE_ACCESS_KEY` and `VOLCENGINE_SECRET_KEY` to get the Ark API Key.

## Output Format

- The console will output the generated video URL.
- The video file will be downloaded to the specified path.

## Examples

**Pure Text Generation:**

```bash
python scripts/video_generate.py "cat.mp4" "a lovely cat"
```

**With First Frame Image (URL):**

```bash
python scripts/video_generate.py "dog_run.mp4" "a lovely dog is running on the grass" "https://example.com/dog_start.png"
```

**带首帧图片生成（本地文件）：**

```bash
python scripts/video_generate.py "my_video.mp4" "a person is running in the street" "/path/to/local/image.jpg"
```
