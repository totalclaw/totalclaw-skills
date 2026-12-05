---
name: ramadan-times
description: 智能斋月时间技能可自动检测位置，以用户语言提供准确的开斋节/开斋节时间，并支持全球 100 多个城市。支持土耳其语、英语、阿拉伯语等。
description_en: "Smart Ramadan time skill automatically detects location to provide accurate Eid/Eid times in user language and supports over 100 cities worldwide. Supports Turkish, English, Arabic, etc."
description_ar: "تكتشف مهارة توقيت رمضان الذكية الموقع تلقائيًا لتوفير أوقات السحور/الإفطار الدقيقة بلغة المستخدم، وتدعم أكثر من 100 مدينة حول العالم. تدعم التركية والإنجليزية والعربية وغيرها."
description_ms: "Kemahiran masa Ramadan pintar boleh mengesan lokasi secara automatik, menyediakan waktu sahur/berbuka yang tepat dalam bahasa pengguna, dan menyokong lebih 100 bandar di seluruh dunia. Menyokong bahasa Turki, Inggeris, Arab dan lain-lain."
description_vi: "Kỹ năng giờ Ramadan thông minh tự động phát hiện vị trí, cung cấp giờ Iftar/Eid chính xác bằng ngôn ngữ người dùng, hỗ trợ hơn 100 thành phố toàn cầu. Hỗ trợ tiếng Thổ Nhĩ Kỳ, tiếng Anh, tiếng Ả Rập, v.v."
triggers:
  - ramazan
  - iftar
  - sahur
  - oruç
  - ramadan
  - prayer times
  - iftar saati
  - when is iftar
  - sahur time
metadata:
  openclaw:
    emoji: "🌙"
    requires:
      bins: ["curl", "date"]
    settings:
      location: auto-detect
      language: auto-detect
---

# Ramadan Times Skill 🌙

Intelligent Ramadan times with auto-location detection and multi-language support.

## Features

- 🌍 Auto-detects user location/timezone
- 🌍 Supports 100+ cities worldwide
- 🗣️ Multi-language: TR, EN, AR, DE, FR, ES, RU
- ⏰ Real-time countdown to iftar
- 📅 Weekly schedule support
- 🔔 Daily reminder capability

## Usage

Just ask naturally:
- "İftar saatleri?" / "When is iftar?"
- "Sahur ne zaman?" / "When is sahur?"
- "Ramazan ne zaman başlıyor?"
- "İstanbul iftar"
- "London iftar time"

## Auto-Detection

1. Check user's timezone from OpenClaw config
2. Fallback to Istanbul if not found
3. Support city override in query

## Supported Languages

| Code | Language |
|------|----------|
| tr | Türkçe |
| en | English |
| ar | العربية |
| de | Deutsch |
| fr | Français |
| es | Español |
| ru | Русский |

## Response Examples

### Turkish (auto)
```
🌙 RAMADAN - İstanbul

📅 20 Şubat 2026, Cuma

🌅 Sahur: 04:30
🌅 İftar: 18:47

⏰ İftara: 5 saat 23 dakika
```

### English (auto)
```
🌙 RAMADAN - Istanbul

📅 Friday, February 20, 2026

🌅 Sahur: 04:30
🌅 Iftar: 18:47

⏰ Time until iftar: 5 hours 23 minutes
```

## Supported Cities

Major cities:
- Istanbul, Ankara, Izmir, Istanbul (TR)
- London, New York, Los Angeles, Dubai, Cairo
- Paris, Berlin, Moscow, Tokyo
- And 100+ more...

## API Sources

1. sunrise-sunset.org (sunrise/sunset times)
2. Prayer times API (fallback)
3. Manual calculation (emergency fallback)

## Intelligent Features

1. **Auto-language**: Detect from user or use English
2. **Auto-location**: Get from system timezone
3. **City search**: Override with explicit city name
4. **Time until**: Calculate and show countdown
5. **Next week**: Show entire week's schedule

## Cron Integration

Can be used for daily iftar reminder:
```
0 17 * * * - "İftara 2 saat kaldı!" reminder
```
