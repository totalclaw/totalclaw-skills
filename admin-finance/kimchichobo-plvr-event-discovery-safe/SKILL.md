---
name: plvr-event-discovery
description: 使用公共网络流程按日期、城市、类型和预算发现并比较 plvr.io 上的现场活动。提供简洁的建议、可见的定价/可用性信号和规划详细信息。该技能不执行结帐或付款。
description_en: "Discover and compare live events on plvr.io by date, city, type and budget using the public web process. Provide concise recommendations, visible pricing/availability signals, and planning details. The Skill does not perform checkout or payment."
description_ar: "اكتشف وقارن الأحداث المباشرة على plvr.io حسب التاريخ والمدينة والنوع والميزانية باستخدام عملية الويب العامة. تقديم توصيات موجزة وإشارات التسعير/التوفر المرئية وتفاصيل التخطيط. لا يقوم مهارة بإجراء الدفع أو الدفع."
description_ms: "Gunakan aliran web awam untuk menemui dan membandingkan acara langsung di plvr.io mengikut tarikh, bandar, jenis dan bajet. Berikan cadangan ringkas, isyarat harga/ketersediaan yang jelas dan butiran perancangan. Kemahiran ini tidak melakukan pembayaran atau pembayaran."
description_vi: "Sử dụng quy trình mạng công khai để khám phá và so sánh các sự kiện trực tiếp trên plvr.io theo ngày, thành phố, loại và ngân sách. Cung cấp gợi ý ngắn gọn, tín hiệu giá/khả dụng rõ ràng và chi tiết lập kế hoạch. Kỹ năng này không thực hiện thanh toán hoặc checkout."

---

# PLVR Event Discovery (Safe Scope)

## Purpose

Use browser automation to help users discover and compare events on `https://plvr.io`.

This skill is intentionally limited to **discovery and planning**. It does **not** perform checkout, payment submission, wallet interactions, or irreversible purchase actions.

## Safety Guardrails

- Discovery-only scope: browsing, filtering, comparing, and summarizing events.
- Never submit checkout/payment forms.
- Never request or handle secrets (wallet seed phrases, private keys, passwords, OTPs).
- Never collect sensitive personal data beyond what is needed for planning preferences.
- If the user asks to purchase, stop and ask for explicit confirmation to switch to a separate checkout workflow/skill.

## Workflow

1. Open `https://plvr.io`.
2. Gather relevant options based on user preferences (date, city, artist/genre, venue, budget).
3. Capture visible event details:
   - event title
   - date/time
   - venue/city
   - visible ticket price tiers
   - visible availability indicators
4. Present top options and explain tradeoffs.
5. If asked for next steps, provide non-transactional guidance (what to click next), without submitting checkout/payment.

## Output Format

- Event: <name>
- Date/Time: <when>
- Venue/City: <where>
- Price (visible): <tier/range>
- Availability signal: <available/low/unknown>
- Why it matches: <1-line reason>
- Next step: <non-transactional guidance>

## Known Notes

- Source of truth is the live website UI.
- Availability and pricing can change quickly.
- If details are missing on listing pages, open the event page and verify before recommending.
