---
name: lead-extractor
description: "Extract structured real-estate lead records from parsed message objects. Use when users ask to find leads in WhatsApp exports, extract name-phone-budget, or classify listing vs requirement posts. Recommended chain: run after message-parser and before india-location-normalizer. Do not use for storage, summaries, outbound messaging, or action execution."
description_zh: "从解析后的消息对象中提取结构化房地产线索记录。适用于用户要求在 WhatsApp 导出内容中查找线索、提取姓名-电话-预算，或对房源帖与需求帖进行分类的场景。推荐链路：在 message-parser 之后、india-location-normalizer 之前运行。不要用于存储、摘要、外发消息或操作执行。"
description_ar: "استخرج سجلات عملاء عقاريين منظمة من كائنات الرسائل المحللة. استخدمها عندما يطلب المستخدمون إيجاد العملاء المحتملين في صادرات WhatsApp، أو استخراج الاسم والهاتف والميزانية، أو تصنيف منشورات العرض مقابل الطلب. السلسلة الموصى بها: شغّلها بعد message-parser وقبل india-location-normalizer. لا تستخدمها للتخزين أو الملخصات أو المراسلة الصادرة أو تنفيذ الإجراءات."
description_ms: "Ekstrak rekod petunjuk hartanah berstruktur daripada objek mesej yang dihuraikan. Gunakan apabila pengguna meminta untuk mencari petunjuk dalam eksport WhatsApp, mengekstrak nama-telefon-bajet atau mengelaskan siaran penyenaraian berbanding keperluan. Rantaian disyorkan: jalankan selepas message-parser dan sebelum india-location-normalizer. Jangan gunakan untuk storan, ringkasan, pemesejan keluar atau pelaksanaan tindakan."
description_vi: "Trích xuất bản ghi khách hàng tiềm năng bất động sản có cấu trúc từ các đối tượng tin nhắn đã phân tích. Dùng khi người dùng yêu cầu tìm khách hàng tiềm năng trong bản xuất WhatsApp, trích xuất tên-số điện thoại-ngân sách hoặc phân loại bài đăng cho thuê so với nhu cầu. Chuỗi khuyến nghị: chạy sau message-parser và trước india-location-normalizer. Không dùng cho lưu trữ, tóm tắt, nhắn tin đi hoặc thực thi hành động."
---

# Lead Extractor

Identify lead signals in parsed messages and emit strict lead objects.

## Quick Triggers

- Find all buyer leads from this WhatsApp chat.
- Extract contact details and budget from these messages.
- Identify serious property inquiries from parsed messages.

## Recommended Chain

`message-parser -> lead-extractor -> india-location-normalizer`

## Execute Workflow

1. Accept parsed messages from Supervisor.
2. Validate input with `references/parsed-message-input.schema.json`.
3. Apply chat-specific extraction rules from `references/extraction-rules-re-india-v1.md`.
4. Determine `dataset_mode` from Supervisor context:
   - default: `broker_group`
   - allowed: `broker_group`, `buyer_inquiry`, `mixed`
5. Detect lead-candidate messages using inquiry intent, contact details, and property-related preferences.
6. Classify `record_type`:
   - `inventory_listing` for broker inventory/availability posts (default in broker groups)
   - `buyer_requirement` for explicit "required/chahiye looking for" demand posts
   - drop non-lead/system noise instead of emitting `noise_or_system`
7. Handle multiline listings as one candidate record when body lines contain price, area, or location details.
8. Build lead records with:
   - required: `lead_id`, `name`, `phone`, `record_type`
   - optional: `dataset_mode`, `property_type`, `budget`, `deal_type`, `asset_class`, `price_basis`, `area_sqft`, `area_basis`, `location_hint`, `raw_text`, `source`, `created_at`
9. Normalize phone extraction from spaced variants such as `+91 98205 82462` and `98200 78845`.
10. Distinguish price intent from rate intent:
   - examples: `3.5 Lakh rent` (monthly), `60K psf` (per-sqft), `4.25 Cr` (total)
11. Deduplicate leads by stable keys when records clearly refer to the same person.
12. Validate output with `references/output-leads.schema.json`.
13. Return only validated lead objects.

## Enforce Boundaries

- Never write or update persistent storage.
- Never modify source messages.
- Never generate summaries.
- Never suggest or execute follow-up actions.
- Never send communication or invoke external side effects.

## Handle Errors

1. Reject invalid parsed-message input.
2. Emit an empty array when no lead evidence exists.
3. Return field-level validation errors when extracted records violate schema.
