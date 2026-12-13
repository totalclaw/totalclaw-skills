---
name: "aronchick-expanso-email-triage"
description: "AI-powered email triage with calendar sync and response drafting"
description_zh: "AI驱动的邮件分类，支持日历同步和回复起草"
description_ar: "فرز بريد إلكتروني مدعوم بالذكاء الاصطناعي مع مزامنة التقويم وصياغة الردود"
description_ms: "Triage e-mel berkuasa AI dengan penyegerakan kalendar dan penggubalan balasan"
description_vi: "Phân loại email bằng AI với đồng bộ lịch và soạn thảo phản hồi"
---

# email-triage

AI-powered email triage with calendar sync and response drafting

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
expanso-cli job deploy https://skills.expanso.io/email-triage/pipeline-cli.yaml
```

## Files

| File | Purpose |
|------|---------|
| `skill.yaml` | Skill metadata (inputs, outputs, credentials) |
| `pipeline-cli.yaml` | Standalone CLI pipeline |
| `pipeline-mcp.yaml` | MCP server pipeline |

---

## 中文说明

# email-triage

由 AI 驱动的邮件分类处理，支持日历同步与回复草拟

## 要求

- 已安装 Expanso Edge（`expanso-edge` 二进制文件位于 PATH 中）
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
expanso-cli job deploy https://skills.expanso.io/email-triage/pipeline-cli.yaml
```

## 文件

| 文件 | 用途 |
|------|---------|
| `skill.yaml` | 技能元数据（输入、输出、凭据） |
| `pipeline-cli.yaml` | 独立的 CLI 流水线 |
| `pipeline-mcp.yaml` | MCP 服务器流水线 |
