---
name: aviation-weather
description: |
  从 Aviationweather.gov 获取航空天气数据（METAR、TAF、PIREP）。用于飞行计划、天气简报、检查机场状况或任何与飞行员相关的天气查询。在“METAR”、“TAF”、“航班天气”、“机场天气”、“航空天气”、“飞行员报告”、“PIREP”或特定 ICAO 代码上触发。
description_en: >-
  Fetch aviation weather data (METAR, TAF, PIREP) from Aviationweather.gov. Use for flight planning, weather briefings, checking airport conditions, or any pilot-related weather query. Triggers on "METAR," "TAF," "flight weather," "airport weather," "aviation weather," "pilot report," "PIREP," or specific ICAO codes.
description_ar: >-
  جلب بيانات الطقس الجوي (METAR، TAF، PIREP) من Aviationweather.gov. يُستخدم لتخطيط الرحلات، إحاطات الطقس، فحص ظروف المطار أو أي استعلام طقس متعلق بالطيارين. يُفعّل عند "METAR"، "TAF"، "طقس الرحلة"، "طقس المطار"، "الطقس الجوي"، "تقارير الطيارين"، "PIREP" أو رموز ICAO محددة.
description_ms: >-
  Dapatkan data cuaca penerbangan (METAR, TAF, PIREP) daripada Aviationweather.gov. Digunakan untuk perancangan penerbangan, taklimat cuaca, semakan keadaan lapangan terbang atau sebarang pertanyaan cuaca berkaitan juruterbang. Dicetuskan pada "METAR", "TAF", "cuaca penerbangan", "cuaca lapangan terbang", "cuaca aviasi", "laporan juruterbang", "PIREP" atau kod ICAO tertentu.
description_vi: "Lấy dữ liệu thời tiết hàng không (METAR, TAF, PIREP) từ Aviationweather.gov. Dùng cho lập kế hoạch bay, bản tin thời tiết, kiểm tra tình trạng sân bay hoặc bất kỳ truy vấn thời tiết nào liên quan đến phi công. Kích hoạt trên “METAR”, “TAF”, “thời tiết chuyến bay”, “thời tiết sân bay”, “thời tiết hàng không”, “báo cáo phi công”, “PIREP” hoặc mã ICAO cụ thể."

---

# Aviation Weather

Fetch real-time aviation weather from the FAA's aviationweather.gov API.

## Quick Reference

```bash
# METAR for specific airports
python3 scripts/wx.py KSMO KLAX KVNY

# METAR + TAF
python3 scripts/wx.py KSMO KLAX --metar --taf

# Just TAF
python3 scripts/wx.py KSMO --taf

# PIREPs near a location (lat/lon)
python3 scripts/wx.py --pirep --lat 34.0 --lon -118.4 --radius 100

# Raw output with JSON
python3 scripts/wx.py KSMO --json

# Verbose (show raw METAR text)
python3 scripts/wx.py KSMO -v
```

## Default Airports

When no stations specified, defaults to Santa Monica area: `KSMO`, `KLAX`, `KVNY`

## Flight Categories

- 🟢 VFR - Ceiling >3000ft AGL and visibility >5sm
- 🔵 MVFR - Ceiling 1000-3000ft or visibility 3-5sm
- 🔴 IFR - Ceiling 500-1000ft or visibility 1-3sm
- 🟣 LIFR - Ceiling <500ft or visibility <1sm

## Common SoCal Airports

| Code | Name |
|------|------|
| KSMO | Santa Monica |
| KLAX | Los Angeles Intl |
| KVNY | Van Nuys |
| KBUR | Burbank |
| KTOA | Torrance |
| KSNA | John Wayne |
| KFUL | Fullerton |
| KCMA | Camarillo |
| KOXR | Oxnard |
| KPSP | Palm Springs |

## Options

- `--metar`, `-m`: Fetch METAR (default)
- `--taf`, `-t`: Fetch TAF forecast
- `--pirep`, `-p`: Fetch pilot reports
- `--hours N`: Hours of METAR history (default: 2)
- `--lat`, `--lon`: Location for PIREP search
- `--radius N`: PIREP search radius in nm (default: 100)
- `--verbose`, `-v`: Show raw observation text
- `--json`: Output raw JSON data
