---
name: "aronchick-expanso-json-pretty"
description: "Pretty print JSON with indentation"
description_zh: "以缩进格式美化打印 JSON"
description_ar: "تنسيق JSON بشكل جميل مع إزاحة"
description_ms: "Cetak JSON dengan inden yang kemas"
description_vi: "In đẹp JSON với thụt lề"
---

# json-pretty

"Pretty print JSON with indentation"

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
expanso-cli job deploy https://skills.expanso.io/json-pretty/pipeline-cli.yaml
```

## Files

| File | Purpose |
|------|---------|
| `skill.yaml` | Skill metadata (inputs, outputs, credentials) |
| `pipeline-cli.yaml` | Standalone CLI pipeline |
| `pipeline-mcp.yaml` | MCP server pipeline |
