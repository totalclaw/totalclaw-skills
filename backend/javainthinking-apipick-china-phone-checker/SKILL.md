---
name: apipick-china-phone
description: |
  使用 apipick China Phone Checker API 验证中国手机号码。返回运营商（中国移动/电信/联通）、省份、城市、邮政编码和区号。当用户想要验证中国电话号码、查找中国手机号码的运营商信息或获取与中国电话号码关联的地理信息时使用。需要 apipick API 密钥 (x-api-key)。在 https://www.apipick.com 获取免费密钥。
description_en: "Use apipick China Phone Checker API to validate Chinese mobile numbers. Returns carrier (China Mobile/Telecom/Unicom), province, city, postal code, and area code. Use when the user wants to validate a Chinese phone number, look up carrier information for a Chinese mobile number, or get geographic information associated with a Chinese phone number. Requires an apipick API key (x-api-key). Get a free key at https://www.apipick.com."
description_ar: "استخدم أداة apipick China Phone Checker API للتحقق من أرقام الهواتف المحمولة الصينية. تُرجع المشغّل (China Mobile/Telecom/Unicom) والمقاطعة والمدينة والرمز البريدي ورمز المنطقة. استخدمها عندما يريد المستخدم التحقق من رقم هاتف صيني أو البحث عن معلومات مشغّل رقم هاتف محمول صيني أو الحصول على المعلومات الجغرافية المرتبطة برقم هاتف صيني. تتطلب مفتاح apipick API (x-api-key). احصل على مفتاح مجاني من https://www.apipick.com."
description_ms: "Gunakan apipick China Phone Checker API untuk mengesahkan nombor telefon bimbit China. Mengembalikan pengendali (China Mobile/Telecom/Unicom), wilayah, bandar, poskod dan kod kawasan. Gunakan apabila pengguna ingin mengesahkan nombor telefon China, mencari maklumat pengendali nombor telefon bimbit China atau mendapatkan maklumat geografi yang dikaitkan dengan nombor telefon China. Memerlukan kunci apipick API (x-api-key). Dapatkan kunci percuma di https://www.apipick.com."
description_vi: "Dùng apipick China Phone Checker API để xác minh số điện thoại di động Trung Quốc. Trả về nhà mạng (China Mobile/Telecom/Unicom), tỉnh, thành phố, mã bưu chính và mã vùng. Dùng khi người dùng muốn xác minh số điện thoại Trung Quốc, tìm thông tin nhà mạng của số di động Trung Quốc hoặc lấy thông tin địa lý gắn với số điện thoại Trung Quốc. Cần khóa apipick API (x-api-key). Lấy khóa miễn phí tại https://www.apipick.com."
metadata:
  openclaw:
    requires:
      env:
        - APIPICK_API_KEY
    primaryEnv: APIPICK_API_KEY
---

# apipick China Phone Checker

Validate Chinese mobile numbers and retrieve carrier and geographic data.

## Endpoint

```
POST https://www.apipick.com/api/check-china-phone
```

**Authentication:** `x-api-key: YOUR_API_KEY` header required.
Get a free API key at https://www.apipick.com/dashboard/api-keys

## Request

```json
{"phone_number": "13800138000"}
```

Supported formats: `13800138000` / `+8613800138000` / `008613800138000`

## Response

```json
{
  "success": true,
  "data": {
    "phone": "13800138000",
    "phone_type": "China Mobile",
    "province": "Beijing",
    "city": "Beijing",
    "zip_code": "100000",
    "area_code": "010"
  }
}
```

`phone_type` values: `China Mobile`, `China Telecom`, `China Unicom`

## Error Codes

| Code | Meaning |
|------|---------|
| 400 | Invalid phone number format |
| 401 | Missing or invalid API key |
| 402 | Insufficient credits |
| 500 | Server error |

**Cost:** 1 credit per request

## Usage Pattern

1. Use `$APIPICK_API_KEY` env var as the `x-api-key` header value; if not set, ask the user for their apipick API key
2. Make the POST request with the phone number
3. Present carrier and geographic results clearly

See [references/api_reference.md](references/api_reference.md) for full response field descriptions.
