---
name: "aronchick-expanso-pii-detect"
description: "Detect personally identifiable information (PII) in text"
description_zh: "检测文本中的个人身份信息（PII）"
description_ar: "كشف المعلومات الشخصية القابلة للتعريف (PII) في النص"
description_ms: "Kesan maklumat pengenalan peribadi (PII) dalam teks"
description_vi: "Phát hiện thông tin nhận dạng cá nhân (PII) trong văn bản"
---

# pii-detect

Detect personally identifiable information (PII) in text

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
expanso-cli job deploy https://skills.expanso.io/pii-detect/pipeline-cli.yaml
```

## Files

| File | Purpose |
|------|---------|
| `skill.yaml` | Skill metadata (inputs, outputs, credentials) |
| `pipeline-cli.yaml` | Standalone CLI pipeline |
| `pipeline-mcp.yaml` | MCP server pipeline |
