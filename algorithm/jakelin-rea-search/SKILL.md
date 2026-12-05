---
name: rea-search
description: |
  通过构建搜索和列表 URL 来搜索 realestate.com.au 房产列表。通过 realestate.com.au 搜索要购买、出租或出售的澳大利亚房产时使用。支持构建过滤搜索 URL（郊区、价格、卧室、房产类型、多个郊区）和单独的列表 URL。
description_en: "Search realestate.com.au property listings by building search and listing URL. Use when searching for Australian properties to buy, rent, or sell on realestate.com.au. Supports building filtered search URL (suburb, price, bedrooms, property type, multiple suburbs) and separate listing URL."
description_ar: "ابحث في قوائم عقارات realestate.com.au عبر بناء عمليات بحث وقوائم URL. استخدمه عند البحث عن عقارات أسترالية للشراء أو الإيجار أو البيع عبر realestate.com.au. يدعم بناء عمليات بحث مفلترة URL (الضواحي والسعر وغرف النوم ونوع العقار وعدة ضواحٍ) وقوائم منفصلة URL."
description_ms: "Cari penyenaraian hartanah realestate.com.au dengan membina carian dan menyenaraikan URL. Gunakan apabila mencari hartanah Australia untuk dibeli, disewa atau dijual melalui realestate.com.au. Menyokong pembinaan carian berfilter URL (pinggir bandar, harga, bilik tidur, jenis hartanah, berbilang pinggir bandar) dan penyenaraian URL berasingan."
description_vi: "Tìm kiếm tin đăng bất động sản trên realestate.com.au bằng cách xây dựng tìm kiếm và liệt kê URL. Dùng khi tìm kiếm bất động sản Úc để mua, thuê hoặc bán qua realestate.com.au. Hỗ trợ xây dựng tìm kiếm có bộ lọc URL (vùng ngoại ô, giá, phòng ngủ, loại bất động sản, nhiều vùng ngoại ô) và liệt kê URL riêng biệt."

---

# realestate.com.au Search

Construct realestate.com.au search URLs. No API key required.

## Buy Search URL

```
https://www.realestate.com.au/buy/property-{types}-{filters}-in-{location}/list-{page}
```

### Property types

Join with `+`: `house`, `townhouse`, `unit+apartment`, `villa`, `land`, `rural`, `unitblock`, `acreage`

### Filters (in the path)

- Bedrooms: `with-{n}-bedrooms` (minimum)
- Price: `between-{min}-{max}` (omit min for no floor, omit max for no ceiling)

### Location format

- Single suburb: `{suburb},+{state}+{postcode}`
- Multiple suburbs: separate with `%3b+` (encoded semicolon + space)
- Postcode only: `{postcode}`

### Examples

Townhouses in Malvern:
```
https://www.realestate.com.au/buy/property-townhouse-in-malvern,+vic+3144/list-1
```

3+ bed townhouses in Malvern:
```
https://www.realestate.com.au/buy/property-townhouse-with-3-bedrooms-in-malvern,+vic+3144/list-1
```

Houses + townhouses under $2.5M in Malvern:
```
https://www.realestate.com.au/buy/property-house-townhouse-between-1000000-2500000-in-malvern,+vic+3144/list-1
```

Multiple suburbs with price range:
```
https://www.realestate.com.au/buy/property-house-townhouse-between-1000000-2000000-in-malvern,+vic+3144%3b+armadale,+vic+3143/list-1
```

By postcode only:
```
https://www.realestate.com.au/buy/property-house-townhouse-in-3144/list-1
```

## Sold Properties

Replace `/buy/` with `/sold/`:
```
https://www.realestate.com.au/sold/property-house-in-malvern,+vic+3144/list-1
```

## Individual Listing URL

```
https://www.realestate.com.au/property-{type}-{state}-{suburb}-{listingId}
```

Example:
```
https://www.realestate.com.au/property-house-vic-malvern-143160680
```

## Suburb Profile

```
https://www.realestate.com.au/neighbourhoods/{suburb}-{postcode}-{state}
```

Example:
```
https://www.realestate.com.au/neighbourhoods/malvern-3144-vic
```

## Pagination

Change `/list-1` to `/list-2`, `/list-3`, etc.

## Fetching via web_fetch

Direct fetching is typically blocked (429 rate limit / anti-bot).

**Workaround — use DDG site search:**
```
web_fetch(url="https://lite.duckduckgo.com/lite/?q=site%3Arealestate.com.au+malvern+vic+3144+house+3+bedroom&kl=au-en", extractMode="text", maxChars=8000)
```

This returns REA listing URLs and basic descriptions.

## Limitations

- `web_fetch` on REA pages usually returns 429 (rate limited)
- Anti-bot: TLS fingerprinting, geo-blocking from non-AU IPs
- For browsing results, construct the URL and open in browser
- DDG site search workaround provides URLs but not full listing data
