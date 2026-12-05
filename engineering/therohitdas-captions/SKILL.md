---
name: captions
description: 从 YouTube 视频中提取隐藏式字幕和字幕。当用户请求字幕、隐藏式字幕、CC、辅助文本或想要阅读视频中的内容时使用。支持时间戳和多种语言。非常适合聋人/HoH 无障碍、内容审查、引用和翻译。
description_en: "Extract closed captions and subtitles from YouTube videos. Used when the user requests subtitles, closed captions, CC, assistive text or wants to read content in the video. Supports timestamps and multiple languages. Great for Deaf/HoH accessibility, content review, citation and translation."
description_ar: "استخراج التسميات التوضيحية المغلقة والعناوين الفرعية من مقاطع فيديو YouTube. يُستخدم عندما يطلب المستخدم ترجمات مصاحبة أو تسميات توضيحية مغلقة أو CC أو نص مساعد أو يريد قراءة المحتوى في الفيديو. يدعم الطوابع الزمنية ولغات متعددة. رائعة لإمكانية الوصول للصم/ذوي الإعاقة ومراجعة المحتوى والاستشهاد والترجمة."
description_ms: "Ekstrak kapsyen tertutup dan sari kata daripada video YouTube. Gunakan apabila pengguna meminta sari kata, kapsyen tertutup, CC, teks bantuan atau ingin membaca kandungan dalam video. Menyokong cap masa dan pelbagai bahasa. Sesuai untuk kebolehcapaian pekak/HoH, semakan kandungan, petikan dan terjemahan."
description_vi: "Trích xuất phụ đề ẩn và phụ đề từ video YouTube. Dùng khi người dùng yêu cầu phụ đề, phụ đề ẩn, CC, văn bản hỗ trợ hoặc muốn đọc nội dung trong video. Hỗ trợ dấu thời gian và nhiều ngôn ngữ. Rất phù hợp cho khả năng tiếp cận của người khiếm thính/HoH, kiểm duyệt nội dung, trích dẫn và dịch thuật."
homepage: https://transcriptapi.com
user-invocable: true
metadata: {"openclaw":{"emoji":"💬","requires":{"env":["TRANSCRIPT_API_KEY"],"bins":["node"],"config":["~/.openclaw/openclaw.json"]},"primaryEnv":"TRANSCRIPT_API_KEY"}}
---

# Captions

Extract closed captions from YouTube videos via [TranscriptAPI.com](https://transcriptapi.com).

## Setup

If `$TRANSCRIPT_API_KEY` is not set, help the user create an account (100 free credits, no card):

**Step 1 — Register:** Ask user for their email.

```bash
node ./scripts/tapi-auth.js register --email USER_EMAIL
```

→ OTP sent to email. Ask user: _"Check your email for a 6-digit verification code."_

**Step 2 — Verify:** Once user provides the OTP:

```bash
node ./scripts/tapi-auth.js verify --token TOKEN_FROM_STEP_1 --otp CODE
```

> API key saved to `~/.openclaw/openclaw.json`. See **File Writes** below for details. Existing file is backed up before modification.

Manual option: [transcriptapi.com/signup](https://transcriptapi.com/signup) → Dashboard → API Keys.

## File Writes

The verify and save-key commands save the API key to `~/.openclaw/openclaw.json` (sets `skills.entries.transcriptapi.apiKey` and `enabled: true`). **Existing file is backed up to `~/.openclaw/openclaw.json.bak` before modification.**

To use the API key in terminal/CLI outside the agent, add to your shell profile manually:
`export TRANSCRIPT_API_KEY=<your-key>`

## GET /api/v2/youtube/transcript

```bash
curl -s "https://transcriptapi.com/api/v2/youtube/transcript\
?video_url=VIDEO_URL&format=json&include_timestamp=true&send_metadata=true" \
  -H "Authorization: Bearer $TRANSCRIPT_API_KEY"
```

| Param               | Required | Default | Values                              |
| ------------------- | -------- | ------- | ----------------------------------- |
| `video_url`         | yes      | —       | YouTube URL or video ID             |
| `format`            | no       | `json`  | `json` (structured), `text` (plain) |
| `include_timestamp` | no       | `true`  | `true`, `false`                     |
| `send_metadata`     | no       | `false` | `true`, `false`                     |

**Response** (`format=json` — best for accessibility/timing):

```json
{
  "video_id": "dQw4w9WgXcQ",
  "language": "en",
  "transcript": [
    { "text": "We're no strangers to love", "start": 18.0, "duration": 3.5 },
    { "text": "You know the rules and so do I", "start": 21.5, "duration": 2.8 }
  ],
  "metadata": { "title": "...", "author_name": "...", "thumbnail_url": "..." }
}
```

- `start`: seconds from video start
- `duration`: how long caption is displayed

**Response** (`format=text` — readable):

```json
{
  "video_id": "dQw4w9WgXcQ",
  "language": "en",
  "transcript": "[00:00:18] We're no strangers to love\n[00:00:21] You know the rules..."
}
```

## Tips

- Use `format=json` for sync'd captions (accessibility tools, timing analysis).
- Use `format=text` with `include_timestamp=false` for clean reading.
- Auto-generated captions are available for most videos; manual CC is higher quality.

## Errors

| Code | Meaning     | Action                        |
| ---- | ----------- | ----------------------------- |
| 402  | No credits  | transcriptapi.com/billing     |
| 404  | No captions | Video doesn't have CC enabled |
| 408  | Timeout     | Retry once after 2s           |

1 credit per request. Free tier: 100 credits, 300 req/min.
