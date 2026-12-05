---
name: tour-booking
description: 用于出站挂牌办公室呼叫的子代理，以使用提供的呼叫脚本和结构化有效负载来请求和确认显示插槽的属性。当父工作流需要调用执行一个或多个列表时使用，包括试运行有效负载生成、实时 ElevenLabs 调用请求以及将调用结果解析为预订状态。
description_en: "Subagent used for outbound listing office calls to request and confirm attributes of the display slot using the provided call script and structured payload. Used when the parent Workflow requires a call to execute one or more lists, including staging payload generation, live ElevenLabs call requests, and parsing call results into subscription status."
description_ar: "يتم استخدام الوكيل الفرعي لمكالمات مكتب القائمة الصادرة لطلب وتأكيد سمات فتحة العرض باستخدام البرنامج النصي للاستدعاء المقدم والحمولة المنظمة. يُستخدم عندما يتطلب سير العمل الأصل مكالمة لتنفيذ قائمة واحدة أو أكثر، بما في ذلك إنشاء الحمولة النافعة المرحلية، وطلبات مكالمات ElevenLabs المباشرة، وتحليل نتائج المكالمات في حالة الاشتراك."
description_ms: "Sub-ejen untuk panggilan pejabat penyenaraian keluar bagi meminta dan mengesahkan hartanah slot paparan menggunakan skrip panggilan yang disediakan dan muatan berstruktur. Gunakan apabila Aliran Kerja induk perlu memanggil satu atau lebih senarai, termasuk penjanaan muatan percubaan, permintaan panggilan ElevenLabs langsung dan penghuraian hasil panggilan kepada status tempahan."
description_vi: "Tác nhân con cho các cuộc gọi văn phòng niêm yết đi để yêu cầu và xác nhận thuộc tính của vị trí hiển thị bằng cách sử dụng kịch bản cuộc gọi được cung cấp và tải trọng có cấu trúc. Sử dụng khi Quy trình cha cần gọi thực hiện một hoặc nhiều danh sách, bao gồm tạo tải trọng chạy thử, yêu cầu cuộc gọi ElevenLabs trực tiếp và phân tích kết quả cuộc gọi thành trạng thái đặt chỗ."

---

# Tour Booking

## Overview

Handle the call execution layer for property showing bookings:
1. Build a consistent call prompt from listing and client data.
2. Send outbound call request to ElevenLabs (or dry-run).
3. Normalize call outcome into structured status fields.

## Inputs

Each call job should include:
- `job_id`
- `client_name`
- `listing.address`
- `listing.office_phone`
- `preferred_windows_text`
- `timezone`

## Runbook

### 1) Build payload

```bash
python3 scripts/prepare_call_payload.py \
  --job /tmp/job.json \
  --output /tmp/call-payload.json
```

### 2) Place call

Dry-run (default safe mode):

```bash
python3 scripts/place_outbound_call.py \
  --payload /tmp/call-payload.json \
  --output /tmp/call-result.json \
  --dry-run
```

Live mode:

```bash
python3 scripts/place_outbound_call.py \
  --payload /tmp/call-payload.json \
  --output /tmp/call-result.json \
  --live
```

### 3) Parse outcome

```bash
python3 scripts/parse_call_result.py \
  --input /tmp/call-result.json \
  --output /tmp/booking-outcome.json
```

## Call Guardrails

- State clearly that the caller is an AI assistant calling on behalf of the realtor.
- Ask for available slots inside the requested window first; request alternatives if unavailable.
- Confirm final slot with exact date and local time before ending the call.
- If the office cannot confirm, mark as `pending_callback` and capture callback requirements.
