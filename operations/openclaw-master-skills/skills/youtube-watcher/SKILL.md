---
name: youtube-watcher
description: Fetch and read transcripts from YouTube videos. Use when you need to summarize a video, answer questions about its content, or extract information from it.
description_zh: "获取并阅读 YouTube 视频的转录文本。当你需要总结视频、回答有关其内容的问题或从中提取信息时使用。"
description_ar: "اجلب نصوص فيديوهات YouTube واقرأها. استخدمها عندما تحتاج إلى تلخيص فيديو أو الإجابة عن أسئلة حول محتواه أو استخراج معلومات منه."
description_ms: "Ambil dan baca transkrip daripada video YouTube. Gunakan apabila anda perlu meringkaskan video, menjawab soalan tentang kandungannya atau mengekstrak maklumat daripadanya."
description_vi: "Tải và đọc bản ghi từ video YouTube. Dùng khi cần tóm tắt video, trả lời câu hỏi về nội dung hoặc trích xuất thông tin từ đó."
author: michael gathara
version: 1.0.0
triggers:
  - "watch youtube"
  - "summarize video"
  - "video transcript"
  - "youtube summary"
  - "analyze video"
metadata: {"clawdbot":{"emoji":"📺","requires":{"bins":["yt-dlp"]},"install":[{"id":"brew","kind":"brew","formula":"yt-dlp","bins":["yt-dlp"],"label":"Install yt-dlp (brew)"},{"id":"pip","kind":"pip","package":"yt-dlp","bins":["yt-dlp"],"label":"Install yt-dlp (pip)"}]}}
---

# YouTube Watcher

Fetch transcripts from YouTube videos to enable summarization, QA, and content extraction.

## Usage

### Get Transcript

Retrieve the text transcript of a video.

```bash
python3 {baseDir}/scripts/get_transcript.py "https://www.youtube.com/watch?v=VIDEO_ID"
```

## Examples

**Summarize a video:**

1. Get the transcript:
   ```bash
   python3 {baseDir}/scripts/get_transcript.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
   ```
2. Read the output and summarize it for the user.

**Find specific information:**

1. Get the transcript.
2. Search the text for keywords or answer the user's question based on the content.

## Notes

- Requires `yt-dlp` to be installed and available in the PATH.
- Works with videos that have closed captions (CC) or auto-generated subtitles.
- If a video has no subtitles, the script will fail with an error message.
