---
name: lg-thinq
description: 通过 ThinQ API 控制 LG 智能电器。当用户询问其冰箱、洗衣机、烘干机、空调或其他 LG 电器时使用。支持检查状态、改变温度、切换模式（快速、环保）和监控门状态。
description_en: "Control LG smart appliances with ThinQ API. Used when users inquire about their refrigerator, washer, dryer, air conditioner or other LG appliance. Supports checking status, changing temperature, switching modes (fast, eco) and monitoring door status."
description_ar: "تحكم في أجهزة LG الذكية باستخدام ThinQ API. يُستخدم عندما يستفسر المستخدمون عن الثلاجة أو الغسالة أو المجفف أو مكيف الهواء أو أجهزة LG الأخرى. يدعم فحص الحالة، وتغيير درجة الحرارة، وأوضاع التبديل (سريع، صديق للبيئة) ومراقبة حالة الباب."
description_ms: "Kawal perkakas pintar LG melalui ThinQ API. Gunakan apabila pengguna bertanya tentang peti sejuk, mesin basuh, pengering, penghawa dingin atau perkakas LG lain. Sokong semakan status, tukar suhu, tukar mod (pantas, eko) dan pantau status pintu."
description_vi: "Điều khiển thiết bị LG thông minh qua ThinQ API. Sử dụng khi người dùng hỏi về tủ lạnh, máy giặt, máy sấy, điều hòa hoặc thiết bị LG khác. Hỗ trợ kiểm tra trạng thái, thay đổi nhiệt độ, chuyển chế độ (nhanh, tiết kiệm) và giám sát trạng thái cửa."
metadata: {"version":"1.0.0","clawdbot":{"emoji":"🧊","os":["darwin","linux"]}}
---

# LG ThinQ Skill

Control LG smart home appliances via the ThinQ Connect API.

## Setup

1. Get a Personal Access Token from https://connect-pat.lgthinq.com
2. Store token: `echo "YOUR_TOKEN" > ~/.config/lg-thinq/token`
3. Store country code: `echo "MX" > ~/.config/lg-thinq/country`

## Quick Commands

All scripts are in the skill's `scripts/` directory. Activate venv first:
```bash
cd ~/clawd && source .venv/bin/activate
```

### List Devices
```bash
python3 skills/lg-thinq/scripts/thinq.py devices
```

### Get Device Status
```bash
python3 skills/lg-thinq/scripts/thinq.py status <device_id>
python3 skills/lg-thinq/scripts/thinq.py status fridge  # alias
```

### Control Refrigerator
```bash
# Set fridge temperature (0-6°C)
python3 skills/lg-thinq/scripts/thinq.py fridge-temp 3

# Set freezer temperature (-24 to -14°C typical)
python3 skills/lg-thinq/scripts/thinq.py freezer-temp -15

# Toggle express fridge
python3 skills/lg-thinq/scripts/thinq.py express-fridge on|off

# Toggle express freeze
python3 skills/lg-thinq/scripts/thinq.py express-freeze on|off

# Toggle eco mode
python3 skills/lg-thinq/scripts/thinq.py eco on|off
```

### Washer/Dryer Status
```bash
python3 skills/lg-thinq/scripts/thinq.py status washer
python3 skills/lg-thinq/scripts/thinq.py status dryer
```

## Supported Devices

| Device | Status | Control |
|--------|--------|---------|
| Refrigerator | ✅ temp, door, modes | ✅ temp, express, eco |
| WashTower Washer | ✅ state, time | ⚠️ limited |
| WashTower Dryer | ✅ state, time | ⚠️ limited |
| Air Conditioner | ✅ temp, mode | ✅ temp, mode, fan |

## Temperature Ranges

- **Fridge**: 0°C to 6°C
- **Freezer**: -24°C to -14°C (varies by model)

## Error Handling

- `NOT_CONNECTED_DEVICE`: Device offline, check WiFi or open ThinQ app
- `INVALID_COMMAND_ERROR`: Wrong command format or value out of range
- `NOT_PROVIDED_FEATURE`: Feature not supported by this model

## Natural Language Examples

User says → Action:
- "check my fridge" → `status fridge`
- "set fridge to 5 degrees" → `fridge-temp 5`
- "turn on express freeze" → `express-freeze on`
- "is the fridge door open?" → `status fridge` (check doorStatus)
- "how's the washer doing?" → `status washer`
