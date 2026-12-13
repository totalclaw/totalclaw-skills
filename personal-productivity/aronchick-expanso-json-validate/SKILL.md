---
name: "aronchick-expanso-json-validate"
description: "Validate JSON syntax and structure"
description_zh: "验证 JSON 语法和结构"
description_ar: "التحقق من صحة بنية JSON وصياغته"
description_ms: "Sahkan sintaks dan struktur JSON"
description_vi: "Xác thực cú pháp và cấu trúc JSON"
---

# json-validate

"Validate JSON syntax and structure"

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
expanso-cli job deploy https://skills.expanso.io/json-validate/pipeline-cli.yaml
```

## Files

| File | Purpose |
|------|---------|
| `skill.yaml` | Skill metadata (inputs, outputs, credentials) |
| `pipeline-cli.yaml` | Standalone CLI pipeline |
| `pipeline-mcp.yaml` | MCP server pipeline |

---

## 中文说明

# json-validate

"校验 JSON 语法和结构"

## 环境要求

- 已安装 Expanso Edge（PATH 中存在 `expanso-edge` 二进制文件）
- 通过以下命令安装：`clawhub install expanso-edge`

## 用法

### CLI 流水线
```bash
# Run standalone
echo '<input>' | expanso-edge run pipeline-cli.yaml
```

### MCP 流水线
```bash
# Start as MCP server
expanso-edge run pipeline-mcp.yaml
```

### 部署到 Expanso Cloud
```bash
expanso-cli job deploy https://skills.expanso.io/json-validate/pipeline-cli.yaml
```

## 文件

| 文件 | 用途 |
|------|---------|
| `skill.yaml` | 技能元数据（输入、输出、凭据） |
| `pipeline-cli.yaml` | 独立的 CLI 流水线 |
| `pipeline-mcp.yaml` | MCP 服务器流水线 |
