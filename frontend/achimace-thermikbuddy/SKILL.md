---
name: soaring-weather
description: |
  滑翔机和热预报以及热评分 (0-10)。当用户询问滑翔天气、热气流、越野飞行条件、滑翔机或滑翔伞飞行天气时使用此技能 - 甚至是间接询问，例如“周六值得飞行吗？”、“热气流会是什么样？”、“周末滑翔天气？”或者“我可以在周日乘坐跨国航班吗？”或“查看韦尔登费尔斯天气”。该技能调用 Open-Meteo (ICON-D2) 并提供专业评估，包括日常活动、爬升值、基本高度、高山特征（焚风、斜坡飞行）和警告。
description_en: >-
  Glider and thermal forecasting with thermal ratings (0-10). Use this skill when the user asks about soaring weather, thermals, cross-country flying conditions, glider or paraglider flying weather — even indirectly, such as "is it worth flying on Saturday?", "what will the thermals be like?", "soaring weather this weekend?", "can I do a cross-country flight on Sunday?", or "check the weather in Weldonfels". The skill calls Open-Meteo (ICON-D2) and provides a professional assessment including daily activity, climb values, base height, alpine features (foehn, slope soaring), and warnings.
description_ar: >-
  توقعات الطيران الشراعي والتصعيد الحراري مع تقييم حراري (0-10). تُستخدم هذه المهارة عندما يسأل المستخدم عن طقس الطيران الشراعي أو التصعيد الحراري أو ظروف الطيران عبر البلاد أو الطيران بالمظلات الشراعية — حتى بشكل غير مباشر، مثل "هل يستحق الطيران يوم السبت؟"، "كيف سيكون التصعيد الحراري؟"، "طقس الطيران الشراعي في عطلة نهاية الأسبوع؟"، "هل يمكنني القيام برحلة عبر البلاد يوم الأحد؟"، أو "تحقّق من طقس فيلدنفيلس". تستدعي المهارة Open-Meteo (ICON-D2) وتقدّم تقييماً احترافياً يشمل الأنشطة اليومية وقيم الصعود والارتفاع الأساسي وخصائص جبال الألب (الفهن والطيران على المنحدرات) والتحذيرات.
description_ms: >-
  Ramalan glider dan terma serta skor terma (0-10). Gunakan Kemahiran ini apabila pengguna bertanya tentang cuaca meluncur, terma, keadaan penerbangan merentas desa, cuaca penerbangan glider atau paraglider - malah pertanyaan tidak langsung seperti "Adakah berbaloi terbang pada Sabtu?", "Bagaimana rupa terma?", "Cuaca meluncur hujung minggu?" atau "Bolehkah saya menaiki penerbangan antara negara pada Ahad?" atau "Semak cuaca Wildenfehls". Kemahiran ini memanggil Open-Meteo (ICON-D2) dan menyediakan penilaian profesional termasuk aktiviti harian, nilai pendakian, ketinggian asas, ciri alpine (foehn, penerbangan cerun) dan amaran.
description_vi: "Tàu lượn và dự báo nhiệt cùng điểm nhiệt (0-10). Dùng Kỹ năng này khi người dùng hỏi về thời tiết bay lượn, dòng nhiệt, điều kiện bay đường dài, thời tiết bay tàu lượn hoặc dù lượn - kể cả câu hỏi gián tiếp như “Thứ Bảy có đáng bay không?”, “Dòng nhiệt sẽ thế nào?”, “Thời tiết bay lượn cuối tuần?” hoặc “Tôi có thể bay chuyến xuyên quốc gia vào Chủ Nhật không?” hoặc “Xem thời tiết Werdenfels”. Kỹ năng này gọi Open-Meteo (ICON-D2) và cung cấp đánh giá chuyên nghiệp, bao gồm hoạt động hàng ngày, giá trị leo cao, độ cao cơ bản, đặc điểm núi cao (gió phơn, bay sườn) và cảnh báo."
version: 2.0.0
---

# Soaring Weather – Thermikvorhersage für Segelflieger v2.0

Scoring-Engine mit 11 gewichteten Parametern inkl. Windscherung, Höhenfeuchte,
Föhn-Erkennung, Hangflug-Bonus und Gewittersicherheits-Cap.

## Schritt 1: Region erfragen

```bash
python3 {baseDir}/scripts/run_forecast.py --list-regions
```

Stelle dem User die Optionen zur Auswahl:

> Für welche Region möchtest du die Thermikvorhersage?
> 1. 🏔️ Werdenfels / Bayerischer Alpenordrand
> 2. 🏔️ Inntal / Nordtiroler Alpen
> 3. ⛰️ Schwäbische Alb
> 4. 🌲 Schwarzwald
> 5. 🌾 Norddeutsches Flachland
> 6. 📍 Eigene Koordinaten eingeben

Falls der User bereits eine Region nennt, überspringe die Frage.

## Schritt 2: Vorhersage abrufen

```bash
python3 {baseDir}/scripts/run_forecast.py --region <region_id> [--days 3]
```

Oder mit eigenen Koordinaten:

```bash
python3 {baseDir}/scripts/run_forecast.py --lat <lat> --lon <lon> --name "Name"
```

Das Script gibt JSON auf stdout aus, Logs auf stderr.

## Schritt 3: Ergebnis formatieren

### Tagesübersicht (pro Tag)

```
[Emoji] THERMIK-VORHERSAGE – [Standortname]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📅 [Wochentag], [Datum]
🏆 SCORE: [X]/10 — [Label]

🌡️ Thermik-Kern:
   Steigwerte: ~[X] m/s | Basis: [X]m MSL | BLH: [X]m AGL
   CAPE max: [X] J/kg

💨 Wind: ⌀[X] km/h | Windscherung: [X] km/h (10m→850hPa)
💧 Höhenluft (700hPa): [X]% r.F. → [trocken/normal/feucht]
🌍 Boden: [Feuchte-Bewertung]

[🏔️ Hangflug-Bonus: +X Punkte – Nordwindlage günstig]  ← nur wenn relevant
[⚠️ Warnungen]

📊 Tagesablauf:
   09-12: [◉◉◉◎◎] ~[X]m/s · BLH [X]m
   12-15: [◉◉◉◉◎] ~[X]m/s · BLH [X]m
   15-18: [◉◉◉◉◉] ~[X]m/s · BLH [X]m
   18-20: [◉◉◎◎◎] ~[X]m/s · BLH [X]m
```

### Score-Emoji und Labels
- 0–2:  ❌ Kein Segelflugwetter
- 2–4:  🌥️ Eingeschränkt
- 4–6:  ⛅ Ordentlicher Tag
- 6–8:  ☀️ Guter Tag
- 8–10: 🔥 Hammertag!

### Wichtige Warnungstypen
- 🔴 FÖHN: Score gecappt, Turbulenz am Alpenrand
- 🔴 Gewittergefahr (CAPE >2000 oder LI <-6): Score hard cap bei 4.5
- 🔴 Cb-Gefahr: Feuchte 700hPa >65% + CAPE >800 → Score -2
- ⚠️ Überentwicklung: Früh starten, 14:00 landen
- ⚠️ Windscherung >30 km/h: Thermikschläuche destabilisiert

### Hangflug-Bonus (nur Alpen)
Wird angezeigt wenn Score >0 Bonus. Erkläre kurz die Windrichtung.
Kein Bonus bei Föhn oder Niederschlag.

## Schritt 4: Links anbieten

Am Ende immer:
- DHV Wetter: https://www.dhv.de/wetter/dhv-wetter/
- SkySight: https://skysight.io
- TopMeteo: https://europe.topmeteo.eu/de/
- DWD Segelflug: https://www.dwd.de/DE/fachnutzer/luftfahrt/kg_segel/segel_node.html
- Soaringmeteo (WRF 2km): https://soaringmeteo.org/v2
- aufwin.de: https://aufwin.de

## Parameter-Details

→ Siehe `{baseDir}/references/scoring_params.md` für alle Schwellwerte,
  Gewichte, Formeln und Regionstypen.

## Kurzübersicht Scoring-Parameter

| Parameter              | Gewicht | Besonderheit                          |
|------------------------|---------|---------------------------------------|
| Grenzschichthöhe BLH   | 18%     | Wichtigster Einzelparameter           |
| CAPE                   | 12%     | Hard cap bei >2000 J/kg               |
| Bewölkung low+mid      | 12%     | Cu-Thermik-Bonus bei 15–50%           |
| Direkte Strahlung      | 10%     | Antrieb der Thermik                   |
| Lifted Index           | 8%      | Hard cap bei <-6                      |
| Wind 10m               | 8%      | Zu stark = schlecht                   |
| Bodenfeuchte           | 8%      | Trockener Boden = bessere Thermik     |
| **Windscherung →850hPa** | **7%** | **NEU: zerzaust Thermikschläuche**    |
| **RH 700hPa**          | **7%**  | **NEU: Cb-Früherkennung**             |
| Vortages-Regen         | 5%      | —                                     |
| Spread T-Td            | 5%      | Wolkenbasishöhe                       |
