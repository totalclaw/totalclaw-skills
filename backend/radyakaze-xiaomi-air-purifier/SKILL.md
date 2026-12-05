---
name: xiaomi-air-purifier
description: 通过小米云监控小米空气净化器4 Lite。当被要求检查空气质量、湿度、净化器状态、打开/关闭空气净化器或更改风扇模式/级别时使用。支持多房间设置。
description_en: "Monitor Xiaomi Air Purifier 4 Lite via Xiaomi Cloud. Use when asked to check air quality, humidity, purifier status, turn air purifier on/off or change fan mode/level. Supports multi-room Settings."
description_ar: "مراقبة جهاز Xiaomi Air Purifier 4 Lite عبر Xiaomi Cloud. استخدمه عندما يُطلب منك التحقق من جودة الهواء والرطوبة وحالة جهاز تنقية الهواء أو تشغيل/إيقاف تشغيل جهاز تنقية الهواء أو تغيير وضع/مستوى المروحة. يدعم إعداد غرف متعددة."
description_ms: "Pantau Xiaomi Air Purifier 4 Lite melalui Xiaomi Cloud. Gunakan apabila diminta menyemak kualiti udara, kelembapan, status penulen, menghidupkan/mematikan penulen udara atau menukar mod/tahap kipas. Menyokong Tetapan berbilang bilik."
description_vi: "Giám sát Xiaomi Mi Air Purifier 4 Lite qua Xiaomi Cloud. Sử dụng khi được yêu cầu kiểm tra chất lượng không khí, độ ẩm, trạng thái máy lọc, bật/tắt máy lọc không khí hoặc thay đổi chế độ/mức quạt. Hỗ trợ nhiều Cài đặt."

---

# Xiaomi Air Purifier Control

Control and monitor Xiaomi Air Purifier 4 Lite (`zhimi.airp.rmb1`) via Xiaomi Cloud API. Supports multiple devices and room-based targeting.

## Setup

1. Install dependencies:
```bash
cd xiaomi-air-purifier && pnpm install
```

2. Login to Mi Cloud (OTP will be sent via SMS/Email):
```bash
pnpm exec xmihome login -u <email/phone> -p <password> -c <country>
```
Supported countries: `sg`, `ru`, `us`, `cn`

3. List devices to verify discovery:
```bash
node scripts/purifier.js devices
```

## Usage

Commands can be targeted by **Room Name**, **Device Name**, or **DID**. If no target is provided, it uses the selected default or the only available device.

```bash
node scripts/purifier.js status [room]      # Check status (e.g., status Bedroom)
node scripts/purifier.js status-full [room] # Show full status (incl. filter)
node scripts/purifier.js on [room]          # Power on
node scripts/purifier.js off [room]         # Power off
node scripts/purifier.js mode <0-2> [room]  # 0=Auto, 1=Sleep, 2=Favorite
node scripts/purifier.js level <0-14> [room]# Fan speed (Favorite mode)
node scripts/purifier.js brightness <0-2> [room]
node scripts/purifier.js buzzer <on|off> [room]
node scripts/purifier.js lock <on|off> [room]
```

## Quick Reference

| Property | siid | piid | Type | Description |
|----------|------|------|------|-------------|
| Power | 2 | 1 | bool | On/Off |
| Mode | 2 | 4 | int | 0=Auto, 1=Sleep, 2=Favorite |
| Humidity | 3 | 1 | int | Relative humidity (%) |
| PM2.5 | 3 | 4 | int | Air quality (μg/m³) |
| Temperature | 3 | 7 | float | Temperature (°C) |
| Filter Life | 4 | 1 | int | Filter remaining (%) |
| Buzzer | 6 | 1 | bool | Notification sound on/off |
| Child Lock | 8 | 1 | bool | Physical button lock |
| Fan Level | 9 | 11 | int | 0-14 (Favorite mode) |
| Brightness | 13 | 2 | int | 0=Off, 1=Dim, 2=On |
