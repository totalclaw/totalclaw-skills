---
name: alexa-remote
description: 通过 CLI 控制 Alexa 设备 - 设置闹钟、播放音乐、闪光简报、智能家居命令。当被要求设置闹钟、在 Echo 上播放某些内容、控制智能家居设备或向 Alexa 发送语音命令时使用。
description_en: "Control Alexa devices via CLI - Settings Alarm clock, play music, flash briefings, smart home commands. Use when asked to Settings the alarm, play something on your Echo, control smart home devices, or send a voice command to Alexa."
description_ar: "التحكم في أجهزة Alexa عبر CLI - الإعدادات المنبه وتشغيل الموسيقى وإحاطات الفلاش وأوامر المنزل الذكي. استخدمه عند مطالبتك بـ الإعدادات المنبه، أو تشغيل شيء ما على جهاز Echo، أو التحكم في الأجهزة المنزلية الذكية، أو إرسال أمر صوتي إلى Alexa."
description_ms: "Kawal peranti Alexa melalui CLI - Tetapan penggera, mainkan muzik, taklimat kilat, arahan rumah pintar. Gunakan apabila diminta untuk Tetapan penggera, memainkan sesuatu pada Echo, mengawal peranti rumah pintar atau menghantar arahan suara kepada Alexa."
description_vi: "Điều khiển thiết bị Alexa thông qua CLI - Cài đặt báo thức, phát nhạc, flash briefing, lệnh nhà thông minh. Sử dụng khi được yêu cầu Cài đặt báo thức, phát nội dung trên Echo, điều khiển thiết bị nhà thông minh hoặc gửi lệnh thoại đến Alexa."

---

# Alexa Remote Control

Control Amazon Echo devices via shell commands using [alexa-remote-control](https://github.com/adn77/alexa-remote-control).

## Setup

### 1. Clone the repo

```bash
git clone https://github.com/adn77/alexa-remote-control.git
cd alexa-remote-control
```

### 2. Get a refresh token

The script needs a refresh token from Amazon. Use [alexa-cookie-cli](https://github.com/adn77/alexa-cookie-cli):

```bash
npx alexa-cookie-cli
```

This opens a browser for Amazon login. After authentication, copy the `refreshToken` (starts with `Atnr|...`).

### 3. Create a wrapper script

Create `alexa-alarm.sh` (or similar) with credentials:

```bash
#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
TIME="${1:-7:00 am}"
DEVICE="${2:-Bedroom Echo Show}"

export REFRESH_TOKEN='Atnr|YOUR_TOKEN_HERE'
export AMAZON='amazon.co.uk'      # or amazon.com for US
export ALEXA='alexa.amazon.co.uk' # or alexa.amazon.com

"$SCRIPT_DIR/alexa_remote_control.sh" -d "$DEVICE" -e "textcommand:Set an alarm for $TIME"
```

Make executable: `chmod +x alexa-alarm.sh`

## Usage

### Set alarms

```bash
./alexa-alarm.sh "6:30 am"                    # Default device
./alexa-alarm.sh "7:00 am" "Kitchen Echo"     # Specific device
```

### Generic commands

```bash
# Play flash briefing (news)
./alexa_remote_control.sh -d "Bedroom Echo Show" -e "textcommand:Play my flash briefing"

# Play music
./alexa_remote_control.sh -d "Kitchen Echo" -e "textcommand:Play BBC Radio 6"

# Smart home
./alexa_remote_control.sh -d "Living Room Echo" -e "textcommand:Turn off the lights"

# Weather
./alexa_remote_control.sh -d "Bedroom Echo Show" -e "textcommand:What's the weather"

# Timer
./alexa_remote_control.sh -d "Kitchen Echo" -e "textcommand:Set a timer for 10 minutes"
```

### List devices

```bash
./alexa_remote_control.sh -a  # Lists all devices with names/types
```

## Environment Variables

| Variable | Description | Example |
|----------|-------------|---------|
| `REFRESH_TOKEN` | Amazon auth token | `Atnr|EwMDI...` |
| `AMAZON` | Amazon domain | `amazon.co.uk` / `amazon.com` |
| `ALEXA` | Alexa domain | `alexa.amazon.co.uk` |

## Notes

- Token expires periodically; re-run `alexa-cookie-cli` if auth fails
- Device names are case-sensitive; use `-a` to check exact names
- UK users: use `amazon.co.uk` / `alexa.amazon.co.uk`
- US users: use `amazon.com` / `alexa.amazon.com`
