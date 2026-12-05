---
name: new-visitor-cold-start
description: |
  通过基于行为的个性化来转化首次商店访客 — 浏览路径 → 偏好细分 → 匹配的一阶激励 → 弹出时间（包括退出意图）。当用户希望为新访客提供冷启动优惠、与他们查看的内容相关的首次购买优惠券、退出意图或定时模式，或者在电子邮件捕获之前引入匿名流量时使用。内置步骤：监控路径、对偏好进行分类、匹配一阶优惠券或礼物、设置触发器（退出意图和替代方案）。请勿仅用于赢回现有客户的忠诚度、没有首次访问镜头的购买后流程，或没有行为目标询问的纯合法优惠券政策。
description_en: "Convert first-time store visitors through behavior-based personalization - browse path → preference segment → matched first-order incentive → popup timing (including exit intent). Use when the user wants cold-start offers for new visitors, first-purchase coupons related to what they viewed, exit intent or timed modes, or to warm up anonymous traffic before email capture. Built-in steps: monitor path, classify preference, match first-order coupon or gift, set triggers (exit intent and alternatives). Do not use solely for loyalty win-back of existing customers, post-purchase flows without a first-visit angle, or pure legal coupon policy without behavioral targeting."
description_ar: "حوّل زوار المتجر لأول مرة عبر تخصيص قائم على السلوك — مسار التصفح → تقسيم التفضيلات → حافز أول مطابق → توقيت النافذة المنبثقة (بما في ذلك نية الخروج). استخدمه عندما يريد المستخدم عرضًا للبدء البارد للزوار الجدد أو قسيمة شراء أولى مرتبطة بما يشاهدونه أو نية خروج أو أنماطًا مؤقتة أو جذب حركة مجهولة قبل التقاط البريد الإلكتروني. خطوات مدمجة: مراقبة المسار، تصنيف التفضيلات، مطابقة قسيمة أو هدية أولى، إعداد المشغلات (نية الخروج والبدائل). لا تستخدمه فقط لاستعادة العملاء الحاليين أو مسارات ما بعد الشراء دون منظور الزيارة الأولى أو سياسات القسائم القانونية البحتة دون سؤال عن هدف سلوكي."
description_ms: "Tukar pelawat kedai kali pertama melalui pemperibadian berasaskan tingkah laku — laluan pelayaran → segmentasi keutamaan → insentif pesanan pertama yang sepadan → masa pop timbul (termasuk niat keluar). Gunakan apabila pengguna mahukan tawaran permulaan sejuk untuk pelawat baharu, kupon pembelian pertama berkaitan kandungan yang dilihat, niat keluar atau mod bermasa, atau memperkenalkan trafik tanpa nama sebelum tangkapan e-mel. Langkah terbina dalam: pantau laluan, klasifikasikan keutamaan, padankan kupon atau hadiah pesanan pertama, pencetus Tetapan (niat keluar dan alternatif Penyelesaian). Jangan gunakan semata-mata untuk kesetiaan menang semula pelanggan sedia ada, aliran selepas pembelian tanpa rakaman lawatan pertama, atau dasar kupon sah semata-mata tanpa pertanyaan sasaran tingkah laku."
description_vi: "Chuyển đổi khách truy cập cửa hàng lần đầu thông qua cá nhân hóa dựa trên hành vi — đường dẫn duyệt → phân khúc sở thích → ưu đãi bậc một phù hợp → thời điểm bật lên (bao gồm ý định thoát). Sử dụng khi người dùng muốn cung cấp ưu đãi khởi đầu cho khách mới, phiếu giảm giá mua lần đầu liên quan đến nội dung họ xem, ý định thoát hoặc chế độ hẹn giờ, hoặc giới thiệu lưu lượng ẩn danh trước khi thu thập email. Các bước tích hợp: giám sát đường dẫn, phân loại sở thích, khớp phiếu giảm giá hoặc quà tặng bậc một, Cài đặt kích hoạt (ý định thoát và thay thế Giải pháp). Không chỉ sử dụng cho khách hàng trung thành giành lại, quy trình sau mua không có cảnh quay lần truy cập đầu, hoặc chính sách phiếu giảm giá thuần túy hợp pháp không có mục tiêu hành vi."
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
