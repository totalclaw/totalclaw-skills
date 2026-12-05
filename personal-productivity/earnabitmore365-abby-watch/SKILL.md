---
name: abby-watch
description: 艾比的简单时间显示。当您需要知道当前时间或倒计时到特定时间时使用。
description_en: "Abby's simple time display. Use when you need to know the current time or count down to a specific time."
description_ar: "عرض الوقت البسيط لآبي. استخدمه عندما تحتاج إلى معرفة الوقت الحالي أو العد التنازلي لوقت محدد."
description_ms: "Paparan masa ringkas Abby. Gunakan apabila anda perlu tahu masa semasa atau kira detik ke masa tertentu."
description_vi: "Hiển thị thời gian đơn giản của Abby. Dùng khi bạn cần biết thời gian hiện tại hoặc đếm ngược đến một thời điểm cụ thể."

---

# Abby Watch

Simple time display for quick access.

## Usage

```bash
# Simple time
abby time

# Verbose (full details)
abby time --verbose

# Countdown to a time
abby time --countdown "11:00"
```

## Examples

| Query | Command | Output |
|-------|---------|--------|
| What time is it? | `abby time` | 🕐 08:00 |
| Full details | `abby time --verbose` | Sunday, February 15th, 2026 — 8:00 AM (Australia/Sydney) |
| How long until 11? | `abby time --countdown 11:00` | ⏰ 3小时后 |

## Notes

- Default format: HH:MM
- Verbose includes full date and timezone
- Countdown handles times in 24-hour format (HH:MM)
