---
name: "aronchick-expanso-text-summarize"
description: "Summarize text into 3-5 bullet points using AI"
description_zh: "使用AI将文本总结为3-5个要点"
description_ar: "تلخيص النص في 3-5 نقاط باستخدام الذكاء الاصطناعي"
description_ms: "Ringkaskan teks kepada 3-5 titik menggunakan AI"
description_vi: "Tóm tắt văn bản thành 3-5 gạch đầu dòng bằng AI"
---

# text-summarize

Summarize text into 3-5 bullet points using AI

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
expanso-cli job deploy https://skills.expanso.io/text-summarize/pipeline-cli.yaml
```

## Files

| File | Purpose |
|------|---------|
| `skill.yaml` | Skill metadata (inputs, outputs, credentials) |
| `pipeline-cli.yaml` | Standalone CLI pipeline |
| `pipeline-mcp.yaml` | MCP server pipeline |

---

## 中文说明

# text-summarize

使用 AI 将文本概括为 3-5 个要点

## 要求

- 已安装 Expanso Edge（PATH 中存在 `expanso-edge` 二进制文件）
- 通过以下方式安装：`clawhub install expanso-edge`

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
expanso-cli job deploy https://skills.expanso.io/text-summarize/pipeline-cli.yaml
```

## 文件

| 文件 | 用途 |
|------|------|
| `skill.yaml` | 技能元数据（输入、输出、凭据） |
| `pipeline-cli.yaml` | 独立 CLI 流水线 |
| `pipeline-mcp.yaml` | MCP 服务器流水线 |
