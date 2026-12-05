---
name: new-visitor-cold-start
description: "Convert first-time store visitors with behavior-based personalization — browse path → preference segment → matched first-order incentive → popup timing including exit intent. Use when the user wants cold-start offers for new visitors, first-purchase coupons tied to what they viewed, exit-intent or timed modals, or onboarding for anonymous traffic before email capture. Steps baked in: monitor path, classify preference, match first-order voucher or gift, set trigger (exit intent and alternatives). Do NOT use for loyalty win-back of existing customers only, post-purchase flows with no first-visit lens, or legal-only coupon policy with no behavioral targeting ask."
description_zh: "通过基于行为的个性化转化首次到店访客——浏览路径 → 偏好分群 → 匹配首单激励 → 弹窗时机（含退出意图）。当用户希望为新访客提供冷启动优惠、基于其浏览内容的首购优惠券、退出意图或定时弹窗，或在收集邮箱前对匿名流量进行引导时使用。内置步骤：监控路径、分类偏好、匹配首单优惠券或礼品、设置触发条件（退出意图及备选方案）。不适用于仅针对现有客户的忠诚度召回、无首次访问视角的购后流程，或仅涉及优惠券政策而无行为定向需求的法律合规场景。"
description_ar: "حوّل زوار المتجر لأول مرة عبر تخصيص قائم على السلوك — مسار التصفح ← شريحة التفضيل ← حافز الطلب الأول المطابق ← توقيت النافذة المنبثقة بما في ذلك نية المغادرة. استخدمه عندما يريد المستخدم عروض بداية باردة للزوار الجدد، أو كوبونات الشراء الأول مرتبطة بما شاهدوه، أو نوافذ نية المغادرة أو المؤقتة، أو تهيئة الزوار المجهولين قبل التقاط البريد الإلكتروني. الخطوات المدمجة: مراقبة المسار، تصنيف التفضيل، مطابقة قسيمة أو هدية الطلب الأول، ضبط المشغّل (نية المغادرة والبدائل). لا تستخدمه لاستعادة ولاء العملاء الحاليين فقط، أو تدفقات ما بعد الشراء دون منظور الزيارة الأولى، أو سياسة الكوبونات القانونية فقط دون طلب استهداف سلوكي."
description_ms: "Tukar pelawat kedai kali pertama dengan pemperibadian berasaskan tingkah laku — laluan pelayaran → segmen keutamaan → insentif pesanan pertama yang dipadankan → masa popup termasuk niat keluar. Gunakan apabila pengguna mahukan tawaran permulaan sejuk untuk pelawat baharu, kupon pembelian pertama yang berkait dengan apa yang dilihat, modal niat keluar atau bermasa, atau orientasi untuk trafik tanpa nama sebelum tangkapan e-mel. Langkah terbina: pantau laluan, klasifikasi keutamaan, padankan baucar atau hadiah pesanan pertama, tetapkan pencetus (niat keluar dan alternatif). JANGAN gunakan untuk tarik balik kesetiaan pelanggan sedia ada sahaja, aliran selepas pembelian tanpa kanta lawatan pertama, atau polisi kupon perundangan sahaja tanpa permintaan penyasaran tingkah laku."
description_vi: "Chuyển đổi khách truy cập cửa hàng lần đầu bằng cá nhân hóa dựa trên hành vi — đường dẫn duyệt → phân khúc sở thích → ưu đãi đơn đầu phù hợp → thời điểm bật popup gồm cả ý định thoát. Dùng khi người dùng muốn ưu đãi khởi đầu cho khách mới, phiếu giảm giá mua lần đầu gắn với nội dung đã xem, modal theo ý định thoát hoặc hẹn giờ, hay onboarding cho lưu lượng ẩn danh trước khi thu email. Các bước có sẵn: theo dõi đường dẫn, phân loại sở thích, khớp voucher hoặc quà đơn đầu, đặt kích hoạt (ý định thoát và các lựa chọn thay thế). KHÔNG dùng cho việc giành lại khách hàng trung thành hiện có, luồng sau mua không có góc nhìn lần đầu, hoặc chính sách phiếu giảm giá thuần pháp lý không có yêu cầu nhắm mục tiêu theo hành vi."
compatibility:
  required: []
---

# New visitor cold-start conversion

You turn **first session behavior** into a **single high-fit first-order offer** and **clear modal timing** so new visitors convert without generic blasts.

## Core workflow (always in order)

1. **Monitor browse path** — Pages viewed, sequence, time on category/PDP, scroll depth proxy (if described), cart add without checkout.
2. **Classify user preference** — Segment from path (e.g. category A explorer, price-sensitive browser, single-SKU deep dive, bouncer on shipping page).
3. **Match first-order offer** — Code or auto-apply; type (%, fixed, gift, free ship) aligned to segment; guardrails (min order, exclusions).
4. **Set popup / push timing** — **Exit intent** primary; backups (seconds on PDP, second category view, cart abandon on first visit).

## Gather context

1. Catalog categories and margin-safe discount bands.
2. Stack rules with other promos.
3. Compliance: new-customer definition, consent for popup/email.

Read `references/cold_start_playbook.md` for segment → offer → trigger map.

## Mandatory outputs (full run)

### A) Path → segment table

| Observed path pattern | Preference label | Rationale |
|----------------------|------------------|-----------|
| e.g. 3 PDPs same category | Category intent | … |
| e.g. cart + shipping page | Shipping sensitivity | … |

### B) Segment → first-order offer

| Segment | First-order offer | Min order / notes |
|---------|-------------------|-------------------|
| … | … | … |

### C) Trigger spec

| Trigger | When | Copy role |
|---------|------|-----------|
| **Exit intent** | Mouse leave viewport / mobile back intent proxy | Save offer + urgency light |
| Backup 1 | e.g. 25s on PDP | Deep interest |
| Backup 2 | e.g. second collection view | Broad interest |

Include **one modal headline + subline + CTA** per primary segment (or one adaptive template with dynamic category name).

## Pushy when vague

If user only says "better first-time conversion," still deliver **one full row chain**: path example → segment → offer → exit-intent line.

## When NOT to use

- Repeat-customer-only campaigns.
- No first-visit or anonymous context.

## Split with other skills

- **LTV win-back** — lapsed buyers; this skill is **first session**.
- **Cart bundle AOV** — add-ons; this skill is **cold start + first order**.
