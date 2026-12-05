---
name: publora
description: |
  Publora API — 在 10 个平台上安排和发布社交媒体帖子
  （X/Twitter、LinkedIn、Instagram、Threads、TikTok、YouTube、Facebook、Bluesky、
  乳齿象，电报）。当用户想要发帖时使用这个技巧，
  计划、草稿、批量计划、管理工作区用户、配置 webhooks、
  或通过 Publora 检索 LinkedIn 分析。
description_en: "Publora API — schedule and publish social media posts across 10 platforms (X/Twitter, LinkedIn, Instagram, Threads, TikTok, YouTube, Facebook, Bluesky, Mastodon, Telegram). Use this skill when the user wants to post, schedule, draft, bulk-schedule, manage workspace users, configure webhooks, or retrieve LinkedIn analytics via Publora."
description_ar: "Publora API — جدولة ونشر منشورات وسائل التواصل الاجتماعي على 10 منصات (X/Twitter، LinkedIn، Instagram، Threads، TikTok، YouTube، Facebook، Bluesky، Mastodon، Telegram). استخدم هذه المهارة عندما يريد المستخدم النشر أو الجدولة أو المسودات أو الجدولة المجمعة أو إدارة مستخدمي مساحة العمل أو تكوين webhooks أو استرداد تحليلات LinkedIn عبر Publora."
description_ms: "Publora API — jadual dan terbitkan siaran media sosial pada 10 platform (X/Twitter, LinkedIn, Instagram, Threads, TikTok, YouTube, Facebook, Bluesky, Mastodon, Telegram). Gunakan kemahiran ini apabila pengguna ingin menyiarkan, merancang, mendraf, merancang secara pukal, mengurus pengguna ruang kerja, mengkonfigurasi webhook, atau mendapatkan semula analitik LinkedIn melalui Publora."
description_vi: "Publora API — lên lịch và đăng bài trên mạng xã hội trên 10 nền tảng (X/Twitter, LinkedIn, Instagram, Threads, TikTok, YouTube, Facebook, Bluesky, Mastodon, Telegram). Dùng kỹ năng này khi người dùng muốn đăng bài, lên lịch, soạn nháp, lập kế hoạch hàng loạt, quản lý người dùng không gian làm việc, cấu hình webhook, hoặc truy xuất phân tích LinkedIn qua Publora."

---

# Publora API — Core Skill

Publora is an affordable REST API for scheduling and publishing social media posts
across 10 platforms (Pinterest is listed internally but not yet supported). Base URL: `https://api.publora.com/api/v1`

## Plans & API Access

| Plan | Price | Posts/Month | Platforms |
|------|-------|-------------|-----------|
| Starter | Free | 15 | LinkedIn & Bluesky |
| Pro | $2.99/account | 100/account | All |
| Premium | $5.99/account | 500/account | All |

> ℹ️ Starter gives API access for LinkedIn and Bluesky. Twitter/X requires Pro or Premium (explicitly excluded from Starter). See [publora.com/pricing](https://publora.com/pricing).

## Authentication

All requests require the `x-publora-key` header. Keys start with `sk_` (format: `sk_xxxxxxx.xxxxxx...`).

```bash
curl https://api.publora.com/api/v1/platform-connections \
  -H "x-publora-key: sk_YOUR_KEY"
```

Get your key: [publora.com](https://publora.com) → Settings → API Keys → Generate API Key.
⚠️ Copy immediately — shown only once.

## Step 0: Get Platform IDs

**Always call this first** to get valid platform IDs before posting.

```javascript
const res = await fetch('https://api.publora.com/api/v1/platform-connections', {
  headers: { 'x-publora-key': 'sk_YOUR_KEY' }
});
const { connections } = await res.json();
// connections[i].platformId → e.g. "linkedin-ABC123", "twitter-456"
// Also returns: tokenStatus, tokenExpiresIn, lastSuccessfulPost, lastError
```

Platform IDs look like: `twitter-123`, `linkedin-ABC`, `instagram-456`, `threads-789`, etc.

## Post Immediately

Omit `scheduledTime` to publish right away:

```javascript
await fetch('https://api.publora.com/api/v1/create-post', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json', 'x-publora-key': 'sk_YOUR_KEY' },
  body: JSON.stringify({
    content: 'Your post content here',
    platforms: ['twitter-123', 'linkedin-ABC']
  })
});
```

## Schedule a Post

Include `scheduledTime` in ISO 8601 UTC — must be in the future:

```javascript
await fetch('https://api.publora.com/api/v1/create-post', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json', 'x-publora-key': 'sk_YOUR_KEY' },
  body: JSON.stringify({
    content: 'Scheduled post content',
    platforms: ['twitter-123', 'linkedin-ABC'],
    scheduledTime: '2026-03-16T10:00:00.000Z'
  })
});
// Response: { postGroupId: "pg_abc123", scheduledTime: "..." }
```

## Save as Draft

Omit `scheduledTime` — post is created as draft. Schedule it later:

```javascript
// Create draft
const { postGroupId } = await createPost({ content, platforms });

// Schedule later
await fetch(`https://api.publora.com/api/v1/update-post/${postGroupId}`, {
  method: 'PUT',
  headers: { 'Content-Type': 'application/json', 'x-publora-key': 'sk_YOUR_KEY' },
  body: JSON.stringify({ status: 'scheduled', scheduledTime: '2026-03-16T10:00:00.000Z' })
});
```

## List Posts

Filter, paginate and sort your scheduled/published posts:

```javascript
// GET /api/v1/list-posts
// Query params: status, platform, fromDate, toDate, page, limit, sortBy, sortOrder
const res = await fetch(
  'https://api.publora.com/api/v1/list-posts?status=scheduled&platform=twitter&page=1&limit=20',
  { headers: { 'x-publora-key': 'sk_YOUR_KEY' } }
);
const { posts, pagination } = await res.json();
// pagination: { page, limit, totalItems, totalPages, hasNextPage, hasPrevPage }
```

Valid statuses: `draft`, `scheduled`, `published`, `failed`, `partially_published`

## Get / Delete a Post

```bash
# Get post details
GET /api/v1/get-post/:postGroupId

# Delete post (also removes media from storage)
DELETE /api/v1/delete-post/:postGroupId
```

## Get Post Logs

Debug failed or partially published posts:

```javascript
const res = await fetch(
  `https://api.publora.com/api/v1/post-logs/${postGroupId}`,
  { headers: { 'x-publora-key': 'sk_YOUR_KEY' } }
);
const { logs } = await res.json();
```

## Test a Connection

Verify a platform connection is healthy before posting:

```javascript
const res = await fetch(
  'https://api.publora.com/api/v1/test-connection/linkedin-ABC123',
  { method: 'POST', headers: { 'x-publora-key': 'sk_YOUR_KEY' } }
);
// Returns: { status: "ok"|"error", message, permissions, tokenExpiresIn }
```

## Bulk Schedule (a Week of Content)

```python
from datetime import datetime, timedelta, timezone
import requests

HEADERS = { 'Content-Type': 'application/json', 'x-publora-key': 'sk_YOUR_KEY' }
base_date = datetime(2026, 3, 16, 10, 0, 0, tzinfo=timezone.utc)

posts = ['Monday post', 'Tuesday post', 'Wednesday post', 'Thursday post', 'Friday post']

for i, content in enumerate(posts):
    scheduled_time = base_date + timedelta(days=i)
    requests.post('https://api.publora.com/api/v1/create-post', headers=HEADERS, json={
        'content': content,
        'platforms': ['twitter-123', 'linkedin-ABC'],
        'scheduledTime': scheduled_time.isoformat()
    })
```

## Media Uploads

All media (images and videos) use a 3-step pre-signed upload workflow:

**Step 1:** `POST /api/v1/create-post` → get `postGroupId`  
**Step 2:** `POST /api/v1/get-upload-url` → get `uploadUrl`  
**Step 3:** `PUT {uploadUrl}` with file bytes (no auth needed for S3)

```python
import requests

HEADERS = { 'Content-Type': 'application/json', 'x-publora-key': 'sk_YOUR_KEY' }

# Step 1: Create post
post = requests.post('https://api.publora.com/api/v1/create-post', headers=HEADERS, json={
    'content': 'Check this out!',
    'platforms': ['instagram-456'],
    'scheduledTime': '2026-03-15T14:30:00.000Z'
}).json()
post_group_id = post['postGroupId']

# Step 2: Get pre-signed upload URL
upload = requests.post('https://api.publora.com/api/v1/get-upload-url', headers=HEADERS, json={
    'fileName': 'photo.jpg',
    'contentType': 'image/jpeg',
    'type': 'image',  # or 'video'
    'postGroupId': post_group_id
}).json()

# Step 3: Upload directly to S3 (no auth header needed)
with open('./photo.jpg', 'rb') as f:
    requests.put(upload['uploadUrl'], headers={'Content-Type': 'image/jpeg'}, data=f)
```

For carousels: call `get-upload-url` N times with the **same `postGroupId`**.

## Cross-Platform Threading

X/Twitter and Threads support threading. Three methods:

- **Auto-split**: Content over the char limit is split automatically at paragraph/sentence/word breaks. Publora adds `(1/N)` markers (e.g. `(1/3)`).
- **Manual `---`**: Use `---` on its own line to define exact split points.
- **Explicit `[n/m]`**: Use `[1/3]`, `[2/3]` markers — Publora preserves them as-is.

```javascript
// Manual split example
body: JSON.stringify({
  content: 'First tweet.\n\n---\n\nSecond tweet.\n\n---\n\nThird tweet.',
  platforms: ['twitter-123']
})
```

> ⚠️ **Threads Restriction:** Multi-threaded nested posts are **temporarily unavailable on Threads** (connected replies). Single posts, images, and carousels work normally. Contact support@publora.com for updates.

## LinkedIn Analytics

```javascript
// Post statistics — queryTypes is an ARRAY (not a string; 'ALL' is invalid here)
// Use queryType (singular string) for one metric, queryTypes (array) for multiple
await fetch('https://api.publora.com/api/v1/linkedin-post-statistics', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json', 'x-publora-key': 'sk_YOUR_KEY' },
  body: JSON.stringify({
    postedId: 'urn:li:share:7123456789',
    platformId: 'linkedin-ABC123',
    queryTypes: ['IMPRESSION', 'MEMBERS_REACHED', 'RESHARE', 'REACTION', 'COMMENT']
    // OR: queryType: 'IMPRESSION'  ← singular, returns { count: 123 }
    // Multi-metric response: { metrics: { IMPRESSION: 4521, MEMBERS_REACHED: 3200, ... } }
  })
});

// Profile summary (followers + aggregated stats)
await fetch('https://api.publora.com/api/v1/linkedin-profile-summary', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json', 'x-publora-key': 'sk_YOUR_KEY' },
  body: JSON.stringify({ platformId: 'linkedin-ABC123' })
});
```

Available analytics endpoints:

| Endpoint | Description |
|----------|-------------|
| `POST /linkedin-post-statistics` | Impressions, reactions, reshares for a post |
| `POST /linkedin-account-statistics` | Aggregated account metrics |
| `POST /linkedin-followers` | Follower count and growth |
| `POST /linkedin-profile-summary` | Combined profile overview |
| `POST /linkedin-create-reaction` | React to a post |
| `DELETE /linkedin-delete-reaction` | Remove a reaction |

## Webhooks

Get real-time notifications when posts are published, fail, or tokens are expiring.

```javascript
// Create a webhook
await fetch('https://api.publora.com/api/v1/webhooks', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json', 'x-publora-key': 'sk_YOUR_KEY' },
  body: JSON.stringify({
    name: 'My webhook',
    url: 'https://myapp.com/webhooks/publora',
    events: ['post.published', 'post.failed', 'token.expiring']
  })
});
// Returns: { webhook: { _id, name, url, events, secret, isActive } }
// Save the `secret` — it's only shown once. Use it to verify webhook signatures.
```

Valid events: `post.scheduled`, `post.published`, `post.failed`, `token.expiring`

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/webhooks` | GET | List all webhooks |
| `/webhooks` | POST | Create webhook |
| `/webhooks/:id` | PATCH | Update webhook |
| `/webhooks/:id` | DELETE | Delete webhook |
| `/webhooks/:id/regenerate-secret` | POST | Rotate webhook secret |

Max 10 webhooks per account.

## Workspace / B2B API

Manage multiple users under your workspace account. Contact serge@publora.com to enable Workspace API access.

```javascript
// Create a managed user (returns HTTP 201)
const { user } = await fetch('https://api.publora.com/api/v1/workspace/users', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json', 'x-publora-key': 'sk_CORP_KEY' },
  body: JSON.stringify({ username: 'client@example.com', displayName: 'Acme Corp' })
}).then(r => r.json());
// user._id is the MongoDB ObjectId (24-char hex), e.g. "6626a1f5e4b0c91a2d3f4567"

// Generate connection URL for user to connect their social accounts
const { connectionUrl } = await fetch(
  `https://api.publora.com/api/v1/workspace/users/${user._id}/connection-url`,
  { method: 'POST', headers: { 'x-publora-key': 'sk_CORP_KEY' } }
).then(r => r.json());

// Post on behalf of managed user
await fetch('https://api.publora.com/api/v1/create-post', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    'x-publora-key': 'sk_CORP_KEY',
    'x-publora-user-id': user._id  // ← key header for acting on behalf of a user
  },
  body: JSON.stringify({ content: 'Post for Acme Corp!', platforms: ['linkedin-XYZ'] })
});
```

Workspace endpoints:

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/workspace/users` | GET | List managed users |
| `/workspace/users` | POST | Create managed user |
| `/workspace/users/:userId` | DELETE | Detach managed user (preserves user record, removes workspace association) |
| `/workspace/users/:userId/api-key` | POST | Generate per-user API key |
| `/workspace/users/:userId/connection-url` | POST | Generate OAuth connection link |

Each managed user has a `dailyPostsLeft` field (default: 100) — note this is informational only and **not enforced as an actual posting limit**. Real limits are workspace-level: `monthlyPosts`, `scheduledPosts`, `scheduleHorizonDays` — enforced at scheduling time. Never expose your workspace key client-side — use per-user API keys for client-facing scenarios.

## Platform Limits Quick Reference (API)

> ⚠️ API limits are often stricter than native app limits. Always design against these.

| Platform | Char Limit | Max Images | Video Max | Text Only? |
|----------|-----------|-----------|-----------|------------|
| Twitter/X | 280 (25K Premium) | 4 × 5MB | 2 min / 512MB | ✅ |
| LinkedIn | 3,000 | 10 × 5MB | 30 min / 500MB | ✅ |
| Instagram | 2,200 | **10 × 8MB (JPEG only)** | **3 min (180s)** Reels / 60s Stories / 300MB | ❌ |
| Threads | 500 | 20 × 8MB | 5 min / 500MB | ✅ |
| TikTok | 2,200 | Video only | 10 min / 4GB | ❌ |
| YouTube | 5,000 desc | Video only | 12h / 256GB | ❌ |
| Facebook | 63,206 | 10 × 10MB | 45 min / 2GB | ✅ |
| Bluesky | 300 | 4 × 1MB | 3 min / 100MB | ✅ |
| Mastodon | 500 | 4 × 16MB | ~99MB | ✅ |
| Telegram | 4,096 (1,024 captions) | 10 × 10MB | 50MB (Bot API) | ✅ |

For full limits detail, see the `docs/guides/platform-limits.md` in the [Publora API Docs](https://github.com/publora/publora-api-docs).

## Platform-Specific Skills

For platform-specific settings, limits, and examples:

- `publora-linkedin` — LinkedIn posts + analytics + reactions
- `publora-twitter` — X/Twitter posts & threads
- `publora-instagram` — Instagram images/reels/carousels
- `publora-threads` — Threads posts
- `publora-tiktok` — TikTok videos
- `publora-youtube` — YouTube videos
- `publora-facebook` — Facebook page posts
- `publora-bluesky` — Bluesky posts
- `publora-mastodon` — Mastodon posts
- `publora-telegram` — Telegram channels

## Post Statuses

- `draft` — Not scheduled yet
- `scheduled` — Waiting to publish
- `published` — Successfully posted
- `failed` — Publishing failed (check `/post-logs`)
- `partially_published` — Some platforms failed

## Errors

| Code | Meaning |
|------|---------|
| 400 | Invalid request (check `scheduledTime` format, required fields) |
| 401 | Invalid or missing API key |
| 403 | Plan limit reached or Workspace API not enabled |
| 404 | Post/resource not found |
| 429 | Platform rate limit exceeded |

---

## 中文说明

# Publora API — 核心技能

Publora 是一个价格亲民的 REST API，用于跨 10 个平台排期和发布社交媒体帖子（Pinterest 在内部列出但尚未支持）。Base URL：`https://api.publora.com/api/v1`

## 套餐与 API 访问

| 套餐 | 价格 | 帖子数/月 | 平台 |
|------|-------|-------------|-----------|
| Starter | Free | 15 | LinkedIn & Bluesky |
| Pro | $2.99/account | 100/account | All |
| Premium | $5.99/account | 500/account | All |

> ℹ️ Starter 套餐提供 LinkedIn 和 Bluesky 的 API 访问。Twitter/X 需要 Pro 或 Premium（明确排除在 Starter 之外）。参见 [publora.com/pricing](https://publora.com/pricing)。

## 身份认证

所有请求都需要 `x-publora-key` 请求头。密钥以 `sk_` 开头（格式：`sk_xxxxxxx.xxxxxx...`）。

```bash
curl https://api.publora.com/api/v1/platform-connections \
  -H "x-publora-key: sk_YOUR_KEY"
```

获取你的密钥：[publora.com](https://publora.com) → Settings → API Keys → Generate API Key。
⚠️ 立即复制 — 只显示一次。

## 第 0 步：获取平台 ID

**始终先调用此接口**，在发帖前获取有效的平台 ID。

```javascript
const res = await fetch('https://api.publora.com/api/v1/platform-connections', {
  headers: { 'x-publora-key': 'sk_YOUR_KEY' }
});
const { connections } = await res.json();
// connections[i].platformId → e.g. "linkedin-ABC123", "twitter-456"
// Also returns: tokenStatus, tokenExpiresIn, lastSuccessfulPost, lastError
```

平台 ID 形如：`twitter-123`、`linkedin-ABC`、`instagram-456`、`threads-789` 等。

## 立即发帖

省略 `scheduledTime` 即可立即发布：

```javascript
await fetch('https://api.publora.com/api/v1/create-post', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json', 'x-publora-key': 'sk_YOUR_KEY' },
  body: JSON.stringify({
    content: 'Your post content here',
    platforms: ['twitter-123', 'linkedin-ABC']
  })
});
```

## 排期发帖

包含 ISO 8601 UTC 格式的 `scheduledTime` — 必须是将来时间：

```javascript
await fetch('https://api.publora.com/api/v1/create-post', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json', 'x-publora-key': 'sk_YOUR_KEY' },
  body: JSON.stringify({
    content: 'Scheduled post content',
    platforms: ['twitter-123', 'linkedin-ABC'],
    scheduledTime: '2026-03-16T10:00:00.000Z'
  })
});
// Response: { postGroupId: "pg_abc123", scheduledTime: "..." }
```

## 保存为草稿

省略 `scheduledTime` — 帖子将创建为草稿。稍后再排期：

```javascript
// Create draft
const { postGroupId } = await createPost({ content, platforms });

// Schedule later
await fetch(`https://api.publora.com/api/v1/update-post/${postGroupId}`, {
  method: 'PUT',
  headers: { 'Content-Type': 'application/json', 'x-publora-key': 'sk_YOUR_KEY' },
  body: JSON.stringify({ status: 'scheduled', scheduledTime: '2026-03-16T10:00:00.000Z' })
});
```

## 列出帖子

筛选、分页并排序你已排期/已发布的帖子：

```javascript
// GET /api/v1/list-posts
// Query params: status, platform, fromDate, toDate, page, limit, sortBy, sortOrder
const res = await fetch(
  'https://api.publora.com/api/v1/list-posts?status=scheduled&platform=twitter&page=1&limit=20',
  { headers: { 'x-publora-key': 'sk_YOUR_KEY' } }
);
const { posts, pagination } = await res.json();
// pagination: { page, limit, totalItems, totalPages, hasNextPage, hasPrevPage }
```

有效状态：`draft`、`scheduled`、`published`、`failed`、`partially_published`

## 获取 / 删除帖子

```bash
# Get post details
GET /api/v1/get-post/:postGroupId

# Delete post (also removes media from storage)
DELETE /api/v1/delete-post/:postGroupId
```

## 获取帖子日志

调试发布失败或部分发布的帖子：

```javascript
const res = await fetch(
  `https://api.publora.com/api/v1/post-logs/${postGroupId}`,
  { headers: { 'x-publora-key': 'sk_YOUR_KEY' } }
);
const { logs } = await res.json();
```

## 测试连接

在发帖前验证某个平台连接是否正常：

```javascript
const res = await fetch(
  'https://api.publora.com/api/v1/test-connection/linkedin-ABC123',
  { method: 'POST', headers: { 'x-publora-key': 'sk_YOUR_KEY' } }
);
// Returns: { status: "ok"|"error", message, permissions, tokenExpiresIn }
```

## 批量排期（一周内容）

```python
from datetime import datetime, timedelta, timezone
import requests

HEADERS = { 'Content-Type': 'application/json', 'x-publora-key': 'sk_YOUR_KEY' }
base_date = datetime(2026, 3, 16, 10, 0, 0, tzinfo=timezone.utc)

posts = ['Monday post', 'Tuesday post', 'Wednesday post', 'Thursday post', 'Friday post']

for i, content in enumerate(posts):
    scheduled_time = base_date + timedelta(days=i)
    requests.post('https://api.publora.com/api/v1/create-post', headers=HEADERS, json={
        'content': content,
        'platforms': ['twitter-123', 'linkedin-ABC'],
        'scheduledTime': scheduled_time.isoformat()
    })
```

## 媒体上传

所有媒体（图片和视频）都使用 3 步预签名上传流程：

**第 1 步：** `POST /api/v1/create-post` → 获取 `postGroupId`  
**第 2 步：** `POST /api/v1/get-upload-url` → 获取 `uploadUrl`  
**第 3 步：** `PUT {uploadUrl}` 带文件字节（S3 无需鉴权）

```python
import requests

HEADERS = { 'Content-Type': 'application/json', 'x-publora-key': 'sk_YOUR_KEY' }

# Step 1: Create post
post = requests.post('https://api.publora.com/api/v1/create-post', headers=HEADERS, json={
    'content': 'Check this out!',
    'platforms': ['instagram-456'],
    'scheduledTime': '2026-03-15T14:30:00.000Z'
}).json()
post_group_id = post['postGroupId']

# Step 2: Get pre-signed upload URL
upload = requests.post('https://api.publora.com/api/v1/get-upload-url', headers=HEADERS, json={
    'fileName': 'photo.jpg',
    'contentType': 'image/jpeg',
    'type': 'image',  # or 'video'
    'postGroupId': post_group_id
}).json()

# Step 3: Upload directly to S3 (no auth header needed)
with open('./photo.jpg', 'rb') as f:
    requests.put(upload['uploadUrl'], headers={'Content-Type': 'image/jpeg'}, data=f)
```

对于轮播图（carousel）：用**相同的 `postGroupId`** 调用 `get-upload-url` N 次。

## 跨平台串帖（Threading）

X/Twitter 和 Threads 支持串帖。三种方式：

- **自动拆分**：超过字符限制的内容会在段落/句子/单词边界处自动拆分。Publora 会添加 `(1/N)` 标记（例如 `(1/3)`）。
- **手动 `---`**：在单独一行使用 `---` 来定义精确的拆分点。
- **显式 `[n/m]`**：使用 `[1/3]`、`[2/3]` 标记 — Publora 会原样保留它们。

```javascript
// Manual split example
body: JSON.stringify({
  content: 'First tweet.\n\n---\n\nSecond tweet.\n\n---\n\nThird tweet.',
  platforms: ['twitter-123']
})
```

> ⚠️ **Threads 限制：** 多层嵌套串帖（连贯回复）在 **Threads 上暂时不可用**。单条帖子、图片和轮播图正常工作。如需了解更新，请联系 support@publora.com。

## LinkedIn 分析

```javascript
// Post statistics — queryTypes is an ARRAY (not a string; 'ALL' is invalid here)
// Use queryType (singular string) for one metric, queryTypes (array) for multiple
await fetch('https://api.publora.com/api/v1/linkedin-post-statistics', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json', 'x-publora-key': 'sk_YOUR_KEY' },
  body: JSON.stringify({
    postedId: 'urn:li:share:7123456789',
    platformId: 'linkedin-ABC123',
    queryTypes: ['IMPRESSION', 'MEMBERS_REACHED', 'RESHARE', 'REACTION', 'COMMENT']
    // OR: queryType: 'IMPRESSION'  ← singular, returns { count: 123 }
    // Multi-metric response: { metrics: { IMPRESSION: 4521, MEMBERS_REACHED: 3200, ... } }
  })
});

// Profile summary (followers + aggregated stats)
await fetch('https://api.publora.com/api/v1/linkedin-profile-summary', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json', 'x-publora-key': 'sk_YOUR_KEY' },
  body: JSON.stringify({ platformId: 'linkedin-ABC123' })
});
```

可用的分析端点：

| 端点 | 描述 |
|----------|-------------|
| `POST /linkedin-post-statistics` | Impressions, reactions, reshares for a post |
| `POST /linkedin-account-statistics` | Aggregated account metrics |
| `POST /linkedin-followers` | Follower count and growth |
| `POST /linkedin-profile-summary` | Combined profile overview |
| `POST /linkedin-create-reaction` | React to a post |
| `DELETE /linkedin-delete-reaction` | Remove a reaction |

## Webhooks

当帖子发布、失败或令牌即将过期时获取实时通知。

```javascript
// Create a webhook
await fetch('https://api.publora.com/api/v1/webhooks', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json', 'x-publora-key': 'sk_YOUR_KEY' },
  body: JSON.stringify({
    name: 'My webhook',
    url: 'https://myapp.com/webhooks/publora',
    events: ['post.published', 'post.failed', 'token.expiring']
  })
});
// Returns: { webhook: { _id, name, url, events, secret, isActive } }
// Save the `secret` — it's only shown once. Use it to verify webhook signatures.
```

有效事件：`post.scheduled`、`post.published`、`post.failed`、`token.expiring`

| 端点 | 方法 | 描述 |
|----------|--------|-------------|
| `/webhooks` | GET | List all webhooks |
| `/webhooks` | POST | Create webhook |
| `/webhooks/:id` | PATCH | Update webhook |
| `/webhooks/:id` | DELETE | Delete webhook |
| `/webhooks/:id/regenerate-secret` | POST | Rotate webhook secret |

每个账号最多 10 个 webhook。

## 工作区 / B2B API

在你的工作区账号下管理多个用户。联系 serge@publora.com 以启用工作区 API 访问。

```javascript
// Create a managed user (returns HTTP 201)
const { user } = await fetch('https://api.publora.com/api/v1/workspace/users', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json', 'x-publora-key': 'sk_CORP_KEY' },
  body: JSON.stringify({ username: 'client@example.com', displayName: 'Acme Corp' })
}).then(r => r.json());
// user._id is the MongoDB ObjectId (24-char hex), e.g. "6626a1f5e4b0c91a2d3f4567"

// Generate connection URL for user to connect their social accounts
const { connectionUrl } = await fetch(
  `https://api.publora.com/api/v1/workspace/users/${user._id}/connection-url`,
  { method: 'POST', headers: { 'x-publora-key': 'sk_CORP_KEY' } }
).then(r => r.json());

// Post on behalf of managed user
await fetch('https://api.publora.com/api/v1/create-post', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    'x-publora-key': 'sk_CORP_KEY',
    'x-publora-user-id': user._id  // ← key header for acting on behalf of a user
  },
  body: JSON.stringify({ content: 'Post for Acme Corp!', platforms: ['linkedin-XYZ'] })
});
```

工作区端点：

| 端点 | 方法 | 描述 |
|----------|--------|-------------|
| `/workspace/users` | GET | List managed users |
| `/workspace/users` | POST | Create managed user |
| `/workspace/users/:userId` | DELETE | Detach managed user (preserves user record, removes workspace association) |
| `/workspace/users/:userId/api-key` | POST | Generate per-user API key |
| `/workspace/users/:userId/connection-url` | POST | Generate OAuth connection link |

每个受管用户都有一个 `dailyPostsLeft` 字段（默认：100）— 注意这仅供参考，**并不作为实际发帖限制强制执行**。真正的限制在工作区级别：`monthlyPosts`、`scheduledPosts`、`scheduleHorizonDays` — 在排期时强制执行。绝不要在客户端暴露你的工作区密钥 — 面向客户的场景请使用按用户的 API 密钥。

## 平台限制速查（API）

> ⚠️ API 限制通常比原生应用限制更严格。始终按这些限制来设计。

| 平台 | 字符限制 | 最大图片数 | 视频上限 | 仅文本？ |
|----------|-----------|-----------|-----------|------------|
| Twitter/X | 280 (25K Premium) | 4 × 5MB | 2 min / 512MB | ✅ |
| LinkedIn | 3,000 | 10 × 5MB | 30 min / 500MB | ✅ |
| Instagram | 2,200 | **10 × 8MB (JPEG only)** | **3 min (180s)** Reels / 60s Stories / 300MB | ❌ |
| Threads | 500 | 20 × 8MB | 5 min / 500MB | ✅ |
| TikTok | 2,200 | Video only | 10 min / 4GB | ❌ |
| YouTube | 5,000 desc | Video only | 12h / 256GB | ❌ |
| Facebook | 63,206 | 10 × 10MB | 45 min / 2GB | ✅ |
| Bluesky | 300 | 4 × 1MB | 3 min / 100MB | ✅ |
| Mastodon | 500 | 4 × 16MB | ~99MB | ✅ |
| Telegram | 4,096 (1,024 captions) | 10 × 10MB | 50MB (Bot API) | ✅ |

完整的限制详情，参见 [Publora API Docs](https://github.com/publora/publora-api-docs) 中的 `docs/guides/platform-limits.md`。

## 平台专属技能

针对平台专属的设置、限制和示例：

- `publora-linkedin` — LinkedIn 帖子 + 分析 + 互动反应
- `publora-twitter` — X/Twitter 帖子和串帖
- `publora-instagram` — Instagram 图片/Reels/轮播图
- `publora-threads` — Threads 帖子
- `publora-tiktok` — TikTok 视频
- `publora-youtube` — YouTube 视频
- `publora-facebook` — Facebook 主页帖子
- `publora-bluesky` — Bluesky 帖子
- `publora-mastodon` — Mastodon 帖子
- `publora-telegram` — Telegram 频道

## 帖子状态

- `draft` — 尚未排期
- `scheduled` — 等待发布
- `published` — 已成功发布
- `failed` — 发布失败（查看 `/post-logs`）
- `partially_published` — 部分平台失败

## 错误

| 码 | 含义 |
|------|---------|
| 400 | Invalid request (check `scheduledTime` format, required fields) |
| 401 | Invalid or missing API key |
| 403 | Plan limit reached or Workspace API not enabled |
| 404 | Post/resource not found |
| 429 | Platform rate limit exceeded |
