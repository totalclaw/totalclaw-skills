---
name: subwayskill
description: |
  获取纽约地铁出发时间。当用户询问地铁列车时使用，
  通勤时间、下一趟火车的时间或纽约市的交通时间表。涵盖所有
  地铁线路（1-7、A-G、J、Z、L、N、Q、R、W、S、SIR）。
description_en: "Get NYC subway departure times. Use when the user asks about subway trains, commute times, next train times, or transit schedules in New York City. Covers all subway lines (1-7, A-G, J, Z, L, N, Q, R, W, S, SIR)."
description_ar: "احصل على أوقات مغادرة مترو نيويورك. استخدمها عندما يسأل المستخدم عن قطارات المترو أو أوقات التنقل أو وقت القطار التالي أو جداول النقل في مدينة نيويورك. تغطي جميع خطوط المترو (1-7، A-G، J، Z، L، N، Q، R، W، S، SIR)."
description_ms: "Dapatkan masa berlepas kereta api bawah tanah New York. Gunakan apabila pengguna bertanya tentang kereta api bawah tanah, masa perjalanan, masa kereta api seterusnya atau jadual pengangkutan New York City. Meliputi semua laluan kereta api bawah tanah (1-7, A-G, J, Z, L, N, Q, R, W, S, SIR)."
description_vi: "Lấy giờ khởi hành tàu điện ngầm New York. Dùng khi người dùng hỏi về tàu điện ngầm, giờ đi làm, giờ chuyến tàu tiếp theo hoặc lịch trình giao thông thành phố New York. Bao gồm tất cả các tuyến tàu điện ngầm (1-7, A-G, J, Z, L, N, Q, R, W, S, SIR)."
version: 1.0.0
author: nyluke
tags:
  - transit
  - nyc
  - subway
  - mta
  - commute
homepage: https://github.com/nyluke/subwayskill
license: MIT
allowed-tools: Bash(subwayskill:*)
metadata:
  openclaw:
    emoji: "\U0001F687"
    category: transit
    requires:
      bins:
        - subwayskill
    install:
      - go: github.com/nyluke/subwayskill@latest
---

# NYC Subway Departure Times

Run the `subwayskill` CLI to answer questions about NYC subway times.

## Commands

```bash
# All default stations (Clinton-Washington C, Bergen 2/3, 7 Av Q, Atlantic Av 4/5)
subwayskill

# Specific line and station (fuzzy match — lowercase, partial names work)
subwayskill C clinton-washington
subwayskill 2 bergen

# Filter direction: N (northbound/Manhattan) or S (southbound/Brooklyn)
subwayskill 2 bergen -d N

# Future time — automatically falls back to static schedule
subwayskill 2 bergen -t 19:00

# JSON output for structured data
subwayskill --json
subwayskill C clinton-washington --json

# Control time window (minutes)
subwayskill 2 bergen -w 60
```

## Interpreting output

- **realtime**: live data from MTA GTFS-RT feeds, shows relative times ("3 min") and absolute times
- **scheduled**: static GTFS schedule fallback, shows absolute times only — used when the requested time is beyond realtime coverage
- Directions show destination labels when available (e.g., "Manhattan-bound", "Coney Island-bound")

## Tips

- Station names are fuzzy-matched: "clinton" finds "Clinton-Washington Avs", "atlantic" finds "Atlantic Av-Barclays Ctr"
- If the user doesn't specify a station, run with no args to show all defaults
- If the user asks about a future time (e.g., "when's the 2 train at Bergen at 7pm?"), use `-t HH:MM`
- Use `--json` when you need to do further processing or comparisons
- An unknown station returns suggestions — relay those to the user
