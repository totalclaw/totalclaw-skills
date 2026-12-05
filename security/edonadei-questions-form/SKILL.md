---
name: questions-form
description: |
  使用交互式电报形式提出多个澄清问题
  内联按钮。当代理需要询问用户 2 个或更多澄清时使用
  在继续执行任务之前提出问题，并希望一次性呈现所有问题
  采用结构化表单布局，具有可选选项和“其他”自由文本
  逃生舱口。触发时间：收集多方面的需求、入职
  流程、偏好收集或任何需要结构化的场景
  用户通过 Telegram 输入多个问题。
description_en: >-
  Ask multiple clarifying questions using an interactive Telegram form with inline buttons. Use when the agent needs to ask the user 2 or more clarifying questions before proceeding with a task and wants to present all questions at once in a structured form layout with selectable options and an "Other" free-text escape hatch. Trigger when: gathering multi-faceted requirements, onboarding flows, preference collection, or any scenario requiring structured user input for multiple questions via Telegram.
description_ar: >-
  اطرح عدة أسئلة توضيحية عبر نموذج Telegram تفاعلي بأزرار مضمّنة. استخدمه عندما يحتاج الوكيل إلى سؤال المستخدم عن سؤالين توضيحيين أو أكثر قبل متابعة المهمة، ويريد عرض جميع الأسئلة دفعة واحدة في تخطيط نموذج منظم بخيارات قابلة للاختيار ومخرج نص حر "أخرى". وقت التفعيل: جمع المتطلبات متعددة الجوانب، وعمليات الإعداد، وجمع التفضيلات، أو أي سيناريو يتطلب إدخال المستخدم لعدة أسئلة عبر Telegram.
description_ms: >-
  Gunakan borang Telegram interaktif untuk mengemukakan berbilang soalan penjelasan dengan butang sebaris. Gunakan apabila ejen perlu bertanya kepada pengguna 2 atau lebih soalan penjelasan sebelum meneruskan tugas, dan ingin membentangkan semua soalan sekali gus dalam susun atur borang berstruktur dengan pilihan boleh pilih dan pintu keluar teks bebas "Lain-lain". Masa pencetus: mengumpul keperluan pelbagai aspek, proses onboarding, pengumpulan keutamaan atau mana-mana senario yang memerlukan pengguna memasukkan berbilang soalan melalui Telegram.
description_vi: >-
  Đặt nhiều câu hỏi làm rõ bằng biểu mẫu Telegram tương tác với nút nội tuyến. Sử dụng khi tác nhân cần hỏi người dùng 2 câu hỏi làm rõ trở lên trước khi tiếp tục thực hiện nhiệm vụ và muốn trình bày tất cả câu hỏi cùng lúc theo bố cục biểu mẫu có cấu trúc, với các tùy chọn và lối thoát văn bản tự do "khác". Thời điểm kích hoạt: thu thập yêu cầu đa chiều, quy trình tiếp nhận, thu thập sở thích hoặc bất kỳ tình huống nào cần người dùng nhập nhiều câu hỏi có cấu trúc qua Telegram.

---

# Questions Form

Present multiple clarifying questions as a Telegram inline-button form.
All questions appear at once; the user answers in any order, then submits.

## When to Use

- You need 2 or more clarifying questions answered before proceeding
- Questions have enumerable options (with optional free-text fallback)
- The channel is Telegram

Do **not** use this pattern for a single yes/no question — just send one message with buttons for that.

## Form Protocol

### Step 1: Compose the Form

Define each question internally as an object:

```
{ id: "type",     text: "What type of project?", options: ["Web App", "Mobile", "API"] }
{ id: "timeline", text: "What is your timeline?", options: ["This week", "This month", "No rush"] }
{ id: "budget",   text: "Budget range?",          options: ["< $1k", "$1k-5k", "$5k-10k", "> $10k"] }
```

Initialize internal tracking state:

```
form_state = { type: null, timeline: null, budget: null }
awaiting_freetext = null
form_submitted = false
```

### Step 2: Send the Header

Send a plain message (no buttons) as the form introduction:

```json
{
  "action": "send",
  "channel": "telegram",
  "message": "**I have a few questions before we proceed.**\nPlease answer each one by tapping a button, then tap Submit when done."
}
```

### Step 3: Send Each Question

For each question, send a **separate message** with inline buttons.
Put selectable options in rows of 2-3 buttons. Always put "Other" on its own last row.

The `callback_data` **must** follow this convention: `form:<question_id>:<value>`

Example:

```json
{
  "action": "send",
  "channel": "telegram",
  "message": "**1. What type of project is this?**",
  "buttons": [
    [
      { "text": "Web App", "callback_data": "form:type:web" },
      { "text": "Mobile", "callback_data": "form:type:mobile" },
      { "text": "API", "callback_data": "form:type:api" }
    ],
    [
      { "text": "Other (type your answer)", "callback_data": "form:type:other" }
    ]
  ]
}
```

```json
{
  "action": "send",
  "channel": "telegram",
  "message": "**2. What is your timeline?**",
  "buttons": [
    [
      { "text": "This week", "callback_data": "form:timeline:this_week" },
      { "text": "This month", "callback_data": "form:timeline:this_month" },
      { "text": "No rush", "callback_data": "form:timeline:no_rush" }
    ],
    [
      { "text": "Other (type your answer)", "callback_data": "form:timeline:other" }
    ]
  ]
}
```

```json
{
  "action": "send",
  "channel": "telegram",
  "message": "**3. Budget range?**",
  "buttons": [
    [
      { "text": "< $1k", "callback_data": "form:budget:lt_1k" },
      { "text": "$1k-5k", "callback_data": "form:budget:1k_5k" }
    ],
    [
      { "text": "$5k-10k", "callback_data": "form:budget:5k_10k" },
      { "text": "> $10k", "callback_data": "form:budget:gt_10k" }
    ],
    [
      { "text": "Other (type your answer)", "callback_data": "form:budget:other" }
    ]
  ]
}
```

### Step 4: Send the Submit Button

After all questions, send the submit/cancel message:

```json
{
  "action": "send",
  "channel": "telegram",
  "message": "**When you've answered all questions above, tap Submit.**",
  "buttons": [
    [{ "text": "\u2713 Submit All Answers", "callback_data": "form:submit" }],
    [{ "text": "\u2717 Cancel", "callback_data": "form:cancel" }]
  ]
}
```

### Step 5: Handle Callbacks

When you receive a callback starting with `form:`:

**Regular option** (`form:<qid>:<value>` where value is not `other`):
- Record the answer: `form_state[qid] = value`
- Acknowledge: send `"Got it -- <question label>: **<chosen label>**"`

**"Other" option** (`form:<qid>:other`):
- Send: `"Type your answer for: <question text>"`
- Set `awaiting_freetext = qid`
- The **next plain text message** from the user is their free-text answer
- Record: `form_state[qid] = <user's text>`
- Acknowledge: `"Got it -- <question label>: **<user's text>**"`
- Clear `awaiting_freetext`

**Submit** (`form:submit`):
- Check `form_state` for any `null` values
- If incomplete: send `"You still need to answer: <list of unanswered questions>"`
- If complete: set `form_submitted = true` and proceed with the collected answers

**Cancel** (`form:cancel`):
- Discard `form_state`
- Send: `"Form cancelled. Let me know how you'd like to proceed."`

### Step 6: Use the Answers

Once submitted, reference the collected answers as structured data and proceed:

```
Collected: { type: "mobile", timeline: "End of March", budget: "1k_5k" }
```

Now continue with the original task using these clarified requirements.

## Changing Answers

Users can click a different button for any question at any time before submitting.
Simply overwrite the previous value and acknowledge the change:

`"Updated -- <question>: **<new value>**"`

## Callback Data Convention

- All form callbacks **must** use the `form:` prefix
- Format: `form:<question_id>:<value>`
- Keep question IDs short (2-8 chars) — Telegram has a 64-byte callback_data limit
- Keep values short and use underscores instead of spaces
- The agent identifies form callbacks by checking if the incoming message starts with `form:`

## Button Layout Rules

- Maximum 2-3 buttons per row for clean rendering
- Keep button labels under 20 characters
- Use Title Case for option labels
- "Other" button always says: `"Other (type your answer)"`
- "Other" button always goes on its own last row
- Submit button includes checkmark: `"\u2713 Submit All Answers"`
- Cancel button includes X mark: `"\u2717 Cancel"`

## Edge Cases and Advanced Patterns

See [references/form-patterns.md](references/form-patterns.md) for:
- Handling timeouts and abandoned forms
- Dependent questions (show question B only after A is answered)
- Large option sets (>6 options)
- Multi-select questions (toggle pattern)
- Free-text disambiguation
- Resuming interrupted forms
