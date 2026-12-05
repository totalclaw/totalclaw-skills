---
name: calendar
description: 使用“gcalcli”管理 Google 日历事件。从 CLI 创建、列出和删除日历事件。
description_en: >-
  Use "gcalcli" to manage Google Calendar events. Create, list, and delete calendar events from CLI.
description_ar: >-
  استخدم "gcalcli" لإدارة أحداث تقويم Google. قم بإنشاء أحداث التقويم وإدراجها وحذفها من CLI.
description_ms: >-
  Gunakan "gcalcli" untuk mengurus acara Google Calendar. Cipta, senaraikan dan padam acara kalendar daripada CLI.
description_vi: >-
  Sử dụng "gcalcli" để quản lý sự kiện Google Calendar. Tạo, liệt kê và xóa sự kiện lịch từ CLI.
metadata:
  {
    "openclaw":
      {
        "emoji": "📅",
        "requires": { "bins": ["gcalcli"] },
        "install":
          [
            {
              "id": "pip",
              "kind": "pip",
              "package": "gcalcli",
              "bins": ["gcalcli"],
              "label": "Install gcalcli (pip)",
            },
          ],
      },
  }
---

# Calendar Skill

Use `gcalcli` to interact with Google Calendar. Requires `GOOGLE_CALENDAR_API_KEY` (or `CALDAV_URL`/`CALDAV_USER`/`CALDAV_PASS` for CalDAV).

## Listing Events

List upcoming events in a date range:

```bash
gcalcli agenda "2026-02-03" "2026-02-10"
```

## Creating Events

Add a new calendar event:

```bash
gcalcli add --title "Team sync" --when "2026-02-04 10:00" --duration 30
```

## Deleting Events

Delete an event by search term:

```bash
gcalcli delete "Team sync"
```

## Install

```bash
pip install gcalcli
```
