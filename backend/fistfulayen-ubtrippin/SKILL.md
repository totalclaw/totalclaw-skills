---
name: ubtrippin
version: 2.0.0
description: |
  通过 UBTRIPPIN 管理用户的旅行 — 旅行、项目、忠诚度计划、家庭、城市指南、活动、音乐会、通知等。当用户询问他们的旅行、即将到来的旅行、航班、酒店、火车预订、音乐会门票、活动门票、忠诚度号码、家庭旅行或想要管理他们的旅行跟踪器时使用。需要 ubtrippin.xyz/settings 中的 UBTRIPPIN API 密钥。
description_en: "Manage the user's travel via UBTRIPPIN — trips, projects, loyalty programs, family, city guides, events, concerts, notifications and more. Use when the user asks about their trips, upcoming travel, flights, hotels, train bookings, concert tickets, event tickets, loyalty numbers, family travel, or wants to manage their travel tracker. Requires a UBTRIPPIN API key from ubtrippin.xyz/settings."
description_ar: "إدارة سفر المستخدم عبر UBTRIPPIN — الرحلات والمشاريع وبرامج الولاء والعائلة وأدلة المدن والفعاليات والحفلات والإشعارات وغيرها. استخدمها عندما يسأل المستخدم عن رحلاته أو الرحلات القادمة أو رحلات الطيران أو الفنادق أو حجوزات القطارات أو تذاكر الحفلات أو تذاكر الفعاليات أو أرقام الولاء أو رحلات العائلة أو يريد إدارة متتبع رحلاته. يتطلب مفتاح UBTRIPPIN API من ubtrippin.xyz/settings."
description_ms: "Urus perjalanan pengguna melalui UBTRIPPIN — perjalanan, projek, program kesetiaan, keluarga, panduan bandar, acara, konsert, pemberitahuan dan lain-lain. Gunakan apabila pengguna bertanya tentang perjalanan mereka, perjalanan akan datang, penerbangan, hotel, tempahan kereta api, tiket konsert, tiket acara, nombor kesetiaan, perjalanan keluarga atau ingin mengurus penjejak perjalanan mereka. Memerlukan kunci API UBTRIPPIN daripada ubtrippin.xyz/settings."
description_vi: "Quản lý chuyến đi của người dùng qua UBTRIPPIN — chuyến đi, dự án, chương trình khách hàng thân thiết, gia đình, hướng dẫn thành phố, sự kiện, buổi hòa nhạc, thông báo, v.v. Sử dụng khi người dùng hỏi về chuyến đi, chuyến đi sắp tới, chuyến bay, khách sạn, đặt vé tàu, vé hòa nhạc, vé sự kiện, số khách hàng thân thiết, chuyến đi gia đình hoặc muốn quản lý trình theo dõi chuyến đi của họ. Yêu cầu khóa API UBTRIPPIN trong ubtrippin.xyz/settings."

---

# UBTRIPPIN Skill

**UBTRIPPIN** is a personal travel tracker that parses booking confirmation emails and organises them into trips. It also handles event tickets — concerts, theater, sports, festivals — from providers like Ticketmaster, AXS, Eventbrite, and more. As an agent, you can read and manage a user's trips, items (flights, hotels, trains, tickets/events, etc.), loyalty vault, family groups, city guides, and more via REST API.

---

## Setup (First Time)

1. Ask your user to visit **ubtrippin.xyz/settings** and generate an API key.
2. The key looks like: `ubt_k1_<40 hex chars>`. Store it securely.
3. Ask for their **registered sender email** — the email address they use to forward bookings (typically their personal inbox). This is their "allowed sender" in UBTRIPPIN.
4. You'll need both to operate: the API key for reads/writes, the email address for adding new bookings via forwarding.
5. After setup, call `GET /api/v1/me/profile` and offer to set the user's home airport, currency preference, and seat preference via `PATCH /api/v1/me/profile`.

---

## Authentication

All API calls use a Bearer token:

```
Authorization: Bearer ubt_k1_<your_key>
```

Base URL: `https://www.ubtrippin.xyz`

**Rate limit:** 100 requests/minute per API key. HTTP 429 if exceeded — back off 60 seconds.

---

## API Endpoints

### Trips

#### List All Trips
```
GET /api/v1/trips
```

Query params: `?status=upcoming` (optional filter)

Response:
```json
{
  "data": [
    {
      "id": "uuid",
      "title": "Tokyo Spring 2026",
      "start_date": "2026-04-01",
      "end_date": "2026-04-14",
      "primary_location": "Tokyo, Japan",
      "travelers": ["Ian Rogers"],
      "notes": null,
      "cover_image_url": "https://...",
      "share_enabled": false,
      "created_at": "2026-02-15T10:00:00Z",
      "updated_at": "2026-02-15T10:00:00Z"
    }
  ],
  "meta": { "count": 1 }
}
```

Ordered by start_date descending (soonest upcoming / most recent first).

#### Get Trip with All Items
```
GET /api/v1/trips/:id
```

Response includes full trip object with nested `items` array. Each item has: `id`, `trip_id`, `kind`, `provider`, `traveler_names`, `start_ts`, `end_ts`, `start_date`, `end_date`, `start_location`, `end_location`, `summary`, `details_json`, `status`, `confidence`, `needs_review`, timestamps.

**Item kinds:** `flight`, `hotel`, `train`, `car`, `ferry`, `activity`, `ticket`, `other`

#### Create Trip
```
POST /api/v1/trips
Content-Type: application/json

{ "title": "Summer in Provence", "start_date": "2026-07-01", "end_date": "2026-07-14" }
```

#### Update Trip
```
PATCH /api/v1/trips/:id
Content-Type: application/json

{ "title": "Updated Title", "notes": "Remember sunscreen" }
```

#### Delete Trip
```
DELETE /api/v1/trips/:id
```

#### Rename Trip
```
POST /api/v1/trips/:id/rename
Content-Type: application/json

{ "title": "New Trip Name" }
```

#### Merge Trips
```
POST /api/v1/trips/:id/merge
Content-Type: application/json

{ "source_trip_id": "uuid-of-trip-to-merge-in" }
```

Merges items from the source trip into the target trip.

#### Trip Status
```
GET /api/v1/trips/:id/status
```

Returns processing status for the trip.

#### Demo Trip
```
GET /api/v1/trips/demo
```

Returns a sample trip for onboarding — no auth required.

---

### Items

#### Get Single Item
```
GET /api/v1/items/:id
```

Response: `{ "data": <item> }` — full Item shape with `details_json` containing confirmation numbers, seat assignments, etc.

#### Update Item
```
PATCH /api/v1/items/:id
Content-Type: application/json

{ "summary": "Updated summary", "start_location": "Paris CDG" }
```

#### Delete Item
```
DELETE /api/v1/items/:id
```

#### Add Item to Trip
```
POST /api/v1/trips/:id/items
Content-Type: application/json
```

**Required fields:** `kind`, `start_date`

**All fields:**

| Field | Type | Description |
|-------|------|-------------|
| `kind` | string | **Required.** One of: `flight`, `hotel`, `car_rental`, `train`, `activity`, `restaurant`, `ticket`, `other` |
| `start_date` | string | **Required.** ISO date: `YYYY-MM-DD` |
| `end_date` | string | ISO date. For hotels = checkout, flights = arrival date if different |
| `start_ts` | string | ISO 8601 datetime with timezone: `2026-04-01T08:30:00Z` |
| `end_ts` | string | ISO 8601 datetime with timezone |
| `start_location` | string | Departure/origin. City, airport code, or address (max 300 chars) |
| `end_location` | string | Arrival/destination (max 300 chars) |
| `summary` | string | One-line summary, e.g. "AF276 CDG→NRT" (max 1000 chars) |
| `provider` | string | Airline, hotel chain, etc. e.g. "Air France" (max 200 chars) |
| `confirmation_code` | string | Booking reference (max 200 chars) |
| `traveler_names` | string[] | Array of traveler names (max 20, each max 200 chars) |
| `details_json` | object | Freeform metadata — gate, seat, room type, etc. (max 10KB) |
| `notes` | string | User notes |
| `status` | string | Item status |

**Example — Flight:**
```json
{
  "kind": "flight",
  "start_date": "2026-04-01",
  "start_ts": "2026-04-01T08:30:00+01:00",
  "end_ts": "2026-04-01T15:45:00+09:00",
  "start_location": "Paris CDG",
  "end_location": "Tokyo NRT",
  "summary": "AF276 CDG→NRT",
  "provider": "Air France",
  "confirmation_code": "XK7J3M",
  "traveler_names": ["Ian Rogers"],
  "details_json": { "flight_number": "AF276", "seat": "14A", "class": "Economy" }
}
```

**Example — Hotel:**
```json
{
  "kind": "hotel",
  "start_date": "2026-04-01",
  "end_date": "2026-04-05",
  "start_location": "Tokyo, Japan",
  "summary": "Park Hyatt Tokyo",
  "provider": "Hyatt",
  "confirmation_code": "HY-889923",
  "traveler_names": ["Ian Rogers", "Hedvig Rogers"],
  "details_json": { "room_type": "King Deluxe", "check_in": "15:00", "check_out": "11:00" }
}
```

**Example — Train:**
```json
{
  "kind": "train",
  "start_date": "2026-04-05",
  "start_ts": "2026-04-05T09:00:00+09:00",
  "end_ts": "2026-04-05T11:30:00+09:00",
  "start_location": "Tokyo Station",
  "end_location": "Kyoto Station",
  "summary": "Shinkansen Nozomi 7",
  "provider": "JR Central",
  "confirmation_code": "JR-44521",
  "details_json": { "car": "7", "seat": "3A", "class": "Green Car" }
}
```

**Example — Restaurant:**
```json
{
  "kind": "restaurant",
  "start_date": "2026-04-03",
  "start_ts": "2026-04-03T19:00:00+09:00",
  "start_location": "Sukiyabashi Jiro, Ginza, Tokyo",
  "summary": "Dinner at Sukiyabashi Jiro",
  "details_json": { "party_size": 2, "reservation_name": "Rogers" }
}
```

**Example — Ticket/Event (concert, sports, theater, festival, etc.):**
```json
{
  "kind": "ticket",
  "summary": "David Byrne at Théâtre du Châtelet",
  "start_date": "2026-05-15",
  "start_ts": "2026-05-15T20:00:00+02:00",
  "start_location": "Paris",
  "provider": "Ticketmaster",
  "details_json": {
    "event_name": "David Byrne: American Utopia",
    "venue": "Théâtre du Châtelet",
    "venue_address": "1 Place du Châtelet, 75001 Paris",
    "performer": "David Byrne",
    "event_time": "20:00",
    "door_time": "19:00",
    "section": "Orchestre",
    "seat": "12",
    "row": "G",
    "ticket_count": 2,
    "ticket_type": "Reserved",
    "event_category": "concert"
  }
}
```

**Ticket detail fields:**
| Field | Type | Description |
|-------|------|-------------|
| event_name | string | Name of the event/show |
| venue | string | Venue name |
| venue_address | string? | Full address |
| event_time | HH:MM | Show start time |
| door_time | HH:MM? | Door opening time |
| section | string? | Seating section |
| seat | string? | Seat number |
| row | string? | Row identifier |
| ticket_count | number | Number of tickets |
| ticket_type | string? | GA, Reserved, VIP, etc. |
| performer | string? | Artist/performer/team |
| event_category | enum | concert, theater, sports, museum, festival, other |

**Supported ticket providers:** Ticketmaster, AXS, Eventbrite, Dice, SeeTickets, StubHub, Viagogo, venue direct sales. Forward the confirmation email to trips@ubtrippin.xyz and the ticket is extracted automatically.

**Event-driven trips:** When a ticket email creates a new trip (no overlapping dates), the trip is named after the event/performer and the cover image is of the performer — not the city.

#### Batch Add Items
```
POST /api/v1/trips/:id/items/batch
Content-Type: application/json

{ "items": [ <item>, <item>, ... ] }
```

Up to 50 items per request. Same fields as single item creation above.

Response: `{ "data": [...items], "meta": { "count": N } }`

**Tip for agents:** When your user gives you a booking confirmation (email text, screenshot, pasted text), parse it yourself and use these endpoints to add structured items. You handle the extraction; UBTRIPPIN handles the storage, grouping, and display.

#### Item Status
```
GET /api/v1/items/:id/status
```

#### Refresh Item Status
```
POST /api/v1/items/:id/status/refresh
```

Re-checks live status (e.g. flight delays, gate changes).

---

### Loyalty Vault

#### List My Loyalty Programs
```
GET /api/v1/me/loyalty
```

Response:
```json
{
  "data": [
    {
      "id": "uuid",
      "provider_key": "delta_skymiles",
      "provider_name": "Delta SkyMiles",
      "member_number": "1234567890",
      "tier": "Gold",
      "notes": null
    }
  ]
}
```

#### Lookup by Provider
```
GET /api/v1/me/loyalty/lookup?provider_key=delta_skymiles
```

Returns matching loyalty entry for a specific provider.

#### Add Loyalty Program
```
POST /api/v1/me/loyalty
Content-Type: application/json

{ "provider_key": "delta_skymiles", "member_number": "1234567890", "tier": "Gold" }
```

#### Update Loyalty Program
```
PATCH /api/v1/me/loyalty/:id
Content-Type: application/json

{ "member_number": "9876543210", "tier": "Platinum" }
```

#### Delete Loyalty Program
```
DELETE /api/v1/me/loyalty/:id
```

#### Export Loyalty Data
```
GET /api/v1/me/loyalty/export
```

Returns all loyalty data in a downloadable format.

#### List Known Providers
```
GET /api/v1/loyalty/providers
```

Returns the full list of supported loyalty providers (no auth required).

---

### Profile

#### Get My Profile
```
GET /api/v1/me/profile
```

Response includes name, email, preferences, tier, and settings.

#### Update My Profile
```
PUT /api/v1/me/profile
Content-Type: application/json

{ "display_name": "Ian Rogers", "timezone": "Europe/Paris" }
```

Also accepts `POST` with the same body.

---

### Family

#### List My Families
```
GET /api/v1/families
```

#### Create Family
```
POST /api/v1/families
Content-Type: application/json

{ "name": "The Rogers Family" }
```

#### Get Family
```
GET /api/v1/families/:id
```

#### Update Family
```
PATCH /api/v1/families/:id
Content-Type: application/json

{ "name": "Updated Family Name" }
```

#### Delete Family
```
DELETE /api/v1/families/:id
```

#### Invite Member to Family
```
POST /api/v1/families/:id/members
Content-Type: application/json

{ "email": "partner@example.com", "role": "member" }
```

#### Remove Family Member
```
DELETE /api/v1/families/:id/members/:uid
```

#### Family Member Profiles
```
GET /api/v1/families/:id/profiles
```

#### Family Trips
```
GET /api/v1/families/:id/trips
```

Returns all trips visible to family members.

#### Family Loyalty Programs
```
GET /api/v1/families/:id/loyalty
```

#### Family Loyalty Lookup
```
GET /api/v1/families/:id/loyalty/lookup?provider_key=delta_skymiles
```

Look up a loyalty number across all family members.

#### Family City Guides
```
GET /api/v1/families/:id/guides
```

#### Family Invites
```
GET /api/v1/family-invites/:token
POST /api/v1/family-invites/:token/accept
```

View and accept family invite links.

---

### Collaborators (Trip Sharing)

#### List Collaborators
```
GET /api/v1/trips/:id/collaborators
```

#### Invite Collaborator
```
POST /api/v1/trips/:id/collaborators
Content-Type: application/json

{ "email": "friend@example.com", "role": "viewer" }
```

#### Update Collaborator Role
```
PATCH /api/v1/trips/:id/collaborators/:uid
Content-Type: application/json

{ "role": "editor" }
```

#### Remove Collaborator
```
DELETE /api/v1/trips/:id/collaborators/:uid
```

#### Trip Invites
```
GET /api/v1/invites/:token
POST /api/v1/invites/:token/accept
```

View and accept trip collaboration invite links.

---

### City Guides

#### List Guides
```
GET /api/v1/guides
```

Query params: `?family_id=uuid` (optional)

#### Create Guide
```
POST /api/v1/guides
Content-Type: application/json

{ "city": "Tokyo", "title": "Tokyo Eats" }
```

#### Get Guide
```
GET /api/v1/guides/:id
```

#### Update Guide
```
PATCH /api/v1/guides/:id
```

#### Delete Guide
```
DELETE /api/v1/guides/:id
```

#### List Guide Entries
```
GET /api/v1/guides/:id/entries
```

#### Add Guide Entry
```
POST /api/v1/guides/:id/entries
Content-Type: application/json

{ "name": "Tsukiji Outer Market", "category": "food", "notes": "Go early" }
```

#### Update Guide Entry
```
PATCH /api/v1/guides/:id/entries/:eid
```

#### Delete Guide Entry
```
DELETE /api/v1/guides/:id/entries/:eid
```

#### Nearby Guides
```
GET /api/v1/guides/nearby?lat=35.6762&lng=139.6503
```

Find guides near a location.

---

### Senders (Allowed Email Addresses)

#### List Senders
```
GET /api/v1/settings/senders
```

#### Add Sender
```
POST /api/v1/settings/senders
Content-Type: application/json

{ "email": "mywork@company.com" }
```

#### Remove Sender
```
DELETE /api/v1/settings/senders/:id
```

---

### Calendar

#### Get Calendar Token
```
GET /api/v1/calendar/token
```

Returns an iCal subscription URL for syncing trips to calendar apps.

#### Regenerate Calendar Token
```
POST /api/v1/calendar/token
```

Invalidates the old token and generates a new one.

---

### Notifications

#### List Notifications
```
GET /api/v1/notifications
```

Query params: `?unread=true` (optional)

#### Mark Notification Read
```
PATCH /api/v1/notifications/:id
Content-Type: application/json

{ "read": true }
```

---

### Webhooks

#### List Webhooks
```
GET /api/v1/webhooks
```

#### Create Webhook
```
POST /api/v1/webhooks
Content-Type: application/json

{ "url": "https://example.com/hook", "events": ["trip.created", "item.added"] }
```

#### Get Webhook
```
GET /api/v1/webhooks/:id
```

#### Update Webhook
```
PATCH /api/v1/webhooks/:id
Content-Type: application/json

{ "url": "https://example.com/new-hook", "active": true }
```

#### Delete Webhook
```
DELETE /api/v1/webhooks/:id
```

#### Test Webhook
```
POST /api/v1/webhooks/:id/test
```

Sends a test payload to verify the endpoint.

#### Webhook Deliveries
```
GET /api/v1/webhooks/:id/deliveries
```

Lists recent delivery attempts with status codes.

---

### Trains

#### Train Status
```
GET /api/v1/trains/:trainNumber/status
```

Returns real-time status for a train by number (delays, platform, etc.).

---

### Images

#### Search Images
```
GET /api/v1/images/search?q=tokyo+tower
```

Search for destination/cover images.

---

### Imports

#### List Imports
```
GET /api/v1/imports
```

#### Create Import
```
POST /api/v1/imports
```

Upload booking data for batch import.

#### Get Import
```
GET /api/v1/imports/:id
```

---

### Billing

#### Get Subscription
```
GET /api/v1/billing/subscription
```

Returns current plan, tier, and billing period.

#### Get Billing Portal URL
```
GET /api/v1/billing/portal
```

Returns a Stripe billing portal link for managing subscription.

#### Get Prices
```
GET /api/v1/billing/prices
```

Returns available plans and pricing.

#### Checkout
```
POST /api/v1/checkout
Content-Type: application/json

{ "price_id": "price_xxx" }
```

Creates a Stripe checkout session.

---

### Activation

#### Check Activation Status
```
GET /api/v1/activation/status
```

Returns whether the user's account is activated.

---

## Adding New Bookings (Email Forwarding)

The primary way to add bookings is **email forwarding**. When your user receives a booking confirmation:

1. Forward the email to: **trips@ubtrippin.xyz**
2. **Must forward from their registered sender address** — UBTRIPPIN rejects unknown senders.
3. UBTRIPPIN's AI parser extracts the booking details automatically (usually within 30 seconds).
4. The item appears in the relevant trip (or a new trip is created).

**How to do this as an agent:**
- Use your email sending capability to forward the email from the user's address to trips@ubtrippin.xyz.
- Or instruct the user to do it manually from their inbox.
- PDF attachments (e.g. eTickets) are supported — include them in the forward.

**Works with:** flights, hotels, trains (Eurostar, SNCF, Thalys, etc.), rental cars, ferry bookings, concert/event tickets (Ticketmaster, AXS, Eventbrite, Dice, SeeTickets, StubHub, Viagogo), and most major booking platforms (Booking.com, Expedia, Kayak, Trainline, etc.).

---

## Typical Agent Workflows

### "What trips do I have coming up?"
1. `GET /api/v1/trips`
2. Filter by start_date >= today
3. Format and present

### "What's my itinerary for Tokyo?"
1. `GET /api/v1/trips` — find the Tokyo trip ID
2. `GET /api/v1/trips/:id` — get full itinerary with all items
3. Format chronologically by start_ts

### "I just booked a hotel in Tokyo — add it"
1. Ask the user to forward the confirmation email from their registered address to trips@ubtrippin.xyz
2. Or if you have email access: forward it yourself
3. Wait ~30 seconds, then `GET /api/v1/trips/:id` to confirm it appeared

### "What's my Delta SkyMiles number?"
1. `GET /api/v1/me/loyalty/lookup?provider_key=delta_skymiles`
2. Return the `member_number` from the response

### "Add my Marriott Bonvoy membership"
1. `POST /api/v1/me/loyalty` with `{ "provider_key": "marriott_bonvoy", "member_number": "123456789" }`

### "What loyalty programs does my family have for Delta?"
1. Get the family ID: `GET /api/v1/families`
2. `GET /api/v1/families/:id/loyalty/lookup?provider_key=delta_skymiles`
3. Returns all family members' Delta numbers

### "Add my family members"
1. `POST /api/v1/families` to create a family group (if none exists)
2. `POST /api/v1/families/:id/members` with `{ "email": "partner@example.com" }` for each member
3. They'll receive an invite email to accept

### "Share my trip with a friend"
1. `POST /api/v1/trips/:id/collaborators` with `{ "email": "friend@example.com", "role": "viewer" }`

### "Is my train on time?"
1. `GET /api/v1/trains/:trainNumber/status`
2. Report delays, platform changes, etc.

### "Show me city guides near me"
1. `GET /api/v1/guides/nearby?lat=48.8566&lng=2.3522`

### "Set up a webhook for new bookings"
1. `POST /api/v1/webhooks` with `{ "url": "https://...", "events": ["item.added"] }`

### "Get me a calendar link for my trips"
1. `GET /api/v1/calendar/token`
2. Give the user the iCal URL to add to their calendar app

---

## Error Handling

| Status | Code | Meaning |
|--------|------|---------|
| 401 | `unauthorized` | Missing/invalid API key |
| 400 | `invalid_param` | Bad UUID or missing field |
| 404 | `not_found` | Trip/item not found or belongs to another user |
| 429 | _(body varies)_ | Rate limited — wait 60s |
| 500 | `internal_error` | Server error — retry once |

All errors return: `{ "error": { "code": "...", "message": "..." } }`

---

## Notes for Agents

- All IDs are UUIDs.
- Dates are ISO 8601 (`YYYY-MM-DD` for dates, `YYYY-MM-DDTHH:MM:SSZ` for timestamps).
- `details_json` contains raw parsed data — useful for confirmation numbers, seat assignments, loyalty numbers, etc.
- `confidence` (0–1): how confident the AI parser was. Items with `needs_review: true` may have errors.
- The API key is the user's — never share it, log it, or store it beyond the session unless the user explicitly asks.

---

## Managing API Keys

Users manage keys at **ubtrippin.xyz/settings**. Each key has a name and a masked preview. If a key is compromised, the user can revoke it from the settings page and generate a new one.

---

## 中文说明

# UBTRIPPIN 技能

**UBTRIPPIN** 是一款个人旅行跟踪器，它解析预订确认邮件并将其整理成行程。它还处理活动门票——音乐会、剧院、体育赛事、节庆——来自 Ticketmaster、AXS、Eventbrite 等供应商。作为代理，你可以通过 REST API 读取和管理用户的行程、项目（航班、酒店、火车、门票/活动等）、忠诚度保险库、家庭群组、城市指南等等。

---

## 设置（首次）

1. 让你的用户访问 **ubtrippin.xyz/settings** 并生成一个 API 密钥。
2. 密钥形如：`ubt_k1_<40 hex chars>`。请妥善保存。
3. 询问他们的**已注册发件人邮箱**——他们用于转发预订的邮箱地址（通常是其个人收件箱）。这是他们在 UBTRIPPIN 中的"允许发件人"。
4. 两者你都需要才能操作：API 密钥用于读/写，邮箱地址用于通过转发添加新预订。
5. 设置完成后，调用 `GET /api/v1/me/profile`，并主动提出通过 `PATCH /api/v1/me/profile` 为用户设置常用机场、货币偏好和座位偏好。

---

## 身份认证

所有 API 调用都使用 Bearer 令牌：

```
Authorization: Bearer ubt_k1_<your_key>
```

Base URL: `https://www.ubtrippin.xyz`

**速率限制：** 每个 API 密钥 100 次请求/分钟。超出则返回 HTTP 429——退避 60 秒。

---

## API 端点

### 行程（Trips）

#### 列出所有行程
```
GET /api/v1/trips
```

查询参数：`?status=upcoming`（可选过滤器）

响应：
```json
{
  "data": [
    {
      "id": "uuid",
      "title": "Tokyo Spring 2026",
      "start_date": "2026-04-01",
      "end_date": "2026-04-14",
      "primary_location": "Tokyo, Japan",
      "travelers": ["Ian Rogers"],
      "notes": null,
      "cover_image_url": "https://...",
      "share_enabled": false,
      "created_at": "2026-02-15T10:00:00Z",
      "updated_at": "2026-02-15T10:00:00Z"
    }
  ],
  "meta": { "count": 1 }
}
```

按 start_date 降序排列（最近的即将到来 / 最新的在前）。

#### 获取行程及其所有项目
```
GET /api/v1/trips/:id
```

响应包含完整的行程对象，内嵌 `items` 数组。每个项目包含：`id`、`trip_id`、`kind`、`provider`、`traveler_names`、`start_ts`、`end_ts`、`start_date`、`end_date`、`start_location`、`end_location`、`summary`、`details_json`、`status`、`confidence`、`needs_review`、时间戳。

**项目类型（Item kinds）：** `flight`、`hotel`、`train`、`car`、`ferry`、`activity`、`ticket`、`other`

#### 创建行程
```
POST /api/v1/trips
Content-Type: application/json

{ "title": "Summer in Provence", "start_date": "2026-07-01", "end_date": "2026-07-14" }
```

#### 更新行程
```
PATCH /api/v1/trips/:id
Content-Type: application/json

{ "title": "Updated Title", "notes": "Remember sunscreen" }
```

#### 删除行程
```
DELETE /api/v1/trips/:id
```

#### 重命名行程
```
POST /api/v1/trips/:id/rename
Content-Type: application/json

{ "title": "New Trip Name" }
```

#### 合并行程
```
POST /api/v1/trips/:id/merge
Content-Type: application/json

{ "source_trip_id": "uuid-of-trip-to-merge-in" }
```

将源行程中的项目合并到目标行程中。

#### 行程状态
```
GET /api/v1/trips/:id/status
```

返回该行程的处理状态。

#### 演示行程
```
GET /api/v1/trips/demo
```

返回一个用于引导的示例行程——无需认证。

---

### 项目（Items）

#### 获取单个项目
```
GET /api/v1/items/:id
```

响应：`{ "data": <item> }` —— 完整的 Item 结构，`details_json` 中包含确认号、座位安排等。

#### 更新项目
```
PATCH /api/v1/items/:id
Content-Type: application/json

{ "summary": "Updated summary", "start_location": "Paris CDG" }
```

#### 删除项目
```
DELETE /api/v1/items/:id
```

#### 向行程添加项目
```
POST /api/v1/trips/:id/items
Content-Type: application/json
```

**必填字段：** `kind`、`start_date`

**所有字段：**

| Field | Type | Description |
|-------|------|-------------|
| `kind` | string | **必填。** 取值之一：`flight`、`hotel`、`car_rental`、`train`、`activity`、`restaurant`、`ticket`、`other` |
| `start_date` | string | **必填。** ISO 日期：`YYYY-MM-DD` |
| `end_date` | string | ISO 日期。酒店 = 退房日，航班 = 抵达日（如不同） |
| `start_ts` | string | 带时区的 ISO 8601 日期时间：`2026-04-01T08:30:00Z` |
| `end_ts` | string | 带时区的 ISO 8601 日期时间 |
| `start_location` | string | 出发地/始发地。城市、机场代码或地址（最多 300 字符） |
| `end_location` | string | 抵达地/目的地（最多 300 字符） |
| `summary` | string | 单行摘要，例如 "AF276 CDG→NRT"（最多 1000 字符） |
| `provider` | string | 航空公司、酒店连锁等，例如 "Air France"（最多 200 字符） |
| `confirmation_code` | string | 预订参考号（最多 200 字符） |
| `traveler_names` | string[] | 旅客姓名数组（最多 20 个，每个最多 200 字符） |
| `details_json` | object | 自由格式元数据——登机口、座位、房型等（最多 10KB） |
| `notes` | string | 用户备注 |
| `status` | string | 项目状态 |

**示例 —— 航班：**
```json
{
  "kind": "flight",
  "start_date": "2026-04-01",
  "start_ts": "2026-04-01T08:30:00+01:00",
  "end_ts": "2026-04-01T15:45:00+09:00",
  "start_location": "Paris CDG",
  "end_location": "Tokyo NRT",
  "summary": "AF276 CDG→NRT",
  "provider": "Air France",
  "confirmation_code": "XK7J3M",
  "traveler_names": ["Ian Rogers"],
  "details_json": { "flight_number": "AF276", "seat": "14A", "class": "Economy" }
}
```

**示例 —— 酒店：**
```json
{
  "kind": "hotel",
  "start_date": "2026-04-01",
  "end_date": "2026-04-05",
  "start_location": "Tokyo, Japan",
  "summary": "Park Hyatt Tokyo",
  "provider": "Hyatt",
  "confirmation_code": "HY-889923",
  "traveler_names": ["Ian Rogers", "Hedvig Rogers"],
  "details_json": { "room_type": "King Deluxe", "check_in": "15:00", "check_out": "11:00" }
}
```

**示例 —— 火车：**
```json
{
  "kind": "train",
  "start_date": "2026-04-05",
  "start_ts": "2026-04-05T09:00:00+09:00",
  "end_ts": "2026-04-05T11:30:00+09:00",
  "start_location": "Tokyo Station",
  "end_location": "Kyoto Station",
  "summary": "Shinkansen Nozomi 7",
  "provider": "JR Central",
  "confirmation_code": "JR-44521",
  "details_json": { "car": "7", "seat": "3A", "class": "Green Car" }
}
```

**示例 —— 餐厅：**
```json
{
  "kind": "restaurant",
  "start_date": "2026-04-03",
  "start_ts": "2026-04-03T19:00:00+09:00",
  "start_location": "Sukiyabashi Jiro, Ginza, Tokyo",
  "summary": "Dinner at Sukiyabashi Jiro",
  "details_json": { "party_size": 2, "reservation_name": "Rogers" }
}
```

**示例 —— 门票/活动（音乐会、体育赛事、剧院、节庆等）：**
```json
{
  "kind": "ticket",
  "summary": "David Byrne at Théâtre du Châtelet",
  "start_date": "2026-05-15",
  "start_ts": "2026-05-15T20:00:00+02:00",
  "start_location": "Paris",
  "provider": "Ticketmaster",
  "details_json": {
    "event_name": "David Byrne: American Utopia",
    "venue": "Théâtre du Châtelet",
    "venue_address": "1 Place du Châtelet, 75001 Paris",
    "performer": "David Byrne",
    "event_time": "20:00",
    "door_time": "19:00",
    "section": "Orchestre",
    "seat": "12",
    "row": "G",
    "ticket_count": 2,
    "ticket_type": "Reserved",
    "event_category": "concert"
  }
}
```

**门票详情字段：**
| Field | Type | Description |
|-------|------|-------------|
| event_name | string | 活动/演出名称 |
| venue | string | 场馆名称 |
| venue_address | string? | 完整地址 |
| event_time | HH:MM | 演出开始时间 |
| door_time | HH:MM? | 开门时间 |
| section | string? | 座位分区 |
| seat | string? | 座位号 |
| row | string? | 排号标识 |
| ticket_count | number | 门票数量 |
| ticket_type | string? | GA、Reserved、VIP 等 |
| performer | string? | 艺人/表演者/队伍 |
| event_category | enum | concert、theater、sports、museum、festival、other |

**支持的门票供应商：** Ticketmaster、AXS、Eventbrite、Dice、SeeTickets、StubHub、Viagogo、场馆直售。将确认邮件转发至 trips@ubtrippin.xyz，门票将被自动提取。

**活动驱动的行程：** 当门票邮件创建一个新行程（无重叠日期）时，行程以活动/表演者命名，封面图为表演者——而非城市。

#### 批量添加项目
```
POST /api/v1/trips/:id/items/batch
Content-Type: application/json

{ "items": [ <item>, <item>, ... ] }
```

每次请求最多 50 个项目。字段与上述单项目创建相同。

响应：`{ "data": [...items], "meta": { "count": N } }`

**给代理的提示：** 当用户给你一份预订确认（邮件文本、截图、粘贴文本）时，自行解析并使用这些端点添加结构化项目。你负责提取；UBTRIPPIN 负责存储、分组和展示。

#### 项目状态
```
GET /api/v1/items/:id/status
```

#### 刷新项目状态
```
POST /api/v1/items/:id/status/refresh
```

重新检查实时状态（例如航班延误、登机口变更）。

---

### 忠诚度保险库（Loyalty Vault）

#### 列出我的忠诚度计划
```
GET /api/v1/me/loyalty
```

响应：
```json
{
  "data": [
    {
      "id": "uuid",
      "provider_key": "delta_skymiles",
      "provider_name": "Delta SkyMiles",
      "member_number": "1234567890",
      "tier": "Gold",
      "notes": null
    }
  ]
}
```

#### 按供应商查找
```
GET /api/v1/me/loyalty/lookup?provider_key=delta_skymiles
```

返回特定供应商对应的忠诚度条目。

#### 添加忠诚度计划
```
POST /api/v1/me/loyalty
Content-Type: application/json

{ "provider_key": "delta_skymiles", "member_number": "1234567890", "tier": "Gold" }
```

#### 更新忠诚度计划
```
PATCH /api/v1/me/loyalty/:id
Content-Type: application/json

{ "member_number": "9876543210", "tier": "Platinum" }
```

#### 删除忠诚度计划
```
DELETE /api/v1/me/loyalty/:id
```

#### 导出忠诚度数据
```
GET /api/v1/me/loyalty/export
```

以可下载的格式返回所有忠诚度数据。

#### 列出已知供应商
```
GET /api/v1/loyalty/providers
```

返回支持的忠诚度供应商完整列表（无需认证）。

---

### 个人资料（Profile）

#### 获取我的个人资料
```
GET /api/v1/me/profile
```

响应包含姓名、邮箱、偏好、等级和设置。

#### 更新我的个人资料
```
PUT /api/v1/me/profile
Content-Type: application/json

{ "display_name": "Ian Rogers", "timezone": "Europe/Paris" }
```

同样接受使用相同请求体的 `POST`。

---

### 家庭（Family）

#### 列出我的家庭
```
GET /api/v1/families
```

#### 创建家庭
```
POST /api/v1/families
Content-Type: application/json

{ "name": "The Rogers Family" }
```

#### 获取家庭
```
GET /api/v1/families/:id
```

#### 更新家庭
```
PATCH /api/v1/families/:id
Content-Type: application/json

{ "name": "Updated Family Name" }
```

#### 删除家庭
```
DELETE /api/v1/families/:id
```

#### 邀请成员加入家庭
```
POST /api/v1/families/:id/members
Content-Type: application/json

{ "email": "partner@example.com", "role": "member" }
```

#### 移除家庭成员
```
DELETE /api/v1/families/:id/members/:uid
```

#### 家庭成员资料
```
GET /api/v1/families/:id/profiles
```

#### 家庭行程
```
GET /api/v1/families/:id/trips
```

返回所有家庭成员可见的行程。

#### 家庭忠诚度计划
```
GET /api/v1/families/:id/loyalty
```

#### 家庭忠诚度查找
```
GET /api/v1/families/:id/loyalty/lookup?provider_key=delta_skymiles
```

在所有家庭成员中查找某个忠诚度号码。

#### 家庭城市指南
```
GET /api/v1/families/:id/guides
```

#### 家庭邀请
```
GET /api/v1/family-invites/:token
POST /api/v1/family-invites/:token/accept
```

查看并接受家庭邀请链接。

---

### 协作者（行程共享）

#### 列出协作者
```
GET /api/v1/trips/:id/collaborators
```

#### 邀请协作者
```
POST /api/v1/trips/:id/collaborators
Content-Type: application/json

{ "email": "friend@example.com", "role": "viewer" }
```

#### 更新协作者角色
```
PATCH /api/v1/trips/:id/collaborators/:uid
Content-Type: application/json

{ "role": "editor" }
```

#### 移除协作者
```
DELETE /api/v1/trips/:id/collaborators/:uid
```

#### 行程邀请
```
GET /api/v1/invites/:token
POST /api/v1/invites/:token/accept
```

查看并接受行程协作邀请链接。

---

### 城市指南（City Guides）

#### 列出指南
```
GET /api/v1/guides
```

查询参数：`?family_id=uuid`（可选）

#### 创建指南
```
POST /api/v1/guides
Content-Type: application/json

{ "city": "Tokyo", "title": "Tokyo Eats" }
```

#### 获取指南
```
GET /api/v1/guides/:id
```

#### 更新指南
```
PATCH /api/v1/guides/:id
```

#### 删除指南
```
DELETE /api/v1/guides/:id
```

#### 列出指南条目
```
GET /api/v1/guides/:id/entries
```

#### 添加指南条目
```
POST /api/v1/guides/:id/entries
Content-Type: application/json

{ "name": "Tsukiji Outer Market", "category": "food", "notes": "Go early" }
```

#### 更新指南条目
```
PATCH /api/v1/guides/:id/entries/:eid
```

#### 删除指南条目
```
DELETE /api/v1/guides/:id/entries/:eid
```

#### 附近的指南
```
GET /api/v1/guides/nearby?lat=35.6762&lng=139.6503
```

查找某个位置附近的指南。

---

### 发件人（允许的邮箱地址）

#### 列出发件人
```
GET /api/v1/settings/senders
```

#### 添加发件人
```
POST /api/v1/settings/senders
Content-Type: application/json

{ "email": "mywork@company.com" }
```

#### 移除发件人
```
DELETE /api/v1/settings/senders/:id
```

---

### 日历（Calendar）

#### 获取日历令牌
```
GET /api/v1/calendar/token
```

返回一个 iCal 订阅 URL，用于将行程同步到日历应用。

#### 重新生成日历令牌
```
POST /api/v1/calendar/token
```

使旧令牌失效并生成一个新令牌。

---

### 通知（Notifications）

#### 列出通知
```
GET /api/v1/notifications
```

查询参数：`?unread=true`（可选）

#### 标记通知为已读
```
PATCH /api/v1/notifications/:id
Content-Type: application/json

{ "read": true }
```

---

### Webhook

#### 列出 Webhook
```
GET /api/v1/webhooks
```

#### 创建 Webhook
```
POST /api/v1/webhooks
Content-Type: application/json

{ "url": "https://example.com/hook", "events": ["trip.created", "item.added"] }
```

#### 获取 Webhook
```
GET /api/v1/webhooks/:id
```

#### 更新 Webhook
```
PATCH /api/v1/webhooks/:id
Content-Type: application/json

{ "url": "https://example.com/new-hook", "active": true }
```

#### 删除 Webhook
```
DELETE /api/v1/webhooks/:id
```

#### 测试 Webhook
```
POST /api/v1/webhooks/:id/test
```

发送一个测试负载以验证端点。

#### Webhook 投递记录
```
GET /api/v1/webhooks/:id/deliveries
```

列出近期的投递尝试及其状态码。

---

### 火车（Trains）

#### 火车状态
```
GET /api/v1/trains/:trainNumber/status
```

按车次号返回火车的实时状态（延误、站台等）。

---

### 图片（Images）

#### 搜索图片
```
GET /api/v1/images/search?q=tokyo+tower
```

搜索目的地/封面图片。

---

### 导入（Imports）

#### 列出导入
```
GET /api/v1/imports
```

#### 创建导入
```
POST /api/v1/imports
```

上传预订数据以进行批量导入。

#### 获取导入
```
GET /api/v1/imports/:id
```

---

### 账单（Billing）

#### 获取订阅
```
GET /api/v1/billing/subscription
```

返回当前套餐、等级和计费周期。

#### 获取账单门户 URL
```
GET /api/v1/billing/portal
```

返回一个用于管理订阅的 Stripe 账单门户链接。

#### 获取价格
```
GET /api/v1/billing/prices
```

返回可用套餐和定价。

#### 结账
```
POST /api/v1/checkout
Content-Type: application/json

{ "price_id": "price_xxx" }
```

创建一个 Stripe 结账会话。

---

### 激活（Activation）

#### 检查激活状态
```
GET /api/v1/activation/status
```

返回用户账户是否已激活。

---

## 添加新预订（邮件转发）

添加预订的主要方式是**邮件转发**。当你的用户收到预订确认时：

1. 将邮件转发至：**trips@ubtrippin.xyz**
2. **必须从其已注册的发件人地址转发**——UBTRIPPIN 会拒绝未知发件人。
3. UBTRIPPIN 的 AI 解析器会自动提取预订详情（通常在 30 秒内）。
4. 该项目会出现在相关行程中（或创建一个新行程）。

**作为代理如何操作：**
- 使用你的邮件发送能力，从用户的地址将邮件转发至 trips@ubtrippin.xyz。
- 或指导用户从其收件箱手动转发。
- 支持 PDF 附件（例如电子票）——请在转发中包含它们。

**适用于：** 航班、酒店、火车（Eurostar、SNCF、Thalys 等）、租车、渡轮预订、音乐会/活动门票（Ticketmaster、AXS、Eventbrite、Dice、SeeTickets、StubHub、Viagogo），以及大多数主流预订平台（Booking.com、Expedia、Kayak、Trainline 等）。

---

## 典型代理工作流

### "我有哪些即将到来的行程？"
1. `GET /api/v1/trips`
2. 按 start_date >= 今天 进行过滤
3. 格式化并呈现

### "我在东京的行程安排是什么？"
1. `GET /api/v1/trips` —— 找到东京行程的 ID
2. `GET /api/v1/trips/:id` —— 获取包含所有项目的完整行程
3. 按 start_ts 按时间顺序格式化

### "我刚在东京订了一家酒店——把它加进去"
1. 让用户从其已注册地址将确认邮件转发至 trips@ubtrippin.xyz
2. 或者，如果你有邮件访问权限：自行转发
3. 等待约 30 秒，然后 `GET /api/v1/trips/:id` 以确认它已出现

### "我的 Delta SkyMiles 号码是多少？"
1. `GET /api/v1/me/loyalty/lookup?provider_key=delta_skymiles`
2. 从响应中返回 `member_number`

### "添加我的 Marriott Bonvoy 会员"
1. `POST /api/v1/me/loyalty`，请求体为 `{ "provider_key": "marriott_bonvoy", "member_number": "123456789" }`

### "我的家庭在 Delta 上有哪些忠诚度计划？"
1. 获取家庭 ID：`GET /api/v1/families`
2. `GET /api/v1/families/:id/loyalty/lookup?provider_key=delta_skymiles`
3. 返回所有家庭成员的 Delta 号码

### "添加我的家庭成员"
1. `POST /api/v1/families` 创建一个家庭群组（如果尚不存在）
2. 为每个成员执行 `POST /api/v1/families/:id/members`，请求体为 `{ "email": "partner@example.com" }`
3. 他们将收到一封邀请邮件以接受

### "把我的行程分享给朋友"
1. `POST /api/v1/trips/:id/collaborators`，请求体为 `{ "email": "friend@example.com", "role": "viewer" }`

### "我的火车准点吗？"
1. `GET /api/v1/trains/:trainNumber/status`
2. 报告延误、站台变更等

### "显示我附近的城市指南"
1. `GET /api/v1/guides/nearby?lat=48.8566&lng=2.3522`

### "为新预订设置一个 webhook"
1. `POST /api/v1/webhooks`，请求体为 `{ "url": "https://...", "events": ["item.added"] }`

### "给我一个我行程的日历链接"
1. `GET /api/v1/calendar/token`
2. 将 iCal URL 提供给用户以添加到其日历应用

---

## 错误处理

| Status | Code | 含义 |
|--------|------|---------|
| 401 | `unauthorized` | 缺少/无效的 API 密钥 |
| 400 | `invalid_param` | UUID 错误或字段缺失 |
| 404 | `not_found` | 行程/项目未找到或属于其他用户 |
| 429 | _(body varies)_ | 已被限流——等待 60 秒 |
| 500 | `internal_error` | 服务器错误——重试一次 |

所有错误返回：`{ "error": { "code": "...", "message": "..." } }`

---

## 给代理的注意事项

- 所有 ID 均为 UUID。
- 日期采用 ISO 8601（日期为 `YYYY-MM-DD`，时间戳为 `YYYY-MM-DDTHH:MM:SSZ`）。
- `details_json` 包含原始解析数据——对确认号、座位安排、忠诚度号码等很有用。
- `confidence`（0–1）：AI 解析器的置信度。`needs_review: true` 的项目可能存在错误。
- API 密钥属于用户——除非用户明确要求，否则切勿分享、记录或在会话之外存储它。

---

## 管理 API 密钥

用户在 **ubtrippin.xyz/settings** 管理密钥。每个密钥都有一个名称和一个掩码预览。如果某个密钥泄露，用户可以从设置页面吊销它并生成一个新的。
