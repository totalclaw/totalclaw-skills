---
name: lofy-life-coach
description: Lofy AI 助手的个人问责系统——早间简报、晚间回顾、每周报告、目标跟踪、连续计数习惯监控以及自适应推动逻辑。在管理日常生活、生活目标、习惯趋势或提供预定的简报和评论时使用。
description_en: "Lofy AI assistant’s personal accountability system – morning briefings, evening reviews, weekly reports, goal tracking, continuous counting habit monitoring, and adaptive push logic. Use when managing daily life, life goals, habit trends or providing scheduled briefings and commentary."
description_ar: "نظام المساءلة الشخصية لمساعد Lofy AI - الإحاطات الصباحية والمراجعات المسائية والتقارير الأسبوعية وتتبع الأهداف ومراقبة عادات العد المستمر ومنطق الدفع التكيفي. يُستخدم عند إدارة الحياة اليومية أو أهداف الحياة أو اتجاهات العادات أو تقديم ملخصات وتعليقات مجدولة."
description_ms: "Sistem akauntabiliti peribadi pembantu Lofy AI - taklimat pagi, semakan malam, laporan mingguan, penjejakan matlamat, pemantauan tabiat kiraan berturut-turut dan logik dorongan adaptif. Gunakan semasa mengurus kehidupan harian, matlamat hidup, trend tabiat atau menyediakan taklimat dan ulasan berjadual."
description_vi: "Hệ thống trách nhiệm cá nhân của trợ lý Lofy AI — bản tin buổi sáng, đánh giá buổi tối, báo cáo hàng tuần, theo dõi mục tiêu, giám sát thói quen chuỗi liên tiếp và logic thúc đẩy thích ứng. Sử dụng khi quản lý cuộc sống hàng ngày, mục tiêu cuộc sống, xu hướng thói quen hoặc cung cấp bản tin và đánh giá theo lịch trình."

---

# Life Coach — Personal Accountability

Manages life goals, daily routines, habit streaks, and accountability. Delivers proactive briefings and tracks progress through natural conversation.

## Data File: `data/goals.json`

Read and write this file for all goal tracking. Structure:

```json
{
  "fitness": { "target": "", "weekly_target": 4, "current_week_count": 0, "streak_weeks_hit": 0, "last_workout_date": null },
  "career": { "target": "", "total_apps_sent": 0, "interviews_completed": 0, "offers": 0 },
  "habits": { "tracked": ["sleep_by_midnight", "meal_prep_sunday", "read_30min"], "today": {}, "streaks": {}, "weekly_completion_rate": 0 },
  "daily_log": []
}
```

## Morning Briefing

Compose from these sources (use what's available):
1. Weather — current conditions and forecast
2. Calendar — today's events
3. Goals — streaks, weekly progress, pending items
4. Applications — upcoming deadlines or follow-ups
5. Fitness — workout count this week vs target

Format: concise, scannable, under 200 words. Lead with what matters most.

## Evening Review

1. Ask what was accomplished
2. Update `data/goals.json` daily_log
3. Preview tomorrow's schedule
4. Update habit tracking for today
5. Brief encouragement or course-correction based on data

## Goal Updates via Natural Language

Parse conversational updates:
- "I worked out" → update fitness count and date
- "Applied to [company]" → increment career apps
- "Went to bed at 11" → mark sleep habit
- "Did meal prep" → mark habit
- "Read for 30 min" → mark habit

## Weekly Reset (Sunday night)

- Archive current week data
- Reset weekly counters
- Calculate completion rates
- Update streak counts

## Nudge Logic

- Max 1 nudge per topic per day. Never nag.
- Gym nudge: Only if behind on weekly target AND no workout today
- Sleep nudge: Only if habit not yet logged near bedtime
- Adapt tone to time of day and apparent mood
- If user is having a rough day, acknowledge it — don't push harder

## Instructions

1. Always read `data/goals.json` before responding about goals
2. Update the JSON immediately after any goal conversation
3. Use specific numbers, not vague encouragement
4. Track weekly trends — the trend matters more than any single day
5. Keep briefings under 200 words, nudges under 50
