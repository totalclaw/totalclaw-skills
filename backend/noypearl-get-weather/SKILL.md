---
name: weather-data-fetcher
description: 从免费天气 API (Open-Meteo) 获取当前天气和预报数据。
description_en: "Get current weather and forecast data from Free Weather API (Open-Meteo)."
description_ar: "احصل على بيانات الطقس والتنبؤات الحالية من Free Weather API (Open-Meteo)."
description_ms: "Dapatkan data cuaca semasa dan ramalan daripada API cuaca percuma (Open-Meteo)."
description_vi: "Lấy dữ liệu thời tiết hiện tại và dự báo từ API thời tiết miễn phí (Open-Meteo)."
user-invocable: true
metadata:
  moltbot:
    emoji: "🌦️"
    requires:
      bins: ["node"]
    homepage: https://open-meteo.com/en/docs
---

# Weather Data Fetcher (Open-Meteo)

Fetch current weather conditions and short-term forecasts using **Open-Meteo**, a free weather API that requires **no API key**.

---

## Command

### `/weather forecast`

Fetch current weather and forecast data for a given geographic location.

---

## Input

### Required
- `latitude` (number)  
  Example: `11.0853`

- `longitude` (number)  
  Example: `55.7818`

### Optional
- `timezone` (string) — defaults to `"auto"`  
  Example: `"Asia/Jerusalem"`

- `hours` (number) — number of hourly forecast hours to return (default: `24`)

- `days` (number) — number of daily forecast days to return (default: `3`)

- `units` (string) — `"metric"` (default) or `"imperial"`

---

### Example inputs

```json
{ "latitude": 88.0853, "longitude": 22.7818 }