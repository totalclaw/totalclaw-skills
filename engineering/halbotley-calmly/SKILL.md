---
name: calmly
description: |
  使用 EventKit 从命令行管理 macOS 日历事件。在没有 AppleScript 对话框或 UI 提示的 macOS 上创建、列出或查看日历事件时使用。支持全天事件、多日事件和定时事件。适用于 iCloud、本地和 CalDAV 日历。
description_en: "Manage macOS calendar events from the command line with EventKit. Use when creating, listing, or viewing calendar events on macOS without AppleScript dialogs or UI prompts. Supports all-day events, multi-day events, and timed events. Works with iCloud, local, and CalDAV calendars."
description_ar: "استخدم EventKit لإدارة أحداث تقويم macOS من سطر الأوامر. استخدمه عند إنشاء أحداث التقويم أو سردها أو عرضها على macOS دون مربعات حوار AppleScript أو مطالبات واجهة المستخدم. يدعم الأحداث طوال اليوم، والأحداث متعددة الأيام، والأحداث الموقوتة. يعمل مع تقاويم iCloud والمحلية وCalDAV."
description_ms: "Urus acara kalendar macOS daripada baris arahan menggunakan EventKit. Gunakan apabila mencipta, menyenaraikan atau melihat acara kalendar pada macOS tanpa kotak Sembang AppleScript atau gesaan UI. Menyokong acara seharian, berbilang hari dan acara berjadual. Serasi dengan kalendar iCloud, setempat dan CalDAV."
description_vi: "Quản lý sự kiện lịch macOS từ dòng lệnh bằng EventKit. Dùng khi tạo, liệt kê hoặc xem sự kiện lịch trên macOS mà không cần hộp thoại AppleScript Trò chuyện hay lời nhắc UI. Hỗ trợ sự kiện cả ngày, nhiều ngày và sự kiện có giờ. Phù hợp với lịch iCloud, cục bộ và CalDAV."
metadata:
  openclaw:
    emoji: "📅"
    os: ["darwin"]
    requires:
      bins: ["calmly"]
    install:
      - id: brew
        kind: brew
        formula: halbotley/tap/calmly
        bins: ["calmly"]
        label: "Install calmly (brew)"
---

# calmly

A calm CLI for macOS Calendar. Manage iCloud and local calendars without dialogs, prompts, or UI interruptions.

## Why calmly?

- **AppleScript hangs** — Calendar scripting often freezes waiting for permissions
- **ICS imports pop dialogs** — Can't automate without user interaction  
- **icalBuddy is read-only** — Can't create events

calmly uses EventKit directly, so it works silently.

## Installation

```bash
brew tap halbotley/tap
brew install calmly
```

First run prompts for Calendar access (System Settings → Privacy → Calendars). One-time only.

## Commands

### List calendars

```bash
calmly list
```

### View upcoming events

```bash
calmly events Work           # Next 30 days
calmly events Family 14      # Next 14 days
```

### Create all-day event

```bash
calmly add Work "Day Off" 2025-03-15
```

### Create multi-day event

```bash
calmly add Family "Vacation" 2025-07-01 2025-07-14
```

### Create timed event

```bash
calmly addtimed Work "Meeting" 2025-03-15 09:00 10:30
calmly addtimed Kids "Swim Practice" 2025-02-03 07:00 08:30
```

## Batch Event Creation

For recurring events, loop in bash:

```bash
# Morning practice every Tuesday/Thursday for 6 weeks
for d in 2025-02-04 2025-02-06 2025-02-11 2025-02-13; do
  calmly addtimed Kids "🏊 AM Practice" "$d" 07:00 08:30
done
```

## Date Verification

Before creating events, verify day/date alignment:

```bash
for d in 3 4 5 6 7; do date -j -f "%Y-%m-%d" "2025-02-0$d" "+%A %B %d"; done
```

## Notes

- Dates use `YYYY-MM-DD` format
- Times use 24-hour `HH:MM` format
- Calendar names are case-insensitive
- Events sync to iCloud automatically
- No delete command yet — delete via Calendar app or iCloud web
