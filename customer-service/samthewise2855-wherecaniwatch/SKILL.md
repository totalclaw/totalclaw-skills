---
name: wherecaniwatch
description: |
  使用WhereCanIWatch.tv API 查找在美国哪里可以播放任何电影或电视节目。当用户询问“我在哪里可以观看[标题]？”、想要流媒体可用性、需要比较不同服务的价格或想知道 Netflix/Hulu/Disney+/等上是否有某些内容时使用。支持按用户订阅进行过滤。
description_en: >-
  Use WhereCanIWatch.tv API to find where to stream any movie or TV show in the US. Use when users ask "Where can I watch [title]?", want streaming availability, need to compare prices across services, or want to know if something is on Netflix/Hulu/Disney+/etc. Supports filtering by user subscriptions.
description_ar: >-
  اعثر على مكان بث أي فيلم أو برنامج تلفزيوني في الولايات المتحدة باستخدام WhereCanIWatch.tv API. استخدمه عندما يسأل المستخدم "أين يمكنني مشاهدة [العنوان]؟"، أو يريد توفر البث، أو يحتاج إلى مقارنة أسعار الخدمات المختلفة، أو يريد معرفة ما إذا كان شيء ما متاحًا على Netflix/Hulu/Disney+/إلخ. يدعم التصفية حسب اشتراكات المستخدم.
description_ms: >-
  Gunakan API WhereCanIWatch.tv untuk mencari di mana mana-mana filem atau rancangan TV boleh ditonton di AS. Gunakan apabila pengguna bertanya "Di mana saya boleh tonton [tajuk]?", mahukan ketersediaan penstriman, perlu membandingkan harga merentas perkhidmatan atau ingin tahu sama ada sesuatu tersedia di Netflix/Hulu/Disney+/dsb. Menyokong penapisan mengikut langganan pengguna.
description_vi: >-
  Sử dụng WhereCanIWatch.tv API để tìm nơi có thể phát bất kỳ phim hoặc chương trình TV nào tại Hoa Kỳ. Dùng khi người dùng hỏi "Tôi có thể xem [tiêu đề] ở đâu?", muốn biết khả năng phát trực tuyến, cần so sánh giá giữa các dịch vụ hoặc muốn biết nội dung nào đó có trên Netflix/Hulu/Disney+/v.v. không. Hỗ trợ lọc theo gói đăng ký của người dùng.

---

# WhereCanIWatch — Streaming Availability Lookup

Answer "Where can I watch X?" using the WhereCanIWatch.tv public API.

## Workflow

### 1. Search for the title

```
GET https://www.wherecaniwatch.tv/api/search?q={title}
```

Returns array of matches. Pick the best match by title + year.

### 2. Get availability

```
GET https://www.wherecaniwatch.tv/api/watch/{slug}.json
```

Response:
```json
{
  "title": "Interstellar",
  "year": 2014,
  "type": "movie",
  "rating": 8.7,
  "genres": ["Science Fiction", "Drama"],
  "bestDeal": {
    "service": "Netflix",
    "method": "subscription",
    "price": null,
    "url": "https://www.netflix.com/title/..."
  },
  "availability": [
    { "service": "Netflix", "method": "subscription", "price": null, "quality": ["4K"], "url": "..." },
    { "service": "Tubi", "method": "free", "price": null, "quality": ["HD"], "url": "..." },
    { "service": "Amazon Prime Video", "method": "rent", "price": 3.99, "quality": ["4K"], "url": "..." }
  ]
}
```

### 3. Filter by user's services (if known)

If the user has mentioned their subscriptions, filter `availability` to matching services. The first match is their best option.

### 4. Present the answer

- Lead with the best option and include the deep link URL
- Mention 1-2 alternatives (e.g., free option, cheapest rent)
- Link to the full page: `https://www.wherecaniwatch.tv/watch/{slug}`

## Response format

> **Interstellar** is streaming on **Netflix** (subscription, 4K). [Watch on Netflix](deep-link)
> Also available free on Tubi (HD) or rent from $3.99 on Prime Video.
> [See all options on WhereCanIWatch](https://www.wherecaniwatch.tv/watch/interstellar-2014-157336)

## Methods

| Method | Meaning |
|---|---|
| `free` | Free with ads or no account needed |
| `subscription` | Included with paid subscription |
| `rent` | Pay per view, temporary access |
| `buy` | Pay to own permanently |

## Rate limits

- Search: 10 requests/minute per IP
- Watch API: 60 requests/minute per IP

## Notes

- US region only
- Results are smart-ranked by platform popularity (Netflix/Prime/Disney+ surface first)
- Data refreshed daily
- 2,400+ titles and growing
