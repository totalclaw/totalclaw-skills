---
name: show-booking
description: |
  预订显示通过电子邮件发送或粘贴的列表详细信息的旅游的房地产，包括提取列表数据、准备出站呼叫作业、协调呼叫子代理、创建日历邀请和返回确认。当用户要求预订一个或多个房产的看房、协调客户的首选窗口或自动进行办公室呼叫而不是手动 BrokerBay 登录流程时使用。
description_en: "Real estate for tours where bookings show listing details sent via email or pasted in, including extracting listing data, preparing outbound call jobs, coordinating call sub-agents, creating calendar invites, and returning confirmations. Use when the user asks to book showings for one or more properties, coordinate a client's preferred windows, or automate office calls instead of the manual BrokerBay login flow."
description_ar: "عقارات للسياحة تحجز العروض التي تُرسل تفاصيل قوائمها عبر البريد الإلكتروني أو تُلصق، بما في ذلك استخراج بيانات القوائم، وإعداد مهام الاتصال الصادرة، وتنسيق الوكلاء الفرعيين للاتصال، وإنشاء دعوات التقويم، وإرجاع التأكيد. استخدمه عندما يطلب المستخدم حجز معاينات لواحد أو أكثر من العقارات، أو تنسيق النوافذ المفضلة للعملاء، أو أتمتة الاتصالات المكتبية بدلًا من عملية تسجيل الدخول اليدوية إلى BrokerBay."
description_ms: "Tempah hartanah pelancongan yang butirannya ditunjukkan melalui senarai yang dihantar atau ditampal melalui e-mel, termasuk mengekstrak data senarai, menyediakan kerja panggilan keluar, menyelaras sub-ejen panggilan, mencipta jemputan kalendar dan memulangkan pengesahan. Gunakan apabila pengguna meminta untuk menempah lawatan untuk satu atau lebih hartanah, menyelaras tetingkap pilihan pelanggan atau membuat panggilan pejabat secara automatik dan bukannya proses log masuk BrokerBay manual."
description_vi: "Đặt và hiển thị thông tin chi tiết bất động sản du lịch được gửi qua email hoặc dán vào danh sách, bao gồm trích xuất dữ liệu danh sách, chuẩn bị công việc gọi đi, điều phối đại lý gọi phụ, tạo lời mời lịch và trả về xác nhận. Sử dụng khi người dùng yêu cầu đặt lịch xem một hoặc nhiều bất động sản, điều phối khung giờ ưu tiên của khách hàng hoặc tự động thực hiện cuộc gọi văn phòng thay vì quy trình đăng nhập BrokerBay thủ công."

---

# Show Booking

## Overview

Execute an end-to-end workflow for showing requests:
1. Parse intake from free-form prompt or email text.
2. Build per-listing call jobs.
3. Hand off call execution to the `tour-booking` sub-agent.
4. Generate calendar invite files from confirmed slots.
5. Return a concise confirmation summary.

## Inputs

Collect these fields before running outbound calls:
- Client full name.
- Listings (address, listing ID if present, office phone, listing office/agent name if present).
- Preferred windows and timezone.
- Booking constraints (lockbox notes, occupants, minimum notice).
- Confirmation target (email/SMS destination for status updates).

If any listing is missing a phone number, flag it as `blocked` and do not place calls for that listing.

## Workflow

### 1) Parse intake

Run:

```bash
python3 scripts/intake_request.py --input-file /path/to/intake.txt --output /tmp/showing-intake.json
```

Or pass inline text:

```bash
python3 scripts/intake_request.py --input-text "Book showings for ..." --output /tmp/showing-intake.json
```

### 2) Build call queue

Run:

```bash
python3 scripts/orchestrate_showings.py --intake /tmp/showing-intake.json --output /tmp/showing-plan.json
```

This produces:
- `call_queue`: listings with phone numbers ready for calls.
- `blocked`: listings missing required data.
- `calendar_candidates`: records ready for invite creation after call confirmation.

### 3) Delegate calling to `tour-booking`

For each `call_queue` record, invoke `tour-booking/scripts/place_outbound_call.py` with:
- Listing metadata.
- Preferred windows.
- Client identity.
- Callback instructions.

If live calling is not approved, run with `--dry-run` and return the generated payload.

### 4) Create invites for confirmed slots

When a listing returns a confirmed date/time:

```bash
python3 scripts/create_invite_ics.py \
  --input /tmp/confirmed-showings.json \
  --output-dir /tmp/showing-invites
```

The script emits one `.ics` file per confirmed showing. Import into Google Calendar or send directly as attachments.

### 5) Return status

Report:
- Confirmed showings with time, address, and invite file path.
- Pending callbacks.
- Blocked listings and the missing field(s).
- Total calls attempted and success/failure counts.

## Guardrails

- Explicitly identify the caller as an AI assistant acting for the brokerage/realtor.
- Respect local telemarketing and consent requirements.
- Keep a full audit trail: request payload, call result, booking outcome, and timestamps.
- Never claim a showing is confirmed until the call result explicitly indicates confirmation.
