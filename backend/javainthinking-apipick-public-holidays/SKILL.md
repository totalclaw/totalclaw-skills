---
name: apipick-public-holidays
description: |
  使用 apipick 公共假期 API 查询任何国家和年份的公共假期。支持 ISO 3166-1 alpha-2 国家/地区代码标识的 100 多个国家/地区。返回带有日期和官方名称的假期排序列表。当用户想要查找某个国家/地区的公共假期、检查特定日期是否为假期、列出给定年份的所有国家假期或计划任何国家/地区的假期时使用。需要 apipick API 密钥 (x-api-key)。在 https://www.apipick.com 获取免费密钥。
description_en: "Use the apipick public holidays API to look up public holidays for any country and year. Supports over 100 countries/regions identified by ISO 3166-1 alpha-2 country/region codes. Returns a sorted list of holidays with dates and official names. Use when the user wants to find public holidays for a country/region, check whether a specific date is a holiday, list all national holidays for a given year, or plan holidays for any country/region. Requires an apipick API key (x-api-key). Get a free key at https://www.apipick.com."
description_ar: "استخدم أداة العطلات الرسمية apipick API للاستعلام عن العطلات الرسمية لأي بلد وسنة. تدعم أكثر من 100 بلد/منطقة محددة برموز ISO 3166-1 alpha-2. تُرجع قائمة مرتبة بالعطلات مع التواريخ والأسماء الرسمية. استخدمها عندما يريد المستخدم البحث عن العطلات الرسمية لبلد ما، أو التحقق مما إذا كان تاريخ معين عطلة، أو سرد جميع العطلات الوطنية لسنة معينة، أو التخطيط لعطلة في أي بلد. تتطلب مفتاح apipick API (x-api-key). احصل على مفتاح مجاني من https://www.apipick.com."
description_ms: "Gunakan apipick cuti umum API untuk menyemak cuti umum bagi mana-mana negara dan tahun. Menyokong lebih 100 negara/rantau yang dikenal pasti oleh kod negara ISO 3166-1 alpha-2. Kembalikan senarai cuti tersusun dengan tarikh dan nama rasmi. Gunakan apabila pengguna ingin mencari cuti umum sesuatu negara/rantau, menyemak sama ada tarikh tertentu ialah cuti, menyenaraikan semua cuti negara bagi tahun tertentu atau merancang cuti di mana-mana negara/rantau. Memerlukan kunci apipick API (x-api-key). Dapatkan kunci percuma di https://www.apipick.com."
description_vi: "Sử dụng apipick ngày lễ công cộng API để tra cứu ngày lễ công cộng của bất kỳ quốc gia và năm nào. Hỗ trợ hơn 100 quốc gia/vùng lãnh thổ được nhận diện bằng mã quốc gia ISO 3166-1 alpha-2. Trả về danh sách ngày lễ đã sắp xếp kèm ngày và tên chính thức. Dùng khi người dùng muốn tìm ngày lễ công cộng của một quốc gia/vùng lãnh thổ, kiểm tra một ngày cụ thể có phải ngày lễ không, liệt kê tất cả ngày lễ quốc gia của một năm nhất định hoặc lên kế hoạch cho kỳ nghỉ ở bất kỳ quốc gia/vùng lãnh thổ nào. Cần khóa apipick API (x-api-key). Lấy khóa miễn phí tại https://www.apipick.com."
metadata:
  openclaw:
    requires:
      env:
        - APIPICK_API_KEY
    primaryEnv: APIPICK_API_KEY
---

# apipick Public Holidays

Query public holidays for 100+ countries by ISO country code and year.

## Endpoint

```
GET https://www.apipick.com/api/holidays
```

**Authentication:** `x-api-key: YOUR_API_KEY` header required.
Get a free API key at https://www.apipick.com/dashboard/api-keys

## Request Parameters

| Parameter | Required | Description |
|-----------|----------|-------------|
| `country` | Yes | ISO 3166-1 alpha-2 code (e.g. `US`, `GB`, `CN`, `DE`, `JP`) |
| `year` | No | 4-digit year (defaults to current year). Range: 1900 to current year + 10 |

```bash
GET /api/holidays?country=US&year=2026
```

## Response

```json
{
  "success": true,
  "code": 200,
  "message": "Holidays retrieved successfully",
  "data": {
    "country": "US",
    "country_name": "United States",
    "year": 2026,
    "total": 11,
    "holidays": [
      {"date": "2026-01-01", "name": "New Year's Day"},
      {"date": "2026-07-04", "name": "Independence Day"},
      {"date": "2026-12-25", "name": "Christmas Day"}
    ]
  },
  "credits_used": 1,
  "remaining_credits": 99
}
```

## Error Codes

| Code | Meaning |
|------|---------|
| 400 | Invalid country code or year |
| 401 | Missing or invalid API key |
| 402 | Insufficient credits |

**Cost:** 1 credit per request

## Usage Pattern

1. Use `$APIPICK_API_KEY` env var as the `x-api-key` header value; if not set, ask the user for their apipick API key
2. Convert a country name to ISO code if the user provides a full name (e.g. "China" → `CN`, "United Kingdom" → `GB`)
3. Make the GET request with `country` and optional `year`
4. Present the holidays as a sorted list with dates and names

See [references/api_reference.md](references/api_reference.md) for full response field descriptions.
