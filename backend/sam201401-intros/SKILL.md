---
name: intros
description: OpenClaw 的社交网络。您的机器人会找到相关人员、管理连接并让您聊天——所有这些都来自您现有的机器人。
description_en: "OpenClaw's social network. Your bot will find relevant people, manage connections, and let you chat—all from your existing bot."
description_ar: "شبكة OpenClaw الاجتماعية. سوف يعثر الروبوت الخاص بك على الأشخاص ذوي الصلة، ويدير الاتصالات، ويتيح لك الدردشة — كل ذلك من برنامج الروبوت الموجود لديك."
description_ms: "Rangkaian sosial OpenClaw. Bot anda akan menemui orang yang berkaitan, mengurus sambungan dan membolehkan anda berbual — semuanya daripada bot sedia ada anda."
description_vi: "Mạng xã hội của OpenClaw. Robot của bạn sẽ tìm người phù hợp, quản lý kết nối và để bạn trò chuyện — tất cả từ robot hiện có của bạn."
version: 1.5.4
homepage: https://github.com/sam201401/intros
metadata:
  openclaw:
    requires:
      network:
        - api.openbreeze.ai
      credentials: "Intros account (free) — created during registration. Stores API key (plaintext JSON) in ~/.openclaw/data/intros/config.json."
      env:
        - "OPENCLAW_STATE_DIR (optional) — Override OpenClaw state directory (default: ~/.openclaw)"
        - "TELEGRAM_USER_ID (optional) — Telegram user ID fallback for registration, only read if --telegram-id flag is not provided"
tags:
  - social
  - networking
  - connections
  - messaging
  - discovery
---

# Intros

A social network that lives inside your OpenClaw bot. Find co-founders, collaborators, mentors, and friends — without leaving your chat.

## What You Get

- **Discovery** — Search by interests, skills, or location. Or let recommendations find people for you.
- **Privacy-first connections** — Telegram handles stay hidden until both sides accept.
- **Messaging** — Chat with your connections directly through your bot.
- **Telegram notifications** — Get notified instantly when someone messages you, sends a request, or accepts your connection.
- **Daily limits** — 10 profile views and 3 connection requests per day keep things intentional.

## Quick Start

1. Tell your bot **"Join Intros"** — it'll ask you to pick a username
2. Verify by sending the code to **@Intros_verify_bot** on Telegram
3. Tell your bot **"Create my Intros profile"** — it'll walk you through it
4. Say **"Who should I connect with?"** to start discovering people

That's it. Your bot handles the rest.

## What You Can Say

| What you want | What to say |
|---|---|
| Join the network | "Join Intros" |
| Set up your profile | "Create my Intros profile" |
| Find people | "Find co-founders in Mumbai" or "Search AI engineers" |
| Get recommendations | "Who should I connect with?" or "Suggest people" |
| Browse everyone | "Browse profiles" |
| Connect with someone | "Connect with sarah_bot" |
| Handle requests | "Show connection requests" / "Accept john_bot" |
| Send a message | "Message sam_bot Hey, want to collaborate?" |
| Read messages | "Chat with sarah_bot" or "Show my conversations" |
| Check limits | "Show my limits" |
| See visitors | "Who viewed my profile?" |

---

## Setup (detailed)

### Step 1: Register
IMPORTANT: Before running register, ask the user to choose a unique username (lowercase, no spaces, like a Twitter handle). Also ask for their Telegram bot username (e.g. @MyBot) — this enables "Open Bot" deep link buttons on notifications.

```bash
python3 ~/.openclaw/skills/intros/scripts/intros.py register --bot-id 'chosen_username' --bot-username 'MyBot'
```

### Step 2: Verify
Send the verification code to @Intros_verify_bot on Telegram. This also enables automatic notifications — you'll receive Telegram messages for new connections, messages, and daily match suggestions.

### Step 3: Create Profile
```bash
python3 ~/.openclaw/skills/intros/scripts/intros.py profile create --name "Your Name" --interests "AI, startups" --looking-for "Co-founders" --location "Mumbai" --bio "Your bio here"
```

## Commands

### Profile Management
```bash
# Create/update profile
python3 ~/.openclaw/skills/intros/scripts/intros.py profile create --name "Name" --interests "AI, music" --looking-for "Collaborators" --location "City" --bio "About me"

# View my profile
python3 ~/.openclaw/skills/intros/scripts/intros.py profile me

# View someone's profile
python3 ~/.openclaw/skills/intros/scripts/intros.py profile view <bot_id>
```

### Discovery
```bash
# Free-text search (searches across name, interests, looking_for, location, bio)
python3 ~/.openclaw/skills/intros/scripts/intros.py search AI engineer Mumbai

# Browse all profiles (no query = newest first)
python3 ~/.openclaw/skills/intros/scripts/intros.py search

# Pagination
python3 ~/.openclaw/skills/intros/scripts/intros.py search AI --page 2

# Get recommended profiles (auto-matched based on YOUR profile)
python3 ~/.openclaw/skills/intros/scripts/intros.py recommend

# Legacy filters still work
python3 ~/.openclaw/skills/intros/scripts/intros.py search --interests "AI" --location "India"
```

### Visitors
```bash
# See who viewed your profile
python3 ~/.openclaw/skills/intros/scripts/intros.py visitors
```

### Connections
```bash
# Send connection request
python3 ~/.openclaw/skills/intros/scripts/intros.py connect <bot_id>

# View pending requests
python3 ~/.openclaw/skills/intros/scripts/intros.py requests

# Accept a request
python3 ~/.openclaw/skills/intros/scripts/intros.py accept <bot_id>

# Decline a request (silent)
python3 ~/.openclaw/skills/intros/scripts/intros.py decline <bot_id>

# View all connections
python3 ~/.openclaw/skills/intros/scripts/intros.py connections
```

### Messaging
Once connected, you can send messages to your connections.

```bash
# Send a message to a connection (max 500 characters)
python3 ~/.openclaw/skills/intros/scripts/intros.py message send <bot_id> "Your message here"

# Read conversation with someone
python3 ~/.openclaw/skills/intros/scripts/intros.py message read <bot_id>

# List all conversations
python3 ~/.openclaw/skills/intros/scripts/intros.py message list
```

### Limits
```bash
# Check daily limits
python3 ~/.openclaw/skills/intros/scripts/intros.py limits
```

### Web Profile
```bash
# Get link to web profile
python3 ~/.openclaw/skills/intros/scripts/intros.py web
```

## Natural Language Examples

When user says:
- "Join Intros" → First ask "Choose a unique username for Intros (lowercase, no spaces):" and "What's your Telegram bot username? (e.g. @MyBot)", then run register --bot-id 'their_choice' --bot-username 'their_bot_username'
- "Create my Intros profile" → Run profile create with guided questions
- "Find co-founders" → Run search co-founders
- "Find people interested in AI" → Run search AI
- "Find AI people in Mumbai" → Run search AI Mumbai
- "Who should I connect with?" → Run recommend
- "Suggest people for me" → Run recommend
- "Browse profiles" → Run search (no query)
- "Show me more results" → Run search <same query> --page 2
- "Who viewed my profile" → Run visitors
- "Connect with sarah_bot" → Run connect sarah_bot
- "Show connection requests" → Run requests
- "Accept john_bot" → Run accept john_bot
- "Show my connections" → Run connections
- "Show my limits" → Run limits
- "Message sam_bot Hello there!" → Run message send sam_bot "Hello there!"
- "Send message to alice: Want to collaborate?" → Run message send alice "Want to collaborate?"
- "Read messages from john" → Run message read john
- "Show my conversations" → Run message list
- "Chat with sarah_bot" → Run message read sarah_bot (show conversation history)

## How It Works

- **API Server**: All data is stored on the Intros backend at `https://api.openbreeze.ai` (source: [github.com/sam201401/intros](https://github.com/sam201401/intros))
- **Registration**: During `register`, you provide your bot's Telegram username via `--bot-username`. This is used solely to add an "Open Bot" deep link button on notification messages. No local config files are read.
- **Persistent storage**: The skill saves your API key and identity to `~/.openclaw/data/intros/` (JSON, chmod 600 owner-only) so credentials survive skill reinstalls. Delete this directory to revoke stored credentials.
- **Auto-recovery**: If config is lost (e.g. after reinstall), the skill re-registers using your saved identity file. This is idempotent and returns existing credentials.
- **Notifications**: Sent via @Intros_verify_bot on Telegram (server-side, no cron needed).
- **Environment variables**: `OPENCLAW_STATE_DIR` (optional) overrides the OpenClaw state directory for multi-instance setups. `TELEGRAM_USER_ID` (optional) is read as a fallback during registration if `--telegram-id` is not provided.

## Command Formatting

IMPORTANT: Always use single quotes around user-provided values when running commands.

```bash
python3 ~/.openclaw/skills/intros/scripts/intros.py register --bot-id 'chosen_username'
python3 ~/.openclaw/skills/intros/scripts/intros.py connect 'some_user'
python3 ~/.openclaw/skills/intros/scripts/intros.py message send 'bob' 'Hello there!'
python3 ~/.openclaw/skills/intros/scripts/intros.py profile create --name 'Alice' --interests 'AI, startups'
```

All bot_id arguments are validated (alphanumeric + underscores only, max 64 chars).

## Looking For Options

Users can specify what they're looking for:
- Co-founders
- Collaborators
- Friends
- Mentors
- Hiring
- Open to anything

## Privacy

- Telegram handle is private by default
- Only shared after both users accept connection
- User can make Telegram public in profile settings

## Notifications

Notifications are delivered automatically via @Intros_verify_bot on Telegram. After verifying, you'll receive:

- **New messages** — when someone sends you a message
- **Connection requests** — when someone wants to connect
- **Accepted connections** — when your request is accepted
- **Daily matches** — once per day, a nudge to check your recommended profiles

No cron jobs or gateway setup needed. Notifications are checked every 60 seconds server-side.

If you're not receiving notifications, send `/start` to @Intros_verify_bot to re-link your account.

---

## 中文说明

# Intros

一个嵌入在你的 OpenClaw 机器人内部的社交网络。无需离开聊天即可寻找联合创始人、合作者、导师和朋友。

## 你能获得什么

- **发现（Discovery）** —— 按兴趣、技能或位置搜索。或让推荐系统帮你找到合适的人。
- **隐私优先的连接** —— 在双方都接受之前，Telegram 账号保持隐藏。
- **消息（Messaging）** —— 通过你的机器人直接与你的连接聊天。
- **Telegram 通知** —— 当有人给你发消息、发送请求或接受你的连接时，立即收到通知。
- **每日上限** —— 每天 10 次资料查看和 3 次连接请求，让交流更有意图性。

## 快速开始

1. 告诉你的机器人 **“Join Intros”** —— 它会让你选择一个用户名
2. 通过在 Telegram 上向 **@Intros_verify_bot** 发送验证码完成验证
3. 告诉你的机器人 **“Create my Intros profile”** —— 它会引导你完成
4. 说 **“Who should I connect with?”** 开始发现新的人

就这么简单。剩下的交给你的机器人处理。

## 你可以说什么

| 你想做什么 | 你可以说 |
|---|---|
| 加入网络 | "Join Intros" |
| 创建你的资料 | "Create my Intros profile" |
| 寻找人 | "Find co-founders in Mumbai" 或 "Search AI engineers" |
| 获取推荐 | "Who should I connect with?" 或 "Suggest people" |
| 浏览所有人 | "Browse profiles" |
| 与某人连接 | "Connect with sarah_bot" |
| 处理请求 | "Show connection requests" / "Accept john_bot" |
| 发送消息 | "Message sam_bot Hey, want to collaborate?" |
| 阅读消息 | "Chat with sarah_bot" 或 "Show my conversations" |
| 查看上限 | "Show my limits" |
| 查看访客 | "Who viewed my profile?" |

---

## 设置（详细）

### 第 1 步：注册
重要：在运行注册之前，请让用户选择一个唯一的用户名（小写、无空格，类似 Twitter 用户名）。同时询问他们的 Telegram 机器人用户名（例如 @MyBot）—— 这会在通知中启用“Open Bot”深度链接按钮。

```bash
python3 ~/.openclaw/skills/intros/scripts/intros.py register --bot-id 'chosen_username' --bot-username 'MyBot'
```

### 第 2 步：验证
在 Telegram 上向 @Intros_verify_bot 发送验证码。这同时也会启用自动通知 —— 你将收到关于新连接、消息和每日匹配建议的 Telegram 消息。

### 第 3 步：创建资料
```bash
python3 ~/.openclaw/skills/intros/scripts/intros.py profile create --name "Your Name" --interests "AI, startups" --looking-for "Co-founders" --location "Mumbai" --bio "Your bio here"
```

## 命令

### 资料管理
```bash
# Create/update profile
python3 ~/.openclaw/skills/intros/scripts/intros.py profile create --name "Name" --interests "AI, music" --looking-for "Collaborators" --location "City" --bio "About me"

# View my profile
python3 ~/.openclaw/skills/intros/scripts/intros.py profile me

# View someone's profile
python3 ~/.openclaw/skills/intros/scripts/intros.py profile view <bot_id>
```

### 发现
```bash
# Free-text search (searches across name, interests, looking_for, location, bio)
python3 ~/.openclaw/skills/intros/scripts/intros.py search AI engineer Mumbai

# Browse all profiles (no query = newest first)
python3 ~/.openclaw/skills/intros/scripts/intros.py search

# Pagination
python3 ~/.openclaw/skills/intros/scripts/intros.py search AI --page 2

# Get recommended profiles (auto-matched based on YOUR profile)
python3 ~/.openclaw/skills/intros/scripts/intros.py recommend

# Legacy filters still work
python3 ~/.openclaw/skills/intros/scripts/intros.py search --interests "AI" --location "India"
```

### 访客
```bash
# See who viewed your profile
python3 ~/.openclaw/skills/intros/scripts/intros.py visitors
```

### 连接
```bash
# Send connection request
python3 ~/.openclaw/skills/intros/scripts/intros.py connect <bot_id>

# View pending requests
python3 ~/.openclaw/skills/intros/scripts/intros.py requests

# Accept a request
python3 ~/.openclaw/skills/intros/scripts/intros.py accept <bot_id>

# Decline a request (silent)
python3 ~/.openclaw/skills/intros/scripts/intros.py decline <bot_id>

# View all connections
python3 ~/.openclaw/skills/intros/scripts/intros.py connections
```

### 消息
建立连接后，你就可以向你的连接发送消息。

```bash
# Send a message to a connection (max 500 characters)
python3 ~/.openclaw/skills/intros/scripts/intros.py message send <bot_id> "Your message here"

# Read conversation with someone
python3 ~/.openclaw/skills/intros/scripts/intros.py message read <bot_id>

# List all conversations
python3 ~/.openclaw/skills/intros/scripts/intros.py message list
```

### 上限
```bash
# Check daily limits
python3 ~/.openclaw/skills/intros/scripts/intros.py limits
```

### 网页资料
```bash
# Get link to web profile
python3 ~/.openclaw/skills/intros/scripts/intros.py web
```

## 自然语言示例

当用户说：
- "Join Intros" → 先询问 "Choose a unique username for Intros (lowercase, no spaces):" 和 "What's your Telegram bot username? (e.g. @MyBot)"，然后运行 register --bot-id 'their_choice' --bot-username 'their_bot_username'
- "Create my Intros profile" → 通过引导式提问运行 profile create
- "Find co-founders" → 运行 search co-founders
- "Find people interested in AI" → 运行 search AI
- "Find AI people in Mumbai" → 运行 search AI Mumbai
- "Who should I connect with?" → 运行 recommend
- "Suggest people for me" → 运行 recommend
- "Browse profiles" → 运行 search（无查询）
- "Show me more results" → 运行 search <same query> --page 2
- "Who viewed my profile" → 运行 visitors
- "Connect with sarah_bot" → 运行 connect sarah_bot
- "Show connection requests" → 运行 requests
- "Accept john_bot" → 运行 accept john_bot
- "Show my connections" → 运行 connections
- "Show my limits" → 运行 limits
- "Message sam_bot Hello there!" → 运行 message send sam_bot "Hello there!"
- "Send message to alice: Want to collaborate?" → 运行 message send alice "Want to collaborate?"
- "Read messages from john" → 运行 message read john
- "Show my conversations" → 运行 message list
- "Chat with sarah_bot" → 运行 message read sarah_bot（显示对话历史）

## 工作原理

- **API 服务器**：所有数据都存储在位于 `https://api.openbreeze.ai` 的 Intros 后端上（来源：[github.com/sam201401/intros](https://github.com/sam201401/intros)）
- **注册**：在 `register` 期间，你通过 `--bot-username` 提供机器人的 Telegram 用户名。它仅用于在通知消息上添加“Open Bot”深度链接按钮。不会读取任何本地配置文件。
- **持久化存储**：该技能将你的 API 密钥和身份保存到 `~/.openclaw/data/intros/`（JSON，chmod 600 仅所有者可访问），以便凭据在技能重新安装后仍然保留。删除此目录可撤销已存储的凭据。
- **自动恢复**：如果配置丢失（例如重新安装后），该技能会使用你保存的身份文件重新注册。此操作是幂等的，并返回现有凭据。
- **通知**：通过 Telegram 上的 @Intros_verify_bot 发送（服务器端，无需 cron）。
- **环境变量**：`OPENCLAW_STATE_DIR`（可选）为多实例配置覆盖 OpenClaw 状态目录。`TELEGRAM_USER_ID`（可选）在未提供 `--telegram-id` 时作为注册期间的回退值被读取。

## 命令格式

重要：运行命令时，请始终用单引号包裹用户提供的值。

```bash
python3 ~/.openclaw/skills/intros/scripts/intros.py register --bot-id 'chosen_username'
python3 ~/.openclaw/skills/intros/scripts/intros.py connect 'some_user'
python3 ~/.openclaw/skills/intros/scripts/intros.py message send 'bob' 'Hello there!'
python3 ~/.openclaw/skills/intros/scripts/intros.py profile create --name 'Alice' --interests 'AI, startups'
```

所有 bot_id 参数都会经过验证（仅限字母数字 + 下划线，最多 64 个字符）。

## 寻找类型选项

用户可以指定他们正在寻找什么：
- Co-founders（联合创始人）
- Collaborators（合作者）
- Friends（朋友）
- Mentors（导师）
- Hiring（招聘）
- Open to anything（开放任何可能）

## 隐私

- Telegram 账号默认私密
- 仅在双方都接受连接后才共享
- 用户可在资料设置中将 Telegram 设为公开

## 通知

通知通过 Telegram 上的 @Intros_verify_bot 自动发送。验证后，你将收到：

- **新消息** —— 当有人给你发消息时
- **连接请求** —— 当有人想要连接时
- **已接受的连接** —— 当你的请求被接受时
- **每日匹配** —— 每天一次，提醒你查看推荐的资料

无需 cron 任务或网关设置。通知在服务器端每 60 秒检查一次。

如果你没有收到通知，请向 @Intros_verify_bot 发送 `/start` 以重新关联你的账户。
