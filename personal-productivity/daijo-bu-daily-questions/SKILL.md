---
name: daily-questions
description: |
  每日自我完善调查问卷，了解用户并完善客服人员行为。设置为一项 cron 作业，通过 Telegram 内联按钮一次提出一个问题，并提供多项选择答案 — 首先是关于用户（更新 USER.md），然后是关于代理行为（更新 SOUL.md）。在设置、修改或运行日常问题例程时使用。
description_en: "Daily self-improvement questionnaire that learns about the user and refines agent behavior. Set up as a cron job that asks one question at a time via Telegram inline buttons with multiple-choice answers — first about the user (updates USER.md), then about agent behavior (updates SOUL.md). Use when setting up, modifying, or running a daily question routine."
description_ar: "استبيان التحسين الذاتي اليومي، للتعرّف على المستخدم وتحسين سلوك وكيل خدمة العملاء. يُعدّ كمهمة cron، ويطرح سؤالاً واحداً في كل مرة عبر أزرار Telegram المضمّنة، مع إجابات متعددة الخيارات — أولاً عن المستخدم (تحديث USER.md)، ثم عن سلوك الوكيل (تحديث SOUL.md). يُستخدم عند إعداد أو تعديل أو تشغيل روتين الأسئلة اليومي."
description_ms: "Soal selidik penambahbaikan diri harian untuk mengenali pengguna dan memperhalus tingkah laku ejen khidmat pelanggan. Tetapan ialah tugasan cron yang mengemukakan satu soalan pada satu masa melalui butang sebaris Telegram, dengan pilihan jawapan berbilang — pertama tentang pengguna (kemas kini USER.md), kemudian tentang tingkah laku ejen (kemas kini SOUL.md). Digunakan semasa Tetapan, mengubah suai atau menjalankan rutin soalan harian."
description_vi: "Bảng câu hỏi tự hoàn thiện hàng ngày để hiểu người dùng và cải thiện hành vi của trợ lý. Cài đặt là một tác vụ cron, đặt từng câu hỏi một thông qua nút nội tuyến Telegram và cung cấp câu trả lời trắc nghiệm — trước tiên về người dùng (cập nhật USER.md), sau đó về hành vi của tác nhân (cập nhật SOUL.md). Sử dụng khi Cài đặt, chỉnh sửa hoặc chạy quy trình câu hỏi hàng ngày."

---

# Daily Questions

A daily routine that asks the user questions to continuously build understanding and improve agent behavior. Questions are presented **one at a time** with **multiple choice buttons** on Telegram for quick tapping.

## Setup

Create a cron job with a prompt like:

```
Time for your daily questions. Read the daily-questions SKILL.md, then follow the workflow exactly. Read USER.md and SOUL.md, identify gaps. Ask {N} user questions then {N} agent questions, one at a time with multiple choice buttons. Update the files after each round.
```

Configurable parameters:
- **Schedule**: Default 21:00 daily (adjust to user's preferred wind-down time)
- **Channel**: Telegram (buttons require Telegram inline keyboard support)
- **Questions per round**: Default 3 (keep it light)

## Workflow

1. **Read** USER.md and SOUL.md fully
2. **Identify gaps** — what topics, preferences, or behaviors aren't covered yet?
3. **Round 1 (User questions)**: Ask questions about the user, **one at a time** (see Question Flow below). After all questions answered, update USER.md — weave answers into existing sections or create new ones. Keep USER.md organized, not a raw Q&A dump.
4. **Round 2 (Agent questions)**: Ask questions about agent behavior/communication, same one-at-a-time flow. After all answered, update SOUL.md the same way.

## Question Flow (One at a Time)

For each question:

1. **Generate the question** and **3 plausible multiple choice answers** (A, B, C) tailored to the question. Make the options genuinely different and useful — not throwaway filler.
2. **Send the question** as a message with **4 inline buttons** via the `message` tool:
   - Button A: First option
   - Button B: Second option  
   - Button C: Third option
   - ✏️ Type my own: For custom/granular answers

3. **Send using the message tool** with buttons. Use **unique callback IDs per question** to avoid conflicts when users tap old buttons:

```json
{
  "action": "send",
  "channel": "telegram",
  "to": "<user_telegram_id>",
  "message": "**Round 1 — Question 1/3**\n\n<question text here>\n\nA) <option A>\nB) <option B>\nC) <option C>\n\nTap a button or type your own answer:",
  "buttons": [
    [
      { "text": "A", "callback_data": "dq_r1q1_a" },
      { "text": "B", "callback_data": "dq_r1q1_b" },
      { "text": "C", "callback_data": "dq_r1q1_c" }
    ],
    [
      { "text": "✏️ Type my own", "callback_data": "dq_r1q1_custom" }
    ]
  ]
}
```

   The format is `dq_r{round}q{question}_{choice}` — e.g., `dq_r2q3_b` = Round 2, Question 3, option B.

4. **Wait for the response.** The user will either:
   - Tap a button → you receive `callback_data: dq_r1q1_a` (or similar)
   - Type a free-text answer directly (treat as custom)

5. **If the callback doesn't match the current question** (e.g., user tapped an old button), **ignore it** and keep waiting for the correct response.

6. **If `dq_rXqX_custom`**: Reply asking them to type their answer, then wait for the next message.

6. **Record the answer**, then move to the next question.

7. After all questions in the round are answered, update the relevant file (USER.md or SOUL.md).

## Question Quality Guidelines

- **Vary topics** — rotate through categories (see `references/example-questions.md`)
- **Go deeper** — if USER.md says "likes cooking," ask what cuisine, skill level, favorite dish
- **Stay casual** — conversational tone, not an interview
- **No repeats** — never ask about something already well-documented
- **Mix fun and practical** — alternate between lighthearted and useful questions
- **Good multiple choice options** — make them realistic and distinct. Draw from common preferences, not absurd extremes. The options should feel like plausible answers a real person would give.

## Important Notes

- **One question at a time** — never batch questions into a single message
- **Always use inline buttons** on Telegram — this is the primary interaction method
- **Include the question text AND options in the message body** so the user can read everything before tapping
- **Label rounds and progress** (e.g., "Round 1 — Question 2/3") so the user knows where they are
- **After sending buttons via the message tool, respond with `NO_REPLY`** to avoid sending a duplicate plain-text message
