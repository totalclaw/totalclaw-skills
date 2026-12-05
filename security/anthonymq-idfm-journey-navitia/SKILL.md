---
name: idfm-journey
description: |
  查询法兰西岛移动 (IDFM) PRIM/Navitia，了解地点解析、行程规划和中断/事件检查。当被要求查找法兰西岛的路线（例如“itinéraire de X à Y”）、解析车站/站点 ID 或检查 RER/地铁线路中断且您拥有 IDFM PRIM API 密钥时使用。
description_en: >-
  Query Île-de-France Mobilités (IDFM) PRIM/Navitia for place resolution, journey planning, and disruption/incident checks. Use when asked to find routes in Île-de-France (e.g. "itinéraire de X à Y"), resolve station/stop IDs, or check RER/metro line disruptions and you have an IDFM PRIM API key.
description_ar: "الاستعلام عن Île-de-France Mobilités (IDFM) PRIM/Navitia لتحليل الأماكن وتخطيط الرحلات وفحص الانقطاعات/الأحداث. يُستخدم عند طلب إيجاد مسار في إيل دو فرانس (مثل «itinéraire de X à Y»)، أو تحليل معرّفات المحطات/المواقف، أو فحص انقطاعات RER/المترو عندما تملك مفتاح IDFM PRIM API."
description_ms: >-
  Query Île-de-France Mobilités (IDFM) PRIM/Navitia for place resolution, journey planning and disruption/incident checks. Use when asked to find routes in Île-de-France (e.g. "itinéraire de X à Y"), resolve station/stop IDs, or check RER/metro line disruptions and you have an IDFM PRIM API key.
description_vi: >-
  Truy vấn Île-de-France Mobilités (IDFM) PRIM/Navitia để phân giải địa điểm, lập kế hoạch hành trình và kiểm tra gián đoạn/sự cố. Sử dụng khi được yêu cầu tìm tuyến đường ở Île-de-France (ví dụ "itinéraire de X à Y"), phân giải ID ga/trạm hoặc kiểm tra gián đoạn tuyến RER/tàu điện ngầm và bạn có khóa IDFM PRIM API.

---

# IDFM Journey (PRIM/Navitia)

Use the bundled script to call PRIM/Navitia endpoints without extra dependencies.

## Prereqs

- Set `IDFM_PRIM_API_KEY` in the environment before running.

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
