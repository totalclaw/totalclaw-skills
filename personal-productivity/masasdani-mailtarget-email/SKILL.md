---
name: mailtarget-email
description: |
  通过 Mailtarget API 发送交易和营销电子邮件。管理发送域、模板、API 密钥和子帐户。当代理需要通过 Mailtarget (mailtarget.co) 发送电子邮件、管理电子邮件模板、配置发送域或处理任何电子邮件基础结构任务时使用。支持 HTML 电子邮件、附件、点击/打开跟踪、带有替换数据的基于模板的发送、抄送/密件抄送、回复和自定义标头。
description_en: "Send transactional and marketing emails via Mailtarget API. Manage sending domains, templates, API keys, and sub-accounts. Use when the agent needs to send emails via Mailtarget (mailtarget.co), manage email templates, configure sending domains, or handle any email infrastructure task. Supports HTML emails, attachments, click/open tracking, template-based sends with substitution data, CC/BCC, replies, and custom headers."
description_ar: "إرسال رسائل البريد الإلكتروني المعاملاتية والتسويقية عبر Mailtarget API. إدارة نطاقات الإرسال والقوالب ومفاتيح API والحسابات الفرعية. يُستخدم عندما يحتاج الوكيل إلى إرسال بريد إلكتروني عبر Mailtarget (mailtarget.co)، أو إدارة قوالب البريد، أو تهيئة نطاقات الإرسال، أو التعامل مع أي مهام بنية تحتية للبريد. يدعم رسائل HTML، والمرفقات، وتتبع النقر/الفتح، والإرسال القائم على القوالب مع بيانات الاستبدال، وCC/BCC، والردود، والترويسات المخصصة."
description_ms: "Hantar e-mel transaksi dan pemasaran melalui API Mailtarget. Urus domain penghantaran, templat, kunci API dan sub-akaun. Gunakan apabila ejen perlu menghantar e-mel melalui Mailtarget (mailtarget.co), mengurus templat e-mel, mengkonfigurasi domain penghantaran atau mengendalikan sebarang tugasan infrastruktur e-mel. Menyokong e-mel HTML, lampiran, penjejakan klik/buka, penghantaran berasaskan templat dengan data penggantian, CC/BCC, balasan dan pengepala tersuai."
description_vi: "Gửi email giao dịch và tiếp thị thông qua Mailtarget API. Quản lý tên miền gửi, mẫu, khóa API và tài khoản phụ. Sử dụng khi tác nhân cần gửi email qua Mailtarget (mailtarget.co), quản lý mẫu email, cấu hình tên miền gửi hoặc xử lý bất kỳ tác vụ hạ tầng email nào. Hỗ trợ email HTML, tệp đính kèm, theo dõi nhấp/mở, gửi dựa trên mẫu với dữ liệu thay thế, CC/BCC, trả lời và tiêu đề tùy chỉnh."

---

# Mailtarget Email

Send emails and manage email infrastructure via the [Mailtarget](https://mailtarget.co) API.

## Setup

Set the `MAILTARGET_API_KEY` environment variable with your Mailtarget API key.

Get your API key from the [Mailtarget dashboard](https://app.mailtarget.co) → Settings → API Keys.

## Sending Email

Use `curl` or any HTTP client. All requests go to `https://transmission.mailtarget.co/v1` with `Authorization: Bearer $MAILTARGET_API_KEY`.

### Simple send

```bash
curl -X POST https://transmission.mailtarget.co/v1/layang/transmissions \
  -H "Authorization: Bearer $MAILTARGET_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "to": [{"email": "recipient@example.com", "name": "Recipient"}],
    "from": {"email": "noreply@yourdomain.com", "name": "Your App"},
    "subject": "Hello from Mailtarget",
    "bodyHtml": "<h1>Hello!</h1><p>This is a test email.</p>",
    "bodyText": "Hello! This is a test email."
  }'
```

A successful response returns `{"message": "Transmission received", "transmissionId": "..."}`.

### Template-based send

Use `templateId` with `substitutionData` instead of bodyHtml/bodyText:

```json
{
  "to": [{"email": "user@example.com", "name": "User"}],
  "from": {"email": "noreply@yourdomain.com", "name": "Your App"},
  "subject": "Welcome, {{name}}!",
  "templateId": "welcome-template",
  "substitutionData": {"name": "User", "company": "Acme"}
}
```

### Tracking options

Control click and open tracking per transmission:

```json
{
  "optionsAttributes": {
    "clickTracking": true,
    "openTracking": true,
    "transactional": true
  }
}
```

Set `transactional: true` for transactional emails (password resets, receipts) to bypass unsubscribe preferences.

### Attachments

Include base64-encoded attachments:

```json
{
  "attachments": [{
    "filename": "report.pdf",
    "mimeType": "application/pdf",
    "value": "<base64-encoded-content>"
  }]
}
```

## Managing Templates

- List: `GET /template?page=1&size=10&search=keyword`
- Create: `POST /template` with `{"id": "slug", "name": "Display Name", "html": "<html>..."}`

## Managing Sending Domains

- List: `GET /domain/sending`
- Create: `POST /domain/sending` with `{"domain": "example.com"}`
- Verify: `PUT /domain/sending/{id}/verify-txt`
- Check SPF: `GET /domain/sending/{id}/spf-suggestion`

## Autonomous Domain Setup (with cloudflare-dns skill)

When paired with the `cloudflare-dns` skill, the agent can set up a sending domain end-to-end with zero manual DNS editing:

1. Create sending domain: `POST /domain/sending` with `{"domain": "example.com"}`
2. Read required DNS records from the response: `spfHostname`, `spfValue`, `dkimHostname`, `dkimValue`, `cnameHostname`, `cnameValue`
3. Add SPF TXT record in Cloudflare using `spfHostname` and `spfValue`
4. Add DKIM TXT record in Cloudflare using `dkimHostname` and `dkimValue`
5. Add CNAME record in Cloudflare using `cnameHostname` and `cnameValue` (set `proxied: false`)
6. Verify domain: `PUT /domain/sending/{id}/verify-txt`
7. Confirm status via `GET /domain/sending/{id}` — check `spfVerified`, `dkimVerified`, `cnameVerified`

Install the companion skill: `clawhub install cloudflare-dns`

## Getting Started

New to Mailtarget + OpenClaw? See [references/getting-started.md](references/getting-started.md) for a 5-minute setup guide.

## Full API Reference

See [references/api.md](references/api.md) for complete endpoint documentation including API key management, sub-accounts, and permissions.
