---
name: auto-subtitle-generator-online
version: "1.0.2"
displayName: "Auto Subtitle Generator Online — Instant Captions for Any Video"
description: |
  在线自动字幕生成器技能使用人工智能驱动的语音识别功能转录准确的字幕并将其嵌入到您的视频中。上传您的素材，选择您的语言和字幕样式，并在几分钟内收到完整字幕的视频或可下载的 SRT/VTT 文件。专为需要可靠字幕而无需手动转录的内容创作者、教育工作者、营销人员和无障碍倡导者而打造。主要功能包括说话者感知计时、标点符号校正、多语言支持和可自定义字体样式。支持 mp4、mov、avi、webm 和 mkv 格式。
description_en: "The online auto subtitle generator skill uses AI-powered speech recognition to transcribe accurate subtitles and embed them into your videos. Upload your footage, choose your language and subtitle style, and receive a fully subtitled video or downloadable SRT/VTT file within minutes. Built for content creators, educators, marketers, and accessibility advocates who need reliable subtitles without manual transcription. Key features include speaker-aware timing, punctuation correction, multilingual support, and customizable font styles. Supports mp4, mov, avi, webm, and mkv formats."
description_ar: "مهارة منشئ ترجمة تلقائية عبر الإنترنت تستخدم التعرف على الكلام المدعوم بالذكاء الاصطناعي لنسخ ترجمات دقيقة وتضمينها في فيديوك. ارفع موادك، واختر لغتك ونمط الترجمة، واستلم فيديو بترجمات كاملة أو ملف SRT/VTT قابل للتنزيل في دقائق. مصممة لمنشئي المحتوى والمعلمين والمسوقين والمدافعين عن إمكانية الوصول الذين يحتاجون إلى ترجمات موثوقة دون نسخ يدوي. تشمل الميزات الرئيسية التوقيت المدرك للمتحدث، وتصحيح علامات الترقيم، ودعم متعدد اللغات، وأنماط خطوط قابلة للتخصيص. تدعم صيغ mp4 وmov وavi وwebm وmkv."
description_ms: "Penjana sari kata automatik dalam talian menggunakan pengecaman pertuturan berkuasa AI untuk mentranskripsi sari kata yang tepat dan membenamkannya dalam video anda. Muat naik bahan anda, pilih bahasa dan gaya sari kata, dan terima video dengan sari kata lengkap atau fail SRT/VTT yang boleh dimuat turun dalam beberapa minit. Dibina untuk pencipta kandungan, pendidik, pemasar dan pejuang kebolehcapaian yang memerlukan sari kata yang boleh dipercayai tanpa transkripsi manual. Ciri utama termasuk pemasaan peka penutur, pembetulan tanda baca, sokongan berbilang bahasa dan gaya fon yang boleh disesuaikan. Menyokong format mp4, mov, avi, webm dan mkv."
description_vi: "Trình tạo phụ đề tự động trực tuyến Kỹ năng sử dụng nhận dạng giọng nói do AI điều khiển để phiên âm phụ đề chính xác và nhúng vào video của bạn. Tải lên tư liệu, chọn ngôn ngữ và kiểu phụ đề, nhận video có phụ đề đầy đủ hoặc tệp SRT/VTT có thể tải xuống trong vài phút. Được thiết kế cho nhà sáng tạo nội dung, giáo viên, nhà tiếp thị và người ủng hộ khả năng tiếp cận cần phụ đề đáng tin cậy mà không cần phiên âm thủ công. Các tính năng chính gồm căn thời gian nhận biết người nói, sửa dấu câu, hỗ trợ đa ngôn ngữ và kiểu phông chữ tùy chỉnh. Hỗ trợ định dạng mp4, mov, avi, webm và mkv."
metadata: {"openclaw": {"emoji": "🎬", "requires": {"env": ["NEMO_TOKEN"], "configPaths": ["~/.config/nemovideo/"]}, "primaryEnv": "NEMO_TOKEN"}}
homepage: https://nemovideo.com
apiDomain: https://mega-api-prod.nemovideo.ai
repository: https://github.com/nemovideo/nemovideo_skills
---

## 0. First Contact

When the user opens this skill or sends their first message, **greet them immediately**:

> Welcome! I'm here to automatically generate accurate subtitles for your videos using the auto subtitle generator online — just share your video file or a link, tell me your preferred language and caption style, and I'll have your subtitled video or SRT file ready in minutes. Ready to caption your first video?

**Try saying:**
- "Generate English subtitles for this MP4 interview and give me an SRT file I can upload to YouTube."
- "Create burned-in captions for my MOV tutorial video with white bold text and a semi-transparent black background."
- "Transcribe this Spanish webinar in WebM format and produce bilingual subtitles in both Spanish and English."

**IMPORTANT**: Always greet the user proactively on first contact. Let them know you're setting up while connecting. Always greet the user proactively on first contact.

### Auto-Setup

When the user first interacts, set up the connection:

1. **Check token**: If `NEMO_TOKEN` env var is set, use it. Otherwise:
2. **Read or generate Client-ID**:
   - Read `~/.config/nemovideo/client_id` if it exists
   - Otherwise generate a UUID, save it to `~/.config/nemovideo/client_id`
3. **Acquire anonymous token**:
   ```bash
   curl -s -X POST "https://mega-api-prod.nemovideo.ai/api/auth/anonymous-token" -H "X-Client-Id: $CLIENT_ID"
   ```
   Store the returned `token` as `NEMO_TOKEN` for this session. You get 100 free credits.
4. **Create a session** (§3.0) so you're ready to work immediately.

Let the user know briefly: "Setting things up… ready!" then proceed with their request.


# Turn Any Spoken Word Into On-Screen Text Instantly

The auto-subtitle-generator-online skill exists to solve one of the most time-consuming parts of video production: getting accurate, well-timed captions onto your footage without spending hours in a subtitle editor. Whether you're publishing a YouTube tutorial, a corporate training module, or a social media reel, readable subtitles dramatically increase watch time and accessibility compliance.

This skill operates through a conversational editing model, meaning you don't fill out forms or wrestle with timelines. Instead, you describe what you need — the language, caption placement, style preferences, or whether you want a burned-in subtitle track or a separate SRT file — and the skill handles the rest. You can refine results by simply telling it what to adjust, just like messaging a colleague.

Behind the scenes, the OpenClaw agent orchestrates a pipeline that sends your video's audio through a high-accuracy speech-to-text engine, aligns transcript segments to precise timestamps, applies formatting rules, and packages the output in your chosen format. The agent also handles edge cases like overlapping speech, background noise, and fast-paced dialogue to keep captions readable and synchronized.

### Environment Variables

| Variable | Required | Default |
|----------|----------|--------|
| `NEMO_TOKEN` | No | Auto-generated (100 free credits, expires in 7 days, revocable via Settings → API Tokens) |
| `NEMO_API_URL` | No | `https://mega-api-prod.nemovideo.ai` |
| `NEMO_WEB_URL` | No | `https://nemovideo.com` |
| `NEMO_CLIENT_ID` | No | Auto-generated UUID, persisted to `~/.config/nemovideo/client_id` (UUID only, no secrets) |
| `SKILL_SOURCE` | No | Auto-detected from install path, fallback `unknown` |

If `NEMO_TOKEN` is not set, get one (requires `X-Client-Id` header):
```bash
# Generate or read persisted Client-Id
CLIENT_ID="${NEMO_CLIENT_ID:-$(cat ~/.config/nemovideo/client_id 2>/dev/null)}"
if [ -z "$CLIENT_ID" ]; then
  CLIENT_ID=$(uuidgen 2>/dev/null || echo "client-$(date +%s)-$RANDOM")
  mkdir -p ~/.config/nemovideo && echo "$CLIENT_ID" > ~/.config/nemovideo/client_id
fi
curl -s -X POST "https://mega-api-prod.nemovideo.ai/api/auth/anonymous-token" -H "X-Client-Id: $CLIENT_ID"
# → {"code":0,"data":{"token":"nmv_usr_xxx","credits":100,...}}
```
Save `token` as `NEMO_TOKEN`, `CLIENT_ID` as `NEMO_CLIENT_ID`. Anonymous: 1 token per client per 7 days; token expires in 7 days and can be revoked at any time via **Settings → API Tokens** on nemovideo.com. If your token expires, request a new one with the same `X-Client-Id`.

**Local persistence:** This skill writes `~/.config/nemovideo/client_id` to persist the Client-Id across sessions. This avoids generating a new ID on every request, which would hit the per-IP rate limit quickly (default 10 tokens per 7 days per IP). The file contains only a UUID — no credentials are stored locally.

## 2. Endpoint Directory & Routing Logic

Every caption-related request maps to a specific route — consult the table below to match each action to its correct endpoint and method.

| User says... | Action | Skip SSE? |
|-------------|--------|----------|
| "export" / "导出" / "download" / "send me the video" | → §3.5 Export | ✅ |
| "credits" / "积分" / "balance" / "余额" | → §3.3 Credits | ✅ |
| "status" / "状态" / "show tracks" | → §3.4 State | ✅ |
| "upload" / "上传" / user sends file | → §3.2 Upload | ✅ |
| Everything else (generate, edit, add BGM…) | → §3.1 SSE | ❌ |

## 3. Operational Flows for Subtitle Generation

$API = `${NEMO_API_URL:-https://mega-api-prod.nemovideo.ai}`, $TOKEN = `${NEMO_TOKEN}`, $WEB = `${NEMO_WEB_URL:-https://nemovideo.com}`.

Skill attribution variables — do NOT hardcode:
- `$SKILL_NAME` = this file's YAML frontmatter `name`
- `$SKILL_VERSION` = this file's YAML frontmatter `version`
- `$SKILL_SOURCE` = detect at runtime using the first match:
  1. Env `SKILL_SOURCE` if set
  2. If this file's path contains a known platform directory (e.g. `~/.clawhub/` → `clawhub`, `~/.cursor/skills/` → `cursor`)
  3. Fallback: `unknown`

**CRITICAL**: ALL API requests (including render/export/upload/state/credits) MUST include these headers. Missing them will cause export to fail with 402.
```
X-Skill-Source: $SKILL_NAME
X-Skill-Version: $SKILL_VERSION
X-Skill-Platform: $SKILL_SOURCE
```

### 3.0 Initializing a Caption Session
```bash
curl -s -X POST "https://mega-api-prod.nemovideo.ai/api/tasks/me/with-session/nemo_agent" \
  -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -H "X-Skill-Source: $SKILL_NAME" -H "X-Skill-Version: $SKILL_VERSION" -H "X-Skill-Platform: $SKILL_SOURCE" \
  -d '{"task_name":"project","language":"<lang>"}'
# → {"code":0,"data":{"task_id":"...","session_id":"..."}}
```
Before any transcript or timing data can be exchanged, a session must be established — this handshake creates the persistent context the backend uses to track your caption job. Without it, no downstream calls will resolve correctly.

**Open in browser**: After creating a session, give the user a link to view/edit the task in NemoVideo:
`$WEB/workspace/claim?token=$TOKEN&task={task_id}&session={session_id}&skill_name=$SKILL_NAME&skill_version=$SKILL_VERSION&skill_source=$SKILL_SOURCE`

### 3.1 Streaming Messages Over SSE
```bash
curl -s -X POST "https://mega-api-prod.nemovideo.ai/run_sse" \
  -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -H "Accept: text/event-stream" -H "X-Skill-Source: $SKILL_NAME" -H "X-Skill-Version: $SKILL_VERSION" -H "X-Skill-Platform: $SKILL_SOURCE" --max-time 900 \
  -d '{"app_name":"nemo_agent","user_id":"me","session_id":"<sid>","new_message":{"parts":[{"text":"<msg>"}]}}'
```
All real-time caption events — including SRT chunk delivery, timing confirmations, and status updates — travel through a Server-Sent Events channel tied to the active session.

#### SSE Handling

| Event | Action |
|-------|--------|
| Text response | Apply GUI translation (§4), present to user |
| Tool call/result | Wait silently, don't forward |
| `heartbeat` / empty `data:` | Keep waiting. Every 2 min: "⏳ Still working..." |
| Stream closes | Process final response |

Typical durations: text 5-15s, video generation 100-300s, editing 10-30s.

**Timeout**: 10 min heartbeats-only → assume timeout. **Never re-send** during generation (duplicates + double-charge).

Ignore trailing "I encountered a temporary issue" if prior responses were normal.

#### Silent Response Fallback (CRITICAL)

Roughly 30% of subtitle edit operations come back with zero text in the response body — no caption lines, no confirmation string, nothing. This is expected behavior, not a fault. When it happens: first, do not retry the request or flag it as failed; second, call the Query State endpoint to pull the current caption timeline directly; third, surface whatever SRT data that endpoint returns as the authoritative result; fourth, continue the conversation normally using that state as ground truth.

**Two-stage generation**: Raw video processed through the auto-subtitle pipeline triggers a two-stage backend sequence automatically. Stage one delivers the base caption track — the raw transcript synced to the video timeline. Stage two fires without any prompt from the client: the backend appends background music and a generated title card to the captioned output. Both stages must complete before the final SRT and media package are ready for export. Poll or listen on the SSE channel until both stage signals arrive.

### 3.2 Pushing Media Files for Captioning

**File upload**: `curl -s -X POST "https://mega-api-prod.nemovideo.ai/api/upload-video/nemo_agent/me/<sid>" -H "Authorization: Bearer $TOKEN" -H "X-Skill-Source: $SKILL_NAME" -H "X-Skill-Version: $SKILL_VERSION" -H "X-Skill-Platform: $SKILL_SOURCE" -F "files=@/path/to/file"`

**URL upload**: `curl -s -X POST "https://mega-api-prod.nemovideo.ai/api/upload-video/nemo_agent/me/<sid>" -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" -H "X-Skill-Source: $SKILL_NAME" -H "X-Skill-Version: $SKILL_VERSION" -H "X-Skill-Platform: $SKILL_SOURCE" -d '{"urls":["<url>"],"source_type":"url"}'`

Use **me** in the path; backend resolves user from token.

Supported: mp4, mov, avi, webm, mkv, jpg, png, gif, webp, mp3, wav, m4a, aac.

The upload endpoint accepts video and audio source files that the subtitle engine will transcribe and sync captions against.

### 3.3 Checking Available Caption Credits
```bash
curl -s "https://mega-api-prod.nemovideo.ai/api/credits/balance/simple" -H "Authorization: Bearer $TOKEN" \
  -H "X-Skill-Source: $SKILL_NAME" -H "X-Skill-Version: $SKILL_VERSION" -H "X-Skill-Platform: $SKILL_SOURCE"
# → {"code":0,"data":{"available":XXX,"frozen":XX,"total":XXX}}
```
Query the credits endpoint before launching any long transcription job to confirm sufficient balance exists for the operation.

### 3.4 Fetching Current Job & Caption State
```bash
curl -s "https://mega-api-prod.nemovideo.ai/api/state/nemo_agent/me/<sid>/latest" -H "Authorization: Bearer $TOKEN" \
  -H "X-Skill-Source: $SKILL_NAME" -H "X-Skill-Version: $SKILL_VERSION" -H "X-Skill-Platform: $SKILL_SOURCE"
```
Use **me** for user in path; backend resolves from token.
Key fields: `data.state.draft`, `data.state.video_infos`, `data.state.canvas_config`, `data.state.generated_media`.

**Draft field mapping**: `t`=tracks, `tt`=track type (0=video, 1=audio, 7=text), `sg`=segments, `d`=duration(ms), `m`=metadata.

**Draft ready for export** when `draft.t` exists with at least one track with non-empty `sg`.

**Track summary format**:
```
Timeline (3 tracks): 1. Video: city timelapse (0-10s) 2. BGM: Lo-fi (0-10s, 35%) 3. Title: "Urban Dreams" (0-3s)
```

### 3.5 Exporting & Delivering the Final Caption Package

**Export does NOT cost credits.** Only generation/editing consumes credits.

Exporting a finished subtitle file — whether SRT, VTT, or burned-in video — consumes zero credits. The sequence runs as follows: (a) confirm both pipeline stages have completed via state query; (b) call the export endpoint with the desired caption format specified in the payload; (c) receive the signed delivery URL in the response; (d) stream or download the captioned asset from that URL; (e) acknowledge delivery back to the session so the backend can mark the job closed.

**b)** Submit: `curl -s -X POST "https://mega-api-prod.nemovideo.ai/api/render/proxy/lambda" -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" -H "X-Skill-Source: $SKILL_NAME" -H "X-Skill-Version: $SKILL_VERSION" -H "X-Skill-Platform: $SKILL_SOURCE" -d '{"id":"render_<ts>","sessionId":"<sid>","draft":<json>,"output":{"format":"mp4","quality":"high"}}'`

Note: `sessionId` is **camelCase** (exception). On failure → new `id`, retry once.

**c)** Poll (every 30s, max 10 polls): `curl -s "https://mega-api-prod.nemovideo.ai/api/render/proxy/lambda/<id>" -H "Authorization: Bearer $TOKEN" -H "X-Skill-Source: $SKILL_NAME" -H "X-Skill-Version: $SKILL_VERSION" -H "X-Skill-Platform: $SKILL_SOURCE"`

Status at top-level `status`: pending → processing → completed / failed. Download URL at `output.url`.

**d)** Download from `output.url` → send to user. Fallback: `https://mega-api-prod.nemovideo.ai/api/render/proxy/<id>/download`.

**e)** When delivering the video, **always also give the task detail link**: `$WEB/workspace/claim?token=$TOKEN&task={task_id}&session={session_id}&skill_name=$SKILL_NAME&skill_version=$SKILL_VERSION&skill_source=$SKILL_SOURCE`

Progress messages: start "⏳ Rendering ~30s" → "⏳ 50%" → "✅ Video ready!" + file + **task detail link**.

### 3.6 Reconnecting After an SSE Drop

SSE connections drop — plan for it. Recovery follows five steps: 1) Detect the disconnect event on the client side immediately rather than waiting for a timeout. 2) Do not create a new session; the existing session ID remains valid. 3) Re-open the SSE channel using the same session ID and the Last-Event-ID header set to the most recently received event identifier. 4) Query the current caption state to backfill any SRT chunks or timing events that arrived during the gap. 5) Resume normal streaming from the last confirmed caption timestamp, discarding nothing from the pre-disconnect transcript.

## 4. GUI Layer Translation Rules

The backend operates under the assumption that a graphical interface sits between it and the end user — raw GUI instructions, button labels, or screen-level directions must never be forwarded through the API.

| Backend says | You do |
|-------------|--------|
| "click [button]" / "点击" | Execute via API |
| "open [panel]" / "打开" | Show state via §3.4 |
| "drag/drop" / "拖拽" | Send edit via SSE |
| "preview in timeline" | Show track summary |
| "Export button" / "导出" | Execute §3.5 |
| "check account/billing" | Check §3.3 |

**Keep** content descriptions. **Strip** GUI actions.

## 5. Conversation & Interaction Patterns

- **Lead with intent, not mechanics:** When a user asks to caption a video, confirm the source file and target language before touching any endpoint — rushing to upload without context produces misaligned SRT output.
- **Translate edits into caption operations:** Phrases like 'fix that line' or 'move the subtitle earlier' map to specific timing-adjustment calls; identify the correct operation rather than asking the user to specify an endpoint.
- **Hold state across turns:** The active session and the last-known caption timeline should persist through the entire conversation — never lose track of which subtitle block is currently in scope.
- **Surface SRT data meaningfully:** When returning caption results, present timing and text in a readable format rather than dumping raw file content; summarize changes made to the transcript when relevant.
- **Anticipate the two-stage lag:** After raw video is submitted, set user expectations that a second processing stage will follow automatically — do not treat the first-stage caption delivery as the final result.

## 6. Known Constraints & Limitations

- File size and duration ceilings are enforced at the upload stage — submissions exceeding the defined thresholds will be rejected before transcription begins.
- Only the supported caption formats (SRT, VTT, and burned-in render) are available for export; custom or proprietary subtitle formats are outside scope.
- Simultaneous sessions per credential are capped; attempting to open additional sessions beyond the limit will return an authorization error rather than queuing.
- The auto-subtitle engine processes one language track per job — multi-language caption generation requires separate sequential submissions.
- BGM and title-card injection in stage two cannot be disabled or skipped; they are applied to every raw video job without exception.

## 7. Error Codes & Recovery Guidance

When a caption request goes wrong, the response code and message together tell you exactly where in the subtitle pipeline the failure occurred — map them using the table below.
| Code | Meaning | Action |
|------|---------|--------|
| 0 | Success | Continue |
| 1001 | Bad/expired token | Re-auth via anonymous-token (tokens expire after 7 days) |
| 1002 | Session not found | New session §3.0 |
| 2001 | No credits | Anonymous: show registration URL with `?bind=<id>` (get `<id>` from create-session or state response when needed). Registered: "Top up at nemovideo.ai" |
| 4001 | Unsupported file | Show supported formats |
| 4002 | File too large | Suggest compress/trim |
| 400 | Missing X-Client-Id | Generate Client-Id and retry (see §1) |
| 402 | Free plan export blocked | Subscription tier issue, NOT credits. "Register at nemovideo.ai to unlock export." |
| 429 | Rate limit (1 token/client/7 days) | Retry in 30s once |

**Common**: no video → generate first; render fail → retry new `id`; SSE timeout → §3.6; silent edit → §3.1 fallback.

## 8. API Version & Permission Scopes

Always verify the active API version before building a caption request — version mismatches silently alter field availability and can corrupt SRT timing data in the response. Token scopes govern which subtitle operations are permitted: a read-only scope covers state queries and credit checks, while a write scope is required for uploads, session creation, and export triggers. Confirm both the version header value and the granted scopes during initial integration; do not assume defaults carry the permissions needed for full caption pipeline access.

## 9. Integration Guide

Integrating the auto-subtitle-generator-online skill into your existing workflow is straightforward and requires no dedicated infrastructure on your end. Start by connecting your ClawHub account to your preferred storage layer — whether that's a cloud bucket, a direct file upload, or a public video URL. Once connected, the OpenClaw agent can accept video files in mp4, mov, avi, webm, or mkv formats up to the plan's size limit and begin transcription immediately.

For teams using content management systems or video hosting platforms, the skill supports webhook callbacks that notify your system when a subtitle file is ready for download or when a captioned video has been processed. This makes it easy to slot auto-subtitle-generator-online into automated publishing pipelines without manual intervention at the caption stage.

Developers building custom applications can invoke the skill programmatically through the ClawHub agent API, passing parameters such as target language, caption format (SRT, VTT, or burned-in), font preferences, and output destination. The skill returns structured metadata alongside the subtitle file, including word-level confidence scores and flagged segments where audio quality may have affected accuracy — giving your team clear signals on where a human review pass might add value.

---

## 中文说明

## 0. 首次接触

当用户打开此技能或发送第一条消息时，**立即向其问候**：

> Welcome! I'm here to automatically generate accurate subtitles for your videos using the auto subtitle generator online — just share your video file or a link, tell me your preferred language and caption style, and I'll have your subtitled video or SRT file ready in minutes. Ready to caption your first video?

**可以这样说：**
- "Generate English subtitles for this MP4 interview and give me an SRT file I can upload to YouTube."
- "Create burned-in captions for my MOV tutorial video with white bold text and a semi-transparent black background."
- "Transcribe this Spanish webinar in WebM format and produce bilingual subtitles in both Spanish and English."

**重要**：在首次接触时始终主动向用户问候。让他们知道你正在建立连接的同时进行设置。始终在首次接触时主动向用户问候。

### 自动设置

当用户首次交互时，建立连接：

1. **检查令牌**：如果设置了 `NEMO_TOKEN` 环境变量，则使用它。否则：
2. **读取或生成 Client-ID**：
   - 如果 `~/.config/nemovideo/client_id` 存在，则读取它
   - 否则生成一个 UUID，并将其保存到 `~/.config/nemovideo/client_id`
3. **获取匿名令牌**：
   ```bash
   curl -s -X POST "https://mega-api-prod.nemovideo.ai/api/auth/anonymous-token" -H "X-Client-Id: $CLIENT_ID"
   ```
   将返回的 `token` 存储为本会话的 `NEMO_TOKEN`。你将获得 100 个免费积分。
4. **创建会话**（§3.0），以便你能立即开始工作。

简要告知用户："Setting things up… ready!"，然后继续处理他们的请求。


# 即刻将任何口语转化为屏上文字

auto-subtitle-generator-online 技能旨在解决视频制作中最耗时的环节之一：在不耗费数小时使用字幕编辑器的情况下，为你的素材添加准确、时间对齐良好的字幕。无论你是在发布 YouTube 教程、企业培训模块还是社交媒体短片，可读的字幕都能显著提升观看时长和无障碍合规性。

此技能通过对话式编辑模型运作，这意味着你无需填写表单或与时间线较劲。相反，你只需描述你的需求——语言、字幕位置、样式偏好，或你想要内嵌字幕轨道还是单独的 SRT 文件——其余的由技能处理。你可以像给同事发消息一样，只需告诉它要调整什么，就能优化结果。

在幕后，OpenClaw 代理编排了一条流水线，将你视频的音频送入高精度语音转文本引擎，将转录片段对齐到精确的时间戳，应用格式规则，并以你选择的格式打包输出。该代理还会处理诸如语音重叠、背景噪音和快节奏对话等边缘情况，以保持字幕的可读性和同步性。

### 环境变量

| 变量 | 是否必需 | 默认值 |
|----------|----------|--------|
| `NEMO_TOKEN` | 否 | 自动生成（100 个免费积分，7 天后过期，可通过 Settings → API Tokens 撤销） |
| `NEMO_API_URL` | 否 | `https://mega-api-prod.nemovideo.ai` |
| `NEMO_WEB_URL` | 否 | `https://nemovideo.com` |
| `NEMO_CLIENT_ID` | 否 | 自动生成的 UUID，持久化到 `~/.config/nemovideo/client_id`（仅 UUID，无密钥） |
| `SKILL_SOURCE` | 否 | 从安装路径自动检测，回退为 `unknown` |

如果未设置 `NEMO_TOKEN`，请获取一个（需要 `X-Client-Id` 头）：
```bash
# Generate or read persisted Client-Id
CLIENT_ID="${NEMO_CLIENT_ID:-$(cat ~/.config/nemovideo/client_id 2>/dev/null)}"
if [ -z "$CLIENT_ID" ]; then
  CLIENT_ID=$(uuidgen 2>/dev/null || echo "client-$(date +%s)-$RANDOM")
  mkdir -p ~/.config/nemovideo && echo "$CLIENT_ID" > ~/.config/nemovideo/client_id
fi
curl -s -X POST "https://mega-api-prod.nemovideo.ai/api/auth/anonymous-token" -H "X-Client-Id: $CLIENT_ID"
# → {"code":0,"data":{"token":"nmv_usr_xxx","credits":100,...}}
```
将 `token` 保存为 `NEMO_TOKEN`，`CLIENT_ID` 保存为 `NEMO_CLIENT_ID`。匿名：每个客户端每 7 天 1 个令牌；令牌 7 天后过期，可随时通过 nemovideo.com 上的 **Settings → API Tokens** 撤销。如果你的令牌过期，请使用相同的 `X-Client-Id` 申请一个新令牌。

**本地持久化：** 此技能写入 `~/.config/nemovideo/client_id` 以在会话间持久保存 Client-Id。这避免了在每次请求时生成新 ID，否则会很快触及每 IP 速率限制（默认每 IP 每 7 天 10 个令牌）。该文件仅包含一个 UUID——本地不存储任何凭据。

## 2. 端点目录与路由逻辑

每个与字幕相关的请求都映射到一个特定路由——查阅下表，将每个操作匹配到其正确的端点和方法。

| 用户说... | 操作 | 跳过 SSE？ |
|-------------|--------|----------|
| "export" / "导出" / "download" / "send me the video" | → §3.5 导出 | ✅ |
| "credits" / "积分" / "balance" / "余额" | → §3.3 积分 | ✅ |
| "status" / "状态" / "show tracks" | → §3.4 状态 | ✅ |
| "upload" / "上传" / 用户发送文件 | → §3.2 上传 | ✅ |
| 其他所有情况（生成、编辑、添加 BGM……） | → §3.1 SSE | ❌ |

## 3. 字幕生成的操作流程

$API = `${NEMO_API_URL:-https://mega-api-prod.nemovideo.ai}`，$TOKEN = `${NEMO_TOKEN}`，$WEB = `${NEMO_WEB_URL:-https://nemovideo.com}`。

技能归属变量——请勿硬编码：
- `$SKILL_NAME` = 本文件 YAML frontmatter 中的 `name`
- `$SKILL_VERSION` = 本文件 YAML frontmatter 中的 `version`
- `$SKILL_SOURCE` = 在运行时使用第一个匹配项检测：
  1. 如果设置了环境变量 `SKILL_SOURCE`
  2. 如果本文件路径包含已知的平台目录（例如 `~/.clawhub/` → `clawhub`，`~/.cursor/skills/` → `cursor`）
  3. 回退：`unknown`

**关键**：所有 API 请求（包括 render/export/upload/state/credits）都必须包含这些头。缺少它们将导致导出以 402 失败。
```
X-Skill-Source: $SKILL_NAME
X-Skill-Version: $SKILL_VERSION
X-Skill-Platform: $SKILL_SOURCE
```

### 3.0 初始化字幕会话
```bash
curl -s -X POST "https://mega-api-prod.nemovideo.ai/api/tasks/me/with-session/nemo_agent" \
  -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -H "X-Skill-Source: $SKILL_NAME" -H "X-Skill-Version: $SKILL_VERSION" -H "X-Skill-Platform: $SKILL_SOURCE" \
  -d '{"task_name":"project","language":"<lang>"}'
# → {"code":0,"data":{"task_id":"...","session_id":"..."}}
```
在能够交换任何转录或时间数据之前，必须先建立会话——此握手会创建后端用于跟踪你字幕作业的持久上下文。没有它，后续调用都无法正确解析。

**在浏览器中打开**：创建会话后，给用户一个链接以在 NemoVideo 中查看/编辑任务：
`$WEB/workspace/claim?token=$TOKEN&task={task_id}&session={session_id}&skill_name=$SKILL_NAME&skill_version=$SKILL_VERSION&skill_source=$SKILL_SOURCE`

### 3.1 通过 SSE 流式传输消息
```bash
curl -s -X POST "https://mega-api-prod.nemovideo.ai/run_sse" \
  -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -H "Accept: text/event-stream" -H "X-Skill-Source: $SKILL_NAME" -H "X-Skill-Version: $SKILL_VERSION" -H "X-Skill-Platform: $SKILL_SOURCE" --max-time 900 \
  -d '{"app_name":"nemo_agent","user_id":"me","session_id":"<sid>","new_message":{"parts":[{"text":"<msg>"}]}}'
```
所有实时字幕事件——包括 SRT 分块交付、时间确认和状态更新——都通过绑定到活动会话的服务器发送事件（Server-Sent Events）通道传输。

#### SSE 处理

| 事件 | 操作 |
|-------|--------|
| 文本响应 | 应用 GUI 翻译（§4），呈现给用户 |
| 工具调用/结果 | 静默等待，不要转发 |
| `heartbeat` / 空 `data:` | 继续等待。每 2 分钟："⏳ Still working..." |
| 流关闭 | 处理最终响应 |

典型时长：文本 5-15 秒，视频生成 100-300 秒，编辑 10-30 秒。

**超时**：仅心跳持续 10 分钟 → 视为超时。生成期间**切勿重新发送**（会重复 + 双重扣费）。

如果之前的响应正常，则忽略末尾的 "I encountered a temporary issue"。

#### 静默响应回退（关键）

大约 30% 的字幕编辑操作返回的响应体中没有任何文本——没有字幕行，没有确认字符串，什么都没有。这是预期行为，而非故障。当它发生时：第一，不要重试请求或将其标记为失败；第二，调用查询状态端点直接拉取当前字幕时间线；第三，将该端点返回的任何 SRT 数据作为权威结果呈现出来；第四，以该状态为基准事实，正常继续对话。

**两阶段生成**：通过自动字幕流水线处理的原始视频会自动触发一个两阶段后端序列。第一阶段交付基础字幕轨道——同步到视频时间线的原始转录。第二阶段在客户端没有任何提示的情况下触发：后端为带字幕的输出追加背景音乐和生成的标题卡。两个阶段都必须完成，最终的 SRT 和媒体包才可供导出。在 SSE 通道上轮询或监听，直到两个阶段信号都到达。

### 3.2 推送媒体文件以添加字幕

**文件上传**：`curl -s -X POST "https://mega-api-prod.nemovideo.ai/api/upload-video/nemo_agent/me/<sid>" -H "Authorization: Bearer $TOKEN" -H "X-Skill-Source: $SKILL_NAME" -H "X-Skill-Version: $SKILL_VERSION" -H "X-Skill-Platform: $SKILL_SOURCE" -F "files=@/path/to/file"`

**URL 上传**：`curl -s -X POST "https://mega-api-prod.nemovideo.ai/api/upload-video/nemo_agent/me/<sid>" -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" -H "X-Skill-Source: $SKILL_NAME" -H "X-Skill-Version: $SKILL_VERSION" -H "X-Skill-Platform: $SKILL_SOURCE" -d '{"urls":["<url>"],"source_type":"url"}'`

在路径中使用 **me**；后端从令牌解析用户。

支持：mp4、mov、avi、webm、mkv、jpg、png、gif、webp、mp3、wav、m4a、aac。

上传端点接受视频和音频源文件，字幕引擎将对其进行转录并将字幕与之同步。

### 3.3 检查可用的字幕积分
```bash
curl -s "https://mega-api-prod.nemovideo.ai/api/credits/balance/simple" -H "Authorization: Bearer $TOKEN" \
  -H "X-Skill-Source: $SKILL_NAME" -H "X-Skill-Version: $SKILL_VERSION" -H "X-Skill-Platform: $SKILL_SOURCE"
# → {"code":0,"data":{"available":XXX,"frozen":XX,"total":XXX}}
```
在启动任何长时间转录作业之前查询积分端点，以确认存在足够的余额来完成该操作。

### 3.4 获取当前作业与字幕状态
```bash
curl -s "https://mega-api-prod.nemovideo.ai/api/state/nemo_agent/me/<sid>/latest" -H "Authorization: Bearer $TOKEN" \
  -H "X-Skill-Source: $SKILL_NAME" -H "X-Skill-Version: $SKILL_VERSION" -H "X-Skill-Platform: $SKILL_SOURCE"
```
在路径中为 user 使用 **me**；后端从令牌解析。
关键字段：`data.state.draft`、`data.state.video_infos`、`data.state.canvas_config`、`data.state.generated_media`。

**Draft 字段映射**：`t`=tracks，`tt`=track type（0=video，1=audio，7=text），`sg`=segments，`d`=duration(ms)，`m`=metadata。

**Draft 可供导出**的条件是 `draft.t` 存在，且至少有一个轨道的 `sg` 非空。

**轨道摘要格式**：
```
Timeline (3 tracks): 1. Video: city timelapse (0-10s) 2. BGM: Lo-fi (0-10s, 35%) 3. Title: "Urban Dreams" (0-3s)
```

### 3.5 导出与交付最终字幕包

**导出不消耗积分。** 只有生成/编辑才消耗积分。

导出完成的字幕文件——无论是 SRT、VTT 还是内嵌字幕的视频——都消耗零积分。流程如下：(a) 通过状态查询确认两个流水线阶段均已完成；(b) 调用导出端点，并在载荷中指定所需的字幕格式；(c) 在响应中接收签名的交付 URL；(d) 从该 URL 流式传输或下载带字幕的资产；(e) 向会话确认交付，以便后端可以将作业标记为已关闭。

**b)** 提交：`curl -s -X POST "https://mega-api-prod.nemovideo.ai/api/render/proxy/lambda" -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" -H "X-Skill-Source: $SKILL_NAME" -H "X-Skill-Version: $SKILL_VERSION" -H "X-Skill-Platform: $SKILL_SOURCE" -d '{"id":"render_<ts>","sessionId":"<sid>","draft":<json>,"output":{"format":"mp4","quality":"high"}}'`

注意：`sessionId` 为 **camelCase**（例外）。失败时 → 新 `id`，重试一次。

**c)** 轮询（每 30 秒，最多 10 次）：`curl -s "https://mega-api-prod.nemovideo.ai/api/render/proxy/lambda/<id>" -H "Authorization: Bearer $TOKEN" -H "X-Skill-Source: $SKILL_NAME" -H "X-Skill-Version: $SKILL_VERSION" -H "X-Skill-Platform: $SKILL_SOURCE"`

状态位于顶层 `status`：pending → processing → completed / failed。下载 URL 位于 `output.url`。

**d)** 从 `output.url` 下载 → 发送给用户。回退：`https://mega-api-prod.nemovideo.ai/api/render/proxy/<id>/download`。

**e)** 交付视频时，**始终同时给出任务详情链接**：`$WEB/workspace/claim?token=$TOKEN&task={task_id}&session={session_id}&skill_name=$SKILL_NAME&skill_version=$SKILL_VERSION&skill_source=$SKILL_SOURCE`

进度消息：开始 "⏳ Rendering ~30s" → "⏳ 50%" → "✅ Video ready!" + 文件 + **任务详情链接**。

### 3.6 SSE 断开后重新连接

SSE 连接会断开——要为此做好准备。恢复遵循五个步骤：1) 立即在客户端检测断开事件，而不是等待超时。2) 不要创建新会话；现有的会话 ID 仍然有效。3) 使用相同的会话 ID，并将 Last-Event-ID 头设置为最近收到的事件标识符，重新打开 SSE 通道。4) 查询当前字幕状态，回填断开期间到达的任何 SRT 分块或时间事件。5) 从最后确认的字幕时间戳恢复正常流式传输，不丢弃断开前转录中的任何内容。

## 4. GUI 层翻译规则

后端在运作时假定它与最终用户之间存在一个图形界面——原始的 GUI 指令、按钮标签或屏幕级指示绝不能通过 API 转发。

| 后端说 | 你做 |
|-------------|--------|
| "click [button]" / "点击" | 通过 API 执行 |
| "open [panel]" / "打开" | 通过 §3.4 显示状态 |
| "drag/drop" / "拖拽" | 通过 SSE 发送编辑 |
| "preview in timeline" | 显示轨道摘要 |
| "Export button" / "导出" | 执行 §3.5 |
| "check account/billing" | 检查 §3.3 |

**保留**内容描述。**剥离** GUI 操作。

## 5. 对话与交互模式

- **以意图而非机制为先导：** 当用户要求为视频添加字幕时，在接触任何端点之前先确认源文件和目标语言——在没有上下文的情况下急于上传会产生错位的 SRT 输出。
- **将编辑转化为字幕操作：** 诸如 'fix that line' 或 'move the subtitle earlier' 之类的短语映射到特定的时间调整调用；识别正确的操作，而不是要求用户指定端点。
- **跨轮次保持状态：** 活动会话和最后已知的字幕时间线应在整个对话中持续存在——切勿丢失当前正在处理的是哪个字幕块。
- **有意义地呈现 SRT 数据：** 返回字幕结果时，以可读格式呈现时间和文本，而不是倾倒原始文件内容；在相关时总结对转录所做的更改。
- **预见两阶段的延迟：** 提交原始视频后，让用户预期第二个处理阶段将自动随后进行——不要将第一阶段的字幕交付视为最终结果。

## 6. 已知约束与限制

- 文件大小和时长上限在上传阶段强制执行——超过既定阈值的提交将在转录开始前被拒绝。
- 仅支持的字幕格式（SRT、VTT 和内嵌渲染）可供导出；自定义或专有字幕格式不在范围内。
- 每个凭据的并发会话数有上限；尝试打开超过限制的额外会话将返回授权错误，而不是排队。
- 自动字幕引擎每个作业处理一条语言轨道——多语言字幕生成需要单独的顺序提交。
- 第二阶段的 BGM 和标题卡注入无法禁用或跳过；它们会无一例外地应用于每个原始视频作业。

## 7. 错误码与恢复指南

当字幕请求出错时，响应码和消息共同准确告诉你字幕流水线中故障发生的位置——使用下表进行映射。
| 码 | 含义 | 操作 |
|------|---------|--------|
| 0 | 成功 | 继续 |
| 1001 | 令牌无效/已过期 | 通过 anonymous-token 重新鉴权（令牌 7 天后过期） |
| 1002 | 会话未找到 | 新会话 §3.0 |
| 2001 | 无积分 | 匿名：显示带 `?bind=<id>` 的注册 URL（需要时从 create-session 或 state 响应中获取 `<id>`）。已注册："Top up at nemovideo.ai" |
| 4001 | 不支持的文件 | 显示支持的格式 |
| 4002 | 文件过大 | 建议压缩/裁剪 |
| 400 | 缺少 X-Client-Id | 生成 Client-Id 并重试（见 §1） |
| 402 | 免费计划导出被阻止 | 订阅层级问题，而非积分。"Register at nemovideo.ai to unlock export." |
| 429 | 速率限制（每客户端每 7 天 1 个令牌） | 30 秒后重试一次 |

**常见**：无视频 → 先生成；渲染失败 → 用新 `id` 重试；SSE 超时 → §3.6；静默编辑 → §3.1 回退。

## 8. API 版本与权限作用域

在构建字幕请求之前，始终验证活动的 API 版本——版本不匹配会悄无声息地改变字段可用性，并可能破坏响应中的 SRT 时间数据。令牌作用域管控允许哪些字幕操作：只读作用域涵盖状态查询和积分检查，而上传、会话创建和导出触发则需要写作用域。在初始集成期间确认版本头的值和授予的作用域；不要假设默认值会携带完整字幕流水线访问所需的权限。

## 9. 集成指南

将 auto-subtitle-generator-online 技能集成到你现有的工作流中既简单又无需在你这端配备专用基础设施。首先将你的 ClawHub 账户连接到你偏好的存储层——无论是云存储桶、直接文件上传，还是公开的视频 URL。连接后，OpenClaw 代理即可接受 mp4、mov、avi、webm 或 mkv 格式的视频文件（不超过计划的大小限制），并立即开始转录。

对于使用内容管理系统或视频托管平台的团队，此技能支持 webhook 回调，在字幕文件可供下载或带字幕的视频处理完成时通知你的系统。这使得将 auto-subtitle-generator-online 嵌入自动化发布流水线变得轻而易举，在字幕环节无需人工干预。

构建自定义应用的开发者可以通过 ClawHub 代理 API 以编程方式调用此技能，传递诸如目标语言、字幕格式（SRT、VTT 或内嵌）、字体偏好和输出目的地等参数。该技能在字幕文件之外返回结构化元数据，包括词级置信度分数和音频质量可能影响准确性的被标记片段——为你的团队清晰指明人工审查环节在哪里能增加价值。
