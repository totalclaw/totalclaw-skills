---
name: mediator
description: 拦截并过滤困难联系人的通信。剥离情感，提取事实，起草中立的回应。在为特定联系人设置通信过滤、配置中介或处理拦截的消息时使用。在“调解人”、“拦截消息”、“过滤通信”、“困难联系”或请求处理来自用户不想直接处理的人的消息时触发。
description_en: >-
  Intercept and filter communications from difficult contacts. Strip away the emotion, extract the facts, and draft a neutral response. Used when filtering traffic for a specific contact Settings, configuring mediation, or handling intercepted messages. Triggered when a "moderator", "blocked message", "filtered communication", "difficult contact" or request processing of a message from a person the user does not want to deal with directly.
description_ar: >-
  اعتراض وتصفية الاتصالات من جهات الاتصال الصعبة. تخلص من المشاعر، واستخرج الحقائق، وقم بصياغة رد محايد. يُستخدم عند تصفية حركة المرور لجهة اتصال معينة الإعدادات، أو تكوين الوساطة، أو التعامل مع الرسائل التي تم اعتراضها. يتم تشغيله عندما يطلب "وسيط" أو "رسالة محظورة" أو "اتصال مفلتر" أو "جهة اتصال صعبة" أو طلب معالجة رسالة من شخص لا يرغب المستخدم في التعامل معه بشكل مباشر.
description_ms: >-
  Pintas dan tapis komunikasi dengan kenalan sukar. Buang emosi, ekstrak fakta, rangka respons neutral. Digunakan semasa menapis komunikasi, mengkonfigurasi perantara atau mengendalikan mesej yang dipintas untuk kenalan tertentu Tetapan. Dicetuskan pada "perantara", "mesej dipintas", "tapis komunikasi", "kenalan sukar" atau apabila diminta mengendalikan mesej daripada orang yang pengguna tidak mahu hadapi secara langsung.
description_vi: >-
  Chặn và lọc liên lạc với người liên hệ khó xử. Loại bỏ cảm xúc, trích xuất sự thật, soạn phản hồi trung lập. Dùng khi lọc liên lạc, cấu hình trung gian hoặc xử lý tin nhắn bị chặn cho một người liên hệ cụ thể Cài đặt. Kích hoạt khi gặp "người hòa giải", "tin nhắn bị chặn", "lọc liên lạc", "người liên hệ khó xử" hoặc yêu cầu xử lý tin nhắn từ người mà người dùng không muốn trực tiếp xử lý.

---

# Mediator Skill

Emotional firewall for difficult relationships. Intercepts messages from configured contacts, strips out emotional content, presents just the facts, and helps draft measured responses.

## Quick Start

```bash
# Initialize config (creates mediator.yaml if missing)
~/clawd/skills/mediator/scripts/mediator.sh init

# Add a contact to mediate
~/clawd/skills/mediator/scripts/mediator.sh add "Ex Partner" \
  --email "ex@email.com" \
  --phone "+15551234567" \
  --channels email,imessage

# Process incoming (usually called by cron/heartbeat)
~/clawd/skills/mediator/scripts/mediator.sh check

# List configured contacts
~/clawd/skills/mediator/scripts/mediator.sh list

# Remove a contact
~/clawd/skills/mediator/scripts/mediator.sh remove "Ex Partner"
```

## Configuration

Config lives at `~/.clawdbot/mediator.yaml`:

```yaml
mediator:
  # Global settings
  archive_originals: true      # Archive raw messages after processing
  notify_channel: telegram     # Where to send summaries (telegram|slack|imessage)
  
  contacts:
    - name: "Ex Partner"
      email: "ex@email.com"
      phone: "+15551234567"
      channels: [email, imessage]
      mode: intercept          # intercept | assist
      summarize: facts-only    # facts-only | neutral | full
      respond: draft           # draft | auto (dangerous)
      
    - name: "Difficult Client"  
      email: "client@company.com"
      channels: [email]
      mode: assist             # Don't hide originals, just help respond
      summarize: neutral
      respond: draft
```

### Modes

- **intercept**: Archive/hide original, only show summary. User never sees raw emotional content.
- **assist**: Show original but also provide summary and response suggestions.

### Summarize Options

- **facts-only**: Extract only actionable items, requests, deadlines. No emotion.
- **neutral**: Rewrite the message in neutral tone, preserving all content.
- **full**: Show everything but flag emotional/manipulative language.

### Respond Options

- **draft**: Generate suggested response, wait for approval before sending.
- **auto**: Automatically respond (use with extreme caution).

## How It Works

### Email Flow

1. Gmail Pub/Sub notification arrives (real-time)
2. Check if sender matches any configured contact
3. If match:
   - Fetch full email content
   - Process through LLM to extract facts/strip emotion
   - Archive original (apply "Mediator/Raw" label, mark read)
   - Send summary to configured notify channel
   - If response needed, draft one

### iMessage Flow

1. `imsg watch` monitors for new messages
2. Check if sender matches configured contact
3. If match:
   - Process message content
   - Send summary to notify channel
   - Draft response if requested

## Scripts

- `mediator.sh` - Main CLI wrapper
- `process-email.py` - Email processing logic
- `process-imessage.py` - iMessage processing logic
- `summarize.py` - LLM-based content analysis and summarization

## Integration

### Heartbeat Check

Add to `HEARTBEAT.md`:
```
## Mediator Check
~/clawd/skills/mediator/scripts/mediator.sh check
```

### Cron (for more frequent checking)

```bash
# Check every 5 minutes during business hours
*/5 9-18 * * 1-5 ~/clawd/skills/mediator/scripts/mediator.sh check
```

## Safety Notes

- **Never auto-respond** to legal, financial, or child-related messages
- Original messages are archived, not deleted (recoverable)
- All actions logged to `~/.clawdbot/logs/mediator.log`
- Review and adjust prompts if summaries miss important context

## Example Output

**Original email:**
> I can't BELIEVE you would do this to me AGAIN. After everything I've done for you!!! You NEVER think about anyone but yourself. I need you to pick up the kids at 3pm on Saturday and if you can't even do THAT then I don't know what to say anymore.

**Mediator summary:**
> **From:** Ex Partner
> **Channel:** Email  
> **Action Required:** Yes
> 
> **Request:** Pick up kids at 3pm Saturday
> 
> **Suggested response:**
> "Confirmed. I'll pick up the kids at 3pm on Saturday."

---

See `references/prompts.md` for the LLM prompts used in processing.

---

## 中文说明

# Mediator Skill

用于困难关系的情感防火墙。拦截来自配置联系人的消息，剥离情感内容，仅呈现事实，并帮助起草克制的回应。

## Quick Start

```bash
# Initialize config (creates mediator.yaml if missing)
~/clawd/skills/mediator/scripts/mediator.sh init

# Add a contact to mediate
~/clawd/skills/mediator/scripts/mediator.sh add "Ex Partner" \
  --email "ex@email.com" \
  --phone "+15551234567" \
  --channels email,imessage

# Process incoming (usually called by cron/heartbeat)
~/clawd/skills/mediator/scripts/mediator.sh check

# List configured contacts
~/clawd/skills/mediator/scripts/mediator.sh list

# Remove a contact
~/clawd/skills/mediator/scripts/mediator.sh remove "Ex Partner"
```

## Configuration

配置文件位于 `~/.clawdbot/mediator.yaml`：

```yaml
mediator:
  # Global settings
  archive_originals: true      # Archive raw messages after processing
  notify_channel: telegram     # Where to send summaries (telegram|slack|imessage)
  
  contacts:
    - name: "Ex Partner"
      email: "ex@email.com"
      phone: "+15551234567"
      channels: [email, imessage]
      mode: intercept          # intercept | assist
      summarize: facts-only    # facts-only | neutral | full
      respond: draft           # draft | auto (dangerous)
      
    - name: "Difficult Client"  
      email: "client@company.com"
      channels: [email]
      mode: assist             # Don't hide originals, just help respond
      summarize: neutral
      respond: draft
```

### Modes

- **intercept**：归档/隐藏原始消息，仅显示摘要。用户永远看不到原始的情感内容。
- **assist**：显示原始消息，同时也提供摘要和回应建议。

### Summarize Options

- **facts-only**：仅提取可执行事项、请求、截止日期。不含情感。
- **neutral**：以中立语气重写消息，保留全部内容。
- **full**：显示全部内容，但标记出情感化/操纵性的措辞。

### Respond Options

- **draft**：生成建议回应，发送前等待批准。
- **auto**：自动回应（请极其谨慎使用）。

## How It Works

### Email Flow

1. Gmail Pub/Sub 通知到达（实时）
2. 检查发件人是否匹配任何已配置的联系人
3. 如果匹配：
   - 获取完整邮件内容
   - 通过 LLM 处理以提取事实/剥离情感
   - 归档原始邮件（应用 "Mediator/Raw" 标签，标记为已读）
   - 将摘要发送到配置的通知通道
   - 如需回应，则起草一份

### iMessage Flow

1. `imsg watch` 监控新消息
2. 检查发件人是否匹配已配置的联系人
3. 如果匹配：
   - 处理消息内容
   - 将摘要发送到通知通道
   - 如有请求则起草回应

## Scripts

- `mediator.sh` - 主 CLI 包装器
- `process-email.py` - 邮件处理逻辑
- `process-imessage.py` - iMessage 处理逻辑
- `summarize.py` - 基于 LLM 的内容分析与摘要

## Integration

### Heartbeat Check

添加到 `HEARTBEAT.md`：
```
## Mediator Check
~/clawd/skills/mediator/scripts/mediator.sh check
```

### Cron (for more frequent checking)

```bash
# Check every 5 minutes during business hours
*/5 9-18 * * 1-5 ~/clawd/skills/mediator/scripts/mediator.sh check
```

## Safety Notes

- **切勿自动回应**法律、财务或涉及子女的消息
- 原始消息会被归档，而非删除（可恢复）
- 所有操作都记录到 `~/.clawdbot/logs/mediator.log`
- 如果摘要遗漏了重要上下文，请审查并调整提示词

## Example Output

**Original email:**
> I can't BELIEVE you would do this to me AGAIN. After everything I've done for you!!! You NEVER think about anyone but yourself. I need you to pick up the kids at 3pm on Saturday and if you can't even do THAT then I don't know what to say anymore.

**Mediator summary:**
> **From:** Ex Partner
> **Channel:** Email  
> **Action Required:** Yes
> 
> **Request:** Pick up kids at 3pm Saturday
> 
> **Suggested response:**
> "Confirmed. I'll pick up the kids at 3pm on Saturday."

---

处理中使用的 LLM 提示词参见 `references/prompts.md`。
