---
name: freshrss
description: 从自托管的 FreshRSS 实例查询标题和文章。当用户请求 RSS 新闻、最新头条新闻、提要更新或想要从 FreshRSS 阅读器浏览文章时使用。支持按类别、时间范围、数量进行过滤。
description_en: "Query titles and articles from a self-hosted FreshRSS instance. Used when the user requests RSS news, latest headlines, feed updates or wants to browse articles from the FreshRSS reader. Supports filtering by category, time range, and quantity."
description_ar: "عناوين الاستعلام والمقالات من مثيل FreshRSS مستضاف ذاتيًا. يتم استخدامه عندما يطلب المستخدم أخبار RSS أو أحدث العناوين أو تحديثات الموجز أو عندما يريد تصفح المقالات من قارئ FreshRSS. يدعم التصفية حسب الفئة والنطاق الزمني والكمية."
description_ms: "Tanya tajuk dan artikel daripada instans FreshRSS yang dihoskan sendiri. Gunakan apabila pengguna meminta berita RSS, tajuk berita terkini, kemas kini suapan atau ingin melayari artikel daripada pembaca FreshRSS. Menyokong penapisan mengikut kategori, julat masa dan kuantiti."
description_vi: "Truy vấn tiêu đề và bài viết từ phiên bản FreshRSS tự lưu trữ. Dùng khi người dùng yêu cầu tin tức RSS, tin nổi bật mới nhất, cập nhật nguồn cấp hoặc muốn duyệt bài viết từ trình đọc FreshRSS. Hỗ trợ lọc theo danh mục, khoảng thời gian, số lượng."

---

# FreshRSS

Query headlines from a self-hosted FreshRSS instance via the Google Reader compatible API.

## Setup

Set these environment variables:

```bash
export FRESHRSS_URL="https://your-freshrss-instance.com"
export FRESHRSS_USER="your-username"
export FRESHRSS_API_PASSWORD="your-api-password"
```

API password is set in FreshRSS → Settings → Profile → API Management.

## Commands

### Get latest headlines

```bash
{baseDir}/scripts/freshrss.sh headlines --count 10
```

### Get headlines from the last N hours

```bash
{baseDir}/scripts/freshrss.sh headlines --hours 2
```

### Get headlines from a specific category

```bash
{baseDir}/scripts/freshrss.sh headlines --category "Technology" --count 15
```

### Get only unread headlines

```bash
{baseDir}/scripts/freshrss.sh headlines --unread --count 20
```

### Combine filters

```bash
{baseDir}/scripts/freshrss.sh headlines --category "News" --hours 4 --count 10 --unread
```

### List categories

```bash
{baseDir}/scripts/freshrss.sh categories
```

### List feeds

```bash
{baseDir}/scripts/freshrss.sh feeds
```

## Output

Headlines are formatted as:
```
[date] [source] Title
  URL
  Categories: cat1, cat2
```

## Notes

- Default count is 20 headlines if not specified
- Time filtering uses `--hours` for relative time (e.g., last 2 hours)
- Category names are case-sensitive and must match your FreshRSS categories
- Use `categories` command first to see available category names
