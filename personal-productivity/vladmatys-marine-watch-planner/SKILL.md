---
name: marine-watch-planner
description: 生成并调整海上值班日常工作，包括值班轮换、睡眠保护、值班交接、互联网预算工作块和特定于角色的任务。当用户要求根据船舶类型、角色、时区、手表型号（例如 4/4、3/3）、疲劳约束或海上低带宽寿命建立或优化船上时间表时使用。
description_en: "Generate and adjust offshore watch routines including watch rotations, sleep protection, watch handovers, internet budget work blocks and tasks specific to Role. Used when the user requires establishing or optimizing onboard schedules based on vessel type, Role, time zone, watch model (e.g. 4/4, 3/3), fatigue constraints or low bandwidth life at sea."
description_ar: "قم بإنشاء وضبط إجراءات المراقبة الخارجية بما في ذلك دورات المراقبة وحماية النوم وعمليات تسليم المراقبة وكتل عمل ميزانية الإنترنت والمهام الخاصة بـ دور. يُستخدم عندما يطلب المستخدم إنشاء جداول زمنية على متن السفينة أو تحسينها استنادًا إلى نوع السفينة، دور، أو المنطقة الزمنية، أو طراز الساعة (على سبيل المثال 4/4، 3/3)، أو قيود التعب أو انخفاض عمر النطاق الترددي في البحر."
description_ms: "Jana dan laraskan rutin harian jaga laut, termasuk giliran jaga, perlindungan tidur, serah tugas jaga, blok kerja berjadual internet dan tugas khusus Peranan. Digunakan apabila pengguna meminta untuk membina atau mengoptimumkan jadual di atas kapal berdasarkan jenis kapal, Peranan, zon waktu, model jam jaga (contohnya 4/4, 3/3), kekangan keletihan atau kehidupan jalur lebar rendah di laut."
description_vi: "Tạo và điều chỉnh công việc thường ngày khi trực trên biển, bao gồm luân ca trực, bảo vệ giấc ngủ, bàn giao ca trực, khối công việc ngân sách internet và nhiệm vụ đặc thù cho Vai trò. Dùng khi người dùng yêu cầu thiết lập hoặc tối ưu lịch trình trên tàu theo loại tàu, Vai trò, múi giờ, mô hình ca trực (ví dụ 4/4, 3/3), ràng buộc mệt mỏi hoặc tuổi thọ băng thông thấp trên biển."

---

# Marine Watch Planner

## Overview
Build a practical 24h onboard routine that protects sleep, keeps safety anchors, and fits real constraints (role duties, sea state, and limited internet).

## Workflow
1. Capture context inputs.
2. Select watch/sleep model.
3. Generate 24h timeline.
4. Add safety anchors and handovers.
5. Add bandwidth-aware work/content policy.
6. Return concise schedule + non-negotiables.

## 1) Capture context inputs
Collect only required inputs:
- vessel type: cargo / tanker / offshore / yacht / fishing / ferry
- role: captain / OOW / engineer / deck crew / passenger
- timezone (IANA)
- watch model: 4/4, 3/3, 6/6, solo cycle
- start of first watch (local time)
- internet limit (GB/week)
- priorities: sleep, productivity, fitness, content, study

If data is missing, assume: 2-person 4/4, start 08:00, timezone Europe/Vilnius, 4 GB/week.

## 2) Select watch/sleep model
Use `references/watch-models.md`.
Rules:
- Protect minimum 6h sleep/day, target 7h.
- Keep one uninterrupted core block >=3h when possible.
- No cognitively heavy tasks immediately after fragmented sleep.

## 3) Generate 24h timeline
Use `scripts/build_marine_plan.py` for a starter plan.
Required blocks:
- on-watch blocks
- sleep/rest blocks
- meal/hydration
- weather/navigation review
- role duty block
- optional online work + posting window

## 4) Add safety anchors
Use `references/safety-anchors.md`.
Always include:
- start-of-watch handover checklist
- 2-4 safety scans/day
- end-of-day log line

## 5) Add internet policy
Use `references/internet-budgeting.md`.
Always provide:
- daily MB target from weekly limit
- one low-traffic day/week
- "offline-first" recommendations (downloads, no autoplay, no cloud sync on cellular)

## 6) Output format
Return exactly these sections:

1. `Status:` one line.
2. `24h Plan:` bullet list `HH:MM–HH:MM — action`.
3. `Non-negotiables:` max 5 bullets.
4. `Traffic budget:` one line daily MB target + one line policy.

Keep it short, operational, and in the user language.