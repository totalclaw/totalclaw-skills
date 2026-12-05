---
name: adaptlypost
description: |
  使用 AdaptlyPost API 安排和管理 Instagram、X (Twitter)、Bluesky、TikTok、Threads、LinkedIn、Facebook、Pinterest 和 YouTube 上的社交媒体帖子。当用户想要安排社交媒体帖子、管理社交媒体内容、上传社交帖子媒体、列出连接的社交帐户、检查帖子状态、将内容交叉发布到多个平台或自动化其社交媒体工作流程时使用。 AdaptlyPost 是一款 SaaS 工具——无需自托管。
description_en: "Schedule and manage social media posts on Instagram, X (Twitter), Bluesky, TikTok, Threads, LinkedIn, Facebook, Pinterest, and YouTube with AdaptlyPost API. Use when the user wants to schedule social media posts, manage social media content, upload social post media, list connected social accounts, check post status, cross-post content to multiple platforms, or automate their social media workflow. AdaptlyPost is a SaaS tool—no self-hosting required."
description_ar: "استخدم AdaptlyPost API لجدولة منشورات وسائل التواصل الاجتماعي وإدارتها على Instagram وX (Twitter) وBluesky وTikTok وThreads وLinkedIn وFacebook وPinterest وYouTube. استخدمه عندما يريد المستخدم جدولة منشورات وسائل التواصل الاجتماعي، أو إدارة محتوى وسائل التواصل الاجتماعي، أو رفع وسائط المنشورات، أو سرد حسابات التواصل الاجتماعي المتصلة، أو التحقق من حالة المنشور، أو النشر المتقاطع للمحتوى على منصات متعددة، أو أتمتة سير عمل وسائل التواصل الاجتماعي. AdaptlyPost أداة SaaS — لا حاجة للاستضافة الذاتية."
description_ms: "Jadualkan dan urus siaran media sosial di Instagram, X (Twitter), Bluesky, TikTok, Threads, LinkedIn, Facebook, Pinterest dan YouTube menggunakan AdaptlyPost. Gunakan apabila pengguna ingin menjadualkan siaran media sosial, mengurus kandungan media sosial, memuat naik media siaran sosial, menyenaraikan akaun sosial yang disambungkan, menyemak status siaran, menyiarkan kandungan silang ke berbilang platform atau mengautomasikan aliran media sosial mereka. AdaptlyPost ialah alat SaaS — tiada pengehosan sendiri diperlukan."
description_vi: "Lên lịch và quản lý bài đăng mạng xã hội trên Instagram, X (Twitter), Bluesky, TikTok, Threads, LinkedIn, Facebook, Pinterest và YouTube bằng AdaptlyPost. Sử dụng khi người dùng muốn lên lịch bài đăng mạng xã hội, quản lý nội dung mạng xã hội, tải lên phương tiện cho bài đăng xã hội, liệt kê tài khoản xã hội đã kết nối, kiểm tra trạng thái bài đăng, đăng chéo nội dung lên nhiều nền tảng hoặc tự động hóa quy trình mạng xã hội của họ. AdaptlyPost là công cụ SaaS — không cần tự lưu trữ."
homepage: https://adaptlypost.com
metadata: { 'openclaw': { 'emoji': '📬', 'primaryEnv': 'ADAPTLYPOST_API_KEY', 'requires': { 'env': ['ADAPTLYPOST_API_KEY'] } } }
---

# AdaptlyPost

Schedule social media posts across 9 platforms from one API. SaaS — no self-hosting needed.

## Setup

1. Sign up at https://adaptlypost.com/signup
2. Go to Settings → API Tokens → generate an API token
3. Set the environment variable:
   ```bash
   export ADAPTLYPOST_API_KEY="adaptly_your-token-here"
   ```

Base URL: `https://post.adaptlypost.com/post/api/v1`
Auth header: `Authorization: Bearer $ADAPTLYPOST_API_KEY`

## Core Workflow

### 1. List connected accounts

```bash
curl -s -H "Authorization: Bearer $ADAPTLYPOST_API_KEY" \
  https://post.adaptlypost.com/post/api/v1/social-accounts
```

Returns `{ "accounts": [{ "id", "platform", "displayName", "username", "avatarUrl" }] }`. Save the `id` — you'll use it as a connection ID when creating posts.

### 2. Publish a post immediately (no scheduling)

To publish right away, simply **omit `scheduledAt` entirely** and do NOT set `saveAsDraft`:

```bash
curl -X POST https://post.adaptlypost.com/post/api/v1/social-posts \
  -H "Authorization: Bearer $ADAPTLYPOST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "platforms": ["TWITTER"],
    "contentType": "TEXT",
    "text": "This goes live right now!",
    "timezone": "America/New_York",
    "twitterConnectionIds": ["CONNECTION_ID_HERE"]
  }'
```

**IMPORTANT**: Do NOT set `scheduledAt` to a time in the near future as a workaround. Omitting `scheduledAt` is the correct way to publish immediately.

Returns `{ "postId", "queuedPlatforms", "skippedPlatforms", "isScheduled", "scheduledAt" }`.

**Important**: You must include the correct `*ConnectionIds` array for each platform in `platforms`. For example, if posting to Instagram and Twitter, include both `instagramConnectionIds` and `twitterConnectionIds`. For Facebook, use `pageIds` instead.

### 3. Schedule a text post for later

```bash
curl -X POST https://post.adaptlypost.com/post/api/v1/social-posts \
  -H "Authorization: Bearer $ADAPTLYPOST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "platforms": ["TWITTER"],
    "contentType": "TEXT",
    "text": "Your post text here",
    "timezone": "America/New_York",
    "scheduledAt": "2026-06-15T10:00:00.000Z",
    "twitterConnectionIds": ["CONNECTION_ID_HERE"]
  }'
```

### 4. Save a post as draft (no scheduling)

Same as scheduling, but set `saveAsDraft: true` and omit `scheduledAt`:

```bash
curl -X POST https://post.adaptlypost.com/post/api/v1/social-posts \
  -H "Authorization: Bearer $ADAPTLYPOST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "platforms": ["INSTAGRAM"],
    "contentType": "TEXT",
    "text": "Draft post to review later",
    "timezone": "Europe/London",
    "saveAsDraft": true,
    "instagramConnectionIds": ["CONNECTION_ID_HERE"]
  }'
```

### 5. Schedule a post with media (3-step flow)

**Step A** — Get presigned upload URLs:

```bash
curl -X POST https://post.adaptlypost.com/post/api/v1/upload-urls \
  -H "Authorization: Bearer $ADAPTLYPOST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "files": [{ "fileName": "photo.jpg", "mimeType": "image/jpeg" }] }'
```

Returns `{ "urls": [{ "fileName", "uploadUrl", "publicUrl", "key", "expiresAt" }] }`.

**Step B** — Upload file to storage:

```bash
curl -X PUT "UPLOAD_URL_HERE" \
  -H "Content-Type: image/jpeg" \
  --data-binary @/path/to/photo.jpg
```

**Step C** — Create post with the public URL:

```bash
curl -X POST https://post.adaptlypost.com/post/api/v1/social-posts \
  -H "Authorization: Bearer $ADAPTLYPOST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "platforms": ["INSTAGRAM"],
    "contentType": "IMAGE",
    "text": "Post with image!",
    "mediaUrls": ["PUBLIC_URL_FROM_STEP_A"],
    "timezone": "America/New_York",
    "scheduledAt": "2026-06-15T10:00:00.000Z",
    "instagramConnectionIds": ["CONNECTION_ID_HERE"]
  }'
```

For video: use `mimeType: "video/mp4"`, `contentType: "VIDEO"`.
For carousel: upload multiple files, include all public URLs in `mediaUrls`, use `contentType: "CAROUSEL"`.

### 6. List posts

```bash
curl -s -H "Authorization: Bearer $ADAPTLYPOST_API_KEY" \
  "https://post.adaptlypost.com/post/api/v1/social-posts?limit=20&offset=0"
```

Returns `{ "posts": [...], "total": 25, "hasMore": true }`. Use `limit` (1-100, default 20) and `offset` (default 0) for pagination.

### 7. Get post details

```bash
curl -s -H "Authorization: Bearer $ADAPTLYPOST_API_KEY" \
  https://post.adaptlypost.com/post/api/v1/social-posts/POST_ID
```

Returns full post object with platform-specific status for each target platform.

### 8. Cross-post to multiple platforms

Include multiple platforms and their connection IDs in a single request:

```bash
curl -X POST https://post.adaptlypost.com/post/api/v1/social-posts \
  -H "Authorization: Bearer $ADAPTLYPOST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "platforms": ["TWITTER", "BLUESKY", "LINKEDIN"],
    "contentType": "TEXT",
    "text": "Same post across 3 platforms!",
    "timezone": "America/New_York",
    "scheduledAt": "2026-06-15T10:00:00.000Z",
    "twitterConnectionIds": ["TWITTER_ID"],
    "blueskyConnectionIds": ["BLUESKY_ID"],
    "linkedinConnectionIds": ["LINKEDIN_ID"]
  }'
```

### 9. Use per-platform text

Override the default text for specific platforms:

```bash
curl -X POST https://post.adaptlypost.com/post/api/v1/social-posts \
  -H "Authorization: Bearer $ADAPTLYPOST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "platforms": ["TWITTER", "LINKEDIN"],
    "contentType": "TEXT",
    "text": "Default text for all platforms",
    "platformTexts": [
      { "platform": "TWITTER", "text": "Short version for X #shortform" },
      { "platform": "LINKEDIN", "text": "Longer professional version with more detail for LinkedIn audience." }
    ],
    "timezone": "America/New_York",
    "scheduledAt": "2026-06-15T10:00:00.000Z",
    "twitterConnectionIds": ["TWITTER_ID"],
    "linkedinConnectionIds": ["LINKEDIN_ID"]
  }'
```

## Platform-Specific Configs

Pass these as config arrays in the request body. See [references/platform-configs.md](references/platform-configs.md) for full details.

| Platform        | Config Field       | Key Options                                                                                                             |
| --------------- | ------------------ | ----------------------------------------------------------------------------------------------------------------------- |
| **TikTok**      | `tiktokConfigs`    | `privacyLevel` (required), `allowComments`, `allowDuet`, `allowStitch`, `sendAsDraft`, `brandedContent`, `autoAddMusic` |
| **Instagram**   | `instagramConfigs` | `postType` (FEED/REEL/STORY)                                                                                            |
| **Facebook**    | `facebookConfigs`  | `postType` (FEED/REEL/STORY), `videoTitle`                                                                              |
| **YouTube**     | `youtubeConfigs`   | `postType` (VIDEO/SHORTS), `videoTitle`, `tags`, `privacyStatus`, `madeForKids`, `playlistId`                           |
| **Pinterest**   | `pinterestConfigs` | `boardId` (required), `title`, `link`                                                                                   |
| **X (Twitter)** | —                  | No config object, uses `twitterConnectionIds` only                                                                      |
| **Bluesky**     | —                  | No config object, uses `blueskyConnectionIds` only                                                                      |
| **Threads**     | —                  | No config object, uses `threadsConnectionIds` only                                                                      |
| **LinkedIn**    | —                  | No config object, uses `linkedinConnectionIds` only                                                                     |

**Example with TikTok config:**

```bash
curl -X POST https://post.adaptlypost.com/post/api/v1/social-posts \
  -H "Authorization: Bearer $ADAPTLYPOST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "platforms": ["TIKTOK"],
    "contentType": "VIDEO",
    "text": "Check out this clip!",
    "mediaUrls": ["https://cdn.adaptlypost.com/social-media-posts/uuid/video.mp4"],
    "timezone": "America/New_York",
    "scheduledAt": "2026-06-15T18:00:00.000Z",
    "tiktokConnectionIds": ["TIKTOK_ID"],
    "tiktokConfigs": [{
      "connectionId": "TIKTOK_ID",
      "privacyLevel": "PUBLIC_TO_EVERYONE",
      "allowComments": true,
      "allowDuet": false,
      "allowStitch": true
    }]
  }'
```

## Supported File Types for Upload

| MIME Type         | Extension   | Use For |
| ----------------- | ----------- | ------- |
| `image/jpeg`      | .jpg, .jpeg | Images  |
| `image/png`       | .png        | Images  |
| `image/webp`      | .webp       | Images  |
| `video/mp4`       | .mp4        | Videos  |
| `video/quicktime` | .mov        | Videos  |

Upload 1-20 files per request.

## Media Specs Quick Reference

| Platform    | Images          | Video                     | Carousel        |
| ----------- | --------------- | ------------------------- | --------------- |
| TikTok      | Carousels only  | MP4/MOV, ≤250MB, 3s-10min | 2-35 images     |
| Instagram   | JPEG/PNG        | ≤1GB, 3-90s (Reels)       | Up to 10        |
| Facebook    | ≤30MB, JPG/PNG  | 1 per post                | Up to 10 images |
| YouTube     | —               | Shorts ≤3min, H.264       | —               |
| LinkedIn    | Up to 9         | ≤10min                    | Up to 9         |
| X (Twitter) | Up to 4         | —                         | —               |
| Pinterest   | 2:3 ratio ideal | Supported                 | 2-5 images      |
| Bluesky     | Up to 4         | Not supported             | —               |
| Threads     | Supported       | Supported                 | Up to 10        |

## Tips for the Agent

### CRITICAL — Always ask before posting

- **NEVER assume** whether the user wants to post now, schedule for later, or save as draft. **ALWAYS ask** the user: "Do you want to post this now, schedule it for a specific time, or save it as a draft?" Wait for their answer before making the API call.
- If the user says "post now", "publish now", or "right away": **completely omit `scheduledAt` from the request body** — do NOT set it to a time in the near future. The API publishes immediately when `scheduledAt` is absent.
- If the user says "schedule": ask for the date and time, then set `scheduledAt` to an ISO 8601 timestamp.
- If the user says "draft": set `saveAsDraft: true` and omit `scheduledAt`.

### Timezone handling

- The `timezone` field is **required** on every post creation request.
- **On the first interaction**, ask the user: "What timezone are you in? (e.g., Europe/Berlin, America/New_York)". Once they answer, **remember it for all future posts** in this conversation — do not ask again.
- If the user has previously told you their timezone in this conversation, reuse it silently.
- Common timezones: `Europe/London`, `Europe/Berlin`, `Europe/Paris`, `America/New_York`, `America/Chicago`, `America/Los_Angeles`, `Asia/Tokyo`, `Australia/Sydney`.

### API workflow

- Always call `/social-accounts` first to get valid connection IDs for each platform.
- For media posts, complete the full 3-step upload flow (get upload URL → PUT file → create post with `mediaUrls`).
- `scheduledAt` must be ISO 8601 and in the future. Omit it when using `saveAsDraft: true`.
- Each platform needs its connection IDs: `twitterConnectionIds`, `instagramConnectionIds`, `blueskyConnectionIds`, `linkedinConnectionIds`, `tiktokConnectionIds`, `threadsConnectionIds`, `pinterestConnectionIds`, `youtubeConnectionIds`. Facebook uses `pageIds`.
- TikTok configs **require** `privacyLevel` — always set it (e.g., `PUBLIC_TO_EVERYONE`).
- Pinterest configs **require** `boardId` — there is no way to fetch boards via this API currently, so ask the user which board to use.
- For carousels, upload multiple files and include all public URLs in `mediaUrls`.
- Use `platformTexts` to customize text per platform when cross-posting.
- Content types: `TEXT` (no media), `IMAGE` (single image), `VIDEO` (single video), `CAROUSEL` (multiple images/videos).
- Check `skippedPlatforms` in the response — it tells you if any platform was skipped and why.

---

## 中文说明

# AdaptlyPost

通过一个 API 在 9 个平台上安排社交媒体帖子。SaaS——无需自托管。

## 设置

1. 在 https://adaptlypost.com/signup 注册
2. 前往 Settings → API Tokens → 生成一个 API 令牌
3. 设置环境变量：
   ```bash
   export ADAPTLYPOST_API_KEY="adaptly_your-token-here"
   ```

基础 URL：`https://post.adaptlypost.com/post/api/v1`
认证头：`Authorization: Bearer $ADAPTLYPOST_API_KEY`

## 核心工作流

### 1. 列出已连接的账户

```bash
curl -s -H "Authorization: Bearer $ADAPTLYPOST_API_KEY" \
  https://post.adaptlypost.com/post/api/v1/social-accounts
```

返回 `{ "accounts": [{ "id", "platform", "displayName", "username", "avatarUrl" }] }`。保存 `id`——在创建帖子时你将把它用作连接 ID。

### 2. 立即发布帖子（不安排时间）

要立即发布，只需**完全省略 `scheduledAt`**，并且不要设置 `saveAsDraft`：

```bash
curl -X POST https://post.adaptlypost.com/post/api/v1/social-posts \
  -H "Authorization: Bearer $ADAPTLYPOST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "platforms": ["TWITTER"],
    "contentType": "TEXT",
    "text": "This goes live right now!",
    "timezone": "America/New_York",
    "twitterConnectionIds": ["CONNECTION_ID_HERE"]
  }'
```

**重要**：不要将 `scheduledAt` 设置为近期某个时间作为变通办法。省略 `scheduledAt` 才是立即发布的正确方式。

返回 `{ "postId", "queuedPlatforms", "skippedPlatforms", "isScheduled", "scheduledAt" }`。

**重要**：你必须为 `platforms` 中的每个平台包含正确的 `*ConnectionIds` 数组。例如，如果发布到 Instagram 和 Twitter，则需同时包含 `instagramConnectionIds` 和 `twitterConnectionIds`。对于 Facebook，则改用 `pageIds`。

### 3. 安排一条稍后发布的文本帖子

```bash
curl -X POST https://post.adaptlypost.com/post/api/v1/social-posts \
  -H "Authorization: Bearer $ADAPTLYPOST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "platforms": ["TWITTER"],
    "contentType": "TEXT",
    "text": "Your post text here",
    "timezone": "America/New_York",
    "scheduledAt": "2026-06-15T10:00:00.000Z",
    "twitterConnectionIds": ["CONNECTION_ID_HERE"]
  }'
```

### 4. 将帖子保存为草稿（不安排时间）

与安排发布相同，但设置 `saveAsDraft: true` 并省略 `scheduledAt`：

```bash
curl -X POST https://post.adaptlypost.com/post/api/v1/social-posts \
  -H "Authorization: Bearer $ADAPTLYPOST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "platforms": ["INSTAGRAM"],
    "contentType": "TEXT",
    "text": "Draft post to review later",
    "timezone": "Europe/London",
    "saveAsDraft": true,
    "instagramConnectionIds": ["CONNECTION_ID_HERE"]
  }'
```

### 5. 安排带媒体的帖子（3 步流程）

**步骤 A** — 获取预签名上传 URL：

```bash
curl -X POST https://post.adaptlypost.com/post/api/v1/upload-urls \
  -H "Authorization: Bearer $ADAPTLYPOST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "files": [{ "fileName": "photo.jpg", "mimeType": "image/jpeg" }] }'
```

返回 `{ "urls": [{ "fileName", "uploadUrl", "publicUrl", "key", "expiresAt" }] }`。

**步骤 B** — 将文件上传到存储：

```bash
curl -X PUT "UPLOAD_URL_HERE" \
  -H "Content-Type: image/jpeg" \
  --data-binary @/path/to/photo.jpg
```

**步骤 C** — 使用公开 URL 创建帖子：

```bash
curl -X POST https://post.adaptlypost.com/post/api/v1/social-posts \
  -H "Authorization: Bearer $ADAPTLYPOST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "platforms": ["INSTAGRAM"],
    "contentType": "IMAGE",
    "text": "Post with image!",
    "mediaUrls": ["PUBLIC_URL_FROM_STEP_A"],
    "timezone": "America/New_York",
    "scheduledAt": "2026-06-15T10:00:00.000Z",
    "instagramConnectionIds": ["CONNECTION_ID_HERE"]
  }'
```

对于视频：使用 `mimeType: "video/mp4"`、`contentType: "VIDEO"`。
对于轮播：上传多个文件，将所有公开 URL 包含在 `mediaUrls` 中，并使用 `contentType: "CAROUSEL"`。

### 6. 列出帖子

```bash
curl -s -H "Authorization: Bearer $ADAPTLYPOST_API_KEY" \
  "https://post.adaptlypost.com/post/api/v1/social-posts?limit=20&offset=0"
```

返回 `{ "posts": [...], "total": 25, "hasMore": true }`。使用 `limit`（1-100，默认 20）和 `offset`（默认 0）进行分页。

### 7. 获取帖子详情

```bash
curl -s -H "Authorization: Bearer $ADAPTLYPOST_API_KEY" \
  https://post.adaptlypost.com/post/api/v1/social-posts/POST_ID
```

返回完整的帖子对象，包含每个目标平台的平台专属状态。

### 8. 交叉发布到多个平台

在单次请求中包含多个平台及其连接 ID：

```bash
curl -X POST https://post.adaptlypost.com/post/api/v1/social-posts \
  -H "Authorization: Bearer $ADAPTLYPOST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "platforms": ["TWITTER", "BLUESKY", "LINKEDIN"],
    "contentType": "TEXT",
    "text": "Same post across 3 platforms!",
    "timezone": "America/New_York",
    "scheduledAt": "2026-06-15T10:00:00.000Z",
    "twitterConnectionIds": ["TWITTER_ID"],
    "blueskyConnectionIds": ["BLUESKY_ID"],
    "linkedinConnectionIds": ["LINKEDIN_ID"]
  }'
```

### 9. 使用按平台定制的文本

为特定平台覆盖默认文本：

```bash
curl -X POST https://post.adaptlypost.com/post/api/v1/social-posts \
  -H "Authorization: Bearer $ADAPTLYPOST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "platforms": ["TWITTER", "LINKEDIN"],
    "contentType": "TEXT",
    "text": "Default text for all platforms",
    "platformTexts": [
      { "platform": "TWITTER", "text": "Short version for X #shortform" },
      { "platform": "LINKEDIN", "text": "Longer professional version with more detail for LinkedIn audience." }
    ],
    "timezone": "America/New_York",
    "scheduledAt": "2026-06-15T10:00:00.000Z",
    "twitterConnectionIds": ["TWITTER_ID"],
    "linkedinConnectionIds": ["LINKEDIN_ID"]
  }'
```

## 平台专属配置

将这些作为配置数组传入请求体。完整细节参见 [references/platform-configs.md](references/platform-configs.md)。

| 平台        | 配置字段       | 关键选项                                                                                                             |
| --------------- | ------------------ | ----------------------------------------------------------------------------------------------------------------------- |
| **TikTok**      | `tiktokConfigs`    | `privacyLevel`（必填）、`allowComments`、`allowDuet`、`allowStitch`、`sendAsDraft`、`brandedContent`、`autoAddMusic` |
| **Instagram**   | `instagramConfigs` | `postType`（FEED/REEL/STORY）                                                                                            |
| **Facebook**    | `facebookConfigs`  | `postType`（FEED/REEL/STORY）、`videoTitle`                                                                              |
| **YouTube**     | `youtubeConfigs`   | `postType`（VIDEO/SHORTS）、`videoTitle`、`tags`、`privacyStatus`、`madeForKids`、`playlistId`                           |
| **Pinterest**   | `pinterestConfigs` | `boardId`（必填）、`title`、`link`                                                                                   |
| **X (Twitter)** | —                  | 无配置对象，仅使用 `twitterConnectionIds`                                                                      |
| **Bluesky**     | —                  | 无配置对象，仅使用 `blueskyConnectionIds`                                                                      |
| **Threads**     | —                  | 无配置对象，仅使用 `threadsConnectionIds`                                                                      |
| **LinkedIn**    | —                  | 无配置对象，仅使用 `linkedinConnectionIds`                                                                     |

**带 TikTok 配置的示例：**

```bash
curl -X POST https://post.adaptlypost.com/post/api/v1/social-posts \
  -H "Authorization: Bearer $ADAPTLYPOST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "platforms": ["TIKTOK"],
    "contentType": "VIDEO",
    "text": "Check out this clip!",
    "mediaUrls": ["https://cdn.adaptlypost.com/social-media-posts/uuid/video.mp4"],
    "timezone": "America/New_York",
    "scheduledAt": "2026-06-15T18:00:00.000Z",
    "tiktokConnectionIds": ["TIKTOK_ID"],
    "tiktokConfigs": [{
      "connectionId": "TIKTOK_ID",
      "privacyLevel": "PUBLIC_TO_EVERYONE",
      "allowComments": true,
      "allowDuet": false,
      "allowStitch": true
    }]
  }'
```

## 支持上传的文件类型

| MIME 类型         | 扩展名   | 用途 |
| ----------------- | ----------- | ------- |
| `image/jpeg`      | .jpg, .jpeg | 图片  |
| `image/png`       | .png        | 图片  |
| `image/webp`      | .webp       | 图片  |
| `video/mp4`       | .mp4        | 视频  |
| `video/quicktime` | .mov        | 视频  |

每次请求上传 1-20 个文件。

## 媒体规格快速参考

| 平台    | 图片          | 视频                     | 轮播        |
| ----------- | --------------- | ------------------------- | --------------- |
| TikTok      | 仅限轮播  | MP4/MOV，≤250MB，3 秒-10 分钟 | 2-35 张图片     |
| Instagram   | JPEG/PNG        | ≤1GB，3-90 秒（Reels）       | 最多 10 张        |
| Facebook    | ≤30MB，JPG/PNG  | 每帖 1 个                | 最多 10 张图片 |
| YouTube     | —               | Shorts ≤3 分钟，H.264       | —               |
| LinkedIn    | 最多 9 张          | ≤10 分钟                    | 最多 9 张          |
| X (Twitter) | 最多 4 张         | —                         | —               |
| Pinterest   | 理想比例 2:3 | 支持                 | 2-5 张图片      |
| Bluesky     | 最多 4 张         | 不支持             | —               |
| Threads     | 支持       | 支持                 | 最多 10 张          |

## 给代理的提示

### 关键 — 发布前务必询问

- **绝不假设**用户是想立即发布、安排稍后发布，还是保存为草稿。**务必询问**用户："你想现在发布、安排在特定时间发布，还是保存为草稿？" 在发起 API 调用之前等待他们的回答。
- 如果用户说 "post now"、"publish now" 或 "right away"：**从请求体中完全省略 `scheduledAt`**——不要将其设置为近期某个时间。当 `scheduledAt` 缺失时，API 会立即发布。
- 如果用户说 "schedule"：询问日期和时间，然后将 `scheduledAt` 设置为 ISO 8601 时间戳。
- 如果用户说 "draft"：设置 `saveAsDraft: true` 并省略 `scheduledAt`。

### 时区处理

- 每个创建帖子的请求都**必须**包含 `timezone` 字段。
- **在首次交互时**，询问用户："你在哪个时区？（例如 Europe/Berlin、America/New_York）"。一旦他们回答，就**在本次对话的所有后续帖子中记住它**——不要再次询问。
- 如果用户在本次对话中已经告诉过你他们的时区，则静默复用它。
- 常见时区：`Europe/London`、`Europe/Berlin`、`Europe/Paris`、`America/New_York`、`America/Chicago`、`America/Los_Angeles`、`Asia/Tokyo`、`Australia/Sydney`。

### API 工作流

- 始终先调用 `/social-accounts` 以获取每个平台的有效连接 ID。
- 对于带媒体的帖子，完成完整的 3 步上传流程（获取上传 URL → PUT 文件 → 使用 `mediaUrls` 创建帖子）。
- `scheduledAt` 必须是 ISO 8601 格式且为未来时间。使用 `saveAsDraft: true` 时省略它。
- 每个平台都需要其连接 ID：`twitterConnectionIds`、`instagramConnectionIds`、`blueskyConnectionIds`、`linkedinConnectionIds`、`tiktokConnectionIds`、`threadsConnectionIds`、`pinterestConnectionIds`、`youtubeConnectionIds`。Facebook 使用 `pageIds`。
- TikTok 配置**必须**包含 `privacyLevel`——始终设置它（例如 `PUBLIC_TO_EVERYONE`）。
- Pinterest 配置**必须**包含 `boardId`——目前无法通过此 API 获取看板列表，因此请询问用户使用哪个看板。
- 对于轮播，上传多个文件并将所有公开 URL 包含在 `mediaUrls` 中。
- 交叉发布时，使用 `platformTexts` 为每个平台定制文本。
- 内容类型：`TEXT`（无媒体）、`IMAGE`（单张图片）、`VIDEO`（单个视频）、`CAROUSEL`（多张图片/视频）。
- 检查响应中的 `skippedPlatforms`——它会告诉你是否有平台被跳过以及原因。
