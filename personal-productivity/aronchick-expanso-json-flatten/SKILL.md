---
name: "aronchick-expanso-json-flatten"
description: "Flatten nested JSON objects"
description_zh: "展平嵌套的JSON对象"
description_ar: "تسوية كائنات JSON المتداخلة"
description_ms: "Ratakan objek JSON bersarang"
description_vi: "Làm phẳng các đối tượng JSON lồng nhau"
---

# json-flatten

Flatten nested JSON objects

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
expanso-cli job deploy https://skills.expanso.io/json-flatten/pipeline-cli.yaml
```

## Files

| File | Purpose |
|------|---------|
| `skill.yaml` | Skill metadata (inputs, outputs, credentials) |
| `pipeline-cli.yaml` | Standalone CLI pipeline |
| `pipeline-mcp.yaml` | MCP server pipeline |
