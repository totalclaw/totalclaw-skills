---
name: imsg-autoresponder
description: 监控 iMessage/SMS 对话并根据可配置的规则、AI 提示和速率限制条件自动回复。当您需要使用 AI 根据对话上下文生成的响应来自动回复特定联系人时使用。当用户要求管理自动回复设置、联系人、提示或查看状态/历史记录时也可使用。
description_en: "Monitor iMessage/SMS conversations and automatically reply based on configurable rules, AI prompts, and rate limiting conditions. Use when you need to use AI to automatically reply to a specific contact with a response generated based on the conversation context. Also used when the user asks to manage auto-reply settings, contacts, prompts, or view status/history."
description_ar: "مراقبة محادثات iMessage/SMS والرد تلقائيًا بناءً على القواعد القابلة للتكوين، ومطالبات الذكاء الاصطناعي، وشروط تحديد المعدل. يُستخدم عندما تحتاج إلى استخدام الذكاء الاصطناعي للرد تلقائيًا على جهة اتصال محددة من خلال استجابة يتم إنشاؤها بناءً على سياق المحادثة. يُستخدم أيضًا عندما يطلب المستخدم إدارة إعدادات الردود التلقائية أو جهات الاتصال أو المطالبات أو عرض الحالة/السجل."
description_ms: "Pantau Sembang iMessage/SMS dan balas secara automatik mengikut peraturan boleh dikonfigurasi, gesaan AI dan had kadar. Gunakan apabila anda perlu membalas secara automatik kepada kenalan tertentu menggunakan respons yang dijana AI berdasarkan konteks Sembang. Juga digunakan apabila pengguna meminta untuk mengurus balasan automatik Tetapan, kenalan, gesaan atau melihat status/sejarah."
description_vi: "Theo dõi iMessage/SMS Trò chuyện và tự động trả lời theo quy tắc có thể cấu hình, gợi ý AI và điều kiện giới hạn tốc độ. Dùng khi bạn cần tự động trả lời một liên hệ cụ thể bằng phản hồi do AI tạo dựa trên ngữ cảnh Trò chuyện. Cũng dùng khi người dùng yêu cầu quản lý tự động trả lời Cài đặt, liên hệ, gợi ý hoặc xem trạng thái/lịch sử."

---

# iMessage Auto-Responder

Automatically respond to iMessages/SMS from specific contacts using AI-generated replies that match your voice and conversation context.

## ⚠️ Requirements Checklist

Before using this skill, ensure you have:

- [ ] **macOS** with Messages.app signed in to iMessage
- [ ] **imsg CLI** installed: `brew install steipete/tap/imsg`
- [ ] **OpenAI API key** configured in Clawdbot config
- [ ] **Full Disk Access** granted to Terminal/iTerm
- [ ] **Messages automation permission** (macOS will prompt on first use)

## Features

- 🤖 **AI-powered responses** using OpenAI GPT-4
- 📱 **Contact-based prompts** - different AI personality per contact
- ⏱️ **Rate limiting** - configurable delays between auto-responses
- 💬 **Context-aware** - AI sees recent conversation history
- 📊 **Telegram management** - slash commands + natural language
- 🔄 **Background monitoring** - continuous polling for new messages
- 🔧 **Auto-cleanup** - clears stale locks on restart (prevents stuck contacts)
- 🧪 **Test mode** - generate real AI responses without sending
- ⏰ **Time windows** - only respond during specific hours (e.g., 9 AM - 10 PM)
- 🔑 **Keyword triggers** - only respond if message contains specific keywords (e.g., "urgent", "help")
- 📊 **Statistics tracking** - track total responses, daily counts, and averages per contact
- 🚦 **Daily cap** - limit max replies per day per contact (safety feature)

## Quick Start

### 1. Add contacts to watch list

```bash
cd ~/clawd/imsg-autoresponder/scripts
node manage.js add "+15551234567" "Reply with a middle finger emoji" "Best Friend"
node manage.js add "+15559876543" "You are my helpful assistant. Reply warmly and briefly, as if I'm responding myself. Keep it under 160 characters." "Mom"
```

### 2. Start the watcher

```bash
node watcher.js
```

The watcher runs in the foreground and logs to `~/clawd/logs/imsg-autoresponder.log`.

### 3. Run in background (recommended)

```bash
# Start in background
nohup node ~/clawd/imsg-autoresponder/scripts/watcher.js > /dev/null 2>&1 &

# Or use screen/tmux
screen -S imsg-watcher
node ~/clawd/imsg-autoresponder/scripts/watcher.js
# Ctrl+A, D to detach
```

## Configuration

Config file: `~/clawd/imsg-autoresponder.json`

```json
{
  "enabled": true,
  "defaultMinMinutesBetweenReplies": 15,
  "watchList": [
    {
      "identifier": "+15551234567",
      "name": "Best Friend",
      "prompt": "Reply with a middle finger emoji",
      "minMinutesBetweenReplies": 10,
      "enabled": true
    }
  ]
}
```

## Management via Telegram (Recommended)

The auto-responder can be managed directly through Telegram using **slash commands** or **natural language**.

### Slash Commands

Both space and underscore formats are supported:

```
/autorespond list              OR  /autorespond_list
/autorespond status            OR  /autorespond_status
/autorespond add               OR  /autorespond_add <number> <name> <prompt>
/autorespond remove            OR  /autorespond_remove <number>
/autorespond edit              OR  /autorespond_edit <number> <prompt>
/autorespond delay             OR  /autorespond_delay <number> <minutes>
/autorespond history           OR  /autorespond_history <number>
/autorespond test              OR  /autorespond_test <number> <message>
/autorespond toggle            OR  /autorespond_toggle
/autorespond restart           OR  /autorespond_restart

Bulk Operations:
/autorespond set-all-delays    OR  /autorespond_set_all_delays <minutes>
/autorespond enable-all        OR  /autorespond_enable_all
/autorespond disable-all       OR  /autorespond_disable_all

Time Windows:
/autorespond set-time-window   OR  /autorespond_set_time_window <number> <start> <end>
/autorespond clear-time-windows OR  /autorespond_clear_time_windows <number>

Keyword Triggers:
/autorespond add-keyword       OR  /autorespond_add_keyword <number> <keyword>
/autorespond remove-keyword    OR  /autorespond_remove_keyword <number> <keyword>
/autorespond clear-keywords    OR  /autorespond_clear_keywords <number>

Statistics & Limits:
/autorespond stats             OR  /autorespond_stats [<number>]
/autorespond set-daily-cap     OR  /autorespond_set_daily_cap <number> <max>
```

**Examples:**
```
/autorespond_list
/autorespond_status
/autorespond_edit +15551234567 Be more sarcastic
/autorespond_delay +15551234567 30
/autorespond_history +15551234567
/autorespond_set_time_window +15551234567 09:00 22:00
/autorespond_clear_time_windows +15551234567
/autorespond_add_keyword +15551234567 urgent
/autorespond_add_keyword +15551234567 help
/autorespond_clear_keywords +15551234567
/autorespond_stats
/autorespond_stats +15551234567
/autorespond_set_daily_cap +15551234567 10
/autorespond_set_all_delays 30
/autorespond_disable_all
/autorespond_restart
```

### Natural Language

You can also just ask naturally:

- "Show me the auto-responder status"
- "Add +15551234567 to the watch list with prompt: be sarcastic"
- "Change Scott's prompt to be nicer"
- "Disable auto-replies for Mom"
- "What has the auto-responder sent to Foxy recently?"
- "Restart the auto-responder"

The agent will understand and execute the command using the `telegram-handler.js` script.

## Command-Line Management (Advanced)

```bash
cd ~/clawd/imsg-autoresponder/scripts

# List all contacts
node manage.js list

# Add contact
node manage.js add "+15551234567" "Your custom prompt here" "Optional Name"

# Remove contact
node manage.js remove "+15551234567"

# Enable/disable contact
node manage.js enable "+15551234567"
node manage.js disable "+15551234567"

# Set custom delay for contact (in minutes)
node manage.js set-delay "+15551234567" 30

# Toggle entire system on/off
node manage.js toggle
```

## How It Works

1. **Watcher** monitors all incoming messages via `imsg watch`
2. **Checks watch list** to see if sender is configured for auto-response
3. **Rate limiting** ensures we don't spam (configurable minutes between replies)
4. **Fetches message history** for the conversation (last 20 messages)
5. **Generates AI response** using Clawdbot + the contact's configured prompt
6. **Sends reply** via `imsg send`
7. **Logs everything** to `~/clawd/logs/imsg-autoresponder.log`

## State Tracking

Response times are tracked in `~/clawd/data/imsg-autoresponder-state.json`:

```json
{
  "lastResponses": {
    "+15551234567": 1706453280000
  }
}
```

This ensures rate limiting works correctly across restarts.

## Prompts

Prompts define how the AI should respond to each contact. Be specific!

**Examples:**

```
"Reply with a middle finger emoji"

"You are my helpful assistant. Reply warmly and briefly, as if I'm responding myself. Keep it under 160 characters."

"You are my sarcastic friend. Reply with witty, slightly snarky responses. Keep it short."

"Politely decline any requests and say I'm busy. Be brief but friendly."
```

The AI will see:
- The contact's custom prompt
- Recent message history (last 5 messages)
- The latest incoming message

## Requirements

- macOS with Messages.app signed in
- `imsg` CLI installed (`brew install steipete/tap/imsg`)
- Full Disk Access for Terminal
- Clawdbot installed and configured
- Anthropic API key (configured in `~/.clawdbot/clawdbot.json` or `ANTHROPIC_API_KEY` env var)
- `curl` (pre-installed on macOS)

## Safety

- **Rate limiting** prevents spam (default: 15 minutes between replies per contact)
- **Manual override** via `enabled: false` in config or `node manage.js disable <number>`
- **System toggle** to disable all auto-responses: `node manage.js toggle`
- **Logs** track all activity for review

## Troubleshooting

**Watcher not responding:**
- Check `~/clawd/logs/imsg-autoresponder.log` for errors
- Verify `imsg watch` works manually: `imsg watch --json`
- Ensure contact is in watch list: `node manage.js list`

**Rate limited too aggressively:**
- Adjust delay: `node manage.js set-delay "+15551234567" 5`
- Or edit `defaultMinMinutesBetweenReplies` in config

**AI responses are off:**
- Refine the prompt for that contact
- Check message history is being captured correctly (see logs)

## Agent Command Handling

When the user uses slash commands or natural language about the auto-responder, use the `telegram-handler.js` script.

### Command Mapping (Both Formats Supported)

| User Input | Normalize To | Handler Call |
|------------|--------------|--------------|
| `/autorespond list` or `/autorespond_list` | list | `node telegram-handler.js list` |
| `/autorespond status` or `/autorespond_status` | status | `node telegram-handler.js status` |
| `/autorespond add` or `/autorespond_add <args>` | add | `node telegram-handler.js add <number> <name> <prompt>` |
| `/autorespond remove` or `/autorespond_remove <num>` | remove | `node telegram-handler.js remove <number>` |
| `/autorespond edit` or `/autorespond_edit <args>` | edit | `node telegram-handler.js edit <number> <prompt>` |
| `/autorespond delay` or `/autorespond_delay <args>` | delay | `node telegram-handler.js delay <number> <minutes>` |
| `/autorespond history` or `/autorespond_history <num>` | history | `node telegram-handler.js history <number> [limit]` |
| `/autorespond test` or `/autorespond_test <num> <msg>` | test | `node telegram-handler.js test <number> <message>` |
| `/autorespond toggle` or `/autorespond_toggle` | toggle | `node telegram-handler.js toggle` |
| `/autorespond restart` or `/autorespond_restart` | restart | `node telegram-handler.js restart` |
| `/autorespond set-all-delays` or `/autorespond_set_all_delays <min>` | set-all-delays | `node telegram-handler.js set-all-delays <minutes>` |
| `/autorespond enable-all` or `/autorespond_enable_all` | enable-all | `node telegram-handler.js enable-all` |
| `/autorespond disable-all` or `/autorespond_disable_all` | disable-all | `node telegram-handler.js disable-all` |
| `/autorespond set-time-window` or `/autorespond_set_time_window <num> <s> <e>` | set-time-window | `node telegram-handler.js set-time-window <number> <start> <end>` |
| `/autorespond clear-time-windows` or `/autorespond_clear_time_windows <num>` | clear-time-windows | `node telegram-handler.js clear-time-windows <number>` |
| `/autorespond add-keyword` or `/autorespond_add_keyword <num> <word>` | add-keyword | `node telegram-handler.js add-keyword <number> <keyword>` |
| `/autorespond remove-keyword` or `/autorespond_remove_keyword <num> <word>` | remove-keyword | `node telegram-handler.js remove-keyword <number> <keyword>` |
| `/autorespond clear-keywords` or `/autorespond_clear_keywords <num>` | clear-keywords | `node telegram-handler.js clear-keywords <number>` |
| `/autorespond stats` or `/autorespond_stats [<num>]` | stats | `node telegram-handler.js stats [<number>]` |
| `/autorespond set-daily-cap` or `/autorespond_set_daily_cap <num> <max>` | set-daily-cap | `node telegram-handler.js set-daily-cap <number> <max>` |

**Processing steps:**
1. Detect `/autorespond` or `/autorespond_` prefix
2. Extract subcommand (normalize underscores to spaces)
3. Parse remaining arguments
4. Call telegram-handler.js with appropriate parameters

### Natural Language Pattern Matching

- "show/list/view auto-responder" → `node telegram-handler.js list`
- "add [contact] to auto-responder" → `node telegram-handler.js add <number> <name> <prompt>`
- "change/edit/update [contact]'s prompt" → `node telegram-handler.js edit <number> <prompt>`
- "set delay for [contact]" → `node telegram-handler.js delay <number> <minutes>`
- "disable/remove [contact] from auto-responder" → `node telegram-handler.js remove <number>`
- "auto-responder status" → `node telegram-handler.js status`
- "what has auto-responder sent to [contact]" → `node telegram-handler.js history <number>`
- "restart auto-responder" → `node telegram-handler.js restart`
- "enable/disable auto-responder" → `node telegram-handler.js toggle`

**Contact resolution:**
- When user refers to contact names, look up their phone number from the config
- Always use the full E.164 format (e.g., `+15551234567`)

**After config changes:**
Always remind the user to restart the watcher if the command output mentions it.

## Troubleshooting

### Watcher Not Responding

**Check status:**
```
/autorespond_status
```

**View logs:**
```bash
tail -f ~/clawd/logs/imsg-autoresponder.log
```

**Restart:**
```
/autorespond_restart
```

### Common Issues

**"OPENAI_API_KEY not found"**
- Add API key to `~/.clawdbot/clawdbot.json`:
  ```json
  {
    "skills": {
      "openai-whisper-api": {
        "apiKey": "sk-proj-YOUR_KEY_HERE"
      }
    }
  }
  ```
- Restart watcher after adding key

**Permission errors**
- Grant Full Disk Access to Terminal in System Settings
- Restart Terminal after granting access
- Verify `imsg chats --json` works manually

**Messages not detected**
- Check Messages.app is signed in
- Verify contact is in watch list: `/autorespond_list`
- Ensure watcher is running: `/autorespond_status`

**Duplicate responses**
- Fixed in current version via processing locks
- Restart watcher to apply fix: `/autorespond_restart`

### Testing

Generate actual AI responses without sending (preview mode):
```
/autorespond_test +15551234567 Hey what's up?
```

This will:
- Use the contact's actual prompt
- Generate a real AI response via OpenAI
- Show exactly what would be sent
- **NOT actually send** the message

Perfect for testing new prompts before going live!

## Privacy & Safety

⚠️ **Important:** This tool sends messages on your behalf automatically.

- Only add contacts who know they're texting an AI or won't mind
- Review responses regularly via `/autorespond_history`
- Use rate limiting to avoid spam
- Be transparent when appropriate
- Disable instantly if needed: `/autorespond_toggle`

## Future Enhancements

- Smart rate limiting based on conversation patterns
- Group chat support
- Web dashboard
- Voice message transcription

---

## 中文说明

# iMessage Auto-Responder

使用与你的语气和对话上下文相匹配的 AI 生成回复，自动响应来自特定联系人的 iMessage/SMS 消息。

## ⚠️ 要求清单

在使用本技能之前，请确保你具备：

- [ ] **macOS** 且 Messages.app 已登录 iMessage
- [ ] 已安装 **imsg CLI**：`brew install steipete/tap/imsg`
- [ ] 在 Clawdbot 配置中配置了 **OpenAI API 密钥**
- [ ] 已向 Terminal/iTerm 授予**完全磁盘访问权限**
- [ ] **Messages 自动化权限**（macOS 会在首次使用时提示）

## 功能特性

- 🤖 **AI 驱动的响应**，使用 OpenAI GPT-4
- 📱 **基于联系人的提示** —— 每个联系人有不同的 AI 个性
- ⏱️ **速率限制** —— 可配置的自动响应间隔
- 💬 **上下文感知** —— AI 看到最近的对话历史
- 📊 **Telegram 管理** —— 斜杠命令 + 自然语言
- 🔄 **后台监控** —— 持续轮询新消息
- 🔧 **自动清理** —— 重启时清除陈旧的锁（防止联系人卡住）
- 🧪 **测试模式** —— 生成真实的 AI 响应但不发送
- ⏰ **时间窗口** —— 仅在特定时段响应（例如上午 9 点 - 晚上 10 点）
- 🔑 **关键词触发** —— 仅当消息包含特定关键词时响应（例如 "urgent"、"help"）
- 📊 **统计跟踪** —— 跟踪每个联系人的总响应数、每日计数和平均值
- 🚦 **每日上限** —— 限制每个联系人每天的最大回复数（安全功能）

## 快速开始

### 1. 将联系人添加到监视列表

```bash
cd ~/clawd/imsg-autoresponder/scripts
node manage.js add "+15551234567" "Reply with a middle finger emoji" "Best Friend"
node manage.js add "+15559876543" "You are my helpful assistant. Reply warmly and briefly, as if I'm responding myself. Keep it under 160 characters." "Mom"
```

### 2. 启动监视器

```bash
node watcher.js
```

监视器在前台运行，并将日志记录到 `~/clawd/logs/imsg-autoresponder.log`。

### 3. 在后台运行（推荐）

```bash
# Start in background
nohup node ~/clawd/imsg-autoresponder/scripts/watcher.js > /dev/null 2>&1 &

# Or use screen/tmux
screen -S imsg-watcher
node ~/clawd/imsg-autoresponder/scripts/watcher.js
# Ctrl+A, D to detach
```

## 配置

配置文件：`~/clawd/imsg-autoresponder.json`

```json
{
  "enabled": true,
  "defaultMinMinutesBetweenReplies": 15,
  "watchList": [
    {
      "identifier": "+15551234567",
      "name": "Best Friend",
      "prompt": "Reply with a middle finger emoji",
      "minMinutesBetweenReplies": 10,
      "enabled": true
    }
  ]
}
```

## 通过 Telegram 管理（推荐）

自动响应器可以直接通过 Telegram 使用**斜杠命令**或**自然语言**进行管理。

### 斜杠命令

同时支持空格和下划线两种格式：

```
/autorespond list              OR  /autorespond_list
/autorespond status            OR  /autorespond_status
/autorespond add               OR  /autorespond_add <number> <name> <prompt>
/autorespond remove            OR  /autorespond_remove <number>
/autorespond edit              OR  /autorespond_edit <number> <prompt>
/autorespond delay             OR  /autorespond_delay <number> <minutes>
/autorespond history           OR  /autorespond_history <number>
/autorespond test              OR  /autorespond_test <number> <message>
/autorespond toggle            OR  /autorespond_toggle
/autorespond restart           OR  /autorespond_restart

Bulk Operations:
/autorespond set-all-delays    OR  /autorespond_set_all_delays <minutes>
/autorespond enable-all        OR  /autorespond_enable_all
/autorespond disable-all       OR  /autorespond_disable_all

Time Windows:
/autorespond set-time-window   OR  /autorespond_set_time_window <number> <start> <end>
/autorespond clear-time-windows OR  /autorespond_clear_time_windows <number>

Keyword Triggers:
/autorespond add-keyword       OR  /autorespond_add_keyword <number> <keyword>
/autorespond remove-keyword    OR  /autorespond_remove_keyword <number> <keyword>
/autorespond clear-keywords    OR  /autorespond_clear_keywords <number>

Statistics & Limits:
/autorespond stats             OR  /autorespond_stats [<number>]
/autorespond set-daily-cap     OR  /autorespond_set_daily_cap <number> <max>
```

**示例：**
```
/autorespond_list
/autorespond_status
/autorespond_edit +15551234567 Be more sarcastic
/autorespond_delay +15551234567 30
/autorespond_history +15551234567
/autorespond_set_time_window +15551234567 09:00 22:00
/autorespond_clear_time_windows +15551234567
/autorespond_add_keyword +15551234567 urgent
/autorespond_add_keyword +15551234567 help
/autorespond_clear_keywords +15551234567
/autorespond_stats
/autorespond_stats +15551234567
/autorespond_set_daily_cap +15551234567 10
/autorespond_set_all_delays 30
/autorespond_disable_all
/autorespond_restart
```

### 自然语言

你也可以直接自然地询问：

- "Show me the auto-responder status"
- "Add +15551234567 to the watch list with prompt: be sarcastic"
- "Change Scott's prompt to be nicer"
- "Disable auto-replies for Mom"
- "What has the auto-responder sent to Foxy recently?"
- "Restart the auto-responder"

代理会理解并使用 `telegram-handler.js` 脚本执行命令。

## 命令行管理（高级）

```bash
cd ~/clawd/imsg-autoresponder/scripts

# List all contacts
node manage.js list

# Add contact
node manage.js add "+15551234567" "Your custom prompt here" "Optional Name"

# Remove contact
node manage.js remove "+15551234567"

# Enable/disable contact
node manage.js enable "+15551234567"
node manage.js disable "+15551234567"

# Set custom delay for contact (in minutes)
node manage.js set-delay "+15551234567" 30

# Toggle entire system on/off
node manage.js toggle
```

## 工作原理

1. **监视器**通过 `imsg watch` 监控所有传入消息
2. **检查监视列表**以查看发送者是否配置了自动响应
3. **速率限制**确保我们不会刷屏（可配置的回复间隔分钟数）
4. **获取消息历史**（对话的最近 20 条消息）
5. **生成 AI 响应**，使用 Clawdbot + 联系人配置的提示
6. **通过 `imsg send` 发送回复**
7. **将一切记录**到 `~/clawd/logs/imsg-autoresponder.log`

## 状态跟踪

响应时间记录在 `~/clawd/data/imsg-autoresponder-state.json` 中：

```json
{
  "lastResponses": {
    "+15551234567": 1706453280000
  }
}
```

这确保速率限制在重启后仍能正确工作。

## 提示

提示定义 AI 应如何响应每个联系人。要具体！

**示例：**

```
"Reply with a middle finger emoji"

"You are my helpful assistant. Reply warmly and briefly, as if I'm responding myself. Keep it under 160 characters."

"You are my sarcastic friend. Reply with witty, slightly snarky responses. Keep it short."

"Politely decline any requests and say I'm busy. Be brief but friendly."
```

AI 将看到：
- 联系人的自定义提示
- 最近的消息历史（最近 5 条消息）
- 最新的传入消息

## 要求

- macOS 且 Messages.app 已登录
- 已安装 `imsg` CLI（`brew install steipete/tap/imsg`）
- Terminal 拥有完全磁盘访问权限
- 已安装并配置 Clawdbot
- Anthropic API 密钥（在 `~/.clawdbot/clawdbot.json` 或 `ANTHROPIC_API_KEY` 环境变量中配置）
- `curl`（macOS 上预装）

## 安全性

- **速率限制**防止刷屏（默认：每个联系人 15 分钟回复间隔）
- 通过配置中的 `enabled: false` 或 `node manage.js disable <number>` 进行**手动覆盖**
- **系统总开关**以禁用所有自动响应：`node manage.js toggle`
- **日志**记录所有活动以供审查

## 故障排查

**监视器无响应：**
- 检查 `~/clawd/logs/imsg-autoresponder.log` 中的错误
- 手动验证 `imsg watch` 是否工作：`imsg watch --json`
- 确保联系人在监视列表中：`node manage.js list`

**速率限制过于激进：**
- 调整延迟：`node manage.js set-delay "+15551234567" 5`
- 或在配置中编辑 `defaultMinMinutesBetweenReplies`

**AI 响应不对：**
- 优化该联系人的提示
- 检查消息历史是否被正确捕获（见日志）

## 代理命令处理

当用户使用关于自动响应器的斜杠命令或自然语言时，使用 `telegram-handler.js` 脚本。

### 命令映射（两种格式均支持）

| 用户输入 | 归一化为 | 处理器调用 |
|------------|--------------|--------------|
| `/autorespond list` 或 `/autorespond_list` | list | `node telegram-handler.js list` |
| `/autorespond status` 或 `/autorespond_status` | status | `node telegram-handler.js status` |
| `/autorespond add` 或 `/autorespond_add <args>` | add | `node telegram-handler.js add <number> <name> <prompt>` |
| `/autorespond remove` 或 `/autorespond_remove <num>` | remove | `node telegram-handler.js remove <number>` |
| `/autorespond edit` 或 `/autorespond_edit <args>` | edit | `node telegram-handler.js edit <number> <prompt>` |
| `/autorespond delay` 或 `/autorespond_delay <args>` | delay | `node telegram-handler.js delay <number> <minutes>` |
| `/autorespond history` 或 `/autorespond_history <num>` | history | `node telegram-handler.js history <number> [limit]` |
| `/autorespond test` 或 `/autorespond_test <num> <msg>` | test | `node telegram-handler.js test <number> <message>` |
| `/autorespond toggle` 或 `/autorespond_toggle` | toggle | `node telegram-handler.js toggle` |
| `/autorespond restart` 或 `/autorespond_restart` | restart | `node telegram-handler.js restart` |
| `/autorespond set-all-delays` 或 `/autorespond_set_all_delays <min>` | set-all-delays | `node telegram-handler.js set-all-delays <minutes>` |
| `/autorespond enable-all` 或 `/autorespond_enable_all` | enable-all | `node telegram-handler.js enable-all` |
| `/autorespond disable-all` 或 `/autorespond_disable_all` | disable-all | `node telegram-handler.js disable-all` |
| `/autorespond set-time-window` 或 `/autorespond_set_time_window <num> <s> <e>` | set-time-window | `node telegram-handler.js set-time-window <number> <start> <end>` |
| `/autorespond clear-time-windows` 或 `/autorespond_clear_time_windows <num>` | clear-time-windows | `node telegram-handler.js clear-time-windows <number>` |
| `/autorespond add-keyword` 或 `/autorespond_add_keyword <num> <word>` | add-keyword | `node telegram-handler.js add-keyword <number> <keyword>` |
| `/autorespond remove-keyword` 或 `/autorespond_remove_keyword <num> <word>` | remove-keyword | `node telegram-handler.js remove-keyword <number> <keyword>` |
| `/autorespond clear-keywords` 或 `/autorespond_clear_keywords <num>` | clear-keywords | `node telegram-handler.js clear-keywords <number>` |
| `/autorespond stats` 或 `/autorespond_stats [<num>]` | stats | `node telegram-handler.js stats [<number>]` |
| `/autorespond set-daily-cap` 或 `/autorespond_set_daily_cap <num> <max>` | set-daily-cap | `node telegram-handler.js set-daily-cap <number> <max>` |

**处理步骤：**
1. 检测 `/autorespond` 或 `/autorespond_` 前缀
2. 提取子命令（将下划线归一化为空格）
3. 解析剩余参数
4. 用适当的参数调用 telegram-handler.js

### 自然语言模式匹配

- "show/list/view auto-responder" → `node telegram-handler.js list`
- "add [contact] to auto-responder" → `node telegram-handler.js add <number> <name> <prompt>`
- "change/edit/update [contact]'s prompt" → `node telegram-handler.js edit <number> <prompt>`
- "set delay for [contact]" → `node telegram-handler.js delay <number> <minutes>`
- "disable/remove [contact] from auto-responder" → `node telegram-handler.js remove <number>`
- "auto-responder status" → `node telegram-handler.js status`
- "what has auto-responder sent to [contact]" → `node telegram-handler.js history <number>`
- "restart auto-responder" → `node telegram-handler.js restart`
- "enable/disable auto-responder" → `node telegram-handler.js toggle`

**联系人解析：**
- 当用户引用联系人名称时，从配置中查找其电话号码
- 始终使用完整的 E.164 格式（例如 `+15551234567`）

**配置更改后：**
如果命令输出提及需要重启监视器，始终提醒用户重启。

## 故障排查

### 监视器无响应

**检查状态：**
```
/autorespond_status
```

**查看日志：**
```bash
tail -f ~/clawd/logs/imsg-autoresponder.log
```

**重启：**
```
/autorespond_restart
```

### 常见问题

**"OPENAI_API_KEY not found"**
- 向 `~/.clawdbot/clawdbot.json` 添加 API 密钥：
  ```json
  {
    "skills": {
      "openai-whisper-api": {
        "apiKey": "sk-proj-YOUR_KEY_HERE"
      }
    }
  }
  ```
- 添加密钥后重启监视器

**权限错误**
- 在系统设置中向 Terminal 授予完全磁盘访问权限
- 授予访问权限后重启 Terminal
- 手动验证 `imsg chats --json` 是否工作

**未检测到消息**
- 检查 Messages.app 是否已登录
- 验证联系人在监视列表中：`/autorespond_list`
- 确保监视器正在运行：`/autorespond_status`

**重复响应**
- 当前版本已通过处理锁修复
- 重启监视器以应用修复：`/autorespond_restart`

### 测试

生成真实的 AI 响应但不发送（预览模式）：
```
/autorespond_test +15551234567 Hey what's up?
```

这将：
- 使用联系人的实际提示
- 通过 OpenAI 生成真实的 AI 响应
- 准确显示将会发送的内容
- **不实际发送**消息

非常适合在上线前测试新提示！

## 隐私与安全

⚠️ **重要：** 此工具会自动代表你发送消息。

- 仅添加知道自己在与 AI 短信对话或不会介意的联系人
- 通过 `/autorespond_history` 定期审查响应
- 使用速率限制以避免刷屏
- 在适当时保持透明
- 如有需要可即时禁用：`/autorespond_toggle`

## 未来增强

- 基于对话模式的智能速率限制
- 群聊支持
- Web 仪表盘
- 语音消息转录
