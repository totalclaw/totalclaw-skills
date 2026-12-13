---
name: "aronchick-expanso-language-detect"
description: "Detect the language of text using AI"
description_zh: "使用 AI 检测文本语言"
description_ar: "اكتشاف لغة النص باستخدام الذكاء الاصطناعي"
description_ms: "Kesan bahasa teks menggunakan AI"
description_vi: "Phát hiện ngôn ngữ của văn bản bằng AI"
---

# language-detect

Detect the language of text using AI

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
expanso-cli job deploy https://skills.expanso.io/language-detect/pipeline-cli.yaml
```

## Files

| File | Purpose |
|------|---------|
| `skill.yaml` | Skill metadata (inputs, outputs, credentials) |
| `pipeline-cli.yaml` | Standalone CLI pipeline |
| `pipeline-mcp.yaml` | MCP server pipeline |
