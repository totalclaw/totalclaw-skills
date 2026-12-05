---
name: postfast
description: |
  使用 PostFast API 安排和管理 TikTok、Instagram、Facebook、X (Twitter)、YouTube、LinkedIn、Threads、Bluesky、Pinterest 和 Telegram 上的社交媒体帖子。当用户想要安排社交媒体帖子、管理社交媒体内容、上传社交帖子媒体、列出连接的社交帐户、检查预定帖子、删除预定帖子、将内容交叉发布到多个平台或自动化其社交媒体工作流程时使用。 PostFast 是一款 SaaS 工具——无需自托管。
description_en: "Schedule and manage social media posts on TikTok, Instagram, Facebook, X (Twitter), YouTube, LinkedIn, Threads, Bluesky, Pinterest, and Telegram with the PostFast API. Use when the user wants to schedule social media posts, manage social media content, upload social post media, list connected social accounts, check scheduled posts, delete scheduled posts, cross-post content to multiple platforms, or automate their social media workflow. PostFast is a SaaS tool—no self-hosting required."
description_ar: "جدول وأدر منشورات وسائل التواصل الاجتماعي على TikTok وInstagram وFacebook وX (Twitter) وYouTube وLinkedIn وThreads وBluesky وPinterest و Telegram باستخدام PostFast API. يُستخدم عندما يريد المستخدم جدولة منشورات وسائل التواصل أو إدارة محتواها أو رفع وسائط المنشورات أو سرد الحسابات الاجتماعية المتصلة أو التحقق من المنشورات المجدولة أو حذفها أو نشر المحتوى عبر منصات متعددة أو أتمتة سير عمل وسائل التواصل. PostFast أداة SaaS — لا حاجة للاستضافة الذاتية."
description_ms: "Gunakan PostFast API untuk menjadualkan dan mengurus siaran media sosial di TikTok, Instagram, Facebook, X (Twitter), YouTube, LinkedIn, Threads, Bluesky, Pinterest dan Telegram. Gunakan apabila pengguna ingin menjadualkan siaran media sosial, mengurus kandungan media sosial, memuat naik media siaran sosial, menyenaraikan akaun sosial yang disambungkan, menyemak siaran berjadual, memadam siaran berjadual, menyiarkan kandungan silang ke berbilang platform atau mengautomasikan jadual media sosial mereka. PostFast ialah alat SaaS—tiada pengehosan sendiri diperlukan."
description_vi: "Sử dụng PostFast API để lên lịch và quản lý bài đăng mạng xã hội trên TikTok, Instagram, Facebook, X (Twitter), YouTube, LinkedIn, Threads, Bluesky, Pinterest và Telegram. Sử dụng khi người dùng muốn lên lịch bài đăng mạng xã hội, quản lý nội dung mạng xã hội, tải lên phương tiện bài đăng xã hội, liệt kê tài khoản xã hội đã kết nối, kiểm tra bài đăng đã lên lịch, xóa bài đăng đã lên lịch, đăng chéo nội dung lên nhiều nền tảng hoặc tự động hóa Quy trình trình mạng xã hội. PostFast là công cụ SaaS—không cần tự lưu trữ."
homepage: https://postfa.st
metadata: {"openclaw":{"emoji":"⚡","primaryEnv":"POSTFAST_API_KEY","requires":{"env":["POSTFAST_API_KEY"]}}}
---

# PostFast

Schedule social media posts across 10 platforms from one API. SaaS — no self-hosting needed.

## Setup

1. Sign up at https://app.postfa.st/register (7-day free trial, no credit card)
2. Go to Workspace Settings → generate an API key
3. Set the environment variable:
   ```bash
   export POSTFAST_API_KEY="your-api-key"
   ```

Base URL: `https://api.postfa.st`
Auth header: `pf-api-key: $POSTFAST_API_KEY`

## Core Workflow

### 1. List connected accounts

```bash
curl -s -H "pf-api-key: $POSTFAST_API_KEY" https://api.postfa.st/social-media/my-social-accounts
```

Returns array of `{ id, platform, platformUsername, displayName }`. Save the `id` — it's the `socialMediaId` required for every post.

Platform values: `TIKTOK`, `INSTAGRAM`, `FACEBOOK`, `X`, `YOUTUBE`, `LINKEDIN`, `THREADS`, `BLUESKY`, `PINTEREST`, `TELEGRAM`

### 2. Schedule a text post (no media)

```bash
curl -X POST https://api.postfa.st/social-posts \
  -H "pf-api-key: $POSTFAST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "posts": [{
      "content": "Your post text here",
      "mediaItems": [],
      "scheduledAt": "2026-06-15T10:00:00.000Z",
      "socialMediaId": "ACCOUNT_ID_HERE"
    }],
    "controls": {}
  }'
```

Returns `{ "postIds": ["uuid-1"] }`.

### 3. Schedule a post with media (3-step flow)

**Step A** — Get signed upload URLs:
```bash
curl -X POST https://api.postfa.st/file/get-signed-upload-urls \
  -H "pf-api-key: $POSTFAST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "contentType": "image/png", "count": 1 }'
```
Returns `[{ "key": "image/uuid.png", "signedUrl": "https://..." }]`.

**Step B** — Upload file to S3:
```bash
curl -X PUT "SIGNED_URL_HERE" \
  -H "Content-Type: image/png" \
  --data-binary @/path/to/file.png
```

**Step C** — Create post with media key:
```bash
curl -X POST https://api.postfa.st/social-posts \
  -H "pf-api-key: $POSTFAST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "posts": [{
      "content": "Post with image!",
      "mediaItems": [{ "key": "image/uuid.png", "type": "IMAGE", "sortOrder": 0 }],
      "scheduledAt": "2026-06-15T10:00:00.000Z",
      "socialMediaId": "ACCOUNT_ID_HERE"
    }],
    "controls": {}
  }'
```

For video: use `contentType: "video/mp4"`, `type: "VIDEO"`, key prefix `video/`.

### 4. List scheduled posts

```bash
curl -s -H "pf-api-key: $POSTFAST_API_KEY" "https://api.postfa.st/social-posts?page=0&limit=20"
```

Returns `{ "data": [...], "totalCount": 25, "pageInfo": { "page": 1, "hasNextPage": true, "perPage": 20 } }`.

**Query parameters:**
- `page` (int, default 0) — 0-based page index. Response shows 1-based display page in `pageInfo.page`
- `limit` (int, default 20, max 50) — items per page
- `platforms` (string) — comma-separated filter: `FACEBOOK,INSTAGRAM,X`
- `statuses` (string) — comma-separated: `DRAFT`, `SCHEDULED`, `PUBLISHED`, `FAILED`
- `from` / `to` (ISO 8601 UTC) — date range filter on `scheduledAt`

Example: `GET /social-posts?page=0&limit=50&platforms=X,LINKEDIN&statuses=SCHEDULED&from=2026-06-01T00:00:00Z&to=2026-06-30T23:59:59Z`

### 5. Delete a scheduled post

```bash
curl -X DELETE -H "pf-api-key: $POSTFAST_API_KEY" https://api.postfa.st/social-posts/POST_ID
```

### 6. Cross-post to multiple platforms

Include multiple entries in the `posts` array, each with a different `socialMediaId`. They share the same `controls` and `mediaItems` keys.

### 7. Generate a connect link (for clients)

Let clients connect their social accounts to your workspace without creating a PostFast account:

```bash
curl -X POST https://api.postfa.st/social-media/connect-link \
  -H "pf-api-key: $POSTFAST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "expiryDays": 7, "sendEmail": true, "email": "client@example.com" }'
```

Returns `{ "connectUrl": "https://app.postfa.st/connect?token=..." }`. Share the URL — they can connect accounts directly. Rate limit: 50/hour.

### 8. Create a draft post

Omit `scheduledAt` and set `status: "DRAFT"` to save without scheduling:

```bash
curl -X POST https://api.postfa.st/social-posts \
  -H "pf-api-key: $POSTFAST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "posts": [{ "content": "Draft idea...", "mediaItems": [], "socialMediaId": "ACCOUNT_ID" }],
    "status": "DRAFT",
    "controls": {}
  }'
```

### 9. Get post analytics

Fetch published posts with their performance metrics:

```bash
curl -s -H "pf-api-key: $POSTFAST_API_KEY" \
  "https://api.postfa.st/social-posts/analytics?startDate=2026-03-01T00:00:00.000Z&endDate=2026-03-31T23:59:59.999Z&platforms=TIKTOK,INSTAGRAM"
```

**Query parameters:**
- `startDate` (ISO 8601, required) — start of date range
- `endDate` (ISO 8601, required) — end of date range
- `platforms` (string, optional) — comma-separated filter
- `socialMediaIds` (string, optional) — comma-separated account UUIDs

Returns `{ "data": [{ id, content, socialMediaId, platformPostId, publishedAt, latestMetric }] }`.

`latestMetric` fields: `impressions`, `reach`, `likes`, `comments`, `shares`, `totalInteractions`, `fetchedAt`, `extras`. All numbers are strings (bigint). `latestMetric` is null if metrics haven't been fetched yet. LinkedIn personal accounts are excluded.

Rate limit: 350/hour.

## Common Patterns

### Pattern 1: Cross-platform campaign

Post the same content to LinkedIn, X, and Threads at the same time:

```bash
curl -X POST https://api.postfa.st/social-posts \
  -H "pf-api-key: $POSTFAST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "posts": [
      { "content": "Big announcement!", "mediaItems": [], "scheduledAt": "2026-06-15T09:00:00.000Z", "socialMediaId": "LINKEDIN_ID" },
      { "content": "Big announcement!", "mediaItems": [], "scheduledAt": "2026-06-15T09:00:00.000Z", "socialMediaId": "X_ID" },
      { "content": "Big announcement!", "mediaItems": [], "scheduledAt": "2026-06-15T09:00:00.000Z", "socialMediaId": "THREADS_ID" }
    ],
    "controls": {}
  }'
```

See [examples/cross-platform-post.json](examples/cross-platform-post.json) for a complete example.

### Pattern 2: Instagram Reel with upload

1. Get signed URL with `contentType: "video/mp4"`
2. PUT video to signed URL
3. Create post with `instagramPublishType: "REEL"`

See [examples/instagram-reel.json](examples/instagram-reel.json) for the request body.

### Pattern 3: TikTok video with privacy settings

Upload video, then post with privacy controls:

```bash
# controls object:
{
  "tiktokPrivacy": "PUBLIC",
  "tiktokAllowComments": true,
  "tiktokAllowDuet": false,
  "tiktokAllowStitch": false,
  "tiktokBrandContent": true
}
```

See [examples/tiktok-video.json](examples/tiktok-video.json).

### Pattern 4: Pinterest pin (board required)

Always fetch boards first, then post:

```bash
# Step 1: Get boards
curl -s -H "pf-api-key: $POSTFAST_API_KEY" \
  https://api.postfa.st/social-media/PINTEREST_ACCOUNT_ID/pinterest-boards

# Step 2: Post with board ID
# controls: { "pinterestBoardId": "BOARD_ID", "pinterestLink": "https://yoursite.com" }
```

See [examples/pinterest-pin.json](examples/pinterest-pin.json).

### Pattern 5: YouTube Short with tags and playlist

Upload video, then post with YouTube controls:

```bash
# controls object:
{
  "youtubeIsShort": true,
  "youtubeTitle": "Quick Tip: Batch Your Content",
  "youtubePrivacy": "PUBLIC",
  "youtubePlaylistId": "PLxxxxxx",
  "youtubeTags": ["tips", "productivity", "social media"],
  "youtubeMadeForKids": false
}
```

See [examples/youtube-short.json](examples/youtube-short.json).

### Pattern 6: LinkedIn document post

Documents (PDF, PPTX, DOCX) display as swipeable carousels on LinkedIn.

1. Get signed URL with `contentType: "application/pdf"`
2. PUT the file to signed URL
3. Create post using `linkedinAttachmentKey` instead of `mediaItems`

```bash
# controls: { "linkedinAttachmentKey": "file/uuid.pdf", "linkedinAttachmentTitle": "Q1 Marketing Playbook" }
# Note: mediaItems should be [] when using linkedinAttachmentKey
```

See [examples/linkedin-document.json](examples/linkedin-document.json).

### Pattern 7: First comment (auto-posted after publish)

Add a `firstComment` to any post — it's auto-posted ~10 seconds after the main post goes live (up to 3 retries):

```json
{
  "posts": [{ "content": "Main post text", "firstComment": "Link: https://postfa.st", "mediaItems": [], "scheduledAt": "...", "socialMediaId": "X_ID" }],
  "controls": {}
}
```

Supported on: X, Instagram, Facebook, YouTube, Threads. NOT supported on: TikTok, Pinterest, Bluesky, LinkedIn.

See [examples/x-first-comment.json](examples/x-first-comment.json).

### Pattern 8: X (Twitter) retweet

Schedule a retweet — content and media are ignored:

```json
{
  "posts": [{ "content": "", "scheduledAt": "...", "socialMediaId": "X_ID" }],
  "controls": { "xRetweetUrl": "https://x.com/username/status/1234567890" }
}
```

See [examples/x-retweet.json](examples/x-retweet.json). For quote tweets with your own commentary, use `xQuoteTweetUrl` instead. See [examples/x-quote-tweet.json](examples/x-quote-tweet.json).

### Pattern 9: Batch scheduling (a week of posts)

Schedule multiple posts at different times in a single API call (up to 15 posts per request):

See [examples/batch-scheduling.json](examples/batch-scheduling.json).

## Platform-Specific Controls

Pass these in the `controls` object. See [references/platform-controls.md](references/platform-controls.md) for full details.

| Platform | Key Controls |
|---|---|
| **TikTok** | `tiktokPrivacy`, `tiktokAllowComments`, `tiktokAllowDuet`, `tiktokAllowStitch`, `tiktokIsDraft`, `tiktokBrandOrganic`, `tiktokBrandContent`, `tiktokAutoAddMusic` |
| **Instagram** | `instagramPublishType` (TIMELINE/STORY/REEL), `instagramPostToGrid`, `instagramCollaborators` |
| **Facebook** | `facebookContentType` (POST/REEL/STORY), `facebookReelsCollaborators` |
| **YouTube** | `youtubeIsShort`, `youtubeTitle`, `youtubePrivacy`, `youtubePlaylistId`, `youtubeTags`, `youtubeMadeForKids`, `youtubeCategoryId` |
| **LinkedIn** | `linkedinAttachmentKey`, `linkedinAttachmentTitle` (for document posts) |
| **X (Twitter)** | `xQuoteTweetUrl` (quote tweet), `xRetweetUrl` (retweet), `xCommunityId` (post to community) |
| **Pinterest** | `pinterestBoardId` (required), `pinterestLink` |
| **Bluesky** | No platform-specific controls — text + images only |
| **Threads** | No platform-specific controls — text + images/video |
| **Telegram** | No platform-specific controls — text + images/video/mixed media |

## Helper Endpoints

- **Pinterest boards**: `GET /social-media/{id}/pinterest-boards` → returns `[{ boardId, name }]`
- **YouTube playlists**: `GET /social-media/{id}/youtube-playlists` → returns `[{ playlistId, title }]`
- **Connect link**: `POST /social-media/connect-link` → returns `{ connectUrl }`. Let clients connect accounts without a PostFast account. Params: `expiryDays` (1-30, default 7), `sendEmail` (bool), `email` (required if sendEmail=true)

## Rate Limits

**Global** (per API key): 60/min, 150/5min, 300/hour, 2000/day

**Per-endpoint:**
- `POST /social-posts`: 350/day
- `GET /social-posts`: 200/hour
- `GET /social-posts/analytics`: 350/hour
- `POST /social-media/connect-link`: 50/hour

**Platform limits:**
- X (Twitter) via API: **5 posts per account per day** — do not exceed this

Check `X-RateLimit-Remaining-*` headers. 429 = rate limited, check `Retry-After-*` header. For batch operations, add a 1-second delay between API calls.

## Media Specs Quick Reference

| Platform | Images | Video | Carousel |
|---|---|---|---|
| TikTok | Carousels only | ≤250MB, MP4/MOV, 3s-10min | 2-35 images |
| Instagram | JPEG/PNG | ≤1GB, 3-90s (Reels) | Up to 10 |
| Facebook | ≤30MB, JPG/PNG | 1 per post | Up to 10 images |
| YouTube | — | Shorts ≤3min, H.264 | — |
| LinkedIn | Up to 9 | ≤10min | Up to 9, or documents (PDF/PPTX/DOCX) |
| X (Twitter) | Up to 4 | — | — |
| Pinterest | 2:3 ratio ideal | Supported | 2-5 images |
| Bluesky | Up to 4 | Not supported | — |
| Threads | Supported | Supported | Up to 10 |
| Telegram | Up to 10 | Supported | Up to 10 mixed media |

## Common Gotchas

1. **Always fetch accounts first** — `socialMediaId` is a UUID, not a platform name. Call `GET /social-media/my-social-accounts` to get valid IDs.
2. **Media MUST go through 3-step upload** — No external URLs. Always: get signed URL → PUT to S3 → use the `key` in `mediaItems`.
3. **`scheduledAt` must be in the future** — ISO 8601 UTC format. Past dates return 400.
4. **Pinterest ALWAYS requires `pinterestBoardId`** — Fetch boards first with `GET /social-media/{id}/pinterest-boards`.
5. **TikTok requires video for standard posts** — Images only work in carousels (2-35 images).
6. **LinkedIn documents use `linkedinAttachmentKey`** — NOT `mediaItems`. Set `mediaItems: []` when posting documents.
7. **Content-Type on S3 PUT must match** — The `Content-Type` header in your S3 PUT must match what you requested in `get-signed-upload-urls`.
8. **Instagram Reels need video 3-90 seconds** — Outside this range returns an error.
9. **YouTube Shorts need video under 3 minutes** — H.264 codec with AAC audio recommended.
10. **X (Twitter) has a 280 character limit** — Longer content is silently truncated.
11. **Cross-posting shares controls** — The `controls` object applies to ALL posts in the batch. Platform-irrelevant controls are ignored.
12. **X (Twitter) API limit is 5 posts/account/day** — Exceeding this risks account restrictions.
13. **`firstComment` only works on 5 platforms** — X, Instagram, Facebook, YouTube, Threads. TikTok, Pinterest, Bluesky, LinkedIn return a validation error.
14. **Cannot use `xQuoteTweetUrl` and `xRetweetUrl` together** — Pick one. Retweets ignore content/media.
15. **LinkedIn documents support PDF, DOC, DOCX, PPT, PPTX** — Max 60MB. Cannot mix with regular media.
16. **Pagination is 0-based** — `page=0` returns the first page. Response `pageInfo.page` shows 1-based display number.

## Supporting Resources

**Reference docs:**
- [references/api-reference.md](references/api-reference.md) — Complete API endpoint reference with response examples
- [references/platform-controls.md](references/platform-controls.md) — All platform-specific controls with types and defaults
- [references/media-specs.md](references/media-specs.md) — Media size, format, and dimension limits per platform
- [references/upload-flow.md](references/upload-flow.md) — Detailed media upload walkthrough

**Ready-to-use examples:**
- [examples/EXAMPLES.md](examples/EXAMPLES.md) — Index of all 18 examples
- [examples/cross-platform-post.json](examples/cross-platform-post.json) — Multi-platform posting
- [examples/tiktok-video.json](examples/tiktok-video.json) — TikTok with privacy settings
- [examples/tiktok-carousel.json](examples/tiktok-carousel.json) — TikTok image carousel
- [examples/tiktok-draft.json](examples/tiktok-draft.json) — TikTok saved as draft
- [examples/instagram-reel.json](examples/instagram-reel.json) — Instagram Reel
- [examples/instagram-story.json](examples/instagram-story.json) — Instagram Story
- [examples/instagram-carousel.json](examples/instagram-carousel.json) — Instagram carousel
- [examples/facebook-reel.json](examples/facebook-reel.json) — Facebook Reel
- [examples/facebook-story.json](examples/facebook-story.json) — Facebook Story
- [examples/youtube-short.json](examples/youtube-short.json) — YouTube Short with tags
- [examples/pinterest-pin.json](examples/pinterest-pin.json) — Pinterest with board
- [examples/linkedin-document.json](examples/linkedin-document.json) — LinkedIn document post
- [examples/x-quote-tweet.json](examples/x-quote-tweet.json) — X quote tweet
- [examples/x-retweet.json](examples/x-retweet.json) — X scheduled retweet
- [examples/x-first-comment.json](examples/x-first-comment.json) — X post with auto first comment
- [examples/threads-carousel.json](examples/threads-carousel.json) — Threads image carousel
- [examples/batch-scheduling.json](examples/batch-scheduling.json) — Week of scheduled posts
- [examples/telegram-mixed-media.json](examples/telegram-mixed-media.json) — Telegram mixed media

## Quick Reference

```
# Auth
Header: pf-api-key: $POSTFAST_API_KEY

# List accounts
GET /social-media/my-social-accounts

# Schedule post
POST /social-posts  { posts: [{ content, mediaItems, scheduledAt, socialMediaId, firstComment? }], status?, approvalStatus?, controls: {} }

# Draft post (no scheduledAt needed)
POST /social-posts  { posts: [...], status: "DRAFT", controls: {} }

# List posts (page is 0-based, limit max 50)
GET /social-posts?page=0&limit=20
GET /social-posts?page=0&limit=50&platforms=X,LINKEDIN&statuses=SCHEDULED&from=2026-06-01T00:00:00Z&to=2026-06-30T23:59:59Z

# Delete post
DELETE /social-posts/:id

# Upload media (3 steps)
POST /file/get-signed-upload-urls  { contentType, count }
PUT  <signedUrl>  (raw file, matching Content-Type)
# then use key in mediaItems

# Pinterest boards
GET /social-media/:id/pinterest-boards

# YouTube playlists
GET /social-media/:id/youtube-playlists

# Post analytics (published posts with metrics)
GET /social-posts/analytics?startDate=...&endDate=...&platforms=...

# Connect link (for clients)
POST /social-media/connect-link  { expiryDays?, sendEmail?, email? }
```

## Tips for the Agent

- Always call `my-social-accounts` first to get valid `socialMediaId` values.
- For media posts, complete the full 3-step upload flow (signed URL → S3 PUT → create post).
- `scheduledAt` must be ISO 8601 UTC and in the future.
- Pinterest always requires `pinterestBoardId` — fetch boards first.
- LinkedIn documents use `linkedinAttachmentKey` instead of `mediaItems`.
- For carousels, include multiple items in `mediaItems` with sequential `sortOrder`.
- TikTok video thumbnails: set `coverTimestamp` (seconds) in `mediaItems`.
- When cross-posting, adjust content length for each platform's limits (X: 280, Bluesky: 300, TikTok: 2200).
- If the user doesn't specify a time, suggest tomorrow at 9:00 AM in their timezone.
- Batch up to 15 posts per API call for efficiency.
- Use `firstComment` for CTAs and links — keeps the main post clean and gets better engagement.
- X (Twitter) allows only 5 posts per account per day via API — warn the user if they're batching many X posts.
- For draft posts, set `status: "DRAFT"` and omit `scheduledAt` — the user can finalize in the PostFast dashboard.
- Use `GET /social-posts` with `from`/`to` filters to check what's already scheduled before adding more.

---

## 中文说明

# PostFast

通过单一 API 在 10 个平台上安排社交媒体帖子。SaaS——无需自托管。

## Setup（安装配置）

1. 在 https://app.postfa.st/register 注册（7 天免费试用，无需信用卡）
2. 进入 Workspace Settings → 生成 API 密钥
3. 设置环境变量：
   ```bash
   export POSTFAST_API_KEY="your-api-key"
   ```

Base URL：`https://api.postfa.st`
认证头：`pf-api-key: $POSTFAST_API_KEY`

## Core Workflow（核心工作流）

### 1. 列出已连接的帐户

```bash
curl -s -H "pf-api-key: $POSTFAST_API_KEY" https://api.postfa.st/social-media/my-social-accounts
```

返回 `{ id, platform, platformUsername, displayName }` 的数组。保存 `id`——它就是每个帖子都需要的 `socialMediaId`。

平台取值：`TIKTOK`、`INSTAGRAM`、`FACEBOOK`、`X`、`YOUTUBE`、`LINKEDIN`、`THREADS`、`BLUESKY`、`PINTEREST`、`TELEGRAM`

### 2. 安排一条纯文本帖子（无媒体）

```bash
curl -X POST https://api.postfa.st/social-posts \
  -H "pf-api-key: $POSTFAST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "posts": [{
      "content": "Your post text here",
      "mediaItems": [],
      "scheduledAt": "2026-06-15T10:00:00.000Z",
      "socialMediaId": "ACCOUNT_ID_HERE"
    }],
    "controls": {}
  }'
```

返回 `{ "postIds": ["uuid-1"] }`。

### 3. 安排一条带媒体的帖子（3 步流程）

**Step A** — 获取签名上传 URL：
```bash
curl -X POST https://api.postfa.st/file/get-signed-upload-urls \
  -H "pf-api-key: $POSTFAST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "contentType": "image/png", "count": 1 }'
```
返回 `[{ "key": "image/uuid.png", "signedUrl": "https://..." }]`。

**Step B** — 将文件上传到 S3：
```bash
curl -X PUT "SIGNED_URL_HERE" \
  -H "Content-Type: image/png" \
  --data-binary @/path/to/file.png
```

**Step C** — 使用媒体 key 创建帖子：
```bash
curl -X POST https://api.postfa.st/social-posts \
  -H "pf-api-key: $POSTFAST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "posts": [{
      "content": "Post with image!",
      "mediaItems": [{ "key": "image/uuid.png", "type": "IMAGE", "sortOrder": 0 }],
      "scheduledAt": "2026-06-15T10:00:00.000Z",
      "socialMediaId": "ACCOUNT_ID_HERE"
    }],
    "controls": {}
  }'
```

视频请使用 `contentType: "video/mp4"`、`type: "VIDEO"`、key 前缀 `video/`。

### 4. 列出已安排的帖子

```bash
curl -s -H "pf-api-key: $POSTFAST_API_KEY" "https://api.postfa.st/social-posts?page=0&limit=20"
```

返回 `{ "data": [...], "totalCount": 25, "pageInfo": { "page": 1, "hasNextPage": true, "perPage": 20 } }`。

**查询参数：**
- `page`（int，默认 0）— 从 0 开始的页索引。响应在 `pageInfo.page` 中显示从 1 开始的展示页码
- `limit`（int，默认 20，最大 50）— 每页条数
- `platforms`（string）— 逗号分隔的过滤器：`FACEBOOK,INSTAGRAM,X`
- `statuses`（string）— 逗号分隔：`DRAFT`、`SCHEDULED`、`PUBLISHED`、`FAILED`
- `from` / `to`（ISO 8601 UTC）— 按 `scheduledAt` 过滤的日期范围

示例：`GET /social-posts?page=0&limit=50&platforms=X,LINKEDIN&statuses=SCHEDULED&from=2026-06-01T00:00:00Z&to=2026-06-30T23:59:59Z`

### 5. 删除一条已安排的帖子

```bash
curl -X DELETE -H "pf-api-key: $POSTFAST_API_KEY" https://api.postfa.st/social-posts/POST_ID
```

### 6. 交叉发布到多个平台

在 `posts` 数组中包含多个条目，每个条目使用不同的 `socialMediaId`。它们共享相同的 `controls` 和 `mediaItems` key。

### 7. 生成连接链接（供客户使用）

让客户无需创建 PostFast 帐户即可将其社交帐户连接到你的工作区：

```bash
curl -X POST https://api.postfa.st/social-media/connect-link \
  -H "pf-api-key: $POSTFAST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "expiryDays": 7, "sendEmail": true, "email": "client@example.com" }'
```

返回 `{ "connectUrl": "https://app.postfa.st/connect?token=..." }`。分享该 URL——他们即可直接连接帐户。速率限制：50/小时。

### 8. 创建草稿帖子

省略 `scheduledAt` 并设置 `status: "DRAFT"` 以保存而不安排发布：

```bash
curl -X POST https://api.postfa.st/social-posts \
  -H "pf-api-key: $POSTFAST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "posts": [{ "content": "Draft idea...", "mediaItems": [], "socialMediaId": "ACCOUNT_ID" }],
    "status": "DRAFT",
    "controls": {}
  }'
```

### 9. 获取帖子分析数据

获取已发布的帖子及其表现指标：

```bash
curl -s -H "pf-api-key: $POSTFAST_API_KEY" \
  "https://api.postfa.st/social-posts/analytics?startDate=2026-03-01T00:00:00.000Z&endDate=2026-03-31T23:59:59.999Z&platforms=TIKTOK,INSTAGRAM"
```

**查询参数：**
- `startDate`（ISO 8601，必填）— 日期范围起点
- `endDate`（ISO 8601，必填）— 日期范围终点
- `platforms`（string，可选）— 逗号分隔的过滤器
- `socialMediaIds`（string，可选）— 逗号分隔的帐户 UUID

返回 `{ "data": [{ id, content, socialMediaId, platformPostId, publishedAt, latestMetric }] }`。

`latestMetric` 字段：`impressions`、`reach`、`likes`、`comments`、`shares`、`totalInteractions`、`fetchedAt`、`extras`。所有数字均为字符串（bigint）。若指标尚未获取，`latestMetric` 为 null。LinkedIn 个人帐户被排除在外。

速率限制：350/小时。

## Common Patterns（常见模式）

### Pattern 1：跨平台活动

在同一时间将相同内容发布到 LinkedIn、X 和 Threads：

```bash
curl -X POST https://api.postfa.st/social-posts \
  -H "pf-api-key: $POSTFAST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "posts": [
      { "content": "Big announcement!", "mediaItems": [], "scheduledAt": "2026-06-15T09:00:00.000Z", "socialMediaId": "LINKEDIN_ID" },
      { "content": "Big announcement!", "mediaItems": [], "scheduledAt": "2026-06-15T09:00:00.000Z", "socialMediaId": "X_ID" },
      { "content": "Big announcement!", "mediaItems": [], "scheduledAt": "2026-06-15T09:00:00.000Z", "socialMediaId": "THREADS_ID" }
    ],
    "controls": {}
  }'
```

完整示例见 [examples/cross-platform-post.json](examples/cross-platform-post.json)。

### Pattern 2：上传并发布 Instagram Reel

1. 用 `contentType: "video/mp4"` 获取签名 URL
2. 将视频 PUT 到签名 URL
3. 使用 `instagramPublishType: "REEL"` 创建帖子

请求体见 [examples/instagram-reel.json](examples/instagram-reel.json)。

### Pattern 3：带隐私设置的 TikTok 视频

上传视频，然后带隐私控制项发布：

```bash
# controls object:
{
  "tiktokPrivacy": "PUBLIC",
  "tiktokAllowComments": true,
  "tiktokAllowDuet": false,
  "tiktokAllowStitch": false,
  "tiktokBrandContent": true
}
```

见 [examples/tiktok-video.json](examples/tiktok-video.json)。

### Pattern 4：Pinterest pin（需要看板）

务必先获取看板，再发布：

```bash
# Step 1: Get boards
curl -s -H "pf-api-key: $POSTFAST_API_KEY" \
  https://api.postfa.st/social-media/PINTEREST_ACCOUNT_ID/pinterest-boards

# Step 2: Post with board ID
# controls: { "pinterestBoardId": "BOARD_ID", "pinterestLink": "https://yoursite.com" }
```

见 [examples/pinterest-pin.json](examples/pinterest-pin.json)。

### Pattern 5：带标签和播放列表的 YouTube Short

上传视频，然后带 YouTube 控制项发布：

```bash
# controls object:
{
  "youtubeIsShort": true,
  "youtubeTitle": "Quick Tip: Batch Your Content",
  "youtubePrivacy": "PUBLIC",
  "youtubePlaylistId": "PLxxxxxx",
  "youtubeTags": ["tips", "productivity", "social media"],
  "youtubeMadeForKids": false
}
```

见 [examples/youtube-short.json](examples/youtube-short.json)。

### Pattern 6：LinkedIn 文档帖子

文档（PDF、PPTX、DOCX）在 LinkedIn 上显示为可滑动的轮播。

1. 用 `contentType: "application/pdf"` 获取签名 URL
2. 将文件 PUT 到签名 URL
3. 使用 `linkedinAttachmentKey` 而非 `mediaItems` 创建帖子

```bash
# controls: { "linkedinAttachmentKey": "file/uuid.pdf", "linkedinAttachmentTitle": "Q1 Marketing Playbook" }
# Note: mediaItems should be [] when using linkedinAttachmentKey
```

见 [examples/linkedin-document.json](examples/linkedin-document.json)。

### Pattern 7：首条评论（发布后自动发布）

为任意帖子添加 `firstComment`——主帖上线约 10 秒后自动发布（最多重试 3 次）：

```json
{
  "posts": [{ "content": "Main post text", "firstComment": "Link: https://postfa.st", "mediaItems": [], "scheduledAt": "...", "socialMediaId": "X_ID" }],
  "controls": {}
}
```

支持平台：X、Instagram、Facebook、YouTube、Threads。不支持：TikTok、Pinterest、Bluesky、LinkedIn。

见 [examples/x-first-comment.json](examples/x-first-comment.json)。

### Pattern 8：X (Twitter) 转推

安排一条转推——content 和 media 会被忽略：

```json
{
  "posts": [{ "content": "", "scheduledAt": "...", "socialMediaId": "X_ID" }],
  "controls": { "xRetweetUrl": "https://x.com/username/status/1234567890" }
}
```

见 [examples/x-retweet.json](examples/x-retweet.json)。若想带自己的评论引用推文，请改用 `xQuoteTweetUrl`。见 [examples/x-quote-tweet.json](examples/x-quote-tweet.json)。

### Pattern 9：批量安排（一周的帖子）

在单次 API 调用中安排多条不同时间发布的帖子（每次请求最多 15 条）：

见 [examples/batch-scheduling.json](examples/batch-scheduling.json)。

## Platform-Specific Controls（平台专属控制项）

在 `controls` 对象中传入这些。完整细节见 [references/platform-controls.md](references/platform-controls.md)。

| 平台 | 关键控制项 |
|---|---|
| **TikTok** | `tiktokPrivacy`, `tiktokAllowComments`, `tiktokAllowDuet`, `tiktokAllowStitch`, `tiktokIsDraft`, `tiktokBrandOrganic`, `tiktokBrandContent`, `tiktokAutoAddMusic` |
| **Instagram** | `instagramPublishType` (TIMELINE/STORY/REEL), `instagramPostToGrid`, `instagramCollaborators` |
| **Facebook** | `facebookContentType` (POST/REEL/STORY), `facebookReelsCollaborators` |
| **YouTube** | `youtubeIsShort`, `youtubeTitle`, `youtubePrivacy`, `youtubePlaylistId`, `youtubeTags`, `youtubeMadeForKids`, `youtubeCategoryId` |
| **LinkedIn** | `linkedinAttachmentKey`, `linkedinAttachmentTitle`（用于文档帖子） |
| **X (Twitter)** | `xQuoteTweetUrl`（引用推文）, `xRetweetUrl`（转推）, `xCommunityId`（发布到社区） |
| **Pinterest** | `pinterestBoardId`（必填）, `pinterestLink` |
| **Bluesky** | 无平台专属控制项——仅文本 + 图片 |
| **Threads** | 无平台专属控制项——文本 + 图片/视频 |
| **Telegram** | 无平台专属控制项——文本 + 图片/视频/混合媒体 |

## Helper Endpoints（辅助端点）

- **Pinterest 看板**：`GET /social-media/{id}/pinterest-boards` → 返回 `[{ boardId, name }]`
- **YouTube 播放列表**：`GET /social-media/{id}/youtube-playlists` → 返回 `[{ playlistId, title }]`
- **连接链接**：`POST /social-media/connect-link` → 返回 `{ connectUrl }`。让客户无需 PostFast 帐户即可连接帐户。参数：`expiryDays`（1-30，默认 7）、`sendEmail`（bool）、`email`（当 sendEmail=true 时必填）

## Rate Limits（速率限制）

**全局**（按 API 密钥）：60/分钟、150/5 分钟、300/小时、2000/天

**按端点：**
- `POST /social-posts`：350/天
- `GET /social-posts`：200/小时
- `GET /social-posts/analytics`：350/小时
- `POST /social-media/connect-link`：50/小时

**平台限制：**
- 通过 API 使用 X (Twitter)：**每个帐户每天 5 条帖子**——不要超过此限制

检查 `X-RateLimit-Remaining-*` 头。429 = 受速率限制，请检查 `Retry-After-*` 头。批量操作时，在 API 调用之间加 1 秒延迟。

## Media Specs Quick Reference（媒体规格速查）

| 平台 | 图片 | 视频 | 轮播 |
|---|---|---|---|
| TikTok | 仅轮播 | ≤250MB，MP4/MOV，3s-10min | 2-35 张图片 |
| Instagram | JPEG/PNG | ≤1GB，3-90s（Reels） | 最多 10 |
| Facebook | ≤30MB，JPG/PNG | 每帖 1 个 | 最多 10 张图片 |
| YouTube | — | Shorts ≤3min，H.264 | — |
| LinkedIn | 最多 9 | ≤10min | 最多 9，或文档（PDF/PPTX/DOCX） |
| X (Twitter) | 最多 4 | — | — |
| Pinterest | 2:3 比例最佳 | 支持 | 2-5 张图片 |
| Bluesky | 最多 4 | 不支持 | — |
| Threads | 支持 | 支持 | 最多 10 |
| Telegram | 最多 10 | 支持 | 最多 10 个混合媒体 |

## Common Gotchas（常见坑）

1. **务必先获取帐户** — `socialMediaId` 是 UUID，而非平台名称。调用 `GET /social-media/my-social-accounts` 以获取有效 ID。
2. **媒体必须走 3 步上传** — 不接受外部 URL。始终遵循：获取签名 URL → PUT 到 S3 → 在 `mediaItems` 中使用 `key`。
3. **`scheduledAt` 必须是未来时间** — ISO 8601 UTC 格式。过去的日期返回 400。
4. **Pinterest 始终需要 `pinterestBoardId`** — 先用 `GET /social-media/{id}/pinterest-boards` 获取看板。
5. **TikTok 标准帖子需要视频** — 图片仅在轮播中有效（2-35 张图片）。
6. **LinkedIn 文档使用 `linkedinAttachmentKey`** — 而非 `mediaItems`。发布文档时设置 `mediaItems: []`。
7. **S3 PUT 的 Content-Type 必须匹配** — 你 S3 PUT 中的 `Content-Type` 头必须与你在 `get-signed-upload-urls` 中请求的一致。
8. **Instagram Reels 需要 3-90 秒的视频** — 超出此范围返回错误。
9. **YouTube Shorts 需要小于 3 分钟的视频** — 推荐 H.264 编码搭配 AAC 音频。
10. **X (Twitter) 有 280 字符限制** — 更长的内容会被静默截断。
11. **交叉发布共享 controls** — `controls` 对象适用于批次中的所有帖子。与平台无关的控制项会被忽略。
12. **X (Twitter) API 限制为每个帐户每天 5 条帖子** — 超过会有帐户受限风险。
13. **`firstComment` 仅在 5 个平台上有效** — X、Instagram、Facebook、YouTube、Threads。TikTok、Pinterest、Bluesky、LinkedIn 会返回校验错误。
14. **不能同时使用 `xQuoteTweetUrl` 和 `xRetweetUrl`** — 二选一。转推会忽略 content/media。
15. **LinkedIn 文档支持 PDF、DOC、DOCX、PPT、PPTX** — 最大 60MB。不能与常规媒体混用。
16. **分页从 0 开始** — `page=0` 返回第一页。响应 `pageInfo.page` 显示从 1 开始的展示页码。

## Supporting Resources（支持资源）

**参考文档：**
- [references/api-reference.md](references/api-reference.md) — 完整的 API 端点参考及响应示例
- [references/platform-controls.md](references/platform-controls.md) — 所有平台专属控制项及其类型与默认值
- [references/media-specs.md](references/media-specs.md) — 各平台的媒体大小、格式和尺寸限制
- [references/upload-flow.md](references/upload-flow.md) — 详细的媒体上传演练

**开箱即用的示例：**
- [examples/EXAMPLES.md](examples/EXAMPLES.md) — 全部 18 个示例的索引
- [examples/cross-platform-post.json](examples/cross-platform-post.json) — 多平台发布
- [examples/tiktok-video.json](examples/tiktok-video.json) — 带隐私设置的 TikTok
- [examples/tiktok-carousel.json](examples/tiktok-carousel.json) — TikTok 图片轮播
- [examples/tiktok-draft.json](examples/tiktok-draft.json) — 保存为草稿的 TikTok
- [examples/instagram-reel.json](examples/instagram-reel.json) — Instagram Reel
- [examples/instagram-story.json](examples/instagram-story.json) — Instagram Story
- [examples/instagram-carousel.json](examples/instagram-carousel.json) — Instagram 轮播
- [examples/facebook-reel.json](examples/facebook-reel.json) — Facebook Reel
- [examples/facebook-story.json](examples/facebook-story.json) — Facebook Story
- [examples/youtube-short.json](examples/youtube-short.json) — 带标签的 YouTube Short
- [examples/pinterest-pin.json](examples/pinterest-pin.json) — 带看板的 Pinterest
- [examples/linkedin-document.json](examples/linkedin-document.json) — LinkedIn 文档帖子
- [examples/x-quote-tweet.json](examples/x-quote-tweet.json) — X 引用推文
- [examples/x-retweet.json](examples/x-retweet.json) — X 定时转推
- [examples/x-first-comment.json](examples/x-first-comment.json) — 带自动首条评论的 X 帖子
- [examples/threads-carousel.json](examples/threads-carousel.json) — Threads 图片轮播
- [examples/batch-scheduling.json](examples/batch-scheduling.json) — 一周的定时帖子
- [examples/telegram-mixed-media.json](examples/telegram-mixed-media.json) — Telegram 混合媒体

## Quick Reference（速查）

```
# Auth
Header: pf-api-key: $POSTFAST_API_KEY

# List accounts
GET /social-media/my-social-accounts

# Schedule post
POST /social-posts  { posts: [{ content, mediaItems, scheduledAt, socialMediaId, firstComment? }], status?, approvalStatus?, controls: {} }

# Draft post (no scheduledAt needed)
POST /social-posts  { posts: [...], status: "DRAFT", controls: {} }

# List posts (page is 0-based, limit max 50)
GET /social-posts?page=0&limit=20
GET /social-posts?page=0&limit=50&platforms=X,LINKEDIN&statuses=SCHEDULED&from=2026-06-01T00:00:00Z&to=2026-06-30T23:59:59Z

# Delete post
DELETE /social-posts/:id

# Upload media (3 steps)
POST /file/get-signed-upload-urls  { contentType, count }
PUT  <signedUrl>  (raw file, matching Content-Type)
# then use key in mediaItems

# Pinterest boards
GET /social-media/:id/pinterest-boards

# YouTube playlists
GET /social-media/:id/youtube-playlists

# Post analytics (published posts with metrics)
GET /social-posts/analytics?startDate=...&endDate=...&platforms=...

# Connect link (for clients)
POST /social-media/connect-link  { expiryDays?, sendEmail?, email? }
```

## Tips for the Agent（给智能体的提示）

- 始终先调用 `my-social-accounts` 以获取有效的 `socialMediaId` 值。
- 对于带媒体的帖子，完成完整的 3 步上传流程（签名 URL → S3 PUT → 创建帖子）。
- `scheduledAt` 必须是 ISO 8601 UTC 且为未来时间。
- Pinterest 始终需要 `pinterestBoardId`——先获取看板。
- LinkedIn 文档使用 `linkedinAttachmentKey` 而非 `mediaItems`。
- 对于轮播，在 `mediaItems` 中包含多个条目并设置连续的 `sortOrder`。
- TikTok 视频缩略图：在 `mediaItems` 中设置 `coverTimestamp`（秒）。
- 交叉发布时，针对每个平台的限制调整内容长度（X：280，Bluesky：300，TikTok：2200）。
- 如果用户未指定时间，建议其所在时区的次日上午 9:00。
- 为提升效率，每次 API 调用最多批量处理 15 条帖子。
- 将 `firstComment` 用于 CTA 和链接——保持主帖整洁并获得更好的互动。
- 通过 API 使用 X (Twitter) 时每个帐户每天仅允许 5 条帖子——若用户批量发布大量 X 帖子，请提醒他们。
- 对于草稿帖子，设置 `status: "DRAFT"` 并省略 `scheduledAt`——用户可在 PostFast 仪表板中最终确认。
- 在添加更多帖子之前，使用带 `from`/`to` 过滤器的 `GET /social-posts` 检查已经安排了哪些内容。
