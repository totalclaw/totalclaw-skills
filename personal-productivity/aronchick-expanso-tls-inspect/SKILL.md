---
name: "aronchick-expanso-tls-inspect"
description: "Inspect TLS certificate (expiry, SANs, chain, cipher)"
description_zh: "检查TLS证书（到期时间、SAN、证书链、加密套件）"
description_ar: "فحص شهادة TLS (الانتهاء، أسماء SAN، السلسلة، التشفير)"
description_ms: "Periksa sijil TLS (tamat tempoh, SAN, rantaian, sifer)"
description_vi: "Kiểm tra chứng chỉ TLS (hết hạn, SAN, chuỗi, mật mã)"
---

# tls-inspect

Inspect TLS certificate (expiry, SANs, chain, cipher)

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
expanso-cli job deploy https://skills.expanso.io/tls-inspect/pipeline-cli.yaml
```

## Files

| File | Purpose |
|------|---------|
| `skill.yaml` | Skill metadata (inputs, outputs, credentials) |
| `pipeline-cli.yaml` | Standalone CLI pipeline |
| `pipeline-mcp.yaml` | MCP server pipeline |
