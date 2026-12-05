---
name: honeybook
description: This skill should be used when the user asks about HoneyBook client-portal data. Triggers on phrases like "check HoneyBook", "sign contract", "pay invoice", "HoneyBook vendors", "unsigned contracts", "open invoices", or any request involving wedding-vendor contracts, invoices, brochures, proposals, or payments via HoneyBook.
description_zh: "当用户询问 HoneyBook 客户门户数据时应使用此技能。触发短语包括“检查 HoneyBook”“签署合同”“支付发票”“HoneyBook 供应商”“未签署合同”“未结发票”，或任何涉及婚礼供应商合同、发票、宣传册、提案或通过 HoneyBook 付款的请求。"
description_ar: >-
  ينبغي استخدام هذه المهارة عندما يسأل المستخدم عن بيانات بوابة عملاء HoneyBook. تُفعّل عند عبارات مثل "تحقق من HoneyBook" أو "وقّع العقد" أو "ادفع الفاتورة" أو "بائعو HoneyBook" أو "العقود غير الموقعة" أو "الفواتير المفتوحة" أو أي طلب يتعلق بعقود بائعي حفلات الزفاف أو الفواتير أو الكتيبات أو العروض أو المدفوعات عبر HoneyBook.
description_ms: >-
  Kemahiran ini harus digunakan apabila pengguna bertanya tentang data portal klien HoneyBook. Mencetus pada frasa seperti "semak HoneyBook", "tandatangan kontrak", "bayar invois", "vendor HoneyBook", "kontrak tidak ditandatangani", "invois terbuka", atau sebarang permintaan melibatkan kontrak vendor perkahwinan, invois, risalah, cadangan, atau pembayaran melalui HoneyBook.
description_vi: "Kỹ năng này nên được dùng khi người dùng hỏi về dữ liệu cổng khách hàng HoneyBook. Kích hoạt khi có các cụm từ như 'kiểm tra HoneyBook', 'ký hợp đồng', 'thanh toán hóa đơn', 'nhà cung cấp HoneyBook', 'hợp đồng chưa ký', 'hóa đơn mở' hoặc bất kỳ yêu cầu nào liên quan đến hợp đồng nhà cung cấp đám cưới, hóa đơn, tài liệu quảng cáo, đề xuất hoặc thanh toán qua HoneyBook."
---

# honeybook-mcp

MCP server for HoneyBook's client portal — 8 tools for viewing contracts and invoices across multiple wedding vendors, with magic-link session capture and deep-link fallback for signing and paying.

## Tools

- `use_magic_link` — Capture a session from a vendor magic-link URL
- `list_active_sessions` — Show currently active portal sessions
- `list_workspace_files` — All files one vendor has shared (filter by type)
- `get_workspace_file` — Full detail for one file
- `get_workspace` — Workspace detail + status flags
- `list_payment_methods` — Saved payment methods
- `sign_contract` — Deep link to sign in portal (requires `confirm:true`)
- `pay_invoice` — Deep link to pay in portal (requires `confirm:true`)

## Workflows

- **First time** → user pastes magic-link URL from vendor email → `use_magic_link` → session captured
- **"What contracts haven't I signed?"** → `list_workspace_files` with `file_type=agreement`, filter by `is_file_accepted=false`
- **"Summarize my HB status with Silk Veil"** → `get_workspace` (status flags) + `list_workspace_files`
- **"Send me a link to sign the photographer's contract"** → `list_workspace_files` → `sign_contract` with `confirm:true`
- **"Which invoices are overdue?"** → `list_workspace_files` with `file_type=invoice`, sort by due date

## Notes

- Each vendor = separate session keyed by portal origin (e.g. `https://acme.hbportal.co`)
- Sessions cached in `~/.honeybook-mcp/sessions.json` (mode 0600)
- Write tools (`sign_contract`, `pay_invoice`) return deep links in v2
- Session expires → re-run `use_magic_link` with a fresh URL from the vendor's email
