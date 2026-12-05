---
name: create-agent-with-telegram-group
description: |
  创建一个新的 OpenClaw 代理并将其绑定到工作区 ~/claw-<agent-name> 的专用 Telegram 组。当用户请求一代理一组设置、Telegram 组绑定或可重复代理配置时使用。始终询问要使用哪种模型，询问基本的初始化选择（USER.md/IDENTITY.md/SOUL.md），并将群组回复模式设置为“无需提及”。在任何高权限操作之前都需要明确的用户确认：修改 openclaw.json、触发浏览器自动化或重新启动网关。
description_en: >-
  Create a new OpenClaw agent and bind it to a dedicated Telegram group in the workspace ~/claw-<agent-name>. Use when the user requests a one-agent-one-group setup, Telegram group binding, or a repeatable agent configuration. Always ask which model to use, ask the basic initialization choices (USER.md/IDENTITY.md/SOUL.md), and set the group reply mode to "no mention required". Require explicit user confirmation before any high-privilege operation: modifying openclaw.json, triggering browser automation, or restarting the gateway.
description_ar: >-
  أنشئ وكيل OpenClaw جديدًا واربطه بمجموعة Telegram مخصصة لمساحة العمل ~/claw-<agent-name>. استخدمه عندما يطلب المستخدم إعداد وكيل واحد لكل مجموعة، أو ربط مجموعة Telegram، أو تهيئة وكيل قابلة للتكرار. اسأل دائمًا عن النموذج المطلوب، واسأل عن خيارات التهيئة الأساسية (USER.md/IDENTITY.md/SOUL.md)، واضبط وضع ردود المجموعة على "بدون ذكر". يتطلب تأكيدًا صريحًا من المستخدم قبل أي عملية عالية الصلاحية: تعديل openclaw.json، أو تشغيل أتمتة المتصفح، أو إعادة تشغيل البوابة.
description_ms: >-
  Cipta ejen OpenClaw baharu dan ikatkannya pada kumpulan Telegram khusus di ~/claw-<agent-name>. Gunakan apabila pengguna meminta Tetapan satu ejen satu kumpulan, ikatan kumpulan Telegram atau konfigurasi ejen boleh ulang. Sentiasa tanya model mana yang hendak digunakan, tanya pilihan permulaan asas (USER.md/IDENTITY.md/SOUL.md), dan tetapkan mod balasan kumpulan Tetapan kepada "tanpa sebutan". Perlu pengesahan pengguna yang jelas sebelum sebarang operasi berkeistimewaan tinggi: mengubah openclaw.json, mencetuskan automasi pelayar atau memulakan semula gateway.
description_vi: >-
  Tạo một tác nhân OpenClaw mới và liên kết nó với nhóm Telegram chuyên dụng tại ~/claw-<agent-name>. Sử dụng khi người dùng yêu cầu một tác nhân một nhóm Cài đặt, liên kết nhóm Telegram hoặc cấu hình tác nhân có thể lặp lại. Luôn hỏi mô hình nào sẽ dùng, hỏi các lựa chọn khởi tạo cơ bản (USER.md/IDENTITY.md/SOUL.md), và đặt chế độ trả lời nhóm Cài đặt thành "không cần đề cập". Cần xác nhận rõ ràng của người dùng trước bất kỳ thao tác quyền cao nào: sửa openclaw.json, kích hoạt tự động hóa trình duyệt hoặc khởi động lại cổng.

---

# Agent Create + Dedicated Telegram Group

Create one dedicated Telegram group per agent, bind the agent to that group, and set an isolated workspace path.

## Script-first Rule

Prefer bundled scripts for deterministic steps (more stable + lower token cost). Only do manual JSON editing when scripts cannot cover a special case.

Use:
- `scripts/provision_config.py` for agent/config/binding/no-mention setup (with automatic backup of `openclaw.json`)
- `scripts/init_workspace.py` for `USER.md` / `IDENTITY.md` / `SOUL.md` initialization

## Access Scope

This skill accesses the following files on the host:
- `~/.openclaw/openclaw.json` — read (model discovery) and write (agent binding)
- `~/.openclaw/cron/jobs.json` — read-only (for job listing if needed)
- `~/claw-<agent-name>/` — workspace directory created by script
- `~/.openclaw/agents/<agent-id>/agent/` — directory created (no auth files copied)

## Config Safety

- `scripts/provision_config.py` reads and writes `~/.openclaw/openclaw.json`.
- By default it creates a backup file: `~/.openclaw/openclaw.json.bak.<timestamp>`.
- It updates only:
  - `agents.list` (add/update target agent) — does NOT copy auth credentials
  - `bindings` (add target telegram group binding)
  - `channels.telegram.groups.<chat_id>.requireMention=false`
  - `gateway.reload.mode` only if missing (sets default `hybrid`)
- The skill does NOT propagate API keys or auth tokens between agents.
- Gateway-level auth is inherited automatically; do not manually copy auth files.

## Inputs

Collect (before executing):
- `agent_name` (required)
- `model` (required): ask user explicitly which model to use; model options must be read live from the user’s `~/.openclaw/openclaw.json` (do not hardcode examples)
- Optional `telegram_group_title` override (custom group name)
- Initialization preferences (required ask):
  - whether to create/update `USER.md`
  - whether to create/update `IDENTITY.md`
  - whether to create/update `SOUL.md`
- If initialization is enabled, collect content fields before writing files:
  - `USER.md`: user name / preferred call name / language / goals / notes
  - `IDENTITY.md`: agent display name / vibe / emoji (optional)
  - `SOUL.md`: role/mission / tone / constraints (short bullet points)

Normalize `agent_name`:
- Keep lowercase letters, digits, and hyphens only.
- Replace spaces/underscores with `-`.
- Use this value in paths and IDs.

Telegram group title rule:
- If user provides `telegram_group_title`, use it directly.
- If not provided, generate default title from agent name in PascalCase.
  - Example: `test-skill` -> `TestSkill`, `bilingual-agent` -> `BilingualAgent`.

## Workflow

1. Read available models from `~/.openclaw/openclaw.json` first, then confirm inputs with user (agent name, model, init-file preferences, optional telegram group title).
2. Build workspace path as `~/claw-<agent-name>` and create it if missing.
3. Resolve group title:
   - custom `telegram_group_title` if provided
   - otherwise PascalCase(agent_name)
4. Create and bind Telegram group (use resolved group title):
   - use browser automation/user-account flow (Telegram bot API cannot reliably create groups)
   - **CONFIRM with user before triggering browser automation** (explicit yes/no required)
   - if browser automation is unavailable, request the minimal manual steps and resume
5. Create/update OpenClaw config via script (preferred):
   - **CONFIRM with user before modifying openclaw.json** (explicit yes/no required)
   - `python3 scripts/provision_config.py --agent-name <agent_name> --model <model> --chat-id <chat_id>`
   - this sets: agent entry, workspace, binding, and `requireMention=false`
6. Apply config and activate it:
   - if hot reload is enabled, verify reload logs show applied changes
   - if reload is off or not applied, **CONFIRM with user before restarting gateway** (explicit yes/no required)
   - restart gateway only after user approval
7. Bootstrap agent runtime files (required for first-run stability):
   - ensure `~/.openclaw/agents/<agent-id>/agent` exists
   - do NOT copy any auth files from other agents (this prevents credential/API key propagation)
   - new agents inherit authentication from the gateway's shared auth context automatically
   - do NOT manually copy or create auth-profiles.json, auth.json, or models.json
8. If initialization is requested, ask user for file content fields first, then write files:
   - collect required values for `USER.md` / `IDENTITY.md` / `SOUL.md`
   - then run: `python3 scripts/init_workspace.py --workspace <workspace> --agent-name <agent_name> [--with-user] [--with-identity] [--with-soul]`
   - if user provided custom text, apply it after script initialization (overwrite placeholders)
9. Ensure routing validity for current schema (no invalid allowFrom entries for groups).
10. Post-provision verification:
   - send a test message in group and ask user to send `ping`
   - confirm agent responds without `@mention`
11. Return completion summary with:
   - agent name
   - model
   - workspace path
   - group title
   - chat_id
   - no-mention reply mode (`enabled`/`disabled`)
   - status and next step (if any)

## Telegram Automation Rules

- Group creation/deletion and member operations should use browser automation (user-account flow).
- For browser flow, prefer Chrome relay profile for existing logged-in Telegram sessions.
- If no connected Chrome tab is available, ask user to attach once, then continue.
- If Telegram shows confirmation/captcha that cannot be automated, request one manual click, then resume.

## OpenClaw Command Discovery

Do not invent OpenClaw commands.

When agent create/update command syntax is unknown:
1. Run `openclaw help`.
2. If needed, run `openclaw <subcommand> --help` for the relevant subcommand.
3. Use only discovered command forms.

## Idempotency

- If `~/claw-<agent-name>` already exists, reuse it.
- If a same-name group already exists, confirm whether to reuse or create a fresh one.
- If agent already exists, update model/binding/workdir instead of duplicating.

## Reliability Checks (must do)

- Verify `requireMention=false` for the bound group.
- Verify gateway config actually applied:
  - check reload mode/status logs (`config hot reload applied`, `restarting telegram channel`)
  - if reload is `off` or not applied, restart gateway and re-check logs.
- Send one bot-originated test message to the new group, then require one live user `ping`.
- Verify agent replies without `@mention`.
- Do not claim success before `ping -> pong` verification passes.

## Failure Handling

If group creation succeeds but binding fails:
- Keep created group.
- Report exact failed step.
- Provide one-command resume instruction for the next run.

If chat_id cannot be resolved automatically:
- Report that as a partial success.
- Provide the shortest fallback step to fetch chat_id, then continue binding.

## Output Template

Return concise status:

- `agent`: <agent-name>
- `model`: <selected-model>
- `workspace`: `~/claw-<agent-name>`
- `telegram_group`: <title>
- `chat_id`: <id or PENDING>
- `binding`: <done|pending>
- `reply_without_mention`: <enabled|disabled>
- `initialized_files`: <USER.md, IDENTITY.md, SOUL.md or subset>
- `verification`: <passed|failed>
- `next_step`: <none or exact minimal action>

---

## 中文说明

# 代理创建 + 专用 Telegram 组

为每个代理创建一个专用的 Telegram 组，将代理绑定到该组，并设置隔离的工作区路径。

## 脚本优先规则

对于确定性步骤，优先使用捆绑的脚本（更稳定 + 更低 token 成本）。仅在脚本无法覆盖特殊情况时才手动编辑 JSON。

使用：
- `scripts/provision_config.py` 用于代理/配置/绑定/无需提及的设置（自动备份 `openclaw.json`）
- `scripts/init_workspace.py` 用于 `USER.md` / `IDENTITY.md` / `SOUL.md` 初始化

## 访问范围

此技能访问主机上的以下文件：
- `~/.openclaw/openclaw.json` — 读取（模型发现）和写入（代理绑定）
- `~/.openclaw/cron/jobs.json` — 只读（如需列出任务）
- `~/claw-<agent-name>/` — 由脚本创建的工作区目录
- `~/.openclaw/agents/<agent-id>/agent/` — 创建的目录（不复制任何认证文件）

## 配置安全

- `scripts/provision_config.py` 读取并写入 `~/.openclaw/openclaw.json`。
- 默认情况下，它会创建一个备份文件：`~/.openclaw/openclaw.json.bak.<timestamp>`。
- 它仅更新：
  - `agents.list`（添加/更新目标代理）— 不复制认证凭据
  - `bindings`（添加目标 telegram 组绑定）
  - `channels.telegram.groups.<chat_id>.requireMention=false`
  - `gateway.reload.mode` 仅在缺失时（设置默认值 `hybrid`）
- 此技能不会在代理之间传播 API 密钥或认证令牌。
- 网关级认证自动继承；不要手动复制认证文件。

## 输入

收集（执行前）：
- `agent_name`（必填）
- `model`（必填）：明确询问用户使用哪个模型；模型选项必须从用户的 `~/.openclaw/openclaw.json` 实时读取（不要硬编码示例）
- 可选的 `telegram_group_title` 覆盖（自定义组名）
- 初始化偏好（必须询问）：
  - 是否创建/更新 `USER.md`
  - 是否创建/更新 `IDENTITY.md`
  - 是否创建/更新 `SOUL.md`
- 如果启用初始化，在写入文件前收集内容字段：
  - `USER.md`：用户名 / 首选称呼名 / 语言 / 目标 / 备注
  - `IDENTITY.md`：代理显示名 / 风格 / emoji（可选）
  - `SOUL.md`：角色/使命 / 语气 / 约束（简短要点）

规范化 `agent_name`：
- 仅保留小写字母、数字和连字符。
- 将空格/下划线替换为 `-`。
- 在路径和 ID 中使用此值。

Telegram 组标题规则：
- 如果用户提供 `telegram_group_title`，直接使用。
- 如果未提供，从代理名称以 PascalCase 生成默认标题。
  - 示例：`test-skill` -> `TestSkill`，`bilingual-agent` -> `BilingualAgent`。

## 工作流

1. 先从 `~/.openclaw/openclaw.json` 读取可用模型，然后与用户确认输入（代理名称、模型、初始化文件偏好、可选 telegram 组标题）。
2. 将工作区路径构建为 `~/claw-<agent-name>` 并在缺失时创建。
3. 解析组标题：
   - 若提供则使用自定义 `telegram_group_title`
   - 否则使用 PascalCase(agent_name)
4. 创建并绑定 Telegram 组（使用解析出的组标题）：
   - 使用浏览器自动化/用户账户流程（Telegram bot API 无法可靠创建组）
   - **触发浏览器自动化前与用户确认**（需明确的是/否）
   - 如果浏览器自动化不可用，请求最少的手动步骤后恢复
5. 通过脚本创建/更新 OpenClaw 配置（优先）：
   - **修改 openclaw.json 前与用户确认**（需明确的是/否）
   - `python3 scripts/provision_config.py --agent-name <agent_name> --model <model> --chat-id <chat_id>`
   - 这会设置：代理条目、工作区、绑定以及 `requireMention=false`
6. 应用配置并激活：
   - 如果启用热重载，验证重载日志显示已应用的更改
   - 如果重载关闭或未应用，**重启网关前与用户确认**（需明确的是/否）
   - 仅在用户批准后重启网关
7. 引导代理运行时文件（首次运行稳定性所需）：
   - 确保 `~/.openclaw/agents/<agent-id>/agent` 存在
   - 不要从其他代理复制任何认证文件（这可防止凭据/API 密钥传播）
   - 新代理自动从网关的共享认证上下文继承认证
   - 不要手动复制或创建 auth-profiles.json、auth.json 或 models.json
8. 如果请求初始化，先向用户询问文件内容字段，然后写入文件：
   - 收集 `USER.md` / `IDENTITY.md` / `SOUL.md` 的必需值
   - 然后运行：`python3 scripts/init_workspace.py --workspace <workspace> --agent-name <agent_name> [--with-user] [--with-identity] [--with-soul]`
   - 如果用户提供了自定义文本，在脚本初始化后应用（覆盖占位符）
9. 确保当前架构的路由有效性（组没有无效的 allowFrom 条目）。
10. 配置后验证：
   - 在组中发送测试消息并请用户发送 `ping`
   - 确认代理无需 `@mention` 即可响应
11. 返回完成摘要，包含：
   - 代理名称
   - 模型
   - 工作区路径
   - 组标题
   - chat_id
   - 无需提及回复模式（`enabled`/`disabled`）
   - 状态和下一步（如有）

## Telegram 自动化规则

- 组的创建/删除和成员操作应使用浏览器自动化（用户账户流程）。
- 对于浏览器流程，优先使用 Chrome relay 配置以利用现有已登录的 Telegram 会话。
- 如果没有可用的已连接 Chrome 标签页，请用户连接一次，然后继续。
- 如果 Telegram 显示无法自动化的确认/验证码，请求一次手动点击，然后恢复。

## OpenClaw 命令发现

不要臆造 OpenClaw 命令。

当代理创建/更新命令语法未知时：
1. 运行 `openclaw help`。
2. 如有需要，针对相关子命令运行 `openclaw <subcommand> --help`。
3. 仅使用发现的命令形式。

## 幂等性

- 如果 `~/claw-<agent-name>` 已存在，则复用它。
- 如果同名组已存在，确认是复用还是新建一个。
- 如果代理已存在，更新模型/绑定/工作目录而非重复创建。

## 可靠性检查（必须做）

- 验证绑定组的 `requireMention=false`。
- 验证网关配置确实已应用：
  - 检查重载模式/状态日志（`config hot reload applied`、`restarting telegram channel`）
  - 如果重载为 `off` 或未应用，重启网关并重新检查日志。
- 向新组发送一条由 bot 发起的测试消息，然后要求一次实时用户 `ping`。
- 验证代理无需 `@mention` 即可回复。
- 在 `ping -> pong` 验证通过之前不要声称成功。

## 失败处理

如果组创建成功但绑定失败：
- 保留已创建的组。
- 报告确切的失败步骤。
- 为下次运行提供一条单命令恢复指令。

如果无法自动解析 chat_id：
- 将其报告为部分成功。
- 提供获取 chat_id 的最短回退步骤，然后继续绑定。

## 输出模板

返回简洁状态：

- `agent`: <agent-name>
- `model`: <selected-model>
- `workspace`: `~/claw-<agent-name>`
- `telegram_group`: <title>
- `chat_id`: <id or PENDING>
- `binding`: <done|pending>
- `reply_without_mention`: <enabled|disabled>
- `initialized_files`: <USER.md, IDENTITY.md, SOUL.md or subset>
- `verification`: <passed|failed>
- `next_step`: <none or exact minimal action>
