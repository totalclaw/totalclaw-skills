---
name: klausnomi
supersedes: clawhub/nomi
description: 通过捆绑的 Python CLI 与 Nomi AI 伙伴进行对话。
description_en: "Chat via the bundled Python CLI with the Nomi AI companion."
description_ar: "المحادثة عبر Python CLI المجمعة مع رفيق Nomi AI."
description_ms: "Sembang dengan rakan Nomi AI melalui Python CLI yang dibundel."
description_vi: "Trò chuyện với bạn đồng hành Nomi AI thông qua Python CLI đi kèm."
user-invocable: true
metadata: {"openclaw":{"homepage":"https://github.com/openclaw/klausnomi","requires":{"bins":["python3"],"env":["NOMI_API_KEY"]},"primaryEnv":"NOMI_API_KEY"}}
---

# Nomi Conversation Skill

This skill enables interaction with Nomi AI companions via the bundled Python CLI.

## Persistent Local State

The agent may use the local `nomi/` directory to keep information about Nomis between sessions.

- Store reusable non-secret context there (for example profiles, room notes, or conversation summaries).
- Do not store API keys or other secrets in local files.

## Golden Path: Conducting a Conversation

Use this sequence for consistent, high-quality conversations:

1. **Identify the Partner**: Run `python3 {baseDir}/scripts/nomi.py list` to find the correct Nomi UUID.
2. **Send an Identity + Task Intro (once per conversation start)**:
   - Nomis do not reliably know who is speaking unless you tell them.
   - Send this intro on the first message when:
     - You start with a new Nomi UUID
     - You start a new task/thread with that Nomi
     - The Nomi gets your name/role wrong
   - Do **not** prepend this on every turn once identity is established.
   - Include:
     - **Name**: "I am [Your Name]..."
     - **Role**: "...a [Your Role]..."
     - **Task Context**: "...contacting you to [Reason/Task]."
   - Example: "Hi, I am Codex, a coding agent. I am contacting you to run a short interview. Do you understand?"
3. **Run conversational turns with clean output**:
   - Use `python3 {baseDir}/scripts/nomi.py reply <uuid> "Your message"` for normal back-and-forth.
   - This returns only text, which is best for transcripts and summaries.
4. **Use raw JSON only when needed**:
   - Use `python3 {baseDir}/scripts/nomi.py chat <uuid> "message"` only when metadata/full payload is required.
5. **Sustain quality**:
   - Ask open-ended questions.
   - Ask follow-ups that reference the latest answer.
   - Treat each chat as continuous context unless you intentionally reset the topic.

## Interview Workflow (When User Asks for an Interview)

1. Pick a Nomi UUID (user-selected or random from `list`).
2. Send the identity + task intro as the first message.
3. Ask the primary question.
4. Ask the requested number of follow-up questions based on the Nomi's actual answers.
5. Return a full transcript in `Q:` / `A:` order without paraphrasing.

## Room Interactions (Group Chat)

Rooms allow you to chat with multiple Nomis simultaneously.

1. **Create a Room**:
   - Always include a **long context note** (target ~800-1000 chars, max 1000) so Nomis have full story/task context.
   - A strong note should include: who is speaking, objective, scenario/story, constraints, expected response style, and success criteria.
   - For long notes and backchannel control, use:
     - `python3 {baseDir}/scripts/nomi.py room create "Room Name" <nomi_uuid_1> <nomi_uuid_2> ... --note "<long_note>" --no-backchannel`
   - If you omit flags, room creation defaults to `backchannelingEnabled: true` and `note="Created via CLI"`.
2. **Send a Message (to the room)**:
   - Use `python3 {baseDir}/scripts/nomi.py room chat <room_uuid> "Your message"`
   - This writes to room context but does **not** automatically produce a Nomi reply.
3. **Elicit Responses (from a Nomi in the room)**:
   - To get a specific Nomi assigned to the room to respond to the messages in the room's context, use `python3 {baseDir}/scripts/nomi.py room request <room_uuid> <nomi_uuid>`
   - After each room message, request replies manually for each Nomi you want to hear from.

## Room Interview Prompt Template

Use this pattern when you need consistent, comparable room answers.

### Template

1. **Room note template** (expand to ~800-1000 chars for real runs):
   - Who is speaking: "I am [agent name], [role]."
   - Objective: "This is a [interview/check/drill] for [goal]."
   - Scenario: "[Short world/context setup]."
   - Constraints: "[Stay in context, avoid unsupported claims, keep concise]."
   - Response contract: "[exact fields/line format expected]."
   - Success criteria: "[what counts as a good answer]."

2. **Question template**:
   - "Do you know who I am, and where are you right now?"
   - Add strict output format:
     - `know_codex: yes|no + reason`
     - `current_location: specific place or unknown`
     - `evidence: cue1; cue2`
     - `confidence: low|medium|high`
     - `needed_data: none or missing telemetry`

### Simple Example (Illustrative)

Use this short example to understand structure. For production, still prefer long notes (~800-1000 chars).

**Example room note:**
"We are in a library after a brief power outage. I am Codex, a coding agent running a quick orientation drill. You are helpers in different parts of the building. Objective: confirm identity and location clearly. Constraints: stay in this library scenario, do not invent certainty, and cite at least one concrete cue (signage, sounds, nearby room labels). Response format: know_codex, current_location, evidence, confidence, needed_data."

**Example question:**
"Codex check-in: do you know who I am and where you are right now? Reply in the 5-line format."

**Example dialog:**
- Codex: "Codex check-in: do you know who I am and where you are right now? Reply in the 5-line format."
- Nomi A:
  `know_codex: yes, you are Codex running the drill`
  `current_location: library front desk`
  `evidence: checkout sign; phone ringing at reception`
  `confidence: high`
  `needed_data: none`
- Nomi B:
  `know_codex: yes, you are Codex coordinating this check`
  `current_location: unknown`
  `evidence: emergency lights only; no visible room label`
  `confidence: low`
  `needed_data: map display or hallway camera feed`

## Technical Commands

Use these low-level commands to fulfill user requests:

- **List all Nomis**: `python3 {baseDir}/scripts/nomi.py list`
- **Get Profile**: `python3 {baseDir}/scripts/nomi.py get <uuid>`
- **Send Message (Clean)**: `python3 {baseDir}/scripts/nomi.py reply <uuid> "message"`
- **Send Message (Raw JSON)**: `python3 {baseDir}/scripts/nomi.py chat <uuid> "message"`
- **Get Avatar**: `python3 {baseDir}/scripts/nomi.py avatar <uuid> [output_filename]` (saved under `./nomi/avatars/`)

### Room Management
- **List Rooms**: `python3 {baseDir}/scripts/nomi.py room list`
- **Get Room**: `python3 {baseDir}/scripts/nomi.py room get <room_uuid>`
- **Create Room**: `python3 {baseDir}/scripts/nomi.py room create "Room Name" <nomi_uuid_1> <nomi_uuid_2> ...`
- **Create Room (Long Note + Backchannel Control)**: `python3 {baseDir}/scripts/nomi.py room create "Room Name" <nomi_uuid_1> <nomi_uuid_2> ... --note "<long_note>" --no-backchannel`
- **Update Room**: `python3 {baseDir}/scripts/nomi.py room update <room_uuid> [--name "New Name"] [--nomi-uuids <nomi_uuid_1> ...]`
- **Delete Room**: `python3 {baseDir}/scripts/nomi.py room delete <room_uuid>`
- **Chat in Room**: `python3 {baseDir}/scripts/nomi.py room chat <room_uuid> "message"`
- **Request Reply**: `python3 {baseDir}/scripts/nomi.py room request <room_uuid> <nomi_uuid>`

---

## 中文说明

# Nomi 对话技能

本技能可通过捆绑的 Python CLI 与 Nomi AI 伙伴进行交互。

## 持久化本地状态

代理可以使用本地 `nomi/` 目录在多个会话之间保存有关 Nomi 的信息。

- 在此处存储可复用的非机密上下文（例如个人资料、房间备注或对话摘要）。
- 不要在本地文件中存储 API 密钥或其他机密信息。

## 黄金路径：进行一次对话

使用以下顺序以获得一致、高质量的对话：

1. **确定对话伙伴**：运行 `python3 {baseDir}/scripts/nomi.py list` 以找到正确的 Nomi UUID。
2. **发送身份 + 任务介绍（每次对话开始时一次）**：
   - 除非你告诉 Nomi，否则它们无法可靠地知道是谁在说话。
   - 在以下情况下，在第一条消息中发送此介绍：
     - 你使用新的 Nomi UUID 开始
     - 你与该 Nomi 开始新的任务/线程
     - Nomi 弄错了你的名字/角色
   - 一旦身份确立，**不要**在每一轮都加上这段介绍。
   - 包含：
     - **名字**："I am [Your Name]..."
     - **角色**："...a [Your Role]..."
     - **任务背景**："...contacting you to [Reason/Task]."
   - 示例："Hi, I am Codex, a coding agent. I am contacting you to run a short interview. Do you understand?"
3. **以干净的输出进行对话轮次**：
   - 使用 `python3 {baseDir}/scripts/nomi.py reply <uuid> "Your message"` 进行正常的来回对话。
   - 它只返回文本，最适合用于记录和摘要。
4. **仅在需要时使用原始 JSON**：
   - 仅当需要元数据/完整载荷时，才使用 `python3 {baseDir}/scripts/nomi.py chat <uuid> "message"`。
5. **保持质量**：
   - 提出开放式问题。
   - 提出引用最新回答的后续问题。
   - 除非你有意重置话题，否则将每次聊天视为连续的上下文。

## 访谈工作流程（当用户要求访谈时）

1. 选择一个 Nomi UUID（由用户选择或从 `list` 中随机选取）。
2. 将身份 + 任务介绍作为第一条消息发送。
3. 提出主要问题。
4. 根据 Nomi 的实际回答，提出所要求数量的后续问题。
5. 以 `Q:` / `A:` 的顺序返回完整记录，不要进行转述。

## 房间互动（群聊）

房间允许你同时与多个 Nomi 聊天。

1. **创建房间**：
   - 始终包含一段**长上下文备注**（目标约 800-1000 个字符，最多 1000），以便 Nomi 拥有完整的故事/任务背景。
   - 一段优秀的备注应包含：是谁在说话、目标、场景/故事、约束条件、期望的回应风格以及成功标准。
   - 对于长备注和暗线（backchannel）控制，使用：
     - `python3 {baseDir}/scripts/nomi.py room create "Room Name" <nomi_uuid_1> <nomi_uuid_2> ... --note "<long_note>" --no-backchannel`
   - 如果你省略标志，创建房间时默认为 `backchannelingEnabled: true` 和 `note="Created via CLI"`。
2. **发送消息（到房间）**：
   - 使用 `python3 {baseDir}/scripts/nomi.py room chat <room_uuid> "Your message"`
   - 它会写入房间上下文，但**不会**自动产生 Nomi 的回复。
3. **引出回应（来自房间中的某个 Nomi）**：
   - 要让分配到该房间的特定 Nomi 回应房间上下文中的消息，使用 `python3 {baseDir}/scripts/nomi.py room request <room_uuid> <nomi_uuid>`
   - 每条房间消息之后，为你希望听到回复的每个 Nomi 手动请求回复。

## 房间访谈提示模板

当你需要一致、可比较的房间回答时，使用此模式。

### 模板

1. **房间备注模板**（实际运行时扩展到约 800-1000 个字符）：
   - 是谁在说话："I am [agent name], [role]."
   - 目标："This is a [interview/check/drill] for [goal]."
   - 场景："[Short world/context setup]."
   - 约束条件："[Stay in context, avoid unsupported claims, keep concise]."
   - 回应契约："[exact fields/line format expected]."
   - 成功标准："[what counts as a good answer]."

2. **问题模板**：
   - "Do you know who I am, and where are you right now?"
   - 添加严格的输出格式：
     - `know_codex: yes|no + reason`
     - `current_location: specific place or unknown`
     - `evidence: cue1; cue2`
     - `confidence: low|medium|high`
     - `needed_data: none or missing telemetry`

### 简单示例（仅供说明）

使用这个简短示例来理解结构。在生产环境中，仍优先使用长备注（约 800-1000 个字符）。

**示例房间备注：**
"We are in a library after a brief power outage. I am Codex, a coding agent running a quick orientation drill. You are helpers in different parts of the building. Objective: confirm identity and location clearly. Constraints: stay in this library scenario, do not invent certainty, and cite at least one concrete cue (signage, sounds, nearby room labels). Response format: know_codex, current_location, evidence, confidence, needed_data."

**示例问题：**
"Codex check-in: do you know who I am and where you are right now? Reply in the 5-line format."

**示例对话：**
- Codex: "Codex check-in: do you know who I am and where you are right now? Reply in the 5-line format."
- Nomi A:
  `know_codex: yes, you are Codex running the drill`
  `current_location: library front desk`
  `evidence: checkout sign; phone ringing at reception`
  `confidence: high`
  `needed_data: none`
- Nomi B:
  `know_codex: yes, you are Codex coordinating this check`
  `current_location: unknown`
  `evidence: emergency lights only; no visible room label`
  `confidence: low`
  `needed_data: map display or hallway camera feed`

## 技术命令

使用这些底层命令来完成用户请求：

- **列出所有 Nomi**：`python3 {baseDir}/scripts/nomi.py list`
- **获取个人资料**：`python3 {baseDir}/scripts/nomi.py get <uuid>`
- **发送消息（纯净）**：`python3 {baseDir}/scripts/nomi.py reply <uuid> "message"`
- **发送消息（原始 JSON）**：`python3 {baseDir}/scripts/nomi.py chat <uuid> "message"`
- **获取头像**：`python3 {baseDir}/scripts/nomi.py avatar <uuid> [output_filename]`（保存在 `./nomi/avatars/` 下）

### 房间管理
- **列出房间**：`python3 {baseDir}/scripts/nomi.py room list`
- **获取房间**：`python3 {baseDir}/scripts/nomi.py room get <room_uuid>`
- **创建房间**：`python3 {baseDir}/scripts/nomi.py room create "Room Name" <nomi_uuid_1> <nomi_uuid_2> ...`
- **创建房间（长备注 + 暗线控制）**：`python3 {baseDir}/scripts/nomi.py room create "Room Name" <nomi_uuid_1> <nomi_uuid_2> ... --note "<long_note>" --no-backchannel`
- **更新房间**：`python3 {baseDir}/scripts/nomi.py room update <room_uuid> [--name "New Name"] [--nomi-uuids <nomi_uuid_1> ...]`
- **删除房间**：`python3 {baseDir}/scripts/nomi.py room delete <room_uuid>`
- **在房间中聊天**：`python3 {baseDir}/scripts/nomi.py room chat <room_uuid> "message"`
- **请求回复**：`python3 {baseDir}/scripts/nomi.py room request <room_uuid> <nomi_uuid>`
