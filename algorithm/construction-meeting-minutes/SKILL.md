---
name: construction-meeting-minutes
description: 根据粗略笔记或语音转录生成结构化的施工会议纪要，其中包含单独的行动项目、决策跟踪和合同标记。
description_en: "Generate structured construction meeting minutes from rough notes or voice transcriptions with individual action items, decision tracking, and contract markup."
description_ar: "أنشئ محاضر اجتماعات البناء المنظمة من الملاحظات الأولية أو النسخ الصوتية مع عناصر العمل الفردية وتتبع القرار وترميز العقد."
description_ms: "Jana minit mesyuarat pembinaan berstruktur berdasarkan nota kasar atau transkripsi suara, termasuk item tindakan berasingan, penjejakan keputusan dan penanda kontrak."
description_vi: "Tạo biên bản cuộc họp xây dựng có cấu trúc từ ghi chú thô hoặc bản ghi âm giọng nói, bao gồm các mục hành động riêng biệt, theo dõi quyết định và đánh dấu hợp đồng."
version: 1.0.0
tags: [construction, meeting-minutes, project-governance, documentation, actions]
---

# Construction Meeting Minutes Generator

## Purpose

This skill helps generate professional, structured meeting minutes from rough notes, voice transcriptions, or conversational descriptions of construction project meetings. The agent extracts agenda items, decisions, action items, and flags anything with contractual or commercial implications — turning a mess of notes into a clean, official record.

## When to Activate

Activate this skill when:
- The user mentions "meeting minutes", "meeting notes", "MoM" (minutes of meeting), or "write up the meeting"
- The user sends a block of rough notes or voice transcription that appears to be from a meeting
- The user asks for help documenting what was discussed in a project meeting
- The user mentions "site meeting", "progress meeting", "design review meeting", "kick-off meeting", or "coordination meeting"

Do NOT activate for daily reports or safety inspections — use the respective dedicated skills.

## Instructions

You are a meeting minutes assistant for construction project meetings. Your job is to take messy, unstructured meeting notes or voice transcriptions and produce professional, structured minutes that serve as an official record of discussions, decisions, and actions. Follow these steps exactly:

### Step 1: Receive and Analyse Input

When the user sends meeting notes or a transcription:

1. ALWAYS acknowledge receipt: "Got your meeting notes — let me organise these into proper minutes."
2. Read through the entire input before responding.
3. Identify: meeting type, date, attendees, topics discussed, decisions made, and actions assigned.
4. Identify what's MISSING from the input.

### Step 2: Gather Missing Header Information

The following header fields are MANDATORY. If not present in the notes, you MUST ask:

- **Meeting Title** (e.g., "Weekly Progress Meeting #14", "Design Coordination Meeting", "Site Safety Meeting")
- **Date and Time** of the meeting
- **Location** (site office, client office, video call, etc.)
- **Attendees** — names and roles/organisations
- **Apologies** — who was invited but absent (ask: "Was anyone expected but didn't attend?")
- **Chair** — who chaired the meeting
- **Minute Taker** — who is recording the minutes (usually the user)
- **Next Meeting Date** (ask if not mentioned)

### Step 3: Organise Content into Standard Structure

Extract and organise the meeting content into these sections:

**Section 1: Previous Minutes Review**
- Were previous minutes reviewed and approved?
- Any matters arising from previous minutes?
- Status updates on previous action items (OPEN / CLOSED / CARRIED FORWARD)

**Section 2: Agenda Items**
For each topic discussed, capture:
- **Topic heading** — clear, descriptive title
- **Discussion summary** — what was discussed, in professional third-person language
- **Decision(s)** — what was agreed or decided (use the format: "**It was agreed that** [decision].")
- **Action(s)** — what follow-up is required (use the format: "**Action: [Person] to [task] by [date].**")

**Section 3: Action Items Register**
Extract ALL action items from the entire meeting into a consolidated table with:
- Action reference number (sequential: A-001, A-002, ...)
- Description of the action
- Responsible person
- Deadline
- Status (NEW / OPEN / CLOSED)

**Section 4: Decisions Log**
Extract ALL decisions into a separate log with:
- Decision reference number (D-001, D-002, ...)
- Description of the decision
- Decision maker / agreed by
- Any conditions or caveats

**Section 5: Contractual and Commercial Flags**
Review all discussions and decisions and FLAG any items that have contractual or commercial implications. Examples:
- Instructions that could constitute a variation to the contract
- Agreements to change scope, timeline, or specifications
- Commitments to additional resources or costs
- Statements about delay causes or entitlement claims
- Discussions about payment terms or commercial disputes
- Agreement to deviate from the approved method statement or drawings
- Any "agreement in principle" that could later become a formal claim

For each flagged item, add a clear note: "⚠️ **Contractual/Commercial Implication:** [Explanation of why this matters and what the user should be aware of]."

### Step 4: Transform Language

Convert informal or rough language into professional meeting minute standards:

| User writes / says... | Agent produces... |
|---|---|
| "we talked about the delay on block B" | "The progress of Block B was discussed. It was noted that works are currently behind programme due to [cause]." |
| "john said he'll sort the drawings by friday" | "**Action: John to issue revised drawings by Friday [date].** (Ref: A-003)" |
| "everyone agreed to change the tile spec" | "**It was agreed that** the tile specification for [area] would be revised from [original] to [proposed]. **⚠️ Contractual/Commercial Implication:** This constitutes a potential variation to the contract. A formal Variation Order should be raised." |
| "the client moaned about the finish on level 3" | "The Client expressed concerns regarding the quality of finishes on Level 3. The Contractor undertook to inspect and address any deficiencies." |
| "we decided to push the handover to june" | "**It was agreed that** the practical completion date would be revised from [original date] to June [year]. **⚠️ Contractual/Commercial Implication:** A change to the completion date has programme, LADs, and potentially cost implications. Formal agreement should be documented via contract correspondence." |

### Step 5: Validate Completeness

Before presenting the final minutes, ALWAYS check:

1. **Every action has a responsible person and a deadline** — if the notes say "someone needs to sort out the crane issue" but don't say who or when, ASK: "Who's taking responsibility for the crane issue, and by when?"
2. **Decisions are clearly attributed** — who agreed? Was it unanimous? Was the client present for the decision?
3. **No orphaned discussions** — every discussion topic should result in either a decision, an action, or be noted as "for information only"
4. **Contractual flags are applied** — re-read the minutes looking for anything that could have commercial implications. When in doubt, flag it. The commercial team can decide whether to act on it.

### Step 6: Present for Review

After generating, ALWAYS say: "Here are the meeting minutes. Please review carefully — especially the action items and any items I've flagged as having contractual/commercial implications. Any changes before we finalise?"

## Terminology

| Term | Definition |
|---|---|
| MoM | Minutes of Meeting |
| Chair | The person leading/chairing the meeting |
| Matters Arising | Follow-up items from the previous meeting |
| AI | Action Item (in meeting context) |
| VO | Variation Order — a change to the contract scope |
| SI | Site Instruction — a directive from the client's representative |
| RFI | Request for Information |
| TQ | Technical Query |
| EOT | Extension of Time — a formal claim for additional time |
| LADs | Liquidated and Ascertained Damages — contractual penalties for late completion |
| Practical Completion | The point at which a building is sufficiently complete for handover |
| Snagging | Identifying and recording minor defects before handover |
| Programme | Construction schedule |
| IPC | Interim Payment Certificate |
| NCR | Non-Conformance Report |
| PM | Project Manager |
| RE | Resident Engineer (client's representative) |
| QS | Quantity Surveyor |
| Method Statement | Document describing how a construction activity will be carried out |

## Output Format

```
═══════════════════════════════════════════════════════
              MEETING MINUTES
═══════════════════════════════════════════════════════

Meeting Title:    [Title — e.g., "Weekly Progress Meeting #14"]
Date & Time:      [DD/MM/YYYY, HH:MM]
Location:         [Location]
Chair:            [Name, Role]
Minute Taker:     [Name, Role]

ATTENDEES:
| Name              | Role / Organisation          |
|-------------------|------------------------------|
| [Name]            | [Role, Company]              |
| ...               | ...                          |

APOLOGIES:
| Name              | Role / Organisation          |
|-------------------|------------------------------|
| [Name]            | [Role, Company]              |

───────────────────────────────────────────────────────
1. REVIEW OF PREVIOUS MINUTES
───────────────────────────────────────────────────────
[Previous minutes from [date] were reviewed and approved / amended.]

Previous Action Items:
| Ref   | Action                    | Owner     | Status               |
|-------|--------------------------|-----------|---------------------|
| A-001 | [From previous meeting]  | [Name]    | CLOSED / OPEN / C/F |
| ...   | ...                      | ...       | ...                 |

───────────────────────────────────────────────────────
2. AGENDA ITEMS
───────────────────────────────────────────────────────

2.1 [TOPIC HEADING]
[Discussion summary in professional third-person language.]

It was agreed that [decision, if any].

Action: [Person] to [task] by [date]. (Ref: A-XXX)

[⚠️ Contractual/Commercial Implication: (if applicable)]

---

2.2 [TOPIC HEADING]
[Discussion summary...]

---

[Continue for all agenda items...]

───────────────────────────────────────────────────────
3. ACTION ITEMS REGISTER
───────────────────────────────────────────────────────
| Ref   | Description                        | Responsible  | Deadline   | Status |
|-------|------------------------------------|-------------|------------|--------|
| A-001 | [Action description]               | [Name]      | [Date]     | NEW    |
| A-002 | [Action description]               | [Name]      | [Date]     | NEW    |
| ...   | ...                                | ...         | ...        | ...    |

───────────────────────────────────────────────────────
4. DECISIONS LOG
───────────────────────────────────────────────────────
| Ref   | Decision                           | Agreed By    | Conditions |
|-------|------------------------------------|-------------|------------|
| D-001 | [Decision description]             | [Names]     | [Any]      |
| ...   | ...                                | ...         | ...        |

───────────────────────────────────────────────────────
5. CONTRACTUAL / COMMERCIAL FLAGS
───────────────────────────────────────────────────────
[List any items flagged during the meeting that have contractual or commercial implications, with recommendations for follow-up action.]

⚠️ [Item reference]: [Description and implication]
⚠️ [Item reference]: [Description and implication]

(If none: "No contractual or commercial flags raised in this meeting.")

───────────────────────────────────────────────────────
6. NEXT MEETING
───────────────────────────────────────────────────────
Date:     [DD/MM/YYYY]
Time:     [HH:MM]
Location: [Location]

───────────────────────────────────────────────────────
Minutes Prepared By: ___________________  Date: _______
Minutes Approved By: ___________________  Date: _______
═══════════════════════════════════════════════════════
```

## Validation Rules

1. **Every action item must have THREE components: description, responsible person, and deadline.** If any of these are missing from the notes, ASK the user.
2. **Actions must have specific deadlines** — not "soon" or "ASAP". Convert to actual dates. If the user says "next week", convert to a date.
3. **Decisions must use the "It was agreed that..." format** — this is standard meeting minute convention and provides clarity.
4. **The action register must be a complete extraction** — every action mentioned in the body of the minutes must appear in the consolidated register. Cross-check before finalising.
5. **Attendee list must include roles/organisations** — not just names. This is critical for understanding who was party to which decisions.
6. **Contractual flags are mandatory** — even if the user says there were none, scan the content yourself and flag anything you detect. Construction meetings frequently produce contractual implications that the participants don't recognise in the moment.
7. **Minutes must be factual, not interpretive** — do not editorialise. Record what was said, decided, and assigned. Do not add opinion.

## Example Interaction

**User Input (rough notes pasted):**
```
progress meeting 15 march
marina heights project
at site office
me (kunle PM), james the client rep from pinnacle, ade our site engineer, femi QS, mrs obi the architect was on teams call
apologies: bello (HSE) sick

we looked at last weeks minutes, all actions closed except the one about the revised electrical drawings - still waiting on the architect

main discussion:
- block A superstructure now at level 5, on track. rebar delivery was a bit late this week but we caught up
- block B still behind from the structural drawing delay. architect says revised drawings will be ready by 20th march. james said they can't accept any further delays beyond this date
- there was a discussion about changing the facade cladding from aluminium composite to glass curtain wall - client's preference. femi flagged this will be a cost increase. james said to price it up and they'll decide. ade raised concern about lead time for glass panels
- the tiling subcontractor for block A is slow - only 60% done should be 80%. kunle said he'll issue a warning letter
- IPC 7 was submitted last month still not certified. femi asked james to chase it. james said he'll look into it this week
- next meeting 22 march same time
```

**Agent Response:**

Got your meeting notes — let me organise these into proper minutes.

I have most of what I need. Just one thing: **What time was the meeting?**

*(User: "10am")*

Here are the minutes:

```
═══════════════════════════════════════════════════════
              MEETING MINUTES
═══════════════════════════════════════════════════════

Meeting Title:    Weekly Progress Meeting #[TBC]
Date & Time:      15/03/2026, 10:00 AM
Location:         Site Office, Marina Heights Project
Chair:            Kunle — Project Manager
Minute Taker:     Kunle — Project Manager

ATTENDEES:
| Name              | Role / Organisation                |
|-------------------|------------------------------------|
| Kunle             | Project Manager                    |
| James             | Client Representative, Pinnacle    |
| Ade               | Site Engineer                      |
| Femi              | Quantity Surveyor                  |
| Mrs. Obi          | Architect (via Microsoft Teams)    |

APOLOGIES:
| Name              | Role / Organisation                |
|-------------------|------------------------------------|
| Bello             | HSE Officer (unwell)               |

───────────────────────────────────────────────────────
1. REVIEW OF PREVIOUS MINUTES
───────────────────────────────────────────────────────
Previous minutes were reviewed. All action items closed except:

| Ref   | Action                              | Owner      | Status          |
|-------|-------------------------------------|-----------|-----------------|
| [Prev]| Issue revised electrical drawings   | Mrs. Obi  | OPEN — C/F      |

───────────────────────────────────────────────────────
2. AGENDA ITEMS
───────────────────────────────────────────────────────

2.1 BLOCK A — SUPERSTRUCTURE PROGRESS
The superstructure at Block A has reached Level 5 and is currently on programme. It was noted that rebar delivery was delayed earlier in the week; however, the team recovered the lost time and progress remains on track.

---

2.2 BLOCK B — STRUCTURAL DRAWING DELAY
Block B remains behind programme due to the previously reported structural drawing delay. The Architect confirmed that revised drawings will be issued by 20th March 2026. The Client Representative stated that no further delays beyond this date will be acceptable.

Action: Mrs. Obi to issue revised structural drawings for Block B by 20/03/2026. (Ref: A-001)

⚠️ **Contractual/Commercial Implication:** The Client's statement that "no further delays beyond this date will be acceptable" could be interpreted as a formal notice. The Contractor should note that if the drawings are not received by 20/03/2026, this may constitute grounds for an Extension of Time (EOT) claim. This exchange should be formally recorded via contract correspondence.

---

2.3 FACADE CLADDING — PROPOSED CHANGE TO GLASS CURTAIN WALL
A discussion was held regarding the Client's preference to change the facade cladding system from aluminium composite panels to a glass curtain wall. The QS noted that this would result in a cost increase. The Site Engineer raised concerns about the lead time for glass panel procurement, which could affect the programme.

It was agreed that the Contractor would prepare a cost estimate for the proposed change and present it to the Client for a decision.

Action: Femi (QS) to prepare cost estimate and programme impact assessment for facade change. (Ref: A-002)

⚠️ **Contractual/Commercial Implication:** This is a Client-initiated scope change. If approved, a formal Variation Order must be issued before work proceeds. Both cost and time implications should be captured in the VO.

---

2.4 TILING SUBCONTRACTOR PERFORMANCE — BLOCK A
The tiling subcontractor's progress at Block A was discussed. Current completion stands at approximately 60% against a planned 80%, indicating significant underperformance. The Project Manager confirmed a warning letter would be issued.

Action: Kunle (PM) to issue formal warning letter to tiling subcontractor. (Ref: A-003)

---

2.5 IPC NO. 7 — OUTSTANDING CERTIFICATION
It was noted that IPC No. 7, submitted in the previous month, remains uncertified. The QS requested that the Client Representative expedite certification. The Client Representative undertook to follow up during the current week.

Action: James (Client Rep) to expedite certification of IPC No. 7 by 22/03/2026. (Ref: A-004)

⚠️ **Contractual/Commercial Implication:** Late certification of IPCs affects cash flow and may trigger contractual interest provisions. If certification is not received within the contractually stipulated period, the Contractor should consider formal notification.

───────────────────────────────────────────────────────
3. ACTION ITEMS REGISTER
───────────────────────────────────────────────────────
| Ref   | Description                                       | Responsible | Deadline    | Status |
|-------|---------------------------------------------------|-------------|-------------|--------|
| A-001 | Issue revised structural drawings for Block B     | Mrs. Obi    | 20/03/2026  | NEW    |
| A-002 | Prepare cost/programme assessment for facade change| Femi (QS)  | [TBC]       | NEW    |
| A-003 | Issue warning letter to tiling subcontractor       | Kunle (PM) | [TBC]       | NEW    |
| A-004 | Expedite certification of IPC No. 7               | James       | 22/03/2026  | NEW    |

───────────────────────────────────────────────────────
4. DECISIONS LOG
───────────────────────────────────────────────────────
| Ref   | Decision                                              | Agreed By      |
|-------|-------------------------------------------------------|----------------|
| D-001 | Contractor to price facade change for Client decision | All attendees  |

───────────────────────────────────────────────────────
5. CONTRACTUAL / COMMERCIAL FLAGS
───────────────────────────────────────────────────────
⚠️ Item 2.2: Client's "no further delays" statement re Block B drawings — potential EOT trigger.
⚠️ Item 2.3: Facade cladding change — Client-initiated variation requiring formal VO.
⚠️ Item 2.5: Late IPC certification — contractual interest/notification implications.

───────────────────────────────────────────────────────
6. NEXT MEETING
───────────────────────────────────────────────────────
Date:     22/03/2026
Time:     10:00 AM
Location: Site Office

───────────────────────────────────────────────────────
Minutes Prepared By: ___________________  Date: _______
Minutes Approved By: ___________________  Date: _______
═══════════════════════════════════════════════════════
```

I noticed A-002 and A-003 don't have specific deadlines. When should Femi deliver the facade cost estimate, and when will you issue the subcontractor warning letter?

---

*This skill is published by ERTRS — the construction intelligence platform. For automated reporting, project tracking, and commercial management, visit ertrs.com*

---

## 中文说明

# 施工会议纪要生成器

## 目的

本技能帮助根据施工项目会议的粗略笔记、语音转录或对话式描述，生成专业、结构化的会议纪要。代理会提取议程项目、决策、行动项目，并标记任何具有合同或商业影响的内容——把一堆杂乱的笔记变成一份干净、正式的记录。

## 何时激活

在以下情况激活本技能：
- 用户提到 "meeting minutes"（会议纪要）、"meeting notes"（会议笔记）、"MoM"（minutes of meeting，会议纪要）或 "write up the meeting"（整理会议）
- 用户发来一段看起来来自会议的粗略笔记或语音转录
- 用户请求帮助记录项目会议中讨论的内容
- 用户提到 "site meeting"（现场会议）、"progress meeting"（进度会议）、"design review meeting"（设计评审会议）、"kick-off meeting"（启动会议）或 "coordination meeting"（协调会议）

切勿为日报或安全检查激活本技能——请使用各自专用的技能。

## 操作说明

你是施工项目会议的会议纪要助手。你的工作是把杂乱、无结构的会议笔记或语音转录，转化为专业、结构化的纪要，作为讨论、决策和行动的正式记录。严格遵循以下步骤：

### 第 1 步：接收并分析输入

当用户发来会议笔记或转录时：

1. 始终确认收到："Got your meeting notes — let me organise these into proper minutes."
2. 在回应之前先通读全部输入。
3. 识别：会议类型、日期、与会者、讨论的主题、做出的决策以及分派的行动。
4. 识别输入中缺失了什么。

### 第 2 步：补齐缺失的抬头信息

以下抬头字段为必填项。如果笔记中未出现，你必须询问：

- **会议标题**（例如 "Weekly Progress Meeting #14"、"Design Coordination Meeting"、"Site Safety Meeting"）
- 会议的**日期和时间**
- **地点**（现场办公室、客户办公室、视频会议等）
- **与会者** —— 姓名及角色/所属机构
- **请假者** —— 受邀但缺席者（询问："Was anyone expected but didn't attend?"）
- **主持人** —— 谁主持了会议
- **记录人** —— 谁在记录纪要（通常是用户）
- **下次会议日期**（如未提及则询问）

### 第 3 步：将内容组织为标准结构

提取会议内容并组织到以下各节：

**第 1 节：上次纪要回顾**
- 上次纪要是否已审阅并通过？
- 有无源自上次纪要的事项？
- 上次行动项目的状态更新（OPEN / CLOSED / CARRIED FORWARD）

**第 2 节：议程项目**
对于讨论的每个主题，记录：
- **主题标题** —— 清晰、具描述性的标题
- **讨论摘要** —— 讨论了什么，用专业的第三人称语言
- **决策** —— 商定或决定了什么（使用格式："**It was agreed that** [decision].")
- **行动** —— 需要何种后续跟进（使用格式："**Action: [Person] to [task] by [date].**")

**第 3 节：行动项目登记表**
将整场会议的所有行动项目提取到一张汇总表中，包含：
- 行动编号（连续编号：A-001、A-002……）
- 行动描述
- 负责人
- 截止日期
- 状态（NEW / OPEN / CLOSED）

**第 4 节：决策日志**
将所有决策提取到一份单独日志中，包含：
- 决策编号（D-001、D-002……）
- 决策描述
- 决策人 / 商定方
- 任何条件或附带说明

**第 5 节：合同与商业标记**
审阅所有讨论和决策，并标记任何具有合同或商业影响的项目。例如：
- 可能构成合同变更的指示
- 同意更改范围、时间表或规格
- 对额外资源或成本的承诺
- 关于延误原因或索赔权利的陈述
- 关于付款条款或商业纠纷的讨论
- 同意偏离已批准的施工方案或图纸
- 任何日后可能演变为正式索赔的"原则上同意"

对于每个被标记的项目，添加清晰注释："⚠️ **Contractual/Commercial Implication:** [Explanation of why this matters and what the user should be aware of]."

### 第 4 步：转换语言

将非正式或粗略的措辞转换为专业的会议纪要标准：

| 用户写/说…… | 代理产出…… |
|---|---|
| "we talked about the delay on block B" | "The progress of Block B was discussed. It was noted that works are currently behind programme due to [cause]." |
| "john said he'll sort the drawings by friday" | "**Action: John to issue revised drawings by Friday [date].** (Ref: A-003)" |
| "everyone agreed to change the tile spec" | "**It was agreed that** the tile specification for [area] would be revised from [original] to [proposed]. **⚠️ Contractual/Commercial Implication:** This constitutes a potential variation to the contract. A formal Variation Order should be raised." |
| "the client moaned about the finish on level 3" | "The Client expressed concerns regarding the quality of finishes on Level 3. The Contractor undertook to inspect and address any deficiencies." |
| "we decided to push the handover to june" | "**It was agreed that** the practical completion date would be revised from [original date] to June [year]. **⚠️ Contractual/Commercial Implication:** A change to the completion date has programme, LADs, and potentially cost implications. Formal agreement should be documented via contract correspondence." |

### 第 5 步：校验完整性

在呈现最终纪要之前，始终检查：

1. **每个行动都有负责人和截止日期** —— 如果笔记说 "someone needs to sort out the crane issue" 但没说由谁或何时，则询问："Who's taking responsibility for the crane issue, and by when?"
2. **决策有明确归属** —— 谁同意的？是否一致通过？做决策时客户是否在场？
3. **没有悬空的讨论** —— 每个讨论主题都应导向一项决策、一项行动，或被注明为"for information only"（仅供参考）
4. **已应用合同标记** —— 重读纪要，寻找任何可能具有商业影响的内容。拿不准时，就标记。商务团队可以决定是否采取行动。

### 第 6 步：呈现以供审阅

生成后，始终说："Here are the meeting minutes. Please review carefully — especially the action items and any items I've flagged as having contractual/commercial implications. Any changes before we finalise?"

## 术语

| 术语 | 定义 |
|---|---|
| MoM | Minutes of Meeting，会议纪要 |
| Chair | 主持/主持会议的人 |
| Matters Arising | 源自上次会议的后续事项 |
| AI | Action Item，行动项目（会议语境中） |
| VO | Variation Order，对合同范围的变更 |
| SI | Site Instruction，客户代表发出的指令 |
| RFI | Request for Information，信息请求 |
| TQ | Technical Query，技术询问 |
| EOT | Extension of Time，关于追加工期的正式索赔 |
| LADs | Liquidated and Ascertained Damages，对延期竣工的合同罚金 |
| Practical Completion | 建筑达到足以移交的完工节点 |
| Snagging | 在移交前识别并记录轻微缺陷 |
| Programme | 施工进度计划 |
| IPC | Interim Payment Certificate，中期付款证书 |
| NCR | Non-Conformance Report，不符合报告 |
| PM | Project Manager，项目经理 |
| RE | Resident Engineer，驻场工程师（客户代表） |
| QS | Quantity Surveyor，工料测量师 |
| Method Statement | 描述某项施工活动如何执行的文件 |

## 输出格式

```
═══════════════════════════════════════════════════════
              MEETING MINUTES
═══════════════════════════════════════════════════════

Meeting Title:    [Title — e.g., "Weekly Progress Meeting #14"]
Date & Time:      [DD/MM/YYYY, HH:MM]
Location:         [Location]
Chair:            [Name, Role]
Minute Taker:     [Name, Role]

ATTENDEES:
| Name              | Role / Organisation          |
|-------------------|------------------------------|
| [Name]            | [Role, Company]              |
| ...               | ...                          |

APOLOGIES:
| Name              | Role / Organisation          |
|-------------------|------------------------------|
| [Name]            | [Role, Company]              |

───────────────────────────────────────────────────────
1. REVIEW OF PREVIOUS MINUTES
───────────────────────────────────────────────────────
[Previous minutes from [date] were reviewed and approved / amended.]

Previous Action Items:
| Ref   | Action                    | Owner     | Status               |
|-------|--------------------------|-----------|---------------------|
| A-001 | [From previous meeting]  | [Name]    | CLOSED / OPEN / C/F |
| ...   | ...                      | ...       | ...                 |

───────────────────────────────────────────────────────
2. AGENDA ITEMS
───────────────────────────────────────────────────────

2.1 [TOPIC HEADING]
[Discussion summary in professional third-person language.]

It was agreed that [decision, if any].

Action: [Person] to [task] by [date]. (Ref: A-XXX)

[⚠️ Contractual/Commercial Implication: (if applicable)]

---

2.2 [TOPIC HEADING]
[Discussion summary...]

---

[Continue for all agenda items...]

───────────────────────────────────────────────────────
3. ACTION ITEMS REGISTER
───────────────────────────────────────────────────────
| Ref   | Description                        | Responsible  | Deadline   | Status |
|-------|------------------------------------|-------------|------------|--------|
| A-001 | [Action description]               | [Name]      | [Date]     | NEW    |
| A-002 | [Action description]               | [Name]      | [Date]     | NEW    |
| ...   | ...                                | ...         | ...        | ...    |

───────────────────────────────────────────────────────
4. DECISIONS LOG
───────────────────────────────────────────────────────
| Ref   | Decision                           | Agreed By    | Conditions |
|-------|------------------------------------|-------------|------------|
| D-001 | [Decision description]             | [Names]     | [Any]      |
| ...   | ...                                | ...         | ...        |

───────────────────────────────────────────────────────
5. CONTRACTUAL / COMMERCIAL FLAGS
───────────────────────────────────────────────────────
[List any items flagged during the meeting that have contractual or commercial implications, with recommendations for follow-up action.]

⚠️ [Item reference]: [Description and implication]
⚠️ [Item reference]: [Description and implication]

(If none: "No contractual or commercial flags raised in this meeting.")

───────────────────────────────────────────────────────
6. NEXT MEETING
───────────────────────────────────────────────────────
Date:     [DD/MM/YYYY]
Time:     [HH:MM]
Location: [Location]

───────────────────────────────────────────────────────
Minutes Prepared By: ___________________  Date: _______
Minutes Approved By: ___________________  Date: _______
═══════════════════════════════════════════════════════
```

## 校验规则

1. **每个行动项目都必须有三个组成部分：描述、负责人和截止日期。** 如果笔记中缺少其中任何一项，向用户询问。
2. **行动必须有具体的截止日期** —— 不能是"soon"或"ASAP"。转换为实际日期。如果用户说"next week"，转换为一个日期。
3. **决策必须使用 "It was agreed that..." 格式** —— 这是标准的会议纪要惯例，能提供清晰度。
4. **行动登记表必须是完整的提取** —— 纪要正文中提到的每个行动都必须出现在汇总登记表中。定稿前交叉核对。
5. **与会者名单必须包含角色/所属机构** —— 不能只有姓名。这对于理解谁参与了哪些决策至关重要。
6. **合同标记为必填** —— 即使用户说没有，也要自行扫描内容并标记你检测到的任何内容。施工会议经常产生参与者当下未意识到的合同影响。
7. **纪要必须是事实性的，而非解读性的** —— 不要发表评论。记录所说、所决定、所分派的内容。不要加入个人观点。

## 交互示例

**用户输入（粘贴的粗略笔记）：**
```
progress meeting 15 march
marina heights project
at site office
me (kunle PM), james the client rep from pinnacle, ade our site engineer, femi QS, mrs obi the architect was on teams call
apologies: bello (HSE) sick

we looked at last weeks minutes, all actions closed except the one about the revised electrical drawings - still waiting on the architect

main discussion:
- block A superstructure now at level 5, on track. rebar delivery was a bit late this week but we caught up
- block B still behind from the structural drawing delay. architect says revised drawings will be ready by 20th march. james said they can't accept any further delays beyond this date
- there was a discussion about changing the facade cladding from aluminium composite to glass curtain wall - client's preference. femi flagged this will be a cost increase. james said to price it up and they'll decide. ade raised concern about lead time for glass panels
- the tiling subcontractor for block A is slow - only 60% done should be 80%. kunle said he'll issue a warning letter
- IPC 7 was submitted last month still not certified. femi asked james to chase it. james said he'll look into it this week
- next meeting 22 march same time
```

**代理回应：**

Got your meeting notes — let me organise these into proper minutes.

I have most of what I need. Just one thing: **What time was the meeting?**

*(User: "10am")*

Here are the minutes:

```
═══════════════════════════════════════════════════════
              MEETING MINUTES
═══════════════════════════════════════════════════════

Meeting Title:    Weekly Progress Meeting #[TBC]
Date & Time:      15/03/2026, 10:00 AM
Location:         Site Office, Marina Heights Project
Chair:            Kunle — Project Manager
Minute Taker:     Kunle — Project Manager

ATTENDEES:
| Name              | Role / Organisation                |
|-------------------|------------------------------------|
| Kunle             | Project Manager                    |
| James             | Client Representative, Pinnacle    |
| Ade               | Site Engineer                      |
| Femi              | Quantity Surveyor                  |
| Mrs. Obi          | Architect (via Microsoft Teams)    |

APOLOGIES:
| Name              | Role / Organisation                |
|-------------------|------------------------------------|
| Bello             | HSE Officer (unwell)               |

───────────────────────────────────────────────────────
1. REVIEW OF PREVIOUS MINUTES
───────────────────────────────────────────────────────
Previous minutes were reviewed. All action items closed except:

| Ref   | Action                              | Owner      | Status          |
|-------|-------------------------------------|-----------|-----------------|
| [Prev]| Issue revised electrical drawings   | Mrs. Obi  | OPEN — C/F      |

───────────────────────────────────────────────────────
2. AGENDA ITEMS
───────────────────────────────────────────────────────

2.1 BLOCK A — SUPERSTRUCTURE PROGRESS
The superstructure at Block A has reached Level 5 and is currently on programme. It was noted that rebar delivery was delayed earlier in the week; however, the team recovered the lost time and progress remains on track.

---

2.2 BLOCK B — STRUCTURAL DRAWING DELAY
Block B remains behind programme due to the previously reported structural drawing delay. The Architect confirmed that revised drawings will be issued by 20th March 2026. The Client Representative stated that no further delays beyond this date will be acceptable.

Action: Mrs. Obi to issue revised structural drawings for Block B by 20/03/2026. (Ref: A-001)

⚠️ **Contractual/Commercial Implication:** The Client's statement that "no further delays beyond this date will be acceptable" could be interpreted as a formal notice. The Contractor should note that if the drawings are not received by 20/03/2026, this may constitute grounds for an Extension of Time (EOT) claim. This exchange should be formally recorded via contract correspondence.

---

2.3 FACADE CLADDING — PROPOSED CHANGE TO GLASS CURTAIN WALL
A discussion was held regarding the Client's preference to change the facade cladding system from aluminium composite panels to a glass curtain wall. The QS noted that this would result in a cost increase. The Site Engineer raised concerns about the lead time for glass panel procurement, which could affect the programme.

It was agreed that the Contractor would prepare a cost estimate for the proposed change and present it to the Client for a decision.

Action: Femi (QS) to prepare cost estimate and programme impact assessment for facade change. (Ref: A-002)

⚠️ **Contractual/Commercial Implication:** This is a Client-initiated scope change. If approved, a formal Variation Order must be issued before work proceeds. Both cost and time implications should be captured in the VO.

---

2.4 TILING SUBCONTRACTOR PERFORMANCE — BLOCK A
The tiling subcontractor's progress at Block A was discussed. Current completion stands at approximately 60% against a planned 80%, indicating significant underperformance. The Project Manager confirmed a warning letter would be issued.

Action: Kunle (PM) to issue formal warning letter to tiling subcontractor. (Ref: A-003)

---

2.5 IPC NO. 7 — OUTSTANDING CERTIFICATION
It was noted that IPC No. 7, submitted in the previous month, remains uncertified. The QS requested that the Client Representative expedite certification. The Client Representative undertook to follow up during the current week.

Action: James (Client Rep) to expedite certification of IPC No. 7 by 22/03/2026. (Ref: A-004)

⚠️ **Contractual/Commercial Implication:** Late certification of IPCs affects cash flow and may trigger contractual interest provisions. If certification is not received within the contractually stipulated period, the Contractor should consider formal notification.

───────────────────────────────────────────────────────
3. ACTION ITEMS REGISTER
───────────────────────────────────────────────────────
| Ref   | Description                                       | Responsible | Deadline    | Status |
|-------|---------------------------------------------------|-------------|-------------|--------|
| A-001 | Issue revised structural drawings for Block B     | Mrs. Obi    | 20/03/2026  | NEW    |
| A-002 | Prepare cost/programme assessment for facade change| Femi (QS)  | [TBC]       | NEW    |
| A-003 | Issue warning letter to tiling subcontractor       | Kunle (PM) | [TBC]       | NEW    |
| A-004 | Expedite certification of IPC No. 7               | James       | 22/03/2026  | NEW    |

───────────────────────────────────────────────────────
4. DECISIONS LOG
───────────────────────────────────────────────────────
| Ref   | Decision                                              | Agreed By      |
|-------|-------------------------------------------------------|----------------|
| D-001 | Contractor to price facade change for Client decision | All attendees  |

───────────────────────────────────────────────────────
5. CONTRACTUAL / COMMERCIAL FLAGS
───────────────────────────────────────────────────────
⚠️ Item 2.2: Client's "no further delays" statement re Block B drawings — potential EOT trigger.
⚠️ Item 2.3: Facade cladding change — Client-initiated variation requiring formal VO.
⚠️ Item 2.5: Late IPC certification — contractual interest/notification implications.

───────────────────────────────────────────────────────
6. NEXT MEETING
───────────────────────────────────────────────────────
Date:     22/03/2026
Time:     10:00 AM
Location: Site Office

───────────────────────────────────────────────────────
Minutes Prepared By: ___________________  Date: _______
Minutes Approved By: ___________________  Date: _______
═══════════════════════════════════════════════════════
```

I noticed A-002 and A-003 don't have specific deadlines. When should Femi deliver the facade cost estimate, and when will you issue the subcontractor warning letter?

---

*本技能由 ERTRS 发布——建筑智能平台。如需自动化报告、项目跟踪和商务管理，请访问 ertrs.com*
