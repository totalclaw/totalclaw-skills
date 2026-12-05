---
name: worthclip
description: |
  由人工智能驱动的 YouTube 视频评分。根据您的学习目标和角色对视频进行 1-10 分评分。当用户想要评估 YouTube 视频、检查其评分源、管理跟踪频道或检查 API 使用情况时使用。获取 AI 摘要、对齐分析和精选视频源。关键词：YouTube、视频、分数、角色、提要、摘要、人工智能、学习、渠道。需要来自 https://worthclip.com/developers 的 WorthClip API 密钥。
description_en: "AI-powered YouTube video scoring. Rates videos 1-10 based on your learning goals and role. Use when the user wants to evaluate YouTube videos, check their scoring feed, manage tracked channels, or check API usage. Fetches AI summaries, alignment analysis, and curated video feeds. Keywords: YouTube, video, score, role, feed, summary, AI, learning, channel. Requires a WorthClip API key from https://worthclip.com/developers."
description_ar: "تقييم فيديوهات YouTube المدعوم بالذكاء الاصطناعي. يقيّم الفيديوهات من 1 إلى 10 وفق أهدافك التعليمية ودورك. يُستخدم عندما يريد المستخدم تقييم فيديو YouTube، أو فحص مصدر تقييمه، أو إدارة القنوات المتابعة، أو التحقق من استخدام API. احصل على ملخصات الذكاء الاصطناعي وتحليل التوافق ومصادر الفيديوهات المختارة. كلمات مفتاحية: YouTube، فيديو، درجة، دور، مصدر، ملخص، ذكاء اصطناعي، تعلم، قنوات. يتطلب مفتاح WorthClip API من https://worthclip.com/developers."
description_ms: "Penilaian video YouTube dikuasakan AI. Nilai video 1-10 berdasarkan matlamat pembelajaran anda dan Peranan. Gunakan apabila pengguna ingin menilai video YouTube, menyemak sumber penilaiannya, mengurus saluran yang dipantau atau menyemak penggunaan API. Dapatkan ringkasan AI, analisis penjajaran dan suapan video pilihan. Kata kunci: YouTube, video, skor, Peranan, suapan, ringkasan, AI, pembelajaran, saluran. Memerlukan kunci WorthClip API daripada https://worthclip.com/developers."
description_vi: "Đánh giá video YouTube do AI hỗ trợ. Chấm điểm video từ 1-10 dựa trên mục tiêu học tập và Vai trò của bạn. Dùng khi người dùng muốn đánh giá video YouTube, kiểm tra nguồn điểm, quản lý kênh theo dõi hoặc kiểm tra mức sử dụng API. Nhận tóm tắt AI, phân tích căn chỉnh và nguồn video tuyển chọn. Từ khóa: YouTube, video, điểm, Vai trò, nguồn cấp, tóm tắt, trí tuệ nhân tạo, học tập, kênh. Cần khóa WorthClip API từ https://worthclip.com/developers."
license: MIT
homepage: https://worthclip.com
allowed-tools: Bash Read
disable-model-invocation: true
metadata: {"clawdbot":{"emoji":"bullseye","primaryEnv":"WORTHCLIP_API_KEY","requires":{"bins":["curl","jq"],"env":["WORTHCLIP_API_KEY"]}}}
---

# WorthClip - YouTube Video Scoring

Score YouTube videos 1-10 based on your personalized learning goals. Get AI-powered summaries, alignment analysis, and a curated feed.

## Setup

1. Sign up at https://worthclip.com
2. Go to Settings > API Keys
3. Generate an API key
4. Set it: `export WORTHCLIP_API_KEY="wc_your_key_here"`

## Commands

### Score a video

Scores a YouTube video against the user's persona and goals. Handles async scoring automatically with polling.

```bash
bash {baseDir}/scripts/score.sh "VIDEO_ID"
```

The script submits the video for scoring, polls for completion (up to 60 seconds), and returns the completed score JSON. If the video was already scored, it returns the existing score immediately.

### Get your feed

Returns scored videos sorted by relevance, with optional filters.

```bash
bash {baseDir}/scripts/feed.sh [--min-score N] [--verdict VERDICT] [--limit N] [--cursor N]
```

Options:
- `--min-score N` - Only return videos scored N or above (1-10)
- `--verdict VERDICT` - Filter by verdict (e.g., "watch", "skip")
- `--limit N` - Number of results per page
- `--cursor N` - Pagination cursor from previous response

### Check usage

Shows current billing period usage stats and limits.

```bash
bash {baseDir}/scripts/usage.sh
```

## API Reference

Base URL: `https://greedy-mallard-11.convex.site/api/v1`

The API is hosted on Convex (convex.site), WorthClip's serverless backend. The domain `greedy-mallard-11.convex.site` is WorthClip's production Convex deployment. You can verify this by visiting https://worthclip.com/developers.

All requests (except /health) require `Authorization: Bearer YOUR_API_KEY` header.

| Endpoint | Method | Description |
|----------|--------|-------------|
| /health | GET | Health check (no auth required) |
| /score | POST | Score a video (async, returns 202 with jobId) |
| /score/:jobId | GET | Poll scoring job status |
| /videos/:ytId/summary | GET | Get video summary (summarization) |
| /videos/:ytId | GET | Get video detail with full score |
| /feed | GET | Paginated scored feed with filters |
| /channels | GET | List tracked channels |
| /channels/lookup | POST | Lookup channel by YouTube URL |
| /channels/track | POST | Track a new channel |
| /persona | GET | Get current persona and goals |
| /persona | PUT | Update persona description |
| /goals | PUT | Update learning goals |
| /usage | GET | Current billing period usage stats |

## Rate Limits

- **General:** 60 requests/minute (all endpoints)
- **Scoring:** 20 requests/minute (POST /score and GET /score/:jobId)

Response headers:
- `X-RateLimit-Limit` - Maximum requests per window
- `X-RateLimit-Remaining` - Requests remaining in current window
- `Retry-After` - Seconds to wait before retrying (only on 429 responses)

## Error Format

All errors return a consistent JSON structure with an appropriate HTTP status code:

```json
{
  "error": {
    "code": "ERROR_CODE",
    "message": "Human-readable description of the error"
  }
}
```

Common error codes:
- `UNAUTHORIZED` (401) - Missing or invalid API key
- `RATE_LIMITED` (429) - Too many requests
- `NOT_FOUND` (404) - Resource not found
- `VALIDATION_ERROR` (400) - Invalid request parameters
- `INTERNAL_ERROR` (500) - Server error

## Base URL

```
https://greedy-mallard-11.convex.site/api/v1
```
