---
name: dc-weather
description: 使用 Open-Meteo API 检查华盛顿特区的天气。当用户询问华盛顿特区的天气、当前状况或需要华盛顿特区的天气预报时使用。
description_en: "Check the weather in Washington, DC using Open-Meteo API. Used when a user asks about the weather in Washington, DC, current conditions, or needs a weather forecast for Washington, DC."
description_ar: "تحقق من الطقس في واشنطن العاصمة باستخدام Open-Meteo API. يُستخدم عندما يسأل المستخدم عن الطقس في واشنطن العاصمة، أو الظروف الحالية، أو يحتاج إلى توقعات الطقس لواشنطن العاصمة."
description_ms: "Gunakan Open-Meteo API untuk menyemak cuaca di Washington DC. Gunakan apabila pengguna bertanya tentang cuaca di Washington DC, keadaan semasa atau memerlukan ramalan cuaca Washington DC."
description_vi: "Sử dụng Open-Meteo API để kiểm tra thời tiết ở Washington D.C. Dùng khi người dùng hỏi về thời tiết Washington D.C., điều kiện hiện tại hoặc cần dự báo thời tiết Washington D.C."

---

# DC Weather Skill

Get Washington DC weather without API keys using Open-Meteo.

## Quick Check

```bash
curl -s "https://api.open-meteo.com/v1/forecast?latitude=38.9072&longitude=-77.0369&current_weather=true&temperature_unit=fahrenheit" | jq -r '"DC: \(.current_weather.temperature)°F, wind \(.current_weather.windspeed) mph, code \(.current_weather.weathercode)"'
```

## Weather Codes

| Code | Condition |
|------|-----------|
| 0 | Clear |
| 1-3 | Partly cloudy |
| 45-48 | Fog |
| 51-57 | Drizzle |
| 61-67 | Rain |
| 71-77 | Snow |
| 95-99 | Thunderstorm |

## Pretty Format

```bash
curl -s "https://api.open-meteo.com/v1/forecast?latitude=38.9072&longitude=-77.0369&current_weather=true&temperature_unit=fahrenheit" | jq -r '"\n🌤️ Washington, DC\n━━━━━━━━━━━━━━\n🌡️  \(.current_weather.temperature)°F\n💨  Wind: \(.current_weather.windspeed) mph\n🌪️  Code: \(.current_weather.weathercode)\n"'
```