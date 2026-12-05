---
name: calcom-api
description: 与 Cal.com API v2 交互以管理日程安排、预订、活动类型、可用性和日历。在构建需要创建或管理预订、检查可用性、配置事件类型或与 Cal.com 的日程安排基础设施同步日历的集成时，请使用此技能。
description_en: "Interact with Cal.com API v2 to manage scheduling, reservations, event types, availability, and calendar. Use this Skill when building integrations that require creating or managing reservations, checking availability, configuring event types, or synchronizing calendars with Cal.com's scheduling infrastructure."
description_ar: "تفاعل مع Cal.com API v2 لإدارة الجدولة والحجوزات وأنواع الأحداث والتوفر والتقويم. استخدم هذا مهارة عند إنشاء عمليات التكامل التي تتطلب إنشاء الحجوزات أو إدارتها، أو التحقق من التوفر، أو تكوين أنواع الأحداث، أو مزامنة التقويمات مع البنية الأساسية للجدولة الخاصة بـ Cal.com."
description_ms: "Berinteraksi dengan Cal.com API v2 untuk mengurus jadual, tempahan, jenis acara, ketersediaan dan kalendar. Gunakan Kemahiran ini semasa membina integrasi yang perlu mencipta atau mengurus tempahan, menyemak ketersediaan, mengkonfigurasi jenis acara atau menyegerakkan kalendar dengan infrastruktur jadual Cal.com."
description_vi: "Tương tác với Cal.com API v2 để quản lý lịch trình, đặt chỗ, loại sự kiện, tính khả dụng và lịch. Dùng Kỹ năng này khi xây dựng tích hợp cần tạo hoặc quản lý đặt chỗ, kiểm tra tính khả dụng, cấu hình loại sự kiện hoặc đồng bộ lịch với hạ tầng lịch trình của Cal.com."
license: MIT
metadata:
  author: calcom
  version: "1.0.0"
  api-version: "v2"
---

# Cal.com API v2

This skill provides guidance for AI agents to interact with the Cal.com API v2, enabling scheduling automation, booking management, and calendar integrations.

## Base URL

All API requests should be made to:
```
https://api.cal.com/v2
```

## Authentication

All API requests require authentication via Bearer token in the Authorization header:

```
Authorization: Bearer cal_<your_api_key>
```

API keys must be prefixed with `cal_`. You can generate API keys from your Cal.com dashboard under Settings > Developer > API Keys.

## Core Concepts

### Event Types
Event types define bookable meeting configurations (duration, location, availability rules). Each event type has a unique slug used in booking URLs.

### Bookings
Bookings are confirmed appointments created when someone books an event type. Each booking has a unique UID for identification.

### Schedules
Schedules define when a user is available for bookings. Users can have multiple schedules with different working hours.

### Slots
Slots represent available time windows that can be booked based on event type configuration and user availability.

## Common Operations

### Check Available Slots

Before creating a booking, check available time slots:

```http
GET /v2/slots?startTime=2024-01-15T00:00:00Z&endTime=2024-01-22T00:00:00Z&eventTypeId=123&eventTypeSlug=30min
```

Query parameters:
- `startTime` (required): ISO 8601 start of range
- `endTime` (required): ISO 8601 end of range  
- `eventTypeId` or `eventTypeSlug`: Identify the event type
- `timeZone`: Timezone for slot display (default: UTC)

Response contains available slots grouped by date.

### Create a Booking

```http
POST /v2/bookings
Content-Type: application/json

{
  "start": "2024-01-15T10:00:00Z",
  "eventTypeId": 123,
  "attendee": {
    "name": "John Doe",
    "email": "john@example.com",
    "timeZone": "America/New_York"
  },
  "meetingUrl": "https://cal.com/team/meeting",
  "metadata": {}
}
```

Required fields:
- `start`: ISO 8601 booking start time
- `eventTypeId`: ID of the event type to book
- `attendee.name`: Attendee's full name
- `attendee.email`: Attendee's email address
- `attendee.timeZone`: Attendee's timezone

### Get Bookings

List bookings with optional filters:

```http
GET /v2/bookings?status=upcoming&take=10
```

Query parameters:
- `status`: Filter by status (upcoming, recurring, past, cancelled, unconfirmed)
- `attendeeEmail`: Filter by attendee email
- `eventTypeId`: Filter by event type
- `take`: Number of results (max 250)
- `skip`: Pagination offset

### Get a Single Booking

```http
GET /v2/bookings/{bookingUid}
```

### Cancel a Booking

```http
POST /v2/bookings/{bookingUid}/cancel
Content-Type: application/json

{
  "cancellationReason": "Schedule conflict"
}
```

### Reschedule a Booking

```http
POST /v2/bookings/{bookingUid}/reschedule
Content-Type: application/json

{
  "start": "2024-01-16T14:00:00Z",
  "reschedulingReason": "Conflict with another meeting"
}
```

### List Event Types

```http
GET /v2/event-types
```

Returns all event types for the authenticated user.

### Get a Single Event Type

```http
GET /v2/event-types/{eventTypeId}
```

### Create an Event Type

```http
POST /v2/event-types
Content-Type: application/json

{
  "title": "30 Minute Meeting",
  "slug": "30min",
  "lengthInMinutes": 30,
  "locations": [
    {
      "type": "integration",
      "integration": "cal-video"
    }
  ]
}
```

### List Schedules

```http
GET /v2/schedules
```

### Get Default Schedule

```http
GET /v2/schedules/default
```

### Create a Schedule

```http
POST /v2/schedules
Content-Type: application/json

{
  "name": "Working Hours",
  "timeZone": "America/New_York",
  "isDefault": true,
  "availability": [
    {
      "days": [1, 2, 3, 4, 5],
      "startTime": "09:00",
      "endTime": "17:00"
    }
  ]
}
```

Days are 0-indexed (0 = Sunday, 1 = Monday, etc.).

### Get Current User

```http
GET /v2/me
```

Returns the authenticated user's profile information.

## Team and Organization Endpoints

For team bookings and organization management, use the organization-scoped endpoints:

### List Organization Teams

```http
GET /v2/organizations/{orgId}/teams
```

### Get Team Event Types

```http
GET /v2/organizations/{orgId}/teams/{teamId}/event-types
```

### Create Team Booking

Team event types support different scheduling modes:
- `COLLECTIVE`: All team members must attend
- `ROUND_ROBIN`: Distributes bookings among team members

## Webhooks

Configure webhooks to receive real-time notifications:

### List Webhooks

```http
GET /v2/webhooks
```

### Create a Webhook

```http
POST /v2/webhooks
Content-Type: application/json

{
  "subscriberUrl": "https://your-app.com/webhook",
  "triggers": ["BOOKING_CREATED", "BOOKING_CANCELLED"],
  "active": true
}
```

Available triggers:
- `BOOKING_CREATED`
- `BOOKING_CANCELLED`
- `BOOKING_RESCHEDULED`
- `BOOKING_CONFIRMED`
- `MEETING_STARTED`
- `MEETING_ENDED`

## Calendar Integration

### List Connected Calendars

```http
GET /v2/calendars
```

### Check Busy Times

```http
GET /v2/calendars/busy-times?startTime=2024-01-15T00:00:00Z&endTime=2024-01-22T00:00:00Z
```

## Error Handling

The API returns standard HTTP status codes:

- `200`: Success
- `201`: Created
- `400`: Bad Request (invalid parameters)
- `401`: Unauthorized (invalid or missing API key)
- `403`: Forbidden (insufficient permissions)
- `404`: Not Found
- `422`: Unprocessable Entity (validation error)
- `500`: Internal Server Error

Error responses include a message field:

```json
{
  "status": "error",
  "message": "Booking not found"
}
```

## Rate Limiting

The API implements rate limiting. If you exceed the limit, you'll receive a `429 Too Many Requests` response. Implement exponential backoff for retries.

## Pagination

List endpoints support pagination via `take` and `skip` parameters:

- `take`: Number of items to return (default: 10, max: 250)
- `skip`: Number of items to skip

## Best Practices

1. Always check slot availability before creating bookings
2. Store booking UIDs for future reference (cancel, reschedule)
3. Handle timezone conversions carefully - always use ISO 8601 format
4. Implement webhook handlers for real-time booking updates
5. Cache event type data to reduce API calls
6. Use appropriate error handling for all API calls

## Additional Resources

- [Full API Reference](https://cal.com/docs/api-reference/v2)
- [OpenAPI Specification](https://api.cal.com/v2/docs)

---

## 中文说明

# Cal.com API v2

本技能为 AI 智能体提供与 Cal.com API v2 交互的指南，可实现日程安排自动化、预订管理和日历集成。

## Base URL

所有 API 请求都应发送至：
```
https://api.cal.com/v2
```

## Authentication

所有 API 请求都需要在 Authorization 请求头中通过 Bearer token 进行身份验证：

```
Authorization: Bearer cal_<your_api_key>
```

API 密钥必须以 `cal_` 为前缀。你可以在 Cal.com 控制台的 Settings > Developer > API Keys 下生成 API 密钥。

## Core Concepts

### Event Types
事件类型定义了可预订的会议配置（时长、地点、可用性规则）。每个事件类型都有一个用于预订 URL 的唯一 slug。

### Bookings
预订是在有人预订某个事件类型时创建的已确认约会。每个预订都有一个用于标识的唯一 UID。

### Schedules
日程定义了用户可供预订的时间。用户可以拥有多个具有不同工作时间的日程。

### Slots
时段表示根据事件类型配置和用户可用性可供预订的可用时间窗口。

## Common Operations

### Check Available Slots

在创建预订之前，先检查可用时段：

```http
GET /v2/slots?startTime=2024-01-15T00:00:00Z&endTime=2024-01-22T00:00:00Z&eventTypeId=123&eventTypeSlug=30min
```

查询参数：
- `startTime`（必填）：ISO 8601 格式的范围起始时间
- `endTime`（必填）：ISO 8601 格式的范围结束时间
- `eventTypeId` 或 `eventTypeSlug`：标识事件类型
- `timeZone`：用于显示时段的时区（默认：UTC）

响应包含按日期分组的可用时段。

### Create a Booking

```http
POST /v2/bookings
Content-Type: application/json

{
  "start": "2024-01-15T10:00:00Z",
  "eventTypeId": 123,
  "attendee": {
    "name": "John Doe",
    "email": "john@example.com",
    "timeZone": "America/New_York"
  },
  "meetingUrl": "https://cal.com/team/meeting",
  "metadata": {}
}
```

必填字段：
- `start`：ISO 8601 格式的预订开始时间
- `eventTypeId`：要预订的事件类型的 ID
- `attendee.name`：参与者的全名
- `attendee.email`：参与者的电子邮箱地址
- `attendee.timeZone`：参与者的时区

### Get Bookings

列出预订，可选过滤条件：

```http
GET /v2/bookings?status=upcoming&take=10
```

查询参数：
- `status`：按状态过滤（upcoming、recurring、past、cancelled、unconfirmed）
- `attendeeEmail`：按参与者邮箱过滤
- `eventTypeId`：按事件类型过滤
- `take`：返回结果数量（最多 250）
- `skip`：分页偏移量

### Get a Single Booking

```http
GET /v2/bookings/{bookingUid}
```

### Cancel a Booking

```http
POST /v2/bookings/{bookingUid}/cancel
Content-Type: application/json

{
  "cancellationReason": "Schedule conflict"
}
```

### Reschedule a Booking

```http
POST /v2/bookings/{bookingUid}/reschedule
Content-Type: application/json

{
  "start": "2024-01-16T14:00:00Z",
  "reschedulingReason": "Conflict with another meeting"
}
```

### List Event Types

```http
GET /v2/event-types
```

返回已认证用户的所有事件类型。

### Get a Single Event Type

```http
GET /v2/event-types/{eventTypeId}
```

### Create an Event Type

```http
POST /v2/event-types
Content-Type: application/json

{
  "title": "30 Minute Meeting",
  "slug": "30min",
  "lengthInMinutes": 30,
  "locations": [
    {
      "type": "integration",
      "integration": "cal-video"
    }
  ]
}
```

### List Schedules

```http
GET /v2/schedules
```

### Get Default Schedule

```http
GET /v2/schedules/default
```

### Create a Schedule

```http
POST /v2/schedules
Content-Type: application/json

{
  "name": "Working Hours",
  "timeZone": "America/New_York",
  "isDefault": true,
  "availability": [
    {
      "days": [1, 2, 3, 4, 5],
      "startTime": "09:00",
      "endTime": "17:00"
    }
  ]
}
```

天数从 0 开始索引（0 = 周日，1 = 周一，依此类推）。

### Get Current User

```http
GET /v2/me
```

返回已认证用户的个人资料信息。

## Team and Organization Endpoints

对于团队预订和组织管理，请使用组织范围的端点：

### List Organization Teams

```http
GET /v2/organizations/{orgId}/teams
```

### Get Team Event Types

```http
GET /v2/organizations/{orgId}/teams/{teamId}/event-types
```

### Create Team Booking

团队事件类型支持不同的调度模式：
- `COLLECTIVE`：所有团队成员都必须参加
- `ROUND_ROBIN`：在团队成员之间分配预订

## Webhooks

配置 webhook 以接收实时通知：

### List Webhooks

```http
GET /v2/webhooks
```

### Create a Webhook

```http
POST /v2/webhooks
Content-Type: application/json

{
  "subscriberUrl": "https://your-app.com/webhook",
  "triggers": ["BOOKING_CREATED", "BOOKING_CANCELLED"],
  "active": true
}
```

可用的触发器：
- `BOOKING_CREATED`
- `BOOKING_CANCELLED`
- `BOOKING_RESCHEDULED`
- `BOOKING_CONFIRMED`
- `MEETING_STARTED`
- `MEETING_ENDED`

## Calendar Integration

### List Connected Calendars

```http
GET /v2/calendars
```

### Check Busy Times

```http
GET /v2/calendars/busy-times?startTime=2024-01-15T00:00:00Z&endTime=2024-01-22T00:00:00Z
```

## Error Handling

API 返回标准的 HTTP 状态码：

- `200`：成功
- `201`：已创建
- `400`：错误请求（参数无效）
- `401`：未授权（API 密钥无效或缺失）
- `403`：禁止访问（权限不足）
- `404`：未找到
- `422`：无法处理的实体（验证错误）
- `500`：服务器内部错误

错误响应包含一个 message 字段：

```json
{
  "status": "error",
  "message": "Booking not found"
}
```

## Rate Limiting

该 API 实施了速率限制。如果超出限制，你将收到 `429 Too Many Requests` 响应。请对重试实施指数退避。

## Pagination

列表端点通过 `take` 和 `skip` 参数支持分页：

- `take`：要返回的项目数量（默认：10，最多：250）
- `skip`：要跳过的项目数量

## Best Practices

1. 创建预订前始终先检查时段可用性
2. 存储预订 UID 以备将来使用（取消、改期）
3. 谨慎处理时区转换——始终使用 ISO 8601 格式
4. 实现 webhook 处理程序以接收实时预订更新
5. 缓存事件类型数据以减少 API 调用
6. 对所有 API 调用使用适当的错误处理

## Additional Resources

- [Full API Reference](https://cal.com/docs/api-reference/v2)
- [OpenAPI Specification](https://api.cal.com/v2/docs)
