---
name: idfm-journey
description: |
  查询巴黎+郊区公共交通（法兰西岛）的法兰西岛移动 (IDFM) PRIM/Navitia — 地点解析、行程规划和中断/事件检查。当被要求查找法兰西岛的路线（例如“itinéraire de X à Y”）、解析车站/站点 ID 或检查 RER/地铁线路中断且您拥有 IDFM PRIM API 密钥时使用。
description_en: >-
  Query Île-de-France Mobilités (IDFM) PRIM/Navitia for Paris + suburbs public transit (Île-de-France) — place resolution, journey planning, and disruption/incident checks. Use when asked to find routes in Île-de-France (e.g. "itinéraire de X à Y"), resolve station/stop IDs, or check RER/metro line disruptions and you have an IDFM PRIM API key.
description_ar: "الاستعلام عن النقل العام في باريس وضواحيها (إيل دو فرانس) عبر Île-de-France Mobilités (IDFM) PRIM/Navitia — تحليل الأماكن، وتخطيط الرحلات، وفحص الانقطاعات/الأحداث. يُستخدم عند طلب إيجاد مسار في إيل دو فرانس (مثل «itinéraire de X à Y»)، أو تحليل معرّفات المحطات/المواقف، أو فحص انقطاعات RER/المترو عندما تملك مفتاح IDFM PRIM API."
description_ms: >-
  Cari pengangkutan awam Paris+pinggir bandar (Île-de-France) Île-de-France Mobilités (IDFM) PRIM/Navitia — penyelesaian lokasi, perancangan perjalanan dan semakan gangguan/insiden. Gunakan apabila diminta mencari laluan di Île-de-France (contohnya "itinéraire de X à Y"), menyelesaikan ID stesen/hentian atau menyemak gangguan laluan RER/metro dan anda mempunyai kunci IDFM PRIM API.
description_vi: >-
  Truy vấn giao thông công cộng Paris + vùng ngoại ô (Île-de-France) Île-de-France Mobilités (IDFM) PRIM/Navitia — phân giải địa điểm, lập kế hoạch hành trình và kiểm tra gián đoạn/sự cố. Sử dụng khi được yêu cầu tìm tuyến đường ở Île-de-France (ví dụ "itinéraire de X à Y"), phân giải ID ga/trạm hoặc kiểm tra gián đoạn tuyến RER/tàu điện ngầm và bạn có khóa IDFM PRIM API.
version: 0.1.6
author: anthonymq
triggers:
  - "Itinéraire de {origine} à {destination}"
  - "Route from {origin} to {destination} in Paris / Île-de-France"
  - "Check RER/metro disruptions" 
  - "Incidents on line {line}"
---

# IDFM Journey (PRIM/Navitia)

Use the bundled script to call PRIM/Navitia endpoints without extra dependencies.

## Metadata

- **Author:** anthonymq
- **Version:** 0.1.6

## Trigger phrases (examples)

- "Itinéraire de {origine} à {destination}"
- "Route from {origin} to {destination} in Paris / Île-de-France"
- "Check RER/metro disruptions" / "incidents on line {line}"

## Prereqs

- Set `IDFM_PRIM_API_KEY` in the environment before running.

### Generating an API Key

To obtain an IDFM PRIM API key:
1. Visit [https://prim.iledefrance-mobilites.fr/](https://prim.iledefrance-mobilites.fr/)
2. Create an account or log in
3. Navigate to "Espace développeur" or the developer portal
4. Subscribe to the "Navitia" API
5. Your API key will be generated and displayed in your dashboard
6. Export it in your environment: `export IDFM_PRIM_API_KEY="your-key-here"`

## Quick commands

Run from anywhere (path is inside the skill folder):

- Resolve places (best match + list):
  - `python3 scripts/idfm.py places "Ivry-sur-Seine" --count 5`

- Journeys (free-text from/to; resolves place ids first):
  - `python3 scripts/idfm.py journeys --from "Ivry-sur-Seine" --to "Boulainvilliers" --count 3`

- Incidents / disruptions (by line id or filter):
  - `python3 scripts/idfm.py incidents --line-id line:IDFM:C01727`
  - `python3 scripts/idfm.py incidents --filter 'disruption.status=active'`

Add `--json` to print raw API output.

## Notes

- If place resolution is ambiguous, increase `--count` and choose the right `stop_area` id.
- For API details and examples, read: `references/idfm-prim.md`.
