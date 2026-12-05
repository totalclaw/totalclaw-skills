---
name: itsyhome-control
description: |
  通过Itsyhome macOS应用程序（https://itsyhome.app）控制和查询HomeKit和Home Assistant智能家居设备。当用户要求打开/关闭设备、切换灯光、设置亮度/温度/颜色/风扇速度/百叶窗位置、锁定/解锁门、打开/关闭车库门、运行场景、列出房间或设备、检查设备状态或状态时使用。需要 Itsyhome Pro 与 OpenClaw 网关在同一台 Mac 上运行。触发任何智能家居控制意图（灯、恒温器、锁、百叶窗、风扇、摄像头、场景、组）。
description_en: "Control and query HomeKit and Home Assistant smart home devices via the Itsyhome macOS app (https://itsyhome.app). Use when the user asks to turn devices on/off, toggle lights, set brightness/temperature/color/fan speed/blind position, lock/unlock doors, open/close garage doors, run scenes, list rooms or devices, or check device status or state. Requires Itsyhome Pro running on the same Mac as the OpenClaw gateway. Triggers on any smart home control intent (lights, thermostat, locks, blinds, fans, cameras, scenes, groups)."
description_ar: "تحكم في أجهزة المنزل الذكي HomeKit وHome Assistant واستعلم عنها عبر تطبيق Itsyhome macOS (https://itsyhome.app). استخدمها عندما يطلب المستخدم تشغيل/إيقاف الأجهزة، أو تبديل الإضاءة، أو ضبط السطوع/الحرارة/اللون/سرعة المروحة/موضع الستائر، أو قفل/فتح الأبواب، أو فتح/إغلاق باب المرآب، أو تشغيل المشاهد، أو سرد الغرف أو الأجهزة، أو التحقق من حالة الجهاز أو حالته. يتطلب Itsyhome Pro وبوابة OpenClaw قيد التشغيل على نفس جهاز Mac. يُفعَّل عند أي نية للتحكم في المنزل الذكي (إضاءة، منظم حرارة، قفل، ستائر، مروحة، كاميرا، مشهد، مجموعة)."
description_ms: "Kawal dan buat pertanyaan peranti rumah pintar HomeKit dan Home Assistant melalui aplikasi Itsyhome macOS (https://itsyhome.app). Gunakan apabila pengguna meminta untuk menghidupkan/mematikan peranti, menukar lampu, menetapkan kecerahan/suhu/warna/kelajuan kipas/kedudukan bidai, mengunci/membuka kunci pintu, membuka/menutup pintu garaj, menjalankan senario, menyenaraikan bilik atau peranti, menyemak status atau keadaan peranti. Memerlukan Itsyhome Pro berjalan pada Mac yang sama dengan get laluan OpenClaw. Cetusan sebarang niat kawalan rumah pintar (lampu, termostat, kunci, bidai, kipas, kamera, senario, kumpulan)."
description_vi: "Điều khiển và truy vấn thiết bị nhà thông minh HomeKit và Home Assistant thông qua ứng dụng Itsyhome macOS (https://itsyhome.app). Sử dụng khi người dùng yêu cầu bật/tắt thiết bị, chuyển đèn, đặt độ sáng/nhiệt độ/màu sắc/tốc độ quạt, vị trí rèm, khóa/mở khóa cửa, mở/đóng cửa gara, chạy cảnh, liệt kê phòng hoặc thiết bị, kiểm tra trạng thái thiết bị. Cần Itsyhome Pro và cổng OpenClaw chạy trên cùng một máy Mac. Kích hoạt mọi ý định điều khiển nhà thông minh (đèn, máy điều nhiệt, khóa, rèm, quạt, camera, cảnh, nhóm)."

---

# Itsyhome Control

Itsyhome exposes a local HTTP webhook server (default port `8423`) and a URL scheme (`itsyhome://`).

**Prerequisites:** Itsyhome Pro, webhook server enabled in Settings → Webhooks.

## Core Pattern

All control and query happens via `curl http://localhost:8423/<action>/<target>`.

- Targets use `Room/Device` format or just `DeviceName`
- Spaces → `%20` in URLs
- On success: `{"success": true}` or JSON data
- On failure: `{"error": "..."}` with HTTP 4xx

## Workflow

1. **If target is ambiguous** → `curl http://localhost:8423/list/devices` to find exact names
2. **To check current state** → `curl http://localhost:8423/info/<target>`
3. **To control** → appropriate action endpoint (see references/api.md)
4. **Confirm to user** with what was done; include state if queried

## Quick Reference

```bash
# Status
curl http://localhost:8423/status

# List
curl http://localhost:8423/list/rooms
curl http://localhost:8423/list/devices
curl http://localhost:8423/list/devices/Kitchen

# Query
curl http://localhost:8423/info/Office/Spotlights

# Control
curl http://localhost:8423/toggle/Office/Spotlights
curl http://localhost:8423/on/Kitchen/Light
curl http://localhost:8423/brightness/50/Bedroom/Lamp
curl http://localhost:8423/scene/Goodnight
```

For the full endpoint list, all control actions, and URL scheme reference: see [references/api.md](references/api.md).
