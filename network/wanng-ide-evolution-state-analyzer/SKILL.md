---
name: evolution-state-analyzer
description: 分析进化记忆图的停滞模式、反复出现的失败和成功停滞期。生成可操作的见解来指导未来的演化周期。
description_en: "Analyze evolutionary Memory diagrams for patterns of stagnation, recurring periods of failure and successful stagnation. Generate actionable insights to guide future evolution cycles."
description_ar: "قم بتحليل مخطط الذاكرة التطورية بحثًا عن أنماط الركود والإخفاقات المتكررة وفترات ركود النجاح. توليد رؤى قابلة للتنفيذ لتوجيه دورات التطور المستقبلية."
description_ms: "Analisis corak genangan, kegagalan berulang dan tempoh genangan kejayaan dalam graf evolusi Memori. Hasilkan pandangan boleh tindakan untuk membimbing kitaran evolusi masa hadapan."
description_vi: "Phân tích các mô hình trì trệ, thất bại lặp lại và giai đoạn trì trệ thành công trong biểu đồ tiến hóa Bộ nhớ. Tạo ra các hiểu biết có thể hành động để hướng dẫn các chu kỳ tiến hóa trong tương lai."

---

# Evolution State Analyzer

This skill provides meta-analysis of the evolution process itself by examining the `memory_graph.jsonl` file.

## Capabilities

- **Stagnation Detection**: Identifies repetitive cycles without improvement.
- **Gene Efficacy Analysis**: Tracks which genes yield the highest success rates.
- **Failure Cluster Analysis**: Groups failure reasons to pinpoint systemic issues.
- **Trend Reporting**: Visualizes evolution score trends over time.

## Usage

```javascript
const analyzer = require('./index');
const insights = await analyzer.analyzeState();
console.log(JSON.stringify(insights, null, 2));
```

## Example Output

```json
{
  "total_cycles": 120,
  "success_rate": 0.75,
  "stagnation_detected": true,
  "top_genes": [
    { "id": "gene_repair_v2", "success_rate": 0.95 },
    { "id": "gene_innovate_v1", "success_rate": 0.40 }
  ],
  "recommendations": [
    "Switch to INNOVATE intent (stagnation streak: 5)",
    "Deprecate gene_innovate_v1 (success rate < 0.5)"
  ]
}
```
