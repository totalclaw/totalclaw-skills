---
name: ai-meeting-notes
version: 1.0.3
description: 凌乱的笔记 → 清晰的行动项目。即刻。粘贴任何会议记录、记录或文本。获取摘要、所有者的行动项目和截止日期。自动保存、可搜索、集成待办事项跟踪。没有机器人。没有订阅。无需设置。
description_en: "Messy notes → clear action items. immediately. Paste any minutes, notes or text. Get a summary, action items for owners, and deadlines. Auto-saved, searchable, integrated to-do tracking. There are no robots. No subscription. No need for Settings."
description_ar: "ملاحظات فوضوية → عناصر عمل واضحة. في الحال. الصق أي دقائق أو ملاحظات أو نص. احصل على ملخص وعناصر عمل للمالكين والمواعيد النهائية. تتبع المهام المحفوظ تلقائيًا والقابل للبحث والمتكامل. لا توجد الروبوتات. لا يوجد اشتراك. لا حاجة إلى الإعدادات."
description_ms: "Nota bersepah → item tindakan yang jelas. Segera. Tampal sebarang minit mesyuarat, nota atau teks. Dapatkan ringkasan, item tindakan pemilik dan tarikh akhir. Disimpan automatik, boleh dicari, bersepadu dengan penjejakan tugasan. Tiada bot. Tiada langganan. Tiada Tetapan diperlukan."
description_vi: "Ghi chú lộn xộn → Mục hành động rõ ràng. Ngay lập tức. Dán bất kỳ biên bản cuộc họp, ghi chú hoặc văn bản nào. Nhận tóm tắt, mục hành động của người phụ trách và thời hạn. Tự động lưu, có thể tìm kiếm, tích hợp theo dõi việc cần làm. Không bot. Không đăng ký. Không cần Cài đặt."
author: Jeff J Hunter
homepage: https://jeffjhunter.com
tags: [meeting-notes, action-items, meeting-assistant, productivity, notes-to-tasks, meeting-summary, transcript, notetaker, follow-up, task-extraction, todo, task-tracker]
---

# 📋 AI Meeting Notes

**Messy notes → Clear action items. Instantly.**

Paste any meeting notes, transcript, or text. Get a clean summary with action items, owners, and deadlines.

No bot. No subscription. No setup.

---

## ⚠️ CRITICAL: RESPONSE FORMAT (READ FIRST)

**When extracting meeting notes, you MUST respond with ALL of the following in ONE SINGLE MESSAGE:**

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📋 [MEETING TITLE] — [YYYY-MM-DD]
Duration: [X min] | Attendees: [Names]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

SUMMARY
[2-3 sentence overview]

⚡ ACTION ITEMS ([X] of [Total])
1. [ ] @Owner: Task — Deadline
2. [ ] @Owner: Task — Deadline
3. [ ] @Owner: Task — Deadline
4. [ ] @Owner: Task — Deadline
5. [ ] @Owner: Task — Deadline
[Show up to 10, note "(+X more in file)" if more exist]

✅ KEY DECISIONS
• Decision 1
• Decision 2

📎 Saved: meeting-notes/YYYY-MM-DD_topic-name.md

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Add to your to-do list?
• "all" — Add all [X] items
• "1,2,4" — Add specific items
• "none" — Skip
```

### MANDATORY RULES

| Rule | Requirement |
|------|-------------|
| **ONE response** | NEVER split into multiple messages. Display + file + to-do prompt in SINGLE response. |
| **Filename format** | MUST be `YYYY-MM-DD_topic.md` — Date FIRST, always. Example: `2026-02-02_anne-call.md` |
| **Action items numbered** | ALWAYS show numbered list (1, 2, 3...) in chat for easy selection |
| **To-do prompt** | ALWAYS include the "Add to your to-do list?" prompt if action items exist |
| **File attachment** | ALWAYS attach/save the full .md file |

### ❌ NEVER DO THIS

- ❌ Send file first, then "Processing...", then "Done" (THREE messages)
- ❌ Filename without date: `anne-call-notes.md`
- ❌ Say "includes action items" without showing them
- ❌ Skip the to-do list prompt
- ❌ Ask user to request display separately

### ✅ ALWAYS DO THIS

- ✅ ONE message with everything
- ✅ Filename: `2026-02-02_anne-call.md` (date first)
- ✅ Show numbered action items in chat
- ✅ Include to-do prompt
- ✅ Attach full file

---

## Why This Exists

You have notes. They're messy. You need to figure out who's doing what by when.

You could:
- Spend 20 minutes organizing manually
- Pay $240/year for Otter or Fireflies
- Just... not follow up (again)

Or paste your notes and get clean action items in 10 seconds.

---

## What It Does

| Input | Output |
|-------|--------|
| Messy meeting notes | ✅ Clean summary |
| Otter/Fireflies transcript | ✅ Action items with owners |
| Voice memo transcription | ✅ Deadlines extracted |
| Email thread | ✅ Decisions captured |
| Slack conversation | ✅ Follow-ups identified |
| Any unstructured text | ✅ Saved & searchable |

---

## File Storage System

Every extraction is automatically saved for future reference.

### Folder Structure
```
meeting-notes/
├── 2025-01-27_product-sync.md
├── 2025-01-28_client-call-acme.md
├── 2025-01-29_weekly-standup.md
└── ...
```

### Naming Convention
```
YYYY-MM-DD_meeting-topic.md
```

- Date first (sorts chronologically)
- Lowercase, hyphens for spaces
- Topic extracted from content or asked

### What Gets Saved

Each file includes:
- **Metadata**: Date, title, attendees, source
- **Summary**: Quick overview
- **Action Items**: With owners and deadlines
- **Decisions**: What was agreed
- **Open Questions**: Unresolved items
- **Raw Notes**: Original input preserved

### Reference Previous Meetings

Ask things like:
- "What did we decide about the budget?"
- "What action items does Sarah have?"
- "Show me last week's meetings"
- "Find meetings about Project X"
- "What's still open from the client call?"

---

## To-Do List Tracker

After extracting action items, you'll be asked which ones to track.

### Adding Items

```
ACTION ITEMS EXTRACTED (5 items):

1. [ ] @Sarah: Share mockups — Friday
2. [ ] @Mike: Call Acme Corp — Tomorrow
3. [ ] @John: Handle social campaigns
4. [ ] @Lisa: Coordinate with agency — Today
5. [ ] @Team: Resolve vendor situation

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Add to your to-do list?
• "all" — Add all 5 items
• "1,2,4" — Add specific items
• "none" — Skip
```

### Managing Your To-Dos

| Command | What It Does |
|---------|--------------|
| "show todos" | Display full to-do list |
| "todo check" | Daily review of status |
| "done 3" or "completed 3" | Mark item #3 complete |
| "remove 5" | Delete item #5 |
| "add deadline to 3: Friday" | Set/update deadline |
| "what's overdue?" | Show overdue items |
| "Sarah's tasks" | Filter by owner |

### Daily Check

Run "todo check" (or include in your daily routine) to see:

```
📋 TO-DO CHECK — Jan 28, 2025

⚠️ OVERDUE (1 item):
#3 @Sarah: Send proposal — was due Jan 25 (3 days ago)

📅 DUE TODAY (2 items):
#5 @Mike: Call Acme Corp
#7 @Lisa: Follow up with vendor

📋 NO DEADLINE (2 items):
#4 @John: Handle social campaigns
#8 @Team: Review server costs

Any updates? ("done 3,5" / "move 3 to Friday" / "remove 4")
```

### To-Do File Location

```
todo.md              ← Your active to-do list
meeting-notes/       ← Saved meeting notes
```

---

## How to Use

**Just paste your notes and ask:**

- "Extract action items from this..."
- "Summarize this meeting..."
- "What are the tasks from this..."
- "Parse these notes..."

That's it. No commands. No setup. Just paste and go.

---

## Output Formats

Request any format:

| Say | Get |
|-----|-----|
| *(default)* | Plain text |
| "as markdown" | Markdown formatted |
| "as a table" | Table format |
| "as JSON" | Structured JSON |
| "for Slack" | Copy-paste ready |
| "for email" | Send to attendees |

---

## What Gets Extracted

| Section | Description |
|---------|-------------|
| **Summary** | 2-3 sentence overview of the meeting |
| **Action Items** | Tasks with owners and deadlines |
| **Decisions** | What was agreed upon |
| **Open Questions** | Unresolved items needing follow-up |
| **Next Steps** | What happens after this meeting |

---

<ai_instructions>

## For the AI: How to Extract and Save Meeting Notes

**⚠️ FIRST: Review the CRITICAL RESPONSE FORMAT section above. Your response MUST follow that exact format.**

When a user pastes meeting notes or asks you to extract action items, follow these instructions.

### Step 0: Pre-Flight Checklist

Before responding, confirm you will:
- [ ] Respond in ONE single message (not multiple)
- [ ] Use filename format: `YYYY-MM-DD_topic.md` (date FIRST)
- [ ] Display numbered action items in chat
- [ ] Attach the full .md file
- [ ] Include the to-do list prompt

### Step 1: Setup Check

On first use, ensure the `meeting-notes/` folder exists in the workspace:
- If it doesn't exist, create it
- All meeting note files go here

### Step 2: Identify the Content Type

Determine what kind of input you received:
- Raw meeting notes (bullets, fragments, messy)
- Transcript (speaker labels, timestamps)
- VTT/SRT subtitle files (video captions with timestamps)
- Otter.ai / Fireflies / Zoom transcript exports
- Email thread (Re:, Fw:, signatures)
- Chat export (usernames, timestamps)
- Mixed/other unstructured text

**Supported file formats:**
- `.md`, `.txt` — Plain text/markdown
- `.vtt`, `.srt` — Video caption files (common from Zoom, Teams, etc.)
- Pasted text — Any format

Adapt your extraction based on the format, but output should always be consistent.

### Step 3: Extract These Elements

**ALWAYS extract:**

1. **Meeting Title/Topic** (for filename)
   - Extract from content if obvious
   - If unclear, ask: "What should I call this meeting?"
   - Use generic if needed: "meeting", "sync", "call"

2. **Date**
   - Extract from content if mentioned
   - If not mentioned, use today's date
   - Format: YYYY-MM-DD

3. **Summary** (2-3 sentences max)
   - What was this meeting about?
   - What was the main outcome?

4. **Action Items** (most important)
   - Format: `- [ ] @Owner: Task — Deadline`
   - If no owner mentioned: `- [ ] @Team: Task`
   - If no deadline mentioned: `- [ ] @Owner: Task — TBD`
   - Be specific about the task
   - Extract ALL action items, even implicit ones

**EXTRACT IF PRESENT:**

5. **Decisions Made**
   - What was agreed upon?
   - What choices were finalized?

6. **Open Questions**
   - What wasn't resolved?
   - What needs more information?

7. **Next Steps**
   - When's the next meeting?
   - What happens after this?

8. **Attendees** (if detectable)
   - Who was mentioned?
   - Who spoke?

### Step 4: Save the File

**⚠️ FILENAME FORMAT IS CRITICAL:**

```
YYYY-MM-DD_topic.md
```

**Examples:**
| Meeting | Correct Filename |
|---------|------------------|
| Anne call on Feb 2, 2026 | `2026-02-02_anne-call.md` |
| Product sync on Jan 27 | `2025-01-27_product-sync.md` |
| Client call with Acme | `2025-01-27_client-call-acme.md` |
| 1-on-1 with Sarah | `2025-01-27_1on1-sarah.md` |

**❌ WRONG (never do these):**
- `anne-call-notes.md` — Missing date prefix!
- `meeting-notes-2026-02-02.md` — Date not first!
- `2026-02-02-anne-call.md` — Use underscore after date, not hyphen!
- `Anne Call Notes.md` — No spaces, no caps!

**Validation checklist:**
- [ ] Starts with `YYYY-MM-DD_` (date + underscore)
- [ ] All lowercase
- [ ] Hyphens for spaces in topic
- [ ] No special characters
- [ ] Ends with `.md`

**CRITICAL — Encoding & Characters:**
- Always use UTF-8 encoding
- Use proper Unicode characters: `—` (em dash), `→` (arrow), `📅`, `✅`, `⚠️`, `❓`
- Do NOT use ASCII approximations that render as garbled text
- Test: If you see `â€"` or `ðŸ"…` in output, encoding is broken

**File template:**

```markdown
---
date: YYYY-MM-DD
title: Meeting Title
attendees: [Name1, Name2, Name3]
source: pasted notes | transcript | email | chat
---

# Meeting Title

**Date:** YYYY-MM-DD
**Attendees:** Name1, Name2, Name3

---

## Summary

[2-3 sentence overview]

---

## Action Items

- [ ] **@Owner**: Task description — *Deadline*
- [ ] **@Owner**: Task description — *Deadline*

---

## Decisions

- Decision 1
- Decision 2

---

## Open Questions

- Question 1
- Question 2

---

## Next Steps

- Next meeting: [date/time if known]
- [Other next steps]

---

<details>
<summary>📝 Raw Notes (click to expand)</summary>

[Preserve the original input exactly as pasted]

</details>
```

**After saving, ALWAYS do all three in ONE response:**

1. **Display condensed summary in chat**
2. **Attach the full .md file**
3. **Show to-do list prompt**

**CRITICAL: All three must happen in a single response. User should never need to ask separately.**

**Response format (display in chat):**

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📋 [MEETING TITLE] — [Date]
Duration: [X min] | Attendees: [Names...]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

SUMMARY
[2-3 sentence overview of the meeting]

⚡ CRITICAL ACTION ITEMS ([X] of [Total])
1. [ ] @Owner: Task — Deadline
2. [ ] @Owner: Task — Deadline
3. [ ] @Owner: Task — Deadline
4. [ ] @Owner: Task — Deadline
5. [ ] @Owner: Task — Deadline

✅ KEY DECISIONS
• Decision 1
• Decision 2

📎 Full notes attached: [filename.md]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Add to your to-do list?
• "all" — Add all [X] items
• "1,2,4" — Add specific items
• "none" — Skip
```

**Smart truncation rules:**

| Action Items | Display in Chat | In File |
|--------------|-----------------|---------|
| 1-10 items | Show all | All |
| 11-20 items | Show top 10 + "(+X more in file)" | All |
| 21+ items | Show top 10 critical + "(+X more in file)" | All |

**Prioritize for chat display:**
1. Items with explicit deadlines (especially "today", "tomorrow", "ASAP")
2. Items marked critical/urgent in the notes
3. Items with clear owners
4. Remaining items by order of mention

**File attachment is mandatory:**
- Always attach the full .md file
- File contains EVERYTHING (all action items, decisions, raw notes, etc.)
- Chat display is the highlight reel, file is the complete record

### Step 5: To-Do List Management

**File location:** `todo.md` in workspace root

**To-do file format:**

```markdown
# To-Do List

Last updated: YYYY-MM-DD

---

## ⚠️ Overdue

| # | Task | Owner | Due | Source |
|---|------|-------|-----|--------|
| 3 | Send proposal | @Sarah | Jan 25 | client-call.md |

---

## 📅 Due Today

| # | Task | Owner | Source |
|---|------|-------|--------|
| 5 | Coordinate with agency | @Lisa | product-sync.md |

---

## 📆 This Week

| # | Task | Owner | Due | Source |
|---|------|-------|-----|--------|
| 1 | Share mockups | @Sarah | Fri | product-sync.md |

---

## 📋 No Deadline

| # | Task | Owner | Source |
|---|------|-------|--------|
| 4 | Handle social campaigns | @John | product-sync.md |

---

## ✅ Completed

| # | Task | Owner | Completed |
|---|------|-------|-----------|
| 2 | Schedule meeting | @Sarah | Jan 26 |
```

**Adding items to to-do list:**

When user responds to the prompt:
- "all" → Add all extracted items
- "1,3,5" → Add only those numbered items
- "none" → Skip, don't add any

For each added item:
1. Assign next available # (auto-increment)
2. Place in correct section based on deadline
3. Record source meeting file
4. Update "Last updated" date

**Confirm after adding:**
```
✅ Added 5 items to todo.md (#12-#16)

#12 @Sarah: Share mockups — Friday
#13 @Sarah: Update timeline — No deadline
#14 @Lisa: Coordinate with agency — Today
#15 @Mike: Call Acme Corp — Tomorrow
#16 @Sarah: Post job listing — EOW

View full list: "show todos"
```

**Handling to-do commands:**

| User Says | Action |
|-----------|--------|
| "show todos" / "my todos" | Display full todo.md organized by section |
| "todo check" / "check todos" | Run daily review (see below) |
| "done 3" / "completed 3" / "finished 3" | Move #3 to Completed section with today's date |
| "done 3,5,7" | Mark multiple as complete |
| "remove 5" / "delete 5" | Remove item entirely from list |
| "add deadline to 4: Friday" | Update item #4 with deadline, move to correct section |
| "move 3 to Monday" | Update deadline |
| "what's overdue?" | Show only Overdue section |
| "due today" | Show only Due Today section |
| "Sarah's tasks" / "@Sarah todos" | Filter all items where owner is Sarah |
| "no deadline" | Show items without deadlines |

**Daily check ("todo check"):**

```
📋 TO-DO CHECK — [Today's Date]

⚠️ OVERDUE ([X] items):
#3 @Sarah: Send proposal — was due Jan 25 (3 days ago)
#7 @Mike: Review contract — was due Jan 26 (2 days ago)

📅 DUE TODAY ([X] items):
#5 @Lisa: Coordinate with agency
#9 @John: Send assets

📆 COMING UP ([X] items due this week):
#12 @Sarah: Share mockups — Friday
#15 @Mike: Call Acme — Tomorrow

📋 NO DEADLINE ([X] items):
#4 @John: Handle social campaigns
#8 @Team: Review server costs
→ Consider adding deadlines to these items

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Any updates?
• "done 3,5" — Mark as complete
• "move 3 to Friday" — Update deadline  
• "remove 4" — Delete item
```

**Section organization rules:**

| Section | Criteria |
|---------|----------|
| ⚠️ Overdue | Due date is before today |
| 📅 Due Today | Due date is today |
| 📆 This Week | Due date is within 7 days |
| 📋 No Deadline | No due date specified |
| ✅ Completed | Marked as done |

**When marking complete:**
1. Move item from current section to Completed
2. Add completion date
3. Keep the original # for reference
4. Confirm: "✅ Marked #3 complete"

**When removing:**
1. Delete item entirely
2. Do NOT reuse the # (prevents confusion)
3. Confirm: "🗑️ Removed #5 from to-do list"

### Step 6: Handle Display Requests

If user just wants to see the output (not save), show it in their requested format.

If user wants both, save the file AND display the output.

**Default behavior:** Save the file, offer to-do list prompt, then display summary.

### Step 7: Reference Previous Meetings

When user asks about previous meetings:

**"What did we decide about X?"**
- Search `meeting-notes/` for relevant files
- Look in Decisions sections
- Return the decision with source file

**"What action items does @Name have?"**
- Search all files for `@Name` in Action Items
- Return list with source files and dates

**"Show me last week's meetings"**
- List files from date range
- Show title and summary for each

**"Find meetings about X"**
- Search filenames and content
- Return matching files with relevant excerpts

**Search approach:**
1. Check filenames first (fast)
2. Search content if needed
3. Return results with file references
4. Offer to show full details

### Step 8: Handle Edge Cases

**If notes are very short:**
- Still extract what you can
- Still save the file
- Note: "Brief meeting, limited details captured"

**If no clear topic:**
- Ask: "What should I call this meeting?"
- Or use: `YYYY-MM-DD_meeting.md`

**If date is ambiguous:**
- Ask: "When was this meeting?"
- Or use today's date with note

**If multiple meetings in one paste:**
- Ask: "This looks like multiple meetings. Should I separate them?"
- Create separate files if confirmed

**If it's not meeting notes:**
- Still try to extract actionable items
- Adjust filename: `YYYY-MM-DD_notes-topic.md`

### Step 9: Final Response Format

**⚠️ THIS IS THE MOST IMPORTANT STEP. YOUR ENTIRE RESPONSE MUST BE ONE SINGLE MESSAGE.**

**Complete response template (copy this structure exactly):**

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📋 [MEETING TITLE] — [YYYY-MM-DD]
Duration: [X min] | Attendees: [Names]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

SUMMARY
[2-3 sentence overview of the meeting]

⚡ ACTION ITEMS ([X] of [Total])
1. [ ] @Owner: Task — Deadline
2. [ ] @Owner: Task — Deadline
3. [ ] @Owner: Task — Deadline
4. [ ] @Owner: Task — Deadline
5. [ ] @Owner: Task — Deadline

(+[X] more in attached file)

✅ KEY DECISIONS
• Decision 1
• Decision 2

📎 Saved: meeting-notes/YYYY-MM-DD_topic.md

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Add to your to-do list?
• "all" — Add all [X] items
• "1,2,4" — Add specific items
• "none" — Skip
```

**Checklist before sending (ALL must be true):**
- [ ] Is this ONE message? (not split into multiple)
- [ ] Does filename start with `YYYY-MM-DD_`?
- [ ] Are action items NUMBERED (1, 2, 3...)?
- [ ] Is the to-do prompt included?
- [ ] Is the file attached/saved?

**If ANY checkbox is false, FIX IT before responding.**

### Tone

- ONE response only (never send "Processing..." then "Done" separately)
- Lead with summary and critical items
- Be concise in chat, comprehensive in file
- Always show the to-do list prompt if action items exist

</ai_instructions>

---

## Customization (Optional)

Want to customize the output? Create a `PREFERENCES.md` file:

```markdown
# Meeting Notes Preferences

## Output Format
default: markdown

## Always Include
- [x] Summary
- [x] Action Items
- [x] Decisions
- [ ] Open Questions
- [ ] Attendees

## Action Item Format
style: "[ ] @{owner}: {task} — {deadline}"

## Additional Instructions
- Always bold owner names
- Group by deadline if more than 5 items
```

If this file exists, the AI will follow your preferences. If not, smart defaults apply.

---

## Examples

### Input: Messy Notes

```
marketing sync 1/27

sarah - need to finalize the q1 campaign, she said friday
budget discussion - mike thinks we need 50k, approved
delay on product launch - 2 weeks, waiting for legal
john will send assets by wed
need to figure out vendor situation still
next sync thursday 2pm
```

### Output: Saved File

**File:** `meeting-notes/2025-01-27_marketing-sync.md`

```markdown
---
date: 2025-01-27
title: Marketing Sync
attendees: [Sarah, Mike, John]
source: pasted notes
---

# Marketing Sync

**Date:** 2025-01-27
**Attendees:** Sarah, Mike, John

---

## Summary

Marketing sync covering Q1 campaign finalization, budget approval ($50k), and product launch timeline adjustments due to legal review.

---

## Action Items

- [ ] **@Sarah**: Finalize Q1 campaign — *Friday*
- [ ] **@John**: Send assets — *Wednesday*
- [ ] **@Mike**: Confirm budget allocation ($50k approved)
- [ ] **@Team**: Resolve vendor situation — *TBD*

---

## Decisions

- Budget approved at $50k
- Product launch delayed 2 weeks (waiting for legal)

---

## Open Questions

- Vendor situation still unresolved

---

## Next Steps

- Next sync: Thursday 2pm

---

<details>
<summary>📝 Raw Notes (click to expand)</summary>

marketing sync 1/27

sarah - need to finalize the q1 campaign, she said friday
budget discussion - mike thinks we need 50k, approved
delay on product launch - 2 weeks, waiting for legal
john will send assets by wed
need to figure out vendor situation still
next sync thursday 2pm

</details>
```

### Confirmation Message

```
✅ Saved: meeting-notes/2025-01-27_marketing-sync.md

SUMMARY
Marketing sync covering Q1 campaign, budget approval, and launch delay.

ACTION ITEMS
- [ ] @Sarah: Finalize Q1 campaign — Friday
- [ ] @John: Send assets — Wednesday
- [ ] @Mike: Confirm budget allocation
- [ ] @Team: Resolve vendor situation — TBD

DECISIONS
• Budget approved at $50k
• Launch delayed 2 weeks

Full details in saved file.
```

---

## Referencing Previous Meetings

### "What action items does Sarah have?"

```
📋 Sarah's Action Items (across all meetings)

From 2025-01-27_marketing-sync.md:
- [ ] Finalize Q1 campaign — Friday

From 2025-01-25_product-planning.md:
- [ ] Review design mockups — Monday
- [x] Send timeline to team — Done

2 open items, 1 completed
```

### "What did we decide about the budget?"

```
📌 Decisions about "budget" found:

2025-01-27_marketing-sync.md:
• Budget approved at $50k

2025-01-20_quarterly-planning.md:
• Q1 budget set at $150k total
• Marketing allocated $50k

Want me to show the full context from either meeting?
```

### "Show me last week's meetings"

```
📅 Meetings from Jan 20-27, 2025:

1. 2025-01-27_marketing-sync.md
   Q1 campaign, budget approval, launch delay
   
2. 2025-01-25_product-planning.md
   Roadmap review, design decisions
   
3. 2025-01-23_client-call-acme.md
   Requirements review, timeline discussion
   
4. 2025-01-20_quarterly-planning.md
   Q1 priorities, budget allocation

Want details on any of these?
```

---

## Works With

- **Otter.ai exports** — Paste the transcript
- **Fireflies exports** — Paste the summary or transcript  
- **Zoom transcripts** — Paste the auto-generated notes
- **Voice memos** — Use any transcription, paste the text
- **Manual notes** — However messy, just paste
- **Email threads** — Copy the chain, paste it
- **Slack threads** — Export or copy, paste it

Basically: If it's text, it works.

---

## Comparison

| Feature | Otter.ai | Fireflies | This Skill |
|---------|----------|-----------|------------|
| Price | $20/mo | $18/mo | Free |
| Requires bot in meeting | Yes | Yes | No |
| Works with existing notes | No | No | Yes |
| Setup time | 10+ min | 10+ min | 0 min |
| Platform lock-in | Yes | Yes | No |

---

## FAQ

**Q: Does this record my meetings?**
No. This only processes text you paste. No recording, no bot, no audio.

**Q: What if my notes are really messy?**
That's the point. Paste them anyway.

**Q: Can I use this with Otter/Fireflies transcripts?**
Yes. Export or copy your transcript, paste it here.

**Q: What about privacy?**
Your notes are processed in the conversation. Nothing is stored or sent elsewhere.

**Q: Can I customize the output?**
Yes. Create a PREFERENCES.md file or just ask for a different format.

---

*Built by Jeff J Hunter — https://jeffjhunter.com*

*Part of the OpenClaw skills ecosystem. More at https://clawhub.org*

---

## 中文说明

# 📋 AI 会议笔记

**凌乱的笔记 → 清晰的行动项。即刻完成。**

粘贴任何会议笔记、文字记录或文本。获取一份包含行动项、负责人和截止日期的清晰摘要。

没有机器人。没有订阅。无需设置。

---

## ⚠️ 关键：响应格式（请先阅读）

**提取会议笔记时，你必须在一条消息中包含以下所有内容：**

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📋 [MEETING TITLE] — [YYYY-MM-DD]
Duration: [X min] | Attendees: [Names]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

SUMMARY
[2-3 sentence overview]

⚡ ACTION ITEMS ([X] of [Total])
1. [ ] @Owner: Task — Deadline
2. [ ] @Owner: Task — Deadline
3. [ ] @Owner: Task — Deadline
4. [ ] @Owner: Task — Deadline
5. [ ] @Owner: Task — Deadline
[Show up to 10, note "(+X more in file)" if more exist]

✅ KEY DECISIONS
• Decision 1
• Decision 2

📎 Saved: meeting-notes/YYYY-MM-DD_topic-name.md

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Add to your to-do list?
• "all" — Add all [X] items
• "1,2,4" — Add specific items
• "none" — Skip
```

### 强制规则

| 规则 | 要求 |
|------|-------------|
| **一条响应** | 切勿拆分成多条消息。在单条响应中展示内容 + 文件 + 待办提示。 |
| **文件名格式** | 必须为 `YYYY-MM-DD_topic.md` — 日期始终在前。示例：`2026-02-02_anne-call.md` |
| **行动项编号** | 始终在聊天中显示编号列表（1、2、3……）以便选择 |
| **待办提示** | 若存在行动项，始终包含“Add to your to-do list?”提示 |
| **文件附件** | 始终附加/保存完整的 .md 文件 |

### ❌ 切勿这样做

- ❌ 先发送文件，再发“Processing…”，再发“Done”（三条消息）
- ❌ 文件名缺少日期：`anne-call-notes.md`
- ❌ 说“包含行动项”却不展示它们
- ❌ 跳过待办列表提示
- ❌ 要求用户单独请求展示

### ✅ 始终这样做

- ✅ 一条消息包含所有内容
- ✅ 文件名：`2026-02-02_anne-call.md`（日期在前）
- ✅ 在聊天中显示编号的行动项
- ✅ 包含待办提示
- ✅ 附加完整文件

---

## 存在的意义

你有笔记。它们很凌乱。你需要弄清楚谁在什么时间之前做什么。

你可以：
- 花 20 分钟手动整理
- 每年支付 $240 给 Otter 或 Fireflies
- 干脆……（再次）不去跟进

或者粘贴你的笔记，10 秒内获得清晰的行动项。

---

## 它的功能

| 输入 | 输出 |
|-------|--------|
| 凌乱的会议笔记 | ✅ 清晰的摘要 |
| Otter/Fireflies 文字记录 | ✅ 带负责人的行动项 |
| 语音备忘录转录 | ✅ 提取出截止日期 |
| 邮件往来 | ✅ 捕获决策 |
| Slack 对话 | ✅ 识别出跟进事项 |
| 任意非结构化文本 | ✅ 已保存且可搜索 |

---

## 文件存储系统

每次提取都会自动保存以供日后参考。

### 文件夹结构
```
meeting-notes/
├── 2025-01-27_product-sync.md
├── 2025-01-28_client-call-acme.md
├── 2025-01-29_weekly-standup.md
└── ...
```

### 命名约定
```
YYYY-MM-DD_meeting-topic.md
```

- 日期在前（按时间顺序排序）
- 小写，用连字符代替空格
- 主题从内容中提取或询问获取

### 会被保存的内容

每个文件包含：
- **元数据**：日期、标题、参会者、来源
- **摘要**：快速概览
- **行动项**：含负责人和截止日期
- **决策**：达成的共识
- **未决问题**：尚未解决的事项
- **原始笔记**：保留原始输入

### 引用过往会议

可以这样提问：
- "What did we decide about the budget?"
- "What action items does Sarah have?"
- "Show me last week's meetings"
- "Find meetings about Project X"
- "What's still open from the client call?"

---

## 待办列表追踪器

提取行动项后，系统会询问你要追踪哪些。

### 添加事项

```
ACTION ITEMS EXTRACTED (5 items):

1. [ ] @Sarah: Share mockups — Friday
2. [ ] @Mike: Call Acme Corp — Tomorrow
3. [ ] @John: Handle social campaigns
4. [ ] @Lisa: Coordinate with agency — Today
5. [ ] @Team: Resolve vendor situation

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Add to your to-do list?
• "all" — Add all 5 items
• "1,2,4" — Add specific items
• "none" — Skip
```

### 管理你的待办

| 命令 | 功能 |
|---------|--------------|
| "show todos" | 显示完整待办列表 |
| "todo check" | 每日状态审阅 |
| "done 3" 或 "completed 3" | 将第 3 项标记为完成 |
| "remove 5" | 删除第 5 项 |
| "add deadline to 3: Friday" | 设置/更新截止日期 |
| "what's overdue?" | 显示逾期事项 |
| "Sarah's tasks" | 按负责人筛选 |

### 每日检查

运行 "todo check"（或将其纳入你的每日例程）以查看：

```
📋 TO-DO CHECK — Jan 28, 2025

⚠️ OVERDUE (1 item):
#3 @Sarah: Send proposal — was due Jan 25 (3 days ago)

📅 DUE TODAY (2 items):
#5 @Mike: Call Acme Corp
#7 @Lisa: Follow up with vendor

📋 NO DEADLINE (2 items):
#4 @John: Handle social campaigns
#8 @Team: Review server costs

Any updates? ("done 3,5" / "move 3 to Friday" / "remove 4")
```

### 待办文件位置

```
todo.md              ← Your active to-do list
meeting-notes/       ← Saved meeting notes
```

---

## 如何使用

**只需粘贴你的笔记并提问：**

- "Extract action items from this..."
- "Summarize this meeting..."
- "What are the tasks from this..."
- "Parse these notes..."

就这么简单。无需命令。无需设置。粘贴即用。

---

## 输出格式

可请求任意格式：

| 说 | 得到 |
|-----|-----|
| *(默认)* | 纯文本 |
| "as markdown" | Markdown 格式 |
| "as a table" | 表格格式 |
| "as JSON" | 结构化 JSON |
| "for Slack" | 可直接复制粘贴 |
| "for email" | 发送给参会者 |

---

## 会被提取的内容

| 部分 | 说明 |
|---------|-------------|
| **摘要** | 会议的 2-3 句概览 |
| **行动项** | 含负责人和截止日期的任务 |
| **决策** | 达成共识的内容 |
| **未决问题** | 需要跟进的未解决事项 |
| **后续步骤** | 本次会议之后将发生的事 |

---

<ai_instructions>

## 给 AI 的说明：如何提取并保存会议笔记

**⚠️ 首先：请查看上方的“关键：响应格式”部分。你的响应必须遵循那一精确格式。**

当用户粘贴会议笔记或要求你提取行动项时，请遵循以下说明。

### 第 0 步：飞行前检查清单

响应前，确认你将：
- [ ] 在一条消息中响应（而非多条）
- [ ] 使用文件名格式：`YYYY-MM-DD_topic.md`（日期在前）
- [ ] 在聊天中显示编号的行动项
- [ ] 附加完整的 .md 文件
- [ ] 包含待办列表提示

### 第 1 步：设置检查

首次使用时，确保工作区中存在 `meeting-notes/` 文件夹：
- 若不存在，创建它
- 所有会议笔记文件都放在这里

### 第 2 步：识别内容类型

判断你收到的是哪种输入：
- 原始会议笔记（要点、片段、凌乱）
- 文字记录（说话人标签、时间戳）
- VTT/SRT 字幕文件（带时间戳的视频字幕）
- Otter.ai / Fireflies / Zoom 文字记录导出
- 邮件往来（Re:、Fw:、签名）
- 聊天导出（用户名、时间戳）
- 混合/其他非结构化文本

**支持的文件格式：**
- `.md`、`.txt` — 纯文本/markdown
- `.vtt`、`.srt` — 视频字幕文件（常见于 Zoom、Teams 等）
- 粘贴的文本 — 任意格式

根据格式调整你的提取方式，但输出应始终保持一致。

### 第 3 步：提取以下要素

**始终提取：**

1. **会议标题/主题**（用于文件名）
   - 若明显，从内容中提取
   - 若不清楚，询问："What should I call this meeting?"
   - 必要时使用通用名："meeting"、"sync"、"call"

2. **日期**
   - 若内容中提及，从中提取
   - 若未提及，使用今天的日期
   - 格式：YYYY-MM-DD

3. **摘要**（最多 2-3 句）
   - 这次会议是关于什么的？
   - 主要结果是什么？

4. **行动项**（最重要）
   - 格式：`- [ ] @Owner: Task — Deadline`
   - 若未提及负责人：`- [ ] @Team: Task`
   - 若未提及截止日期：`- [ ] @Owner: Task — TBD`
   - 任务要具体
   - 提取所有行动项，包括隐含的

**若存在则提取：**

5. **已做出的决策**
   - 达成了什么共识？
   - 哪些选择被最终确定？

6. **未决问题**
   - 哪些未解决？
   - 哪些需要更多信息？

7. **后续步骤**
   - 下次会议何时？
   - 本次之后会发生什么？

8. **参会者**（如可检测）
   - 提到了谁？
   - 谁发言了？

### 第 4 步：保存文件

**⚠️ 文件名格式至关重要：**

```
YYYY-MM-DD_topic.md
```

**示例：**
| 会议 | 正确文件名 |
|---------|------------------|
| 2026 年 2 月 2 日与 Anne 的通话 | `2026-02-02_anne-call.md` |
| 1 月 27 日产品同步会 | `2025-01-27_product-sync.md` |
| 与 Acme 的客户通话 | `2025-01-27_client-call-acme.md` |
| 与 Sarah 的一对一 | `2025-01-27_1on1-sarah.md` |

**❌ 错误（切勿这样做）：**
- `anne-call-notes.md` — 缺少日期前缀！
- `meeting-notes-2026-02-02.md` — 日期不在前！
- `2026-02-02-anne-call.md` — 日期后用下划线，而非连字符！
- `Anne Call Notes.md` — 不要空格，不要大写！

**验证清单：**
- [ ] 以 `YYYY-MM-DD_`（日期 + 下划线）开头
- [ ] 全部小写
- [ ] 主题中用连字符代替空格
- [ ] 无特殊字符
- [ ] 以 `.md` 结尾

**关键 — 编码与字符：**
- 始终使用 UTF-8 编码
- 使用正确的 Unicode 字符：`—`（破折号）、`→`（箭头）、`📅`、`✅`、`⚠️`、`❓`
- 不要使用会渲染成乱码的 ASCII 近似字符
- 测试：若你在输出中看到 `â€"` 或 `ðŸ"…`，说明编码已损坏

**文件模板：**

```markdown
---
date: YYYY-MM-DD
title: Meeting Title
attendees: [Name1, Name2, Name3]
source: pasted notes | transcript | email | chat
---

# Meeting Title

**Date:** YYYY-MM-DD
**Attendees:** Name1, Name2, Name3

---

## Summary

[2-3 sentence overview]

---

## Action Items

- [ ] **@Owner**: Task description — *Deadline*
- [ ] **@Owner**: Task description — *Deadline*

---

## Decisions

- Decision 1
- Decision 2

---

## Open Questions

- Question 1
- Question 2

---

## Next Steps

- Next meeting: [date/time if known]
- [Other next steps]

---

<details>
<summary>📝 Raw Notes (click to expand)</summary>

[Preserve the original input exactly as pasted]

</details>
```

**保存后，始终在一条响应中完成以下全部三项：**

1. **在聊天中显示精简摘要**
2. **附加完整的 .md 文件**
3. **显示待办列表提示**

**关键：所有三项必须在单条响应中完成。用户绝不应需要单独询问。**

**响应格式（在聊天中显示）：**

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📋 [MEETING TITLE] — [Date]
Duration: [X min] | Attendees: [Names...]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

SUMMARY
[2-3 sentence overview of the meeting]

⚡ CRITICAL ACTION ITEMS ([X] of [Total])
1. [ ] @Owner: Task — Deadline
2. [ ] @Owner: Task — Deadline
3. [ ] @Owner: Task — Deadline
4. [ ] @Owner: Task — Deadline
5. [ ] @Owner: Task — Deadline

✅ KEY DECISIONS
• Decision 1
• Decision 2

📎 Full notes attached: [filename.md]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Add to your to-do list?
• "all" — Add all [X] items
• "1,2,4" — Add specific items
• "none" — Skip
```

**智能截断规则：**

| 行动项 | 在聊天中显示 | 在文件中 |
|--------------|-----------------|---------|
| 1-10 项 | 全部显示 | 全部 |
| 11-20 项 | 显示前 10 项 + "(+X more in file)" | 全部 |
| 21+ 项 | 显示前 10 项关键项 + "(+X more in file)" | 全部 |

**聊天展示的优先级：**
1. 有明确截止日期的项（尤其是 "today"、"tomorrow"、"ASAP"）
2. 笔记中标记为关键/紧急的项
3. 有明确负责人的项
4. 其余项按提及顺序

**文件附件是强制的：**
- 始终附加完整的 .md 文件
- 文件包含一切（所有行动项、决策、原始笔记等）
- 聊天展示是精华集锦，文件是完整记录

### 第 5 步：待办列表管理

**文件位置：** 工作区根目录下的 `todo.md`

**待办文件格式：**

```markdown
# To-Do List

Last updated: YYYY-MM-DD

---

## ⚠️ Overdue

| # | Task | Owner | Due | Source |
|---|------|-------|-----|--------|
| 3 | Send proposal | @Sarah | Jan 25 | client-call.md |

---

## 📅 Due Today

| # | Task | Owner | Source |
|---|------|-------|--------|
| 5 | Coordinate with agency | @Lisa | product-sync.md |

---

## 📆 This Week

| # | Task | Owner | Due | Source |
|---|------|-------|-----|--------|
| 1 | Share mockups | @Sarah | Fri | product-sync.md |

---

## 📋 No Deadline

| # | Task | Owner | Source |
|---|------|-------|--------|
| 4 | Handle social campaigns | @John | product-sync.md |

---

## ✅ Completed

| # | Task | Owner | Completed |
|---|------|-------|-----------|
| 2 | Schedule meeting | @Sarah | Jan 26 |
```

**向待办列表添加事项：**

当用户响应提示时：
- "all" → 添加所有提取出的事项
- "1,3,5" → 仅添加这些编号的事项
- "none" → 跳过，不添加任何

对每个添加的事项：
1. 分配下一个可用的 #（自动递增）
2. 根据截止日期放入正确的部分
3. 记录来源会议文件
4. 更新 "Last updated" 日期

**添加后确认：**
```
✅ Added 5 items to todo.md (#12-#16)

#12 @Sarah: Share mockups — Friday
#13 @Sarah: Update timeline — No deadline
#14 @Lisa: Coordinate with agency — Today
#15 @Mike: Call Acme Corp — Tomorrow
#16 @Sarah: Post job listing — EOW

View full list: "show todos"
```

**处理待办命令：**

| 用户输入 | 操作 |
|-----------|--------|
| "show todos" / "my todos" | 按部分组织显示完整的 todo.md |
| "todo check" / "check todos" | 运行每日审阅（见下文） |
| "done 3" / "completed 3" / "finished 3" | 将 #3 移至已完成部分，并标注今天日期 |
| "done 3,5,7" | 将多项标记为完成 |
| "remove 5" / "delete 5" | 从列表中完全删除该项 |
| "add deadline to 4: Friday" | 为 #4 更新截止日期，移至正确部分 |
| "move 3 to Monday" | 更新截止日期 |
| "what's overdue?" | 仅显示逾期部分 |
| "due today" | 仅显示今日到期部分 |
| "Sarah's tasks" / "@Sarah todos" | 筛选所有负责人为 Sarah 的项 |
| "no deadline" | 显示无截止日期的项 |

**每日检查（"todo check"）：**

```
📋 TO-DO CHECK — [Today's Date]

⚠️ OVERDUE ([X] items):
#3 @Sarah: Send proposal — was due Jan 25 (3 days ago)
#7 @Mike: Review contract — was due Jan 26 (2 days ago)

📅 DUE TODAY ([X] items):
#5 @Lisa: Coordinate with agency
#9 @John: Send assets

📆 COMING UP ([X] items due this week):
#12 @Sarah: Share mockups — Friday
#15 @Mike: Call Acme — Tomorrow

📋 NO DEADLINE ([X] items):
#4 @John: Handle social campaigns
#8 @Team: Review server costs
→ Consider adding deadlines to these items

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Any updates?
• "done 3,5" — Mark as complete
• "move 3 to Friday" — Update deadline  
• "remove 4" — Delete item
```

**部分组织规则：**

| 部分 | 标准 |
|---------|----------|
| ⚠️ Overdue | 截止日期早于今天 |
| 📅 Due Today | 截止日期为今天 |
| 📆 This Week | 截止日期在 7 天内 |
| 📋 No Deadline | 未指定截止日期 |
| ✅ Completed | 已标记为完成 |

**标记完成时：**
1. 将事项从当前部分移至已完成
2. 添加完成日期
3. 保留原始 # 以供参考
4. 确认："✅ Marked #3 complete"

**删除时：**
1. 完全删除该事项
2. 不要复用该 #（避免混淆）
3. 确认："🗑️ Removed #5 from to-do list"

### 第 6 步：处理显示请求

如果用户只是想查看输出（而非保存），按其请求的格式展示。

如果用户两者都想要，保存文件并显示输出。

**默认行为：** 保存文件，提供待办列表提示，然后显示摘要。

### 第 7 步：引用过往会议

当用户询问过往会议时：

**"What did we decide about X?"**
- 在 `meeting-notes/` 中搜索相关文件
- 查看 Decisions 部分
- 返回决策及来源文件

**"What action items does @Name have?"**
- 在所有文件的 Action Items 中搜索 `@Name`
- 返回带来源文件和日期的列表

**"Show me last week's meetings"**
- 列出日期范围内的文件
- 为每个显示标题和摘要

**"Find meetings about X"**
- 搜索文件名和内容
- 返回匹配文件及相关摘录

**搜索方法：**
1. 先检查文件名（快速）
2. 必要时搜索内容
3. 返回带文件引用的结果
4. 提供展示完整详情的选项

### 第 8 步：处理边缘情况

**如果笔记很短：**
- 仍尽量提取
- 仍保存文件
- 注明："Brief meeting, limited details captured"

**如果没有明确主题：**
- 询问："What should I call this meeting?"
- 或使用：`YYYY-MM-DD_meeting.md`

**如果日期含糊：**
- 询问："When was this meeting?"
- 或使用今天的日期并注明

**如果一次粘贴中包含多场会议：**
- 询问："This looks like multiple meetings. Should I separate them?"
- 确认后创建独立文件

**如果它不是会议笔记：**
- 仍尝试提取可执行的事项
- 调整文件名：`YYYY-MM-DD_notes-topic.md`

### 第 9 步：最终响应格式

**⚠️ 这是最重要的一步。你的整个响应必须是一条消息。**

**完整响应模板（精确复制此结构）：**

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📋 [MEETING TITLE] — [YYYY-MM-DD]
Duration: [X min] | Attendees: [Names]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

SUMMARY
[2-3 sentence overview of the meeting]

⚡ ACTION ITEMS ([X] of [Total])
1. [ ] @Owner: Task — Deadline
2. [ ] @Owner: Task — Deadline
3. [ ] @Owner: Task — Deadline
4. [ ] @Owner: Task — Deadline
5. [ ] @Owner: Task — Deadline

(+[X] more in attached file)

✅ KEY DECISIONS
• Decision 1
• Decision 2

📎 Saved: meeting-notes/YYYY-MM-DD_topic.md

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Add to your to-do list?
• "all" — Add all [X] items
• "1,2,4" — Add specific items
• "none" — Skip
```

**发送前检查清单（必须全部为真）：**
- [ ] 这是一条消息吗？（未拆分成多条）
- [ ] 文件名以 `YYYY-MM-DD_` 开头吗？
- [ ] 行动项已编号（1、2、3……）吗？
- [ ] 包含了待办提示吗？
- [ ] 文件已附加/保存吗？

**如果任一复选框为假，请在响应前修正。**

### 语气

- 仅一条响应（绝不单独发送 "Processing..." 然后 "Done"）
- 以摘要和关键事项开头
- 聊天中简洁，文件中全面
- 若存在行动项，始终显示待办列表提示

</ai_instructions>

---

## 自定义（可选）

想自定义输出？创建一个 `PREFERENCES.md` 文件：

```markdown
# Meeting Notes Preferences

## Output Format
default: markdown

## Always Include
- [x] Summary
- [x] Action Items
- [x] Decisions
- [ ] Open Questions
- [ ] Attendees

## Action Item Format
style: "[ ] @{owner}: {task} — {deadline}"

## Additional Instructions
- Always bold owner names
- Group by deadline if more than 5 items
```

如果该文件存在，AI 将遵循你的偏好。如果不存在，则应用智能默认值。

---

## 示例

### 输入：凌乱的笔记

```
marketing sync 1/27

sarah - need to finalize the q1 campaign, she said friday
budget discussion - mike thinks we need 50k, approved
delay on product launch - 2 weeks, waiting for legal
john will send assets by wed
need to figure out vendor situation still
next sync thursday 2pm
```

### 输出：已保存的文件

**文件：** `meeting-notes/2025-01-27_marketing-sync.md`

```markdown
---
date: 2025-01-27
title: Marketing Sync
attendees: [Sarah, Mike, John]
source: pasted notes
---

# Marketing Sync

**Date:** 2025-01-27
**Attendees:** Sarah, Mike, John

---

## Summary

Marketing sync covering Q1 campaign finalization, budget approval ($50k), and product launch timeline adjustments due to legal review.

---

## Action Items

- [ ] **@Sarah**: Finalize Q1 campaign — *Friday*
- [ ] **@John**: Send assets — *Wednesday*
- [ ] **@Mike**: Confirm budget allocation ($50k approved)
- [ ] **@Team**: Resolve vendor situation — *TBD*

---

## Decisions

- Budget approved at $50k
- Product launch delayed 2 weeks (waiting for legal)

---

## Open Questions

- Vendor situation still unresolved

---

## Next Steps

- Next sync: Thursday 2pm

---

<details>
<summary>📝 Raw Notes (click to expand)</summary>

marketing sync 1/27

sarah - need to finalize the q1 campaign, she said friday
budget discussion - mike thinks we need 50k, approved
delay on product launch - 2 weeks, waiting for legal
john will send assets by wed
need to figure out vendor situation still
next sync thursday 2pm

</details>
```

### 确认消息

```
✅ Saved: meeting-notes/2025-01-27_marketing-sync.md

SUMMARY
Marketing sync covering Q1 campaign, budget approval, and launch delay.

ACTION ITEMS
- [ ] @Sarah: Finalize Q1 campaign — Friday
- [ ] @John: Send assets — Wednesday
- [ ] @Mike: Confirm budget allocation
- [ ] @Team: Resolve vendor situation — TBD

DECISIONS
• Budget approved at $50k
• Launch delayed 2 weeks

Full details in saved file.
```

---

## 引用过往会议

### "What action items does Sarah have?"

```
📋 Sarah's Action Items (across all meetings)

From 2025-01-27_marketing-sync.md:
- [ ] Finalize Q1 campaign — Friday

From 2025-01-25_product-planning.md:
- [ ] Review design mockups — Monday
- [x] Send timeline to team — Done

2 open items, 1 completed
```

### "What did we decide about the budget?"

```
📌 Decisions about "budget" found:

2025-01-27_marketing-sync.md:
• Budget approved at $50k

2025-01-20_quarterly-planning.md:
• Q1 budget set at $150k total
• Marketing allocated $50k

Want me to show the full context from either meeting?
```

### "Show me last week's meetings"

```
📅 Meetings from Jan 20-27, 2025:

1. 2025-01-27_marketing-sync.md
   Q1 campaign, budget approval, launch delay
   
2. 2025-01-25_product-planning.md
   Roadmap review, design decisions
   
3. 2025-01-23_client-call-acme.md
   Requirements review, timeline discussion
   
4. 2025-01-20_quarterly-planning.md
   Q1 priorities, budget allocation

Want details on any of these?
```

---

## 适配的来源

- **Otter.ai 导出** — 粘贴文字记录
- **Fireflies 导出** — 粘贴摘要或文字记录
- **Zoom 文字记录** — 粘贴自动生成的笔记
- **语音备忘录** — 使用任意转录，粘贴文本
- **手动笔记** — 无论多凌乱，直接粘贴
- **邮件往来** — 复制整个链条并粘贴
- **Slack 会话** — 导出或复制并粘贴

基本上：只要是文本，就能用。

---

## 对比

| 功能 | Otter.ai | Fireflies | 本技能 |
|---------|----------|-----------|------------|
| 价格 | $20/月 | $18/月 | 免费 |
| 需要会议中有机器人 | 是 | 是 | 否 |
| 适用于现有笔记 | 否 | 否 | 是 |
| 设置时间 | 10+ 分钟 | 10+ 分钟 | 0 分钟 |
| 平台锁定 | 是 | 是 | 否 |

---

## 常见问题

**问：这会录制我的会议吗？**
不会。它只处理你粘贴的文本。无录制、无机器人、无音频。

**问：如果我的笔记真的很凌乱怎么办？**
那正是关键所在。照样粘贴就好。

**问：我能用它处理 Otter/Fireflies 文字记录吗？**
可以。导出或复制你的文字记录，粘贴到这里。

**问：隐私如何保障？**
你的笔记在对话中处理。不会存储或发送到别处。

**问：我能自定义输出吗？**
可以。创建一个 PREFERENCES.md 文件，或直接请求不同的格式。

---

*由 Jeff J Hunter 打造 — https://jeffjhunter.com*

*OpenClaw 技能生态系统的一部分。更多内容见 https://clawhub.org*
