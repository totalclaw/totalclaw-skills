---
name: youtube-transcript
description: Fetch and summarize YouTube video transcripts. Use when asked to summarize, transcribe, or extract content from YouTube videos. Handles transcript fetching via residential IP proxy to bypass YouTube's cloud IP blocks.
description_zh: "获取并总结 YouTube 视频转录文本。当被要求总结、转录或提取 YouTube 视频内容时使用。通过住宅 IP 代理处理转录文本获取，以绕过 YouTube 的云 IP 封锁。"
description_ar: "اجلب نصوص فيديوهات YouTube ولخّصها. استخدمها عند الطلب لتلخيص فيديوهات YouTube أو نسخها نصيًا أو استخراج محتواها. تتعامل مع جلب النصوص عبر وكيل IP سكني لتجاوز حجب YouTube لعناوين IP السحابية."
description_ms: "Ambil dan ringkaskan transkrip video YouTube. Gunakan apabila diminta untuk meringkaskan, mentranskripsi atau mengekstrak kandungan daripada video YouTube. Mengendalikan pengambilan transkrip melalui proksi IP kediaman untuk memintas sekatan IP awan YouTube."
description_vi: "Tải và tóm tắt bản ghi video YouTube. Dùng khi được yêu cầu tóm tắt, gỡ băng hoặc trích xuất nội dung từ video YouTube. Xử lý tải bản ghi qua proxy IP dân cư để vượt chặn IP đám mây của YouTube."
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
