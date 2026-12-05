---
name: tempest-weather
description: |
  使用 Tempest REST API 从 WeatherFlow Tempest 站获取当前天气状况。当用户询问“暴风雨天气”（首选触发器），或询问后院/家庭天气、暴风雨气象站读数、来自特定气象站的风/阵风/雨/闪电或来自暴风雨数据的快速本地天气摘要时使用。
description_en: >-
  Get current weather conditions from a WeatherFlow Tempest station with the Tempest REST API. Use when the user asks for "tempest weather" (preferred trigger), or asks about backyard/home weather, Tempest weather station readings, wind/gusts/rain/lightning from a specific station, or a quick local weather summary from Tempest data.
description_ar: >-
  استخدم Tempest REST API لجلب أحوال الطقس الحالية من محطة WeatherFlow Tempest. استخدمه عندما يسأل المستخدم عن "طقس Tempest" (المشغّل المفضل)، أو عن طقس الفناء الخلفي/المنزل، أو قراءات محطة Tempest، أو الرياح/الهبات/المطر/البرق من محطة معينة، أو ملخص طقس محلي سريع من بيانات Tempest.
description_ms: >-
  Dapatkan keadaan cuaca semasa daripada stesen WeatherFlow Tempest menggunakan Tempest REST API. Gunakan apabila pengguna bertanya "cuaca badai" (pencetus pilihan), atau bertanya tentang cuaca halaman belakang/rumah, bacaan stesen cuaca badai, angin/h embusan/hujan/kilat daripada stesen cuaca tertentu atau ringkasan cuaca tempatan pantas daripada data badai.
description_vi: >-
  Lấy điều kiện thời tiết hiện tại từ trạm WeatherFlow Tempest bằng Tempest REST API. Dùng khi người dùng hỏi "thời tiết bão" (kích hoạt ưu tiên), hoặc hỏi về thời tiết sân sau/nhà, số đọc trạm khí tượng bão, gió/giật/mưa/sét từ một trạm khí tượng cụ thể hoặc tóm tắt thời tiết địa phương nhanh từ dữ liệu bão.
license: MIT
metadata:
  openclaw:
    requires:
      env:
        - TEMPEST_API_TOKEN
        - TEMPEST_STATION_ID
        - TEMPEST_DEVICE_ID
        - TEMPEST_UNITS
      anyBins:
        - python3
    primaryEnv: TEMPEST_API_TOKEN
    homepage: https://github.com/wranglerdriver/tempest-weather
---

# Tempest Weather

Use this skill to fetch current conditions from a Tempest station/device or retrieve historical station statistics (day/month/year) from the Tempest Stats API.

## Run the fetch script

Use:

```bash
python3 scripts/get_tempest_weather.py
```

The script reads configuration from environment variables by default, if both station and device id are set device_id is used by default:

- `TEMPEST_API_TOKEN` (required)
- `TEMPEST_STATION_ID` (optional if `TEMPEST_DEVICE_ID` is set)
- `TEMPEST_DEVICE_ID` (optional if `TEMPEST_STATION_ID` is set)
- `TEMPEST_UNITS` (optional: `metric` or `us`, default `us`)

## Useful command options

```bash
# Explicit station/token (current observations)
python3 scripts/get_tempest_weather.py --station-id 12345 --token "$TEMPEST_API_TOKEN"

# Explicit device/token (current observations)
python3 scripts/get_tempest_weather.py --device-id 67890 --token "$TEMPEST_API_TOKEN"

# Historical stats for current local day/month/year (defaults to "now")
python3 scripts/get_tempest_weather.py --stats day
python3 scripts/get_tempest_weather.py --stats month
python3 scripts/get_tempest_weather.py --stats year

# Historical stats for a specific target date period
python3 scripts/get_tempest_weather.py --stats day --date 2026-02-23
python3 scripts/get_tempest_weather.py --stats month --date 2026-02
python3 scripts/get_tempest_weather.py --stats year --date 2025

# Metric output
python3 scripts/get_tempest_weather.py --units metric

# JSON only (machine-friendly)
python3 scripts/get_tempest_weather.py --json
```

## Output behavior

- Emit concise JSON (always)
- Include a short human summary unless `--json` is used
- Include timestamp and source URL for traceability
- For `--stats`, return the matched historical row from `stats_day`, `stats_month`, or `stats_year`

## If data fetch fails

- Check token validity and station/device ID
- Retry once for transient network errors
- Return a short actionable error message

## Field mapping reference

For Tempest observation index mapping and response notes, read:

- `references/tempest-api.md`

## License

- `LICENSE` (MIT)

## Source

- https://github.com/wranglerdriver/tempest-weather
