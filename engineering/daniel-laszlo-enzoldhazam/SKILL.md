---
name: enzoldhazam
description: 控制 NGBS iCON 智能家居恒温器。当用户询问家庭温度、供暖、恒温器控制或想要调节室温时使用。
description_en: "Control your NGBS iCON smart home thermostat. Used when the user inquires about home temperature, heating, thermostat control or wants to adjust the room temperature."
description_ar: "تحكم في منظم حرارة المنزل الذكي NGBS iCON. يستخدم عندما يستفسر المستخدم عن درجة حرارة المنزل أو التدفئة أو التحكم في الحرارة أو يريد ضبط درجة حرارة الغرفة."
description_ms: "Kawal termostat rumah pintar NGBS iCON. Gunakan apabila pengguna bertanya tentang suhu rumah, pemanasan, kawalan termostat atau ingin melaraskan suhu bilik."
description_vi: "Điều khiển bộ điều nhiệt nhà thông minh NGBS iCON. Dùng khi người dùng hỏi về nhiệt độ nhà, hệ thống sưởi, điều khiển bộ điều nhiệt hoặc muốn điều chỉnh nhiệt độ phòng."

---

# enzoldhazam

Control NGBS iCON Smart Home thermostats via enzoldhazam.hu.

## Setup

1. Install the CLI:
```bash
git clone https://github.com/daniel-laszlo/enzoldhazam.git
cd enzoldhazam
go build -o enzoldhazam ./cmd/enzoldhazam
sudo mv enzoldhazam /usr/local/bin/
```

2. Login (credentials stored in macOS Keychain):
```bash
enzoldhazam login
```

Or set environment variables:
```bash
export ENZOLDHAZAM_USER="your-email"
export ENZOLDHAZAM_PASS="your-password"
```

## Commands

| Command | Description |
|---------|-------------|
| `enzoldhazam status` | Show all rooms with temperatures |
| `enzoldhazam status --json` | JSON output for parsing |
| `enzoldhazam get <room>` | Get specific room details |
| `enzoldhazam set <room> <temp>` | Set target temperature |
| `enzoldhazam login` | Save credentials to Keychain |
| `enzoldhazam logout` | Clear stored credentials |

## Examples

```bash
# Check current temperatures
enzoldhazam status

# Set a room to 22°C
enzoldhazam set "Living Room" 22

# Get room info as JSON
enzoldhazam get "Bedroom" --json
```

## Instructions

When the user asks about home temperature, heating, or thermostats:

1. Use `enzoldhazam status` to check current state
2. Use `enzoldhazam set <room> <temp>` to change temperature
3. Parse `--json` output when you need to process the data

Always confirm temperature changes with the user before executing.
