---
name: video-analyzer
description: 通过定期提取帧来分析视频内容。当您需要了解视频文件中的内容、查看视频内容、分析场景或描述视频但无法直接播放时使用。支持MP4、MOV、AVI、MKV等常见视频格式。
description_en: "Analyze video content by extracting frames at regular intervals. Use it when you need to understand what's in the video file, view the video content, analyze the scene, or describe the video but cannot play it directly. Supports common video formats such as MP4, MOV, AVI, MKV and more."
description_ar: "تحليل محتوى الفيديو عن طريق استخراج الإطارات على فترات منتظمة. استخدمه عندما تحتاج إلى فهم محتوى ملف الفيديو، أو عرض محتوى الفيديو، أو تحليل المشهد، أو وصف الفيديو ولكن لا يمكنك تشغيله مباشرة. يدعم تنسيقات الفيديو الشائعة مثل MP4 وMOV وAVI وMKV والمزيد."
description_ms: "Analisis kandungan video dengan mengekstrak bingkai secara berkala. Gunakan apabila anda perlu memahami kandungan dalam fail video, melihat kandungan video, menganalisis adegan atau menerangkan video tetapi tidak dapat memainkannya secara langsung. Menyokong format video biasa seperti MP4, MOV, AVI, MKV."
description_vi: "Phân tích nội dung video bằng cách trích xuất khung hình định kỳ. Sử dụng khi bạn cần hiểu nội dung trong tệp video, xem nội dung video, phân tích cảnh hoặc mô tả video nhưng không thể phát trực tiếp. Hỗ trợ các định dạng video phổ biến như MP4, MOV, AVI, MKV."

---

# Video Analyzer

Analyze video files by extracting frames at 1-second intervals using ffmpeg, then examining the frames to understand the video content.

## Prerequisites

Requires `ffmpeg` installed on the system. Install if missing:

```bash
# Ubuntu/Debian
sudo apt-get install -y ffmpeg

# macOS
brew install ffmpeg
```

## Usage

### Extract frames from video

```bash
scripts/extract_frames.sh <video_path> [output_dir] [fps]
```

**Arguments:**
- `video_path` (required): Path to the video file
- `output_dir` (optional): Directory for extracted frames. Default: creates `frames_<video_name>` in current directory
- `fps` (optional): Frames per second to extract. Default: 1 (one frame per second)

**Example:**
```bash
scripts/extract_frames.sh /path/to/video.mp4
scripts/extract_frames.sh /path/to/video.mp4 ./my_frames
scripts/extract_frames.sh /path/to/video.mp4 ./my_frames 2  # 2 frames per second
```

**Output:**
- Creates numbered frame images: `frame_001.jpg`, `frame_002.jpg`, etc.
- Prints video metadata (duration, resolution, frame count)

## Workflow

1. Run `extract_frames.sh` on the video file
2. Read key frames using the `read` tool to view images
3. For comprehensive analysis, sample frames at regular intervals (e.g., every 5th frame)
4. Describe what you see in each frame to build understanding of the video

## Tips

- For short videos (<1 min): Review all frames
- For medium videos (1-5 min): Sample every 3-5 frames
- For long videos (>5 min): Sample every 10+ frames, focus on scene changes
- Look for: scene transitions, text/titles, UI elements, actions, characters
