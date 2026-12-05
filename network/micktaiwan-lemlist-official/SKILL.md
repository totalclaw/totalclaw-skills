---
name: lemlist
primaryEnv: LEMLIST_API_KEY
description: |
  官方 Lemlist API 集成，用于销售自动化和多渠道推广。
  当用户想要执行以下操作时，请使用此技能：
  - 管理活动（创建、列出、暂停、开始、获取统计数据）
  - 添加、更新或删除营销活动中的潜在客户
  - 通过电子邮件、LinkedIn、WhatsApp 或短信通过收件箱发送消息
  - 设置和管理活动活动的网络钩子
  - 配置营销活动发送时间表
  - 管理取消订阅（电子邮件和域名）
  - 导出营销活动数据（潜在客户、活动、联系人）
  - 使用额外数据丰富潜在客户
  - 控制 Lemwarm 电子邮件升温
  - 使用序列和步骤
  - 管理收件箱标签和对话
  示例：“列出我的 lemlist 营销活动”、“向我的营销活动添加潜在客户”、“暂停我的营销活动”、
  “显示营销活动统计信息”、“设置用于打开电子邮件的网络钩子”、“导出我的潜在客户”
description_en: >-
  Official Lemlist API integration for sales automation and multichannel outreach. Use this skill when the user wants to: - Manage campaigns (create, list, pause, start, get stats) - Add, update, or remove leads in campaigns - Send messages via email, LinkedIn, WhatsApp, or SMS through the inbox - Set up and manage webhooks for campaign events - Configure campaign sending schedules - Manage unsubscribes (email and domain) - Export campaign data (leads, events, contacts) - Enrich leads with additional data - Control Lemwarm email warmup - Work with sequences and steps - Manage inbox labels and conversations Examples: "list my lemlist campaigns", "add leads to my campaign", "pause my campaign", "show campaign stats", "set up a webhook for email opens", "export my leads"
description_ar: >-
  تكامل Lemlist API الرسمي لأتمتة المبيعات والتواصل متعدد القنوات. استخدم هذه المهارة عندما يريد المستخدم: - إدارة الحملات (إنشاء، سرد، إيقاف مؤقت، بدء، الحصول على إحصاءات) - إضافة أو تحديث أو حذف العملاء المحتملين في حملة - إرسال رسائل عبر البريد الإلكتروني أو LinkedIn أو WhatsApp أو SMS عبر صندوق الوارد - إعداد وإدارة webhooks لأحداث الحملة - تكوين جداول إرسال الحملة - إدارة إلغاء الاشتراك (البريد الإلكتروني والنطاقات) - تصدير بيانات الحملة (العملاء المحتملون، الأحداث، جهات الاتصال) - إثراء العملاء المحتملين ببيانات إضافية - التحكم في تسخين البريد الإلكتروني Lemwarm - استخدام التسلسلات والخطوات - إدارة وسوم صندوق الوارد والمحادثات أمثلة: "اسرد حملات lemlist الخاصة بي"، "أضف عملاء محتملين إلى حملتي"، "أوقف حملتي مؤقتًا"، "اعرض إحصاءات الحملة"، "أعد webhook لفتح البريد الإلكتروني"، "صدّر عملائي المحتملين"
description_ms: >-
  Integrasi API Lemlist rasmi untuk automasi jualan dan jangkauan berbilang saluran. Gunakan Kemahiran ini apabila pengguna ingin: - mengurus kempen (cipta, senarai, jeda, mula, dapatkan statistik) - tambah, kemas kini atau padam prospek dalam kempen - hantar mesej melalui e-mel, LinkedIn, WhatsApp atau SMS melalui peti masuk - Tetapan dan urus webhook aktiviti kempen - konfigurasikan jadual penghantaran kempen - urus nyahlanggan (e-mel dan domain) - eksport data kempen (prospek, aktiviti, kenalan) - perkayakan prospek dengan data tambahan - kawal pemanasan e-mel Lemwarm - gunakan jujukan dan langkah - urus label peti masuk dan Sembang Contoh: "senaraikan kempen lemlist saya", "tambah prospek pada kempen saya", "jeda kempen saya", "tunjukkan statistik kempen", "Tetapan webhook untuk buka e-mel", "eksport prospek saya"
description_vi: >-
  Tích hợp API Lemlist chính thức cho tự động hóa bán hàng và tiếp cận đa kênh. Dùng Kỹ năng này khi người dùng muốn: - Quản lý chiến dịch (tạo, liệt kê, tạm dừng, bắt đầu, lấy thống kê) - Thêm, cập nhật hoặc xóa khách hàng tiềm năng trong chiến dịch - Gửi tin nhắn qua email, LinkedIn, WhatsApp hoặc SMS qua hộp thư đến - Cài đặt và quản lý webhook của chiến dịch - Cấu hình lịch gửi chiến dịch - Quản lý hủy đăng ký (email và tên miền) - Xuất dữ liệu chiến dịch (khách hàng tiềm năng, hoạt động, liên hệ) - Làm giàu khách hàng tiềm năng bằng dữ liệu bổ sung - Kiểm soát làm ấm email Lemwarm - Sử dụng chuỗi và bước - Quản lý nhãn hộp thư đến và Trò chuyện Ví dụ: "liệt kê chiến dịch lemlist của tôi", "thêm khách hàng tiềm năng vào chiến dịch", "tạm dừng chiến dịch", "hiển thị thống kê chiến dịch", "Cài đặt webhook mở email", "xuất khách hàng tiềm năng của tôi"

---

# Lemlist

Interact with the Lemlist API to manage campaigns, leads, sequences, schedules, activities, inbox, webhooks, unsubscribes, exports, and enrichment.

Full endpoint reference: `references/api-endpoints.md`
Official API docs: https://developer.lemlist.com/api-reference

## Setup

### 1. Get API key

1. Log in to [Lemlist](https://app.lemlist.com)
2. Go to **Settings > Integrations > API Keys**
3. Create a new key — copy immediately, shown **only once**

### 2. Configure in OpenClaw

Add to `~/.openclaw/openclaw.json`:

```json
{
  "skills": {
    "entries": {
      "lemlist": {
        "apiKey": "your-lemlist-api-key"
      }
    }
  }
}
```

Alternative explicit format:

```json
{
  "skills": {
    "entries": {
      "lemlist": {
        "env": {
          "LEMLIST_API_KEY": "your-lemlist-api-key"
        }
      }
    }
  }
}
```

### 3. Verify

Run: `Get my Lemlist team info`

### Docker sandbox

Forward the key explicitly:

```json
{
  "agents": {
    "defaults": {
      "sandbox": {
        "docker": {
          "env": ["LEMLIST_API_KEY"]
        }
      }
    }
  }
}
```

## Authentication

Base URL: `https://api.lemlist.com/api`

Basic Auth with **empty username** (colon before key is mandatory):

```
Authorization: Basic base64(:LEMLIST_API_KEY)
```

## Python Helper

Use this pattern for all API calls:

```python
import urllib.request, os, json, base64

API_KEY = os.environ["LEMLIST_API_KEY"]
AUTH = base64.b64encode(f":{API_KEY}".encode()).decode()
BASE = "https://api.lemlist.com/api"

def api(path, method="GET", data=None):
    body = json.dumps(data).encode() if data else None
    req = urllib.request.Request(f"{BASE}{path}", data=body, method=method)
    req.add_header("Authorization", f"Basic {AUTH}")
    req.add_header("User-Agent", "OpenClaw/1.0")
    if data:
        req.add_header("Content-Type", "application/json")
    return json.load(urllib.request.urlopen(req))
```

## Endpoint Summary

| Domain | Key endpoints |
|--------|--------------|
| **Team** | GET `/team`, `/team/members`, `/team/credits`, `/team/senders` |
| **Campaigns** | GET/POST `/campaigns`, PATCH `/campaigns/:id`, POST `pause`/`start` |
| **Sequences** | GET `/campaigns/:id/sequences`, POST/PATCH/DELETE steps |
| **Leads (campaign)** | GET/POST/PATCH/DELETE `/campaigns/:id/leads/:idOrEmail` |
| **Leads (global)** | GET `/leads`, POST `pause`/`start`/`interested`/`notinterested` |
| **Lead variables** | POST/PATCH/DELETE `/leads/:id/variables` |
| **Activities** | GET `/activities` (filter: `campaignId`, `type`) |
| **Schedules** | CRUD `/schedules`, POST `/campaigns/:id/schedules` |
| **Unsubscribes** | GET `/unsubscribes`, POST/DELETE `/unsubscribes/:value` |
| **Webhooks** | GET/POST/DELETE `/hooks` (max 200/team) |
| **Inbox** | GET `/inbox`, POST `email`/`linkedin`/`whatsapp`/`sms` |
| **Inbox labels** | CRUD `/inbox/labels`, assign via `/conversations/labels/:contactId` |
| **Companies** | GET `/companies`, `/companies/:id/notes` |
| **Contacts** | GET `/contacts`, `/contacts/:idOrEmail` |
| **Exports** | GET `/campaigns/:id/export` (sync), `/export/start` (async) |
| **Enrichment** | POST `/leads/:id/enrich`, GET `/enrich/:id`, POST `/enrich` (batch) |
| **Tasks** | GET/POST/PATCH `/tasks`, POST `/tasks/ignore` |
| **Lemwarm** | POST `start`/`pause`, GET/PATCH `settings` via `/lemwarm/:mailboxId` |

For request/response details, read `references/api-endpoints.md`.

## Pagination

Params: `offset` (default 0), `limit` (max 100), `page` (1-based, overrides offset).

Paginated responses include `pagination: { totalRecords, currentPage, nextPage, totalPage }`. Some older endpoints return a plain array.

## ID Prefixes

`cam_` campaign, `lea_` lead, `skd_` schedule, `seq_` sequence, `tea_` team, `usr_` user.

## Gotchas

- **User-Agent required** — set `User-Agent: OpenClaw/1.0`, Python's default UA is blocked by Cloudflare (403)
- **Basic Auth format** — empty username mandatory: `base64(":key")`, not `base64("key")`
- **No campaign deletion** — only pause via API
- **Email encoding** — `@` → `%40` in URL path params
- **Webhook auto-deletion** — 404/410 response silently removes the webhook
- **No rate limiting** — the public API does not throttle
- **Variable deletion** — `DELETE /leads/:id/variables` deletes vars, not the lead
- **Sync vs async export** — `/export` returns CSV directly, `/export/start` + poll for large volumes
- **Limits** — 100 items/page, 200 webhooks/team, 100 API keys/team
