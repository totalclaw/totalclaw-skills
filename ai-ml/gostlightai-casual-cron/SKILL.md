---
name: casual-cron
description: |
  使用严格的运行保护规则从自然语言创建 Clawdbot cron 作业。使用时间：用户要求安排提醒或消息（重复或一次性），尤其是通过 Telegram，或者当他们使用 /at 或 /every 时。示例：“在上午 8 点创建每日提醒”、“在 20 分钟内提醒我”、“下午 3 点向我发送 Telegram 消息”、“/每 2 小时”。
description_en: >-
  Create Clawdbot cron jobs from natural language with strict runtime guardrails. Use when: users ask to schedule reminders or messages (recurring or one-time), especially via Telegram, or when they use /at or /every. Examples: "create a daily reminder at 8am", "remind me in 20 minutes", "send me a Telegram message at 3pm", "/every 2 hours".
description_ar: >-
  أنشئ مهام Clawdbot cron من اللغة الطبيعية بقواعد حماية تشغيل صارمة. وقت الاستخدام: عندما يطلب المستخدم جدولة تذكير أو رسالة (متكررة أو لمرة واحدة)، خاصة عبر Telegram، أو عندما يستخدم /at أو /every. أمثلة: "أنشئ تذكيرًا يوميًا في الساعة 8 صباحًا"، "ذكّرني خلال 20 دقيقة"، "أرسل لي رسالة Telegram في الساعة 3 مساءً"، "/كل ساعتين".
description_ms: >-
  Cipta tugasan Clawdbot cron daripada bahasa semula jadi menggunakan peraturan perlindungan pelaksanaan yang ketat. Masa penggunaan: apabila pengguna meminta untuk menjadualkan peringatan atau mesej (berulang atau sekali sahaja), terutamanya melalui Telegram, atau apabila mereka menggunakan /at atau /every. Contoh: "cipta peringatan harian pada 8 pagi", "ingatkan saya dalam 20 minit", "hantar mesej Telegram kepada saya pada 3 petang", "/setiap 2 jam".
description_vi: >-
  Tạo tác vụ Clawdbot cron từ ngôn ngữ tự nhiên với quy tắc bảo vệ thực thi nghiêm ngặt. Thời điểm sử dụng: người dùng yêu cầu lên lịch nhắc nhở hoặc tin nhắn (lặp lại hoặc một lần), đặc biệt qua Telegram, hoặc khi họ dùng /at hoặc /every. Ví dụ: "tạo nhắc nhở hàng ngày lúc 8 giờ sáng", "nhắc tôi sau 20 phút", "gửi tin nhắn Telegram cho tôi lúc 3 giờ chiều", "/mỗi 2 giờ".
metadata: {"openclaw":{"emoji":"⏰","requires":{"bins":["python3","openclaw"],"env":["CRON_DEFAULT_CHANNEL"]}}}
---

# Casual Cron

Create Clawdbot cron jobs from natural language. Supports one-shot and repeating schedules with safe run-guard rules.

## Cron Run Guard (Hard Rules)

- When running inside a cron job: do NOT troubleshoot, do NOT restart gateway, and do NOT check time.
- Do NOT send acknowledgements or explanations.
- Output ONLY the exact message payload and then stop.

---

## How It Works

1. Agent detects scheduling intent from user message (or `/at` / `/every` command)
2. Parses: time, frequency, channel, destination, message
3. Builds `openclaw cron add` command with correct flags
4. Confirms parsed time, job name, and job id with user before executing

---

## Scheduling Rules

When a message starts with `/at` or `/every`, schedule via the CLI (NOT the cron tool API).

Use: `openclaw cron add`

### /at (one-shot)

- If user gives a clock time (e.g., "3pm"), convert to ISO with offset computed for America/New_York on that date (DST-safe).
- Prefer relative times for near-term reminders (e.g., `--at "20m"`).
- Use `--session isolated --message "Output exactly: <task>"`.
- Always include `--delete-after-run`.
- Always include `--deliver --channel <channel> --to <destination>`.

### /every (repeating)

- If interval: use `--every "<duration>"` (no timezone needed).
- If clock time: use `--cron "<expr>" --tz "America/New_York"`.
- Use `--session isolated --message "Output exactly: <task>"`.
- Always include `--deliver --channel <channel> --to <destination>`.

### Confirmation

- Always confirm parsed time, job name, and job id with the user before finalizing.

---

## Command Reference

One-shot (clock time, DST-aware):
```
openclaw cron add \
  --name "Reminder example" \
  --at "2026-01-28T15:00:00-05:00" \
  --session isolated \
  --message "Output exactly: <TASK>" \
  --deliver --channel telegram --to <TELEGRAM_CHAT_ID> \
  --delete-after-run
```

One-shot (relative time):
```
openclaw cron add \
  --name "Reminder in 20m" \
  --at "20m" \
  --session isolated \
  --message "Output exactly: <TASK>" \
  --deliver --channel telegram --to <TELEGRAM_CHAT_ID> \
  --delete-after-run
```

Repeating (clock time, DST-aware):
```
openclaw cron add \
  --name "Daily 3pm reminder" \
  --cron "0 15 * * *" --tz "America/New_York" \
  --session isolated \
  --message "Output exactly: <TASK>" \
  --deliver --channel telegram --to <TELEGRAM_CHAT_ID>
```

Repeating (interval):
```
openclaw cron add \
  --name "Every 2 hours" \
  --every "2h" \
  --session isolated \
  --message "Output exactly: <TASK>" \
  --deliver --channel telegram --to <TELEGRAM_CHAT_ID>
```

---

## Configuration

| Setting | Value |
|---------|-------|
| Default timezone | `America/New_York` (DST-aware) |
| Default channel | `telegram` (override via `CRON_DEFAULT_CHANNEL` env var) |
| Supported channels | telegram, whatsapp, slack, discord, signal |

---

## Supported Patterns

### Time Formats

| Input | Cron |
|-------|------|
| `8am` | `0 8 * * *` |
| `8:45pm` | `45 20 * * *` |
| `noon` | `0 12 * * *` |
| `midnight` | `0 0 * * *` |
| `14:30` | `30 14 * * *` |

### Frequencies

| Input | Behavior |
|-------|----------|
| `daily` / `every day` | Daily at specified time |
| `weekdays` / `mon-fri` | Mon-Fri at specified time |
| `mondays` / `every monday` | Weekly on Monday |
| `hourly` / `every hour` | Every hour at :00 |
| `every 2 hours` | `0 */2 * * *` |
| `weekly` | Weekly (defaults to Monday) |
| `monthly` | Monthly (1st of month) |

