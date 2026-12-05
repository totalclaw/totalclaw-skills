---
name: prayer-times
version: 1.0.0
description: |
  获取全球任何地点即时、准确的伊斯兰祈祷时间。自动检测您的城市或接受全球任何城市/国家名称。通过智能模糊搜索处理拼写错误。以 12 小时格式显示晨曦、日出、午休、晡礼、昏礼和斋戒时间。适用于任何地方 - 英国、美国、中东、亚洲、欧洲、澳大利亚、非洲。通过 Aladhan API 使用 ISNA 计算方法。非常适合世界各地的穆斯林检查每日礼拜时间。
description_en: "Get instant, accurate Islamic prayer times for any location worldwide. Auto-detect your city or accept any city/country name globally. Handles typos via smart fuzzy search. Displays Fajr, Sunrise, Dhuhr, Asr, Maghrib, and Isha times in 12-hour format. Works anywhere - UK, US, Middle East, Asia, Europe, Australia, Africa. Uses ISNA calculation method via the Aladhan API. Ideal for Muslims worldwide checking daily prayer times."
description_ar: "احصل على أوقات الصلاة الإسلامية الفورية والدقيقة في أي مكان في العالم. اكتشف مدينتك تلقائيًا أو اقبل أي اسم مدينة/دولة في العالم. تعامل مع الأخطاء الإملائية عبر بحث ضبابي ذكي. اعرض أوقات الفجر والشروق والظهر والعصر والمغرب والعشاء بصيغة 12 ساعة. يعمل في أي مكان - المملكة المتحدة والولايات المتحدة والشرق الأوسط وآسيا وأوروبا وأستراليا وأفريقيا. عبر Aladhan API باستخدام طريقة حساب ISNA. مثالي للمسلمين حول العالم للتحقق من أوقات الصلاة اليومية."
description_ms: "Dapatkan waktu solat Islam yang segera dan tepat untuk mana-mana lokasi di dunia. Kesan bandar anda secara automatik atau terima mana-mana nama bandar/negara di dunia. Mengendalikan kesilapan ejaan melalui carian kabur pintar. Paparkan waktu Subuh, Syuruk, Zohor, Asar, Maghrib dan Imsak dalam format 12 jam. Berfungsi di mana-mana — UK, AS, Timur Tengah, Asia, Eropah, Australia, Afrika. Menggunakan kaedah pengiraan ISNA melalui API Aladhan. Sesuai untuk umat Islam di seluruh dunia menyemak waktu solat harian."
description_vi: "Lấy thời gian cầu nguyện Hồi giáo tức thì, chính xác cho bất kỳ địa điểm nào trên thế giới. Tự động phát hiện thành phố của bạn hoặc chấp nhận tên bất kỳ thành phố/quốc gia nào trên toàn cầu. Xử lý lỗi chính tả bằng tìm kiếm mờ thông minh. Hiển thị giờ Fajr, Sunrise, Dhuhr, Asr, Maghrib và Isha theo định dạng 12 giờ. Hoạt động ở mọi nơi — Anh, Mỹ, Trung Đông, châu Á, châu Âu, Úc, châu Phi. Sử dụng phương pháp tính ISNA qua Aladhan API. Lý tưởng cho người Hồi giáo trên khắp thế giới kiểm tra giờ cầu nguyện hàng ngày."

---

# Prayer Times (Global)

Get instant, accurate Islamic prayer times for any location worldwide. Auto-detects your city or accepts any city/country name. Handles typos with smart fuzzy search. Perfect for Muslims anywhere in the world.

## Usage

**Auto-detect your location:**
```
prayer times
prayer times today
what time is prayer?
```

**Any city worldwide:**
```
prayer times Makkah
prayer times Madinah
prayer times Dubai
prayer times London
prayer times New York
prayer times Karachi
prayer times Jakarta
prayer times Istanbul
prayer times Sydney
```

**Specific prayers:**
```
Asr in Dubai
Maghrib in Makkah
Fajr in Cairo
Dhuhr in New York
Isha in Kuala Lumpur
```

Works with typos: "Meca", "Dubay", "Istanbol" - fuzzy search finds it!

## Features

✅ Auto-detects your location (via IP)
✅ Works for ANY city worldwide
✅ Handles typos and misspellings
✅ Shows location clearly at top of results
✅ 12-hour format (AM/PM)
✅ Uses ISNA calculation method

## Examples
```bash
python prayer_times.py
# Auto-detects and shows times

python prayer_times.py Makkah
# Shows times for Makkah, Saudi Arabia

python prayer_times.py "New York"
# Shows times for New York, USA

python prayer_times.py Dubai
# Shows times for Dubai, UAE

python prayer_times.py Istanbul
# Shows times for Istanbul, Turkey
```

## Supported Locations

**Anywhere in the world!** Examples:

- **Middle East:** Makkah, Madinah, Dubai, Riyadh, Jeddah, Cairo, Jerusalem, Amman, Doha, Kuwait City
- **Asia:** Karachi, Lahore, Dhaka, Jakarta, Kuala Lumpur, Singapore, Mumbai, Delhi, Islamabad
- **Europe:** London, Paris, Berlin, Amsterdam, Brussels, Rome, Madrid, Istanbul
- **UK:** Birmingham, Manchester, Leicester, Glasgow, Bradford, Leeds
- **Americas:** New York, Toronto, Chicago, Los Angeles, Houston, Montreal
- **Africa:** Cairo, Casablanca, Tunis, Nairobi, Johannesburg
- **Australia:** Sydney, Melbourne, Perth, Brisbane

## Data Sources

- **Location Detection:** ipapi.co (auto-detect from IP)
- **Geocoding:** OpenStreetMap Nominatim (global coverage)
- **Prayer Times:** Aladhan API (ISNA method)

## Permissions

- Internet access (to fetch location and prayer times)
- No file system access
- No personal data stored

## Output Format
```
============================================================
🕌 PRAYER TIMES - MAKKAH, SAUDI ARABIA
📅 08 Feb 2026
============================================================

Fajr:    05:12 AM
Sunrise: 06:34 AM
Dhuhr:   12:28 PM
Asr:     03:42 PM
Maghrib: 06:21 PM
Isha:    07:51 PM

============================================================
```

Location is displayed clearly at top with country name.

## Perfect For

- Muslims worldwide checking daily prayer times
- Travelers needing local times anywhere
- Expats checking times for home country
- Hajj/Umrah travelers (Makkah/Madinah times)
- Anyone planning travel to Muslim countries
- Students studying abroad
- Business travelers

## Version

1.0.0 - Initial release (Global coverage)