---
name: deen-time
description: 获取全球任何地点的每日伊斯兰祈祷 (Salah) 时间、开斋饭和封斋时间表。支持 15 种以上的计算方法、回历和斋月日历。
description_en: "Get daily Islamic prayer (Salah) times, Iftar and Fasting schedules for any location around the world. Supports more than 15 calculation methods, Hijri and Ramadan calendars."
description_ar: "احصل على أوقات الصلاة الإسلامية اليومية ومواعيد الإفطار والصيام في أي مكان حول العالم. يدعم أكثر من 15 طريقة حسابية، التقويم الهجري والرمضاني."
description_ms: "Dapatkan waktu solat (Salah) harian, jadual iftar dan imsak untuk mana-mana lokasi di dunia. Menyokong lebih 15 kaedah pengiraan, kalendar Hijrah dan Ramadan."
description_vi: "Lấy thời gian cầu nguyện Hồi giáo (Salah) hàng ngày, lịch Iftar và Suhoor cho bất kỳ địa điểm nào trên thế giới. Hỗ trợ hơn 15 phương pháp tính, lịch Hijri và lịch Ramadan."
metadata:
  openclaw:
    requires:
      bins:
        - curl
      env: []
    homepage: https://aladhan.com/prayer-times-api
user-invokable: true
disable-model-invocation: false
---

# Deen Time

Your daily Islamic prayer companion. Provides accurate Salah times (Fajr, Sunrise, Dhuhr, Asr, Maghrib, Isha) for any city or coordinates worldwide. During Ramadan, also provides Suhoor (pre-dawn meal) and Iftar (fast-breaking) schedules with full monthly calendars.

## When to Use This Skill

Use this skill when the user asks about:
- Prayer times for a specific location
- Iftar or Suhoor times
- Ramadan schedule or timetable
- When to break fast or start fasting
- Fajr, Dhuhr, Asr, Maghrib, or Isha times
- Islamic prayer schedule

## How It Works

This skill uses the **Aladhan Prayer Times API** (`https://aladhan.com/prayer-times-api`), a free and reliable public API that requires no authentication.

### Fetching Prayer Times by City

```bash
curl -L "https://api.aladhan.com/v1/timingsByCity?city={CITY}&country={COUNTRY}&method={METHOD}"
```

Replace `{CITY}`, `{COUNTRY}`, and `{METHOD}` with actual values. URL-encode spaces (e.g., `New%20York`). Always use `-L` to follow redirects.

### Fetching Prayer Times by Coordinates

```bash
curl -L "https://api.aladhan.com/v1/timings/{DD-MM-YYYY}?latitude={LAT}&longitude={LNG}&method={METHOD}"
```

Use this when the user provides latitude/longitude or when a city name is ambiguous.

### Fetching a Full Monthly Calendar

```bash
curl -L "https://api.aladhan.com/v1/calendarByCity/{YEAR}/{MONTH}?city={CITY}&country={COUNTRY}&method={METHOD}"
```

Use this for Ramadan schedules. `{MONTH}` is the Gregorian month number (1-12).

## Calculation Methods

The `method` parameter controls prayer time calculation. Pick the most appropriate one based on the user's region:

| Method | Organization | Best For |
|--------|-------------|----------|
| 1 | University of Islamic Sciences, Karachi | Pakistan, Bangladesh, India |
| 2 | Islamic Society of North America (ISNA) | North America |
| 3 | Muslim World League (MWL) | Europe, Far East |
| 4 | Umm Al-Qura University, Makkah | Saudi Arabia, Gulf |
| 5 | Egyptian General Authority of Survey | Africa, Syria, Lebanon |
| 7 | Institute of Geophysics, University of Tehran | Iran |
| 8 | Gulf Region | UAE, Kuwait, Qatar |
| 9 | Kuwait | Kuwait |
| 10 | Qatar | Qatar |
| 11 | Majlis Ugama Islam Singapura | Singapore |
| 12 | Union Organization Islamic de France | France |
| 13 | Diyanet Isleri Baskanligi | Turkey |
| 14 | Spiritual Administration of Muslims of Russia | Russia |
| 15 | Moonsighting Committee Worldwide | Global (moonsighting-based) |

**Defaults**: Use method `2` for North America, `4` for Saudi/Gulf, `3` for Europe, `5` for Africa, `13` for Turkey, `1` for South Asia. If the user doesn't specify a preference, select based on their location.

## API Response Structure

The API returns JSON. The key fields to extract:

```json
{
  "data": {
    "timings": {
      "Fajr": "05:12",
      "Sunrise": "06:30",
      "Dhuhr": "12:15",
      "Asr": "15:30",
      "Maghrib": "18:00",
      "Isha": "19:20",
      "Imsak": "05:02"
    },
    "date": {
      "readable": "19 Feb 2026",
      "hijri": {
        "date": "02-09-1447",
        "month": { "number": 9, "en": "Ramadan" },
        "year": "1447"
      }
    }
  }
}
```

For the calendar endpoint, `data` is an array of day objects with the same structure.

## Presenting Results

### Daily Prayer Times

Display as a clean table:

```
Prayer Times for {City}, {Country}
Date: {Gregorian Date} | {Hijri Date}

| Prayer   | Time   |
|----------|--------|
| Fajr     | 05:12  |
| Sunrise  | 06:30  |
| Dhuhr    | 12:15  |
| Asr      | 15:30  |
| Maghrib  | 18:00  |
| Isha     | 19:20  |

Suhoor: Stop eating before 05:12 (Fajr). Recommended: 05:02 (Imsak).
Iftar: Break fast at 18:00 (Maghrib).
```

### Ramadan Monthly Schedule

For monthly requests, present a condensed table:

```
Ramadan Schedule for {City} — {Year}

| Day | Date       | Suhoor (Imsak) | Fajr  | Iftar (Maghrib) |
|-----|------------|-----------------|-------|-----------------|
| 1   | 17 Feb     | 05:02           | 05:12 | 17:45           |
| 2   | 18 Feb     | 05:01           | 05:11 | 17:46           |
| ... | ...        | ...             | ...   | ...             |
```

### Important Notes to Convey

- **Suhoor** must be completed before Fajr. The Imsak time (typically 10 min before Fajr) is the recommended cutoff.
- **Iftar** is at Maghrib (sunset).
- All times are in the **local timezone** of the requested location.
- If the user doesn't specify a location, ask for their city and country.
- If the user doesn't specify a date, use today's date.

## Example Interactions

**User**: "What are the prayer times for London today?"
→ Call: `curl -L "https://api.aladhan.com/v1/timingsByCity?city=London&country=United%20Kingdom&method=3"`
→ Display all prayer times in a formatted table with both Gregorian and Hijri dates.

**User**: "When is Iftar in Dubai?"
→ Call: `curl -L "https://api.aladhan.com/v1/timingsByCity?city=Dubai&country=United%20Arab%20Emirates&method=4"`
→ Highlight the Maghrib time as the Iftar time.

**User**: "Give me the Ramadan schedule for Istanbul"
→ Determine the Gregorian months that overlap with Ramadan for the current year.
→ Call: `curl -L "https://api.aladhan.com/v1/calendarByCity/2026/2?city=Istanbul&country=Turkey&method=13"` (and March if Ramadan spans two months)
→ Filter to only Ramadan days (check Hijri month = 9 / Ramadan) and present the Suhoor/Iftar table.

**User**: "Suhoor time for New York?"
→ Call: `curl -L "https://api.aladhan.com/v1/timingsByCity?city=New%20York&country=United%20States&method=2"`
→ Show the Imsak and Fajr times. Recommend stopping eating at Imsak (10 min before Fajr).

**User**: "Prayer times for coordinates 21.4225, 39.8262"
→ Call: `curl -L "https://api.aladhan.com/v1/timings/19-02-2026?latitude=21.4225&longitude=39.8262&method=4"`
→ Display full prayer times (these coordinates are Makkah, so use Umm Al-Qura method).

## Privacy and Data Handling

This skill makes **read-only HTTPS requests** to the [Aladhan Prayer Times API](https://aladhan.com/prayer-times-api), a well-known, free, public Islamic prayer times service.

- **Data sent**: Only the city/country name or coordinates provided by the user, plus a calculation method number. No personal data, credentials, or device information is transmitted.
- **Data received**: Prayer times (JSON) for the requested location and date. No tracking, cookies, or user profiling.
- **No authentication**: The API requires no API keys, tokens, or accounts.
- **No data storage**: This skill does not write to disk, store user data, or maintain any state between invocations.
- **Single domain**: All network requests go exclusively to `api.aladhan.com` over HTTPS. No other external endpoints are contacted.

---

## 中文说明

# Deen Time

您的每日伊斯兰祈祷伴侣。为全球任何城市或坐标提供准确的 Salah 时间（Fajr、Sunrise、Dhuhr、Asr、Maghrib、Isha）。在斋月期间，还提供 Suhoor（黎明前的餐食）和 Iftar（开斋）时间表，并附带完整的月历。

## 何时使用本技能

当用户询问以下内容时使用本技能：
- 特定地点的祈祷时间
- Iftar 或 Suhoor 时间
- 斋月日程或时间表
- 何时开斋或开始封斋
- Fajr、Dhuhr、Asr、Maghrib 或 Isha 时间
- 伊斯兰祈祷时间表

## 工作原理

本技能使用 **Aladhan Prayer Times API**（`https://aladhan.com/prayer-times-api`），这是一个免费、可靠且无需身份验证的公共 API。

### 按城市获取祈祷时间

```bash
curl -L "https://api.aladhan.com/v1/timingsByCity?city={CITY}&country={COUNTRY}&method={METHOD}"
```

将 `{CITY}`、`{COUNTRY}` 和 `{METHOD}` 替换为实际值。对空格进行 URL 编码（例如 `New%20York`）。始终使用 `-L` 以跟随重定向。

### 按坐标获取祈祷时间

```bash
curl -L "https://api.aladhan.com/v1/timings/{DD-MM-YYYY}?latitude={LAT}&longitude={LNG}&method={METHOD}"
```

当用户提供经纬度，或城市名称含糊不清时使用此方法。

### 获取完整的月历

```bash
curl -L "https://api.aladhan.com/v1/calendarByCity/{YEAR}/{MONTH}?city={CITY}&country={COUNTRY}&method={METHOD}"
```

用于斋月日程。`{MONTH}` 是公历月份编号（1-12）。

## 计算方法

`method` 参数控制祈祷时间的计算方式。请根据用户所在地区选择最合适的方法：

| 方法 | 机构 | 适用于 |
|--------|-------------|----------|
| 1 | University of Islamic Sciences, Karachi | 巴基斯坦、孟加拉国、印度 |
| 2 | Islamic Society of North America (ISNA) | 北美 |
| 3 | Muslim World League (MWL) | 欧洲、远东 |
| 4 | Umm Al-Qura University, Makkah | 沙特阿拉伯、海湾地区 |
| 5 | Egyptian General Authority of Survey | 非洲、叙利亚、黎巴嫩 |
| 7 | Institute of Geophysics, University of Tehran | 伊朗 |
| 8 | Gulf Region | 阿联酋、科威特、卡塔尔 |
| 9 | Kuwait | 科威特 |
| 10 | Qatar | 卡塔尔 |
| 11 | Majlis Ugama Islam Singapura | 新加坡 |
| 12 | Union Organization Islamic de France | 法国 |
| 13 | Diyanet Isleri Baskanligi | 土耳其 |
| 14 | Spiritual Administration of Muslims of Russia | 俄罗斯 |
| 15 | Moonsighting Committee Worldwide | 全球（基于观月） |

**默认值**：北美使用方法 `2`，沙特/海湾地区使用 `4`，欧洲使用 `3`，非洲使用 `5`，土耳其使用 `13`，南亚使用 `1`。如果用户未指定偏好，请根据其所在地点选择。

## API 响应结构

API 返回 JSON。需要提取的关键字段：

```json
{
  "data": {
    "timings": {
      "Fajr": "05:12",
      "Sunrise": "06:30",
      "Dhuhr": "12:15",
      "Asr": "15:30",
      "Maghrib": "18:00",
      "Isha": "19:20",
      "Imsak": "05:02"
    },
    "date": {
      "readable": "19 Feb 2026",
      "hijri": {
        "date": "02-09-1447",
        "month": { "number": 9, "en": "Ramadan" },
        "year": "1447"
      }
    }
  }
}
```

对于日历端点，`data` 是一个具有相同结构的日对象数组。

## 呈现结果

### 每日祈祷时间

显示为简洁的表格：

```
Prayer Times for {City}, {Country}
Date: {Gregorian Date} | {Hijri Date}

| Prayer   | Time   |
|----------|--------|
| Fajr     | 05:12  |
| Sunrise  | 06:30  |
| Dhuhr    | 12:15  |
| Asr      | 15:30  |
| Maghrib  | 18:00  |
| Isha     | 19:20  |

Suhoor: Stop eating before 05:12 (Fajr). Recommended: 05:02 (Imsak).
Iftar: Break fast at 18:00 (Maghrib).
```

### 斋月月度日程

对于月度请求，呈现一个精简的表格：

```
Ramadan Schedule for {City} — {Year}

| Day | Date       | Suhoor (Imsak) | Fajr  | Iftar (Maghrib) |
|-----|------------|-----------------|-------|-----------------|
| 1   | 17 Feb     | 05:02           | 05:12 | 17:45           |
| 2   | 18 Feb     | 05:01           | 05:11 | 17:46           |
| ... | ...        | ...             | ...   | ...             |
```

### 需要传达的重要提示

- **Suhoor** 必须在 Fajr 之前完成。Imsak 时间（通常比 Fajr 早 10 分钟）是推荐的截止时间。
- **Iftar** 在 Maghrib（日落）时进行。
- 所有时间均为所请求地点的**本地时区**时间。
- 如果用户未指定地点，请询问其城市和国家。
- 如果用户未指定日期，请使用今天的日期。

## 交互示例

**用户**："伦敦今天的祈祷时间是什么？"
→ 调用：`curl -L "https://api.aladhan.com/v1/timingsByCity?city=London&country=United%20Kingdom&method=3"`
→ 以格式化表格显示所有祈祷时间，同时包含公历和回历日期。

**用户**："迪拜的 Iftar 是什么时候？"
→ 调用：`curl -L "https://api.aladhan.com/v1/timingsByCity?city=Dubai&country=United%20Arab%20Emirates&method=4"`
→ 将 Maghrib 时间突出显示为 Iftar 时间。

**用户**："给我伊斯坦布尔的斋月日程"
→ 确定当年与斋月重叠的公历月份。
→ 调用：`curl -L "https://api.aladhan.com/v1/calendarByCity/2026/2?city=Istanbul&country=Turkey&method=13"`（如果斋月跨越两个月，则还需调用 3 月）
→ 仅筛选出斋月的日期（检查回历月份 = 9 / Ramadan）并呈现 Suhoor/Iftar 表格。

**用户**："纽约的 Suhoor 时间？"
→ 调用：`curl -L "https://api.aladhan.com/v1/timingsByCity?city=New%20York&country=United%20States&method=2"`
→ 显示 Imsak 和 Fajr 时间。建议在 Imsak（Fajr 前 10 分钟）停止进食。

**用户**："坐标 21.4225, 39.8262 的祈祷时间"
→ 调用：`curl -L "https://api.aladhan.com/v1/timings/19-02-2026?latitude=21.4225&longitude=39.8262&method=4"`
→ 显示完整的祈祷时间（这些坐标是 Makkah，因此使用 Umm Al-Qura 方法）。

## 隐私与数据处理

本技能向 [Aladhan Prayer Times API](https://aladhan.com/prayer-times-api) 发出**只读 HTTPS 请求**，这是一个知名的、免费的公共伊斯兰祈祷时间服务。

- **发送的数据**：仅包含用户提供的城市/国家名称或坐标，以及一个计算方法编号。不传输任何个人数据、凭据或设备信息。
- **接收的数据**：所请求地点和日期的祈祷时间（JSON）。无跟踪、cookie 或用户画像。
- **无身份验证**：该 API 不需要 API 密钥、令牌或账户。
- **无数据存储**：本技能不写入磁盘、不存储用户数据，也不在调用之间维护任何状态。
- **单一域名**：所有网络请求都仅通过 HTTPS 发往 `api.aladhan.com`。不会联系任何其他外部端点。
