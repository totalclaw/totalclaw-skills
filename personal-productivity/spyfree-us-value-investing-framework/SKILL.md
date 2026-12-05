---
name: us-value-investing-framework
description: |
  基于财报数据的美股估值模型技巧（英文优先+中文）。当您需要应用明确规则时使用：ROE > 15%，持续 3 年以上，负债率 < 50%，自由现金流 > 净利润的 80%，护城河评估（品牌/网络效应/成本优势），然后输出投资评级（A/B/C/D）并附上理由。
description_en: "US stock valuation model techniques based on financial statement data (English-first + Chinese). Use when you need to apply explicit rules: ROE > 15% sustained for 3+ years, debt ratio < 50%, free cash flow > 80% of net income, moat assessment (brand/network effects/cost advantage), then output an investment rating (A/B/C/D) with rationale."
description_ar: "مهارة نماذج تقييم الأسهم الأمريكية بناءً على بيانات الأرباح (الإنجليزية أولًا + الصينية). استخدمها عندما تحتاج إلى تطبيق قواعد واضحة: ROE > 15% لمدة تزيد عن 3 سنوات، ونسبة المديونية < 50%، والتدفق النقدي الحر > 80% من صافي الربح، وتقييم الخندق التنافسي (العلامة التجارية/تأثير الشبكة/ميزة التكلفة)، ثم أخرج تصنيف الاستثمار (A/B/C/D) مع التبرير."
description_ms: "Teknik model penilaian saham AS berdasarkan data laporan kewangan (Inggeris diutamakan + Cina). Gunakan apabila anda perlu menggunakan peraturan jelas: ROE > 15%, berterusan lebih 3 tahun, nisbah hutang < 50%, aliran tunai bebas > 80% untung bersih, penilaian parit (jenama/kesan rangkaian/kelebihan kos), kemudian output penarafan pelaburan (A/B/C/D) berserta alasan."
description_vi: "Kỹ thuật mô hình định giá cổ phiếu Mỹ dựa trên dữ liệu báo cáo tài chính (ưu tiên tiếng Anh + tiếng Trung). Dùng khi bạn cần áp dụng quy tắc rõ ràng: ROE > 15%, duy trì trên 3 năm, tỷ lệ nợ < 50%, dòng tiền tự do > 80% lợi nhuận ròng, đánh giá lợi thế cạnh tranh (thương hiệu/hiệu ứng mạng/lợi thế chi phí), sau đó xuất xếp hạng đầu tư (A/B/C/D) kèm lý do."

---

# US Stock Valuation Model - Value Investing Framework (EN + 中文)

This skill is an explicit rule-based value model focused on US stocks.

## Input

Company financial report data (structured JSON), including:
- 3+ years of ROE
- Debt ratio
- Free cash flow and net income
- Moat assessment: brand / network effect / cost advantage

Use the bundled template: `references/input-template.json`.

## Decision Rules (strict)

1. **ROE rule**: ROE > 15% for at least 3 consecutive years
2. **Leverage rule**: Debt ratio < 50%
3. **Cash conversion rule**: Free cash flow > 80% of net income
4. **Moat rule**: evaluate brand/network effect/cost advantage

## Output

- Investment rating: **A / B / C / D**
- Reasons (pass/fail explanation per rule)
- Bilingual summary (EN main + 中文摘要)

## Run

```bash
python3 scripts/evaluate_company.py \
  --input references/input-template.json \
  --out .state/eval.json \
  --markdown .state/eval.md
```

## Rating policy

- **A**: all 4 rules pass
- **B**: 3 rules pass
- **C**: 2 rules pass
- **D**: 0-1 rule pass

## Resources

- `scripts/evaluate_company.py`: deterministic evaluator
- `references/input-template.json`: input schema example
