---
name: db-travel
description: |
  使用 Deutsche Bahn API (v6.db.transport.rest) 计划穿越德国和欧洲的旅程。涵盖 ICE、IC、区域列车、S-Bahn、U-Bahn、有轨电车、公共汽车、渡轮。在以下情况下使用：(1) 计划在德国或欧洲跨境铁路旅行，(2) 检查德国/欧洲车站的出发/到达板，(3) 查找车站 ID，(4) 导航柏林、慕尼黑、汉堡等城市。触发有关德国火车、DB、BVG、柏林周边交通、欧洲铁路连接的问题。
description_en: "Plan journeys across Germany and Europe with Deutsche Bahn API (v6.db.transport.rest). Covers ICE, IC, regional trains, S-Bahn, U-Bahn, trams, buses, ferries. Use when: (1) planning rail travel in Germany or cross-border in Europe, (2) checking departure/arrival boards for German/European stations, (3) finding station IDs, (4) navigating cities like Berlin, Munich, Hamburg. Triggers on questions about German trains, DB, BVG, Berlin transit, European rail connections."
description_ar: "استخدم Deutsche Bahn API (v6.db.transport.rest) لتخطيط الرحلات عبر ألمانيا وأوروبا. يغطي ICE وIC والقطارات الإقليمية وS-Bahn وU-Bahn والترام والحافلات والعبارات. استخدمه في الحالات التالية: (1) تخطيط رحلات السكك الحديدية داخل ألمانيا أو عبر الحدود الأوروبية، (2) التحقق من لوحات المغادرة/الوصول في المحطات الألمانية/الأوروبية، (3) البحث عن معرّفات المحطات، (4) التنقل في مدن مثل برلين وميونخ وهامبورغ. يُفعَّل للأسئلة حول القطارات الألمانية، وDB، وBVG، ووسائل النقل حول برلين، ووصلات السكك الحديدية الأوروبية."
description_ms: "Rancang perjalanan merentas Jerman dan Eropah menggunakan Deutsche Bahn API (v6.db.transport.rest). Meliputi ICE, IC, kereta api serantau, S-Bahn, U-Bahn, trem, bas, feri. Gunakan apabila: (1) merancang perjalanan kereta api di Jerman atau rentas sempadan Eropah, (2) menyemak papan berlepas/ketibaan di stesen Jerman/Eropah, (3) mencari ID stesen, (4) menavigasi bandar seperti Berlin, Munich, Hamburg. Cetusan soalan tentang kereta api Jerman, DB, BVG, pengangkutan sekitar Berlin, sambungan kereta api Eropah."
description_vi: "Lập kế hoạch hành trình khắp Đức và châu Âu bằng Deutsche Bahn API (v6.db.transport.rest). Bao gồm ICE, IC, tàu khu vực, S-Bahn, U-Bahn, tàu điện, xe buýt, phà. Dùng khi: (1) lập kế hoạch đi tàu hỏa trong Đức hoặc xuyên biên giới châu Âu, (2) kiểm tra bảng khởi hành/đến tại ga Đức/châu Âu, (3) tìm ID ga, (4) điều hướng các thành phố như Berlin, Munich, Hamburg. Kích hoạt cho câu hỏi về tàu Đức, DB, BVG, giao thông quanh Berlin, kết nối đường sắt châu Âu."

---

# DB Travel

Plan journeys across Germany and Europe via the Deutsche Bahn REST API. Covers ICE, IC/EC, regional trains, S-Bahn, U-Bahn, trams, buses, and ferries — with real-time delays.

**No API key required.** Free public API. Rate limit: 100 req/min.

## Script

`scripts/db-travel.py` — standalone Python 3 CLI, no dependencies beyond stdlib.

### Commands

```bash
# Search for stations/stops
python3 scripts/db-travel.py search "Berlin Hbf"

# Plan a trip (place names auto-resolve)
python3 scripts/db-travel.py trip "Berlin Hbf" "Munich Hbf"

# Depart at specific time
python3 scripts/db-travel.py trip "Berlin Hbf" "Flughafen BER" --time "2025-03-01T10:00:00+01:00"

# Arrive by a specific time
python3 scripts/db-travel.py trip "Hamburg" "Berlin" --time "2025-03-01T14:00:00" --arrive

# Departure board
python3 scripts/db-travel.py departures 8011160 --limit 10

# Arrival board
python3 scripts/db-travel.py arrivals 8011160 --duration 60

# Station details
python3 scripts/db-travel.py stop 8011160
```

All output is JSON.

### Common Station IDs

Use `search` to find IDs. Some common ones:
- Berlin Hbf: `8011160`
- München Hbf: `8000261`
- Hamburg Hbf: `8002549`
- Frankfurt (Main) Hbf: `8000105`
- Köln Hbf: `8000207`
- Flughafen BER: `8089110`

### Products

The API returns product types: `nationalExpress` (ICE), `national` (IC/EC), `regionalExpress`, `regional`, `suburban` (S-Bahn), `subway` (U-Bahn), `tram`, `bus`, `ferry`, `taxi`.

## Presenting Results

When presenting trip results to users:
- Show times in HH:MM local format, not ISO
- Summarize legs concisely: "🚄 ICE 507 Berlin Hbf → München Hbf (10:29–14:25, platform 3)"
- Flag delays: if delay_min > 0, mention it
- For departure boards, filter to relevant modes (skip trams if user asked about long-distance)
- Walking legs can usually be omitted unless distance is significant

## Limitations

- Primarily Germany, but includes international trains (IC/EC to neighboring countries)
- Rate limited to 100 req/min — don't hammer it
- No ticket purchasing
- For Norway, use the entur-travel skill instead
