---
name: openrouter-analytics
description: 通过 API 查看 OpenRouter 使用情况、分析和故障排除数据。当用户请求支出/使用情况监控、活动趋势、每个密钥管理报告或对特定请求 ID 进行深入调查（延迟、提供商回退、完成原因、令牌/成本细分）时使用。
description_en: "View OpenRouter usage, analytics, and troubleshooting data via API. Used when a user requests spend/usage monitoring, activity trends, per-key management reports, or drill-down investigation on a specific request ID (latencies, provider fallbacks, completion reasons, token/cost breakdown)."
description_ar: "عرض استخدام OpenRouter والتحليلات وبيانات استكشاف الأخطاء وإصلاحها عبر API. يُستخدم عندما يطلب المستخدم مراقبة الإنفاق/الاستخدام، أو اتجاهات النشاط، أو تقارير الإدارة لكل مفتاح، أو التحقيق التفصيلي في معرف طلب محدد (زمن الاستجابة، أو إجراءات الموفر الاحتياطية، أو أسباب الاكتمال، أو توزيع الرمز المميز/التكلفة)."
description_ms: "Lihat penggunaan, analitik dan data penyelesaian masalah OpenRouter melalui API. Gunakan apabila pengguna meminta pemantauan perbelanjaan/penggunaan, trend aktiviti, laporan pengurusan setiap kunci atau siasatan mendalam untuk ID permintaan tertentu (latensi, sandaran penyedia, sebab selesai, pecahan token/kos)."
description_vi: "Xem dữ liệu sử dụng, phân tích và khắc phục sự cố của OpenRouter qua API. Dùng khi người dùng yêu cầu giám sát chi tiêu/sử dụng, xu hướng hoạt động, báo cáo quản lý theo từng khóa hoặc điều tra sâu một ID yêu cầu cụ thể (độ trễ, chuyển đổi nhà cung cấp, lý do hoàn thành, phân tích token/chi phí)."

---

# OpenRouter Analytics

Use this skill to pull **management-level usage data** and **request-level troubleshooting details** from OpenRouter.

## Quick Start

Run from this skill folder:

```bash
cd ~/clawd/skills/openrouter-analytics
```

Management key operations (set `OPENROUTER_MANAGEMENT_KEY`):

```bash
python3 scripts/openrouter_analytics.py activity --limit 20
python3 scripts/openrouter_analytics.py activity --date 2026-02-18
python3 scripts/openrouter_analytics.py activity --from 2026-02-01 --to 2026-02-18 --summary --csv /tmp/activity.csv
python3 scripts/openrouter_analytics.py credits
python3 scripts/openrouter_analytics.py keys --limit 50 --summary
python3 scripts/openrouter_analytics.py report --from 2026-02-01 --to 2026-02-18 --format markdown
```

Request-level troubleshooting (set `OPENROUTER_API_KEY`):

```bash
python3 scripts/openrouter_analytics.py generation --id <generation_id>
```

Use `--raw` on any command to print full JSON.

## Workflow

1. **Check macro activity**
   - Run `activity` for daily spend/traffic patterns.
2. **Check account-level usage**
   - Run `credits` to review consumed vs remaining credits.
3. **Find key-level consumers**
   - Run `keys` to identify which keys are driving usage.
4. **Investigate incidents**
   - Run `generation --id ...` for detailed logs on one request (latency, fallback providers, finish reason, token and cost details).

## Notes

- `activity`, `credits`, `keys`, and `report` require a **Management API key**.
- `generation` uses a standard **OpenRouter API key** and requires the request `id`.
- The script auto-loads `~/.openclaw/.env` and current-directory `.env` before execution.
- Use `--retries` and `--timeout` to tune robustness under transient API/network issues.
- Keep generation IDs in your application logs to support reliable post-incident analysis.

## Resources

- Endpoint reference and field guide: `references/endpoints.md`
- CLI helper script: `scripts/openrouter_analytics.py`
