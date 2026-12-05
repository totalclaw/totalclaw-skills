---
name: icalendar-sync
description: 通过 CalDAV 和 macOS 本机桥提供程序保护 OpenClaw 的 iCloud 日历操作。当任务需要日历列表、事件检索、事件创建、事件更新（包括重复系列模式）、事件删除或通过密钥环/环境/配置文件设置凭据时使用。
description_en: "iCloud Calendar operations for OpenClaw are protected through CalDAV and the macOS native bridge provider. Used when a task requires calendar listing, event retrieval, event creation, event update (including repeating series patterns), event deletion, or Settings credentials via keyring/environment/profile."
description_ar: "عمليات تقويم iCloud لـ OpenClaw محمية من خلال CalDAV وموفر الجسر الأصلي macOS. يُستخدم عندما تتطلب المهمة إدراج التقويم، أو استرجاع الأحداث، أو إنشاء الحدث، أو تحديث الحدث (بما في ذلك أنماط السلسلة المتكررة)، أو حذف الحدث، أو بيانات اعتماد الإعدادات عبر حلقة المفاتيح/البيئة/الملف الشخصي."
description_ms: "Sediakan operasi kalendar iCloud yang selamat untuk OpenClaw melalui CalDAV dan penyedia jambatan asli macOS. Gunakan apabila tugas memerlukan senarai kalendar, pengambilan acara, penciptaan acara, kemas kini acara (termasuk corak siri berulang), pemadaman acara atau kelayakan melalui keyring/persekitaran/fail konfigurasi Tetapan."
description_vi: "Bảo vệ thao tác lịch iCloud của OpenClaw thông qua CalDAV và nhà cung cấp cầu nối gốc macOS. Sử dụng khi tác vụ cần danh sách lịch, truy xuất sự kiện, tạo sự kiện, cập nhật sự kiện (bao gồm mẫu chuỗi lặp lại), xóa sự kiện hoặc Cài đặt thông tin xác thực qua keyring/môi trường/tệp cấu hình."

---

# iCalendar Sync

Use this skill to perform iCloud calendar CRUD operations from OpenClaw agents.

## 1. Prepare Credentials Securely

Use App-Specific Passwords only (never the primary Apple ID password).

Prefer keyring storage:

```bash
python -m icalendar_sync setup --username user@icloud.com
```

Use non-interactive setup for automation:

```bash
export ICLOUD_USERNAME="user@icloud.com"
export ICLOUD_APP_PASSWORD="xxxx-xxxx-xxxx-xxxx"
python -m icalendar_sync setup --non-interactive
```

Use file storage only when keyring is unavailable (headless or GUI-restricted runtime):

```bash
python -m icalendar_sync setup --non-interactive --storage file --config ~/.openclaw/icalendar-sync.yaml
```

## 2. Choose Provider Deliberately

- `--provider auto`: macOS uses native bridge, non-macOS uses CalDAV.
- `--provider caldav`: force direct iCloud CalDAV.
- `--provider macos-native`: force Calendar.app bridge (macOS only).

For CalDAV diagnostics, add:

```bash
--debug-http --user-agent "your-agent/1.0"
```

## 3. Execute Calendar Operations

List calendars:

```bash
python -m icalendar_sync list
```

Get events:

```bash
python -m icalendar_sync get --calendar "Personal" --days 7
```

Create event:

```bash
python -m icalendar_sync create --calendar "Personal" --json '{
  "summary": "Meeting",
  "dtstart": "2026-02-15T14:00:00+03:00",
  "dtend": "2026-02-15T15:00:00+03:00"
}'
```

Update event (simple):

```bash
python -m icalendar_sync update --calendar "Personal" --uid "event-uid" --json '{"summary":"Updated title"}'
```

Update recurring event instance:

```bash
python -m icalendar_sync update \
  --calendar "Work" \
  --uid "series-uid" \
  --recurrence-id "2026-03-01T09:00:00+03:00" \
  --mode single \
  --json '{"summary":"One-off change"}'
```

Modes for recurring updates:

- `single`: update one instance (use `--recurrence-id`)
- `all`: update whole series
- `future`: split series and update this+future (use `--recurrence-id`)

Delete event:

```bash
python -m icalendar_sync delete --calendar "Personal" --uid "event-uid"
```

## 4. Input Contract

For `create`, require at least:

- `summary` (string)
- `dtstart` (ISO datetime)
- `dtend` (ISO datetime, must be later than `dtstart`)

Optional fields:

- `description`
- `location`
- `status`
- `priority` (0-9)
- `alarms`
- `rrule`

## 5. Safety Rules

- Validate calendar names; reject path-like payloads.
- Keep credential material out of logs/output.
- Prefer keyring over file storage.
- If file storage is used, enforce strict file permissions (`0600`).

## 6. Failure Handling

If CalDAV auth/network fails on macOS and provider is `auto`/`caldav`, switch to `macos-native` and retry the same operation.

If JSON payload is supplied as file path, ensure file size stays within safe limits before parsing.
