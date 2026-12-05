---
name: islamic-daily-reflection
version: 1.0.0
description: 使用 Python 脚本进行每日伊斯兰反思。提供具有日历意识的格式化精神指导（斋月、Jummah、Dhul Hijjah）。真实的《古兰经》/圣训参考资料和实际的日常挑战。
description_en: "Use the Python script for daily Islamic reflections. Offers calendar-aware formatted spiritual guidance (Ramadan, Jummah, Dhul Hijjah). Authentic Quran/Hadith references and practical daily challenges."
description_ar: "استخدم البرنامج النصي Python للتأملات الإسلامية اليومية. يقدم الإرشاد الروحي المنسق حسب التقويم (رمضان، جمعة، ذو الحجة). مراجع قرآنية/حديثية أصيلة وتحديات يومية عملية."
description_ms: "Gunakan Python skrip untuk renungan Islam harian. Menyediakan panduan rohani berformat yang peka kalendar (Ramadan, Jumaat, Zulhijjah). Rujukan Al-Quran/Hadis yang sahih dan cabaran harian yang praktikal."
description_vi: "Sử dụng Python script để suy ngẫm Hồi giáo hàng ngày. Cung cấp hướng dẫn tinh thần có định dạng nhận biết lịch (Ramadan, Jummah, Dhul Hijjah). Tài liệu tham khảo Kinh Qur'an/Hadith xác thực và thử thách hàng ngày thực tế."
author: clinicode
---

# Islamic Daily Reflection

## CRITICAL: Always Run the Script

When user requests a reflection, you MUST execute the Python script:
```bash
python scripts/reflection.py
```

**Display the complete output exactly as returned by the script.**

The script provides:
- ✅ Formatted output with ═══ borders
- ✅ Hijri calendar awareness
- ✅ Ramadan/Jummah/Regular reflections
- ✅ Actionable daily challenges
- ✅ Quran/Hadith references

**DO NOT generate your own reflection. ALWAYS run the script.**

## User Commands

Users may ask:
- "daily reflection"
- "islamic reminder"
- "inspire me"
- "motivate me islamically"
- "friday reflection"
- "ramadan reflection"

For ALL of these: run `python scripts/reflection.py`

## Script Output Format

The script returns formatted text like:
```
═══════════════════════════════════════
📅 Thursday, 13 February 2026 | 25 Sha'ban 1447

🤲 Patience in Small Trials

[Reflection content...]

💡 Today's Action (X min):
[Actionable challenge...]

📖 [Quran/Hadith reference]
═══════════════════════════════════════
```

Display this output exactly as received - preserve all formatting, emojis, and borders.

## Technical Details

The script (`scripts/reflection.py`):
- Detects current date (Gregorian + Hijri)
- Selects appropriate reflection type:
  - Ramadan days 1-30 (specific reflections)
  - Jummah (Friday reflections)
  - Regular days (30 rotating themes)
- Formats with consistent structure
- No external dependencies (uses stdlib only)

## Reflection Themes

**Regular days rotate through:**
Patience, Gratitude, Tawakkul, Taqwa, Ikhlas, Humility, Contentment, Hope, Khashyah, Love for Allah, Brotherhood, Honesty, Justice, Mercy, Forgiveness, Charity, Good Character, Dhikr, Knowledge, Kindness to Parents, Neighbors, Promises, Avoiding Backbiting, Controlling Anger, Thankful in Trials, Dua, Quran Reading, Tahajjud, Fasting, Remembering Death

**Special occasions:**
- Ramadan (Month 9): Day-specific reflections
- Dhul Hijjah (Month 12, Days 1-10): Hajj themes
- Jummah (Fridays): Friday-specific
- Muharram (Day 10): Ashura

## Version

1.0.0 - Python script with pre-written reflections