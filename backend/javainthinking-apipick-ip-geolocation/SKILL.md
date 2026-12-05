---
name: apipick-ip-geolocation
description: |
  使用 apipick IP 地理位置 API 查找任何 IPv4 或 IPv6 地址的地理位置和网络信息。返回国家/地区、大陆、城市、纬度/经度、时区、货币、ISP 和 ASN。当用户想要对 IP 地址进行地理定位、查找 IP 的国家或城市、识别 IP 的 ISP 或 ASN、查找 IP 的时区或货币或检查自己的公共 IP 位置时使用。省略IP参数来查找调用者自己的IP。需要 apipick API 密钥 (x-api-key)。在 https://www.apipick.com 获取免费密钥。
description_en: "Use apipick IP Geolocation API to look up the geolocation and network information of any IPv4 or IPv6 address. Returns country/region, continent, city, latitude/longitude, time zone, currency, ISP, and ASN. Use when the user wants to geolocate an IP address, find an IP's country or city, identify an IP's ISP or ASN, find an IP's time zone or currency, or check their own public IP location. Omit the IP parameter to look up the caller's own IP. Requires an apipick API key (x-api-key). Get a free key at https://www.apipick.com."
description_ar: "استخدم أداة apipick IP Geolocation API للبحث عن الموقع الجغرافي ومعلومات الشبكة لأي عنوان IPv4 أو IPv6. تُرجع البلد/المنطقة والقارة والمدينة وخط العرض/الطول والمنطقة الزمنية والعملة ومزود الخدمة وASN. استخدمها عندما يريد المستخدم تحديد الموقع الجغرافي لعنوان IP أو معرفة بلد أو مدينة عنوان IP أو تحديد مزود الخدمة أو ASN لعنوان IP أو معرفة المنطقة الزمنية أو العملة لعنوان IP أو التحقق من موقع عنوان IP العام الخاص به. احذف معامل IP للبحث عن عنوان IP الخاص بالمتصل. تتطلب مفتاح apipick API (x-api-key). احصل على مفتاح مجاني من https://www.apipick.com."
description_ms: "Gunakan apipick IP Geolocation API untuk mencari lokasi geografi dan maklumat rangkaian bagi mana-mana alamat IPv4 atau IPv6. Mengembalikan negara/wilayah, benua, bandar, latitud/longitud, zon waktu, mata wang, ISP dan ASN. Gunakan apabila pengguna ingin geolokasi alamat IP, mencari negara atau bandar IP, mengenal pasti ISP atau ASN IP, mencari zon waktu atau mata wang IP atau menyemak lokasi IP awam sendiri. Tinggalkan parameter IP untuk mencari IP pemanggil sendiri. Memerlukan kunci apipick API (x-api-key). Dapatkan kunci percuma di https://www.apipick.com."
description_vi: "Dùng apipick IP Geolocation API để tra cứu vị trí địa lý và thông tin mạng của bất kỳ địa chỉ IPv4 hoặc IPv6 nào. Trả về quốc gia/khu vực, châu lục, thành phố, vĩ độ/kinh độ, múi giờ, tiền tệ, ISP và ASN. Dùng khi người dùng muốn định vị địa lý địa chỉ IP, tìm quốc gia hoặc thành phố của IP, xác định ISP hoặc ASN của IP, tìm múi giờ hoặc tiền tệ của IP hoặc kiểm tra vị trí IP công khai của chính mình. Bỏ qua tham số IP để tìm IP của người gọi. Cần khóa apipick API (x-api-key). Lấy khóa miễn phí tại https://www.apipick.com."
metadata:
  openclaw:
    requires:
      env:
        - APIPICK_API_KEY
    primaryEnv: APIPICK_API_KEY
---

# apipick IP Geolocation

Look up location and network information for any public IPv4 or IPv6 address.

## Endpoint

```
GET https://www.apipick.com/api/ip-geolocation
```

**Authentication:** `x-api-key: YOUR_API_KEY` header required.
Get a free API key at https://www.apipick.com/dashboard/api-keys

## Request

```bash
# Look up a specific IP
GET /api/ip-geolocation?ip=8.8.8.8

# Look up caller's own IP (omit parameter)
GET /api/ip-geolocation
```

## Response

```json
{
  "success": true,
  "code": 200,
  "message": "ok",
  "data": {
    "ip": "8.8.8.8",
    "country_code": "US",
    "country_name": "United States",
    "continent": "North America",
    "continent_code": "NA",
    "city": "Mountain View",
    "latitude": 37.4056,
    "longitude": -122.0775,
    "timezone": "America/Los_Angeles",
    "currency": "USD",
    "isp": "Google LLC",
    "asn": 15169
  },
  "credits_used": 1,
  "remaining_credits": 99
}
```

`city`, `latitude`, `longitude` may be empty or null for some IPs.

## Error Codes

| Code | Meaning |
|------|---------|
| 400 | Invalid or private/reserved IP address |
| 401 | Missing or invalid API key |
| 402 | Insufficient credits |
| 404 | No geolocation data available for this IP |
| 503 | Geolocation database temporarily unavailable |

**Cost:** 1 credit per request

## Usage Pattern

1. Use `$APIPICK_API_KEY` env var as the `x-api-key` header value; if not set, ask the user for their apipick API key
2. Make the GET request (with or without `ip` query parameter)
3. Present location data in a readable format

See [references/api_reference.md](references/api_reference.md) for full response field descriptions.
