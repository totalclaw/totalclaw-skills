---
name: loxone
version: 1.3.3
homepage: https://github.com/odrobnik/loxone-skill
metadata:
  openclaw:
    emoji: "🏠"
    requires:
      bins: ["python3"]
      python: ["requests", "websockets"]
description: 通过 HTTP API 和实时 WebSocket 控制和监控 Loxone Miniserver（智能家居）。用于查询房间/设备状态（温度、灯光）、观看实时事件以及发送安全控制命令。
description_en: "Control and monitor Loxone Miniserver (smart home) via HTTP API and real-time WebSocket. Used to query room/device status (temperature, lights), view real-time events, and send security control commands."
description_ar: "التحكم ومراقبة Loxone Miniserver (المنزل الذكي) عبر HTTP API وفي الوقت الحقيقي WebSocket. يُستخدم للاستعلام عن حالة الغرفة/الجهاز (درجة الحرارة والأضواء) وعرض الأحداث في الوقت الفعلي وإرسال أوامر التحكم الأمني."
description_ms: "Kawal dan pantau Loxone Miniserver (rumah pintar) melalui HTTP API dan WebSocket masa nyata. Untuk menanyakan status bilik/peranti (suhu, lampu), menonton acara masa nyata dan menghantar arahan kawalan selamat."
description_vi: "Điều khiển và giám sát Loxone Miniserver (nhà thông minh) qua HTTP API và WebSocket trực tiếp. Dùng để truy vấn trạng thái phòng/thiết bị (nhiệt độ, đèn), xem sự kiện trực tiếp và gửi lệnh điều khiển an toàn."

---

# Loxone (Smart Home)

## Setup

See [SETUP.md](SETUP.md) for prerequisites and setup instructions.

## Commands
- `python3 scripts/loxone.py rooms`
- `python3 scripts/loxone.py map`
- `python3 scripts/loxone.py status "<Room>"`
- `python3 scripts/loxone.py control "<Room>" "<Control>" on|off`
- `python3 scripts/loxone_watch.py --room "<Room>" [--changes-only] [--duration <sec>]`

## Notes
- Treat as **read-only by default**; only use control commands when explicitly requested.
- WebSocket auth can be finicky; if WS fails, fall back to HTTP status queries.
