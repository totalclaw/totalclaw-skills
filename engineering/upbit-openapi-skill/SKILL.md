---
name: upbit-openapi-skill
description: 通过 UXC 使用精心策划的 OpenAPI 模式、市场优先发现和明确的私人身份验证边界注释来操作 Upbit 公共交易市场 API。
description_en: "Operate the Upbit public exchange market API via UXC using curated OpenAPI schema, market-first discovery, and clear private authentication boundary annotations."
description_ar: "قم بتشغيل سوق التبادل العام Upbit API عبر UXC باستخدام مخطط OpenAPI المنسق، والاكتشاف الأول للسوق، والتعليقات التوضيحية الواضحة لحدود المصادقة الخاصة."
description_ms: "Kendalikan pasaran dagangan awam Upbit API melalui UXC menggunakan corak OpenAPI terpilih, penemuan berorientasikan pasaran dan anotasi sempadan pengesahan peribadi yang jelas."
description_vi: "Vận hành thị trường giao dịch công khai Upbit API qua UXC với mô hình OpenAPI được tuyển chọn, khám phá ưu tiên thị trường và chú thích ranh giới xác thực riêng tư rõ ràng."

---

# Upbit Open API Skill

Use this skill to run Upbit public market-data operations through `uxc` + OpenAPI.

Reuse the `uxc` skill for shared execution, auth, and error-handling guidance.

## Prerequisites

- `uxc` is installed and available in `PATH`.
- Network access to the chosen Upbit regional API host.
- Access to the curated OpenAPI schema URL:
  - `https://raw.githubusercontent.com/holon-run/uxc/main/skills/upbit-openapi-skill/references/upbit-public.openapi.json`

## Scope

This skill covers a curated Upbit public surface for:

- market discovery
- ticker reads
- minute candles
- order book snapshots

This skill does **not** cover:

- private account or order endpoints in v1
- region-specific account/trade auth flows

## Endpoint

Upbit uses regional hosts. Pick the right one for the market you need before linking.

Examples:

- `https://sg-api.upbit.com`
- `https://id-api.upbit.com`
- `https://th-api.upbit.com`

## Authentication

Public market endpoints in this skill do not require credentials.

Upbit private APIs use provider-specific bearer JWT generation with request-specific claims. Keep this v1 skill public-data-only until a reusable Upbit signer flow exists in `uxc`.

## Core Workflow

1. Choose the correct regional host for the market you need.
2. Use a fixed link command by default:
   - `command -v upbit-openapi-cli`
   - If missing, create it:
     `uxc link upbit-openapi-cli https://sg-api.upbit.com --schema-url https://raw.githubusercontent.com/holon-run/uxc/main/skills/upbit-openapi-skill/references/upbit-public.openapi.json`
   - `upbit-openapi-cli -h`

3. Inspect operation help before execution:
   - `upbit-openapi-cli get:/v1/market/all -h`
   - `upbit-openapi-cli get:/v1/ticker -h`

4. Prefer narrow market reads first:
   - `upbit-openapi-cli get:/v1/ticker markets=SGD-BTC`
   - `upbit-openapi-cli get:/v1/orderbook markets=SGD-BTC`

## Operations

- `get:/v1/market/all`
- `get:/v1/ticker`
- `get:/v1/candles/minutes/{unit}`
- `get:/v1/orderbook`

## Guardrails

- Keep automation on the JSON output envelope; do not use `--text`.
- Parse stable fields first: `ok`, `kind`, `protocol`, `data`, `error`.
- Treat this v1 skill as read-only.
- Confirm the correct regional host and quote market before execution.
- On regional Upbit hosts, live market codes are quote-first, for example `SGD-BTC` and `USDT-BTC`.
- `upbit-openapi-cli <operation> ...` is equivalent to `uxc <upbit_region_host> --schema-url <upbit_public_openapi_schema> <operation> ...`.

## References

- Usage patterns: `references/usage-patterns.md`
- Curated OpenAPI schema: `references/upbit-public.openapi.json`
- Official Upbit Open API overview: https://global-docs.upbit.com/reference/api-overview
