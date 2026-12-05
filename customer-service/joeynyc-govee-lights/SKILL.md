---
name: govee-lights
description: 通过 Govee API 控制 Govee 智能灯。支持开灯/关灯、调节亮度、设置颜色、场景。用于：(1) 按名称控制单个灯光或组，(2) 设置颜色和亮度，(3) 管理设备状态
description_en: "Control Govee smart lights via Govee API. Supports turning on/off lights, adjusting brightness, Settings color, and scenes. Used for: (1) controlling individual lights or groups by name, (2) Settings color and brightness, (3) managing device status"
description_ar: "تحكم في مصابيح Govee الذكية عبر Govee API. يدعم تشغيل/إيقاف الأضواء وضبط السطوع ولون الإعدادات والمشاهد. يستخدم من أجل: (1) التحكم في الأضواء الفردية أو المجموعات حسب الاسم، (2) الإعدادات اللون والسطوع، (3) إدارة حالة الجهاز"
description_ms: "Kawal lampu pintar Govee melalui Govee API. Menyokong hidup/mati lampu, laraskan kecerahan, Tetapan warna, senario. Untuk: (1) kawal lampu atau kumpulan tunggal mengikut nama, (2) Tetapan warna dan kecerahan, (3) urus status peranti"
description_vi: "Điều khiển đèn thông minh Govee qua Govee API. Hỗ trợ bật/tắt đèn, điều chỉnh độ sáng, Cài đặt màu sắc, cảnh. Dùng cho: (1) điều khiển một đèn hoặc nhóm theo tên, (2) Cài đặt màu sắc và độ sáng, (3) quản lý trạng thái thiết bị"

---

# Govee Lights Control

Control Govee smart lights using natural language commands.

## Quick Reference

| Command | Example |
|---------|---------|
| List devices | `python3 scripts/govee.py list` |
| Turn on | `python3 scripts/govee.py on "lamp"` |
| Turn off | `python3 scripts/govee.py off "lamp"` |
| Brightness | `python3 scripts/govee.py brightness "lamp" 75` |
| Color | `python3 scripts/govee.py color "lamp" 255 100 50` |

## Natural Language Patterns

- "Turn on [device name]"
- "Turn off [device name]"
- "Set [device name] to [brightness]%"
- "Set [device name] to [color name or RGB]"
- "Dim/Brighten [device name]"

## Setup

1. Get API key from [Govee Developer Portal](https://developer.govee.com/)
2. Set environment variable: `export GOVEE_API_KEY="your-key"`
3. Install dependencies: `pip3 install requests`

## Usage Examples

```bash
# List all devices
python3 scripts/govee.py list

# Control lights
python3 scripts/govee.py on "living room"
python3 scripts/govee.py off bedroom
python3 scripts/govee.py brightness "desk lamp" 50

# Set colors (RGB 0-255)
python3 scripts/govee.py color "strip" 255 0 0      # Red
python3 scripts/govee.py color "strip" 0 255 0      # Green
python3 scripts/govee.py color "strip" 255 165 0    # Orange
```

## Troubleshooting

See [TROUBLESHOOTING.md](TROUBLESHOOTING.md) for common issues.
