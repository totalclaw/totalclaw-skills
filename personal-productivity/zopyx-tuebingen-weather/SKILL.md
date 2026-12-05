---
name: tuebingen-weather
description: "使用 open-meteo.com 发送蒂宾根每日 08:00 天气预报。当 Master 需要本地存储并通过 Telegram 转发的自动摘要（当前状况 + 今天的最高/最低价 + 降雨机会）时使用。"
description_en: "Send Tübingen daily 08:00 weather forecast with open-meteo.com. Used when the Master requires an automatic summary (current conditions + today's high/low + rain chance) stored locally and forwarded via Telegram."
description_ar: "أرسل توقعات الطقس إلى توبنجن يوميًا في الساعة 08:00 عبر open-meteo.com. يُستخدم عندما يتطلب برنامج Master ملخصًا تلقائيًا (الظروف الحالية + أعلى/أدنى مستوى اليوم + فرصة هطول الأمطار) يتم تخزينه محليًا وإرساله عبر Telegram."
description_ms: "Gunakan open-meteo.com untuk menghantar ramalan cuaca harian Tübingen pada 08:00. Gunakan apabila Master memerlukan ringkasan automatik yang disimpan secara setempat dan dimajukan melalui Telegram (keadaan semasa + suhu maks/min hari ini + peluang hujan)."
description_vi: "Gửi dự báo thời tiết hàng ngày lúc 08:00 cho Tübingen bằng open-meteo.com. Sử dụng khi Master cần bản tóm tắt tự động (tình trạng hiện tại + nhiệt độ cao/thấp hôm nay + khả năng mưa) được lưu cục bộ và chuyển tiếp qua Telegram."

---

# Tübingen Weather

## Überblick
Dieses Skill liefert eine tägliche Wetterzusammenfassung für Tübingen (Open-Meteo API, keine API-Keys). Output: kompakte Text-Zusammenfassung mit aktuellem Zustand, Tagesminimum/-maximum und Regenwahrscheinlichkeit.

## Quick Start
1. **Manuell abrufen**
   ```bash
   python3 skills/tuebingen-weather/scripts/fetch_tuebingen_weather.py \
     --output data/weather/$(date +%F)_tuebingen.txt
   ```
   -> gibt die Zusammenfassung aus und speichert sie optional.

2. **Ohne Datei** (nur Konsole/Telegram):
   ```bash
   python3 skills/tuebingen-weather/scripts/fetch_tuebingen_weather.py
   ```

## Automatisierter 08:00-Versand
1. **Cron-Job anlegen**
   ```bash
   openclaw cron add <<'JSON'
   {
     "name": "tuebingen-weather-08",
     "schedule": { "kind": "cron", "expr": "0 8 * * *", "tz": "Europe/Berlin" },
     "sessionTarget": "isolated",
     "payload": {
       "kind": "agentTurn",
       "model": "default",
       "message": "Run `python3 skills/tuebingen-weather/scripts/fetch_tuebingen_weather.py --output data/weather/$(date +%F)_tuebingen.txt`. Send Master the stdout summary + mention the saved file. Report errors if the command fails."
     }
   }
   JSON
   ```
2. **Überblick**
   - Speichert Textdateien unter `data/weather/YYYY-MM-DD_tuebingen.txt` (frei anpassbar).
   - Cron-Bot postet jeden Morgen um 08:00 automatisch die Nachricht.

## Hinweise
- Script nutzt nur Stdlib (`urllib`, `json`). Kein pip install nötig.
- Wettercodes → deutsche Beschreibung in `WEATHER_CODES`.
- Zeitzone: `Europe/Berlin` – passt sich automatisch Sommer/Winter an.
- Anpassungen (weitere Felder, z. B. Böen, UV) einfach im Script ergänzen.

## Ressourcen
- `scripts/fetch_tuebingen_weather.py` – CLI-Skript für Open-Meteo.
