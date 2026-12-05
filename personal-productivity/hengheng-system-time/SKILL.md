---
name: system-time
version: 1.0.0
description: 获取各种格式和时区的准确系统时间。当用户需要知道当前时间、日期、时间戳或想要在时区之间进行转换时使用。支持 ISO 8601、Unix 时间戳、人类可读格式和时区转换。
description_en: "Get accurate system time in various formats and time zones. Used when the user needs to know the current time, date, timestamp or wants to convert between time zones. Supports ISO 8601, Unix timestamps, human-readable formats, and time zone conversions."
description_ar: "احصل على وقت دقيق للنظام بتنسيقات ومناطق زمنية مختلفة. يستخدم عندما يحتاج المستخدم إلى معرفة الوقت الحالي أو التاريخ أو الطابع الزمني أو يريد التحويل بين المناطق الزمنية. يدعم ISO 8601، والطوابع الزمنية Unix، والتنسيقات التي يمكن قراءتها بواسطة الإنسان، وتحويلات المنطقة الزمنية."
description_ms: "Dapatkan masa sistem yang tepat dalam pelbagai format dan zon waktu. Gunakan apabila pengguna perlu tahu masa semasa, tarikh, cap masa atau ingin menukar antara zon waktu. Menyokong ISO 8601, cap masa Unix, format boleh dibaca manusia dan penukaran zon waktu."
description_vi: "Lấy thời gian hệ thống chính xác ở nhiều định dạng và múi giờ. Dùng khi người dùng cần biết thời gian hiện tại, ngày, dấu thời gian hoặc muốn chuyển đổi giữa các múi giờ. Hỗ trợ ISO 8601, dấu thời gian Unix, định dạng dễ đọc và chuyển đổi múi giờ."

---

# System Time

Get accurate system time information in multiple formats.

## Quick Usage

### Current Time (Local)
```bash
date                                    # Human readable
date -Iseconds                          # ISO 8601 with seconds
date +%s                                # Unix timestamp
```

### Current Time (UTC)
```bash
date -u                                 # UTC human readable
date -u -Iseconds                       # UTC ISO 8601
date -u +%s                             # UTC Unix timestamp (same as local)
```

### Specific Timezone
```bash
TZ=Asia/Shanghai date                   # Shanghai time
TZ=America/New_York date                # New York time
TZ=Europe/London date                   # London time
```

## Common Formats

| Format | Command | Example Output |
|--------|---------|----------------|
| ISO 8601 | `date -Iseconds` | 2024-03-11T16:30:00+08:00 |
| Unix timestamp | `date +%s` | 1710145800 |
| RFC 2822 | `date -R` | Mon, 11 Mar 2024 16:30:00 +0800 |
| Custom | `date "+%Y-%m-%d %H:%M:%S"` | 2024-03-11 16:30:00 |

## Timezone Conversion

Convert from one timezone to another:
```bash
# Convert specific time from Shanghai to New York
TZ=America/New_York date -d "2024-03-11 16:30:00 CST"

# List available timezones
ls /usr/share/zoneinfo/
```

## Python Alternative (for scripting)

```python
from datetime import datetime, timezone

# Current UTC time
utc_now = datetime.now(timezone.utc)
print(utc_now.isoformat())

# Current local time
local_now = datetime.now()
print(local_now.isoformat())

# Unix timestamp
print(int(utc_now.timestamp()))
```

## Notes

- Unix timestamp is always UTC (timezone-independent)
- ISO 8601 format includes timezone offset
- Use `timedatectl` on Linux systems for system clock info
