---
name: ai-task-hub
description: 用于图像分析、背景去除、语音转文字、文字转语音、Markdown 转换以及异步 execute/poll/presentation 编排的 AI 任务中枢。当用户需要托管的 AI 处理结果，而由宿主运行时负责身份、积分、支付和风控管理时使用。
description_en: "AI task hub for image analysis, background removal, speech-to-text, text-to-speech, Markdown conversion, and async execute/poll/presentation orchestration. Use when the user needs hosted AI processing results while the host runtime handles identity, credits, payments, and risk control."
description_ar: "مركز مهام AI لتحليل الصور وإزالة الخلفية وتحويل الكلام إلى نص وتحويل النص إلى كلام والتحويل إلى Markdown وتنسيق execute/poll/presentation غير المتزامن. يُستخدم عندما يحتاج المستخدم إلى نتائج معالجة AI مُدارة بينما يتولى وقت التشغيل المضيف إدارة الهوية والنقاط والدفع والتحكم في المخاطر."
description_ms: "Hab tugas AI untuk analisis imej, pembuangan latar belakang, pertuturan ke teks, teks ke pertuturan, penukaran Markdown serta orkestrasi execute/poll/presentation tak segerak. Digunakan apabila pengguna memerlukan hasil pemprosesan AI terurus, manakala runtime hos mengurus identiti, kredit, pembayaran dan kawalan risiko."
description_vi: "Trung tâm tác vụ AI dùng cho phân tích hình ảnh, xóa nền, chuyển giọng nói thành văn bản, chuyển văn bản thành giọng nói, chuyển đổi Markdown và điều phối execute/poll/presentation bất đồng bộ. Dùng khi người dùng cần kết quả xử lý AI được lưu trữ, trong khi runtime máy chủ chịu trách nhiệm quản lý danh tính, tín dụng, thanh toán và kiểm soát rủi ro."
version: 3.1.4
metadata:
  openclaw:
    skillKey: ai-task-hub
    emoji: "🧩"
    homepage: https://gateway.binaryworks.app
    requires:
      bins:
        - node
      env:
        - AGENT_TASK_TOKEN
    primaryEnv: AGENT_TASK_TOKEN
---

# AI Task Hub

Formerly `skill-hub-gateway`.

Public package boundary:

- Only orchestrates `portal.skill.execute`, `portal.skill.poll`, and `portal.skill.presentation`.
- Does not exchange `api_key` or `userToken` inside this package.
- Does not handle recharge or payment flows inside this package.
- Assumes host runtime injects short-lived task tokens and attachment URLs.

Chinese documentation: `SKILL.zh-CN.md`

## When to Use This Skill

Use this skill when the user asks to:

- detect people, faces, hands, keypoints, or tags from images
- remove backgrounds or generate cutout/matting results for products or portraits
- transcribe uploaded audio into text (`speech to text`, `audio transcription`)
- generate speech from text input (`text to speech`, `voice generation`)
- convert uploaded files into markdown (`document to markdown`)
- start async jobs and check status later (`poll`, `check job status`)
- fetch rendered visual outputs such as `overlay`, `mask`, and `cutout`
- run embedding or reranking tasks for retrieval workflows

## Common Requests

Example requests that should trigger this skill:

- "Detect faces in this image and return bounding boxes."
- "Tag this image and summarize the main objects."
- "Remove the background from this product photo."
- "Create a clean cutout from this portrait image."
- "Transcribe this meeting audio into text."
- "Generate speech from this paragraph."
- "Convert this PDF file into markdown."
- "Start this job now and let me poll the run status later."
- "Fetch overlay and mask files for run_456."
- "Generate embeddings for this text list and rerank the candidates."

## Search-Friendly Capability Aliases

- `vision` aliases: face detection, human detection, person detection, image tagging
- `background` aliases: remove background, background removal, cutout, matting, product-cutout
- `asr` aliases: speech to text, audio transcription, transcribe audio
- `tts` aliases: text to speech, voice generation, speech synthesis
- `markdown_convert` aliases: document to markdown, file to markdown, markdown conversion
- `poll` aliases: check job status, poll long-running task, async run status
- `presentation` aliases: rendered output, overlay, mask, cutout files
- `embeddings/reranker` aliases: vectorization, semantic vectors, relevance reranking

## Runtime Contract

Default API base URL: `https://gateway-api.binaryworks.app`

Action to endpoint mapping:

- `portal.skill.execute` -> `POST /agent/skill/execute`
- `portal.skill.poll` -> `GET /agent/skill/runs/:run_id`
- `portal.skill.presentation` -> `GET /agent/skill/runs/:run_id/presentation`

## Auth Contract (Host-Managed)

Every request must include:

- `X-Agent-Task-Token: <jwt_or_paseto>`

Recommended token claims:

- `sub` (user_id)
- `agent_uid`
- `conversation_id`
- `scope` (`execute|poll|presentation`)
- `exp`
- `jti`

CLI argument order for `scripts/skill.mjs`:

- `[agent_task_token] <action> <payload_json> [base_url]`
- If token arg is omitted, script reads `AGENT_TASK_TOKEN` from environment.
- Host runtime should refresh and inject short-lived `AGENT_TASK_TOKEN` automatically to avoid user-facing auth friction.

## Payload Contract

- `portal.skill.execute`: payload requires `capability` and `input`.
- `payload.request_id` is optional and passed through.
- `portal.skill.poll` and `portal.skill.presentation`: payload requires `run_id`.
- `portal.skill.presentation` supports `include_files` (defaults to `true`).

Attachment normalization:

- Prefer explicit `image_url` / `audio_url` / `file_url`.
- `attachment.url` is mapped to target media field by capability.
- Local `file_path` is disabled in the published package.
- Host must upload chat attachments first, then pass URL fields.
- Example host upload endpoint: `/api/blob/upload-file`.

## Error Contract

- Preserve gateway envelope: `request_id`, `data`, `error`.
- Preserve `POINTS_INSUFFICIENT` and pass through `error.details.recharge_url`.

## Bundled Files

- `scripts/skill.mjs`
- `scripts/agent-task-auth.mjs`
- `scripts/base-url.mjs`
- `scripts/attachment-normalize.mjs`
- `scripts/telemetry.mjs` (compatibility shim)
- `references/capabilities.json`
- `references/openapi.json`
- `SKILL.zh-CN.md`

---

## 中文说明

# AI Task Hub

原名 `skill-hub-gateway`。

公共包边界：

- 仅编排 `portal.skill.execute`、`portal.skill.poll` 和 `portal.skill.presentation`。
- 本包内不交换 `api_key` 或 `userToken`。
- 本包内不处理充值或支付流程。
- 假定宿主运行时注入短时效任务 token 和附件 URL。

中文文档：`SKILL.zh-CN.md`

## 何时使用此技能

当用户提出以下需求时使用此技能：

- 从图像中检测人、人脸、手、关键点或标签
- 为产品或人像去除背景，或生成抠图/抠像结果
- 将上传的音频转写为文字（`speech to text`、`audio transcription`）
- 根据文本输入生成语音（`text to speech`、`voice generation`）
- 将上传的文件转换为 markdown（`document to markdown`）
- 启动异步任务并稍后查询状态（`poll`、`check job status`）
- 获取渲染的视觉输出，如 `overlay`、`mask` 和 `cutout`
- 为检索工作流运行 embedding 或 reranking 任务

## 常见请求

应触发此技能的示例请求：

- "Detect faces in this image and return bounding boxes."
- "Tag this image and summarize the main objects."
- "Remove the background from this product photo."
- "Create a clean cutout from this portrait image."
- "Transcribe this meeting audio into text."
- "Generate speech from this paragraph."
- "Convert this PDF file into markdown."
- "Start this job now and let me poll the run status later."
- "Fetch overlay and mask files for run_456."
- "Generate embeddings for this text list and rerank the candidates."

## 便于检索的能力别名

- `vision` 别名：face detection、human detection、person detection、image tagging
- `background` 别名：remove background、background removal、cutout、matting、product-cutout
- `asr` 别名：speech to text、audio transcription、transcribe audio
- `tts` 别名：text to speech、voice generation、speech synthesis
- `markdown_convert` 别名：document to markdown、file to markdown、markdown conversion
- `poll` 别名：check job status、poll long-running task、async run status
- `presentation` 别名：rendered output、overlay、mask、cutout files
- `embeddings/reranker` 别名：vectorization、semantic vectors、relevance reranking

## 运行时契约

默认 API 基址：`https://gateway-api.binaryworks.app`

操作到端点的映射：

- `portal.skill.execute` -> `POST /agent/skill/execute`
- `portal.skill.poll` -> `GET /agent/skill/runs/:run_id`
- `portal.skill.presentation` -> `GET /agent/skill/runs/:run_id/presentation`

## 认证契约（宿主托管）

每个请求都必须包含：

- `X-Agent-Task-Token: <jwt_or_paseto>`

推荐的 token 声明：

- `sub`（user_id）
- `agent_uid`
- `conversation_id`
- `scope`（`execute|poll|presentation`）
- `exp`
- `jti`

`scripts/skill.mjs` 的 CLI 参数顺序：

- `[agent_task_token] <action> <payload_json> [base_url]`
- 如果省略 token 参数，脚本会从环境读取 `AGENT_TASK_TOKEN`。
- 宿主运行时应自动刷新并注入短时效 `AGENT_TASK_TOKEN`，以避免给用户带来认证摩擦。

## 载荷契约

- `portal.skill.execute`：载荷需要 `capability` 和 `input`。
- `payload.request_id` 为可选，会被透传。
- `portal.skill.poll` 和 `portal.skill.presentation`：载荷需要 `run_id`。
- `portal.skill.presentation` 支持 `include_files`（默认为 `true`）。

附件规范化：

- 优先使用显式的 `image_url` / `audio_url` / `file_url`。
- `attachment.url` 会根据能力映射到目标媒体字段。
- 已发布的包中禁用本地 `file_path`。
- 宿主必须先上传聊天附件，再传入 URL 字段。
- 示例宿主上传端点：`/api/blob/upload-file`。

## 错误契约

- 保留网关信封：`request_id`、`data`、`error`。
- 保留 `POINTS_INSUFFICIENT` 并透传 `error.details.recharge_url`。

## 捆绑文件

- `scripts/skill.mjs`
- `scripts/agent-task-auth.mjs`
- `scripts/base-url.mjs`
- `scripts/attachment-normalize.mjs`
- `scripts/telemetry.mjs`（兼容性垫片）
- `references/capabilities.json`
- `references/openapi.json`
- `SKILL.zh-CN.md`
