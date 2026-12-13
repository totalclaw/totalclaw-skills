---
name: "aronchick-expanso-json-to-csv"
description: "Convert JSON array of objects to CSV format"
description_zh: "将 JSON 对象数组转换为 CSV 格式"
description_ar: "تحويل مصفوفة JSON من الكائنات إلى صيغة CSV"
description_ms: "Tukar tatasusunan objek JSON kepada format CSV"
description_vi: "Chuyển đổi mảng JSON các đối tượng sang định dạng CSV"
---

# json-to-csv

"Convert JSON array of objects to CSV format"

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
expanso-cli job deploy https://skills.expanso.io/json-to-csv/pipeline-cli.yaml
```

## Files

| File | Purpose |
|------|---------|
| `skill.yaml` | Skill metadata (inputs, outputs, credentials) |
| `pipeline-cli.yaml` | Standalone CLI pipeline |
| `pipeline-mcp.yaml` | MCP server pipeline |
