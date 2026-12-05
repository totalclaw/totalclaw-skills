---
name: signal-integration
description: |
  OpenClaw 代理的完整信号信使集成。通过 signal-cli 发送/接收文本和语音消息，具有基于角色的权限（所有者/受信任/不受信任）、自动语音转录 (Whisper)、语音回复 (TTS)、对话历史记录、新联系人分类、打字指示器、已读回执以及通过 OpenClaw hooks API 的即时消息唤醒。在设置 Signal 消息传递、处理 Signal 联系人、发送/接收 Signal 消息或管理 Signal 联系人权限时使用。
description_en: "OpenClaw Agent's complete Signal messenger integration. Send/receive text and voice messages via signal-cli, with role-based permissions (owner/trusted/untrusted), automatic voice transcription (Whisper), voice replies (TTS), conversation history, new contact classification, typing indicators, read receipts, and instant message wake-up via OpenClaw hooks API. Use when setting up Signal messaging, handling Signal contacts, sending/receiving Signal messages, or managing Signal contact permissions."
description_ar: "تكامل كامل مع Signal messenger لوكيل OpenClaw. إرسال/استقبال رسائل نصية وصوتية عبر signal-cli، مع أذونات قائمة على الأدوار (مالك/موثوق/غير موثوق)، ونسخ صوتي تلقائي (Whisper)، وردود صوتية (TTS)، وسجل محادثات، وتصنيف جهات اتصال جديدة، ومؤشرات كتابة، وإشعارات قراءة، وإيقاظ فوري للرسائل عبر OpenClaw hooks API. استخدمها عند إعداد مراسلة Signal، أو التعامل مع جهات اتصال Signal، أو إرسال/استقبال رسائل Signal، أو إدارة أذونات جهات اتصال Signal."
description_ms: "Integrasi Signal Messenger lengkap untuk ejen OpenClaw. Menghantar/menerima mesej teks dan suara melalui signal-cli, dengan kebenaran berasaskan Peranan (pemilik/dipercayai/tidak dipercayai), transkripsi suara automatik (Whisper), balasan suara (TTS), sejarah Sembang, pengelasan kenalan baharu, penunjuk menaip, resit baca dan kebangkitan mesej segera melalui OpenClaw hooks API. Gunakan semasa Tetapan pemesejan Signal, mengendalikan kenalan Signal, menghantar/menerima mesej Signal atau mengurus kebenaran kenalan Signal."
description_vi: "Tích hợp đầy đủ Signal Messenger cho đại lý OpenClaw. Gửi/nhận tin nhắn văn bản và thoại qua signal-cli, với quyền dựa trên Vai trò (chủ sở hữu/đáng tin cậy/không đáng tin cậy), chép lời thoại tự động (Whisper), trả lời bằng giọng nói (TTS), lịch sử Trò chuyện, phân loại liên hệ mới, chỉ báo đang nhập, biên nhận đã đọc và đánh thức tin nhắn tức thì qua OpenClaw hooks API. Sử dụng khi nhắn tin Signal Cài đặt, xử lý liên hệ Signal, gửi/nhận tin nhắn Signal hoặc quản lý quyền liên hệ Signal."

---

# Signal Integration

Complete Signal messenger integration with security-first contact management.

## Feature Overview

- **Text & voice messaging** — Send and receive text messages, voice notes, images, and attachments
- **Role-based permissions** — Three-tier contact system (owner/trusted/untrusted) controls who can instruct your agent to execute commands, modify files, or access private information
- **New contact triage** — Unknown senders are flagged for owner approval before the agent engages; prevents prompt injection via unsolicited messages
- **Voice transcription** — Incoming voice messages transcribed via Whisper (or any STT engine) for processing
- **Voice replies** — Generate spoken responses via TTS and send as audio attachments
- **Conversation history** — Per-contact message logs with timestamps for context continuity
- **Typing indicators** — Shows "typing..." in the recipient's Signal app before sending
- **Read & viewed receipts** — Marks messages as read; sends "viewed" receipt for voice messages
- **UUID contact support** — Handles both phone number and UUID-based Signal contacts
- **Instant wake** — Triggers OpenClaw's `/hooks/wake` API on new messages for immediate response (no waiting for next heartbeat)
- **Auto-logging** — All sent and received messages logged to conversation files

## Prerequisites

- **signal-cli** (v0.13.x+): Java-based Signal client — [github.com/AsamK/signal-cli](https://github.com/AsamK/signal-cli)
- **ffmpeg**: Audio format conversion
- **A phone number**: For Signal registration (can be a VoIP number)
- **OpenClaw hooks**: For instant wake-on-message (optional but recommended)

### Optional (for voice messages)

- **Whisper** (or whisper.cpp): Speech-to-text transcription
- **TTS engine** (Coqui, Piper, or OpenClaw's built-in `tts` tool): Text-to-speech for voice replies

## Setup

### 1. Install signal-cli

```bash
# Download latest release
SIGNAL_CLI_VERSION="0.13.12"
curl -L "https://github.com/AsamK/signal-cli/releases/download/v${SIGNAL_CLI_VERSION}/signal-cli-${SIGNAL_CLI_VERSION}-Linux.tar.gz" | tar xz
sudo mv signal-cli-${SIGNAL_CLI_VERSION}/bin/signal-cli /usr/local/bin/
sudo mv signal-cli-${SIGNAL_CLI_VERSION}/lib /usr/local/lib/signal-cli

# Or install to user directory
mv signal-cli-${SIGNAL_CLI_VERSION} ~/.local/share/signal-cli-install
ln -s ~/.local/share/signal-cli-install/bin/signal-cli ~/.local/bin/signal-cli
```

Requires Java 21+: `sudo apt install openjdk-21-jre-headless`

### 2. Register a number

```bash
# Register with SMS verification
signal-cli -a +YOUR_NUMBER register

# Enter the verification code
signal-cli -a +YOUR_NUMBER verify CODE

# Set your profile name
signal-cli -a +YOUR_NUMBER updateProfile --given-name "YourName" --family-name "Bot"
```

### 3. Configure the scripts

Edit `scripts/signal-poll.sh` and `scripts/signal-send.sh`:
- Set `SIGNAL_NUMBER` to your registered number
- Set `SIGNAL_CLI` to your signal-cli binary path
- Set `STATE_DIR` to your preferred state directory (default: `~/.signal-state`)
- Add known contacts to `ALLOWLIST` and `CONTACTS` in signal-poll.sh

### 4. Set up cron polling

```bash
# Poll every minute
crontab -e
# Add: * * * * * /path/to/scripts/signal-poll.sh
```

### 5. Configure OpenClaw wake hook (recommended)

Add to your `openclaw.json` config:
```json
{
  "hooks": {
    "wake": {
      "enabled": true,
      "token": "your-secret-token"
    }
  }
}
```

Then set the same token in `signal-poll.sh` (`WAKE_TOKEN` variable) and the OpenClaw URL (`WAKE_URL`).

## Architecture

```
signal-cli ←→ signal-poll.sh (cron every 1min)
                  ├── Parses text + attachments
                  ├── Logs to conversations/<sender>.log
                  ├── Writes pending_wakes file
                  └── POSTs to OpenClaw /hooks/wake API
                  
Agent (heartbeat/wake)
  ├── Reads pending_wakes
  ├── Reads conversation history for context
  ├── Transcribes voice messages (Whisper)
  ├── Generates reply (text or voice)
  └── Sends via signal-send.sh
```

## Sending Messages

```bash
# Text message
scripts/signal-send.sh +1234567890 "Hello!"

# With attachment
signal-cli -a +YOUR_NUMBER send +RECIPIENT -m "Check this out" -a /path/to/file

# Voice message (generate TTS then send as attachment)
# 1. Generate audio (use your TTS engine)
# 2. Convert to m4a: ffmpeg -i voice.wav -c:a aac -b:a 64k voice.m4a
# 3. Send: signal-cli -a +YOUR_NUMBER send +RECIPIENT -m "" -a voice.m4a
```

## Receiving Messages

The poll script handles receiving automatically. In your HEARTBEAT.md, add:

```markdown
### Signal Messages (check first!)
cat /path/to/.signal-state/pending_wakes 2>/dev/null
```

When processing a wake:
1. Read `pending_wakes` for new message summary
2. Read `conversations/<sender>.log` for full context
3. For voice messages: transcribe the attachment path with Whisper
4. Respond via `signal-send.sh` or voice attachment
5. Clear: `> /path/to/.signal-state/pending_wakes`

## Voice Message Handling

### Transcribing incoming voice messages

```bash
# Convert to WAV for Whisper
ffmpeg -i /path/to/attachment.m4a -ar 16000 -ac 1 -c:a pcm_s16le /tmp/audio.wav -y

# Transcribe (whisper.cpp server example)
curl -s http://127.0.0.1:8080/inference -F "file=@/tmp/audio.wav" -F "language=en"

# Or use OpenAI Whisper, faster-whisper, etc.
```

### Sending voice replies

```bash
# 1. Generate speech (example with a local TTS server)
curl -X POST http://127.0.0.1:5002/tts \
  -H "Content-Type: application/json" \
  -d '{"text": "Your message here", "language": "en"}' \
  -o /tmp/voice.wav

# 2. Convert to m4a for Signal
ffmpeg -i /tmp/voice.wav -c:a aac -b:a 64k /tmp/voice.m4a -y

# 3. Send as attachment
signal-cli -a +YOUR_NUMBER send +RECIPIENT -m "" -a /tmp/voice.m4a
```

## Contact Management

### New contacts (UUID-based)

When someone new messages you, signal-cli may show them as a UUID (no phone number). The poll script handles both phone numbers and UUIDs.

```bash
# Accept a message request
signal-cli -a +YOUR_NUMBER sendMessageRequestResponse --type accept UUID_OR_NUMBER

# List all known identities
signal-cli -a +YOUR_NUMBER listIdentities
```

### Triage workflow

Unknown senders are logged to `.signal-state/triage.log` and flagged in `pending_wakes` with `⚠️ NEW CONTACT`. The agent should:
1. Notify the owner about the new contact
2. Wait for approval before engaging
3. Add approved contacts to `ALLOWLIST` in signal-poll.sh

## Typing Indicators & Read Receipts

The send script automatically shows a typing indicator before sending. The poll script sends read receipts and "viewed" receipts for voice messages.

## File Reference

- `scripts/signal-poll.sh` — Cron-based message receiver with wake integration
- `scripts/signal-send.sh` — Send wrapper with typing indicator and conversation logging
- `references/troubleshooting.md` — Common issues and fixes

---

## 中文说明

# Signal Integration

完整的 Signal 信使集成，采用安全优先的联系人管理。

## 功能概览

- **文本与语音消息** — 收发文本消息、语音便条、图片和附件
- **基于角色的权限** — 三级联系人系统（所有者/受信任/不受信任）控制谁可以指示你的代理执行命令、修改文件或访问私密信息
- **新联系人分类** — 未知发送者会被标记以待所有者批准，代理才会与之互动；防止通过未经请求的消息进行提示注入
- **语音转录** — 通过 Whisper（或任意 STT 引擎）转录收到的语音消息以便处理
- **语音回复** — 通过 TTS 生成语音响应并作为音频附件发送
- **对话历史** — 按联系人记录带时间戳的消息日志，以保持上下文连续性
- **打字指示器** — 在发送前于收件人的 Signal 应用中显示“正在输入…”
- **已读与已查看回执** — 将消息标记为已读；为语音消息发送“已查看”回执
- **UUID 联系人支持** — 同时处理基于电话号码和基于 UUID 的 Signal 联系人
- **即时唤醒** — 收到新消息时触发 OpenClaw 的 `/hooks/wake` API 以立即响应（无需等待下一次心跳）
- **自动记录** — 所有发送和接收的消息都记录到对话文件中

## 前提条件

- **signal-cli**（v0.13.x+）：基于 Java 的 Signal 客户端 — [github.com/AsamK/signal-cli](https://github.com/AsamK/signal-cli)
- **ffmpeg**：音频格式转换
- **一个电话号码**：用于 Signal 注册（可以是 VoIP 号码）
- **OpenClaw hooks**：用于消息即时唤醒（可选但推荐）

### 可选（用于语音消息）

- **Whisper**（或 whisper.cpp）：语音转文本转录
- **TTS 引擎**（Coqui、Piper，或 OpenClaw 内置的 `tts` 工具）：用于语音回复的文本转语音

## 设置

### 1. 安装 signal-cli

```bash
# Download latest release
SIGNAL_CLI_VERSION="0.13.12"
curl -L "https://github.com/AsamK/signal-cli/releases/download/v${SIGNAL_CLI_VERSION}/signal-cli-${SIGNAL_CLI_VERSION}-Linux.tar.gz" | tar xz
sudo mv signal-cli-${SIGNAL_CLI_VERSION}/bin/signal-cli /usr/local/bin/
sudo mv signal-cli-${SIGNAL_CLI_VERSION}/lib /usr/local/lib/signal-cli

# Or install to user directory
mv signal-cli-${SIGNAL_CLI_VERSION} ~/.local/share/signal-cli-install
ln -s ~/.local/share/signal-cli-install/bin/signal-cli ~/.local/bin/signal-cli
```

需要 Java 21+：`sudo apt install openjdk-21-jre-headless`

### 2. 注册号码

```bash
# Register with SMS verification
signal-cli -a +YOUR_NUMBER register

# Enter the verification code
signal-cli -a +YOUR_NUMBER verify CODE

# Set your profile name
signal-cli -a +YOUR_NUMBER updateProfile --given-name "YourName" --family-name "Bot"
```

### 3. 配置脚本

编辑 `scripts/signal-poll.sh` 和 `scripts/signal-send.sh`：
- 将 `SIGNAL_NUMBER` 设为你注册的号码
- 将 `SIGNAL_CLI` 设为你的 signal-cli 二进制路径
- 将 `STATE_DIR` 设为你偏好的状态目录（默认：`~/.signal-state`）
- 在 signal-poll.sh 中将已知联系人添加到 `ALLOWLIST` 和 `CONTACTS`

### 4. 设置 cron 轮询

```bash
# Poll every minute
crontab -e
# Add: * * * * * /path/to/scripts/signal-poll.sh
```

### 5. 配置 OpenClaw 唤醒钩子（推荐）

添加到你的 `openclaw.json` 配置：
```json
{
  "hooks": {
    "wake": {
      "enabled": true,
      "token": "your-secret-token"
    }
  }
}
```

然后在 `signal-poll.sh` 中设置相同的 token（`WAKE_TOKEN` 变量）以及 OpenClaw URL（`WAKE_URL`）。

## 架构

```
signal-cli ←→ signal-poll.sh (cron every 1min)
                  ├── Parses text + attachments
                  ├── Logs to conversations/<sender>.log
                  ├── Writes pending_wakes file
                  └── POSTs to OpenClaw /hooks/wake API
                  
Agent (heartbeat/wake)
  ├── Reads pending_wakes
  ├── Reads conversation history for context
  ├── Transcribes voice messages (Whisper)
  ├── Generates reply (text or voice)
  └── Sends via signal-send.sh
```

## 发送消息

```bash
# Text message
scripts/signal-send.sh +1234567890 "Hello!"

# With attachment
signal-cli -a +YOUR_NUMBER send +RECIPIENT -m "Check this out" -a /path/to/file

# Voice message (generate TTS then send as attachment)
# 1. Generate audio (use your TTS engine)
# 2. Convert to m4a: ffmpeg -i voice.wav -c:a aac -b:a 64k voice.m4a
# 3. Send: signal-cli -a +YOUR_NUMBER send +RECIPIENT -m "" -a voice.m4a
```

## 接收消息

轮询脚本会自动处理接收。在你的 HEARTBEAT.md 中添加：

```markdown
### Signal Messages (check first!)
cat /path/to/.signal-state/pending_wakes 2>/dev/null
```

处理唤醒时：
1. 读取 `pending_wakes` 获取新消息摘要
2. 读取 `conversations/<sender>.log` 获取完整上下文
3. 对于语音消息：用 Whisper 转录附件路径
4. 通过 `signal-send.sh` 或语音附件回复
5. 清除：`> /path/to/.signal-state/pending_wakes`

## 语音消息处理

### 转录收到的语音消息

```bash
# Convert to WAV for Whisper
ffmpeg -i /path/to/attachment.m4a -ar 16000 -ac 1 -c:a pcm_s16le /tmp/audio.wav -y

# Transcribe (whisper.cpp server example)
curl -s http://127.0.0.1:8080/inference -F "file=@/tmp/audio.wav" -F "language=en"

# Or use OpenAI Whisper, faster-whisper, etc.
```

### 发送语音回复

```bash
# 1. Generate speech (example with a local TTS server)
curl -X POST http://127.0.0.1:5002/tts \
  -H "Content-Type: application/json" \
  -d '{"text": "Your message here", "language": "en"}' \
  -o /tmp/voice.wav

# 2. Convert to m4a for Signal
ffmpeg -i /tmp/voice.wav -c:a aac -b:a 64k /tmp/voice.m4a -y

# 3. Send as attachment
signal-cli -a +YOUR_NUMBER send +RECIPIENT -m "" -a /tmp/voice.m4a
```

## 联系人管理

### 新联系人（基于 UUID）

当有新的人给你发消息时，signal-cli 可能会将其显示为 UUID（没有电话号码）。轮询脚本同时处理电话号码和 UUID。

```bash
# Accept a message request
signal-cli -a +YOUR_NUMBER sendMessageRequestResponse --type accept UUID_OR_NUMBER

# List all known identities
signal-cli -a +YOUR_NUMBER listIdentities
```

### 分类工作流

未知发送者会被记录到 `.signal-state/triage.log`，并在 `pending_wakes` 中以 `⚠️ NEW CONTACT` 标记。代理应：
1. 将新联系人通知所有者
2. 在互动前等待批准
3. 将已批准的联系人添加到 signal-poll.sh 中的 `ALLOWLIST`

## 打字指示器与已读回执

发送脚本会在发送前自动显示打字指示器。轮询脚本会发送已读回执，并为语音消息发送“已查看”回执。

## 文件参考

- `scripts/signal-poll.sh` — 基于 cron 的消息接收器，集成唤醒功能
- `scripts/signal-send.sh` — 带打字指示器和对话记录的发送封装
- `references/troubleshooting.md` — 常见问题与修复方法
