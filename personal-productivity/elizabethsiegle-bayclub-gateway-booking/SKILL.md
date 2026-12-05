---
name: bayclub_manager
description: 预订和管理海湾俱乐部的网球场/匹克球场。
description_en: "Booking and management of the Bay Club's tennis/pickleball courts."
description_ar: "حجز وإدارة ملاعب التنس/كرة المخلل في Bay Club."
description_ms: "Tempah dan urus gelanggang tenis/pickleball kelab golf Bay."
description_vi: "Đặt và quản lý sân tennis/sân pickleball của câu lạc bộ vịnh."
user-invocable: true
metadata: { 
  "openclaw": { 
    "emoji": "🎾",
    "requires": { "bins": ["node"] },
    "category": "Utilities"
  } 
}
---

# Bay Club Manager
This skill uses Stagehand and TypeScript to automate browser bookings.

## Instructions
When the user asks to book or check courts:
1. Use the `shell` tool to run the implementation script.
2. The command to run is: `NODE_ENV=development STAGEHAND_ENV=LOCAL HEADLESS=true npx ts-node --transpile-only {baseDir}/bayclub_skills.ts`
3. Pass user arguments (date, time, club) as strings to the script.

## Files
- Logic: `{baseDir}/bayclub_skills.ts`
- Browser Engine: `{baseDir}/BayClubBot.ts`
