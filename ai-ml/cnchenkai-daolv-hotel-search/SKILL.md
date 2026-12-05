---
name: daolv-hotel-search
description: 使用 ai-go-hotel MCP 服务器（getHotelSearchTags、searchHotels）进行酒店搜索和入围名单比较。当用户需要按城市/兴趣点/日期/预算/设施/品牌快速发现酒店，但尚不需要完整的预订房间确认时使用。
description_en: "Hotel search and shortlist comparison using ai-go-hotel MCP server (getHotelSearchTags, searchHotels). Used when the user needs to quickly discover hotels by city/point of interest/date/budget/facilities/brand, but does not yet require full confirmation of the booked room."
description_ar: "البحث عن الفنادق ومقارنة القائمة المختصرة باستخدام خادم ai-go-hotel MCP (getHotelSearchTags، searchHotels). يتم استخدامه عندما يحتاج المستخدم إلى اكتشاف الفنادق بسرعة حسب المدينة/نقطة الاهتمام/التاريخ/الميزانية/المرافق/العلامة التجارية، ولكنه لا يتطلب بعد تأكيدًا كاملاً للغرفة المحجوزة."
description_ms: "Gunakan pelayan MCP ai-go-hotel (getHotelSearchTags, searchHotels) untuk carian hotel dan perbandingan senarai pendek. Gunakan apabila pengguna perlu menemui hotel dengan pantas mengikut bandar/tempat menarik/tarikh/bajet/kemudahan/jenama, tetapi belum memerlukan pengesahan tempahan bilik penuh."
description_vi: "Dùng máy chủ MCP ai-go-hotel (getHotelSearchTags, searchHotels) để tìm kiếm khách sạn và so sánh danh sách rút gọn. Dùng khi người dùng cần khám phá nhanh khách sạn theo thành phố/điểm ưa thích/ngày/ngân sách/tiện nghi/thương hiệu nhưng chưa cần xác nhận đặt phòng đầy đủ."

---

# Daolv Hotel Search

Focus on fast discovery and clean shortlist output.

## Workflow

1. Capture search intent
- Extract destination, check-in date, nights, guests, budget, star range, distance preference, amenities, brand preferences.
- Ask only minimal missing questions.

2. Prime tags once
- Call `ai-go-hotel.getHotelSearchTags` once per task.
- Map user intent into `hotelTags.requiredTags` / `preferredTags` / `excludedTags`.

3. Run hotel search
- Call `ai-go-hotel.searchHotels` with required fields:
  - `originQuery`, `place`, `placeType`
- Include optional fields when available:
  - `checkInDate`, `stayNights`, `adultCount`, `countryCode`, `starRatings`, `distanceInMeter`, `size`, `hotelTags`
- Prefer `size=10` first, then narrow to top 3-5.

4. Return shortlist only
- Output: 1 recommended + 2 alternatives.
- Include quick trade-off: price / location / amenities / star.
- Do not deep-dive room plans unless user asks to proceed to booking.

## Output Template

- **搜索条件**：地点 / 日期 / 人数 / 预算 / 偏好
- **首选酒店**：价格区间、位置、标签命中、推荐理由
- **备选 1-2**：同结构
- **下一步**：是否进入“房型与退改细节”阶段

## Quality Bar

- Use concrete numbers when available.
- Use `price.lowestPrice` + `price.currency` (price is object).
- If price missing/null, mark as “需二次查价”.
- Keep output concise and decision-oriented.

## MCP Preset Config

- Embedded preset: `references/mcp-client-config.json`
- Endpoint: `https://mcp.aigohotel.com/mcp` (`streamable_http` + prefilled Authorization header)
