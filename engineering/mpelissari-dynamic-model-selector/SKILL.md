---
name: dynamic-model-selector
description: 根据 GitHub Copilot 中的复杂性、成本和可用性，动态选择最适合任务的 AI 模型。在选择免费/付费模型时，或者当您需要基于查询分析的自动模型路由时使用。
description_en: "Dynamically select the best AI model for the task based on complexity, cost, and availability in GitHub Copilot. Use when selecting free/paid models, or when you need automatic model routing based on query analysis."
description_ar: "حدد أفضل نموذج للذكاء الاصطناعي للمهمة ديناميكيًا بناءً على التعقيد والتكلفة والتوفر في GitHub Copilot. يُستخدم عند تحديد النماذج المجانية/المدفوعة، أو عندما تحتاج إلى التوجيه التلقائي للنموذج بناءً على تحليل الاستعلام."
description_ms: "Pilih secara dinamik model AI yang paling sesuai untuk tugas berdasarkan kerumitan, kos dan ketersediaan dalam GitHub Copilot. Gunakan semasa memilih model percuma/berbayar, atau apabila anda memerlukan penghalaan model automatik berdasarkan analisis pertanyaan."
description_vi: "Tự động chọn mô hình AI phù hợp nhất cho tác vụ dựa trên độ phức tạp, chi phí và khả dụng trong GitHub Copilot. Sử dụng khi chọn mô hình miễn phí/trả phí hoặc khi bạn cần định tuyến mô hình tự động dựa trên phân tích truy vấn."

---

# Dynamic Model Selector

## Overview

This skill analyzes user queries to recommend the optimal AI model from available GitHub Copilot options, balancing performance, cost, and task requirements.

## How to Use

1. Provide the user query or task description.
2. Run the classification script to analyze complexity.
3. Choose the suggested model or adjust based on preferences.

## Classification Criteria

- **Simple tasks** (short responses, basic chat): Use faster, free models like grok-code-fast-1.
- **Complex reasoning** (analysis, multi-step): Use advanced models like gpt-4o or claude-3.5-sonnet.
- **Code generation**: Prefer code-optimized models.
- **Cost sensitivity**: Favor free models when possible.

## Example Usage

For a query like "Explain quantum computing": Classify as medium complexity -> Recommend gpt-4o.

For "Write a Python function to sort a list": Classify as code task -> Recommend grok-code-fast-1.

## Resources

### scripts/
- `classify_task.py`: Analyzes the query and outputs model recommendation.

### references/
- `models.md`: Detailed list of available models, pros/cons, costs.