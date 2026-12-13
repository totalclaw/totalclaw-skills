---
name: "aronchick-expanso-sentiment-score"
description: "Score text sentiment from -1 (negative) to +1 (positive)"
description_zh: "对文本情感进行评分，范围从 -1（负面）到 +1（正面）"
description_ar: "تقييم مشاعر النص من -1 (سلبي) إلى +1 (إيجابي)"
description_ms: "Nilai sentimen teks daripada -1 (negatif) hingga +1 (positif)"
description_vi: "Chấm điểm cảm xúc văn bản từ -1 (tiêu cực) đến +1 (tích cực)"
---

# sentiment-score

"Score text sentiment from -1 (negative) to +1 (positive)"

## Requirements

- Expanso Edge installed (`expanso-edge` binary in PATH)
- Install via: `clawhub install expanso-edge`

## Usage

### CLI Pipeline
```bash
# Run standalone
echo '<input>' | expanso-edge run pipeline-cli.yaml
```

### MCP Pipeline
```bash
# Start as MCP server
expanso-edge run pipeline-mcp.yaml
```

### Deploy to Expanso Cloud
```bash
expanso-cli job deploy https://skills.expanso.io/sentiment-score/pipeline-cli.yaml
```

## Files

| File | Purpose |
|------|---------|
| `skill.yaml` | Skill metadata (inputs, outputs, credentials) |
| `pipeline-cli.yaml` | Standalone CLI pipeline |
| `pipeline-mcp.yaml` | MCP server pipeline |
