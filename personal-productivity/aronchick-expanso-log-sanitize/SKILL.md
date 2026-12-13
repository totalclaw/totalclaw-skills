---
name: "aronchick-expanso-log-sanitize"
description: "Sanitize log entries by removing passwords, tokens, and sensitive patterns"
description_zh: "通过移除密码、令牌和敏感模式来清理日志条目"
description_ar: "تنقية مدخلات السجل بإزالة كلمات المرور والرموز والأنماط الحساسة"
description_ms: "Sanitasi entri log dengan membuang kata laluan, token dan corak sensitif"
description_vi: "Làm sạch các mục nhật ký bằng cách loại bỏ mật khẩu, token và các mẫu nhạy cảm"
---

# log-sanitize

"Sanitize log entries by removing passwords, tokens, and sensitive patterns"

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
expanso-cli job deploy https://skills.expanso.io/log-sanitize/pipeline-cli.yaml
```

## Files

| File | Purpose |
|------|---------|
| `skill.yaml` | Skill metadata (inputs, outputs, credentials) |
| `pipeline-cli.yaml` | Standalone CLI pipeline |
| `pipeline-mcp.yaml` | MCP server pipeline |
