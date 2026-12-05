---
name: valiron-payment-interceptor
description: |
  在支付执行之前，使用对手方代理的 @valiron/sdk 信任决策拦截并授权传出的机器对机器支付（x402 或类似）。在实施支付中间件、钱包支出防护、策略引擎、基于信任的允许/拒绝/限制决策、失败打开/失败关闭行为以及可审计的交易风险控制时使用。
description_en: "Intercept and authorize outgoing machine-to-machine payments (x402 or similar) using the counterparty agent's @valiron/sdk trust decision before payment execution. Use when implementing payment middleware, wallet spend guards, policy engines, trust-based allow/deny/limit decisions, fail-open/fail-closed behavior, and auditable transaction risk controls."
description_ar: "اعترض وصرّح بالمدفوعات الصادرة من آلة إلى آلة (x402 أو ما شابه) قبل تنفيذ الدفع باستخدام قرار الثقة @valiron/sdk لوكيل الطرف المقابل. استخدمه عند تنفيذ وسيط الدفع، أو حواجز إنفاق المحفظة، أو محركات السياسات، أو قرارات السماح/الرفض/التقييد القائمة على الثقة، أو سلوك الفشل المفتوح/الفشل المغلق، أو ضوابط مخاطر المعاملات القابلة للتدقيق."
description_ms: "Sebelum pelaksanaan pembayaran, gunakan keputusan kepercayaan @valiron/sdk ejen rakan niaga untuk memintas dan membenarkan pembayaran mesin-ke-mesin keluar (x402 atau serupa). Gunakan semasa melaksanakan middleware pembayaran, perlindungan perbelanjaan dompet, enjin polisi, keputusan benarkan/tolak/had berdasarkan kepercayaan, tingkah laku gagal-buka/gagal-tutup dan kawalan risiko transaksi yang boleh diaudit."
description_vi: "Trước khi thực thi thanh toán, sử dụng quyết định tin cậy @valiron/sdk của đại lý đối tác để chặn và ủy quyền các thanh toán máy với máy gửi đi (x402 hoặc tương tự). Sử dụng khi triển khai phần mềm trung gian thanh toán, bảo vệ chi tiêu ví, chính sách Công cụ, quyết định cho phép/từ chối/giới hạn dựa trên tin cậy, hành vi mở khi lỗi/đóng khi lỗi và kiểm soát rủi ro giao dịch có thể kiểm toán."
metadata: {"openclaw":{"skillKey":"valiron-payment-interceptor","primaryEnv":"VALIRON_API_KEY"}}
---

# Valiron Payment Interceptor

Add a trust gate in front of outgoing agent payments.

## Runtime requirements

Declare and validate runtime prerequisites before enabling the interceptor:

- Node.js runtime compatible with your app and `@valiron/sdk`.
- Installed dependencies:
  - `@valiron/sdk`
  - Your payment rail package(s) (x402 or equivalent) used by the host app.
- Configuration/credentials (via secret manager or env vars):
  - `VALIRON_API_KEY` (optional today; reserved for authenticated deployments)
  - `VALIRON_BASE_URL` (if using non-default endpoint)
  - `VALIRON_TIMEOUT_MS` (optional, with safe default)
- Policy/config inputs:
  - Decision policy JSON (route-to-action matrix)
  - Spend limit defaults and per-route overrides

Fail startup (or fail closed for payment endpoints) when required policy/config inputs are missing. If your deployment enforces SDK auth, treat `VALIRON_API_KEY` as required.

## Workflow

1. Extract counterparty identity from the payment request.
   - Prefer `counterpartyAgentId`.
   - Support wallet fallback with `getWalletProfile(wallet)`.
2. Evaluate trust with Valiron.
   - Fast path: `checkAgent(agentId)`.
   - Full path: `getAgentProfile(agentId)` when you need reasons/signals, pricing, or audit details.
3. Apply deterministic decision policy from `references/decision-policy.md`.
4. Enforce spend controls from `references/spend-controls.md`.
5. If allowed, continue to payment initiation (x402 challenge creation or equivalent flow).
6. If blocked/restricted, return explicit denial/degrade reason.
7. Log outcome using `references/audit-events.md`.

## Decision model

Map route decisions to payment actions:

- `prod`: allow payment under normal limits.
- `prod_throttled`: allow with reduced caps/rate limits.
- `sandbox`: allow only test/sandbox payment rail (or deny prod transfer).
- `sandbox_only`: deny outgoing payment.

Never authorize payment using free-form model output alone.

## x402-specific sequencing

For x402-protected purchases or settlement-like flows:

1. Trust-check counterparty identity.
2. Evaluate route + spend policy.
3. If denied, abort before creating payment commitment.
4. If allowed, generate/send x402 payment payload.
5. Record authorization decision + amount + result.

## Outage and fallback

Use endpoint-class fallback from `references/fallback-modes.md`:

- High-risk payment actions: `fail-closed`.
- Low-risk/test actions: optional `fail-open-guarded` with strict caps.

Keep fallback mode explicit and versioned.

## Use bundled resources

- Runtime + credential checklist: `references/runtime-requirements.md`
- Decision matrix: `references/decision-policy.md`
- Spend/risk controls: `references/spend-controls.md`
- Fallback guidance: `references/fallback-modes.md`
- Audit schema: `references/audit-events.md`
- Error handling: `references/error-handling.md`
- Interceptor template: `assets/payment-interceptor.ts`
- Policy validator: `scripts/validate-payment-policy.mjs`
