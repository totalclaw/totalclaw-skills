---
name: "aronchick-expanso-yaml-to-json"
description: "Convert YAML to JSON format"
description_zh: "将 YAML 转换为 JSON 格式"
description_ar: "تحويل YAML إلى صيغة JSON"
description_ms: "Tukar YAML kepada format JSON"
description_vi: "Chuyển YAML sang định dạng JSON"
---

# yaml-to-json

Convert YAML to JSON format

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
expanso-cli job deploy https://skills.expanso.io/yaml-to-json/pipeline-cli.yaml
```

## Files

| File | Purpose |
|------|---------|
| `skill.yaml` | Skill metadata (inputs, outputs, credentials) |
| `pipeline-cli.yaml` | Standalone CLI pipeline |
| `pipeline-mcp.yaml` | MCP server pipeline |
