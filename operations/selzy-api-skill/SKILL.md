---
name: selzy
description: |
  通过 Selzy API 创建和发送电子邮件营销活动。
  管理联系人、细分、模板。安排活动，
  运行 A/B 测试并分析性能（打开、点击、弹跳）。
  将自然语言请求转化为完整的电子邮件活动。
  **v2.1 — 修复了严重错误：** 活动现在需要显式 list_id 验证。
  如果没有 list_id，Selzy 仅发送给 1 个联系人。始终首先调用 getLists。
description_en: "Create and send email marketing campaigns via Selzy API. Manage contacts, segments, templates. Schedule campaigns, run A/B tests and analyze performance (opens, clicks, bounces). Turn natural language requests into complete email campaigns. **v2.1 — Critical bug fixed:** campaigns now require explicit list_id validation. Without a list_id, Selzy sends to only 1 contact. Always call getLists first."
description_ar: "إنشاء حملات التسويق عبر البريد الإلكتروني وإرسالها عبر Selzy API. إدارة جهات الاتصال والشرائح والقوالب. جدولة الحملات، وتشغيل اختبارات A/B، وتحليل الأداء (الفتح، والنقر، والارتداد). تحويل طلبات اللغة الطبيعية إلى حملات بريد إلكتروني كاملة. **v2.1 — إصلاح خطأ حرج:** تتطلب الحملات الآن تحققًا صريحًا من list_id. بدون list_id، يرسل Selzy إلى جهة اتصال واحدة فقط. استدعِ getLists أولًا دائمًا."
description_ms: "Cipta dan hantar kempen pemasaran e-mel melalui Selzy API. Urus kenalan, segmen, templat. Jadualkan kempen, jalankan ujian A/B dan analisis prestasi (buka, klik, lantunan). Tukar permintaan bahasa semula jadi kepada kempen e-mel lengkap. **v2.1 — pepijat kritikal dibetulkan:** kempen kini memerlukan pengesahan list_id secara eksplisit. Tanpa list_id, Selzy hanya menghantar kepada 1 kenalan. Sentiasa panggil getLists terlebih dahulu."
description_vi: "Tạo và gửi chiến dịch email marketing qua Selzy API. Quản lý liên hệ, phân khúc, mẫu. Lên lịch chiến dịch, chạy thử nghiệm A/B và phân tích hiệu suất (mở, nhấp, trả lại). Chuyển yêu cầu ngôn ngữ tự nhiên thành chiến dịch email hoàn chỉnh. **v2.1 — Đã sửa lỗi nghiêm trọng:** chiến dịch giờ cần xác thực list_id rõ ràng. Nếu không có list_id, Selzy chỉ gửi cho 1 liên hệ. Luôn gọi getLists trước."
metadata:
  openclaw:
    emoji: "✉️"
    requires:
      env:
        - SELZY_API_KEY
    primaryEnv: SELZY_API_KEY
  version: "2.3"
  lastUpdated: "2026-02-26"
  changelog:
    - "2.3: HARD LIMIT changed to 1 campaign per HOUR (was 1/min) after 35-campaign ban incident"
    - "2.2: Added RATE LIMIT WARNING — max 1 campaign per minute, batch sends forbidden"
    - "2.2: Documented account ban risk: 35 campaigns in few minutes triggered block"
    - "2.1: Added CRITICAL WARNING section about list_id requirement"
    - "2.1: Added SAFETY CHECKLIST for all campaign sends"
    - "2.1: Added real-world bug fix example (1 vs 4 recipients)"
    - "2.1: Updated all workflows to verify contact count before sending"
---

# Selzy Email Marketing API — Complete Guide

Selzy is an email marketing platform with a REST API for managing contacts, creating campaigns, and analyzing performance. This skill lets you run your entire email marketing from an AI assistant.

---

## 🚨 CRITICAL WARNING — Read Before Using

### ⚠️ Common Pitfall: Campaigns Sent to Wrong Recipients

**Problem:** If you create a campaign without explicitly specifying `list_id`, Selzy will send to **ONLY 1 contact** (default behavior), not your entire list.

**Solution:** ALWAYS follow this workflow:
1. Call `getLists` → get the correct `list_id` AND verify contact count
2. Pass `list_id` to `createEmailMessage` (REQUIRED parameter)
3. Verify recipient count matches expectations BEFORE calling `createCampaign`
4. Get explicit user confirmation before sending

**This affects ALL users.** The fix is in the workflow, not the API.

---

### 🚫 RATE LIMIT WARNING — Account Ban Risk

**REAL INCIDENT (2026-02-25):** User sent **35 email campaigns in a few minutes** using `createCampaign`. Selzy blocked the account for suspicious bulk activity.

**Official Selzy API Rate Limits** (from https://selzy.com/en/support/api/common/selzy-api-limits/):

| Endpoint / Action | Limit |
|-------------------|-------|
| **General API** | 1200 requests / 60 seconds (per API key or IP) |
| **checkEmail method** | 300 requests / 60 seconds |
| **subscribe method** | Limited (exact value not published) |
| **sendEmail method** | 1,000 emails/day default for new users (auto-increases) |
| **sendSms method** | 150 numbers per call |
| **getCampaigns method** | 10,000 campaigns per response |
| **getMessages limit** | 100 records per request (default 50) |
| **importContacts timeout** | 30 seconds per call |

**⚠️ CRITICAL: Campaign Creation Rate (UNPUBLISHED but ENFORCED)**

While general API allows 1200 req/min, **creating campaigns (`createCampaign`) has additional fraud detection**:
- **MAX 1 campaign creation per HOUR** (strict limit after ban incident)
- **Burst of 35 campaigns in <5 min = instant account block** (real incident 2026-02-25)
- Selzy's fraud system flags rapid campaign creation as suspicious bulk activity

**Why the discrepancy?**
- 1200 req/min is for **read operations** (getLists, getCampaigns, stats)
- **Write operations** (createCampaign, importContacts) have stricter anti-abuse limits
- No official documentation on campaign creation rate — enforced heuristically

**Symptoms of Rate Limit Violation:**
- API returns `count=0` for all campaigns (even valid ones)
- Campaigns stuck in `scheduled` status but never send
- Account flagged for manual review

**Recovery:**
1. **STOP all campaign creation immediately**
2. Wait 24-48 hours for automatic unblock OR contact Selzy support
3. Request manual review + explain it was automation error
4. When unblocked: implement rate limiting (**1 campaign / hour MAX**)

**Prevention:**
- **Wait 1 HOUR between `createCampaign` calls** — this is now the hard limit
- For batch sends: create max 1 campaign per hour, spread across days
- Monitor API responses: `count=0` across multiple campaigns = RED FLAG
- **NEVER automate bulk campaign creation without rate limiting**
- Remember: 1200 req/min is for READ operations, not campaign creation

**If you need to send to multiple segments:**
```
1. Create all email messages first (no rate limit on createEmailMessage)
2. Schedule campaigns across multiple days (1 per hour max)
3. OR: use single campaign with segmented list (preferred)
4. Use cron jobs with hourly spacing for automated sends
```

**This is now MANDATORY:** Any automation creating >1 campaign per hour will risk permanent ban. **1 campaign per hour = HARD LIMIT.**

---

### 📊 Official Selzy API Limits Summary

| Operation | Limit | Notes |
|-----------|-------|-------|
| General API calls | 1200 / min | Per API key or IP |
| checkEmail | 300 / min | Email validation |
| sendEmail (transactional) | 1000 / day | New users, auto-increases |
| sendSms | 150 / call | Max numbers per request |
| getCampaigns | 10,000 / response | Pagination needed for more |
| getMessages | 100 / request | Default 50 |
| importContacts | 30s timeout | Per call |
| **createCampaign** | **1 / hour** | **Unpublished, HARD LIMIT after ban incident** |

**Source:** https://selzy.com/en/support/api/common/selzy-api-limits/

---

## 🔐 Authentication

All requests require the `SELZY_API_KEY` environment variable. Pass it as the `api_key` parameter.

**Base URL:** `https://api.selzy.com/en/api`

**Important:** All methods use `GET` with query parameters (Selzy API uses GET for all endpoints). URL-encode parameter values when needed.

## General Request Pattern

```bash
curl "https://api.selzy.com/en/api/{METHOD}?format=json&api_key=$SELZY_API_KEY&{params}"
```

**Response Format:**
- Success: `{"result": {...}}` or `{"result": [...]}`
- Error: `{"error": "message", "code": "error_code"}`

---

## 📋 1. Contact Lists

### 1.1 Get Lists — `getLists`

Retrieve all contact lists.

```bash
curl "https://api.selzy.com/en/api/getLists?format=json&api_key=$SELZY_API_KEY"
```

**Response:**
```json
{
  "result": [
    {"id": 1, "title": "Newsletter subscribers", "count": 15420, "active_contacts": 14800}
  ]
}
```

### 1.2 Create List — `createList`

Create a new contact list.

```bash
curl "https://api.selzy.com/en/api/createList?format=json&api_key=$SELZY_API_KEY&title=VIP%20Customers"
```

**Response:** `{"result": {"id": 12345}}`

### 1.3 Get List Details — `getList`

Get detailed info about a specific list.

```bash
curl "https://api.selzy.com/en/api/getList?format=json&api_key=$SELZY_API_KEY&list_id=12345"
```

---

## 👥 2. Contact Management

### 2.1 Import Contacts — `importContacts`

Bulk import contacts into a list.

```bash
curl "https://api.selzy.com/en/api/importContacts?format=json&api_key=$SELZY_API_KEY&field_names[]=email&field_names[]=Name&data[][]=john@example.com&data[][]=John&data[][]=jane@example.com&data[][]=Jane&list_ids=12345&overwrite=2"
```

| Parameter | Description |
|-----------|-------------|
| `field_names[]` | Column names: email (required), Name, phone, etc. |
| `data[][]` | Contact data rows (flat array, fills row by row) |
| `list_ids` | Comma-separated list IDs to add contacts to |
| `overwrite` | 0=skip existing, 1=overwrite all, 2=overwrite empty only |

### 2.2 Subscribe — `subscribe`

Add a single contact with opt-in control.

```bash
curl "https://api.selzy.com/en/api/subscribe?format=json&api_key=$SELZY_API_KEY&list_ids=12345&fields[email]=user@example.com&fields[Name]=Alice&double_optin=3"
```

**double_optin values:**
- `0` = no confirmation
- `3` = send confirmation email
- `4` = already confirmed (force subscribe)

### 2.3 Exclude Contact — `exclude`

Unsubscribe/remove a contact.

```bash
curl "https://api.selzy.com/en/api/exclude?format=json&api_key=$SELZY_API_KEY&contact_type=email&contact=user@example.com"
```

### 2.4 Get Contact — `getContact`

Get contact details by email.

```bash
curl "https://api.selzy.com/en/api/getContact?format=json&api_key=$SELZY_API_KEY&email=user@example.com"
```

### 2.5 Create Custom Field — `createField`

Add a custom field for contacts.

```bash
curl "https://api.selzy.com/en/api/createField?format=json&api_key=$SELZY_API_KEY&field_name=Company&field_type=text"
```

**field_type options:** `text`, `number`, `date`, `boolean`

---

## 📧 3. Email Messages (Templates)

### 3.1 Create Email Message — `createEmailMessage`

⚠️ **CRITICAL: `list_id` is REQUIRED** ⚠️

**Without `list_id`, Selzy will send to ONLY 1 contact (default behavior).** This is a common pitfall that causes campaigns to be sent to wrong recipients.

**ALWAYS call `getLists` first to get the correct `list_id` and verify contact count BEFORE creating a message.**

Create an email template for campaigns.

```bash
curl "https://api.selzy.com/en/api/createEmailMessage?format=json&api_key=$SELZY_API_KEY&sender_name=My%20Store&sender_email=news@yourdomain.com&subject=Summer%20Sale%20🔥&body=<h1>Hello!</h1><p>Check%20out%20our%20deals</p>&list_id=12345"
```

| Parameter | Required | Description |
|-----------|----------|-------------|
| `sender_name` | Yes | From name |
| `sender_email` | Yes | From email (must be verified domain) |
| `subject` | Yes | Email subject line |
| `body` | Yes | HTML content (URL-encoded) |
| `list_id` | **YES — CRITICAL** | **Target list ID. MUST be obtained from `getLists`. Without this, campaign sends to 1 contact only!** |
| `lang` | No | Language code (en, ru, es, etc.) |
| `text_body` | No | Plain text version for fallback |
| `tag` | No | Campaign tag for filtering/analytics |

**Response:** `{"result": {"message_id": 67890}}`

### 3.2 Update Email Message — `updateEmailMessage`

Modify an existing email template.

```bash
curl "https://api.selzy.com/en/api/updateEmailMessage?format=json&api_key=$SELZY_API_KEY&id=67890&subject=Updated%20Subject"
```

### 3.3 Get Message — `getMessage`

Get email template details.

```bash
curl "https://api.selzy.com/en/api/getMessage?format=json&api_key=$SELZY_API_KEY&id=67890"
```

### 3.4 List Messages — `listMessages`

List all email templates with date filter.

```bash
curl "https://api.selzy.com/en/api/listMessages?format=json&api_key=$SELZY_API_KEY&date_from=2026-01-01&date_to=2026-02-01"
```

### 3.5 Create Email Template — `createEmailTemplate`

Create a reusable template (separate from messages).

```bash
curl "https://api.selzy.com/en/api/createEmailTemplate?format=json&api_key=$SELZY_API_KEY&name=Welcome%20Series&subject=Welcome!&body=<h1>Welcome {{Name}}!</h1>"
```

### 3.6 Get Template — `getTemplate`

Get template details.

```bash
curl "https://api.selzy.com/en/api/getTemplate?format=json&api_key=$SELZY_API_KEY&template_id=12345"
```

---

## 🚀 4. Campaigns

### 4.1 Create Campaign — `createCampaign`

Create and schedule a campaign.

```bash
curl "https://api.selzy.com/en/api/createCampaign?format=json&api_key=$SELZY_API_KEY&message_id=67890&start_time=2026-02-10%2010:00:00&timezone=Europe/Moscow&track_read=1&track_links=1"
```

| Parameter | Required | Description |
|-----------|----------|-------------|
| `message_id` | Yes | Email message ID from createEmailMessage |
| `start_time` | No | Schedule time (YYYY-MM-DD HH:MM:SS). Omit for immediate send |
| `timezone` | No | Timezone for scheduled send (e.g., Europe/Belgrade) |
| `track_read` | No | Track opens (1=yes, 0=no) |
| `track_links` | No | Track clicks (1=yes, 0=no) |

**Response:** `{"result": {"campaign_id": 11111}}`

### 4.2 Cancel Campaign — `cancelCampaign`

Cancel a scheduled campaign before it sends.

```bash
curl "https://api.selzy.com/en/api/cancelCampaign?format=json&api_key=$SELZY_API_KEY&campaign_id=11111"
```

### 4.3 Get Campaign Status — `getCampaignStatus`

Check campaign status and progress.

```bash
curl "https://api.selzy.com/en/api/getCampaignStatus?format=json&api_key=$SELZY_API_KEY&campaign_id=11111"
```

**Status values:** `draft`, `scheduled`, `sending`, `analysed`, `canceled`

### 4.4 Get Campaigns — `getCampaigns`

List recent campaigns with optional date filter.

```bash
curl "https://api.selzy.com/en/api/getCampaigns?format=json&api_key=$SELZY_API_KEY&from=2026-01-01&to=2026-02-24"
```

**Date format:** `YYYY-MM-DD HH:MM:SS` or `YYYY-MM-DD`

---

## 📊 5. Campaign Statistics

### 5.1 Get Campaign Stats — `getCampaignCommonStats`

Get comprehensive statistics for a campaign.

```bash
curl "https://api.selzy.com/en/api/getCampaignCommonStats?format=json&api_key=$SELZY_API_KEY&campaign_id=11111"
```

**Response:**
```json
{
  "result": {
    "total": 15000,
    "sent": 14800,
    "delivered": 14500,
    "read_unique": 4200,
    "read_all": 5100,
    "clicked_unique": 890,
    "clicked_all": 1200,
    "unsubscribed": 12,
    "spam": 3
  }
}
```

**Metrics to calculate:**
- **Open Rate** = `(read_unique / delivered) × 100`
- **Click Rate** = `(clicked_unique / delivered) × 100`
- **Bounce Rate** = `((sent - delivered) / sent) × 100`
- **Unsubscribe Rate** = `(unsubscribed / delivered) × 100`
- **Spam Rate** = `(spam / delivered) × 100`

---

## 📮 6. Senders

### 6.1 Get Sender Emails — `getSenderEmails`

List all verified sender emails.

```bash
curl "https://api.selzy.com/en/api/getSenderEmails?format=json&api_key=$SELZY_API_KEY"
```

**Response:**
```json
{
  "result": [
    {
      "id": 8526648,
      "email": "news@yourdomain.com",
      "name": "Your Store",
      "isVerified": true,
      "dkimStatus": "verified",
      "isFreeDomain": false
    }
  ]
}
```

**Note:** `sender_email` in campaigns must be from this verified list.

---

## 🎯 Instructions for the Agent

### Critical Rules

#### 🚨 SAFETY CHECKLIST (Before Any Campaign Send)

**MANDATORY — verify ALL before proceeding:**
- [ ] `getLists` called → have explicit `list_id`
- [ ] Contact count verified → matches expected recipients
- [ ] If count = 0 or count != expected → **STOP and alert user**
- [ ] `createEmailMessage` includes `list_id` parameter
- [ ] User confirmed: list name, count, subject, send time
- [ ] Explicit "send" or "confirm" received from user
- [ ] **RATE LIMIT CHECK:** Last campaign created >1 HOUR ago (HARD LIMIT)
- [ ] **BATCH WARNING:** If creating >1 campaign per hour = ACCOUNT BAN RISK

**If ANY check fails → DO NOT SEND, ask user first.**

**CRITICAL: Creating 35 campaigns in a few minutes = ACCOUNT BAN. MAX 1 campaign per HOUR.**

---

1. **NEVER send a campaign without explicit user confirmation.** Always show:
   - Recipient list name and count (**VERIFY this matches expectations**)
   - Subject line
   - Body summary (first 100 chars)
   - Send time (immediate or scheduled)
   - **list_id being used**

2. **For new campaigns, follow this workflow (MANDATORY):**
   ```
   1. getLists → GET list_id AND count of contacts
   2. VERIFY: count >= expected recipients (if count=0, STOP and ask)
   3. createEmailMessage → MUST include list_id parameter + confirm subject + content
   4. RATE LIMIT CHECK: If created campaign in last 60s, WAIT before proceeding
   5. createCampaign → confirm timing + recipient count
   6. WAIT for explicit "send" or "confirm" from user
   ```

   **⚠️ BATCH SENDS:** If creating multiple campaigns (e.g., for different segments):
   - Create all `createEmailMessage` calls first (no rate limit)
   - Queue `createCampaign` calls with **1 HOUR delays** between each (HARD LIMIT)
   - **NEVER** create >1 campaign per hour — instant ban risk
   - Real incident: 35 campaigns in few minutes = account blocked
   - Use cron jobs to space campaigns across days if needed

3. **CRITICAL: list_id is REQUIRED**
   - NEVER create email message without explicit list_id
   - ALWAYS verify contact count matches expectations before sending
   - If list_id is missing or count is wrong → STOP and alert user

4. **For statistics requests:**
   - Always calculate rates as percentages
   - Compare to industry benchmarks if asked (avg: 20% open, 2.5% click)
   - Highlight trends (up/down vs previous campaigns)

4. **Handle errors gracefully:**
   - Explain what went wrong in plain language
   - Suggest specific fixes
   - Retry once for rate limiting (add 1s delay)

5. **Security reminders:**
   - Never log or display the full API key
   - Remind users that sender_email must be verified
   - Warn about GDPR/compliance for contact imports

### Common Workflows

#### "Create a campaign for my VIP customers"
```
1. getLists → find VIP list, confirm count (MUST match expected recipients)
2. If count is wrong → STOP and alert user (DO NOT proceed)
3. Ask: subject, content type (promo/newsletter/event)
4. createEmailMessage → MUST include list_id parameter, show preview
5. createCampaign (omit start_time for immediate)
6. ⚠️ WAIT for "send it" or "confirm" before considering it done
7. Report: campaign_id, status, recipient count (verify matches step 1)
```

#### "How did my last campaign perform?"
```
1. getCampaigns (last 7 days) → get latest campaign_id
2. getCampaignCommonStats → get metrics
3. Calculate: open rate, click rate, bounce rate, unsubscribe rate
4. Present as: "X% opened, Y% clicked, Z% bounced"
5. Optional: compare to industry avg or previous campaign
```

#### "Add new subscribers to my newsletter"
```
1. getLists → find newsletter list
2. Confirm: list name, number of contacts to add
3. importContacts (bulk) OR subscribe (single)
4. Report: success count, skipped count, errors
```

#### "Show my contact lists"
```
1. getLists → retrieve all
2. Present table: Name | Total | Active | Created
3. Offer: "Want to create a new list or add contacts?"
```

#### "Schedule a webinar invitation"
```
1. getLists → confirm audience (GET list_id + count)
2. VERIFY count matches expected recipients
3. Ask: webinar details (title, date, time, link)
4. createEmailMessage with storytelling approach + list_id parameter
5. createCampaign with start_time="2026-02-25 10:00:00" timezone="Europe/Belgrade"
6. Confirm: "Scheduled for Feb 25 at 10:00 AM Belgrade time to {count} recipients"
```

---

## 📖 Real-World Bug Fix Example

### ❌ WRONG — Campaign sent to 1 person instead of 4

```bash
# Missing list_id — Selzy sends to 1 contact by default!
curl "https://api.selzy.com/en/api/createEmailMessage?format=json&api_key=$KEY&sender_name=My+Store&sender_email=me@example.com&subject=Sale&body=<h1>Sale!</h1>"
```

**Result:** Campaign #327590492 sent to 1 recipient instead of 4 contacts in list.

### ✅ CORRECT — Always include list_id

```bash
# Step 1: Get lists and verify count
curl "https://api.selzy.com/en/api/getLists?format=json&api_key=$KEY"
# Response: [{"id": 12345, "title": "My first list", "count": 4}]

# Step 2: Create message WITH list_id
curl "https://api.selzy.com/en/api/createEmailMessage?format=json&api_key=$KEY&sender_name=My+Store&sender_email=me@example.com&subject=Sale&body=<h1>Sale!</h1>&list_id=12345"
# Response: {"result": {"message_id": 67890}}

# Step 3: Create campaign
curl "https://api.selzy.com/en/api/createCampaign?format=json&api_key=$KEY&message_id=67890"
# Response: {"result": {"campaign_id": 11111}}

# Result: Campaign sent to ALL 4 contacts ✅
```

---

## ⚠️ API Error Handling

| Error Response | Meaning | Fix |
|----------------|---------|-----|
| `"error": "Incorrect API key"` | Wrong/missing API key | Check SELZY_API_KEY in config |
| `"error": "Access denied"` | Insufficient permissions | Verify API key has correct scope |
| `"error": "Not found"` | Resource doesn't exist | Check ID (campaign_id, message_id, list_id) |
| `"error": "Bad date-time literal"` | Wrong date format | Use `YYYY-MM-DD HH:MM:SS` |
| HTTP 429 | Rate limited | Wait 1-2 seconds, retry once |
| `"error": "Sender not verified"` | Email not in verified list | Use getSenderEmails, pick verified one |

---

## 📚 Resources

- **API Reference:** https://selzy.com/en/support/api/
- **Getting Started:** https://selzy.com/en/support/
- **Sign Up:** https://selzy.com/en/registration/
- **Blog:** https://selzy.com/en/blog/

---

## 🧪 Quick Test Commands

Verify API access:
```bash
# Check connection
curl "https://api.selzy.com/en/api/getLists?format=json&api_key=YOUR_KEY"

# Check verified senders
curl "https://api.selzy.com/en/api/getSenderEmails?format=json&api_key=YOUR_KEY"

# Test campaign stats (replace ID)
curl "https://api.selzy.com/en/api/getCampaignCommonStats?format=json&api_key=YOUR_KEY&campaign_id=123456"
```

---

**Skill Version:** 2.0 (Complete)  
**Last Updated:** 2026-02-24  
**Tested Methods:** getLists, getSenderEmails, getCampaigns, getCampaignCommonStats, createEmailMessage, createCampaign, getTemplates

---

## 中文说明

# Selzy 邮件营销 API — 完整指南

Selzy 是一个邮件营销平台，提供用于管理联系人、创建营销活动和分析效果的 REST API。本技能让你能够从 AI 助手运行整个邮件营销流程。

---

## 🚨 重要警告 — 使用前必读

### ⚠️ 常见陷阱：营销活动发送给了错误的收件人

**问题：** 如果你创建营销活动时没有明确指定 `list_id`，Selzy 只会发送给**仅 1 个联系人**（默认行为），而不是你的整个列表。

**解决方案：** 始终遵循以下工作流：
1. 调用 `getLists` → 获取正确的 `list_id` 并核实联系人数量
2. 将 `list_id` 传给 `createEmailMessage`（必填参数）
3. 在调用 `createCampaign` **之前**核实收件人数量符合预期
4. 在发送前获得用户的明确确认

**这影响所有用户。** 修复在于工作流，而非 API。

---

### 🚫 速率限制警告 — 账号封禁风险

**真实事件（2026-02-25）：** 一名用户使用 `createCampaign` 在**几分钟内发送了 35 场邮件营销活动**。Selzy 因可疑的批量活动封禁了该账号。

**Selzy 官方 API 速率限制**（来自 https://selzy.com/en/support/api/common/selzy-api-limits/）：

| 端点 / 操作 | 限制 |
|-------------------|-------|
| **General API** | 1200 requests / 60 seconds (per API key or IP) |
| **checkEmail method** | 300 requests / 60 seconds |
| **subscribe method** | Limited (exact value not published) |
| **sendEmail method** | 1,000 emails/day default for new users (auto-increases) |
| **sendSms method** | 150 numbers per call |
| **getCampaigns method** | 10,000 campaigns per response |
| **getMessages limit** | 100 records per request (default 50) |
| **importContacts timeout** | 30 seconds per call |

**⚠️ 重要：营销活动创建速率（未公开但强制执行）**

虽然通用 API 允许 1200 请求/分钟，但**创建营销活动（`createCampaign`）有额外的欺诈检测**：
- **每小时最多创建 1 场营销活动**（封禁事件后的严格限制）
- **在 <5 分钟内突发 35 场营销活动 = 立即封号**（2026-02-25 的真实事件）
- Selzy 的欺诈系统会将快速创建营销活动标记为可疑批量活动

**为何存在这种差异？**
- 1200 请求/分钟针对的是**读操作**（getLists、getCampaigns、统计）
- **写操作**（createCampaign、importContacts）有更严格的反滥用限制
- 营销活动创建速率没有官方文档 — 由启发式规则强制执行

**违反速率限制的症状：**
- API 对所有营销活动返回 `count=0`（即使是有效的）
- 营销活动卡在 `scheduled` 状态但从不发送
- 账号被标记为需要人工审核

**恢复：**
1. **立即停止所有营销活动创建**
2. 等待 24-48 小时自动解封，或联系 Selzy 支持
3. 请求人工审核 + 解释这是自动化错误
4. 解封后：实施速率限制（**每小时最多 1 场营销活动**）

**预防：**
- **在两次 `createCampaign` 调用之间等待 1 小时** — 这现在是硬性限制
- 对于批量发送：每小时最多创建 1 场营销活动，分散到多天
- 监控 API 响应：多场营销活动都出现 `count=0` = 危险信号
- **切勿在没有速率限制的情况下自动化批量创建营销活动**
- 记住：1200 请求/分钟针对的是读操作，而非营销活动创建

**如果你需要发送给多个细分群体：**
```
1. Create all email messages first (no rate limit on createEmailMessage)
2. Schedule campaigns across multiple days (1 per hour max)
3. OR: use single campaign with segmented list (preferred)
4. Use cron jobs with hourly spacing for automated sends
```

**这现在是强制要求：** 任何每小时创建 >1 场营销活动的自动化都将面临永久封禁风险。**每小时 1 场营销活动 = 硬性限制。**

---

### 📊 Selzy 官方 API 限制汇总

| 操作 | 限制 | 备注 |
|-----------|-------|-------|
| General API calls | 1200 / min | Per API key or IP |
| checkEmail | 300 / min | Email validation |
| sendEmail (transactional) | 1000 / day | New users, auto-increases |
| sendSms | 150 / call | Max numbers per request |
| getCampaigns | 10,000 / response | Pagination needed for more |
| getMessages | 100 / request | Default 50 |
| importContacts | 30s timeout | Per call |
| **createCampaign** | **1 / hour** | **Unpublished, HARD LIMIT after ban incident** |

**来源：** https://selzy.com/en/support/api/common/selzy-api-limits/

---

## 🔐 身份认证

所有请求都需要 `SELZY_API_KEY` 环境变量。将其作为 `api_key` 参数传入。

**Base URL:** `https://api.selzy.com/en/api`

**重要：** 所有方法都使用带查询参数的 `GET`（Selzy API 对所有端点都使用 GET）。需要时对参数值进行 URL 编码。

## 通用请求模式

```bash
curl "https://api.selzy.com/en/api/{METHOD}?format=json&api_key=$SELZY_API_KEY&{params}"
```

**响应格式：**
- 成功：`{"result": {...}}` 或 `{"result": [...]}`
- 错误：`{"error": "message", "code": "error_code"}`

---

## 📋 1. 联系人列表

### 1.1 获取列表 — `getLists`

获取所有联系人列表。

```bash
curl "https://api.selzy.com/en/api/getLists?format=json&api_key=$SELZY_API_KEY"
```

**响应：**
```json
{
  "result": [
    {"id": 1, "title": "Newsletter subscribers", "count": 15420, "active_contacts": 14800}
  ]
}
```

### 1.2 创建列表 — `createList`

创建一个新的联系人列表。

```bash
curl "https://api.selzy.com/en/api/createList?format=json&api_key=$SELZY_API_KEY&title=VIP%20Customers"
```

**响应：** `{"result": {"id": 12345}}`

### 1.3 获取列表详情 — `getList`

获取特定列表的详细信息。

```bash
curl "https://api.selzy.com/en/api/getList?format=json&api_key=$SELZY_API_KEY&list_id=12345"
```

---

## 👥 2. 联系人管理

### 2.1 导入联系人 — `importContacts`

批量将联系人导入列表。

```bash
curl "https://api.selzy.com/en/api/importContacts?format=json&api_key=$SELZY_API_KEY&field_names[]=email&field_names[]=Name&data[][]=john@example.com&data[][]=John&data[][]=jane@example.com&data[][]=Jane&list_ids=12345&overwrite=2"
```

| 参数 | 描述 |
|-----------|-------------|
| `field_names[]` | Column names: email (required), Name, phone, etc. |
| `data[][]` | Contact data rows (flat array, fills row by row) |
| `list_ids` | Comma-separated list IDs to add contacts to |
| `overwrite` | 0=skip existing, 1=overwrite all, 2=overwrite empty only |

### 2.2 订阅 — `subscribe`

添加单个联系人并控制 opt-in。

```bash
curl "https://api.selzy.com/en/api/subscribe?format=json&api_key=$SELZY_API_KEY&list_ids=12345&fields[email]=user@example.com&fields[Name]=Alice&double_optin=3"
```

**double_optin 取值：**
- `0` = no confirmation
- `3` = send confirmation email
- `4` = already confirmed (force subscribe)

### 2.3 排除联系人 — `exclude`

退订/移除一个联系人。

```bash
curl "https://api.selzy.com/en/api/exclude?format=json&api_key=$SELZY_API_KEY&contact_type=email&contact=user@example.com"
```

### 2.4 获取联系人 — `getContact`

按邮箱获取联系人详情。

```bash
curl "https://api.selzy.com/en/api/getContact?format=json&api_key=$SELZY_API_KEY&email=user@example.com"
```

### 2.5 创建自定义字段 — `createField`

为联系人添加自定义字段。

```bash
curl "https://api.selzy.com/en/api/createField?format=json&api_key=$SELZY_API_KEY&field_name=Company&field_type=text"
```

**field_type 选项：** `text`、`number`、`date`、`boolean`

---

## 📧 3. 邮件消息（模板）

### 3.1 创建邮件消息 — `createEmailMessage`

⚠️ **重要：`list_id` 为必填项** ⚠️

**如果没有 `list_id`，Selzy 只会发送给仅 1 个联系人（默认行为）。** 这是导致营销活动发送给错误收件人的常见陷阱。

**在创建消息之前，务必先调用 `getLists` 获取正确的 `list_id` 并核实联系人数量。**

为营销活动创建一个邮件模板。

```bash
curl "https://api.selzy.com/en/api/createEmailMessage?format=json&api_key=$SELZY_API_KEY&sender_name=My%20Store&sender_email=news@yourdomain.com&subject=Summer%20Sale%20🔥&body=<h1>Hello!</h1><p>Check%20out%20our%20deals</p>&list_id=12345"
```

| 参数 | 必填 | 描述 |
|-----------|----------|-------------|
| `sender_name` | Yes | From name |
| `sender_email` | Yes | From email (must be verified domain) |
| `subject` | Yes | Email subject line |
| `body` | Yes | HTML content (URL-encoded) |
| `list_id` | **YES — CRITICAL** | **Target list ID. MUST be obtained from `getLists`. Without this, campaign sends to 1 contact only!** |
| `lang` | No | Language code (en, ru, es, etc.) |
| `text_body` | No | Plain text version for fallback |
| `tag` | No | Campaign tag for filtering/analytics |

**响应：** `{"result": {"message_id": 67890}}`

### 3.2 更新邮件消息 — `updateEmailMessage`

修改现有的邮件模板。

```bash
curl "https://api.selzy.com/en/api/updateEmailMessage?format=json&api_key=$SELZY_API_KEY&id=67890&subject=Updated%20Subject"
```

### 3.3 获取消息 — `getMessage`

获取邮件模板详情。

```bash
curl "https://api.selzy.com/en/api/getMessage?format=json&api_key=$SELZY_API_KEY&id=67890"
```

### 3.4 列出消息 — `listMessages`

按日期筛选列出所有邮件模板。

```bash
curl "https://api.selzy.com/en/api/listMessages?format=json&api_key=$SELZY_API_KEY&date_from=2026-01-01&date_to=2026-02-01"
```

### 3.5 创建邮件模板 — `createEmailTemplate`

创建一个可复用的模板（独立于消息）。

```bash
curl "https://api.selzy.com/en/api/createEmailTemplate?format=json&api_key=$SELZY_API_KEY&name=Welcome%20Series&subject=Welcome!&body=<h1>Welcome {{Name}}!</h1>"
```

### 3.6 获取模板 — `getTemplate`

获取模板详情。

```bash
curl "https://api.selzy.com/en/api/getTemplate?format=json&api_key=$SELZY_API_KEY&template_id=12345"
```

---

## 🚀 4. 营销活动

### 4.1 创建营销活动 — `createCampaign`

创建并排期一场营销活动。

```bash
curl "https://api.selzy.com/en/api/createCampaign?format=json&api_key=$SELZY_API_KEY&message_id=67890&start_time=2026-02-10%2010:00:00&timezone=Europe/Moscow&track_read=1&track_links=1"
```

| 参数 | 必填 | 描述 |
|-----------|----------|-------------|
| `message_id` | Yes | Email message ID from createEmailMessage |
| `start_time` | No | Schedule time (YYYY-MM-DD HH:MM:SS). Omit for immediate send |
| `timezone` | No | Timezone for scheduled send (e.g., Europe/Belgrade) |
| `track_read` | No | Track opens (1=yes, 0=no) |
| `track_links` | No | Track clicks (1=yes, 0=no) |

**响应：** `{"result": {"campaign_id": 11111}}`

### 4.2 取消营销活动 — `cancelCampaign`

在已排期的营销活动发送前取消它。

```bash
curl "https://api.selzy.com/en/api/cancelCampaign?format=json&api_key=$SELZY_API_KEY&campaign_id=11111"
```

### 4.3 获取营销活动状态 — `getCampaignStatus`

检查营销活动的状态和进度。

```bash
curl "https://api.selzy.com/en/api/getCampaignStatus?format=json&api_key=$SELZY_API_KEY&campaign_id=11111"
```

**状态取值：** `draft`、`scheduled`、`sending`、`analysed`、`canceled`

### 4.4 获取营销活动 — `getCampaigns`

列出近期营销活动，可选日期筛选。

```bash
curl "https://api.selzy.com/en/api/getCampaigns?format=json&api_key=$SELZY_API_KEY&from=2026-01-01&to=2026-02-24"
```

**日期格式：** `YYYY-MM-DD HH:MM:SS` 或 `YYYY-MM-DD`

---

## 📊 5. 营销活动统计

### 5.1 获取营销活动统计 — `getCampaignCommonStats`

获取一场营销活动的全面统计数据。

```bash
curl "https://api.selzy.com/en/api/getCampaignCommonStats?format=json&api_key=$SELZY_API_KEY&campaign_id=11111"
```

**响应：**
```json
{
  "result": {
    "total": 15000,
    "sent": 14800,
    "delivered": 14500,
    "read_unique": 4200,
    "read_all": 5100,
    "clicked_unique": 890,
    "clicked_all": 1200,
    "unsubscribed": 12,
    "spam": 3
  }
}
```

**需计算的指标：**
- **打开率（Open Rate）** = `(read_unique / delivered) × 100`
- **点击率（Click Rate）** = `(clicked_unique / delivered) × 100`
- **退信率（Bounce Rate）** = `((sent - delivered) / sent) × 100`
- **退订率（Unsubscribe Rate）** = `(unsubscribed / delivered) × 100`
- **垃圾邮件率（Spam Rate）** = `(spam / delivered) × 100`

---

## 📮 6. 发件人

### 6.1 获取发件人邮箱 — `getSenderEmails`

列出所有已验证的发件人邮箱。

```bash
curl "https://api.selzy.com/en/api/getSenderEmails?format=json&api_key=$SELZY_API_KEY"
```

**响应：**
```json
{
  "result": [
    {
      "id": 8526648,
      "email": "news@yourdomain.com",
      "name": "Your Store",
      "isVerified": true,
      "dkimStatus": "verified",
      "isFreeDomain": false
    }
  ]
}
```

**注意：** 营销活动中的 `sender_email` 必须来自此已验证列表。

---

## 🎯 给智能体的指令

### 关键规则

#### 🚨 安全检查清单（在任何营销活动发送之前）

**强制 — 继续之前核实全部项：**
- [ ] 已调用 `getLists` → 拥有明确的 `list_id`
- [ ] 已核实联系人数量 → 与预期收件人匹配
- [ ] 如果 count = 0 或 count != 预期 → **停止并提醒用户**
- [ ] `createEmailMessage` 包含 `list_id` 参数
- [ ] 用户已确认：列表名称、数量、主题、发送时间
- [ ] 已收到用户明确的 "send" 或 "confirm"
- [ ] **速率限制检查：** 上一场营销活动创建于 >1 小时前（硬性限制）
- [ ] **批量警告：** 如果每小时创建 >1 场营销活动 = 账号封禁风险

**如果任一检查未通过 → 不要发送，先询问用户。**

**重要：几分钟内创建 35 场营销活动 = 账号封禁。每小时最多 1 场营销活动。**

---

1. **未经用户明确确认，绝不发送营销活动。** 始终展示：
   - 收件人列表名称和数量（**核实其与预期匹配**）
   - 主题行
   - 正文摘要（前 100 个字符）
   - 发送时间（即时或排期）
   - **所使用的 list_id**

2. **对于新营销活动，遵循以下工作流（强制）：**
   ```
   1. getLists → GET list_id AND count of contacts
   2. VERIFY: count >= expected recipients (if count=0, STOP and ask)
   3. createEmailMessage → MUST include list_id parameter + confirm subject + content
   4. RATE LIMIT CHECK: If created campaign in last 60s, WAIT before proceeding
   5. createCampaign → confirm timing + recipient count
   6. WAIT for explicit "send" or "confirm" from user
   ```

   **⚠️ 批量发送：** 如果创建多个营销活动（例如针对不同细分群体）：
   - 先完成所有 `createEmailMessage` 调用（无速率限制）
   - 将 `createCampaign` 调用排队，每次之间延迟 **1 小时**（硬性限制）
   - **绝不**每小时创建 >1 场营销活动 — 立即封禁风险
   - 真实事件：几分钟内 35 场营销活动 = 账号被封
   - 如需要，使用 cron 任务将营销活动分散到多天

3. **重要：list_id 为必填项**
   - 绝不在没有明确 list_id 的情况下创建邮件消息
   - 始终在发送前核实联系人数量符合预期
   - 如果 list_id 缺失或数量有误 → 停止并提醒用户

4. **对于统计请求：**
   - 始终将各项比率计算为百分比
   - 如被要求，与行业基准对比（平均：20% 打开、2.5% 点击）
   - 突出趋势（相较往期营销活动的升/降）

4. **优雅地处理错误：**
   - 用通俗语言解释出了什么问题
   - 给出具体的修复建议
   - 对限速重试一次（增加 1 秒延迟）

5. **安全提醒：**
   - 绝不记录或显示完整的 API 密钥
   - 提醒用户 sender_email 必须已验证
   - 就联系人导入提醒 GDPR/合规事宜

### 常见工作流

#### "为我的 VIP 客户创建一场营销活动"
```
1. getLists → find VIP list, confirm count (MUST match expected recipients)
2. If count is wrong → STOP and alert user (DO NOT proceed)
3. Ask: subject, content type (promo/newsletter/event)
4. createEmailMessage → MUST include list_id parameter, show preview
5. createCampaign (omit start_time for immediate)
6. ⚠️ WAIT for "send it" or "confirm" before considering it done
7. Report: campaign_id, status, recipient count (verify matches step 1)
```

#### "我上一场营销活动效果如何？"
```
1. getCampaigns (last 7 days) → get latest campaign_id
2. getCampaignCommonStats → get metrics
3. Calculate: open rate, click rate, bounce rate, unsubscribe rate
4. Present as: "X% opened, Y% clicked, Z% bounced"
5. Optional: compare to industry avg or previous campaign
```

#### "向我的新闻邮件添加新订阅者"
```
1. getLists → find newsletter list
2. Confirm: list name, number of contacts to add
3. importContacts (bulk) OR subscribe (single)
4. Report: success count, skipped count, errors
```

#### "显示我的联系人列表"
```
1. getLists → retrieve all
2. Present table: Name | Total | Active | Created
3. Offer: "Want to create a new list or add contacts?"
```

#### "排期一封网络研讨会邀请"
```
1. getLists → confirm audience (GET list_id + count)
2. VERIFY count matches expected recipients
3. Ask: webinar details (title, date, time, link)
4. createEmailMessage with storytelling approach + list_id parameter
5. createCampaign with start_time="2026-02-25 10:00:00" timezone="Europe/Belgrade"
6. Confirm: "Scheduled for Feb 25 at 10:00 AM Belgrade time to {count} recipients"
```

---

## 📖 真实世界错误修复示例

### ❌ 错误 — 营销活动发送给 1 个人而非 4 个

```bash
# Missing list_id — Selzy sends to 1 contact by default!
curl "https://api.selzy.com/en/api/createEmailMessage?format=json&api_key=$KEY&sender_name=My+Store&sender_email=me@example.com&subject=Sale&body=<h1>Sale!</h1>"
```

**结果：** 营销活动 #327590492 发送给了 1 个收件人，而非列表中的 4 个联系人。

### ✅ 正确 — 始终包含 list_id

```bash
# Step 1: Get lists and verify count
curl "https://api.selzy.com/en/api/getLists?format=json&api_key=$KEY"
# Response: [{"id": 12345, "title": "My first list", "count": 4}]

# Step 2: Create message WITH list_id
curl "https://api.selzy.com/en/api/createEmailMessage?format=json&api_key=$KEY&sender_name=My+Store&sender_email=me@example.com&subject=Sale&body=<h1>Sale!</h1>&list_id=12345"
# Response: {"result": {"message_id": 67890}}

# Step 3: Create campaign
curl "https://api.selzy.com/en/api/createCampaign?format=json&api_key=$KEY&message_id=67890"
# Response: {"result": {"campaign_id": 11111}}

# Result: Campaign sent to ALL 4 contacts ✅
```

---

## ⚠️ API 错误处理

| 错误响应 | 含义 | 修复 |
|----------------|---------|-----|
| `"error": "Incorrect API key"` | Wrong/missing API key | Check SELZY_API_KEY in config |
| `"error": "Access denied"` | Insufficient permissions | Verify API key has correct scope |
| `"error": "Not found"` | Resource doesn't exist | Check ID (campaign_id, message_id, list_id) |
| `"error": "Bad date-time literal"` | Wrong date format | Use `YYYY-MM-DD HH:MM:SS` |
| HTTP 429 | Rate limited | Wait 1-2 seconds, retry once |
| `"error": "Sender not verified"` | Email not in verified list | Use getSenderEmails, pick verified one |

---

## 📚 资源

- **API Reference:** https://selzy.com/en/support/api/
- **Getting Started:** https://selzy.com/en/support/
- **Sign Up:** https://selzy.com/en/registration/
- **Blog:** https://selzy.com/en/blog/

---

## 🧪 快速测试命令

验证 API 访问：
```bash
# Check connection
curl "https://api.selzy.com/en/api/getLists?format=json&api_key=YOUR_KEY"

# Check verified senders
curl "https://api.selzy.com/en/api/getSenderEmails?format=json&api_key=YOUR_KEY"

# Test campaign stats (replace ID)
curl "https://api.selzy.com/en/api/getCampaignCommonStats?format=json&api_key=YOUR_KEY&campaign_id=123456"
```

---

**Skill Version:** 2.0 (Complete)  
**Last Updated:** 2026-02-24  
**Tested Methods:** getLists, getSenderEmails, getCampaigns, getCampaignCommonStats, createEmailMessage, createCampaign, getTemplates
