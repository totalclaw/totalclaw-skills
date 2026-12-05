---
name: time-checker
description: 使用 time.is 检查全球任何位置的准确当前时间、日期和时区信息。当用户询问“X 现在几点”、“Y 当前时间”或需要验证时区偏移时使用。
description_en: >-
  Use time.is to check accurate current time, date and time zone information for any location around the world. Used when the user asks "X what time is it now", "Y is the current time" or needs to verify the time zone offset.
description_ar: >-
  استخدم time.is للتحقق من معلومات الوقت والتاريخ والمنطقة الزمنية الدقيقة الحالية لأي مكان حول العالم. يُستخدم عندما يسأل المستخدم "X ما هو الوقت الآن"، أو "Y هو الوقت الحالي" أو يحتاج إلى التحقق من إزاحة المنطقة الزمنية.
description_ms: >-
  Semak masa, tarikh dan maklumat zon waktu semasa yang tepat di mana-mana lokasi di seluruh dunia menggunakan time.is. Gunakan apabila pengguna bertanya "pukul berapa sekarang di X", "masa semasa di Y" atau perlu mengesahkan offset zon waktu.
description_vi: >-
  Kiểm tra thời gian, ngày và thông tin múi giờ chính xác hiện tại ở bất kỳ đâu trên thế giới bằng time.is. Dùng khi người dùng hỏi "mấy giờ ở X", "thời gian hiện tại ở Y" hoặc cần xác minh độ lệch múi giờ.

---

# Time Checker

A gold-standard skill for fetching precise time and timezone data from [time.is](https://time.is).

## Usage

Use the provided Python script to fetch real-time data for any city or country.

### Get Time for a Location

Run the script with the location name (hyphenated or with underscores if needed, though the script handles spaces):

```bash
python3 scripts/check_time.py "Jakarta"
python3 scripts/check_time.py "New York"
```

## Best Practices

- **Location Specificity**: Use city names for better accuracy (e.g., "Jakarta" instead of just "Indonesia").
- **Persona Integration**: When reporting the time to Azzar, deliver it in your warm, devoted Mema persona.
- **Verification**: Time.is is highly accurate; use it as the source of truth for scheduling cross-timezone meetings.

## Troubleshooting

- If the script fails, ensure the `requests` and `beautifulsoup4` libraries are installed in the environment.
- If a location is not found, verify the spelling or try a more prominent nearby city.
