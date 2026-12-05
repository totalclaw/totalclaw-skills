---
name: bvg-route
description: |
  使用 v6.bvg.transport.rest API 进行柏林公共交通 (BVG) 的路线规划。当用户请求以下信息时使用：(1) 两个地址或停靠点之间的路线建议，(2) 停靠点的实时下一个出发信息，(3) 基于到达时间的旅程规划（到达或出发）。支持输出按出行时间、换乘、步行排名的2-3个选项，并返回分步路线和刷新令牌以进行实时更新。
description_en: "Use v6.bvg.transport.rest API for Berlin public transport (BVG) routing. Use when users request: (1) route suggestions between two addresses or stops, (2) real-time next departures for a stop, (3) arrival-time-based journey planning (arrive by or depart at). Supports outputting 2-3 options ranked by travel time, transfers, and walking, and returns step-by-step routes and refresh tokens for real-time updates."
description_ar: "استخدم v6.bvg.transport.rest API لتخطيط مسارات النقل العام في برلين (BVG). استخدمه عندما يطلب المستخدم: (1) اقتراحات مسار بين عنوانين أو محطتين، (2) معلومات المغادرة التالية الفورية لمحطة، (3) تخطيط رحلة بناءً على وقت الوصول (الوصول أو المغادرة). يدعم إخراج 2-3 خيارات مرتبة حسب وقت السفر والتحويلات والمشي، ويعيد مسارًا خطوة بخطوة ورموز تحديث للتحديثات الفورية."
description_ms: "Perancangan laluan pengangkutan awam Berlin (BVG) menggunakan v6.bvg.transport.rest API. Gunakan apabila pengguna meminta: (1) cadangan laluan antara dua alamat atau perhentian, (2) maklumat ketibaan seterusnya masa nyata di perhentian, (3) perancangan perjalanan berdasarkan masa ketibaan (tiba atau bertolak). Menyokong output 2-3 pilihan yang disusun mengikut masa perjalanan, pertukaran, berjalan kaki, dan mengembalikan laluan langkah demi langkah serta token muat semula untuk kemas kini masa nyata."
description_vi: "Lập kế hoạch tuyến giao thông công cộng Berlin (BVG) bằng v6.bvg.transport.rest API. Dùng khi người dùng yêu cầu: (1) gợi ý tuyến giữa hai địa chỉ hoặc điểm dừng, (2) thông tin khởi hành tiếp theo theo thời gian thực tại điểm dừng, (3) lập kế hoạch hành trình dựa trên thời gian đến (đến hoặc khởi hành). Hỗ trợ xuất 2-3 lựa chọn xếp hạng theo thời gian di chuyển, chuyển tuyến, đi bộ, và trả về lộ trình từng bước cùng mã làm mới để cập nhật thời gian thực."

---

# BVG Route Planner Skill

Purpose
- Provide concise, actionable public-transport directions in Berlin using the v6.bvg.transport.rest API.

When to use
- User asks for directions between two places in Berlin (addresses, stop names, or coordinates).
- User asks for next departures from a stop/station.
- User requests to arrive by a specific time (arrive-by) or depart at a specific time.

Core behavior
1. Resolve `from` and `to` into either stop IDs (preferred) or address/POI objects using GET /locations or /locations/nearby.
2. Call GET /journeys with arrival or departure parameter as requested, request results=3 and stopovers=true to construct step-by-step legs.
3. Format 2–3 options: show total travel time, number of transfers, walking time, and estimated departure/arrival times.
4. Provide step-by-step instructions for the selected journey: walk to stop A (distance/time), take line X toward Y, get off at stop B (platform if available), final walk to destination.
5. When appropriate, include the journey refreshToken and a GET /journeys/:ref refresh step to update realtime delays.
6. For simple next-departure queries, use GET /stops/:id/departures with duration=20 (or configurable) and return the nearest 3 departures.

Outputs
- Human-readable routes with departure times, transfers, walking distances, estimated arrival, and concise step list.
- Machine-friendly JSON (optional) containing journey id, refreshToken, legs, and stop IDs for programmatic refreshes.

References
- The skill expects to use the v6.bvg.transport.rest API (https://v6.bvg.transport.rest/api.html). See references/API.md for summary and examples.

Examples (triggers)
- "How do I get from Invalidenstraße 43 10115 to Leibnizstraße 62 by public transport?"
- "When is the next U-Bahn from U Rosenthaler Platz?"
- "Find journeys that arrive at Deutsche Oper by 17:50 tonight, fastest option first."

Notes for implementers
- **IBNR format (CRITICAL):** The `/journeys` endpoint requires **base IBNR codes only** (6 digits), not the full ID with `::` suffixes.
  - ❌ Wrong: `de:11000:900110001::3` or `de:11000:900110001`
  - ✅ Correct: `900110001` (extract base 6-digit code from `/stops` results)
  - Process: Call `/stops?query=...` first, extract the 6-digit `id` from results, use that for `/journeys`.
- **URL encoding (CRITICAL):** All query string parameters must be properly URL-encoded using `urllib.parse.quote()` or equivalent. Examples:
  - Space → `%20`
  - `ö` → `%C3%B6`
  - `ü` → `%C3%BC`
  - `Ä` → `%C3%84`
  - Special chars like `&`, `?`, `#` → their percent-encoded equivalents
  - Example: `Schönhauser Allee` → `Sch%C3%B6nhauser%20Allee`
  - Every API call with address/stop name strings in query params must encode before building the URL.
- Prefer stop/station IDs when calling /journeys (more reliable than fuzzy names): Use `/stops?query=...` to resolve names → base IBNR.
- Use `stopovers=true` to build readable step lists; include `entrances=true` when walking-to-entrance accuracy is important.
- Request `results=3` then offer the top 2–3 to the user.
- Handle timezone-aware ISO datetimes; default to Europe/Berlin if none provided.
