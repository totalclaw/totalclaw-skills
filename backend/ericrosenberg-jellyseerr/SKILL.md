---
name: jellyseerr
description: 通过 Jellyserr 请求电影和电视节目。当用户想要将媒体添加到其 Plex/Jellyfin 服务器、搜索内容可用性或管理媒体请求时使用。
description_en: "Request movies and TV shows with Jellyserr. Used when users want to add media to their Plex/Jellyfin server, search for content availability, or manage media requests."
description_ar: "طلب الأفلام والبرامج التلفزيونية مع Jellyserr. يُستخدم عندما يرغب المستخدمون في إضافة الوسائط إلى خادم Plex/Jellyfin الخاص بهم، أو البحث عن توفر المحتوى، أو إدارة طلبات الوسائط."
description_ms: "Minta filem dan rancangan TV melalui Jellyserr. Digunakan apabila pengguna ingin menambah media ke pelayan Plex/Jellyfin mereka, menyemak ketersediaan kandungan atau mengurus permintaan media."
description_vi: "Yêu cầu phim và chương trình TV qua Jellyserr. Dùng khi người dùng muốn thêm phương tiện vào máy chủ Plex/Jellyfin, tìm kiếm nội dung có sẵn hoặc quản lý yêu cầu phương tiện."

---

# Jellyseerr

Request movies and TV shows through your Jellyseerr server for automated downloading to Plex/Jellyfin.

## Setup

Configure your Jellyseerr server:

```bash
scripts/setup.sh
```

You'll need:
- Jellyseerr server URL
- API key (from Jellyseerr Settings > General)

## Usage

Request a movie:
```bash
scripts/request_movie.py "Movie Name"
```

Request a TV show:
```bash
scripts/request_tv.py "TV Show Name"
```

Search for content:
```bash
scripts/search.py "Content Name"
```

## Examples

Request a movie:
```bash
scripts/request_movie.py "The Matrix"
```

Request a TV show (entire series):
```bash
scripts/request_tv.py "Breaking Bad"
```

Request specific TV season:
```bash
scripts/request_tv.py "Breaking Bad" --season 1
```

## Automatic Availability Notifications

Get notified when your requested content becomes available.

### Webhooks (Recommended)

For instant notifications, set up webhook integration. See [references/WEBHOOK_SETUP.md](references/WEBHOOK_SETUP.md) for the complete guide.

Quick setup:
```bash
scripts/install_service.sh  # Run with sudo
```

Then configure Jellyseerr to send webhooks to `http://YOUR_IP:8384/`

### Polling (Alternative)

For environments where webhooks aren't available, use cron-based polling:

```bash
crontab -l > /tmp/cron_backup.txt
echo "* * * * * $(pwd)/scripts/auto_monitor.sh" >> /tmp/cron_backup.txt
crontab /tmp/cron_backup.txt
```

Check pending requests:
```bash
scripts/track_requests.py
```

## Configuration

Edit `~/.config/jellyseerr/config.json`:
```json
{
  "server_url": "https://jellyseerr.yourdomain.com",
  "api_key": "your-api-key",
  "auto_approve": true
}
```

## API Reference

See [references/api.md](references/api.md) for Jellyseerr API documentation.
