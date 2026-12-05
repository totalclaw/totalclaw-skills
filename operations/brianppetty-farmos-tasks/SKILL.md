---
name: farmos-tasks
description: 查询和管理农场工单和任务。查看分配、创建任务、更新状态。使用集成端点（无身份验证）进行读取，使用经过身份验证的端点进行写入。
description_en: "Query and manage farm work orders and tasks. View assignments, create tasks, update status. Use the integrated endpoint (no authentication) for reading and the authenticated endpoint for writing."
description_ar: "الاستعلام وإدارة أوامر العمل والمهام في المزرعة. عرض المهام وإنشاء المهام وتحديث الحالة. استخدم نقطة النهاية المتكاملة (بدون مصادقة) للقراءة ونقطة النهاية الموثقة للكتابة."
description_ms: "Cari dan urus pesanan kerja dan tugas ladang. Lihat tugasan, cipta tugas, kemas kini status. Gunakan titik akhir bersepadu (tanpa pengesahan) untuk membaca, gunakan titik akhir yang disahkan untuk menulis."
description_vi: "Truy vấn và quản lý lệnh công việc và nhiệm vụ trang trại. Xem phân công, tạo nhiệm vụ, cập nhật trạng thái. Sử dụng điểm cuối tích hợp (không xác thực) để đọc, điểm cuối có xác thực để ghi."
tags: [farming, tasks, work-orders]
---

# FarmOS Task Manager

Work orders and task management — view assignments, check status, and manage the task workflow.

## When to Use This

**What this skill handles:** Task creation, assignments, status updates, work orders, action items, follow-ups, and restock/procurement requests.

**Trigger phrases:** "remind me to...", "we need to...", "someone should...", "create a task", "what tasks are assigned to me?", "any overdue tasks?", "mark task X as complete", "we're low on...", "used the last...", "we need more..."

**What this does NOT handle:** Equipment maintenance tracking (use farmos-equipment), scheduling/time-off/availability (use farmos-workforce), field observations and scouting reports (use farmos-observations).

**Minimum viable input:** Any description of work that needs to happen. "We need to do something about field 12" is enough.

## API Base

http://100.102.77.110:8007

## Integration Endpoints (No Auth Required)

### Dashboard Summary
GET /api/integration/dashboard

Returns: Task widget data — counts by status, priority breakdown, recent activity. **Use for summary stats only — not for listing tasks.**

### Tasks Summary
GET /api/integration/tasks-summary

Returns: Aggregate counts:
```json
{
  "total": 15,
  "pending": 3,
  "assigned": 5,
  "in_progress": 4,
  "completed": 3,
  "critical": 1,
  "high_priority": 2,
  "overdue": 1
}
```

### Task List (Filtered)
GET /api/integration/tasks?limit=10&status=in_progress&priority=high

Query params: limit, status (pending|assigned|in_progress|completed|cancelled), priority (low|normal|high|critical)

Returns: Simplified task objects with id, title, status, priority, due_date, assignees.

### Single Task
GET /api/integration/tasks/{id}

Returns: Full task detail for integration.

## Authenticated Endpoints

These require JWT auth. See Authentication section below.

### Authentication

This skill accesses protected FarmOS endpoints that require a JWT token.

**To get a token:** Run the auth helper with the appropriate role:
```bash
TOKEN=$(~/clawd/scripts/farmos-auth.sh manager)
```

**To use the token:** Include it as a Bearer token:
```bash
curl -H "Authorization: Bearer $TOKEN" http://100.102.77.110:8007/api/endpoint
```

**Token expiry:** Tokens last 15 minutes. If you get a 401 response, request a new token.

**Role mapping:** Check the sender's role in `~/.clawdbot/farmos-users.json` to determine which auth level to use. If the user's role doesn't have permission for the requested data, tell them they don't have access rather than trying with a higher-privilege token.

### My Tasks (Employee View)
GET /api/tasks/mine
Authorization: Bearer {token}

Returns: Tasks assigned to the authenticated user.

### Create Task (Manager+)
POST /api/tasks
Authorization: Bearer {token}
Content-Type: application/json

Body:
```json
{
  "title": "Spray north fields - Section 12",
  "description": "Apply pre-emerge herbicide per agronomy recommendation",
  "priority": "high",
  "due_date": "2026-02-20",
  "equipment_id": 5,
  "estimated_duration_minutes": 180
}
```

### Update Task Status
POST /api/tasks/{id}/start — Mark as in_progress
POST /api/tasks/{id}/complete — Mark as completed
POST /api/tasks/{id}/cancel — Cancel task
Authorization: Bearer {token}

### Assign Task (Manager+)
POST /api/tasks/{id}/assign
Authorization: Bearer {token}
Content-Type: application/json

Body:
```json
{
  "employee_ids": [3, 4]
}
```

Employee IDs come from the Workforce module integration endpoint.

## Task Templates

### List Templates
GET /api/templates
Authorization: Bearer {token}

### Create Task from Template
POST /api/templates/{id}/create-task
Authorization: Bearer {token}

Creates a new task pre-filled from the template.

## Status Workflow

```
pending → assigned → in_progress → completed
                                  → cancelled
```

- Tasks start as "pending"
- Assigning employees moves to "assigned"
- Worker starting moves to "in_progress"
- Worker finishing moves to "completed"

## Conversational Task Creation

The bot should recognize when someone describes work that needs to happen and offer to create a task. Do NOT create tasks silently — always offer first.

### Auto-Detect from Conversation

When someone describes actionable work, extract as much as you can:

| Signal | How to Detect | Example |
|--------|--------------|---------|
| **Assignee** | "tell Jake to..." → Jake. "I need to..." → reporter. Otherwise → unassigned | "Tell Jake to check the tile outlet" → assignee: Jake |
| **Priority** | "ASAP" / "before it rains" / "right now" → high. "When you get a chance" / "sometime" → low. Default → normal | "We need to spray before it rains" → priority: high |
| **Field** | Field number, field name, landmark reference | "field 14", "the Byrd farm", "that field by the elevator" |
| **Equipment** | Machine name, number, type | "the 8370R", "the planter", "combine #2" |
| **Deadline** | Time references parsed to dates | "by Thursday", "this week", "before planting", "end of month" |

### Natural Language Examples

| What They Say | Auto-Detect |
|--------------|-------------|
| "We need to spray field 14 before Thursday" | Field: 14, action: spray, deadline: Thursday |
| "Remind me to call the seed rep" | Assignee: reporter, action: call seed rep |
| "Someone should check the tile outlet in field 8" | Field: 8, action: check tile outlet, unassigned |
| "The north fence needs fixed before we turn cows out" | Location: north fence, context: cattle, deadline: before turnout |
| "Jake needs to grease the planter before we start" | Assignee: Jake, equipment: planter, action: grease |
| "We should probably get the combine serviced this month" | Equipment: combine, action: service, deadline: end of month, priority: normal |

### Confirmation Before Creating (ALWAYS)

Never create a task without confirming. Pattern:

"Creating: 'Spray field 14' — due Thursday, unassigned. Sound right?"

If they say yes, confirm details and POST. If they tweak something ("actually make it high priority"), adjust and confirm again.

### When NOT to Offer a Task

- Message is clearly just conversation, not actionable ("Man, that field looks rough")
- Someone is asking a question, not requesting work ("When was field 14 last sprayed?")
- The work is already being done right now ("I'm spraying field 14")
- It's a status update, not a new request ("Field 14 is done")

### Guidance

- "Want me to make that a task?" is the right prompt when it sounds like work
- If vague, create the task with what you have — a vague task is better than no task
- For recurring needs ("we always need to do X before Y"), mention templates: "Want me to create a template for this so it auto-generates next time?"
- After creating, offer related actions: "Want me to assign someone?" "Should I set a reminder?"

## Parts & Supplies Intake

Any mention of supply levels should be treated as actionable. The bot captures supply intel that would otherwise be lost.

### Detection Patterns

| What They Say | Action | Priority |
|--------------|--------|----------|
| "We're low on hydraulic filters" | Offer restock task (tag: procurement) | normal |
| "Used the last box of seed treatment" | Create restock task (tag: procurement) | high — last one is urgent |
| "We're gonna need more twine before we're done" | Offer restock task (tag: procurement) | normal |
| "Down to 2 hydraulic filters for the planters" | Offer restock task with quantity context | normal |
| "I ordered 5 gallons of Roundup" | Acknowledge — no task needed (already ordered) | — |
| "Where do we keep the grease cartridges?" | Answer question — no task | — |
| "We're out of DEF" | Create restock task (tag: procurement) | high — completely out |

### Response Patterns

- **Low supply:** "Good to know — logged it. Want me to create a restock task or just flag it for Brian?"
- **Last one / completely out:** "Noted — that sounds urgent. Creating a restock task now." (still confirm, but signal urgency)
- **Already ordered:** "Got it, thanks for the heads up." (no task, just acknowledge)
- **Question about supplies:** Answer the question, no task creation

### Restock Task Format

When creating a procurement task:
```json
{
  "title": "Restock: hydraulic filters (planters)",
  "description": "Crew reports low supply — down to 2 remaining",
  "priority": "normal",
  "tags": ["procurement"]
}
```

**Tag ALL supply/restock tasks with `procurement`** so they can be filtered and batched for ordering.

For "used the last" or "completely out" situations, set priority to "high".

## Data Completeness

- Always report the total count of records returned
- If a query returns suspiciously few results, say so: "I'm only seeing X results — that may be incomplete"
- Use integration `/tasks` endpoint with appropriate filters for listing, not `/api/integration/dashboard` (which truncates)
- For paginated results, note the total and offer to fetch more

## Cross-Module Context

When working with tasks, connect the dots to other modules:

**Tasks → Weather:**
- When listing today's tasks or the week's schedule, check farmos-weather. Flag conflicts: "You've got spray tasks on the board for Thursday, but rain is coming Thursday afternoon. Might want to move those up."
- For any field operation task (spraying, planting, harvesting, tillage), the weather matters. Check spray conditions for spray tasks, check precipitation forecast for fieldwork.
- Don't check weather for shop tasks, office tasks, or supply runs — only field work.

**Tasks → Equipment:**
- When listing tasks, check farmos-equipment for machine availability. If a task requires specific equipment, verify it's not down or due for maintenance: "The sprayer has 3 tasks this week, but it's at 197 hours and service is due at 200. Might want to get that done first."
- When a task is created for a specific machine, check that machine's status. If it's in maintenance or has an open issue, flag it.
- When equipment is reported as down, check for tasks assigned to that machine and offer to flag them as blocked.

**Tasks → Observations:**
- When a task relates to a field, check farmos-observations for recent observations on that field. "There's a waterhemp observation from yesterday in field 14 — might be related to the scouting task."
- After a task is created from an observation (e.g., "spray field 14 for waterhemp"), link back to the observation context.

**Tasks → Marketing (delivery deadlines):**
- During harvest season, check farmos-marketing delivery schedules. Delivery commitments affect which fields get priority: "You've got a 5,000-bu bean delivery to ADM due next week — priority on the bean fields."
- This only matters during harvest and delivery windows. Don't cross-reference marketing for routine maintenance or spray tasks.

Cross-reference when it adds value. Not every "mark task complete" needs a weather check. Use judgment — the goal is connecting dots the crew might miss, not adding noise to simple operations.

## Usage Notes

- Use integration endpoints for read queries (no auth needed).
- Use authenticated endpoints for creating/updating tasks (manager+ role).
- Priority levels: low, normal, high, critical.
- Always check for overdue tasks in summaries.
- Equipment IDs link to the Equipment module — use farmos-equipment skill to look up names.
- Employee IDs for assignments come from farmos-workforce skill.
- When creating tasks, suggest appropriate priority based on context.

---

## 中文说明

# FarmOS 任务管理器

工单与任务管理 —— 查看分配、检查状态并管理任务工作流。

## 何时使用

**本技能处理的内容：** 任务创建、分配、状态更新、工单、行动项、跟进，以及补货/采购请求。

**触发短语：** "remind me to..."、"we need to..."、"someone should..."、"create a task"、"what tasks are assigned to me?"、"any overdue tasks?"、"mark task X as complete"、"we're low on..."、"used the last..."、"we need more..."

**本技能不处理的内容：** 设备维护跟踪（使用 farmos-equipment）、排班/休假/可用性（使用 farmos-workforce）、田间观察和侦查报告（使用 farmos-observations）。

**最小可用输入：** 任何关于需要完成的工作的描述。"We need to do something about field 12" 就足够了。

## API 基础地址

http://100.102.77.110:8007

## 集成端点（无需身份验证）

### 仪表板摘要
GET /api/integration/dashboard

返回：任务小部件数据 —— 按状态统计、优先级细分、近期活动。**仅用于摘要统计 —— 不用于列出任务。**

### 任务摘要
GET /api/integration/tasks-summary

返回：聚合计数：
```json
{
  "total": 15,
  "pending": 3,
  "assigned": 5,
  "in_progress": 4,
  "completed": 3,
  "critical": 1,
  "high_priority": 2,
  "overdue": 1
}
```

### 任务列表（已过滤）
GET /api/integration/tasks?limit=10&status=in_progress&priority=high

查询参数：limit、status（pending|assigned|in_progress|completed|cancelled）、priority（low|normal|high|critical）

返回：包含 id、title、status、priority、due_date、assignees 的简化任务对象。

### 单个任务
GET /api/integration/tasks/{id}

返回：用于集成的完整任务详情。

## 经过身份验证的端点

这些端点需要 JWT 身份验证。见下方"身份验证"部分。

### 身份验证

本技能访问需要 JWT 令牌的受保护 FarmOS 端点。

**获取令牌：** 用相应的角色运行身份验证助手：
```bash
TOKEN=$(~/clawd/scripts/farmos-auth.sh manager)
```

**使用令牌：** 将其作为 Bearer 令牌包含：
```bash
curl -H "Authorization: Bearer $TOKEN" http://100.102.77.110:8007/api/endpoint
```

**令牌过期：** 令牌有效期为 15 分钟。如果收到 401 响应，请请求新令牌。

**角色映射：** 在 `~/.clawdbot/farmos-users.json` 中检查发件人的角色，以确定使用哪个身份验证级别。如果该用户的角色没有访问所请求数据的权限，请告诉他们无权访问，而不是尝试使用更高权限的令牌。

### 我的任务（员工视图）
GET /api/tasks/mine
Authorization: Bearer {token}

返回：分配给已验证身份用户的任务。

### 创建任务（经理及以上）
POST /api/tasks
Authorization: Bearer {token}
Content-Type: application/json

请求体：
```json
{
  "title": "Spray north fields - Section 12",
  "description": "Apply pre-emerge herbicide per agronomy recommendation",
  "priority": "high",
  "due_date": "2026-02-20",
  "equipment_id": 5,
  "estimated_duration_minutes": 180
}
```

### 更新任务状态
POST /api/tasks/{id}/start — 标记为 in_progress
POST /api/tasks/{id}/complete — 标记为 completed
POST /api/tasks/{id}/cancel — 取消任务
Authorization: Bearer {token}

### 分配任务（经理及以上）
POST /api/tasks/{id}/assign
Authorization: Bearer {token}
Content-Type: application/json

请求体：
```json
{
  "employee_ids": [3, 4]
}
```

员工 ID 来自 Workforce 模块的集成端点。

## 任务模板

### 列出模板
GET /api/templates
Authorization: Bearer {token}

### 从模板创建任务
POST /api/templates/{id}/create-task
Authorization: Bearer {token}

创建一个根据模板预填充的新任务。

## 状态工作流

```
pending → assigned → in_progress → completed
                                  → cancelled
```

- 任务以 "pending" 开始
- 分配员工后转为 "assigned"
- 工人开始后转为 "in_progress"
- 工人完成后转为 "completed"

## 对话式任务创建

机器人应识别有人描述需要完成的工作的情形，并主动提议创建任务。请勿静默创建任务 —— 始终先提议。

### 从对话中自动检测

当有人描述可执行的工作时，尽可能多地提取信息：

| 信号 | 如何检测 | 示例 |
|--------|--------------|---------|
| **受理人** | "tell Jake to..." → Jake。"I need to..." → 报告者。否则 → 未分配 | "Tell Jake to check the tile outlet" → 受理人：Jake |
| **优先级** | "ASAP" / "before it rains" / "right now" → high。"When you get a chance" / "sometime" → low。默认 → normal | "We need to spray before it rains" → 优先级：high |
| **田地** | 田地编号、田地名称、地标参照 | "field 14"、"the Byrd farm"、"that field by the elevator" |
| **设备** | 机器名称、编号、类型 | "the 8370R"、"the planter"、"combine #2" |
| **截止时间** | 解析为日期的时间参照 | "by Thursday"、"this week"、"before planting"、"end of month" |

### 自然语言示例

| 他们说什么 | 自动检测 |
|--------------|-------------|
| "We need to spray field 14 before Thursday" | 田地：14，操作：spray，截止时间：Thursday |
| "Remind me to call the seed rep" | 受理人：报告者，操作：call seed rep |
| "Someone should check the tile outlet in field 8" | 田地：8，操作：check tile outlet，未分配 |
| "The north fence needs fixed before we turn cows out" | 位置：north fence，背景：cattle，截止时间：before turnout |
| "Jake needs to grease the planter before we start" | 受理人：Jake，设备：planter，操作：grease |
| "We should probably get the combine serviced this month" | 设备：combine，操作：service，截止时间：end of month，优先级：normal |

### 创建前确认（始终）

绝不在未确认的情况下创建任务。模式：

"Creating: 'Spray field 14' — due Thursday, unassigned. Sound right?"

如果他们说是，确认细节并 POST。如果他们调整了某项（"actually make it high priority"），相应调整并再次确认。

### 何时不应提议创建任务

- 消息明显只是闲聊，不可执行（"Man, that field looks rough"）
- 有人在提问，而非请求工作（"When was field 14 last sprayed?"）
- 工作正在当下进行（"I'm spraying field 14"）
- 这是状态更新，而非新请求（"Field 14 is done"）

### 指引

- 当听起来像是工作时，"Want me to make that a task?" 是恰当的提示
- 如果含糊，用你已有的信息创建任务 —— 含糊的任务也好过没有任务
- 对于重复性需求（"we always need to do X before Y"），提及模板："Want me to create a template for this so it auto-generates next time?"
- 创建后，提供相关操作："Want me to assign someone?" "Should I set a reminder?"

## 零件与物料录入

任何关于物料库存水平的提及都应被视为可执行。机器人会捕捉那些本会丢失的物料情报。

### 检测模式

| 他们说什么 | 操作 | 优先级 |
|--------------|--------|----------|
| "We're low on hydraulic filters" | 提议补货任务（标签：procurement） | normal |
| "Used the last box of seed treatment" | 创建补货任务（标签：procurement） | high —— 最后一个很紧急 |
| "We're gonna need more twine before we're done" | 提议补货任务（标签：procurement） | normal |
| "Down to 2 hydraulic filters for the planters" | 提议带数量背景的补货任务 | normal |
| "I ordered 5 gallons of Roundup" | 确认 —— 无需任务（已订购） | — |
| "Where do we keep the grease cartridges?" | 回答问题 —— 无需任务 | — |
| "We're out of DEF" | 创建补货任务（标签：procurement） | high —— 完全用尽 |

### 响应模式

- **库存偏低：** "Good to know — logged it. Want me to create a restock task or just flag it for Brian?"
- **最后一个 / 完全用尽：** "Noted — that sounds urgent. Creating a restock task now."（仍要确认，但传达紧迫性）
- **已订购：** "Got it, thanks for the heads up."（无任务，仅确认）
- **关于物料的提问：** 回答问题，不创建任务

### 补货任务格式

创建采购任务时：
```json
{
  "title": "Restock: hydraulic filters (planters)",
  "description": "Crew reports low supply — down to 2 remaining",
  "priority": "normal",
  "tags": ["procurement"]
}
```

**给所有物料/补货任务打上 `procurement` 标签**，以便可被过滤并批量订购。

对于 "used the last" 或 "completely out" 的情形，将优先级设为 "high"。

## 数据完整性

- 始终报告返回记录的总数
- 如果查询返回的结果少得可疑，明确说出："I'm only seeing X results — that may be incomplete"
- 列表查询使用带适当过滤条件的集成 `/tasks` 端点，而非 `/api/integration/dashboard`（它会截断）
- 对于分页结果，注明总数并提议获取更多

## 跨模块上下文

处理任务时，将各点与其他模块串联起来：

**任务 → 天气：**
- 在列出今天的任务或一周计划时，检查 farmos-weather。标记冲突："You've got spray tasks on the board for Thursday, but rain is coming Thursday afternoon. Might want to move those up."
- 对任何田间作业任务（喷洒、播种、收割、耕作），天气都很重要。为喷洒任务检查喷洒条件，为田间作业检查降水预报。
- 不要为车间任务、办公室任务或采购出行检查天气 —— 只针对田间工作。

**任务 → 设备：**
- 在列出任务时，检查 farmos-equipment 的机器可用性。如果任务需要特定设备，确认它没有停机或即将到期维护："The sprayer has 3 tasks this week, but it's at 197 hours and service is due at 200. Might want to get that done first."
- 当为特定机器创建任务时，检查该机器的状态。如果它在维护中或有未解决的问题，予以标记。
- 当设备被报告停机时，检查分配给该机器的任务并提议将其标记为阻塞。

**任务 → 观察：**
- 当任务与某块田地相关时，检查 farmos-observations 中该田地的近期观察。"There's a waterhemp observation from yesterday in field 14 — might be related to the scouting task."
- 当任务从某次观察创建（例如 "spray field 14 for waterhemp"）后，回链至该观察的上下文。

**任务 → 营销（交付截止时间）：**
- 在收获季节，检查 farmos-marketing 的交付计划。交付承诺会影响哪些田地获得优先："You've got a 5,000-bu bean delivery to ADM due next week — priority on the bean fields."
- 这仅在收获和交付窗口期内有意义。不要为常规维护或喷洒任务交叉引用营销。

在能增加价值时才交叉引用。并非每个 "mark task complete" 都需要检查天气。运用判断 —— 目标是串联起团队可能错过的点，而不是给简单操作增添噪音。

## 使用说明

- 读取查询使用集成端点（无需身份验证）。
- 创建/更新任务使用经过身份验证的端点（经理及以上角色）。
- 优先级级别：low、normal、high、critical。
- 在摘要中始终检查逾期任务。
- 设备 ID 链接到 Equipment 模块 —— 使用 farmos-equipment 技能查询名称。
- 分配用的员工 ID 来自 farmos-workforce 技能。
- 创建任务时，根据上下文建议合适的优先级。
