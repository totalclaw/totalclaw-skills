---
name: apipick-email-validation
description: |
  使用 apipick 电子邮件验证器 API 验证电子邮件地址。执行语法检查、MX 记录验证和一次性/一次性电子邮件检测。当用户想要验证电子邮件地址、检查电子邮件域是否存在并且可以接收邮件、检测一次性或临时电子邮件或验证电子邮件格式时使用。需要 apipick API 密钥 (x-api-key)。在 https://www.apipick.com 获取免费密钥。
description_en: "Use the apipick email validator API to validate email addresses. Performs syntax checks, MX record validation, and disposable/temporary email detection. Use when the user wants to validate an email address, check whether an email domain exists and can receive mail, detect disposable or temporary emails, or validate email format. Requires an apipick API key (x-api-key). Get a free key at https://www.apipick.com."
description_ar: "تحقق من عناوين البريد الإلكتروني باستخدام مدقق البريد الإلكتروني apipick API. ينفذ فحص الصياغة والتحقق من سجلات MX والكشف عن البريد الإلكتروني المؤقت/للاستخدام مرة واحدة. استخدمه عندما يريد المستخدم التحقق من عنوان بريد إلكتروني، أو التحقق من وجود نطاق بريد إلكتروني وقدرته على استقبال الرسائل، أو الكشف عن بريد إلكتروني مؤقت أو للاستخدام مرة واحدة، أو التحقق من صيغة البريد الإلكتروني. يتطلب مفتاح apipick API (x-api-key). احصل على مفتاح مجاني من https://www.apipick.com."
description_ms: "Gunakan pengesah e-mel apipick API untuk mengesahkan alamat e-mel. Lakukan semakan sintaks, pengesahan rekod MX dan pengesanan e-mel sekali guna/sementara. Gunakan apabila pengguna ingin mengesahkan alamat e-mel, menyemak sama ada domain e-mel wujud dan boleh menerima mel, mengesan e-mel sekali guna atau sementara atau mengesahkan format e-mel. Memerlukan kunci apipick API (x-api-key). Dapatkan kunci percuma di https://www.apipick.com."
description_vi: "Sử dụng apipick trình xác thực email API để xác thực địa chỉ email. Thực hiện kiểm tra cú pháp, xác thực bản ghi MX và phát hiện email dùng một lần/tạm thời. Dùng khi người dùng muốn xác thực địa chỉ email, kiểm tra tên miền email có tồn tại và có thể nhận thư không, phát hiện email dùng một lần hoặc tạm thời hoặc xác thực định dạng email. Cần khóa apipick API (x-api-key). Lấy khóa miễn phí tại https://www.apipick.com."
metadata:
  openclaw:
    requires:
      env:
        - APIPICK_API_KEY
    primaryEnv: APIPICK_API_KEY
---

# apipick Email Validator

Validate email addresses with syntax check, MX record lookup, and disposable email detection.

## Endpoint

```
POST https://www.apipick.com/api/check-email
```

**Authentication:** `x-api-key: YOUR_API_KEY` header required.
Get a free API key at https://www.apipick.com/dashboard/api-keys

## Request

```json
{"email": "user@example.com"}
```

## Response

```json
{
  "success": true,
  "code": 200,
  "message": "Email validation complete",
  "data": {
    "email": "user@example.com",
    "valid": true,
    "syntax_valid": true,
    "mx_valid": true,
    "disposable": false,
    "domain": "example.com",
    "normalized": "user@example.com",
    "reason": null
  },
  "credits_used": 1,
  "remaining_credits": 99
}
```

**Key fields:**
- `valid`: `true` only when both `syntax_valid` AND `mx_valid` are true
- `disposable`: `true` if the domain is a known throwaway email service
- `reason`: explanation when validation fails (null on success)
- `normalized`: canonical lowercase form of the email

## Error Codes

| Code | Meaning |
|------|---------|
| 400 | Invalid request |
| 401 | Missing or invalid API key |
| 402 | Insufficient credits |

**Cost:** 1 credit per request

## Usage Pattern

1. Use `$APIPICK_API_KEY` env var as the `x-api-key` header value; if not set, ask the user for their apipick API key
2. Make the POST request with the email address
3. Report the `valid` status and flag if `disposable` is true
4. Show `reason` when validation fails

See [references/api_reference.md](references/api_reference.md) for full response field descriptions.
