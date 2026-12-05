---
name: uk-prayer-times
version: 1.0.0
description: |
  获取英国任何地点即时、准确的伊斯兰祈祷时间。自动检测您的城市或接受任何英国位置名称（城市、城镇、行政区）。通过智能模糊搜索处理拼写错误。以 12 小时格式显示晨曦、日出、午休、晡礼、昏礼和斋戒时间。通过 Aladhan API 使用 ISNA 计算方法（英国标准）。非常适合英国穆斯林检查每日礼拜时间。
description_en: "Get instant, accurate Islamic prayer times for any location in the UK. Auto-detect your city or accept any UK location name (city, town, borough). Handles typos via smart fuzzy search. Displays Fajr, Sunrise, Dhuhr, Asr, Maghrib, and Isha times in 12-hour format. Uses ISNA calculation method (UK standard) via the Aladhan API. Ideal for UK Muslims checking daily prayer times."
description_ar: "احصل على أوقات الصلاة الإسلامية الفورية والدقيقة في أي مكان في المملكة المتحدة. اكتشف مدينتك تلقائيًا أو اقبل أي اسم موقع بريطاني (مدينة، بلدة، منطقة). تعامل مع الأخطاء الإملائية عبر بحث ضبابي ذكي. اعرض أوقات الفجر والشروق والظهر والعصر والمغرب والعشاء بصيغة 12 ساعة. عبر Aladhan API باستخدام طريقة حساب ISNA (المعيار البريطاني). مثالي للمسلمين في المملكة المتحدة للتحقق من أوقات الصلاة اليومية."
description_ms: "Dapatkan masa solat Islam yang segera dan tepat untuk mana-mana lokasi di UK. Kesan bandar anda secara automatik atau terima sebarang nama lokasi UK (bandar, pekan, daerah). Mengendalikan kesilapan ejaan melalui carian kabur pintar. Paparkan waktu Subuh, Syuruk, Zohor, Asar, Maghrib dan Imsak dalam format 12 jam. Menggunakan kaedah pengiraan ISNA (piawaian UK) melalui Aladhan API. Sesuai untuk umat Islam UK menyemak waktu solat harian."
description_vi: "Lấy giờ cầu nguyện Hồi giáo tức thì, chính xác cho bất kỳ địa điểm nào ở Vương quốc Anh. Tự động phát hiện thành phố của bạn hoặc chấp nhận bất kỳ tên địa điểm nào ở Vương quốc Anh (thành phố, thị trấn, quận). Xử lý lỗi chính tả thông qua tìm kiếm mờ thông minh. Hiển thị giờ Fajr, Sunrise, Dhuhr, Asr, Maghrib và Fasting theo định dạng 12 giờ. Sử dụng phương pháp tính ISNA (tiêu chuẩn Vương quốc Anh) qua Aladhan API. Lý tưởng cho người Hồi giáo ở Vương quốc Anh kiểm tra giờ cầu nguyện hàng ngày."

---

# UK Prayer Times

Get instant, accurate Islamic prayer times for any UK location. Auto-detects your city or accepts any UK location name (cities, towns, boroughs). Handles typos with smart fuzzy search. Shows Fajr, Sunrise, Dhuhr, Asr, Maghrib, and Isha times in 12-hour format. Uses ISNA calculation method (UK standard) via Aladhan API. Perfect for UK Muslims checking daily salah times.

## Usage

**Gives prayer times in the UK based on your location:**
```
prayer times
```

**Specify any UK city:**
```
prayer times Birmingham
prayer times Leicester
prayer times Woolwich
prayer times Tower Hamlets
```

**Specific prayers:**
```
Asr in Leicester
Maghrib in Leicester
Fajr in Woolwich
```

Works with typos: "Leicestr", "Bimringham" - fuzzy search finds it!

## Features

✅ Auto-detects your location (via IP)
✅ Works for ANY UK city, town, or area
✅ Handles typos and misspellings
✅ Shows location clearly at top of results
✅ 12-hour format (AM/PM)
✅ Uses ISNA calculation method (UK standard)

## Examples
```bash
python uk_prayer_times.py
# Auto-detects and shows times

python uk_prayer_times.py London
# Shows times for London

python uk_prayer_times.py Woolwich
# Shows times for Woolwich

python uk_prayer_times.py "Tower Hamlets"
# Shows times for Tower Hamlets (multi-word works!)
```

## Data Sources

- **Prayer Times:** Aladhan API (ISNA method)

## Permissions

- Internet access (to fetch location and prayer times)
- No file system access
- No personal data stored

## Output Format
```
==================================================
🕌 PRAYER TIMES - BIRMINGHAM
📅 08 Feb 2026
==================================================

Fajr:    06:02 AM
Sunrise: 07:39 AM
Dhuhr:   12:23 PM
Asr:     02:38 PM
Maghrib: 05:08 PM
Isha:    06:44 PM

==================================================
```

Location name is displayed clearly at top so you always know which location's times are shown.

## Perfect For

- UK Muslims checking daily prayer times
- Travelers wanting local times
- Anyone who wants fast, accurate salah times
- Works with any UK location - cities, towns, boroughs, neighborhoods

## Version

1.0.0 - Initial release