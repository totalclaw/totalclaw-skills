---
name: aviation-agent
description: |
  为飞行员提供航空气象简报和 FAA 参考助理。从 Aviationweather.gov 获取实时 METAR、TAF 和 PIREP（无需 API 密钥）。提供 FAR 第 61/91 部分快速参考、VFR/IFR 天气最小值以及出发/不出发决策支持。当用户询问 METAR、TAF、PIREP、航空天气、我今天可以飞行、VFR/IFR 条件、飞行天气简报、飞行员 FAR 规定、PPL/IFR 训练天气或查询 ICAO 机场代码时使用。
description_en: "Aviation weather briefing and FAA reference assistant for pilots. Fetch real-time METAR, TAF, and PIREP from Aviationweather.gov (no API key required). Provides FAR Part 61/91 quick reference, VFR/IFR weather minimums, and go/no-go decision support. Use when users ask about METAR, TAF, PIREP, aviation weather, can I fly today, VFR/IFR conditions, flight weather briefing, pilot FAR regulations, PPL/IFR training weather, or querying ICAO airport codes."
description_ar: "مساعد إحاطة الطقس الجوي ومرجع FAA للطيارين. يجلب METAR وTAF وPIREP المباشرة من Aviationweather.gov (بدون مفتاح API). يوفر مرجعًا سريعًا لـ FAR الجزء 61/91، الحدود الدنيا للطقس VFR/IFR ودعم قرار الإقلاع/عدم الإقلاع. يُستخدم عندما يسأل المستخدم عن METAR، TAF، PIREP، الطقس الجوي، هل يمكنني الطيران اليوم، ظروف VFR/IFR، إحاطة طقس الطيران، لوائح FAR للطيارين، طقس تدريب PPL/IFR أو الاستعلام عن رموز مطارات ICAO."
description_ms: "Sediakan taklimat cuaca penerbangan dan pembantu rujukan FAA untuk juruterbang. Dapatkan METAR, TAF dan PIREP masa nyata daripada Aviationweather.gov (tanpa kunci API). Sediakan rujukan pantas FAR Bahagian 61/91, minimum cuaca VFR/IFR serta sokongan keputusan berlepas/tidak berlepas. Gunakan apabila pengguna bertanya tentang METAR, TAF, PIREP, cuaca penerbangan, bolehkah saya terbang hari ini, keadaan VFR/IFR, taklimat cuaca penerbangan, peraturan FAR juruterbang, cuaca latihan PPL/IFR atau pertanyaan kod lapangan terbang ICAO."
description_vi: "Cung cấp bản tin thời tiết hàng không và trợ lý tham khảo FAA cho phi công. Lấy METAR, TAF và PIREP thời gian thực từ Aviationweather.gov (không cần khóa API). Cung cấp tham khảo nhanh FAR Phần 61/91, mức tối thiểu thời tiết VFR/IFR và hỗ trợ quyết định cất cánh/không cất cánh. Sử dụng khi người dùng hỏi về METAR, TAF, PIREP, thời tiết hàng không, hôm nay tôi có thể bay không, điều kiện VFR/IFR, bản tin thời tiết bay, quy định FAR cho phi công, thời tiết huấn luyện PPL/IFR hoặc tra cứu mã sân bay ICAO."

---

# Aviation Agent

Aviation weather briefing and FAA reference assistant. Fetches live weather data from aviationweather.gov and provides FAR/AIM quick reference for flight planning and go/no-go decisions.

## Quick Start

```bash
# Get current METAR for Los Angeles International
python3 scripts/metar.py --metar KLAX

# Full briefing: METAR + TAF forecast for two airports
python3 scripts/metar.py --metar KLAX KSFO --taf KLAX KSFO

# Check PIREPs (pilot reports) near Chicago O'Hare, last 4 hours
python3 scripts/metar.py --pirep KORD --hours 4
```

## scripts/metar.py — Weather Data Fetcher

Queries the aviationweather.gov public API (no API key needed). Returns formatted, decoded weather reports with flight category classification.

### Arguments

| Flag | Description | Example |
|------|-------------|---------|
| `--metar ICAO [ICAO ...]` | Fetch current METAR for one or more airports | `--metar KLAX KJFK` |
| `--taf ICAO [ICAO ...]` | Fetch TAF forecast for one or more airports | `--taf KORD` |
| `--pirep ICAO` | Fetch PIREPs within 200 nm of airport | `--pirep KSFO` |
| `--hours N` | Hours of data to retrieve (1-24, default: 2) | `--hours 6` |

Flags can be combined in a single call:
```bash
python3 scripts/metar.py --metar KLAX --taf KLAX --pirep KLAX --hours 3
```

### Output Includes

- Raw report text and decoded fields
- Wind direction/speed/gusts, visibility, cloud layers
- Weather phenomena decoded to plain English (e.g., `+TSRA` -> Heavy Thunderstorm Rain)
- Automatic flight category classification (VFR/MVFR/IFR/LIFR)
- Temperature, dewpoint, altimeter setting

### ICAO Code Format

Codes must be exactly 4 uppercase letters. Common US airports use `K` prefix (e.g., `KLAX`, `KJFK`, `KORD`). International examples: `EGLL` (London Heathrow), `RJTT` (Tokyo Haneda).

## When to Read Which Reference

| User Question | Read This File |
|---------------|----------------|
| "What does BKN025 mean?" / "Decode this METAR" | `references/metar-codes.md` |
| "What does TEMPO mean in this TAF?" / "Explain TAF format" | `references/taf-codes.md` |
| "How many landings do I need to be current?" / "What are VFR minimums in Class D?" | `references/far-quickref.md` |
| "Can I fly today?" / "Is this weather safe for a student pilot?" | `references/decision-guide.md` |
| Go/no-go decision with specific weather data | Run `scripts/metar.py` first, then read `references/decision-guide.md` |

For a full weather briefing workflow:
1. Run `scripts/metar.py` with `--metar` and `--taf` for the departure and destination airports
2. Run `scripts/metar.py` with `--pirep` to check for turbulence/icing reports
3. Read `references/decision-guide.md` to evaluate the weather against personal minimums
4. Read `references/far-quickref.md` if the user needs regulatory specifics

## Flight Category Legend

| Category | Ceiling | Visibility | Marker | Meaning |
|----------|---------|------------|--------|---------|
| **VFR** | > 3,000 ft AGL | > 5 SM | Green | Visual flight rules — clear conditions |
| **MVFR** | 1,000 – 3,000 ft | 3 – 5 SM | Blue | Marginal VFR — proceed with caution |
| **IFR** | 500 – 999 ft | 1 – < 3 SM | Red | Instrument flight rules required |
| **LIFR** | < 500 ft | < 1 SM | Magenta | Low IFR — extremely restricted visibility |

The **more restrictive** of ceiling or visibility determines the category. For example, 10 SM visibility but a 900 ft ceiling is **IFR** (ceiling is the limiting factor).

**Ceiling** is defined as the lowest cloud layer reported as BKN (Broken) or OVC (Overcast). FEW and SCT layers are not ceilings.
