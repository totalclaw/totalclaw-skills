---
name: eightctl
description: 控制八个睡眠舱（状态、温度、警报、时间表）。
description_en: "Control eight sleep pods (status, temperature, alarms, schedule)."
description_ar: "التحكم في ثماني حجرات نوم (الحالة، درجة الحرارة، المنبهات، الجدول الزمني)."
description_ms: "Kawal lapan pod tidur (status, suhu, penggera, jadual)."
description_vi: "Điều khiển tám khoang ngủ (trạng thái, nhiệt độ, báo thức, lịch trình)."
homepage: https://eightctl.sh
metadata: {"clawdbot":{"emoji":"🎛️","requires":{"bins":["eightctl"]},"install":[{"id":"go","kind":"go","module":"github.com/steipete/eightctl/cmd/eightctl@latest","bins":["eightctl"],"label":"Install eightctl (go)"}]}}
---

# eightctl

Use `eightctl` for Eight Sleep pod control. Requires auth.

Auth
- Config: `~/.config/eightctl/config.yaml`
- Env: `EIGHTCTL_EMAIL`, `EIGHTCTL_PASSWORD`

Quick start
- `eightctl status`
- `eightctl on|off`
- `eightctl temp 20`

Common tasks
- Alarms: `eightctl alarm list|create|dismiss`
- Schedules: `eightctl schedule list|create|update`
- Audio: `eightctl audio state|play|pause`
- Base: `eightctl base info|angle`

Notes
- API is unofficial and rate-limited; avoid repeated logins.
- Confirm before changing temperature or alarms.
