---
summary: "Ollama Model Tuner: Locally fine-tune prompts, LoRAs, and models with Ollama for custom tasks."
description: 使用本地数据集、评估指标和迭代调整来优化 Ollama 模型/提示。不需要云。
description_en: "Optimize Ollama models/hints using local datasets, evaluation metrics, and iterative tuning. No cloud required."
description_ar: "قم بتحسين نماذج/تلميحات Ollama باستخدام مجموعات البيانات المحلية ومقاييس التقييم والضبط التكراري. لا سحابة المطلوبة."
description_ms: "Optimumkan model/prompt Ollama menggunakan set data tempatan, metrik penilaian dan pelarasan berulang. Tidak perlu awan."
description_vi: "Tối ưu hóa mô hình/gợi ý Ollama bằng bộ dữ liệu cục bộ, chỉ số đánh giá và điều chỉnh lặp lại. Không cần đám mây."
triggers:
  - "tune ollama"
  - "optimize ollama model"
  - "fine-tune local LLM"
  - "ollama prompt engineer"
read_when:
  - "\"ollama tune\" in message"
  - "\"model fine-tune\" in message"
---

# Ollama Model Tuner v1.0.0

## 🎯 Purpose
- Prompt engineering & A/B testing
- Modelfile customization
- LoRA fine-tuning with local data
- Performance benchmarking

## 🚀 Quick Start
```
!ollama-model-tuner --model llama3 --dataset ./data.json --task classification
```

## Files
- `scripts/tune.py`: Python tuner with eval loop
- `prompts/system.md`: Base system prompts

## Supported
Ollama 0.3+, Python 3.10+, datasets in JSONL/CSV.
