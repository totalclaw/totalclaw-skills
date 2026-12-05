---
name: video-watcher
description: 下载视频、提取文字记录、捕获帧。使用 yt-dlp + Whisper + ffmpeg 分析 YouTube、教程、DD 视频。
description_en: "Download videos, extract transcripts, capture frames. Use yt-dlp + Whisper + ffmpeg to analyze YouTube, tutorials, DD videos."
description_ar: "قم بتنزيل مقاطع الفيديو واستخراج النصوص والتقاط الإطارات. استخدم yt-dlp + Whisper + ffmpeg لتحليل مقاطع فيديو YouTube والبرامج التعليمية وDD."
description_ms: "Muat turun video, ekstrak transkrip, tangkap bingkai. Gunakan yt-dlp + Whisper + ffmpeg untuk menganalisis YouTube, tutorial, video DD."
description_vi: "Tải video, trích xuất bản ghi văn bản, chụp khung hình. Dùng yt-dlp + Whisper + ffmpeg để phân tích YouTube, hướng dẫn, video DD."
metadata: {"clawdbot":{"requires":{"bins":["yt-dlp","ffmpeg","whisper"]}}}
---

# Video Watcher

Download, transcribe, and screenshot videos for analysis.

## Requirements

```bash
brew install yt-dlp ffmpeg openai-whisper
```

## Quick Start

```bash
./scripts/analyze.sh "https://youtube.com/watch?v=..."
```

## Output

```
outputs/
├── video.mp4           # Downloaded video
├── audio.mp3           # Extracted audio
├── transcript.txt      # Plain text
├── transcript.srt      # Subtitles
└── frames/             # Screenshots every 30s
```

## Commands

### Analyze video
```bash
./scripts/analyze.sh "URL" [output-dir] [frame-interval] [whisper-model]
```

### Summarize transcript
```bash
./scripts/summarize.sh ./outputs/transcript.txt
```

Or with AI:
```bash
cat outputs/transcript.txt | clawdbot ask "Summarize this"
```

## Config

`config.json`:
```json
{
  "whisper_model": "medium",
  "frame_interval": 30,
  "output_dir": "./outputs"
}
```

## Use Cases

- DD (Due Diligence) videos
- Lecture notes
- Podcast summaries
- Tutorial documentation
- Meeting recordings
