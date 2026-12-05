---
name: youtube-transcript
description: 获取并总结 YouTube 视频文字记录。当要求从 YouTube 视频中总结、转录或提取内容时使用。通过住宅 IP 代理处理脚本获取，以绕过 YouTube 的云 IP 块。
description_en: "Obtain and summarize YouTube video transcripts. Use when asked to summarize, transcribe, or extract content from a YouTube video. Handle script acquisition through a residential IP proxy to bypass YouTube's cloud IP block."
description_ar: "الحصول على وتلخيص نصوص فيديو يوتيوب. يُستخدم عندما يُطلب منك تلخيص محتوى أو نسخه أو استخراجه من مقطع فيديو على YouTube. تعامل مع الحصول على البرنامج النصي من خلال وكيل IP محلي لتجاوز حظر IP السحابي على YouTube."
description_ms: "Dapatkan dan ringkaskan transkrip video YouTube. Gunakan apabila diminta untuk meringkaskan, mentranskripsi atau mengekstrak kandungan daripada video YouTube. Diproses melalui proksi IP kediaman untuk memintas sekatan IP awan YouTube."
description_vi: "Lấy và tóm tắt bản ghi văn bản video YouTube. Dùng khi được yêu cầu tóm tắt, phiên âm hoặc trích xuất nội dung từ video YouTube. Lấy qua proxy IP dân cư để vượt qua chặn IP đám mây của YouTube."

---

# YouTube Transcript

Fetch transcripts from YouTube videos and optionally summarize them.

## Quick Start

```bash
python3 scripts/fetch_transcript.py <video_id_or_url> [languages]
```

**Examples:**
```bash
python3 scripts/fetch_transcript.py dQw4w9WgXcQ
python3 scripts/fetch_transcript.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
python3 scripts/fetch_transcript.py dQw4w9WgXcQ "fr,en,de"
```

**Output:** JSON with `video_id`, `title`, `author`, `full_text`, and timestamped `transcript` array.

## Workflow

1. Run `fetch_transcript.py` with video ID or URL
2. Script checks VPN, brings it up if needed
3. Returns JSON with full transcript text
4. Summarize the `full_text` field as needed

## Language Codes

Default priority: `en, fr, de, es, it, pt, nl`

Override with second argument: `python3 scripts/fetch_transcript.py VIDEO_ID "ja,ko,zh"`

## Setup & Configuration

See [references/SETUP.md](references/SETUP.md) for:
- Python dependencies installation
- WireGuard VPN configuration (required for cloud VPS)
- Troubleshooting common errors
- Alternative proxy options
