---
name: video-transcript-downloader
description: Download videos, audio, subtitles, and clean paragraph-style transcripts from YouTube and any other yt-dlp supported site. Use when asked to “download this video”, “save this clip”, “rip audio”, “get subtitles”, “get transcript”, or to troubleshoot yt-dlp/ffmpeg and formats/playlists.
description_zh: "从 YouTube 及其他 yt-dlp 支持的网站下载视频、音频、字幕和整理成段落的文字稿。用于「下载这个视频」「保存这个片段」「提取音频」「获取字幕」「获取文字稿」等请求，或排查 yt-dlp / ffmpeg、格式与播放列表问题。"
description_ar: >-
  تنزيل الفيديو والصوت والترجمات والنصوص المفرغة المنسقة في فقرات من YouTube وأي موقع آخر يدعمه yt-dlp. يُستخدم عند طلب "نزّل هذا الفيديو" أو "احفظ هذا المقطع" أو "استخرج الصوت" أو "أحضر الترجمة" أو "أحضر النص المفرغ"، أو لحل مشكلات yt-dlp/ffmpeg والصيغ وقوائم التشغيل.
description_ms: >-
  Muat turun video, audio, sari kata dan transkrip berperenggan yang kemas daripada YouTube dan mana-mana laman lain yang disokong yt-dlp. Gunakan apabila diminta "muat turun video ini", "simpan klip ini", "ekstrak audio", "dapatkan sari kata", "dapatkan transkrip", atau untuk menyelesaikan masalah yt-dlp/ffmpeg serta format dan senarai main.
description_vi: >-
  Tải video, âm thanh, phụ đề và bản chép lời dạng đoạn văn gọn gàng từ YouTube và mọi trang web khác mà yt-dlp hỗ trợ. Dùng khi được yêu cầu "tải video này", "lưu đoạn clip này", "tách âm thanh", "lấy phụ đề", "lấy bản chép lời", hoặc khi cần xử lý sự cố yt-dlp/ffmpeg, định dạng và danh sách phát.
---

# Video Transcript Downloader

`./scripts/vtd.js` can:
- Print a transcript as a clean paragraph (timestamps optional).
- Download video/audio/subtitles.

Transcript behavior:
- YouTube: fetch via `youtube-transcript-plus` when possible.
- Otherwise: pull subtitles via `yt-dlp`, then clean into a paragraph.

## Setup

```bash
cd ~/Projects/agent-scripts/skills/video-transcript-downloader && npm ci
```

## Transcript (default: clean paragraph)

```bash
./scripts/vtd.js transcript --url 'https://…'
./scripts/vtd.js transcript --url 'https://…' --lang en
./scripts/vtd.js transcript --url 'https://…' --timestamps
./scripts/vtd.js transcript --url 'https://…' --keep-brackets
```

## Download video / audio / subtitles

```bash
./scripts/vtd.js download --url 'https://…' --output-dir ~/Downloads
./scripts/vtd.js audio --url 'https://…' --output-dir ~/Downloads
./scripts/vtd.js subs --url 'https://…' --output-dir ~/Downloads --lang en
```

## Formats (list + choose)

List available formats (format ids, resolution, container, audio-only, etc):

```bash
./scripts/vtd.js formats --url 'https://…'
```

Download a specific format id (example):

```bash
./scripts/vtd.js download --url 'https://…' --output-dir ~/Downloads -- --format 137+140
```

Prefer MP4 container without re-encoding (remux when possible):

```bash
./scripts/vtd.js download --url 'https://…' --output-dir ~/Downloads -- --remux-video mp4
```

## Notes

- Default transcript output is a single paragraph. Use `--timestamps` only when asked.
- Bracketed cues like `[Music]` are stripped by default; keep them via `--keep-brackets`.
- Pass extra `yt-dlp` args after `--` for `transcript` fallback, `download`, `audio`, `subs`, `formats`.

```bash
./scripts/vtd.js formats --url 'https://…' -- -v
```

## Troubleshooting (only when needed)

- Missing `yt-dlp` / `ffmpeg`:

```bash
brew install yt-dlp ffmpeg
```

- Verify:

```bash
yt-dlp --version
ffmpeg -version | head -n 1
```
