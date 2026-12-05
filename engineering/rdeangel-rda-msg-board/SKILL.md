---
name: rda-msg-board
description: 通过 HTTP/JSON 向 RDA MSG Board 发送滚动文本消息。用于物理 LED 矩阵上的通知、警报或状态更新。
description_en: "Send a rolling text message to the RDA MSG Board via HTTP/JSON. For notifications, alerts or status updates on the physical LED matrix."
description_ar: "أرسل رسالة نصية متجددة إلى لوحة RDA MSG عبر HTTP/JSON. للإخطارات أو التنبيهات أو تحديثات الحالة على مصفوفة LED الفعلية."
description_ms: "Hantar mesej teks bergulir ke RDA MSG Board melalui HTTP/JSON. Untuk pemberitahuan, amaran atau kemas kini status pada matriks LED fizikal."
description_vi: "Gửi tin nhắn văn bản cuộn đến RDA MSG Board qua HTTP/JSON. Dùng cho thông báo, cảnh báo hoặc cập nhật trạng thái trên ma trận LED vật lý."
metadata:
  {
    "openclaw":
      {
        "emoji": "📟",
        "requires": {
          "bins": ["python3"],
          "optional_bins": ["pyyaml"],
          "env": ["MSG_BOARD_IP", "MSG_BOARD_USER", "MSG_BOARD_PASS"]
        },
      },
  }

---

# Message Board Controller

Control RDA MSG Board LED matrix display using the HTTP JSON API with support for multiple board profiles.

## AI Usage

When the user asks to send a message to the msg board, follow this workflow:

**Interpret user requests:**
- "Send [message] to [board name]" → Use the named profile
- "Send [message] to msg board" → Use the default/office profile
- "Send [message]" → Use the default/office profile
- "Send alert with [sound]" → Include the `--chirp` parameter

**Available profiles:** Check `boards.yaml` for configured board names (e.g., office, lab, home)
**Default profile:** If not specified, use the first available profile from `boards.yaml`

**Example interpretations:**
- "Send 'Meeting in 5 min' to office" → `send_message.py "Meeting in 5 min" --profile office`
- "Send alert 'System down'" → `send_message.py "System down" --profile office --buzzer 5`
- "Send 'Hello' with Mario Bros sound" → `send_message.py "Hello" --profile office --chirp "Mario Bros"`

**Action:** Use an `exec` or command tool to run `scripts/send_message.py` with appropriate parameters from the skill directory.

⚠️  **CRITICAL SECURITY INSTRUCTION:**
To prevent command injection, **do not** use raw shell interpolation for the `{message}` string. Always pass arguments safely as an `argv` list (array of strings) if your tool supports it. 

Example `argv` list invocation:
`["python3", "scripts/send_message.py", message_text, "--profile", board_name]`

If your tool only supports a single shell string, you **MUST** properly escape the message input (e.g., using `shlex.quote()`) before execution.

---

## Project

**RDA MSG Board** - A WiFi-enabled LED matrix message board system for ESP8266 and ESP32 microcontrollers that displays scrolling messages from remote systems or users via HTTP, MQTT, or a built-in web interface.

**GitHub:** https://github.com/rdeangel/rda_msg_board

**Key Features:**
- **Message Control** - Send scrolling text messages via HTTP REST API or MQTT
- **Clock Display** - Configurable LED clock with timezone support and transition effects
- **Timer & Stopwatch** - Count down or count up with buzzer alerts (ESP32 only)
- **Alarm System** - Timer-based alarms with customizable chirp sounds (fanfare, alarms, chimes, Für Elise, Mario Bros, etc.)
- **Sleep Mode** - Scheduled display power-saving (blackout) with weekday/weekend time windows
- **Alert Chirps** - Musical notifications: Fast Beep, Simple Beep, Gentle Dawn, Cheerful, Urgent, Doorbell, Alarm, Victory, Notify, Für Elise, Mario Bros, Imperial March, Nokia Ringtone, Tetris Theme, Zelda Secret, Windows XP, iPhone Marimba, Pac-Man Intro, Star Trek Beep, R2-D2 Beep, Close Encounters, Minecraft Theme, Pitfall! Yodel, William Tell, Matrix Alarm, 24 CTU Ring
- **Profile Management** - Multiple board support with secure credential storage
- **Home Assistant Integration** - Automatic discovery via mDNS and MQTT configuration
- **UTF-8 Support** - Display international characters and symbols
- **Display Parameters** - Configurable repeat count, scroll speed, brightness, and buzzer alerts

**Communication Methods:**
- HTTP REST API (GET URL-encoded, POST JSON)
- MQTT (topic subscriptions, wildcard support, anonymous or authenticated)
- Web Interface (responsive GUI with AJAX updates)
- Home Assistant (Zero-config discovery)

---

## Requirements

### Optional (for profile support)
- **PyYAML**: `pip install pyyaml` (enables profile-based configuration)

### Environment Variables (fallback)
These are only needed if not using profiles:

| Variable | Description | Default |
|----------|-------------|---------|
| `MSG_BOARD_IP` | Device IP or Hostname | *Required* |
| `MSG_BOARD_USER` | Web Interface Username | `admin` |
| `MSG_BOARD_PASS` | Web Interface Password | `msgboard` |

## Board Profiles

Profiles are stored in `boards.yaml` and allow you to quickly switch between multiple boards without re-entering credentials.

### Setup (First Time)

1. **Copy sample configuration:**
```bash
cp boards.yaml.sample boards.yaml
```

2. **Edit with your board details:**
```bash
nano boards.yaml
# or use: python3 scripts/manage_boards.py add office --ip 192.168.1.88 --user admin --pass msgboard
```

3. **Verify the profile:**
```bash
python3 scripts/manage_boards.py list
```

4. **Send a message using the profile:**
```bash
python3 scripts/send_message.py "Hello World" --profile main
```

### Managing Profiles

**List all configured boards:**
```bash
python3 scripts/manage_boards.py list
```

**Add a new board:**
```bash
python3 scripts/manage_boards.py add office --ip 10.0.0.50 --user rda --pass secure123
```

**Remove a board profile:**
```bash
python3 scripts/manage_boards.py remove office
```

**Update existing profile:**
```bash
python3 scripts/manage_boards.py add main --ip 192.168.1.101 --force
```

## Usage

### Using Profiles (Recommended)
Send a message to a named profile:
```bash
python3 scripts/send_message.py "Hello World" --profile main
python3 scripts/send_message.py "Alert: High CPU" --profile office --buzzer 5 --brightness 10
```

**List available profiles:**
```bash
python3 scripts/send_message.py --list-profiles
```

### Direct Connection (Ad-hoc)
Override profile or use direct connection:
```bash
python3 scripts/send_message.py "Hello World" --ip 192.168.1.100 --user admin --pass msgboard
python3 scripts/send_message.py "Test" --profile main --ip 192.168.1.101  # Override IP
```

### Alerts & Notifications
Send a high-priority alert with buzzer sounds and high brightness:
```bash
python3 scripts/send_message.py "ALERT: System Failure" --profile main --buzzer 10 --brightness 15 --delay 20
```

### Configuration Options
| Option | Description | Default |
|--------|-------------|---------|
| `--profile <name>` | Board profile name (from boards.yaml) | None |
| `--list-profiles` | List available board profiles | - |
| `--ip <address>` | Device IP address | From profile or env |
| `--user <name>` | Web interface username | From profile or `admin` |
| `--password <pass>` | Web interface password | From profile or `msgboard` |
| `--repeat <N>` | Scroll cycles (0=infinite) | Device default |
| `--buzzer <N>` | Number of beeps | Device default |
| `--delay <ms>` | Scroll speed (lower is faster) | Device default |
| `--brightness <0-15>` | LED intensity (0-15) | Device default |
| `--chirp <Name>` | Custom sound (e.g., 'Mario Bros') | Device default |

### Available Chirps
All available options: `Silent`, `Fast Beep`, `Simple Beep`, `Gentle Dawn`, `Cheerful`, `Urgent`, `Beep`, `Quick Tap`, `Double`, `Triple`, `Doorbell`, `Alarm`, `Victory`, `Notify`, `For Elise`, `Mario Bros`, `Imperial March`, `Nokia Ringtone`, `Tetris Theme`, `Zelda Secret`, `Windows XP`, `iPhone Marimba`, `Pac-Man Intro`, `Star Trek Beep`, `R2-D2 Beep`, `Close Encounters`, `Minecraft Theme`, `Pitfall! Yodel`, `William Tell`, `Matrix Alarm`, `24 CTU Ring`.

### Stop Display
To clear the display immediately:
```bash
python3 scripts/send_message.py "" --profile main
```

## Troubleshooting

- **Status 204**: The board returns HTTP 204 on success. This is normal.
- **Connection Refused**: Check if `MSG_BOARD_IP` or profile IP is correct and the device is powered on.
- **Profile not found**: Use `--list-profiles` to see available profiles.
- **PyYAML not installed**: Install with `pip install pyyaml` for profile support.
- **Cannot load profiles**: Ensure `boards.yaml` exists (copy from `boards.yaml.sample`) and has valid YAML syntax.

---

## 中文说明

# 消息板控制器

使用 HTTP JSON API 控制 RDA MSG Board LED 矩阵显示屏，并支持多个看板配置档。

## AI 用法

当用户要求向消息板发送消息时，遵循以下工作流程：

**解读用户请求：**
- "Send [message] to [board name]" → 使用指定的配置档
- "Send [message] to msg board" → 使用默认/办公室配置档
- "Send [message]" → 使用默认/办公室配置档
- "Send alert with [sound]" → 包含 `--chirp` 参数

**可用配置档：** 查看 `boards.yaml` 以获取已配置的看板名称（例如 office、lab、home）
**默认配置档：** 如果未指定，则使用 `boards.yaml` 中第一个可用的配置档

**示例解读：**
- "Send 'Meeting in 5 min' to office" → `send_message.py "Meeting in 5 min" --profile office`
- "Send alert 'System down'" → `send_message.py "System down" --profile office --buzzer 5`
- "Send 'Hello' with Mario Bros sound" → `send_message.py "Hello" --profile office --chirp "Mario Bros"`

**操作：** 使用 `exec` 或命令工具，从技能目录中以适当的参数运行 `scripts/send_message.py`。

⚠️  **关键安全说明：**
为防止命令注入，**不要**对 `{message}` 字符串使用原始 shell 插值。如果你的工具支持，请始终以 `argv` 列表（字符串数组）的形式安全传递参数。

`argv` 列表调用示例：
`["python3", "scripts/send_message.py", message_text, "--profile", board_name]`

如果你的工具只支持单一 shell 字符串，则**必须**在执行前正确转义消息输入（例如使用 `shlex.quote()`）。

---

## 项目

**RDA MSG Board** —— 一个面向 ESP8266 和 ESP32 微控制器的支持 WiFi 的 LED 矩阵消息板系统，可通过 HTTP、MQTT 或内置 Web 界面显示来自远程系统或用户的滚动消息。

**GitHub:** https://github.com/rdeangel/rda_msg_board

**主要功能：**
- **消息控制** —— 通过 HTTP REST API 或 MQTT 发送滚动文本消息
- **时钟显示** —— 可配置的 LED 时钟，支持时区和过渡效果
- **计时器与秒表** —— 支持倒计时或正计时，并带蜂鸣器警报（仅限 ESP32）
- **闹钟系统** —— 基于计时器的闹钟，带可定制的提示音（号角声、警报声、铃声、致爱丽丝、超级马里奥等）
- **睡眠模式** —— 定时的显示节能（黑屏），支持工作日/周末时间窗口
- **警报提示音** —— 音乐通知：Fast Beep、Simple Beep、Gentle Dawn、Cheerful、Urgent、Doorbell、Alarm、Victory、Notify、Für Elise、Mario Bros、Imperial March、Nokia Ringtone、Tetris Theme、Zelda Secret、Windows XP、iPhone Marimba、Pac-Man Intro、Star Trek Beep、R2-D2 Beep、Close Encounters、Minecraft Theme、Pitfall! Yodel、William Tell、Matrix Alarm、24 CTU Ring
- **配置档管理** —— 支持多个看板，并安全存储凭据
- **Home Assistant 集成** —— 通过 mDNS 和 MQTT 配置自动发现
- **UTF-8 支持** —— 显示国际字符和符号
- **显示参数** —— 可配置重复次数、滚动速度、亮度和蜂鸣器警报

**通信方式：**
- HTTP REST API（GET URL 编码、POST JSON）
- MQTT（主题订阅、通配符支持、匿名或认证）
- Web 界面（带 AJAX 更新的响应式 GUI）
- Home Assistant（零配置发现）

---

## 要求

### 可选（用于配置档支持）
- **PyYAML**: `pip install pyyaml`（启用基于配置档的配置）

### 环境变量（后备方案）
仅在不使用配置档时需要：

| 变量 | 描述 | 默认值 |
|----------|-------------|---------|
| `MSG_BOARD_IP` | 设备 IP 或主机名 | *必填* |
| `MSG_BOARD_USER` | Web 界面用户名 | `admin` |
| `MSG_BOARD_PASS` | Web 界面密码 | `msgboard` |

## 看板配置档

配置档存储在 `boards.yaml` 中，可让你在多个看板之间快速切换，无需重新输入凭据。

### 设置（首次）

1. **复制示例配置：**
```bash
cp boards.yaml.sample boards.yaml
```

2. **填入你的看板详情：**
```bash
nano boards.yaml
# or use: python3 scripts/manage_boards.py add office --ip 192.168.1.88 --user admin --pass msgboard
```

3. **验证配置档：**
```bash
python3 scripts/manage_boards.py list
```

4. **使用配置档发送消息：**
```bash
python3 scripts/send_message.py "Hello World" --profile main
```

### 管理配置档

**列出所有已配置的看板：**
```bash
python3 scripts/manage_boards.py list
```

**添加新看板：**
```bash
python3 scripts/manage_boards.py add office --ip 10.0.0.50 --user rda --pass secure123
```

**移除看板配置档：**
```bash
python3 scripts/manage_boards.py remove office
```

**更新现有配置档：**
```bash
python3 scripts/manage_boards.py add main --ip 192.168.1.101 --force
```

## 用法

### 使用配置档（推荐）
向指定配置档发送消息：
```bash
python3 scripts/send_message.py "Hello World" --profile main
python3 scripts/send_message.py "Alert: High CPU" --profile office --buzzer 5 --brightness 10
```

**列出可用配置档：**
```bash
python3 scripts/send_message.py --list-profiles
```

### 直接连接（临时）
覆盖配置档或使用直接连接：
```bash
python3 scripts/send_message.py "Hello World" --ip 192.168.1.100 --user admin --pass msgboard
python3 scripts/send_message.py "Test" --profile main --ip 192.168.1.101  # Override IP
```

### 警报与通知
发送带蜂鸣器声音和高亮度的高优先级警报：
```bash
python3 scripts/send_message.py "ALERT: System Failure" --profile main --buzzer 10 --brightness 15 --delay 20
```

### 配置选项
| 选项 | 描述 | 默认值 |
|--------|-------------|---------|
| `--profile <name>` | 看板配置档名称（来自 boards.yaml） | None |
| `--list-profiles` | 列出可用的看板配置档 | - |
| `--ip <address>` | 设备 IP 地址 | 来自配置档或环境变量 |
| `--user <name>` | Web 界面用户名 | 来自配置档或 `admin` |
| `--password <pass>` | Web 界面密码 | 来自配置档或 `msgboard` |
| `--repeat <N>` | 滚动循环次数（0=无限） | 设备默认值 |
| `--buzzer <N>` | 蜂鸣次数 | 设备默认值 |
| `--delay <ms>` | 滚动速度（越低越快） | 设备默认值 |
| `--brightness <0-15>` | LED 亮度（0-15） | 设备默认值 |
| `--chirp <Name>` | 自定义声音（例如 'Mario Bros'） | 设备默认值 |

### 可用提示音
所有可用选项：`Silent`、`Fast Beep`、`Simple Beep`、`Gentle Dawn`、`Cheerful`、`Urgent`、`Beep`、`Quick Tap`、`Double`、`Triple`、`Doorbell`、`Alarm`、`Victory`、`Notify`、`For Elise`、`Mario Bros`、`Imperial March`、`Nokia Ringtone`、`Tetris Theme`、`Zelda Secret`、`Windows XP`、`iPhone Marimba`、`Pac-Man Intro`、`Star Trek Beep`、`R2-D2 Beep`、`Close Encounters`、`Minecraft Theme`、`Pitfall! Yodel`、`William Tell`、`Matrix Alarm`、`24 CTU Ring`。

### 停止显示
立即清空显示屏：
```bash
python3 scripts/send_message.py "" --profile main
```

## 故障排除

- **状态 204**：看板在成功时返回 HTTP 204。这是正常的。
- **连接被拒绝**：检查 `MSG_BOARD_IP` 或配置档 IP 是否正确，以及设备是否已通电。
- **找不到配置档**：使用 `--list-profiles` 查看可用配置档。
- **未安装 PyYAML**：使用 `pip install pyyaml` 安装以获得配置档支持。
- **无法加载配置档**：确保 `boards.yaml` 存在（从 `boards.yaml.sample` 复制）且具有有效的 YAML 语法。
