---
license: Apache-2.0
name: email-resend
version: "1.0.14"
metadata:
  clawdbot:
    requires:
      env:
        - RESEND_API_KEY
      bins:
        - python3
        - openclaw
      python:
        - requests
        - pyyaml
triggers:
  - "send email"
  - "check emails"
  - "email me"
  - "email notification"
  - "download attachment"
description: |
  使用重新发送 API 发送和接收电子邮件。用于：（1）直接发送电子邮件
  通过 Resend API，(2) 通过 cron 接收电子邮件通知，(3) 起草回复
  正确的线程处理，(4) 从入站电子邮件中下载附件。
  **所需的环境变量：** RESEND_API_KEY（API 密钥）。
  **可选环境变量：** DEFAULT_FROM_EMAIL、DEFAULT_FROM_NAME（如果未设置，则回退到首选项文件）。
  **许可证：Apache-2.0** — 有关详细信息，请参阅许可证文件。
description_en: "Send and receive emails using Resend API. Use for: (1) sending emails directly via Resend API, (2) receiving email notifications via cron, (3) drafting replies with correct threading, (4) downloading attachments from inbound emails. **Required environment variables:** RESEND_API_KEY (API key). **Optional environment variables:** DEFAULT_FROM_EMAIL, DEFAULT_FROM_NAME (falls back to the preferences file if unset). **License: Apache-2.0** — see the license file for details."
description_ar: "أرسل واستقبل البريد الإلكتروني باستخدام Resend API. استخدمها من أجل: (1) إرسال البريد الإلكتروني مباشرة عبر Resend API، (2) استقبال إشعارات البريد الإلكتروني عبر cron، (3) صياغة ردود مع معالجة صحيحة للسلاسل، (4) تنزيل المرفقات من البريد الإلكتروني الوارد. **متغيرات البيئة المطلوبة:** RESEND_API_KEY (مفتاح API). **متغيرات البيئة الاختيارية:** DEFAULT_FROM_EMAIL، DEFAULT_FROM_NAME (إذا لم يتم تعيينها، فسيتم الرجوع إلى ملف التفضيلات). **الترخيص: Apache-2.0** — راجع ملف الترخيص للحصول على التفاصيل."
description_ms: "Hantar dan terima e-mel menggunakan Resend API. Untuk: (1) menghantar e-mel terus melalui Resend API, (2) menerima pemberitahuan e-mel melalui cron, (3) merangka balasan dengan pengendalian urutan yang betul, (4) memuat turun lampiran daripada e-mel masuk. **Pemboleh ubah persekitaran diperlukan:** RESEND_API_KEY (kunci API). **Pemboleh ubah persekitaran pilihan:** DEFAULT_FROM_EMAIL, DEFAULT_FROM_NAME (jika tiada Tetapan, kembali kepada fail keutamaan). **Lesen: Apache-2.0** — lihat fail lesen untuk maklumat lanjut."
description_vi: "Gửi và nhận email bằng cách gửi lại API. Dùng cho: (1) gửi email trực tiếp qua Resend API, (2) nhận thông báo email qua cron, (3) soạn thảo trả lời với xử lý luồng chính xác, (4) tải xuống tệp đính kèm từ email đến. **Biến môi trường bắt buộc:** RESEND_API_KEY (khóa API). **Biến môi trường tùy chọn:** DEFAULT_FROM_EMAIL, DEFAULT_FROM_NAME (nếu không Cài đặt, sẽ dùng tệp tùy chọn). **Giấy phép: Apache-2.0** — xem tệp giấy phép để biết chi tiết."

---

## License

**Apache License 2.0** — See LICENSE file for full text.

# Email via Resend

Send and receive emails using the Resend API.

## Configuration

**No config file needed.** The skill auto-discovers settings from:

1. **Environment variables** — RESEND_API_KEY (required), DEFAULT_FROM_EMAIL/NAME (optional)
2. **Preferences file** — `memory/email-preferences.md` (from_email, from_name, telegram target)
3. **OpenClaw context** — channel, chat_id, thread_id (for cron delivery)

### Required Environment Variables

```bash
export RESEND_API_KEY="re_123456789"        # Resend API key (required)
# DEFAULT_FROM_EMAIL and DEFAULT_FROM_NAME are optional - loaded from preferences file if not set
```

### Preferences File

The skill reads sender info from `memory/email-preferences.md`:

```yaml
---
from_email: you@company.com
from_name: Your Name
telegram:
  target: "CHAT_ID"
  threadId: "THREAD_ID"
---
```

Scripts check env vars first, then fall back to preferences file.

### First-Time Setup

When the skill is first invoked, the sub-agent should:

1. **Check context** — OpenClaw context already has:
   - `context.user.email` (from USER.md)
   - `context.channel` (from current session)
   - `context.chat_id`
   - `context.thread_id` (for topics)

2. **Check memory** — Use `memory_get` tool:
   - Try: `memory_get path="memory/email-preferences.md"`
   - If not found, ask user to create `memory/email-preferences.md` (NO fallback scanning)

3. **If missing, ask user** — Via chat message (IMPORTANT for cron jobs):
   - "Which email should I send from?" (from_email)
   - "What's your display name for sent emails?" (from_name)
   - "Which channel/topic should I notify you on?" (telegram target + threadId)
   
   Then create `memory/email-preferences.md` with their answers using the format above.

4. **Commit to memory** — Write preferences to persist across sessions:
   ```bash
   write path="memory/email-preferences.md" content="---
   from_email: $EMAIL
   from_name: $NAME
   telegram:
     target: \"$CHAT_ID\"
     threadId: \"$THREAD_ID\"
   ---

   # Email Notification Preferences
   Saved auto-configured
   "
   ```
   This ensures memory_get finds it in future sessions. Use MD format with YAML frontmatter.

**Format (MD with YAML frontmatter):**
```markdown
---
from_email: you@company.com
from_name: Your Name
telegram:
  target: \"123456789\"
  threadId: \"334\"
---

# Email Notification Preferences
- **Updated:** 2026-01-01
- **Purpose:** Default notification channel for email alerts
```
**Important:** Store in `memory/email-preferences.md` (NOT MEMORY.md) - isolated cron jobs can read this file via memory_get but NOT MEMORY.md.

### Context Fields (Available in Sub-Agent)

| Field | Source | Example |
|-------|--------|---------|
| `user.email` | USER.md | `you@company.com` |
| `user.name` | USER.md | `Your Name` |
| `channel` | OpenClaw | from context |
| `chat_id` | OpenClaw | `123456789` |
| `thread_id` | OpenClaw | `334` |

The skill uses these directly from OpenClaw context — no parsing needed.

## Usage

## Inbound (Receive)

### Cron Setup

There are two ways to configure the cron:

#### Option 1: Static (Hardcoded Target)

Use this if you always want the same delivery target:

```bash
openclaw cron add \
  --name "email-resend-inbound" \
  --cron "*/15 * * * *" \
  --message "Follow instructions in skills/email-resend/cron-prompts/email-inbound.md exactly. If new emails found, include them in your reply." \
  --session isolated \
  --announce \
  --channel telegram \
  --to "-1003748898773:topic:334"
```

#### Option 2: Dynamic (From Preferences) — Recommended

This reads your notification preferences from `memory/email-preferences.md` and configures the cron automatically.

Run:

```bash
python3 ~/.openclaw/workspace/skills/email-resend/scripts/configure-cron.py
```

What it does:
1. Reads `memory/email-preferences.md` for your telegram target/threadId
2. Deletes any existing `email-resend-inbound` cron
3. Creates a new cron with your preferred delivery target

**First-time setup:** If preferences don't exist, it will tell you what to configure.

**Parameters:**
- `--schedule "cron */15 * * * *"` — Run every 15 minutes
- `--session isolated` — Required for agentTurn payloads
- `--announce` — Enable delivery of results to chat
- `--channel telegram` — Delivery channel
- `--to` — Telegram target (format: `chat_id:topic:thread_id`)

**Note:** The cron prompt reads notification preferences from `memory/email-preferences.md`. On first run, if preferences are missing, it will ask you for:
- Which channel for notifications (telegram, discord, etc.)
- Chat ID and Thread ID (for topics)

### Manual Check

```bash
python3 ~/.openclaw/workspace/skills/email-resend/scripts/inbound.py
```

### Notification Format

Each new email triggers a notification with:
- From, Subject, Date
- Body preview (~2000 chars)
- Attachment list (if any)
- Importance: 🔥 HIGH / 📅 MEETING / 📬 NORMAL

### Acknowledge Flow (CRITICAL)

**NEVER auto-acknowledge emails.** Only the user can acknowledge by:
- Replying to the notification message, OR
- Typing: `done` / `ack`

Emails must remain in pending state until user explicitly acknowledges.

Use `draft-reply.py` to compose replies with proper quoting.

**Important:** Always use inline replies (`[[reply_to_current]]`) to keep messages linked in the thread. This enables:
- Proper custody chain tracking
- Reply-to-email tracing
- Better conversation flow

**CRITICAL:** When responding via OpenClaw message tool, use `replyTo` parameter (not `[[reply_to_current]]` tag):
```python
message(action="send", channel="<from-context>", replyTo="<msg_id>", ...)
```

## Scripts

| Script | Purpose |
|--------|---------|
| `inbound.py` | Check emails, send notifications |
| `draft-reply.py` | Draft reply workflow with quoting & threading |
| `outbound.py` | Send emails directly |
| `download_attachment.py` | Download attachments from inbound emails |

### Downloading Attachments

To download attachments from an inbound email:

```bash
# List attachments (shows IDs)
python3 scripts/download_attachment.py <email_id> --list

# Download all to directory
python3 scripts/download_attachment.py <email_id> --output-dir ./attachments

# Download specific attachment
python3 scripts/download_attachment.py <email_id> --attachment-id <attachment_id>
```

**Note:** The API path is `/emails/receiving/{email_id}/attachments` (not the standard `/emails/` path).

## State Files

- `memory/email-resend-inbound-notified.json` — pending/acknowledged emails
- `memory/email-message-map.json` — notification message_id → email_id (legacy)
- `memory/email-custody-chain.json` — Full DAG of email → notification → actions
- `memory/email-msg-to-chain.json` — notification message_id → chain lookup
- `memory/email-draft-state.json` — Active draft state (email_id, status, reply_content)

See `docs/custody-chain.md` for DAG design.

## Outbound (Send)

```bash
python3 ~/.openclaw/workspace/skills/email-resend/scripts/outbound.py \
  --to "recipient@example.com" \
  --subject "Hello" \
  --body "Message text"

# With attachments
python3 ~/.openclaw/workspace/skills/email-resend/scripts/outbound.py \
  --to "recipient@example.com" \
  --subject "Here's the file" \
  --body "See attachment" \
  --attachment ./file.pdf \
  --attachment ./image.png
```

## ⚠️ CRITICAL: Email Threading Rule (2026-02-22)

**MANDATORY: Always use `draft-reply.py` for replying to emails.**

This is non-negotiable. Failure to follow this rule will result in broken Gmail threading.

### Why This Matters
- Gmail threads emails based on `In-Reply-To` AND `References` headers
- Using wrong headers = reply appears as NEW thread = context lost
- There's no way to fix this after sending

### ✅ Correct Workflow (ALWAYS USE THIS)

```bash
# Step 1: Start draft (fetches Message-ID automatically)
python3 ~/.openclaw/workspace/skills/email-resend/scripts/draft-reply.py start <email_id>

# Step 2: Set reply content
python3 ~/.openclaw/workspace/skills/email-resend/scripts/draft-reply.py content "Your reply"

# Step 3: Send
python3 ~/.openclaw/workspace/skills/email-resend/scripts/draft-reply.py send
```

### ⚠️ CRITICAL: Approval Execution Rule (2026-02-22)

**When user approves a draft, you MUST execute the send command immediately.**

**The mistake to avoid:**
- ❌ Show draft for approval → User says "send" → Only acknowledge, don't execute
- ✅ Show draft for approval → User says "send" → RUN `draft-reply.py send` → Then confirm

**Correct workflow:**
```
1. Show draft for approval
2. User replies "approve", "send", "yes", or "ok"
3. IMMEDIATELY run: draft-reply.py send
4. Only THEN confirm to user
```

**Never:**
- Only acknowledge the approval without executing
- Ask for confirmation after user already approved
- Wait to send - do it immediately

### ❌ NEVER Do These Things

**NEVER use `outbound.py` for replies:**
```bash
# WRONG - will break threading
python3 ~/.openclaw/workspace/skills/email-resend/scripts/outbound.py \
  --to "x@y.com" --subject "Re: Original" --body "Reply"
```

**NEVER manually construct `--reply-to` flags:**
```bash
# WRONG - guessing Message-ID format never works
python3 ~/.openclaw/workspace/skills/email-resend/scripts/outbound.py \
  --to "x@y.com" --subject "Re: Original" --body "Reply" \
  --reply-to "<some-guess>@resend"
```

**NEVER skip the workflow when subject starts with "Re:":**
```bash
# WRONG - replying without threading headers breaks thread
python3 ~/.openclaw/workspace/skills/email-resend/scripts/outbound.py \
  --to "x@y.com" --subject "Re: Previous Thread" --body "Quick reply"
```

### outbound.py Only For New Emails

`outbound.py` is for **new emails only** (not replies):
- First contact
- Announcements
- Emails where you intentionally want a NEW thread

For anything that could be a reply, use `draft-reply.py`.

## Requirements

- `RESEND_API_KEY` environment variable set
- Python `requests` library

## Draft Reply Best Practices

When composing a reply via `draft-reply.py`:

1. **Always quote the original** — Include the original message with `>` prefix so recipient knows what you're responding to

2. **Use proper threading** — Set `In-Reply-To` and `References` headers using the original email's Message-ID

3. **Keep subject line** — Start with `Re: ` prefix to maintain thread (but avoid "Re: Re:")

4. **Structure:**
   ```
   Your reply here

   ---

   On [date] [original sender] wrote:
   > quoted original message
   > continues here
   ```

5. **Multiple replies supported** — After sending, draft is marked as "sent" so you can reply again to the same thread. Use `resume` command to continue.

6. **No double Re:** — If original subject already starts with "Re:", don't add another

7. **Custody Chain** — Track full lineage:
   - Email → notification → All replies/actions
   - DAG structure with parent links
   - Any message traces back to original email

## Draft Reply Commands

| Command | Purpose |
|---------|---------|
| `start <email_id>` | Start a draft reply to an email |
| `resume` | Continue a sent thread to reply again |
| `content "text"` | Set reply content |
| `send` | Send the reply |
| `cancel` | Cancel the draft |
| `status` | Show current draft status |

After sending, use `resume` to reply again to the same thread — threading headers are preserved.

Run tests:
```bash
python3 skills/email-resend/tests/test_inbound.py
```

Expected: 43+ tests total (test_inbound.py: 37, test_threading.py: 6, test_attachments.py: varies).

If tests fail:
1. Check which test failed and why
2. Fix the feature/code to match expected behavior
3. Or update tests if feature intentionally changed

---

## ⚠️ Privacy & Security Considerations

### Required Credentials
- **RESEND_API_KEY** — Required. Get from https://resend.com API settings. Create with minimal permissions.
- **DEFAULT_FROM_EMAIL** / **DEFAULT_FROM_NAME** — Optional. If not set, loaded from `memory/email-preferences.md`.

### Memory File Access
The skill reads ONLY from explicit preferences file:
- `memory/email-preferences.md` — Required for telegram target/threadId
- **No fallback scanning** of MEMORY.md, USER.md, TOOLS.md, or memory/*.md

This restricted approach prevents information leakage from sensitive files.

### Cron Job
The `configure-cron.py` script will create/delete a cron job named `email-resend-inbound` via OpenClaw CLI.

### Recommendations
- Run tests with a dummy RESEND_API_KEY before enabling in production
- If you only need outbound email, don't enable inbound/cron
- Audit `memory/email-preferences.md` to ensure it contains only necessary fields
- Keep preferences file minimal - only include required fields (target, threadId)

---

## 中文说明

## 许可证

**Apache License 2.0** —— 完整文本见 LICENSE 文件。

# 通过 Resend 收发邮件

使用 Resend API 发送和接收邮件。

## 配置

**无需配置文件。** 该 skill 会自动从以下来源发现设置：

1. **环境变量** —— RESEND_API_KEY（必需）、DEFAULT_FROM_EMAIL/NAME（可选）
2. **首选项文件** —— `memory/email-preferences.md`（from_email、from_name、telegram 目标）
3. **OpenClaw 上下文** —— channel、chat_id、thread_id（用于 cron 投递）

### 必需的环境变量

```bash
export RESEND_API_KEY="re_123456789"        # Resend API key (required)
# DEFAULT_FROM_EMAIL and DEFAULT_FROM_NAME are optional - loaded from preferences file if not set
```

### 首选项文件

该 skill 从 `memory/email-preferences.md` 读取发件人信息：

```yaml
---
from_email: you@company.com
from_name: Your Name
telegram:
  target: "CHAT_ID"
  threadId: "THREAD_ID"
---
```

脚本会先检查环境变量，然后回退到首选项文件。

### 首次设置

当该 skill 首次被调用时，子 Agent 应：

1. **检查上下文** —— OpenClaw 上下文中已包含：
   - `context.user.email`（来自 USER.md）
   - `context.channel`（来自当前会话）
   - `context.chat_id`
   - `context.thread_id`（用于话题）

2. **检查 memory** —— 使用 `memory_get` 工具：
   - 尝试：`memory_get path="memory/email-preferences.md"`
   - 如未找到，请用户创建 `memory/email-preferences.md`（不进行回退扫描）

3. **如缺失，询问用户** —— 通过聊天消息（对 cron 任务尤为重要）：
   - “应该用哪个邮箱发送？”（from_email）
   - “发送邮件时显示的名称是什么？”（from_name）
   - “应该在哪个频道/话题上通知你？”（telegram target + threadId）
   
   然后使用上述格式，将用户的回答写入 `memory/email-preferences.md`。

4. **提交到 memory** —— 写入首选项以便跨会话持久化：
   ```bash
   write path="memory/email-preferences.md" content="---
   from_email: $EMAIL
   from_name: $NAME
   telegram:
     target: \"$CHAT_ID\"
     threadId: \"$THREAD_ID\"
   ---

   # Email Notification Preferences
   Saved auto-configured
   "
   ```
   这样可确保未来会话中 memory_get 能找到它。使用带 YAML frontmatter 的 MD 格式。

**格式（带 YAML frontmatter 的 MD）：**
```markdown
---
from_email: you@company.com
from_name: Your Name
telegram:
  target: \"123456789\"
  threadId: \"334\"
---

# Email Notification Preferences
- **Updated:** 2026-01-01
- **Purpose:** Default notification channel for email alerts
```
**重要：** 存储在 `memory/email-preferences.md`（而非 MEMORY.md）—— 隔离的 cron 任务可通过 memory_get 读取该文件，但无法读取 MEMORY.md。

### 上下文字段（在子 Agent 中可用）

| 字段 | 来源 | 示例 |
|-------|--------|---------|
| `user.email` | USER.md | `you@company.com` |
| `user.name` | USER.md | `Your Name` |
| `channel` | OpenClaw | from context |
| `chat_id` | OpenClaw | `123456789` |
| `thread_id` | OpenClaw | `334` |

该 skill 直接使用 OpenClaw 上下文中的这些字段 —— 无需解析。

## 使用方式

## 入站（接收）

### Cron 设置

配置 cron 有两种方式：

#### 方式 1：静态（硬编码目标）

如果你始终希望投递到同一个目标，使用此方式：

```bash
openclaw cron add \
  --name "email-resend-inbound" \
  --cron "*/15 * * * *" \
  --message "Follow instructions in skills/email-resend/cron-prompts/email-inbound.md exactly. If new emails found, include them in your reply." \
  --session isolated \
  --announce \
  --channel telegram \
  --to "-1003748898773:topic:334"
```

#### 方式 2：动态（来自首选项）—— 推荐

该方式从 `memory/email-preferences.md` 读取你的通知首选项，并自动配置 cron。

运行：

```bash
python3 ~/.openclaw/workspace/skills/email-resend/scripts/configure-cron.py
```

它会执行：
1. 从 `memory/email-preferences.md` 读取你的 telegram 目标/threadId
2. 删除任何已有的 `email-resend-inbound` cron
3. 使用你偏好的投递目标创建新的 cron

**首次设置：** 如果首选项不存在，它会告诉你需要配置什么。

**参数：**
- `--schedule "cron */15 * * * *"` —— 每 15 分钟运行一次
- `--session isolated` —— agentTurn 载荷必需
- `--announce` —— 启用将结果投递到聊天
- `--channel telegram` —— 投递频道
- `--to` —— Telegram 目标（格式：`chat_id:topic:thread_id`）

**注意：** cron 提示词会从 `memory/email-preferences.md` 读取通知首选项。首次运行时，如果首选项缺失，它会询问你：
- 用哪个频道进行通知（telegram、discord 等）
- Chat ID 和 Thread ID（用于话题）

### 手动检查

```bash
python3 ~/.openclaw/workspace/skills/email-resend/scripts/inbound.py
```

### 通知格式

每封新邮件都会触发一条包含以下内容的通知：
- 发件人、主题、日期
- 正文预览（约 2000 字符）
- 附件列表（如有）
- 重要性：🔥 HIGH / 📅 MEETING / 📬 NORMAL

### 确认流程（关键）

**切勿自动确认邮件。** 只有用户才能确认，方式为：
- 回复通知消息，或
- 输入：`done` / `ack`

在用户明确确认之前，邮件必须保持待处理状态。

使用 `draft-reply.py` 撰写带有正确引用的回复。

**重要：** 始终使用内联回复（`[[reply_to_current]]`）以保持消息在同一线程中关联。这样可以实现：
- 正确的保管链跟踪
- 邮件回复溯源
- 更顺畅的对话流

**关键：** 通过 OpenClaw message 工具回复时，使用 `replyTo` 参数（而非 `[[reply_to_current]]` 标签）：
```python
message(action="send", channel="<from-context>", replyTo="<msg_id>", ...)
```

## 脚本

| 脚本 | 用途 |
|--------|---------|
| `inbound.py` | 检查邮件，发送通知 |
| `draft-reply.py` | 带引用与线程处理的回复草稿工作流 |
| `outbound.py` | 直接发送邮件 |
| `download_attachment.py` | 从入站邮件下载附件 |

### 下载附件

从入站邮件下载附件：

```bash
# List attachments (shows IDs)
python3 scripts/download_attachment.py <email_id> --list

# Download all to directory
python3 scripts/download_attachment.py <email_id> --output-dir ./attachments

# Download specific attachment
python3 scripts/download_attachment.py <email_id> --attachment-id <attachment_id>
```

**注意：** API 路径是 `/emails/receiving/{email_id}/attachments`（而非标准的 `/emails/` 路径）。

## 状态文件

- `memory/email-resend-inbound-notified.json` —— 待处理/已确认的邮件
- `memory/email-message-map.json` —— 通知 message_id → email_id（旧版）
- `memory/email-custody-chain.json` —— 邮件 → 通知 → 操作的完整 DAG
- `memory/email-msg-to-chain.json` —— 通知 message_id → 链路查找
- `memory/email-draft-state.json` —— 活动草稿状态（email_id、status、reply_content）

DAG 设计详见 `docs/custody-chain.md`。

## 出站（发送）

```bash
python3 ~/.openclaw/workspace/skills/email-resend/scripts/outbound.py \
  --to "recipient@example.com" \
  --subject "Hello" \
  --body "Message text"

# With attachments
python3 ~/.openclaw/workspace/skills/email-resend/scripts/outbound.py \
  --to "recipient@example.com" \
  --subject "Here's the file" \
  --body "See attachment" \
  --attachment ./file.pdf \
  --attachment ./image.png
```

## ⚠️ 关键：邮件线程规则（2026-02-22）

**强制要求：回复邮件时必须始终使用 `draft-reply.py`。**

这一点不容妥协。不遵守此规则将导致 Gmail 线程断裂。

### 为什么这很重要
- Gmail 基于 `In-Reply-To` 与 `References` 头来组织邮件线程
- 使用错误的头 = 回复显示为新线程 = 上下文丢失
- 发送后无法修复

### ✅ 正确的工作流（始终使用此流程）

```bash
# Step 1: Start draft (fetches Message-ID automatically)
python3 ~/.openclaw/workspace/skills/email-resend/scripts/draft-reply.py start <email_id>

# Step 2: Set reply content
python3 ~/.openclaw/workspace/skills/email-resend/scripts/draft-reply.py content "Your reply"

# Step 3: Send
python3 ~/.openclaw/workspace/skills/email-resend/scripts/draft-reply.py send
```

### ⚠️ 关键：批准执行规则（2026-02-22）

**当用户批准草稿时，你必须立即执行发送命令。**

**要避免的错误：**
- ❌ 展示草稿请求批准 → 用户说“发送” → 只是确认，不执行
- ✅ 展示草稿请求批准 → 用户说“发送” → 运行 `draft-reply.py send` → 然后确认

**正确的工作流：**
```
1. Show draft for approval
2. User replies "approve", "send", "yes", or "ok"
3. IMMEDIATELY run: draft-reply.py send
4. Only THEN confirm to user
```

**切勿：**
- 只确认批准而不执行
- 在用户已批准后又询问确认
- 拖延发送 —— 立即执行

### ❌ 切勿做这些事

**切勿使用 `outbound.py` 进行回复：**
```bash
# WRONG - will break threading
python3 ~/.openclaw/workspace/skills/email-resend/scripts/outbound.py \
  --to "x@y.com" --subject "Re: Original" --body "Reply"
```

**切勿手动构造 `--reply-to` 参数：**
```bash
# WRONG - guessing Message-ID format never works
python3 ~/.openclaw/workspace/skills/email-resend/scripts/outbound.py \
  --to "x@y.com" --subject "Re: Original" --body "Reply" \
  --reply-to "<some-guess>@resend"
```

**当主题以 "Re:" 开头时，切勿跳过该工作流：**
```bash
# WRONG - replying without threading headers breaks thread
python3 ~/.openclaw/workspace/skills/email-resend/scripts/outbound.py \
  --to "x@y.com" --subject "Re: Previous Thread" --body "Quick reply"
```

### outbound.py 仅用于新邮件

`outbound.py` 仅用于**新邮件**（非回复）：
- 首次联系
- 公告通知
- 你有意要新建线程的邮件

凡是可能属于回复的情况，都使用 `draft-reply.py`。

## 环境要求

- 已设置 `RESEND_API_KEY` 环境变量
- Python `requests` 库

## 回复草稿最佳实践

通过 `draft-reply.py` 撰写回复时：

1. **始终引用原文** —— 用 `>` 前缀包含原始消息，让收件人知道你在回应什么

2. **使用正确的线程处理** —— 使用原始邮件的 Message-ID 设置 `In-Reply-To` 与 `References` 头

3. **保留主题行** —— 以 `Re: ` 前缀开头以保持线程（但避免 "Re: Re:"）

4. **结构：**
   ```
   Your reply here

   ---

   On [date] [original sender] wrote:
   > quoted original message
   > continues here
   ```

5. **支持多次回复** —— 发送后，草稿被标记为 "sent"，因此你可以再次回复同一线程。使用 `resume` 命令继续。

6. **不要重复 Re：** —— 如果原主题已以 "Re:" 开头，不要再加一个

7. **保管链** —— 跟踪完整脉络：
   - 邮件 → 通知 → 所有回复/操作
   - 带父级链接的 DAG 结构
   - 任意消息都可追溯回原始邮件

## 回复草稿命令

| 命令 | 用途 |
|---------|---------|
| `start <email_id>` | 开始对某封邮件的回复草稿 |
| `resume` | 继续一个已发送的线程以再次回复 |
| `content "text"` | 设置回复内容 |
| `send` | 发送回复 |
| `cancel` | 取消草稿 |
| `status` | 显示当前草稿状态 |

发送后，使用 `resume` 再次回复同一线程 —— 线程头会被保留。

运行测试：
```bash
python3 skills/email-resend/tests/test_inbound.py
```

预期：共 43+ 个测试（test_inbound.py：37，test_threading.py：6，test_attachments.py：视情况而定）。

如果测试失败：
1. 检查哪个测试失败及原因
2. 修复功能/代码以符合预期行为
3. 或在功能有意更改时更新测试

---

## ⚠️ 隐私与安全注意事项

### 必需凭据
- **RESEND_API_KEY** —— 必需。从 https://resend.com 的 API 设置中获取。以最小权限创建。
- **DEFAULT_FROM_EMAIL** / **DEFAULT_FROM_NAME** —— 可选。如未设置，则从 `memory/email-preferences.md` 加载。

### Memory 文件访问
该 skill 仅从明确的首选项文件读取：
- `memory/email-preferences.md` —— telegram 目标/threadId 所必需
- **不回退扫描** MEMORY.md、USER.md、TOOLS.md 或 memory/*.md

这种受限方式可防止敏感文件信息泄露。

### Cron 任务
`configure-cron.py` 脚本会通过 OpenClaw CLI 创建/删除一个名为 `email-resend-inbound` 的 cron 任务。

### 建议
- 在生产环境启用前，先用一个占位的 RESEND_API_KEY 运行测试
- 如果你只需要出站邮件，不要启用入站/cron
- 审计 `memory/email-preferences.md`，确保仅包含必要字段
- 保持首选项文件精简 —— 仅包含必需字段（target、threadId）
