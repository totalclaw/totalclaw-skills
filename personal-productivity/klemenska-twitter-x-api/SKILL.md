---
name: twitter
description: |
  通过 API 进行 X/Twitter 消息管理。阅读推文、发布推文、回复、发送私信、搜索和查看分析。当用户想要与 X/Twitter 交互时使用：(1) 发布或安排推文，(2) 阅读时间线/提及/DM，(3) 回复推文，(4) 搜索推文/用户/主题标签，(5) 检查参与度分析。需要 Twitter API 凭证（API 密钥、API 秘密、访问令牌、访问秘密）或承载令牌。
description_en: "X/Twitter message management via API. Read tweets, post tweets, reply, send DMs, search and view analytics. Use when users want to interact with X/Twitter: (1) post or schedule tweets, (2) read timeline/mentions/DMs, (3) reply to tweets, (4) search tweets/users/hashtags, (5) check engagement analytics. Requires Twitter API credentials (API key, API secret, access token, access secret) or a bearer token."
description_ar: "إدارة رسائل X/Twitter عبر API. قراءة التغريدات، نشر التغريدات، الردود، إرسال الرسائل المباشرة، البحث وعرض التحليلات. استخدمها عندما يريد المستخدم التفاعل مع X/Twitter: (1) نشر أو جدولة تغريدات، (2) قراءة الخط الزمني/الإشارات/الرسائل المباشرة، (3) الرد على التغريدات، (4) البحث عن تغريدات/مستخدمين/وسوم، (5) فحص تحليلات التفاعل. تتطلب بيانات اعتماد Twitter API (مفتاح API، سر API، رمز الوصول، سر الوصول) أو رمز حامل."
description_ms: "Pengurusan mesej X/Twitter melalui API. Baca tweet, siarkan tweet, balas, hantar DM, cari dan lihat analitik. Gunakan apabila pengguna ingin berinteraksi dengan X/Twitter: (1) siarkan atau jadualkan tweet, (2) baca garis masa/sebutan/DM, (3) balas tweet, (4) cari tweet/pengguna/hashtag, (5) semak analitik penglibatan. Memerlukan kelayakan API Twitter (kunci API, rahsia API, token akses, rahsia akses) atau token pembawa."
description_vi: "Quản lý tin nhắn X/Twitter qua API. Đọc tweet, đăng tweet, trả lời, gửi tin nhắn trực tiếp, tìm kiếm và xem phân tích. Dùng khi người dùng muốn tương tác với X/Twitter: (1) đăng hoặc lên lịch tweet, (2) đọc dòng thời gian/nhắc đến/DM, (3) trả lời tweet, (4) tìm kiếm tweet/người dùng/hashtag, (5) kiểm tra phân tích tương tác. Cần thông tin xác thực Twitter API (khóa API, bí mật API, mã truy cập, bí mật truy cập) hoặc bearer token."

---

# Twitter/X API Skill

Interact with X (Twitter) via API v2 for reading, posting, replying, DMs, search, and analytics.

## Setup

### Credentials

Store credentials in environment variables or `~/.config/twitter/credentials.json`:

```bash
export TWITTER_API_KEY="your-api-key"
export TWITTER_API_SECRET="your-api-secret"
export TWITTER_ACCESS_TOKEN="your-access-token"
export TWITTER_ACCESS_SECRET="your-access-secret"
export TWITTER_BEARER_TOKEN="your-bearer-token"  # For read-only operations
```

Or create credentials file:

```bash
mkdir -p ~/.config/twitter
cat > ~/.config/twitter/credentials.json << 'EOF'
{
  "api_key": "your-api-key",
  "api_secret": "your-api-secret",
  "access_token": "your-access-token",
  "access_secret": "your-access-secret",
  "bearer_token": "your-bearer-token"
}
EOF
chmod 600 ~/.config/twitter/credentials.json
```

### Install Dependencies

```bash
pip install tweepy
```

## Quick Reference

| Task | Command |
|------|---------|
| Post tweet | `{baseDir}/scripts/tweet.py post "text"` |
| Post with image | `{baseDir}/scripts/tweet.py post "text" --media image.png` |
| Reply | `{baseDir}/scripts/tweet.py reply TWEET_ID "text"` |
| Thread | `{baseDir}/scripts/tweet.py thread "tweet1" "tweet2" ...` |
| Get timeline | `{baseDir}/scripts/tweet.py timeline [--count 20]` |
| Get mentions | `{baseDir}/scripts/tweet.py mentions [--count 20]` |
| Get DMs | `{baseDir}/scripts/tweet.py dms [--count 20]` |
| Send DM | `{baseDir}/scripts/tweet.py dm USERNAME "message"` |
| Search | `{baseDir}/scripts/tweet.py search "query" [--count 20]` |
| User info | `{baseDir}/scripts/tweet.py user USERNAME` |
| Tweet info | `{baseDir}/scripts/tweet.py show TWEET_ID` |
| Analytics | `{baseDir}/scripts/tweet.py analytics TWEET_ID` |

## Scripts

### tweet.py

Main script for all Twitter operations. Run with `--help` for details:

```bash
{baseDir}/scripts/tweet.py --help
{baseDir}/scripts/tweet.py post --help
```

### Common Workflows

**Post a simple tweet:**

```bash
{baseDir}/scripts/tweet.py post "Hello, world!"
```

**Post with image:**

```bash
{baseDir}/scripts/tweet.py post "Check this out!" --media photo.png
{baseDir}/scripts/tweet.py post "Multiple images" --media img1.png --media img2.png
```

**Reply to a tweet:**

```bash
{baseDir}/scripts/tweet.py reply 1234567890 "Great point!"
```

**Post a thread:**

```bash
{baseDir}/scripts/tweet.py thread \
  "First tweet in thread" \
  "Second tweet" \
  "Third tweet"
```

**Read your mentions:**

```bash
{baseDir}/scripts/tweet.py mentions --count 50
```

**Search for tweets:**

```bash
{baseDir}/scripts/tweet.py search "openclaw agent" --count 20
{baseDir}/scripts/tweet.py search "#AI lang:en" --count 20
```

**Get user info:**

```bash
{baseDir}/scripts/tweet.py user elonmusk
```

**Send a DM:**

```bash
{baseDir}/scripts/tweet.py dm username "Hello from OpenClaw!"
```

**View tweet analytics:**

```bash
{baseDir}/scripts/tweet.py analytics 1234567890
```

## API Tiers & Limits

| Tier | Cost | Read | Write | Search |
|------|------|------|-------|--------|
| Free | $0 | Limited | - | - |
| Basic | $100/mo | 10k/mo | 1.5k/mo | 50/mo |
| Pro | $5000/mo | 1M/mo | 300k/mo | 500/mo |

**Free tier** can only post tweets (no read access to timeline/mentions).
**Basic tier** required for reading mentions, timeline, and search.
**Write-only operations** work on free tier.

See `{baseDir}/references/api-limits.md` for detailed rate limits.

## Error Handling

Common errors:

| Error | Cause | Solution |
|-------|-------|----------|
| 403 Forbidden | Insufficient tier | Upgrade API tier or check endpoint access |
| 429 Too Many Requests | Rate limit hit | Wait and retry; check rate limit headers |
| 401 Unauthorized | Invalid credentials | Verify API keys and tokens |
| 404 Not Found | Tweet/user deleted | Handle gracefully, inform user |
| 422 Unprocessable | Duplicate tweet | Wait before posting same content |

## Notes

- **Rate limits**: X API has strict rate limits. Scripts include retry logic.
- **Media uploads**: Images must be <5MB (PNG/JPG) or <15MB (GIF). Videos <512MB.
- **Character limit**: 280 characters per tweet. Threads for longer content.
- **DMs**: Require OAuth 1.0a user context (not Bearer token).
- **Search operators**: `{baseDir}/references/search-operators.md` for advanced queries.

## Related Files

- `{baseDir}/scripts/tweet.py` - Main CLI for all operations
- `{baseDir}/references/api-limits.md` - Detailed rate limits by endpoint
- `{baseDir}/references/search-operators.md` - Twitter search syntax