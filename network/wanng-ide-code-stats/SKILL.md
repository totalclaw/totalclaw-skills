---
name: code-stats
description: 通过计算文件、代码行数和按扩展名分组来可视化存储库的复杂性。用于评估项目规模或增长。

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
