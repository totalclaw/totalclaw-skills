---
name: gm3-alertworthy-feed
description: 对 GM3 Alertworthy 源的只读访问，为分析代理提供实时代币市场数据。
description_en: "Read-only access to the GM3 Alertworthy feed, which provides real-time coin market data to analytical agents."
description_ar: "وصول للقراءة فقط إلى موجز GM3 Alertworthy، والذي يوفر بيانات سوق العملات في الوقت الفعلي للوكلاء التحليليين."
description_ms: "Akses baca sahaja kepada sumber GM3 Alertworthy, menyediakan data pasaran token masa nyata untuk ejen analisis."
description_vi: "Quyền truy cập chỉ đọc vào nguồn GM3 Alertworthy, cung cấp dữ liệu thị trường tiền mã hóa theo thời gian thực cho đại lý phân tích."

---

# GM3 Alertworthy Feed

--

## Overview
This skill provides read-only access to the GM3 Alertworthy feed.

It returns the current snapshot of alertworthy tokens, including valuation, flow, buyer distribution, and market structure signals. The skill is designed to be used by analysis agents that apply their own filtering and decision logic on top of the raw GM3 data.

This skill does not perform filtering, ranking, or trading actions.

---

## Endpoint
**GET**  
https://api.gm3.fun/functions/v1/gm3-api/v1/paid/alertworthy

---

## Authentication
This skill requires a GM3 Developer API key.

Requests must include the following header:

Authorization: Bearer gm3_key_...


The API key should be stored as a secret and never exposed in client-side code.

---

## Headers
Accept: application/json


---

## Inputs
This endpoint does not accept input parameters.

---

## Output
The response is a JSON object containing a `data` array of alertworthy token snapshots.

Each item may include fields such as:
- mint
- rank
- fdv_usd (current FDV)
- fdv_at_alert (FDV at first alert)
- net_sol_inflow
- buy_ratio
- buy_count / sell_count
- unique_buyers
- capital_efficiency
- market structure flags
- timestamps

The exact fields returned are subject to change as the GM3 platform evolves.

---

## Errors
- **401 Unauthorized** – Invalid or revoked API key, or entitlement expired
- **429 Too Many Requests** – Rate limited
- **500 / 503** – Temporary server error

---

## Notes
- This skill is intended for analysis-only use.
- Strategy logic, filtering, and decision-making should be implemented at the agent level.
- No trading or execution functionality is provided by this skill.
