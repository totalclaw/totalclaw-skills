---
name: openrouter-usage
description: 获取实时 OpenRouter 使用总量和每个模型的历史支出。当用户询问使用情况、支出、成本细分或 OpenRouter 统计信息时使用。不适用于系统健康状况或非 LLM 指标。
description_en: "Get real-time OpenRouter usage totals and historical spend for each model. Used when the user asks for usage, spend, cost breakdown, or OpenRouter statistics. Does not apply to system health or non-LLM metrics."
description_ar: "احصل على إجمالي استخدام OpenRouter في الوقت الفعلي والإنفاق التاريخي لكل نموذج. يُستخدم عندما يطلب المستخدم معلومات عن الاستخدام أو الإنفاق أو تفاصيل التكلفة أو إحصائيات OpenRouter. لا ينطبق على مقاييس صحة النظام أو غير LLM."
description_ms: "Dapatkan jumlah penggunaan OpenRouter masa nyata dan perbelanjaan sejarah setiap model. Gunakan apabila pengguna bertanya tentang penggunaan, perbelanjaan, pecahan kos atau statistik OpenRouter. Tidak sesuai untuk kesihatan sistem atau metrik bukan LLM."
description_vi: "Lấy tổng mức sử dụng OpenRouter theo thời gian thực và chi tiêu lịch sử của từng mô hình. Dùng khi người dùng hỏi về mức sử dụng, chi tiêu, phân tích chi phí hoặc thống kê OpenRouter. Không áp dụng cho tình trạng hệ thống hoặc chỉ số không phải LLM."
license: Apache-2.0
compatibility: Requires internet access. Primary path uses python3. Optional fallback uses curl (+ jq if available).
required-env-vars:
  - OPENROUTER_API_KEY
optional-env-vars:
  - OPENROUTER_MGMT_KEY
primary-credential: OPENROUTER_API_KEY
credential-description: OpenRouter API key
metadata:
  author: Arkology Studio
  version: "1.1"
allowed-tools: Bash(python3:*) Bash(curl:*) Bash(jq:*) Read
---

# OpenRouter Usage Monitor

## What this skill does
Retrieves OpenRouter usage and cost data via:
- **Live totals (Today / Week / Month)** from `/auth/key`
- **Historical per-model breakdown** from `/activity` (completed UTC days only)

---
## How to run (recommended)
Set environment variables (recommended) or create a `credentials.env` file:

```bash
export OPENROUTER_API_KEY=your_key_here
export OPENROUTER_MGMT_KEY=your_mgmt_key_here  # optional, enables model breakdown
```

Then execute: `python3 scripts/stats.py`

Alternatively, create `credentials.env` in the skill directory:
```
OPENROUTER_API_KEY=your_key_here
OPENROUTER_MGMT_KEY=your_mgmt_key_here
```

---
## Fallback method (no Python)
If Python is unavailable, query endpoints directly:

**Live totals**
curl -sS -H "Authorization: Bearer $OPENROUTER_API_KEY"
https://openrouter.ai/api/v1/auth/key

**Per-model activity (7d)**
curl -sS -H "Authorization: Bearer $OPENROUTER_MGMT_KEY"
https://openrouter.ai/api/v1/activity
---
## Configuration
**Required:**
- `OPENROUTER_API_KEY` - Required for real-time usage totals and balance

**Optional:**
- `OPENROUTER_MGMT_KEY` - Enables per-model spend breakdown from activity endpoint

Credentials can be provided via:
1. Environment variables (recommended for security)
2. `credentials.env` file in skill directory (fallback)

---
## Output format
💰 OpenRouter Usage
Today: $X.XX* | Week: $X.XX | Month: $X.XX
Balance: $X.XX / $X.XX

Recent Models (7d):
• model-name: $X.XX (N)
...
`*` indicates live totals that may not yet appear in model breakdowns.
---

## Edge cases
- `/activity` only returns completed UTC days.
- Today’s spend may appear in totals but not per-model data until next UTC rollover.
- Invalid keys → 401/403.
- Rate limiting → 429.
- Network failures should be retried or surfaced.