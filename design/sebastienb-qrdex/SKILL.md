---
name: qrdex
description: |
  使用 QRdex.io REST API 创建、管理和跟踪 QR 码。在处理 QR 码生成、使用 QR 码缩短 URL、WiFi QR 码、电子邮件/SMS/WhatsApp QR 码、扫描跟踪或任何 QRdex.io 操作时使用。支持所有 QR 类型（网址、电子邮件、电话、短信、whatsapp、wifi），并具有可定制的颜色和形状。
description_en: "Create, manage, and track QR codes with the QRdex.io REST API. Use when handling QR code generation, URL shortening with QR codes, WiFi QR codes, email/SMS/WhatsApp QR codes, scan tracking, or any QRdex.io operation. Supports all QR types (URL, email, phone, SMS, WhatsApp, WiFi) with customizable colors and shapes."
description_ar: "استخدم QRdex.io REST API لإنشاء رموز QR وإدارتها وتتبعها. استخدمه عند التعامل مع إنشاء رموز QR، أو تقصير URL برموز QR، أو رموز QR لـ WiFi، أو رموز QR للبريد الإلكتروني/SMS/WhatsApp، أو تتبع المسح، أو أي عملية على QRdex.io. يدعم جميع أنواع QR (URL، بريد إلكتروني، هاتف، SMS، whatsapp، wifi) مع ألوان وأشكال قابلة للتخصيص."
description_ms: "Gunakan REST API QRdex.io untuk mencipta, mengurus dan menjejak kod QR. Gunakan semasa mengendalikan penjanaan kod QR, memendekkan URL dengan kod QR, kod QR WiFi, kod QR e-mel/SMS/WhatsApp, penjejakan imbasan atau sebarang operasi QRdex.io. Menyokong semua jenis QR (URL, e-mel, telefon, SMS, whatsapp, wifi) dengan warna dan bentuk yang boleh disesuaikan."
description_vi: "Sử dụng REST API của QRdex.io để tạo, quản lý và theo dõi mã QR. Dùng khi xử lý tạo mã QR, rút ngắn URL bằng mã QR, mã QR WiFi, mã QR email/SMS/WhatsApp, theo dõi quét hoặc bất kỳ thao tác QRdex.io nào. Hỗ trợ tất cả loại QR (URL, email, điện thoại, SMS, whatsapp, wifi) với màu sắc và hình dạng tùy chỉnh."

---

# QRdex

Manage QR codes via the QRdex.io REST API.

## Setup

Set the API key as an environment variable:

```bash
export QRDEX_API_KEY="your-api-key"
```

Get a key from: QRdex.io → Team Settings → API section.
API access requires Growth plan or above.

## Quick Reference

Base URL: `https://qrdex.io/api/v1`

All requests require `Authorization: Bearer $QRDEX_API_KEY` and `Content-Type: application/json`.

### Create a QR Code

```bash
curl -X POST https://qrdex.io/api/v1/qr_codes \
  -H "Authorization: Bearer $QRDEX_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "qr_code": {
      "title": "My Website",
      "qr_type": "url",
      "url": "https://example.com"
    }
  }'
```

### QR Types and Required Fields

| Type | Required Fields |
|------|----------------|
| `url` | `url` |
| `email` | `email_address` (optional: `email_subject`, `message`) |
| `telephone` | `telephone_number` |
| `sms` | `telephone_number` (optional: `message`) |
| `whatsapp` | `telephone_number` (optional: `message`) |
| `wifi` | `wifi_ssid` (optional: `wifi_encryption`, `wifi_password`, `wifi_hidden`) |

### Common Optional Fields

- `foreground_color` — hex color (default: `#000000`)
- `background_color` — hex color (default: `#FFFFFF`)
- `shape` — QR code shape (default: `rounded`)
- `track_scans` — enable scan tracking (default: `true`)

### List QR Codes

```bash
curl https://qrdex.io/api/v1/qr_codes \
  -H "Authorization: Bearer $QRDEX_API_KEY"
```

Query params: `page`, `per_page` (max 100), `qr_type` filter.

### Get / Update / Delete

```bash
# Get
curl https://qrdex.io/api/v1/qr_codes/:id -H "Authorization: Bearer $QRDEX_API_KEY"

# Update (partial — only send changed fields)
curl -X PATCH https://qrdex.io/api/v1/qr_codes/:id \
  -H "Authorization: Bearer $QRDEX_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"qr_code": {"title": "New Title"}}'

# Delete (soft-delete)
curl -X DELETE https://qrdex.io/api/v1/qr_codes/:id -H "Authorization: Bearer $QRDEX_API_KEY"
```

### Download QR Image (SVG)

```bash
curl https://qrdex.io/api/v1/qr_codes/:id/image \
  -H "Authorization: Bearer $QRDEX_API_KEY" -o qr.svg
```

Returns `image/svg+xml`. Use the `image_url` field from any QR code response directly in `<img>` tags.

## Using the Python Script

For programmatic use, use `scripts/qrdex_api.py`:

```bash
# Set API key
export QRDEX_API_KEY="your-key"

# List QR codes
python scripts/qrdex_api.py list

# Create QR codes
python scripts/qrdex_api.py create --title "My Site" --type url --url "https://example.com"
python scripts/qrdex_api.py create --title "WiFi" --type wifi --ssid "Guest" --wifi-password "pass123"
python scripts/qrdex_api.py create --title "Email" --type email --email "hi@example.com"
python scripts/qrdex_api.py create --title "Chat" --type whatsapp --phone "+15551234567" --message "Hello!"

# Get details
python scripts/qrdex_api.py get 123

# Update
python scripts/qrdex_api.py update 123 --title "Updated Title" --fg-color "#FF0000"

# Delete
python scripts/qrdex_api.py delete 123

# Download image
python scripts/qrdex_api.py image 123 -o qr.svg
```

## Error Handling

- `401` — Invalid/missing API key
- `403` — No permission
- `404` — QR code not found or belongs to different team
- `422` — Validation error or plan limit reached
- `429` — Rate limited (100 req/min per key). Check `X-RateLimit-Remaining` header.

## API Reference

For full field descriptions and response schemas, see `references/API_REFERENCE.md`.
