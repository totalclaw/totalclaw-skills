---
name: solax-summary-fetch
description: |
  使用 npm 包 sola-cloud-api 从 Solax Cloud API 获取逆变器摘要数据。当用户提供（或已配置）Solax tokenId 和逆变器序列号 (sn) 并希望当前/摘要能源数据以 JSON（类型为 SolaxSummary）形式返回用于仪表板/自动化时使用。
description_en: "Use the npm package sola-cloud-api to fetch inverter summary data from Solax Cloud API. Use when users provide (or have configured) a Solax tokenId and inverter serial number (sn) and want current/summary energy data returned as JSON (type SolaxSummary) for dashboards/automation."
description_ar: "استخدم حزمة npm sola-cloud-api لجلب بيانات ملخص العاكس من Solax Cloud API. استخدمه عندما يوفر المستخدم (أو يكون قد كوّن) tokenId الخاص بـ Solax والرقم التسلسلي للعاكس (sn) ويريد بيانات الطاقة الحالية/الملخصة بصيغة JSON (من النوع SolaxSummary) للوحات المعلومات/الأتمتة."
description_ms: "Gunakan pakej npm sola-cloud-api untuk mendapatkan data ringkasan penyongsang daripada Solax Cloud API. Gunakan apabila pengguna memberikan (atau telah mengkonfigurasi) tokenId Solax dan nombor siri penyongsang (sn) dan mahukan data tenaga semasa/ringkasan dikembalikan dalam bentuk JSON (jenis SolaxSummary) untuk papan pemuka/automasi."
description_vi: "Sử dụng gói npm sola-cloud-api để lấy dữ liệu tóm tắt inverter từ Solax Cloud API. Dùng khi người dùng cung cấp (hoặc đã cấu hình) tokenId Solax và số sê-ri inverter (sn) và muốn dữ liệu năng lượng hiện tại/tóm tắt được trả về dưới dạng JSON (kiểu SolaxSummary) cho bảng điều khiển/tự động hóa."

---

# solax-summary-fetch

Fetch Solax inverter summary data as JSON.

## Setup (one-time)

This skill uses Node.js and the npm package `solax-cloud-api`.

Install dependencies inside the skill folder:

```bash
cd /home/openclaw/.openclaw/workspace/skills/solax-summary-fetch/scripts
npm install
```

(We use `npm install` instead of `npm ci` because this skill does not ship with a lockfile.)

## Inputs

You need:

- `tokenId` (Solax Cloud API token id)
- `sn` (inverter serial number)

### Recommended: environment variables

Set these in your runtime (preferred so you don’t leak secrets into shell history):

- `SOLAX_TOKENID`
- `SOLAX_SN`

**Do not** hardcode credentials into the skill files.

### Alternate: CLI arguments

Pass them explicitly as:

- `--tokenId <tokenId>`
- `--sn <serial>`

## Command

```bash
cd /home/openclaw/.openclaw/workspace/skills/solax-summary-fetch/scripts
node fetch_summary.mjs --tokenId "$SOLAX_TOKENID" --sn "$SOLAX_SN"
```

## Output

- Prints a single JSON object to stdout.
- The JSON conforms to the **SolaxSummary** interface exposed by `solax-cloud-api` (see `references/solax-summary.d.ts`).
- Under the hood (solax-cloud-api v0.2.0): fetches `getAPIData()` then converts via `SolaxCloudAPI.toSummary()`.

## Guardrails

- Never print or log the tokenId beyond confirming whether it is set (redact it).
- If the API call fails, return a structured error JSON with `ok:false` and a short `error` message.
