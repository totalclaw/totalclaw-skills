---
name: vexa
description: 发送机器人参加 Zoom、Google Meet 和 Microsoft Teams 会议。获取实时文字记录、录音和报告。可与 Vexa Cloud 或您自己的自托管实例配合使用。
description_en: "Send bots to Zoom, Google Meet, and Microsoft Teams meetings. Get real-time transcripts, recordings and reports. Works with Vexa Cloud or your own self-hosted instance."
description_ar: "أرسل الروبوتات إلى اجتماعات Zoom وGoogle Meet وMicrosoft Teams. احصل على النصوص والتسجيلات والتقارير في الوقت الحقيقي. يعمل مع Vexa Cloud أو مثيلك المستضاف ذاتيًا."
description_ms: "Hantar bot untuk menyertai mesyuarat Zoom, Google Meet dan Microsoft Teams. Dapatkan transkrip masa nyata, rakaman dan laporan. Boleh digunakan dengan Vexa Cloud atau instans kendiri anda sendiri."
description_vi: "Gửi bot tham gia các cuộc họp Zoom, Google Meet và Microsoft Teams. Nhận bản ghi trực tiếp, bản ghi âm và báo cáo. Có thể dùng với Vexa Cloud hoặc phiên bản tự lưu trữ của bạn."

---

## Chat-oriented interactions

Speak **directly to the user** as in a natural chat. Do not output internal reasoning, plan summaries, or procedural notes ("I need to...", "According to the skill...", "I will inform..."). Reply with only what you would say to the user — conversational, warm, and to the point.

## Plain text formatting for meeting chat

When sending messages to meeting chat (Google Meet, Teams, etc.), **always use plain text** — no markdown. These chat surfaces do not render markdown, so asterisks, hash headers, backticks, and bullet dashes appear as ugly raw characters. Use line breaks and spacing for structure instead.

Use the bundled CLI:
- `node skills/vexa/scripts/vexa.mjs ...`
- `node skills/vexa/scripts/onboard.mjs ...`
- `node skills/vexa/scripts/ingest.mjs ...`
- `node skills/vexa/scripts/audit.mjs`

## Environment

**Required:** `VEXA_API_KEY` — get yours from https://vexa.ai/dashboard/api-keys

Set `VEXA_API_KEY` in your environment or create `skills/vexa/secrets/vexa.env` manually with:
```
VEXA_API_KEY=your_key_here
```

Optional: `VEXA_BASE_URL` (env override — takes priority over endpoint config)

### Endpoint switching (prod / local dev)

The CLI supports named endpoints stored in `secrets/vexa-endpoints.json`. Default endpoints: `prod` (https://api.cloud.vexa.ai) and `local` (http://localhost:8000).

- List endpoints & active env: `node skills/vexa/scripts/vexa.mjs env:list`
- Switch to local dev: `node skills/vexa/scripts/vexa.mjs env:use local`
- Switch to prod: `node skills/vexa/scripts/vexa.mjs env:use prod`
- Add custom endpoint: `node skills/vexa/scripts/vexa.mjs env:set staging --url https://staging.vexa.ai`
- Remove endpoint: `node skills/vexa/scripts/vexa.mjs env:remove staging`

Priority: `VEXA_BASE_URL` env var > `vexa-endpoints.json` active endpoint > default prod URL.

## Secrets-first check (before any onboarding)

**Always check first:** `node skills/vexa/scripts/onboard.mjs --check-secrets`

- If output is `{"secrets_ok": true}` → secrets exist. Skip onboarding. Use normal flows.
- If output is `{"secrets_ok": false}` → run onboarding. Load `references/onboarding-flow.md`.

**Webhook — proactive setup:** Whenever secrets exist and you're working with Vexa, run `node skills/vexa/scripts/onboard.mjs --check-webhook`. If `webhook_configured` is false, advise adding the vexa mapping (see `references/webhook-setup.md`). For onboarding-only details (webhook requirements, pipeline validation, mock webhook), load `references/onboarding-flow.md`.

**When secrets are missing:** Direct the user to get their key from https://vexa.ai/dashboard/api-keys and set it up themselves. They should either set `VEXA_API_KEY` in their environment or create `skills/vexa/secrets/vexa.env` manually with `VEXA_API_KEY=their_key_here`. Do not ask users to paste API keys in chat.

**Secrets location:** `skills/vexa/secrets/` holds env files and `vexa-state.json`. This dir is gitignored. When publishing the skill to ClawHub, ensure `secrets/` is excluded.

**Per-endpoint API keys:** The CLI supports separate env files per endpoint: `vexa-prod.env`, `vexa-local.env`, etc. When switching endpoints with `env:use`, the matching `vexa-<name>.env` is loaded automatically. Falls back to `vexa.env` if no endpoint-specific file exists.

Non-interactive (for scripting): `onboard.mjs --api_key <key> --persist yes --meeting_url "<url>" --language en --wait_seconds 60 --poll_every_seconds 10`

## Quick workflows

### 1) User drops a meeting link → send bot

- After successfully sending the bot, **proactively** run `--check-webhook`. If not configured, offer to set it up so finished meetings auto-trigger reports.
- Parse/normalize link (or pass explicit ID):
  - `node skills/vexa/scripts/vexa.mjs parse:meeting-url --meeting_url "https://meet.google.com/abc-defg-hij"`
- Start bot directly from URL:
  - `node skills/vexa/scripts/vexa.mjs bots:start --meeting_url "https://meet.google.com/abc-defg-hij" --bot_name "Claw" --language en`
  - `node skills/vexa/scripts/vexa.mjs bots:start --meeting_url "https://teams.live.com/meet/9387167464734?p=qxJanYOcdjN4d6UlGa" --bot_name "Claw" --language en`

### 2) Start bot from calendar meeting links

If a calendar tool/skill is available (for example `gog`):
1. Fetch upcoming events.
2. Extract meeting links (Google Meet/Teams).
3. For each selected event, call `bots:start --meeting_url ...`.
4. Optionally save event title into Vexa metadata:
   - `meetings:update --name "<calendar title>" --notes "source: calendar"`

### 3) Read transcript during meeting or after meeting

- Poll current transcript:
  - `node skills/vexa/scripts/vexa.mjs transcripts:get --platform google_meet --native_meeting_id abc-defg-hij`
- For near real-time streaming, use Vexa WebSocket API (see `references/user-api-guide-notes.md` for endpoints and notes).
- After transcript is available, summarize and store key updates.

### 4) Stop bot

- `node skills/vexa/scripts/vexa.mjs bots:stop --meeting_url "<url>"`

### 5) Create meeting report (after meeting finished)

After stopping the bot (or once the meeting has ended and transcript is finalized), create a basic meeting report:

- `node skills/vexa/scripts/vexa.mjs report --meeting_url "https://meet.google.com/abc-defg-hij"`
- or `node skills/vexa/scripts/ingest.mjs --meeting_url "<url>"`

Writes to `memory/meetings/YYYY-MM-DD-<slug>.md` with: meeting info, summary placeholders, key decisions, action items, and full transcript.

### 6) Get or update the Ultravox voice agent system prompt

The voice agent system prompt controls how the Vexa bot behaves in meetings (personality, language, what it does when triggered). It is stored per-user and applied when the next bot starts.

- Get current prompt (null = using service default):
  - `node skills/vexa/scripts/vexa.mjs voice-agent:config:get`
- Set a custom prompt:
  - `node skills/vexa/scripts/vexa.mjs voice-agent:config:set --prompt "You are Vexa, a concise meeting assistant..."`
- Reset to service default:
  - `node skills/vexa/scripts/vexa.mjs voice-agent:config:reset`

**Note:** The updated prompt takes effect on the **next bot started** — it does not affect bots already in a meeting.

## Core commands

- Bot status:
  - `node skills/vexa/scripts/vexa.mjs bots:status`
- Request bot (explicit fields):
  - `node skills/vexa/scripts/vexa.mjs bots:start --platform google_meet --native_meeting_id abc-defg-hij --bot_name "Claw" --language en`
- Update active bot language:
  - `node skills/vexa/scripts/vexa.mjs bots:config:update --platform google_meet --native_meeting_id abc-defg-hij --language es`
- List meetings:
  - `node skills/vexa/scripts/vexa.mjs meetings:list`
- Update metadata (title/participants/languages/notes):
  - `node skills/vexa/scripts/vexa.mjs meetings:update --platform google_meet --native_meeting_id abc-defg-hij --name "Weekly Product Sync" --participants "Alice,Bob" --languages "en" --notes "Action items captured"`
- Generate share URL:
  - `node skills/vexa/scripts/vexa.mjs transcripts:share --platform google_meet --native_meeting_id abc-defg-hij --ttl_seconds 3600`
- Set Vexa user webhook URL:
  - `node skills/vexa/scripts/vexa.mjs user:webhook:set --webhook_url https://your-public-url/hooks/vexa`

## Recordings

- List recordings:
  - `node skills/vexa/scripts/vexa.mjs recordings:list [--limit 50] [--offset 0] [--meeting_id <db_id>]`
- Get a single recording:
  - `node skills/vexa/scripts/vexa.mjs recordings:get <recording_id>`
- Delete a recording (destructive):
  - `node skills/vexa/scripts/vexa.mjs recordings:delete <recording_id> --confirm DELETE`
- Get download URL for a media file:
  - `node skills/vexa/scripts/vexa.mjs recordings:download <recording_id> <media_file_id>`
- Get recording config:
  - `node skills/vexa/scripts/vexa.mjs recordings:config:get`
- Update recording config:
  - `node skills/vexa/scripts/vexa.mjs recordings:config:update --enabled true --capture_modes audio,video`

## Meeting bundle (post-meeting)

Get everything about a meeting in one call — transcript, recordings, share link:
- `node skills/vexa/scripts/vexa.mjs meetings:bundle --meeting_url "https://meet.google.com/abc-defg-hij"`
- `node skills/vexa/scripts/vexa.mjs meetings:bundle --platform zoom --native_meeting_id 1234567890`

Options:
- `--segments` — include transcript segments (omitted by default to keep output small)
- `--no-share` — skip creating a share link
- `--no-recordings` — skip recordings metadata
- `--download-urls` — resolve download URLs for each recording media file
- `--ttl_seconds 3600` — share link TTL

## Webhook (meeting finished → report) — optional

Optionally, Vexa can POST a "meeting finished" webhook to trigger automatic report creation. This requires the user to manually configure their `openclaw.json` — see `references/webhook-setup.md` for the hooks mapping config. The skill does NOT modify `openclaw.json` automatically. Users who want this feature add `hooks.transformsDir` and the vexa mapping to their config themselves.

## OpenClaw ingestion helpers

- Create basic meeting report (meeting info, transcript, placeholders for summary/decisions/actions):
  - `node skills/vexa/scripts/vexa.mjs report --meeting_url "<url>"`
  - `node skills/vexa/scripts/ingest.mjs --meeting_url "<url>"` (or `--platform` + `--native_meeting_id`)
- Audit meetings for likely test calls / cleanup candidates:
  - `node skills/vexa/scripts/audit.mjs`

## Platform rules

- Supported: `google_meet`, `teams`, `zoom`
- Teams `native_meeting_id` must be numeric ID only.
- Teams bot join requires passcode (from `?p=` in Teams URL).
- Zoom `native_meeting_id` is 10-11 digit numeric ID. Passcode (`?pwd=`) is optional.

## Deletion safety (strict)

`DELETE /meetings/{platform}/{native_meeting_id}` purges transcripts and anonymizes data.

Rules:
1. Never call delete without explicit user request for that exact meeting.
2. Verify `platform` + `native_meeting_id` first.
3. Prefer non-destructive cleanup (`meetings:update`) whenever possible.
4. Require guard flag:
   - `node skills/vexa/scripts/vexa.mjs meetings:delete --platform google_meet --native_meeting_id abc-defg-hij --confirm DELETE`

---

## 中文说明

## 面向对话的交互

像在自然聊天中那样**直接对用户说话**。不要输出内部推理、计划摘要或流程性备注（"我需要……"、"根据该技能……"、"我将告知……"）。只回复你要对用户说的话——口语化、亲切且切中要点。

## 会议聊天的纯文本格式

向会议聊天（Google Meet、Teams 等）发送消息时，**始终使用纯文本**——不要使用 markdown。这些聊天界面不渲染 markdown，因此星号、井号标题、反引号和项目符号短横线会显示为难看的原始字符。请改用换行和空格来组织结构。

使用捆绑的 CLI：
- `node skills/vexa/scripts/vexa.mjs ...`
- `node skills/vexa/scripts/onboard.mjs ...`
- `node skills/vexa/scripts/ingest.mjs ...`
- `node skills/vexa/scripts/audit.mjs`

## 环境

**必需：** `VEXA_API_KEY` —— 从 https://vexa.ai/dashboard/api-keys 获取你的密钥

在你的环境中设置 `VEXA_API_KEY`，或手动创建 `skills/vexa/secrets/vexa.env`，内容为：
```
VEXA_API_KEY=your_key_here
```

可选：`VEXA_BASE_URL`（环境变量覆盖 —— 优先级高于端点配置）

### 端点切换（生产 / 本地开发）

CLI 支持存储在 `secrets/vexa-endpoints.json` 中的命名端点。默认端点：`prod`（https://api.cloud.vexa.ai）和 `local`（http://localhost:8000）。

- 列出端点及当前激活环境：`node skills/vexa/scripts/vexa.mjs env:list`
- 切换到本地开发：`node skills/vexa/scripts/vexa.mjs env:use local`
- 切换到生产：`node skills/vexa/scripts/vexa.mjs env:use prod`
- 添加自定义端点：`node skills/vexa/scripts/vexa.mjs env:set staging --url https://staging.vexa.ai`
- 移除端点：`node skills/vexa/scripts/vexa.mjs env:remove staging`

优先级：`VEXA_BASE_URL` 环境变量 > `vexa-endpoints.json` 激活端点 > 默认生产 URL。

## 机密优先检查（任何 onboarding 之前）

**始终先检查：** `node skills/vexa/scripts/onboard.mjs --check-secrets`

- 如果输出为 `{"secrets_ok": true}` → 机密已存在。跳过 onboarding。使用常规流程。
- 如果输出为 `{"secrets_ok": false}` → 运行 onboarding。加载 `references/onboarding-flow.md`。

**Webhook —— 主动设置：** 每当机密已存在且你正在使用 Vexa 时，运行 `node skills/vexa/scripts/onboard.mjs --check-webhook`。如果 `webhook_configured` 为 false，建议添加 vexa 映射（参见 `references/webhook-setup.md`）。关于仅限 onboarding 的细节（webhook 要求、流水线验证、模拟 webhook），加载 `references/onboarding-flow.md`。

**当机密缺失时：** 引导用户从 https://vexa.ai/dashboard/api-keys 获取其密钥并自行设置。他们应当在自己的环境中设置 `VEXA_API_KEY`，或手动创建 `skills/vexa/secrets/vexa.env` 并写入 `VEXA_API_KEY=their_key_here`。不要要求用户在聊天中粘贴 API 密钥。

**机密位置：** `skills/vexa/secrets/` 存放 env 文件和 `vexa-state.json`。该目录已被 gitignore。将技能发布到 ClawHub 时，确保排除 `secrets/`。

**按端点划分的 API 密钥：** CLI 支持为每个端点使用单独的 env 文件：`vexa-prod.env`、`vexa-local.env` 等。使用 `env:use` 切换端点时，匹配的 `vexa-<name>.env` 会被自动加载。如果不存在特定于端点的文件，则回退到 `vexa.env`。

非交互式（用于脚本）：`onboard.mjs --api_key <key> --persist yes --meeting_url "<url>" --language en --wait_seconds 60 --poll_every_seconds 10`

## 快速工作流

### 1) 用户丢入会议链接 → 发送机器人

- 成功发送机器人后，**主动**运行 `--check-webhook`。如果未配置，主动提出帮其设置，以便结束的会议自动触发报告。
- 解析/规范化链接（或传入明确的 ID）：
  - `node skills/vexa/scripts/vexa.mjs parse:meeting-url --meeting_url "https://meet.google.com/abc-defg-hij"`
- 直接从 URL 启动机器人：
  - `node skills/vexa/scripts/vexa.mjs bots:start --meeting_url "https://meet.google.com/abc-defg-hij" --bot_name "Claw" --language en`
  - `node skills/vexa/scripts/vexa.mjs bots:start --meeting_url "https://teams.live.com/meet/9387167464734?p=qxJanYOcdjN4d6UlGa" --bot_name "Claw" --language en`

### 2) 从日历会议链接启动机器人

如果有可用的日历工具/技能（例如 `gog`）：
1. 获取即将到来的事件。
2. 提取会议链接（Google Meet/Teams）。
3. 对于每个所选事件，调用 `bots:start --meeting_url ...`。
4. 可选择将事件标题保存到 Vexa 元数据：
   - `meetings:update --name "<calendar title>" --notes "source: calendar"`

### 3) 在会议中或会议后读取文字记录

- 轮询当前文字记录：
  - `node skills/vexa/scripts/vexa.mjs transcripts:get --platform google_meet --native_meeting_id abc-defg-hij`
- 如需近乎实时的流式传输，使用 Vexa WebSocket API（端点和说明参见 `references/user-api-guide-notes.md`）。
- 文字记录可用后，进行总结并存储关键更新。

### 4) 停止机器人

- `node skills/vexa/scripts/vexa.mjs bots:stop --meeting_url "<url>"`

### 5) 创建会议报告（会议结束后）

停止机器人后（或会议结束且文字记录最终确定后），创建一份基本的会议报告：

- `node skills/vexa/scripts/vexa.mjs report --meeting_url "https://meet.google.com/abc-defg-hij"`
- 或 `node skills/vexa/scripts/ingest.mjs --meeting_url "<url>"`

写入 `memory/meetings/YYYY-MM-DD-<slug>.md`，内容包括：会议信息、摘要占位符、关键决策、行动项以及完整文字记录。

### 6) 获取或更新 Ultravox 语音代理系统提示词

语音代理系统提示词控制 Vexa 机器人在会议中的行为（个性、语言、被触发时执行的操作）。它按用户存储，并在下一个机器人启动时应用。

- 获取当前提示词（null = 使用服务默认值）：
  - `node skills/vexa/scripts/vexa.mjs voice-agent:config:get`
- 设置自定义提示词：
  - `node skills/vexa/scripts/vexa.mjs voice-agent:config:set --prompt "You are Vexa, a concise meeting assistant..."`
- 重置为服务默认值：
  - `node skills/vexa/scripts/vexa.mjs voice-agent:config:reset`

**注意：** 更新后的提示词在**下一个启动的机器人**上生效——它不会影响已经在会议中的机器人。

## 核心命令

- 机器人状态：
  - `node skills/vexa/scripts/vexa.mjs bots:status`
- 请求机器人（显式字段）：
  - `node skills/vexa/scripts/vexa.mjs bots:start --platform google_meet --native_meeting_id abc-defg-hij --bot_name "Claw" --language en`
- 更新活动机器人的语言：
  - `node skills/vexa/scripts/vexa.mjs bots:config:update --platform google_meet --native_meeting_id abc-defg-hij --language es`
- 列出会议：
  - `node skills/vexa/scripts/vexa.mjs meetings:list`
- 更新元数据（标题/参与者/语言/备注）：
  - `node skills/vexa/scripts/vexa.mjs meetings:update --platform google_meet --native_meeting_id abc-defg-hij --name "Weekly Product Sync" --participants "Alice,Bob" --languages "en" --notes "Action items captured"`
- 生成共享 URL：
  - `node skills/vexa/scripts/vexa.mjs transcripts:share --platform google_meet --native_meeting_id abc-defg-hij --ttl_seconds 3600`
- 设置 Vexa 用户 webhook URL：
  - `node skills/vexa/scripts/vexa.mjs user:webhook:set --webhook_url https://your-public-url/hooks/vexa`

## 录音

- 列出录音：
  - `node skills/vexa/scripts/vexa.mjs recordings:list [--limit 50] [--offset 0] [--meeting_id <db_id>]`
- 获取单个录音：
  - `node skills/vexa/scripts/vexa.mjs recordings:get <recording_id>`
- 删除录音（破坏性操作）：
  - `node skills/vexa/scripts/vexa.mjs recordings:delete <recording_id> --confirm DELETE`
- 获取媒体文件的下载 URL：
  - `node skills/vexa/scripts/vexa.mjs recordings:download <recording_id> <media_file_id>`
- 获取录音配置：
  - `node skills/vexa/scripts/vexa.mjs recordings:config:get`
- 更新录音配置：
  - `node skills/vexa/scripts/vexa.mjs recordings:config:update --enabled true --capture_modes audio,video`

## 会议捆绑包（会议后）

通过一次调用获取关于某次会议的所有信息——文字记录、录音、共享链接：
- `node skills/vexa/scripts/vexa.mjs meetings:bundle --meeting_url "https://meet.google.com/abc-defg-hij"`
- `node skills/vexa/scripts/vexa.mjs meetings:bundle --platform zoom --native_meeting_id 1234567890`

选项：
- `--segments` —— 包含文字记录分段（默认省略以保持输出精简）
- `--no-share` —— 跳过创建共享链接
- `--no-recordings` —— 跳过录音元数据
- `--download-urls` —— 为每个录音媒体文件解析下载 URL
- `--ttl_seconds 3600` —— 共享链接的 TTL

## Webhook（会议结束 → 报告）—— 可选

可选地，Vexa 可以 POST 一个 "meeting finished" webhook 来触发自动报告创建。这需要用户手动配置其 `openclaw.json`——hooks 映射配置参见 `references/webhook-setup.md`。该技能不会自动修改 `openclaw.json`。希望使用此功能的用户需自行将 `hooks.transformsDir` 和 vexa 映射添加到其配置中。

## OpenClaw 摄取辅助工具

- 创建基本会议报告（会议信息、文字记录、摘要/决策/行动项的占位符）：
  - `node skills/vexa/scripts/vexa.mjs report --meeting_url "<url>"`
  - `node skills/vexa/scripts/ingest.mjs --meeting_url "<url>"`（或 `--platform` + `--native_meeting_id`）
- 审计会议以找出可能的测试通话/清理候选项：
  - `node skills/vexa/scripts/audit.mjs`

## 平台规则

- 支持的平台：`google_meet`、`teams`、`zoom`
- Teams 的 `native_meeting_id` 必须仅为数字 ID。
- Teams 机器人加入需要密码（来自 Teams URL 中的 `?p=`）。
- Zoom 的 `native_meeting_id` 是 10-11 位数字 ID。密码（`?pwd=`）为可选项。

## 删除安全（严格）

`DELETE /meetings/{platform}/{native_meeting_id}` 会清除文字记录并对数据进行匿名化处理。

规则：
1. 未经用户对该确切会议的明确请求，绝不调用删除。
2. 先验证 `platform` + `native_meeting_id`。
3. 尽可能优先采用非破坏性清理（`meetings:update`）。
4. 要求保护标志：
   - `node skills/vexa/scripts/vexa.mjs meetings:delete --platform google_meet --native_meeting_id abc-defg-hij --confirm DELETE`
