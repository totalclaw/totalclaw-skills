---
name: "aronchick-expanso-csv-to-json"
description: "Convert CSV data to JSON array of objects"
description_zh: "将 CSV 数据转换为 JSON 对象数组"
description_ar: "تحويل بيانات CSV إلى مصفوفة JSON من الكائنات"
description_ms: "Tukar data CSV kepada tatasusunan objek JSON"
description_vi: "Chuyển đổi dữ liệu CSV thành mảng JSON các đối tượng"
---

# csv-to-json

"Convert CSV data to JSON array of objects"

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
expanso-cli job deploy https://skills.expanso.io/csv-to-json/pipeline-cli.yaml
```

## Files

| File | Purpose |
|------|---------|
| `skill.yaml` | Skill metadata (inputs, outputs, credentials) |
| `pipeline-cli.yaml` | Standalone CLI pipeline |
| `pipeline-mcp.yaml` | MCP server pipeline |

---

## 中文说明

# csv-to-json

"将 CSV 数据转换为 JSON 对象数组"

## 要求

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
expanso-cli job deploy https://skills.expanso.io/csv-to-json/pipeline-cli.yaml
```

## 文件

| 文件 | 用途 |
|------|---------|
| `skill.yaml` | Skill 元数据（输入、输出、凭证） |
| `pipeline-cli.yaml` | 独立的 CLI 流水线 |
| `pipeline-mcp.yaml` | MCP 服务器流水线 |
