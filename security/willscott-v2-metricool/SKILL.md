---
name: metricool
description: 通过 Metricool API 安排和管理社交媒体帖子。在发布到多个平台（LinkedIn、X、Bluesky、Threads、Instagram）、检查预定帖子或分析社交指标时使用。
description_en: "Schedule and manage social media posts with Metricool API. Use when posting to multiple platforms (LinkedIn, X, Bluesky, Threads, Instagram), checking scheduled posts, or analyzing social metrics."
description_ar: "جدولة منشورات وسائل التواصل الاجتماعي وإدارتها باستخدام Metricool API. يُستخدم عند النشر على منصات متعددة (LinkedIn، X، Bluesky، Threads، Instagram)، أو التحقق من المنشورات المجدولة، أو تحليل المقاييس الاجتماعية."
description_ms: "Jadual dan urus siaran media sosial melalui Metricool API. Gunakan semasa menyiarkan ke berbilang platform (LinkedIn, X, Bluesky, Threads, Instagram), menyemak siaran berjadual atau menganalisis metrik sosial."
description_vi: "Lên lịch và quản lý bài đăng mạng xã hội qua Metricool API. Sử dụng khi đăng lên nhiều nền tảng (LinkedIn, X, Bluesky, Threads, Instagram), kiểm tra bài đăng đã lên lịch hoặc phân tích chỉ số mạng xã hội."

---

# Metricool Integration

Schedule posts to multiple social platforms through Metricool's API.

## Setup

Get your Metricool API token from the Metricool dashboard.

Add environment variables in `~/.moltbot/moltbot.json`:
```json
{
  "env": {
    "vars": {
      "METRICOOL_USER_TOKEN": "your-api-token",
      "METRICOOL_USER_ID": "your@email.com"
    }
  }
}
```

Or in your workspace `.env`:
```
METRICOOL_USER_TOKEN=your-api-token
METRICOOL_USER_ID=your@email.com
```

## Scripts

### Get Brands

List connected brands and their blog IDs:

```bash
node skills/metricool/scripts/get-brands.js
node skills/metricool/scripts/get-brands.js --json
```

### Schedule a Post

```bash
node skills/metricool/scripts/schedule-post.js '{
  "platforms": ["linkedin", "x", "bluesky", "threads", "instagram"],
  "text": "Your post text here",
  "datetime": "2026-01-30T09:00:00",
  "timezone": "America/New_York",
  "blogId": "YOUR_BLOG_ID"
}'
```

**Parameters:**
- `platforms`: Array — linkedin, x, bluesky, threads, instagram, facebook
- `text`: String or object with per-platform text (see below)
- `datetime`: ISO datetime for scheduling
- `timezone`: Timezone (default: America/Chicago)
- `imageUrl`: Optional publicly accessible image URL
- `blogId`: Brand ID from get-brands.js

**Per-platform text:**
```json
{
  "text": {
    "linkedin": "Full LinkedIn post with more detail...",
    "x": "Short X post under 280 chars",
    "bluesky": "Bluesky version under 300 chars",
    "threads": "Threads version under 500 chars",
    "instagram": "Instagram with #hashtags"
  }
}
```

### List Scheduled Posts

```bash
node skills/metricool/scripts/list-scheduled.js
node skills/metricool/scripts/list-scheduled.js --start 2026-01-30 --end 2026-02-05
```

### Get Best Time to Post

```bash
node skills/metricool/scripts/best-time.js linkedin
node skills/metricool/scripts/best-time.js x
```

## Character Limits

| Platform | Limit |
|----------|-------|
| LinkedIn | 3,000 |
| X/Twitter | 280 |
| Bluesky | 300 |
| Threads | 500 |
| Instagram | 2,200 |

## Image Requirements

- Must be publicly accessible URL (S3, GCS, etc.)
- Recommended formats: PNG, JPG
- Square images work best for Instagram/Threads
- Wide images (1.91:1) work best for X/LinkedIn
