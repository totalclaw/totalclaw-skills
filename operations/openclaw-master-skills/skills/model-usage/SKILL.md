---
name: model-usage
description: Use CodexBar CLI local cost usage to summarize per-model usage for Codex or Claude, including the current (most recent) model or a full model breakdown. Trigger when asked for model-level usage/cost data from codexbar, or when you need a scriptable per-model summary from codexbar cost JSON.
description_zh: "使用 CodexBar CLI 本地成本用量来汇总 Codex 或 Claude 的各模型用量，包括当前（最新）模型或完整的模型明细。当被要求从 codexbar 获取模型级用量/成本数据，或需要从 codexbar 成本 JSON 生成可脚本化的各模型汇总时触发。"
description_ar: "استخدم استخدام التكلفة المحلي في CodexBar CLI لتلخيص استخدام كل نموذج في Codex أو Claude، بما في ذلك النموذج الحالي (الأحدث) أو تفصيل كامل للنماذج. يُفعَّل عند طلب بيانات الاستخدام/التكلفة على مستوى النموذج من codexbar، أو عند الحاجة إلى ملخص قابل للبرمجة لكل نموذج من JSON تكلفة codexbar."
description_ms: "Gunakan penggunaan kos tempatan CodexBar CLI untuk merumuskan penggunaan setiap model bagi Codex atau Claude, termasuk model semasa (terkini) atau pecahan model penuh. Picu apabila diminta untuk data penggunaan/kos peringkat model daripada codexbar, atau apabila anda memerlukan ringkasan setiap model yang boleh diskrip daripada JSON kos codexbar."
description_vi: "Sử dụng mức sử dụng chi phí cục bộ của CodexBar CLI để tóm tắt mức sử dụng theo từng mô hình cho Codex hoặc Claude, bao gồm mô hình hiện tại (gần nhất) hoặc phân tích đầy đủ các mô hình. Kích hoạt khi được yêu cầu dữ liệu mức sử dụng/chi phí theo cấp mô hình từ codexbar, hoặc khi bạn cần bản tóm tắt theo từng mô hình có thể lập trình từ JSON chi phí của codexbar."
metadata: {"clawdbot":{"emoji":"📊","os":["darwin"],"requires":{"bins":["codexbar"]},"install":[{"id":"brew-cask","kind":"brew","cask":"steipete/tap/codexbar","bins":["codexbar"],"label":"Install CodexBar (brew cask)"}]}}
---

# Model usage

## Overview
Get per-model usage cost from CodexBar's local cost logs. Supports "current model" (most recent daily entry) or "all models" summaries for Codex or Claude.

TODO: add Linux CLI support guidance once CodexBar CLI install path is documented for Linux.

## Quick start
1) Fetch cost JSON via CodexBar CLI or pass a JSON file.
2) Use the bundled script to summarize by model.

```bash
python {baseDir}/scripts/model_usage.py --provider codex --mode current
python {baseDir}/scripts/model_usage.py --provider codex --mode all
python {baseDir}/scripts/model_usage.py --provider claude --mode all --format json --pretty
```

## Current model logic
- Uses the most recent daily row with `modelBreakdowns`.
- Picks the model with the highest cost in that row.
- Falls back to the last entry in `modelsUsed` when breakdowns are missing.
- Override with `--model <name>` when you need a specific model.

## Inputs
- Default: runs `codexbar cost --format json --provider <codex|claude>`.
- File or stdin:

```bash
codexbar cost --provider codex --format json > /tmp/cost.json
python {baseDir}/scripts/model_usage.py --input /tmp/cost.json --mode all
cat /tmp/cost.json | python {baseDir}/scripts/model_usage.py --input - --mode current
```

## Output
- Text (default) or JSON (`--format json --pretty`).
- Values are cost-only per model; tokens are not split by model in CodexBar output.

## References
- Read `references/codexbar-cli.md` for CLI flags and cost JSON fields.
