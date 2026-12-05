---
name: student-timetable
description: 用于自我或家长管理的儿童档案的学生时间表管理器。包括schedules/profiles/下的init flow + profile注册表。
description_en: "Student timetable manager for self- or parent-managed child profiles. Including the init flow + profile registry under schedules/profiles/."
description_ar: "مدير الجدول الزمني للطالب لملفات تعريف الأطفال التي يديرها الوالدين أو ذاتيًا. بما في ذلك سجل initflow + Profile ضمن الجداول الزمنية/الملفات الشخصية/."
description_ms: "Pengurus jadual waktu pelajar untuk profil kanak-kanak yang diurus sendiri atau oleh ibu bapa. Termasuk aliran init + pendaftaran profil di bawah schedules/profiles/."
description_vi: "Trình quản lý lịch trình học sinh cho hồ sơ trẻ em do phụ huynh hoặc tự quản lý. Bao gồm luồng khởi tạo + sổ đăng ký hồ sơ trong schedules/profiles/."

---

# student-timetable

Design

- Supports two operating modes:
  - Self profile: a student manages their own schedule.
  - Child profiles: a parent/guardian manages one or more children.
- Uses a profile registry + per-profile data files so queries are consistent across kids and reusable in other automations.

Initialize

- Run interactive setup:
  - `node skills/student-timetable/cli.js init`
- This writes/updates:
  - `schedules/profiles/registry.json`
  - `schedules/profiles/<profile_id>/*`

Query

- `node skills/student-timetable/cli.js today --profile <id|name|alias>`
- `node skills/student-timetable/cli.js tomorrow --profile <id|name|alias>`
- `node skills/student-timetable/cli.js this_week --profile <id|name|alias>`
- `node skills/student-timetable/cli.js next_week --profile <id|name|alias>`

Tool entry

- `tool.js`
