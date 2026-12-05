---
name: travel-cog
description: |
  真正的旅行计划需要真正的研究——而不是重复使用的博客列表。 DeepResearch Bench（2026 年 2 月）排名第一，适用于旅行。 CellCog 研究当前价格、签证要求、天气模式、当地活动和隐藏的瑰宝，然后以精美的 PDF 或交互式仪表板形式提供完整的行程。 AI旅行规划师，旅行行程、假期规划、旅游研究、航班规划、酒店推荐、旅游指南。
description_en: "Real travel plans need real research — not recycled blog lists. DeepResearch Bench (February 2026) ranks #1 for travel. CellCog researches current prices, visa requirements, weather patterns, local events and hidden gems, then delivers a complete itinerary as a polished PDF or interactive dashboard. AI travel planner, travel itinerary, vacation planning, travel research, flight planning, hotel recommendations, travel guide."
description_ar: "التخطيط الحقيقي للسفر يتطلب بحثًا حقيقيًا — لا قوائم مدونات معاد استخدامها. DeepResearch Bench (فبراير 2026) المرتبة الأولى، مناسب للسفر. يبحث CellCog في الأسعار الحالية ومتطلبات التأشيرات وأنماط الطقس والفعاليات المحلية والجواهر الخفية، ثم يقدّم خط سير كاملًا بصيغة PDF أنيقة أو لوحة تفاعلية. مخطط سفر بالذكاء الاصطناعي، خطط السفر، تخطيط العطلات، البحث السياحي، تخطيط الرحلات، توصيات الفنادق، أدلة السفر."
description_ms: "Pelan perjalanan sebenar memerlukan penyelidikan sebenar—bukan senarai blog yang digunakan semula. DeepResearch Bench (Februari 2026) ranking pertama, sesuai untuk perjalanan. CellCog menyelidik harga semasa, keperluan visa, corak cuaca, aktiviti tempatan dan permata tersembunyi, kemudian menyediakan itinerari lengkap dalam bentuk PDF yang cantik atau papan pemuka interaktif. Perancang perjalanan AI, itinerari perjalanan, perancangan percutian, penyelidikan pelancongan, perancangan penerbangan, cadangan hotel, panduan pelancongan."
description_vi: "Một kế hoạch du lịch thực sự cần nghiên cứu thực sự — không phải danh sách blog dùng lại. DeepResearch Bench (tháng 2 năm 2026) xếp hạng số 1, phù hợp cho du lịch. CellCog nghiên cứu giá hiện tại, yêu cầu visa, mô hình thời tiết, hoạt động địa phương và những viên ngọc ẩn, sau đó cung cấp lịch trình đầy đủ dưới dạng PDF đẹp mắt hoặc bảng điều khiển tương tác. AI lập kế hoạch du lịch, lịch trình du lịch, lập kế hoạch kỳ nghỉ, nghiên cứu du lịch, lập kế hoạch chuyến bay, gợi ý khách sạn, hướng dẫn du lịch."
metadata:
  openclaw:
    emoji: "✈️"
author: CellCog
dependencies: [cellcog]
---

# Travel Cog - AI Travel Planner Powered by CellCog

**Real travel planning needs real research — not recycled blog listicles.**

#1 on DeepResearch Bench (Feb 2026) applied to travel. CellCog researches current prices, visa requirements, weather patterns, local events, and hidden gems — then delivers complete itineraries as beautiful PDFs or interactive dashboards. Every recommendation grounded in fresh data, not outdated travel guides.

---

## Prerequisites

This skill requires the `cellcog` skill for SDK setup and API calls.

```bash
clawhub install cellcog
```

**Read the cellcog skill first** for SDK setup. This skill shows you what's possible.

**Quick pattern (v1.0+):**
```python
result = client.create_chat(
    prompt="[your travel planning request]",
    notify_session_key="agent:main:main",
    task_label="travel-task",
    chat_mode="agent"
)
```

---

## What You Can Plan

### Complete Trip Itineraries

Day-by-day plans with logistics:

- **City Trips**: "Plan a 5-day trip to Tokyo for a first-time visitor who loves food and culture"
- **Multi-City Tours**: "Plan a 2-week Europe trip covering Barcelona, Rome, and Santorini"
- **Business + Leisure**: "Plan a week in Singapore — 3 days of meetings, 4 days exploring"
- **Family Vacations**: "Plan a 10-day family trip to Costa Rica with kids ages 6 and 10"
- **Budget Travel**: "Plan a backpacking route through Southeast Asia for 3 weeks under $2,000"

**Example prompt:**
> "Plan a 7-day trip to Japan:
> 
> Travelers: Couple, late 20s, first time in Japan
> Dates: April 5-12, 2026 (cherry blossom season)
> Interests: Food (especially ramen and sushi), temples, photography, some nightlife
> Budget: Mid-range ($200-300/day for two)
> Base cities: Tokyo (3 nights), Kyoto (3 nights), Osaka (1 night)
> 
> Include: Day-by-day itinerary, restaurant recommendations, transport between cities
> (Shinkansen vs. bus), estimated costs, cherry blossom viewing spots, and tips
> for navigating without Japanese.
> 
> Deliver as a beautiful PDF I can reference on my phone."

### Travel Research

Deep-dive research before you book:

- **Destination Comparison**: "Compare Bali vs. Thailand for a 2-week December honeymoon"
- **Visa Research**: "What visa requirements do US citizens need for a 30-day trip through Central America?"
- **Safety & Health**: "Research travel safety and health recommendations for Colombia in 2026"
- **Seasonal Analysis**: "When is the best time to visit Patagonia? Research weather, crowds, and costs by month"
- **Local Events**: "What festivals and events are happening in Portugal in September 2026?"

### Logistics & Practical Info

The details that matter:

- **Packing Lists**: "Create a packing list for 2 weeks in Iceland in February"
- **Budget Breakdowns**: "Estimate daily costs for backpacking through South America"
- **Transport Guides**: "How to get around Japan — JR Pass vs. individual tickets for my itinerary"
- **Accommodation Strategy**: "Compare hotels vs. Airbnb vs. ryokans for my Japan trip"

---

## Output Formats

| Format | Best For |
|--------|----------|
| **PDF Itinerary** | Phone-friendly, printable, shareable with travel partners |
| **Interactive HTML** | Clickable maps, expandable days, budget tracker |
| **Markdown** | Integration into Notion, Obsidian, or other planning tools |

Specify your preferred format. CellCog defaults to PDF when no format is specified.

---

## Why CellCog for Travel?

| Generic Travel AI | CellCog Travel Cog |
|------------------|-------------------|
| Recycled top-10 lists | Fresh research on current prices and availability |
| One-size-fits-all | Tailored to your dates, budget, interests, and travel style |
| Text-only itineraries | Beautiful PDFs, interactive dashboards, or structured markdown |
| Surface-level tips | Deep research on visa, weather, events, hidden gems |
| Can't do logistics | Estimates costs, compares transport, suggests accommodations |

---

## Chat Mode for Travel

| Scenario | Recommended Mode |
|----------|------------------|
| Single trip itinerary | `"agent"` |
| Quick destination research | `"agent"` |
| Complex multi-country planning with deep research | `"agent team"` |

**Use `"agent"` for most travel planning.**

---

## Tips for Better Travel Plans

1. **Be specific about dates**: Prices, weather, and events vary dramatically by date.

2. **Share your travel style**: "Luxury resort", "budget backpacker", "boutique hotels" changes every recommendation.

3. **Name your interests**: "Food-focused", "adventure activities", "architecture and history", "beach and relaxation"

4. **Set a budget**: Even a rough range helps CellCog calibrate recommendations.

5. **Mention constraints**: "We don't drive", "vegetarian", "traveling with a toddler", "wheelchair accessible"

6. **Ask for a PDF**: CellCog's PDF itineraries are beautiful and phone-friendly — perfect for on-the-go reference.
