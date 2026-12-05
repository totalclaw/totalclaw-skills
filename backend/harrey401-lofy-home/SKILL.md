---
name: lofy-home
description: |
  Lofy AI 助手的智能家居控制 — 场景模式（学习、放松、睡眠、早晨、苦差）、通过 Home Assistant REST API 进行设备管理、基于状态的自动化、灯光、音乐、恒温器的自然语言命令和 PC 局域网唤醒。在控制智能家居设备、激活场景模式或管理家庭自动化时使用。
description_en: "Smart home control for the Lofy AI assistant — scene modes (study, relax, sleep, morning, chores), device management via the Home Assistant REST API, state-based automation, and natural language commands for lights, music, thermostats, and PC wake-on-LAN. Use when controlling smart home devices, activating scene modes, or managing home automation."
description_ar: "التحكم المنزلي الذكي لمساعد Lofy AI — أوضاع المشاهد (الدراسة، الاسترخاء، النوم، الصباح، الأعمال الروتينية)، وإدارة الأجهزة عبر Home Assistant REST API، والأتمتة القائمة على الحالة، والأوامر باللغة الطبيعية للإضاءة والموسيقى والثرموستات، وإيقاظ الكمبيوتر عبر LAN. يُستخدم عند التحكم في أجهزة المنزل الذكي أو تفعيل أوضاع المشاهد أو إدارة أتمتة المنزل."
description_ms: "Kawalan rumah pintar pembantu Lofy AI — mod senario (belajar, berehat, tidur, pagi, kerja rumah), pengurusan peranti melalui Home Assistant REST API, automasi berasaskan keadaan, arahan bahasa semula jadi untuk lampu, muzik, termostat dan bangun LAN PC. Gunakan semasa mengawal peranti rumah pintar, mengaktifkan mod senario atau mengurus automasi rumah."
description_vi: "Điều khiển nhà thông minh của trợ lý Lofy AI — chế độ cảnh (học tập, thư giãn, ngủ, buổi sáng, việc nhà), quản lý thiết bị qua Home Assistant REST API, tự động hóa dựa trên trạng thái, lệnh ngôn ngữ tự nhiên cho đèn, nhạc, máy điều nhiệt và đánh thức PC qua LAN. Sử dụng khi điều khiển thiết bị nhà thông minh, kích hoạt chế độ cảnh hoặc quản lý tự động hóa gia đình."

---

# Home Commander — Environment Control

Controls smart home and computing environment via Home Assistant. Manages scene modes, device control, and presence-based actions.

## Data File: `data/home-config.json`

```json
{
  "scenes": {
    "study": { "lights": { "desk_lamp": { "on": true, "brightness": 100, "color_temp": "cool" } }, "music": { "playlist": "lofi-focus", "volume": 25 }, "other": { "dnd": true } },
    "chill": { "lights": { "desk_lamp": { "on": true, "brightness": 40, "color_temp": "warm" } }, "music": { "playlist": "chill-vibes", "volume": 35 }, "other": {} },
    "sleep": { "lights": {}, "music": { "playlist": "white-noise", "volume": 15 }, "other": {} }
  },
  "devices": {
    "desk_lamp": { "entity_id": "light.desk_lamp", "type": "light" },
    "speaker": { "entity_id": "media_player.room_speaker", "type": "media_player" }
  },
  "home_assistant": { "url": "http://homeassistant.local:8123", "token_env": "HA_TOKEN" }
}
```

## Scene Activation

When user says "study mode", "chill mode", etc.:
1. Read scene definition from `data/home-config.json`
2. Execute each device command via Home Assistant API
3. Confirm briefly: "Study mode ✓ — desk lamp bright, lo-fi on, DND"

### Home Assistant API

```bash
# Light control
curl -s -X POST "$HA_URL/api/services/light/turn_on" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "light.desk_lamp", "brightness_pct": 100}'

# Media playback
curl -s -X POST "$HA_URL/api/services/media_player/play_media" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -d '{"entity_id": "media_player.speaker", "media_content_id": "spotify:playlist:xxx", "media_content_type": "playlist"}'

# Wake-on-LAN
curl -s -X POST "$HA_URL/api/services/wake_on_lan/send_magic_packet" \
  -H "Authorization: Bearer $HA_TOKEN" \
  -d '{"mac": "XX:XX:XX:XX:XX:XX"}'
```

## Quick Commands

- "lights off" → turn off all lights
- "dim the lights" → all lights to 20%
- "play some music" → default to chill playlist
- "it's cold" → thermostat up 2°F
- "turn on my PC" → WOL packet
- "goodnight" → sleep mode
- "I'm heading out" → lights off, eco mode
- "I'm home" → scene based on time of day

## Instructions

1. Read `data/home-config.json` for device mappings and scenes
2. Confirm actions in ONE short message
3. If a device fails, report which one and suggest a fix
4. Never execute "turn off all devices" without confirmation
5. If Home Assistant is unreachable, report and suggest checking connection
6. Device entity_ids must be configured by user — prompt if missing
