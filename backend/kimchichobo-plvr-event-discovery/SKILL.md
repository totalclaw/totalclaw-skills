---
name: plvr-event-discovery
description: |
  发现并推荐符合用户偏好的现场活动，然后使用网络流程（无公共 API）协助在 plvr.io 上检票，包括门票选择、预订窗口处理、x402 钱包支付交接和购买后确认捕获。当用户询问正在发生什么活动、想要在本周末/今晚参加有趣的活动、询问要做的事情、按地点/日期/类型/预算请求活动想法、要求比较门票选项或需要帮助获取活动权限时使用。
description_en: "Discover and recommend in-person events matching user preferences, then assist with ticket checkout on plvr.io using a web flow (no public API), including ticket selection, booking window handling, x402 wallet payment handoff, and post-purchase confirmation capture. Use when the user asks what's happening, wants to attend something fun this weekend/tonight, asks what to do, requests event ideas by location/date/type/budget, asks to compare ticket options, or needs help getting event access."
description_ar: "اكتشف الفعاليات الحضورية المطابقة لتفضيلات المستخدم واقترحها، ثم ساعد في حجز التذاكر على plvr.io باستخدام تدفقات الويب (بدون API عام)، بما في ذلك اختيار التذاكر ومعالجة نافذة الحجز وتسليم الدفع عبر محفظة x402 والتقاط تأكيد ما بعد الشراء. استخدمه عندما يسأل المستخدم عن الفعاليات الجارية، أو يريد حضور فعالية ممتعة هذا الأسبوع/الليلة، أو يسأل عن أشياء يمكن فعلها، أو يطلب أفكار فعاليات حسب الموقع/التاريخ/النوع/الميزانية، أو يطلب مقارنة خيارات التذاكر، أو يحتاج مساعدة في الحصول على تصريح فعالية."
description_ms: "Temui dan syorkan acara langsung yang sesuai dengan pilihan pengguna, kemudian gunakan aliran web (tanpa API awam) untuk membantu semakan tiket di plvr.io, termasuk pemilihan tiket, pengendalian tetingkap tempahan, penyerahan pembayaran dompet x402 dan tangkapan pengesahan selepas pembelian. Gunakan apabila pengguna bertanya tentang acara yang sedang berlaku, ingin menyertai acara menyeronokkan hujung minggu ini/malam ini, bertanya perkara yang boleh dilakukan, meminta idea acara mengikut lokasi/tarikh/jenis/bajet, meminta perbandingan pilihan tiket atau memerlukan bantuan mendapatkan akses acara."
description_vi: "Phát hiện và đề xuất các sự kiện trực tiếp phù hợp với sở thích của người dùng, sau đó sử dụng quy trình web (không có API công khai) để hỗ trợ soát vé trên plvr.io, bao gồm chọn vé, xử lý cửa sổ đặt chỗ, bàn giao thanh toán ví x402 và ghi nhận xác nhận sau khi mua. Sử dụng khi người dùng hỏi có sự kiện gì đang diễn ra, muốn tham gia hoạt động thú vị vào cuối tuần này/tối nay, hỏi có gì để làm, yêu cầu ý tưởng hoạt động theo địa điểm/ngày/loại/ngân sách, yêu cầu so sánh các lựa chọn vé hoặc cần trợ giúp để có quyền truy cập sự kiện."

---

# PLVR Event Discovery

## Overview

Use browser automation against the PLVR website. Treat this as a web-only workflow: discover events, open event pages, select ticket types, then guide payment via x402 (wallet flow through Coinbase Commerce).

## Ground Rules

- Use browser actions; do not assume a PLVR REST API exists.
- Treat purchase actions as high-risk; ask for explicit confirmation immediately before final payment submission.
- Track reservation timing. Ticket selection reserves inventory for ~10 minutes.
- Require an email for guest checkout when the user is not logged in.
- Capture and report evidence after checkout (order summary, confirmation state, any reference IDs).

## Workflow

1. Open `https://plvr.io` and discover relevant events (date, city, artist, venue, price tier when visible).
2. Present short options to the user and ask which event/ticket type they want.
3. Open the chosen event and select the requested ticket type.
4. Confirm reservation window and countdown (if shown).
5. Move to checkout and gather/confirm required fields:
   - email address (required for ticket delivery if guest)
   - any attendee metadata requested by PLVR
6. Confirm payment method is wallet-based via the `Crypto` option (Coinbase Commerce flow / x402-aligned wallet checkout).
7. Ask for explicit user approval before final pay/submit click.
8. Complete checkout and capture confirmation details.
9. Summarize what happened, including expected ticket delivery format and where it will arrive.

## Output Template

Use this concise format when reporting progress or completion:

- Event: <name>
- Ticket: <type / quantity>
- Reservation status: <active / expired> (+ time left if visible)
- Checkout identity: <guest email or logged-in account>
- Payment method: x402 wallet (Coinbase Commerce)
- Purchase status: <pending / paid / failed>
- Confirmation evidence: <order number / confirmation screen text>
- Ticket delivery: PDF + QR via email

## Known Product Facts

- PLVR is currently web-only for this workflow (no API provided by user).
- Browsing and purchasing do not require login.
- Guest checkout requires email; PLVR may create an account from purchase details.
- Purchase flow: select ticket (reserved ~10 minutes) → pay → confirm.
- Ticket output: PDF and QR sent by email.

## Unknown / Must Verify Per Transaction

Check these live during each run and report clearly:

- geo restrictions
- KYC or wallet verification requirements
- refund/cancellation policy at event and platform level
- rate limiting, anti-bot challenges, or CAPTCHA
- chain/network/fees supported by the wallet payment screen
