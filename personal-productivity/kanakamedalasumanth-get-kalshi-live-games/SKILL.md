---
name: "kanakamedalasumanth-get-kalshi-live-games"
description: "Fetch currently live Kalshi sports markets using the browser."
description_zh: "使用浏览器获取当前正在进行的 Kalshi 体育市场。"
description_ar: "اجلب أسواق Kalshi الرياضية المباشرة حاليًا باستخدام المتصفح."
description_ms: "Dapatkan pasaran sukan Kalshi yang sedang live menggunakan pelayar."
description_vi: "Lấy các thị trường thể thao Kalshi đang trực tiếp bằng trình duyệt."
---

# Skill: Get Kalshi Live Games

## Purpose
Fetch currently live Kalshi sports markets using the browser.

## Tool Policy
- MUST use the browser tool
- MUST NOT use web_search or web_fetch for live market data

## Steps
1. Start browser if not running.
2. Open https://kalshi.com
3. Navigate to live sports markets.
4. Extract up to 5 currently running games.
5. Return only:
   - Game name
   - Probability

