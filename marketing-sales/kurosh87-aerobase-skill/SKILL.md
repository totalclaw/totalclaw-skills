---
name: aerobase-flights
description: 通过时差影响分析来搜索、评分和比较航班。
description_en: "Search, rate and compare flights with jet lag analysis."
description_ar: "بحث وتقييم ومقارنة الرحلات الجوية مع تحليل اضطراب الرحلات الجوية الطويلة."
description_ms: "Cari, nilai dan bandingkan penerbangan melalui analisis kesan perbezaan masa."
description_vi: "Tìm kiếm, chấm điểm và so sánh chuyến bay thông qua phân tích ảnh hưởng của chênh lệch múi giờ."
homepage: https://aerobase.app
metadata:
  openclaw:
    requires:
      env:
        - AEROBASE_API_KEY
    primaryEnv: AEROBASE_API_KEY
---

# Aerobase Flights Skill

Search and analyze flights with jetlag scoring for healthier travel.

## Authentication

Set `AEROBASE_API_KEY` as an environment variable:

```bash
export AEROBASE_API_KEY="ak_xxxxxxxx"
```

Get your API key from https://aerobase.app/connect

## API Base URL

```
https://aerobase.app/api
```

## Tools

---

### 1. Search Flights

Find flights between destinations with jetlag scoring.

**Command:**
```bash
curl -X POST https://aerobase.app/api/v1/flights/search \
  -H "Authorization: Bearer $AEROBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "from": "LAX",
    "to": "NRT",
    "date": "2026-04-15",
    "cabin": "economy",
    "sort": "jetlag",
    "limit": 10
  }'
```

**Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| from | string | Origin IATA code (e.g., LAX) |
| to | string | Destination IATA code (e.g., NRT) |
| date | string | Departure date (YYYY-MM-DD) |
| returnDate | string | Optional return date |
| cabin | string | economy, premium_economy, business, first |
| sort | string | jetlag, price, duration |
| limit | number | Results to return (free=5, pro=50) |

**Response includes:** flight details + jetlag_score, recovery_days, direction

---

### 2. Score a Flight

Get detailed jetlag analysis for a specific flight.

**Command:**
```bash
curl -X POST https://aerobase.app/api/v1/flights/score \
  -H "Authorization: Bearer $AEROBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "from": "LAX",
    "to": "NRT",
    "departure": "2026-04-15T08:00:00-07:00",
    "arrival": "2026-04-16T14:30:00+09:00",
    "cabin": "business"
  }'
```

**Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| from | string | Origin IATA code |
| to | string | Destination IATA code |
| departure | string | ISO 8601 with offset |
| arrival | string | ISO 8601 with offset |
| cabin | string | economy, premium_economy, business, first |
| chronotype | string | early_bird, night_owl, normal |

**Response includes:**
- score (0-100, higher is better)
- tier: excellent|good|moderate|poor|severe
- recovery_days
- direction: east|west
- timezone_shift_hours
- breakdown (timezoneShift, departureTime, arrivalTime, duration, cabinComfort)
- strategies (departure, arrival, shift, recovery)
- tips

---

### 3. Compare Flights

Compare 2-10 flights side by side.

**Command:**
```bash
curl -X POST https://aerobase.app/api/v1/flights/compare \
  -H "Authorization: Bearer $AEROBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "flights": [
      {"from": "JFK", "to": "LHR", "departure": "2026-04-15T18:00:00-04:00", "arrival": "2026-04-16T07:00:00+01:00", "label": "Evening departure"},
      {"from": "JFK", "to": "LHR", "departure": "2026-04-15T22:00:00-04:00", "arrival": "2026-04-16T11:00:00+01:00", "label": "Red-eye"}
    ]
  }'
```

---

### 4. Recovery Plan

Generate personalized jetlag recovery plan.

**Command:**
```bash
curl -X POST https://aerobase.app/api/v1/recovery/plan \
  -H "Authorization: Bearer $AEROBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "from": "LAX",
    "to": "NRT",
    "departure": "2026-04-15T08:00:00-07:00",
    "arrival": "2026-04-16T14:30:00+09:00",
    "arrival_commitments": [
      {"event": "Board Meeting", "time": "2026-04-17T09:00:00+09:00"}
    ]
  }'
```

**Response includes:**
- pre_flight_schedule (days before departure)
- during_flight recommendations
- post_arrival_schedule
- commitment_risks (if meetings provided)

---

### 5. Get Travel Deals

Find jetlag-scored travel deals.

**Command:**
```bash
curl "https://aerobase.app/api/v1/deals?departure=LAX&max_price=600&sort=jetlag_score&limit=10" \
  -H "Authorization: Bearer $AEROBASE_API_KEY"
```

**Parameters:**
| Parameter | Type | Description |
|-----------|------|-------------|
| departure | string | Origin IATA code |
| destination | string | Destination IATA code |
| max_price | number | Maximum price in USD |
| sort | string | value_score, price, jetlag_score, newest |
| limit | number | Results (free=3, pro=50) |

---

### 6. Airport Info

Get airport details with facilities.

**Command:**
```bash
curl "https://aerobase.app/api/v1/airports/JFK" \
  -H "Authorization: Bearer $AEROBASE_API_KEY"
```

---

### 7. Hotel Search

Find jetlag-friendly hotels near airport.

**Command:**
```bash
curl "https://aerobase.app/api/v1/hotels?airport=NRT&jetlagFriendly=true" \
  -H "Authorization: Bearer $AEROBASE_API_KEY"
```

---

### 8. Lounge Search

Find airport lounges.

**Command:**
```bash
curl "https://aerobase.app/api/v1/lounges?airport=LHR" \
  -H "Authorization: Bearer $AEROBASE_API_KEY"
```

---

### 9. Itinerary Analysis

Analyze multi-leg trips for cumulative jetlag.

**Command:**
```bash
curl -X POST https://aerobase.app/api/v1/itinerary/analyze \
  -H "Authorization: Bearer $AEROBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "legs": [
      {"from": "LAX", "to": "NRT", "departure": "...", "arrival": "..."},
      {"from": "NRT", "to": "SIN", "departure": "...", "arrival": "..."}
    ]
  }'
```

---

## Jetlag Score Guide

| Score | Tier | Recovery |
|-------|------|----------|
| 80-100 | Excellent | 0-2 days |
| 60-79 | Good | 2-3 days |
| 40-59 | Moderate | 3-5 days |
| 20-39 | Poor | 5-7 days |
| 0-19 | Severe | 7+ days |

## Response Format

All responses:

```json
{
  "data": { ... },
  "meta": {
    "request_id": "uuid",
    "tier": "free|pro|concierge|api",
    "calls_remaining": 95,
    "latency_ms": 234
  }
}
```

## Error Handling

Common error codes:
- INVALID_API_KEY - Check your API key
- VALIDATION_ERROR - Invalid parameters
- RATE_LIMIT_EXCEEDED - Upgrade tier
- TIER_REQUIRED - Endpoint needs higher tier

## Rate Limits

| Tier | Daily Calls |
|------|-------------|
| Free | 100 |
| Pro | 1,000 |
| Concierge | 10,000 |
| API | Unlimited |

## Presenting Results

Show the jetlag score prominently:

```
✈️ UA870 LAX → NRT
   Score: 72/100 (Good) | Recovery: 3 days
   Dep: 11:00 AM | Arr: 2:30 PM (+1 day)
   💡 Red-eye aligns with natural sleep
```

## Tips

- Always lead with the jetlag score
- Recommend flights with scores 60+ for business travel
- For important meetings, flag if score < 50
- Sort searches by "jetlag" for healthiest options

---

## 中文说明

# Aerobase Flights 技能

通过时差（jetlag）评分搜索和分析航班，以实现更健康的出行。

## 认证

将 `AEROBASE_API_KEY` 设置为环境变量：

```bash
export AEROBASE_API_KEY="ak_xxxxxxxx"
```

从 https://aerobase.app/connect 获取你的 API 密钥

## API 基础 URL

```
https://aerobase.app/api
```

## 工具

---

### 1. 搜索航班（Search Flights）

查找目的地之间的航班，并附带时差评分。

**命令：**
```bash
curl -X POST https://aerobase.app/api/v1/flights/search \
  -H "Authorization: Bearer $AEROBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "from": "LAX",
    "to": "NRT",
    "date": "2026-04-15",
    "cabin": "economy",
    "sort": "jetlag",
    "limit": 10
  }'
```

**参数：**
| Parameter | Type | Description |
|-----------|------|-------------|
| from | string | 出发地 IATA 代码（例如 LAX） |
| to | string | 目的地 IATA 代码（例如 NRT） |
| date | string | 出发日期（YYYY-MM-DD） |
| returnDate | string | 可选的返程日期 |
| cabin | string | economy、premium_economy、business、first |
| sort | string | jetlag、price、duration |
| limit | number | 返回结果数（free=5, pro=50） |

**响应包含：** 航班详情 + jetlag_score、recovery_days、direction

---

### 2. 为航班评分（Score a Flight）

为某个特定航班获取详细的时差分析。

**命令：**
```bash
curl -X POST https://aerobase.app/api/v1/flights/score \
  -H "Authorization: Bearer $AEROBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "from": "LAX",
    "to": "NRT",
    "departure": "2026-04-15T08:00:00-07:00",
    "arrival": "2026-04-16T14:30:00+09:00",
    "cabin": "business"
  }'
```

**参数：**
| Parameter | Type | Description |
|-----------|------|-------------|
| from | string | 出发地 IATA 代码 |
| to | string | 目的地 IATA 代码 |
| departure | string | 带时区偏移的 ISO 8601 |
| arrival | string | 带时区偏移的 ISO 8601 |
| cabin | string | economy、premium_economy、business、first |
| chronotype | string | early_bird、night_owl、normal |

**响应包含：**
- score（0-100，越高越好）
- tier：excellent|good|moderate|poor|severe
- recovery_days
- direction：east|west
- timezone_shift_hours
- breakdown（timezoneShift、departureTime、arrivalTime、duration、cabinComfort）
- strategies（departure、arrival、shift、recovery）
- tips

---

### 3. 比较航班（Compare Flights）

并排比较 2-10 个航班。

**命令：**
```bash
curl -X POST https://aerobase.app/api/v1/flights/compare \
  -H "Authorization: Bearer $AEROBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "flights": [
      {"from": "JFK", "to": "LHR", "departure": "2026-04-15T18:00:00-04:00", "arrival": "2026-04-16T07:00:00+01:00", "label": "Evening departure"},
      {"from": "JFK", "to": "LHR", "departure": "2026-04-15T22:00:00-04:00", "arrival": "2026-04-16T11:00:00+01:00", "label": "Red-eye"}
    ]
  }'
```

---

### 4. 恢复计划（Recovery Plan）

生成个性化的时差恢复计划。

**命令：**
```bash
curl -X POST https://aerobase.app/api/v1/recovery/plan \
  -H "Authorization: Bearer $AEROBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "from": "LAX",
    "to": "NRT",
    "departure": "2026-04-15T08:00:00-07:00",
    "arrival": "2026-04-16T14:30:00+09:00",
    "arrival_commitments": [
      {"event": "Board Meeting", "time": "2026-04-17T09:00:00+09:00"}
    ]
  }'
```

**响应包含：**
- pre_flight_schedule（出发前若干天）
- during_flight 建议
- post_arrival_schedule
- commitment_risks（如果提供了会议安排）

---

### 5. 获取出行优惠（Get Travel Deals）

查找带时差评分的出行优惠。

**命令：**
```bash
curl "https://aerobase.app/api/v1/deals?departure=LAX&max_price=600&sort=jetlag_score&limit=10" \
  -H "Authorization: Bearer $AEROBASE_API_KEY"
```

**参数：**
| Parameter | Type | Description |
|-----------|------|-------------|
| departure | string | 出发地 IATA 代码 |
| destination | string | 目的地 IATA 代码 |
| max_price | number | 最高价格（美元） |
| sort | string | value_score、price、jetlag_score、newest |
| limit | number | 结果数（free=3, pro=50） |

---

### 6. 机场信息（Airport Info）

获取机场详情及设施。

**命令：**
```bash
curl "https://aerobase.app/api/v1/airports/JFK" \
  -H "Authorization: Bearer $AEROBASE_API_KEY"
```

---

### 7. 酒店搜索（Hotel Search）

查找机场附近的时差友好型酒店。

**命令：**
```bash
curl "https://aerobase.app/api/v1/hotels?airport=NRT&jetlagFriendly=true" \
  -H "Authorization: Bearer $AEROBASE_API_KEY"
```

---

### 8. 休息室搜索（Lounge Search）

查找机场休息室。

**命令：**
```bash
curl "https://aerobase.app/api/v1/lounges?airport=LHR" \
  -H "Authorization: Bearer $AEROBASE_API_KEY"
```

---

### 9. 行程分析（Itinerary Analysis）

分析多段行程的累积时差。

**命令：**
```bash
curl -X POST https://aerobase.app/api/v1/itinerary/analyze \
  -H "Authorization: Bearer $AEROBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "legs": [
      {"from": "LAX", "to": "NRT", "departure": "...", "arrival": "..."},
      {"from": "NRT", "to": "SIN", "departure": "...", "arrival": "..."}
    ]
  }'
```

---

## 时差评分指南

| Score | Tier | Recovery |
|-------|------|----------|
| 80-100 | Excellent | 0-2 天 |
| 60-79 | Good | 2-3 天 |
| 40-59 | Moderate | 3-5 天 |
| 20-39 | Poor | 5-7 天 |
| 0-19 | Severe | 7+ 天 |

## 响应格式

所有响应：

```json
{
  "data": { ... },
  "meta": {
    "request_id": "uuid",
    "tier": "free|pro|concierge|api",
    "calls_remaining": 95,
    "latency_ms": 234
  }
}
```

## 错误处理

常见错误码：
- INVALID_API_KEY - 检查你的 API 密钥
- VALIDATION_ERROR - 参数无效
- RATE_LIMIT_EXCEEDED - 升级档位
- TIER_REQUIRED - 该端点需要更高档位

## 速率限制

| Tier | Daily Calls |
|------|-------------|
| Free | 100 |
| Pro | 1,000 |
| Concierge | 10,000 |
| API | 无限制 |

## 呈现结果

把时差评分显著地展示出来：

```
✈️ UA870 LAX → NRT
   Score: 72/100 (Good) | Recovery: 3 days
   Dep: 11:00 AM | Arr: 2:30 PM (+1 day)
   💡 Red-eye aligns with natural sleep
```

## 提示

- 始终以时差评分开头
- 对于商务出行，推荐评分 60+ 的航班
- 对于重要会议，若评分 < 50 则给出提示
- 将搜索按 "jetlag" 排序以获得最健康的选项
