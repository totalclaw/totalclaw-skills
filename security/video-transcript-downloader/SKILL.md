---
name: video-transcript-downloader
description: |
  从 YouTube 和任何其他 yt-dlp 支持的网站下载视频、音频、字幕和干净的段落式文字记录。当被要求“下载此视频”、“保存此剪辑”、“翻录音频”、“获取字幕”、“获取文字记录”或对 yt-dlp/ffmpeg 和格式/播放列表进行故障排除时使用。
description_en: >-
  Download videos, audio, subtitles, and clean paragraph-style transcripts from YouTube and any other yt-dlp-supported site. Use when asked to "download this video", "save this clip", "rip the audio", "get subtitles", "get the transcript", or troubleshoot yt-dlp/ffmpeg and formats/playlists.
description_ar: >-
  تنزيل الفيديو والصوت والترجمة والنصوص النظيفة بنمط الفقرات من YouTube وأي موقع آخر يدعمه yt-dlp. يُستخدم عند الطلب "نزّل هذا الفيديو"، "احفظ هذا المقطع"، "انسخ الصوت"، "احصل على الترجمة"، "احصل على النص" أو عند استكشاف أخطاء yt-dlp/ffmpeg والتنسيقات/قوائم التشغيل.
description_ms: >-
  Muat turun video, audio, sari kata dan transkrip perenggan bersih daripada YouTube dan mana-mana laman web lain yang disokong yt-dlp. Gunakan apabila diminta untuk "muat turun video ini", "simpan klip ini", "rakam audio", "dapatkan sari kata", "dapatkan transkrip" atau menyelesaikan masalah yt-dlp/ffmpeg dan format/senarai main.
description_vi: >-
  Tải xuống video, âm thanh, phụ đề và bản ghi văn bản dạng đoạn sạch từ YouTube và bất kỳ trang web nào khác được yt-dlp hỗ trợ. Dùng khi được yêu cầu "tải video này", "lưu clip này", "ghi lại âm thanh", "lấy phụ đề", "lấy bản ghi văn bản" hoặc khi khắc phục sự cố yt-dlp/ffmpeg và định dạng/danh sách phát.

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
