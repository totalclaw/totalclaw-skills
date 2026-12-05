---
name: travel-price-drop-visa-reminder
description: 通过安全、只读的指导来计划旅行价格监控以及签证或文件提醒。当用户需要降价提醒、旅行清单或签证时间表而无需预订或付款操作时使用。
description_en: "Plan your trip with secure, read-only guidance price monitoring and visa or document reminders. Used when users need price drop alerts, travel checklists or visa schedules without the need for booking or payment operations."
description_ar: "خطط لرحلتك من خلال مراقبة الأسعار والإرشادات الآمنة للقراءة فقط وتذكيرات التأشيرة أو المستندات. يُستخدم عندما يحتاج المستخدمون إلى تنبيهات بشأن انخفاض الأسعار أو قوائم السفر أو جداول التأشيرات دون الحاجة إلى عمليات الحجز أو الدفع."
description_ms: "Rancang pemantauan harga perjalanan serta peringatan visa atau dokumen melalui panduan selamat dan baca sahaja. Gunakan apabila pengguna memerlukan peringatan penurunan harga, senarai semak perjalanan atau jadual visa tanpa operasi tempahan atau pembayaran."
description_vi: "Lập kế hoạch giám sát giá du lịch và nhắc nhở visa hoặc giấy tờ thông qua hướng dẫn an toàn, chỉ đọc. Sử dụng khi người dùng cần nhắc nhở giảm giá, danh sách du lịch hoặc lịch trình visa mà không cần thao tác đặt chỗ hoặc thanh toán."

---

# Travel Price Drop and Visa Reminder

## Goal
Create a travel monitoring plan with price thresholds and visa or document reminders.

## Best fit
- Use when the user wants flight or hotel price tracking.
- Use when the user needs visa, passport, or document timelines.
- Use when the user wants a clear reminder schedule.

## Not fit
- Avoid when the user asks to book or pay.
- Avoid when the user wants scraped data from restricted sites.
- Avoid when legal or visa advice is requested.

## Quick orientation
- `references/overview.md` for workflow and quality bar.
- `references/auth.md` for access and token handling.
- `references/endpoints.md` for optional integrations and templates.
- `references/webhooks.md` for async event handling.
- `references/ux.md` for intake questions and output formats.
- `references/troubleshooting.md` for common issues.
- `references/safety.md` for safety and privacy guardrails.

## Required inputs
- Origin, destination, and date range with flexibility.
- Budget or target price thresholds.
- Traveler nationality and passport expiry date.
- Reminder preferences and timezone.

## Expected output
- Price watch plan with thresholds and alert cadence.
- Visa or document checklist with due dates.
- Draft reminder messages.
- Summary of assumptions and data sources.

## Operational notes
- Use only official or user-provided data sources.
- Flag that price data can be delayed or incomplete.
- Do not provide legal advice; cite official sources only.

## Security notes
- Do not request payment details or account credentials.
- Avoid sharing personal travel documents.

## Safe mode
- Monitor and draft reminders only.
- No booking or payment actions.

## Sensitive ops
- Booking, paying, or handling visas directly is out of scope.
