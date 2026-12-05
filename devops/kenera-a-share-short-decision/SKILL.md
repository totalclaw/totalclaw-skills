---
name: A股短线交易决策 A-Share Short-Term Decision
slug: a-share-short-decision
description: A股1-5日短线交易决策技巧。当您需要中国 A 股动量交易的真实数据市场情绪、板块轮动、强势个股扫描、资金流向确认、基于日期的短期信号评分、预测记录和次日市场比较时使用。
description_en: "A-share 1-5 day short-term trading decision-making skills. Use when you need real data for China A-share momentum trading on market sentiment, sector rotation, strong stock scans, money flow confirmation, date-based short-term signal scoring, forecast history and next-day market comparisons."
description_ar: "أ-مشاركة مهارات اتخاذ القرار التجاري على المدى القصير لمدة 1-5 أيام. استخدمها عندما تحتاج إلى بيانات حقيقية لتداول زخم أسهم الصين من الفئة A بناءً على معنويات السوق، وتناوب القطاع، وعمليات المسح القوية للأسهم، وتأكيد تدفق الأموال، وتسجيل الإشارات قصيرة المدى بناءً على التاريخ، وتاريخ التوقعات، ومقارنات السوق في اليوم التالي."
description_ms: "Teknik keputusan dagangan jangka pendek A-share 1-5 hari. Gunakan apabila anda memerlukan sentimen pasaran data sebenar dagangan momentum A-share China, pusingan sektor, imbasan saham kukuh, pengesahan aliran dana, penilaian isyarat jangka pendek berdasarkan tarikh, rekod ramalan dan perbandingan pasaran hari berikutnya."
description_vi: "Kỹ năng ra quyết định giao dịch ngắn hạn 1-5 ngày cổ phiếu A. Dùng khi bạn cần dữ liệu thực về tâm lý thị trường giao dịch động lượng cổ phiếu A Trung Quốc, luân chuyển ngành, quét cổ phiếu mạnh, xác nhận dòng tiền, chấm điểm tín hiệu ngắn hạn theo ngày, ghi nhận dự đoán và so sánh thị trường ngày hôm sau."

---

# A-Share Short-Term Decision Skill

Implement in sequence:

1. Run `short_term_signal_engine(analysis_date)` for target date.
2. If needed, persist prediction with `run_prediction_for_date(analysis_date)`.
3. Compare prediction vs actual market with `compare_prediction_with_market(prediction_date, actual_date)`.
4. Output report with `generate_daily_report(analysis_date)`.

## Tool Contracts

### `short_term_signal_engine(analysis_date=None)`

- `analysis_date`: `YYYY-MM-DD` or `YYYYMMDD`
- Returns weighted short-term score and recommendation status.
- Always returns friendly `no_recommendation_message` when no tradable candidate exists.

### `run_prediction_for_date(analysis_date)`

- Runs signal engine for the specified date.
- Appends decision snapshot into `data/decision_log.jsonl`.

### `compare_prediction_with_market(prediction_date, actual_date=None)`

- Loads prediction from log (or auto-generates if missing).
- Compares predicted candidates against real market closes on `actual_date`.
- Returns per-stock return and summary statistics.

## No-Recommendation Behavior

Required behavior:
- Never return empty output.
- If `candidates` is empty or signal is `NO_TRADE`, explicitly say: `当前暂无可执行短线买入标的`.
- Include reason and next action.

## Runtime

```bash
python3 main.py short_term_signal_engine --date 2026-02-12
python3 main.py run_prediction_for_date --date 2026-02-12
python3 main.py compare_prediction_with_market --prediction-date 2026-02-12 --actual-date 2026-02-13
python3 main.py generate_daily_report --date 2026-02-12
```

## Subskills Workflow

For recurring optimize-then-recommend flow, run:

```bash
python3 subskills/config-optimization/optimize_from_aggressive.py --analysis-period "2026-02-01 to 2026-02-12"
python3 subskills/daily-recommendation/generate_daily_recommendation.py --date 2026-02-14
```

All generated artifacts are stored under `data/`.
