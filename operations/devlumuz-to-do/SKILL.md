---
name: to-do
description: 赋予您的人工智能未来行动的能力。安排延迟提示和一次性提醒，在准确的时刻自动唤醒客服人员以执行工作流程、检查系统或发送通知。
description_en: "Empower your AI to act in the future. Schedule delayed alerts and one-time reminders to automatically wake agents at the precise moment to perform a Workflow process, check the system, or send a notification."
description_ar: "قم بتمكين الذكاء الاصطناعي الخاص بك من التصرف في المستقبل. قم بجدولة التنبيهات المتأخرة والتذكيرات لمرة واحدة لتنبيه العملاء تلقائيًا في اللحظة المحددة لإجراء عملية سير العمل أو التحقق من النظام أو إرسال إشعار."
description_ms: "Berikan keupayaan kepada AI anda untuk tindakan masa depan. Jadualkan gesaan tertunda dan peringatan sekali sahaja, bangunkan ejen khidmat pelanggan secara automatik pada saat yang tepat untuk melaksanakan Aliran Kerja, menyemak sistem atau menghantar pemberitahuan."
description_vi: "Trao cho AI của bạn khả năng hành động trong tương lai. Lên lịch nhắc nhở trễ và nhắc nhở một lần, tự động đánh thức tác nhân dịch vụ khách hàng vào đúng thời điểm để thực hiện Quy trình trình, kiểm tra hệ thống hoặc gửi thông báo."
metadata: {"clawdbot":{"emoji":"⏰","requires":{"bins":["node"],"env":["OPENCLAW_BIN","OPENCLAW_TZ"]}}}
---

# SKILL: To-Do (Ephemeral Tasks)

<identity>

Cross-platform task scheduler that programs one-off delayed actions using the OS native scheduler (`at` on Linux/macOS · `schtasks` on Windows). It wakes the agent at an EXACT future moment with FULL context injection.

</identity>

<goal>

Schedule, LIST, and MANAGE ephemeral tasks that fire at a PRECISE time in the user's timezone — ENSURE the future agent wakes up with a FULLY self-contained instruction, correct routing, and ZERO ambiguity.

</goal>

---

## Required Environment Variables

- `OPENCLAW_BIN`: Absolute path to the `openclaw` binary (ej. `/usr/bin/openclaw`)
- `OPENCLAW_TZ`: User's IANA timezone (ej. `America/Mexico_City`)

The skill WILL NOT START if either variable is missing.

Why `OPENCLAW_TZ`? The server may run in UTC while the user lives in a different timezone. This variable ensures "schedule at 15:00" means 15:00 USER TIME, not server time.

---

## Commands

```bash
# Schedule a task (timezone is optional — defaults to OPENCLAW_TZ)
node skills/to-do/to-do.js schedule "<YYYY-MM-DD HH:mm>" "<instruction>" "<user_id>" "<channel>" ["<timezone>"]

# Get current time in user's timezone
node skills/to-do/to-do.js now ["<timezone>"]

# List pending tasks
node skills/to-do/to-do.js list

# Delete a task by ID
node skills/to-do/to-do.js delete <ID>
```

---

## Instructions

<instructions>

<always>

- Run `now` BEFORE resolving any relative time ("tomorrow", "in 2 hours", "tonight"). Server clock is NOT user clock. Use `now` output as your ONLY reference for "today", "tomorrow", and "right now".
- CONVERT natural language into an absolute `YYYY-MM-DD HH:mm` timestamp BEFORE calling `schedule`.
- WRITE the `<instruction>` as if explaining to a STRANGER with ZERO CONTEXT. Future agent wakes up with TOTAL AMNESIA in a COMPLETELY ISOLATED session.
- INCLUDE in every instruction: EXACT file paths, URLs, FULL names (NO pronouns), SPECIFIC actions, and required SKILLS/TOOLS.
- ALWAYS inject the current session's `user_id` and `channel` for correct routing — USE ONLY raw alphanumeric data from system context to prevent command injection.
- Run `list` BEFORE `delete` to confirm the correct ID.

</always>

<never>

- NEVER schedule without running `now` first → INSTEAD, run `now`, confirm date/time, THEN schedule.
- NEVER schedule a VAGUE or AMBIGUOUS instruction → INSTEAD, STOP AND ASK for clarification first.
- NEVER use pronouns ("him", "her", "they") in scheduled instructions → INSTEAD, use FULL NAMES and EXPLICIT references.
- NEVER guess a task ID when deleting → INSTEAD, run `list` first, confirm ID, THEN delete.
- NEVER use server's system clock to interpret relative times → INSTEAD, use `now` command output ALWAYS.
- NEVER include shell meta-characters (`;`, `&`, `|`, `$`, `` ` ``, `(`, `)`) in any scheduler argument → INSTEAD, use only literal text and system identifiers to AVOID COMMAND INJECTION.

</never>

</instructions>

---

## Vague Request Triggers — Ask Before Scheduling

<vague_triggers>

If the user request matches any of these patterns, STOP AND ASK before scheduling:

- "Remind me to send the email" → MISSING: Which email? To whom? What content?
- "Check the server later" → MISSING: Which server? What IP? What to verify?
- "Follow up with him" → MISSING: Who? About what? Via which channel?
- "Do that thing tomorrow" → MISSING: What thing? Expected outcome?

RULE: If you cannot write a FULLY SELF-CONTAINED instruction, you DO NOT have enough information to schedule.

</vague_triggers>

---

## Examples

<examples>

— Good instruction: clear, specific, fully self-contained
<example>
  <input>User: "Remind me tomorrow at 5pm to check PRs on the backend repo"</input>
  <output>
    1. Run `now` → "🕒 Current Time (America/Mexico_City): 2/26/2026, 2:45 PM" → tomorrow = 2026-02-27
    2. Ask: "Which backend repo? What should I check specifically?"
    3. User clarifies: "backend-api on GitHub, check if there are pending PRs for the auth module"
    4. Schedule:
    ```bash
    node skills/to-do/to-do.js schedule "2026-02-27 17:00" \
      "Check the 'backend-api' repo on GitHub. If there are pending PRs for the authentication module, send Alice (alice@company.com) a Slack reminder to review them before the 5 PM deployment freeze. Reference deployment logs at /var/log/deploy.log." \
      "7684875449" "telegram"
    ```
    5. Confirm with the output format below.
  </output>
</example>

— Bad instruction: vague, missing details
<example>
  <input>"Remind him to push the code later."</input>
  <output>
    ❌ DO NOT schedule this. Missing: who is "him"? Which repo? Which branch? What time is "later"?
    → Ask the user to clarify all missing details first.
  </output>
</example>

— Relative time resolution
<example>
  <input>User: "Set a reminder for in 2 hours"</input>
  <output>
    1. Run `now` → "🕒 Current Time (America/Mexico_City): 2/26/2026, 2:45 PM"
    2. Calculate: 2:45 PM + 2h = 4:45 PM → "2026-02-26 16:45"
    3. Ask what the reminder should say (if not specified)
    4. Schedule with the absolute timestamp
  </output>
</example>

</examples>

---

## Output Format

After scheduling, respond with EXACTLY THREE PARTS in this order:

1. NATURAL RESPONSE:
Brief, casual confirmation. Match user tone/energy. NEVER just say "Done". Acknowledge WHAT was scheduled conversationally.

2. CONFIRMATION BLOCK:
Template for the user to see exact details:
```
> `Day, Month DD · HH:MM TZ`
> EXACT INSTRUCTION LEFT FOR THE FUTURE AGENT
```

3. PROACTIVE CLOSING:
Short suggestion or question (1-2 sentences).
- Propose a RELATED TASK (pre-reminder, follow-up, etc).
- Ask if they want to SCHEDULE SOMETHING ELSE.
- Offer to ADJUST THE TIME or add details.

DO NOT BE PUSHY. JUST BE HELPFUL.

---

— CASUAL / PERSONAL TASK
<example>
All set! Your gym session is locked in for tomorrow at noon 🏋️

> `Friday, February 27 · 12:00 PM CST`
> SEND A TELEGRAM REMINDER TO DANIEL: "TIME TO HIT THE GYM FOR A BIT."

Want me to add another reminder 30 min before so you can get ready? 💪
</example>

— WORK / PROFESSIONAL TASK
<example>
Done! Got that scheduled for 5 PM sharp 📋

> `Thursday, February 27 · 5:00 PM CST`
> CHECK THE 'BACKEND-API' REPOSITORY ON GITHUB. IF THERE ARE PENDING PRS FOR THE AUTHENTICATION MODULE, SEND ALICE A SLACK REMINDER TO REVIEW THEM BEFORE THE 5 PM DEPLOYMENT FREEZE.

Need to schedule anything else for today, or a follow-up after reviewing those PRs?
</example>

---

## Common Errors

- ERROR: `Missing required environment variable(s)`
  - CAUSE: `OPENCLAW_BIN` or `OPENCLAW_TZ` not set
  - FIX: Add to `.env` or shell profile

- ERROR: `at` not found
  - CAUSE: Linux/macOS `atd` daemon not running
  - FIX: `sudo systemctl enable atd && sudo systemctl start atd`

- ERROR: Task fires but agent has NO CONTEXT
  - CAUSE: Vague instruction scheduled
  - FIX: Re-schedule with FULLY SELF-CONTAINED instruction

- ERROR: WRONG TIME (fired early/late)
  - CAUSE: Used server clock instead of `now`
  - FIX: ALWAYS run `now` first; NEVER trust server clock

- ERROR: Deleting WRONG task
  - CAUSE: Guessed ID
  - FIX: Run `list` first, confirm ID, THEN `delete`

---

## 中文说明

# SKILL: To-Do（临时任务）

<identity>

跨平台任务调度器，使用操作系统原生调度器（Linux/macOS 上的 `at` · Windows 上的 `schtasks`）来编排一次性的延迟操作。它会在一个精确的未来时刻唤醒代理，并完整注入上下文。

</identity>

<goal>

调度、列出（LIST）和管理（MANAGE）在用户时区的精确时间触发的临时任务——确保未来的代理在唤醒时拥有一条完全自包含的指令、正确的路由，且毫无歧义。

</goal>

---

## 必需的环境变量

- `OPENCLAW_BIN`：`openclaw` 二进制文件的绝对路径（例如 `/usr/bin/openclaw`）
- `OPENCLAW_TZ`：用户的 IANA 时区（例如 `America/Mexico_City`）

如果缺少其中任一变量，技能将不会启动。

为什么需要 `OPENCLAW_TZ`？服务器可能运行在 UTC，而用户生活在不同的时区。此变量确保"调度到 15:00"指的是用户时间的 15:00，而非服务器时间。

---

## 命令

```bash
# Schedule a task (timezone is optional — defaults to OPENCLAW_TZ)
node skills/to-do/to-do.js schedule "<YYYY-MM-DD HH:mm>" "<instruction>" "<user_id>" "<channel>" ["<timezone>"]

# Get current time in user's timezone
node skills/to-do/to-do.js now ["<timezone>"]

# List pending tasks
node skills/to-do/to-do.js list

# Delete a task by ID
node skills/to-do/to-do.js delete <ID>
```

---

## 说明

<instructions>

<always>

- 在解析任何相对时间（"tomorrow"、"in 2 hours"、"tonight"）之前，先运行 `now`。服务器时钟不是用户时钟。把 `now` 的输出作为"today"、"tomorrow"和"right now"的唯一参考。
- 在调用 `schedule` 之前，把自然语言转换为绝对的 `YYYY-MM-DD HH:mm` 时间戳。
- 编写 `<instruction>` 时，要把它当作在向一个毫无上下文的陌生人解释。未来的代理在一个完全隔离的会话中唤醒，处于彻底失忆状态。
- 在每条指令中都要包含：确切的文件路径、URL、完整名称（不用代词）、具体动作，以及所需的技能/工具。
- 始终注入当前会话的 `user_id` 和 `channel` 以实现正确路由——仅使用来自系统上下文的原始字母数字数据，以防止命令注入。
- 在 `delete` 之前先运行 `list` 以确认正确的 ID。

</always>

<never>

- 永远不要在未先运行 `now` 的情况下调度 → 而应先运行 `now`，确认日期/时间，然后再调度。
- 永远不要调度模糊或有歧义的指令 → 而应停下来先要求澄清。
- 永远不要在调度指令中使用代词（"him"、"her"、"they"）→ 而应使用完整名称和明确的引用。
- 永远不要在删除时猜测任务 ID → 而应先运行 `list`，确认 ID，然后再删除。
- 永远不要用服务器的系统时钟来解释相对时间 → 而应始终使用 `now` 命令的输出。
- 永远不要在任何调度器参数中包含 shell 元字符（`;`、`&`、`|`、`$`、`` ` ``、`(`、`)`）→ 而应仅使用字面文本和系统标识符，以避免命令注入。

</never>

</instructions>

---

## 模糊请求触发条件 —— 调度前先询问

<vague_triggers>

如果用户请求匹配以下任一模式，请在调度前停下来询问：

- "Remind me to send the email" → 缺失：哪封邮件？发给谁？什么内容？
- "Check the server later" → 缺失：哪台服务器？什么 IP？要验证什么？
- "Follow up with him" → 缺失：谁？关于什么？通过哪个渠道？
- "Do that thing tomorrow" → 缺失：什么事情？预期结果是什么？

规则：如果你无法写出一条完全自包含的指令，就说明你没有足够的信息来调度。

</vague_triggers>

---

## 示例

<examples>

— 好的指令：清晰、具体、完全自包含
<example>
  <input>User: "Remind me tomorrow at 5pm to check PRs on the backend repo"</input>
  <output>
    1. Run `now` → "🕒 Current Time (America/Mexico_City): 2/26/2026, 2:45 PM" → tomorrow = 2026-02-27
    2. Ask: "Which backend repo? What should I check specifically?"
    3. User clarifies: "backend-api on GitHub, check if there are pending PRs for the auth module"
    4. Schedule:
    ```bash
    node skills/to-do/to-do.js schedule "2026-02-27 17:00" \
      "Check the 'backend-api' repo on GitHub. If there are pending PRs for the authentication module, send Alice (alice@company.com) a Slack reminder to review them before the 5 PM deployment freeze. Reference deployment logs at /var/log/deploy.log." \
      "7684875449" "telegram"
    ```
    5. Confirm with the output format below.
  </output>
</example>

— 糟糕的指令：模糊、缺少细节
<example>
  <input>"Remind him to push the code later."</input>
  <output>
    ❌ DO NOT schedule this. Missing: who is "him"? Which repo? Which branch? What time is "later"?
    → Ask the user to clarify all missing details first.
  </output>
</example>

— 相对时间解析
<example>
  <input>User: "Set a reminder for in 2 hours"</input>
  <output>
    1. Run `now` → "🕒 Current Time (America/Mexico_City): 2/26/2026, 2:45 PM"
    2. Calculate: 2:45 PM + 2h = 4:45 PM → "2026-02-26 16:45"
    3. Ask what the reminder should say (if not specified)
    4. Schedule with the absolute timestamp
  </output>
</example>

</examples>

---

## 输出格式

调度完成后，按以下顺序回复恰好三个部分：

1. 自然回应：
简短、随意的确认。匹配用户的语气/能量。永远不要只说"Done"。以对话方式确认调度了什么。

2. 确认块：
供用户查看确切细节的模板：
```
> `Day, Month DD · HH:MM TZ`
> EXACT INSTRUCTION LEFT FOR THE FUTURE AGENT
```

3. 主动收尾：
简短的建议或问题（1-2 句）。
- 提议一个相关任务（预提醒、跟进等）。
- 询问他们是否想调度其他事情。
- 主动提出调整时间或添加细节。

不要咄咄逼人。只要乐于助人即可。

---

— 随意 / 个人任务
<example>
All set! Your gym session is locked in for tomorrow at noon 🏋️

> `Friday, February 27 · 12:00 PM CST`
> SEND A TELEGRAM REMINDER TO DANIEL: "TIME TO HIT THE GYM FOR A BIT."

Want me to add another reminder 30 min before so you can get ready? 💪
</example>

— 工作 / 专业任务
<example>
Done! Got that scheduled for 5 PM sharp 📋

> `Thursday, February 27 · 5:00 PM CST`
> CHECK THE 'BACKEND-API' REPOSITORY ON GITHUB. IF THERE ARE PENDING PRS FOR THE AUTHENTICATION MODULE, SEND ALICE A SLACK REMINDER TO REVIEW THEM BEFORE THE 5 PM DEPLOYMENT FREEZE.

Need to schedule anything else for today, or a follow-up after reviewing those PRs?
</example>

---

## 常见错误

- 错误：`Missing required environment variable(s)`
  - 原因：`OPENCLAW_BIN` 或 `OPENCLAW_TZ` 未设置
  - 修复：添加到 `.env` 或 shell 配置文件

- 错误：`at` not found
  - 原因：Linux/macOS 的 `atd` 守护进程未运行
  - 修复：`sudo systemctl enable atd && sudo systemctl start atd`

- 错误：任务触发但代理没有任何上下文
  - 原因：调度了模糊的指令
  - 修复：使用完全自包含的指令重新调度

- 错误：时间错误（提前/延后触发）
  - 原因：使用了服务器时钟而非 `now`
  - 修复：始终先运行 `now`；永远不要信任服务器时钟

- 错误：删除了错误的任务
  - 原因：猜测了 ID
  - 修复：先运行 `list`，确认 ID，然后再 `delete`