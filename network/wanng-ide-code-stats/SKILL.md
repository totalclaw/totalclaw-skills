---
name: code-stats
description: 通过计算文件、代码行数和按扩展名分组来可视化存储库的复杂性。用于评估项目规模或增长。
description_en: "Visualize the complexity of your repository by counting files, lines of code, and grouping by extension. Used to evaluate project size or growth."
description_ar: "تصور مدى تعقيد مستودعك من خلال عد الملفات وأسطر التعليمات البرمجية والتجميع حسب الامتداد. يستخدم لتقييم حجم المشروع أو نموه."
description_ms: "Visualisasikan kerumitan repositori dengan mengira fail, baris kod dan mengelompokkan mengikut sambungan. Digunakan untuk menilai saiz atau pertumbuhan projek."
description_vi: "Trực quan hóa độ phức tạp của kho lưu trữ bằng cách đếm tệp, số dòng mã và nhóm theo phần mở rộng. Dùng để đánh giá quy mô hoặc tăng trưởng của dự án."

---

# Code Stats

Analyzes the current workspace to provide development metrics.

## Usage

```bash
node skills/code-stats/index.js [path]
```

Defaults to current working directory if path is omitted.

## Output

JSON object with:
- `files`: Total file count.
- `lines`: Total line count (approximate).
- `byExt`: Breakdown by file extension.
