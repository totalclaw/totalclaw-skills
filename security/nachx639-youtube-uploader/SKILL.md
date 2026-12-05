---
name: youtube
description: 将视频和自定义缩略图上传到 YouTube。当用户想要将视频发布、上传或发布到 YouTube、设置缩略图或管理 YouTube 频道身份验证时使用。
description_en: "Upload videos and custom thumbnails to YouTube. Used when the user wants to post, upload or post a video to YouTube, Settings thumbnail or manage YouTube channel authentication."
description_ar: "قم بتحميل مقاطع الفيديو والصور المصغرة المخصصة على YouTube. يُستخدم عندما يريد المستخدم نشر مقطع فيديو أو تحميله أو نشره على YouTube، أو صورة مصغرة الإعدادات أو إدارة مصادقة قناة YouTube."
description_ms: "Muat naik video dan imej kecil tersuai ke YouTube. Digunakan apabila pengguna ingin menerbitkan, memuat naik atau menyiarkan video ke YouTube, Tetapan imej kecil atau mengurus pengesahan identiti saluran YouTube."
description_vi: "Tải video và ảnh thu nhỏ tùy chỉnh lên YouTube. Dùng khi người dùng muốn đăng, tải lên hoặc xuất bản video lên YouTube, đặt ảnh thu nhỏ Cài đặt hoặc quản lý xác thực kênh YouTube."
homepage: https://developers.google.com/youtube/v3
metadata:
  {
    "openclaw":
      {
        "emoji": "📺",
        "requires": { "bins": ["python3"] },
      },
  }
---

# YouTube Uploader

Upload videos with full metadata and custom thumbnails to YouTube via OAuth2.

## Setup (one-time)

The user needs a Google Cloud project with the YouTube Data API v3 enabled and an OAuth2 client ID (type "Desktop app"). Download the `client_secret.json` file.

### Authenticate

```bash
python3 {baseDir}/scripts/youtube-upload.py auth --client-secret /path/to/client_secret.json
```

This opens a browser for Google OAuth consent, then saves credentials to `~/.openclaw/youtube/channels.json`. Multiple channels can be authenticated by repeating the command with different Google accounts.

### List authenticated channels

```bash
python3 {baseDir}/scripts/youtube-upload.py channels
```

## Upload a video

```bash
python3 {baseDir}/scripts/youtube-upload.py upload \
  --file /path/to/video.mp4 \
  --title "Video Title" \
  --description "Video description" \
  --tags "tag1,tag2,tag3" \
  --category 22 \
  --privacy private \
  --channel-id UCxxxxxxxx
```

**Required**: `--file`, `--title`
**Optional**: `--description`, `--tags` (comma-separated), `--category` (default 22 = People & Blogs), `--privacy` (private/unlisted/public, default private), `--publish-at` (ISO 8601 for scheduled publish, requires privacy=private), `--made-for-kids`, `--channel-id` (uses first channel if omitted)

Returns JSON with `videoId` and `url`.

## Upload a custom thumbnail

```bash
python3 {baseDir}/scripts/youtube-upload.py thumbnail \
  --video-id VIDEO_ID \
  --file /path/to/thumbnail.jpg \
  --channel-id UCxxxxxxxx
```

Supports JPEG, PNG, BMP, GIF. Max 2MB per YouTube API. The channel must be verified for custom thumbnails.

## Refresh token manually

```bash
python3 {baseDir}/scripts/youtube-upload.py refresh --channel-id UCxxxxxxxx
```

## Workflow tips

- Always upload as `--privacy private` first, verify, then update privacy if needed.
- Upload thumbnail immediately after video upload using the returned `videoId`.
- If auth expires, re-run the `auth` subcommand.
- When the user doesn't specify a category, default to 22. See `references/categories.md` for the full list.

## References

- See `references/categories.md` for YouTube video category IDs.
