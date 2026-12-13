---
name: "autogame-17-feishu-calendar"
description: "Manage Feishu (Lark) Calendars. Use this skill to list calendars, check schedules, and sync events."
description_zh: "管理飞书（Lark）日历。使用此技能列出日历、查看日程并同步事件。"
description_ar: "إدارة تقاويم Feishu (Lark). استخدم هذه المهارة لسرد التقاويم والتحقق من الجداول ومزامنة الأحداث."
description_ms: "Urus Kalendar Feishu (Lark). Gunakan kemahiran ini untuk menyenaraikan kalendar, menyemak jadual dan menyegerakkan acara."
description_vi: "Quản lý Lịch Feishu (Lark). Dùng kỹ năng này để liệt kê lịch, kiểm tra lịch trình và đồng bộ sự kiện."
---

# feishu-calendar

Manage Feishu (Lark) Calendars. Use this skill to list calendars, check schedules, and sync events.

## Usage

### List Calendars
Check available calendars and their IDs.
```bash
node skills/feishu-calendar/list_test.js
```

### Search Calendar
Find a calendar by name/summary.
```bash
node skills/feishu-calendar/search_cal.js
```

### Check Master's Calendar
Specific check for the Master's calendar status.
```bash
node skills/feishu-calendar/check_master.js
```

### Sync Routine
Run the calendar synchronization routine (syncs events to local state/memory).
```bash
node skills/feishu-calendar/sync_routine.js
```

## Setup
Requires `FEISHU_APP_ID` and `FEISHU_APP_SECRET` in `.env`.

## Standard Protocol: Task Marking
**Trigger**: User says "Mark this task" or "Remind me to...".
**Action**:
1. **Analyze**: Extract date/time (e.g., "Feb 4th" -> YYYY-MM-04).
2. **Execute**: Run `create.js` with `--attendees` set to the requester's ID.
3. **Format**:
   ```bash
   node skills/feishu-calendar/create.js --summary "Task: <Title>" --desc "<Context>" --start "<ISO>" --end "<ISO+1h>" --attendees "<User_ID>"
   ```

### Setup Shared Calendar
Create a shared calendar for a project and add members.
```bash
node skills/feishu-calendar/setup_shared.js --name "Project Name" --desc "Description" --members "ou_1,ou_2" --role "writer"
```
