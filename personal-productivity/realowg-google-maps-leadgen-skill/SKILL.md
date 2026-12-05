---
name: google-maps-leadgen
description: |
  使用自托管 MCP 服务器（“google-maps”）从 Google 地图生成 B2B 潜在客户并导出为 CSV 或 XLSX。当用户要求按国家/城市/行业生成潜在客户、想要丰富电话/网站/电子邮件、想要删除重复数据的潜在客户列表或要求在聊天中发回潜在客户文件（尤其是 Telegram 文件传递​​​​）时使用。
description_en: >-
  Generate B2B leads from Google Maps using a self-hosted MCP server ("google-maps") and export to CSV or XLSX. Use when users ask to generate leads by country/city/industry, want enriched phone/website/email, want a deduplicated lead list, or request the lead file sent back in chat (especially Telegram file delivery).
description_ar: >-
  أنشئ عملاء محتملين B2B من Google Maps وصدّرهم كـ CSV أو XLSX باستخدام خادم MCP مستضاف ذاتيًا ("google-maps"). استخدمه عندما يطلب المستخدم إنشاء عملاء محتملين حسب الدولة/المدينة/الصناعة أو يريد إثراء الهاتف/الموقع/البريد الإلكتروني أو يريد قائمة عملاء محتملين منزوعة التكرار أو يطلب إعادة ملف العملاء المحتملين في الدردشة (خاصة تسليم ملفات Telegram).
description_ms: >-
  Jana prospek B2B daripada Google Maps menggunakan pelayan MCP hos kendiri ("google-maps") dan eksport ke CSV atau XLSX. Gunakan apabila pengguna meminta penjanaan prospek mengikut negara/bandar/industri, mahukan pengayaan telefon/laman web/e-mel, mahukan senarai prospek tanpa pendua atau meminta fail prospek dihantar semula dalam sembang (terutamanya penghantaran fail Telegram).
description_vi: >-
  Tạo khách hàng tiềm năng B2B từ Google Maps bằng máy chủ MCP tự lưu trữ ("google-maps") và xuất sang CSV hoặc XLSX. Dùng khi người dùng yêu cầu tạo khách hàng tiềm năng theo quốc gia/thành phố/ngành, muốn làm phong phú số điện thoại/website/email, muốn danh sách khách hàng tiềm năng đã loại trùng lặp hoặc yêu cầu gửi lại tệp khách hàng tiềm năng trong chat (đặc biệt là chuyển tệp Telegram).

---

# Google Maps Lead Generation (MCP)

Use this skill to run repeatable lead-gen batches from Google Maps via MCP.

## Preconditions

- `mcporter` configured with server `google-maps`.
- Server key in env (`GOOGLE_MAPS_API_KEY`) must be server-compatible (no browser referrer restriction).
- For XLSX output, `openpyxl` available in venv.

## Fast workflow

1. Build query set from geography + target verticals.
2. Run `maps_search_places` for each query.
3. Keep only in-target geography, dedupe by `place_id`.
4. Enrich each place with `maps_place_details`.
5. Export CSV or XLSX.
6. If user asks for file in Telegram, send with `message` tool `action=send` + `media` path.

## Query strategy

Use focused terms instead of broad generic terms.

- Good: `"odoo partner <city> <country>"`, `"erp integrator <city> <country>"`, `"logistics company <city> <country>"`
- Avoid huge overlapping lists in one run; do batches.

## Required output columns (V2)

- `name`
- `address`
- `phone`
- `website`
- `email` (empty if not discoverable)
- `rating`
- `place_id`
- `google_maps_url` (mobile-safe):
  - `https://www.google.com/maps/search/?api=1&query=<NAME>&query_place_id=<PLACE_ID>`

## Cost notes

- Search calls are usually main paid SKU driver.
- Place details add enrichment cost.
- Report rough run cost estimate and mention free-tier caveat.

## Reliability guardrails

- Batch enrich in small chunks (10–50) to avoid long-running timeouts.
- Add retries for transient failures.
- Never commit API keys or sensitive exports.

## Delivery rules

- If user asks for CSV/XLSX file in chat: send via `message` tool (`media` path).
- If user asks specifically for XLSX formatting/edits, use xlsx workflow standards.
- Keep summary concise: count, coverage (`with_phone`, `with_website`, `with_email`), file path/name.
