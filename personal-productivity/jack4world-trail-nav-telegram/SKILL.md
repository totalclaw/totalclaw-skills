---
name: trail-nav-telegram
description: |
  通过 Telegram 位置消息 (OpenClaw) 提供离线徒步路线指导。在构建/操作 LLM 代理工作流程时使用：(1) 导入 GPX/KML 路线，(2) 使用低标记固定输出回答“我是否偏离路线/我应该走哪条路”，(3) 从 2bulu track_search 抓取/公开发现路线链接，以及 (4) 准备过夜徒步旅行的行程风险清单 + 装备列表。
description_en: >-
  Provide offline hiking route guidance via Telegram location messages (OpenClaw). Use when building/operating LLM agent workflows: (1) import GPX/KML routes, (2) answer "am I off route/which way should I go" with low-token fixed output, (3) scrape/publicly discover route links from 2bulu track_search, and (4) prepare itinerary risk checklist + gear list for overnight hikes.
description_ar: >-
  توفير إرشاد مسارات المشي لمسافات طويلة دون اتصال عبر رسائل موقع Telegram (OpenClaw). استخدمها عند بناء/تشغيل سير عمل وكيل LLM: (1) استيراد مسارات GPX/KML، (2) الإجابة عن "هل خرجت عن المسار/أي طريق أسلك" بمخرجات ثابتة منخفضة العلامات، (3) جلب/اكتشاف روابط المسارات علنًا من 2bulu track_search، و(4) إعداد قائمة مخاطر الرحلة + قائمة المعدات لرحلات المشي للمبيت.
description_ms: >-
  Panduan laluan mendaki luar talian melalui mesej lokasi Telegram (OpenClaw). Gunakan semasa membina/mengendalikan aliran kerja ejen LLM: (1) import laluan GPX/KML, (2) jawab "adakah saya tersasar dari laluan/laluan mana patut saya ambil" dengan output tetap penanda rendah, (3) imbas/penemuan awam pautan laluan daripada 2bulu track_search, dan (4) sediakan senarai semak risiko perjalanan + senarai peralatan untuk perjalanan mendaki bermalam.
description_vi: >-
  Cung cấp hướng dẫn tuyến đi bộ ngoại tuyến qua tin nhắn vị trí Telegram (OpenClaw). Dùng khi xây dựng/vận hành Quy trình trình tác nhân LLM: (1) nhập tuyến GPX/KML, (2) trả lời "tôi có lệch tuyến không/tôi nên đi đường nào" bằng đầu ra ghim đánh dấu thấp, (3) thu thập/khám phá công khai liên kết tuyến từ 2bulu track_search, và (4) chuẩn bị danh sách kiểm tra rủi ro hành trình + danh sách thiết bị cho chuyến đi bộ qua đêm.

---

# Trail Nav via Telegram (low-token)

## Goals
- Use Telegram (iOS) as the UI: user sends **location** + short commands.
- Keep token usage minimal: do **all geometry calculations deterministically**, use LLM only for optional wording.
- Respect access controls: **do not bypass logins/captchas** on external sites.

## Quick workflow
1) **Import route** (GPX/KML) → build a compact RoutePack (simplified polyline + bbox + endpoints).
2) **Bind** route to the chat (`/use <routeId>`).
3) **Guide**: user sends location (or `/g` + location) → reply with 2-line output (machine line + Chinese template).

## Token-saving rules (hard)
- Never send full KML/GPX text into the LLM context.
- Parse route once; store `routeId` + simplified points.
- Output is fixed schema (see references/guide-protocol.md).
- Cache per-chat state: `activeRouteId`, `lastIdx`.

## External discovery (2bulu)
Two supported modes:

1) **Public discovery (no login)**
- Only scrape **public list/search pages** (e.g. `/track/track_search.htm`, `/track/search-<keyword>.htm`).
- Store: title + url + scraped_at.

2) **Manual-login assist (optional)**
- If the user manually logs in (WeChat/QQ/etc.) in a persistent browser profile, automation may proceed **within that same profile**.
- Login/captcha steps must be completed by the user. Do **not** bypass access controls.

Preferred alternative (often simplest): ask the user to export/send the **GPX/KML file via Telegram**; then operate purely on the user-provided route file.

## Safety reminders
- Provide explicit **no-signal** / SOS guidance. See references/safety-checklist.md.
- Encourage “hard cutoffs” for overnight hikes (time, wind/fog, hydration).

## Bundled resources
- Scripts:
  - `scripts/scrape_2bulu_tracks.js` list-page scraper → JSON/CSV + screenshot
  - `scripts/parse_2bulu_kml.js` parse KML → stats + geojson + routepack
  - `scripts/render_route_map.js` render route HTML+PNG map for sharing
  - `scripts/render_route_map_annotated.js` render annotated map (GeoJSON + alerts) to HTML+PNG
  - `scripts/guide_route.js` deterministic off-route guidance from GeoJSON + current location (outputs the 2-4 line guide protocol)
  - `scripts/weather_alert.js` deterministic weather change alert (Open-Meteo) for day_hike/summit_camp/trail_run modes
  - `scripts/outsideclaw_setup.sh` one-command install/update outsideclaw repo into ~/.outsideclaw/app/outsideclaw
  - `scripts/generate_openclaw_snippet.js` prints an OpenClaw config snippet pointing to the installed outsideclaw skill
  - `scripts/patch_openclaw_config.js` patches an OpenClaw config JSON to include the installed skill path (creates .bak)
  - `scripts/openclaw_oneclick_setup.sh` one-click: install outsideclaw + patch config (+ optional gateway restart)
- References:
  - `references/2bulu-notes.md`
  - `references/guide-protocol.md`
  - `references/safety-checklist.md`
  - `references/gear-list-overnight.md`
  - `references/qiniangshan_alerts.json` risk-based key-node alerts (used for map annotations + alert triggering)
  - `references/route-alerts.md` alerts schema + how to apply to any route
  - `references/share-bundles.md` share route bundles between outsideclaw agents
  - `references/outsideclaw-integration.md` install outsideclaw repo + generate OpenClaw config snippet
  - `references/openclaw-oneclick.md` one-click OpenClaw integration (install + patch + optional restart)
