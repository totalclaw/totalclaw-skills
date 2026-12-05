---
name: hle-benchmark-evolver
description: 为能力发展者运行面向 HLE 的基准奖励摄取和课程生成。当用户要求优化 Humanity 的期末考试分数、获取问题级基准测试结果、优先考虑简单优先队列或请求立即基准测试进度结果时使用。
description_en: "Runs benchmark reward ingestion and course generation for HLE for competency developers. Used when users ask to optimize Humanity's final exam scores, obtain question-level benchmark results, prioritize simple priority queues, or request immediate benchmark progress results."
description_ar: "تشغيل استيعاب المكافآت المعيارية وإنشاء الدورات التدريبية لـ HLE لمطوري الكفاءات. يتم استخدامه عندما يطلب المستخدمون تحسين درجات الاختبار النهائي لـ Humanity، أو الحصول على نتائج قياس الأداء على مستوى الأسئلة، أو تحديد أولويات قوائم الانتظار البسيطة ذات الأولوية، أو طلب نتائج تقدم قياس الأداء بشكل فوري."
description_ms: "Jalankan pengambilan ganjaran penanda aras dan penjanaan kursus berorientasikan HLE untuk pembangun keupayaan. Gunakan apabila pengguna meminta untuk mengoptimumkan skor peperiksaan akhir Humanity, mendapatkan keputusan penanda aras peringkat soalan, mengutamakan baris gilir mudah dahulu atau meminta keputusan kemajuan penanda aras segera."
description_vi: "Chạy tiếp nhận phần thưởng chuẩn và tạo khóa học hướng tới HLE cho người phát triển năng lực. Dùng khi người dùng yêu cầu tối ưu điểm thi cuối kỳ của Humanity, lấy kết quả chuẩn ở cấp độ câu hỏi, ưu tiên hàng đợi đơn giản trước hoặc yêu cầu kết quả tiến độ chuẩn ngay lập tức."
tags: [benchmark, hle, evolution, reward, curriculum]
---

# HLE Benchmark Evolver

This skill operationalizes HLE score-driven evolution for OpenClaw.

## When to Use

- User asks to improve HLE score (for example target >= 60%).
- User provides question-level benchmark output and wants it converted to reward.
- User wants easy-first curriculum queue and next-focus questions.
- User asks for an immediate benchmark result snapshot.

## Inputs

- Benchmark report JSON path (`--report=/abs/path/report.json`)
- Optional benchmark id (`cais/hle` default)

## Workflow

1. Validate the report JSON exists and is parseable.
2. Ingest report into `capability-evolver` benchmark reward state.
3. Generate curriculum signals:
   - `benchmark_*`
   - `curriculum_stage:*`
   - `focus_subject:*`
   - `focus_modality:*`
   - `question_focus:*`
4. Return a compact result summary for this run.

## Run

```bash
node skills/hle-benchmark-evolver/run_result.js --report=/absolute/path/hle_report.json
```

Full automatic loop (starts evolution cycle):

```bash
node skills/hle-benchmark-evolver/run_pipeline.js --report=/absolute/path/hle_report.json --cycles=1
```

If your evaluator can be called from shell, let pipeline generate the report each cycle:

```bash
node skills/hle-benchmark-evolver/run_pipeline.js \
  --report=/absolute/path/hle_report.json \
  --eval_cmd="python /path/to/eval_hle.py --out {{report}}" \
  --cycles=3 --interval_ms=2000
```

If no `--report` is provided, it defaults to:

`skills/capability-evolver/assets/gep/hle_report.template.json`

## Output Contract

Always print JSON with these fields:

- `benchmark_id`
- `run_id`
- `accuracy`
- `reward`
- `trend`
- `curriculum_stage`
- `queue_size`
- `focus_subjects`
- `focus_modalities`
- `next_questions`

## Notes

- This skill handles reward/curriculum ingestion. It does not directly solve HLE questions.
- `run_pipeline.js` links ingestion, evolve, and solidify into one executable loop.
