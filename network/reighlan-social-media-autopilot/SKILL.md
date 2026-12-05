---
name: social-media-autopilot
description: |
  通过 OpenClaw 在 X (Twitter)、LinkedIn 和 Instagram 上安排、撰写和发布社交媒体帖子。管理内容日历、通过审批工作流程对帖子进行排队、跟踪参与度分析并保持品牌声音的一致性。在以下情况下使用：(1) 安排或发布社交媒体帖子，(2) 管理内容日历，(3) 为多个平台起草帖子，(4) 审查帖子表现/分析，(5) 设置自动发布工作流程，或 (6) 维护社交媒体存在。
description_en: "Schedule, compose, and publish social media posts on X (Twitter), LinkedIn, and Instagram via OpenClaw. Manage content calendars, queue posts through approval workflows, track engagement analytics, and maintain consistent brand voice. Use when: (1) scheduling or publishing social media posts, (2) managing a content calendar, (3) drafting posts for multiple platforms, (4) reviewing post performance/analytics, (5) setting up automated publishing workflows, or (6) maintaining a social media presence."
description_ar: "جدولة منشورات وسائل التواصل الاجتماعي وكتابتها ونشرها على X (Twitter) وLinkedIn وInstagram عبر OpenClaw. إدارة تقويم المحتوى، ووضع المنشورات في قائمة انتظار عبر سير عمل الموافقة، وتتبع تحليلات التفاعل، والحفاظ على اتساق صوت العلامة التجارية. يُستخدم عندما: (1) جدولة منشورات وسائل التواصل أو نشرها، (2) إدارة تقويم المحتوى، (3) صياغة منشورات لعدة منصات، (4) مراجعة أداء المنشورات/التحليلات، (5) إعداد سير عمل نشر تلقائي، أو (6) الحفاظ على حضور على وسائل التواصل الاجتماعي."
description_ms: "Jadualkan, tulis dan terbitkan siaran media sosial di X (Twitter), LinkedIn dan Instagram melalui OpenClaw. Urus kalendar kandungan, bariskan siaran melalui aliran kelulusan Aliran Kerja, jejak analitik penglibatan dan kekalkan konsistensi suara jenama. Gunakan apabila: (1) menjadualkan atau menerbitkan siaran media sosial, (2) mengurus kalendar kandungan, (3) merangka siaran untuk pelbagai platform, (4) menyemak prestasi/analitik siaran, (5) aliran penerbitan automatik Tetapan, atau (6) mengekalkan kehadiran media sosial."
description_vi: "Lên lịch, soạn và đăng bài mạng xã hội trên X (Twitter), LinkedIn và Instagram bằng OpenClaw. Quản lý lịch nội dung, xếp hàng bài đăng qua quy trình phê duyệt Quy trình, theo dõi phân tích tương tác và giữ giọng điệu thương hiệu nhất quán. Dùng khi: (1) lên lịch hoặc đăng bài mạng xã hội, (2) quản lý lịch nội dung, (3) soạn bài cho nhiều nền tảng, (4) xem hiệu suất/phân tích bài đăng, (5) tự động hóa quy trình đăng bài Cài đặt, hoặc (6) duy trì hiện diện mạng xã hội."

---

# Social Media Autopilot

Multi-platform social media management from your OpenClaw agent. Schedule posts, manage a content calendar, get approval before publishing, and track performance.

## Setup

### Required API Credentials

Configure in your environment or `.env` file:

- **X (Twitter):** Requires `xurl` skill or X API v2 credentials (`X_BEARER_TOKEN`, `X_API_KEY`, `X_API_SECRET`, `X_ACCESS_TOKEN`, `X_ACCESS_SECRET`)
- **LinkedIn:** `LINKEDIN_ACCESS_TOKEN` (OAuth 2.0 — see `references/linkedin-setup.md`)
- **Instagram:** `INSTAGRAM_ACCESS_TOKEN` + `INSTAGRAM_BUSINESS_ID` (Meta Graph API — see `references/instagram-setup.md`)

### Content Directory

All content lives in `~/.openclaw/workspace/social-media/`:

```
social-media/
├── calendar.json        # Scheduled posts
├── drafts/              # Posts awaiting approval
├── published/           # Archive of sent posts
├── templates/           # Reusable post templates
└── analytics/           # Performance data
```

Run `scripts/init-workspace.sh` to create this structure.

## Core Workflows

### 1. Draft & Schedule Posts

To create a post:

1. Run `scripts/draft-post.sh --platform <x|linkedin|instagram|all> --text "Post content" [--media path/to/image] [--schedule "2026-02-25 09:00 PST"]`
2. Post saves to `drafts/` as a JSON file with metadata
3. If `--schedule` is set, it's added to `calendar.json`
4. Without `--schedule`, it queues for immediate review

Draft JSON format:
```json
{
  "id": "uuid",
  "platforms": ["x", "linkedin"],
  "text": "Post content here",
  "media": [],
  "scheduled_at": "2026-02-25T17:00:00Z",
  "status": "draft",
  "created_at": "2026-02-23T22:00:00Z",
  "approved": false,
  "tags": ["product-launch"],
  "thread": false
}
```

### 2. Approval Workflow

Before any post goes live:

1. Agent presents the draft to the user with platform previews
2. User approves, edits, or rejects
3. Only approved posts get published
4. Use `scripts/approve-post.sh <post-id>` or `scripts/reject-post.sh <post-id> --reason "..."`

**Never auto-publish without explicit approval** unless the user has configured `auto_approve: true` in `social-media/config.json`.

### 3. Publishing

Run `scripts/publish-post.sh <post-id>` to publish an approved post.

The script:
- Validates the post is approved
- Adapts content per platform (character limits, hashtag style, media format)
- Posts via each platform's API
- Saves response data (post IDs, URLs) to `published/`
- Updates `calendar.json` status

Platform-specific adaptations:
- **X:** 280 char limit, auto-thread if longer, image upload via media endpoint
- **LinkedIn:** 3000 char limit, supports articles and documents
- **Instagram:** Requires media (image/video), caption limit 2200 chars

### 4. Content Calendar

View and manage scheduled content:

- `scripts/calendar.sh --week` — Show this week's schedule
- `scripts/calendar.sh --month` — Monthly overview
- `scripts/calendar.sh --gaps` — Find gaps in posting schedule
- `scripts/calendar.sh --reschedule <post-id> "new-datetime"` — Move a post

### 5. Analytics

Pull engagement data for published posts:

- `scripts/analytics.sh --last 7d` — Last 7 days performance
- `scripts/analytics.sh --post <post-id>` — Single post performance
- `scripts/analytics.sh --report weekly` — Generate weekly report

Metrics tracked: impressions, engagements, clicks, replies, reposts, likes, followers gained.

### 6. Templates & Brand Voice

Store reusable templates in `templates/`:

```json
{
  "name": "product-announcement",
  "platforms": ["x", "linkedin"],
  "template": "🚀 {product_name} is here!\n\n{description}\n\n{link}\n\n{hashtags}",
  "variables": ["product_name", "description", "link", "hashtags"],
  "voice_notes": "Excited but professional. No ALL CAPS."
}
```

When composing posts, reference `social-media/brand-voice.md` for tone guidelines if it exists.

## Cron Integration

Add to OpenClaw cron for automated workflows:

- **Publish scheduled posts:** Check `calendar.json` every 15 min, publish any due approved posts
- **Daily digest:** Summarize yesterday's analytics each morning
- **Gap alerts:** Notify if no posts scheduled for next 48h

## Error Handling

- API rate limits: Back off and retry with exponential delay
- Failed posts: Move to `drafts/` with `status: "failed"` and error message
- Expired tokens: Alert user to re-authenticate

## References

- `references/linkedin-setup.md` — LinkedIn OAuth setup guide
- `references/instagram-setup.md` — Instagram/Meta Graph API setup guide
- `references/platform-limits.md` — Character limits, media specs, rate limits per platform
