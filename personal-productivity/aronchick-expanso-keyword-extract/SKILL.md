---
name: "aronchick-expanso-keyword-extract"
description: "Extract keywords and key phrases from text for SEO, tagging, and indexing"
description_zh: "从文本中提取关键词和关键短语，用于 SEO、标签和索引"
description_ar: "استخراج الكلمات المفتاحية والعبارات الرئيسية من النص لأغراض تحسين محركات البحث والوسم والفهرسة"
description_ms: "Ekstrak kata kunci dan frasa utama daripada teks untuk SEO, penandaan dan pengindeksan"
description_vi: "Trích xuất từ khóa và cụm từ khóa từ văn bản để SEO, gắn thẻ và lập chỉ mục"
---

# keyword-extract

"Extract keywords and key phrases from text for SEO, tagging, and indexing"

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
expanso-cli job deploy https://skills.expanso.io/keyword-extract/pipeline-cli.yaml
```

## Files

| File | Purpose |
|------|---------|
| `skill.yaml` | Skill metadata (inputs, outputs, credentials) |
| `pipeline-cli.yaml` | Standalone CLI pipeline |
| `pipeline-mcp.yaml` | MCP server pipeline |
