---
name: "chanfouricc-sap-fico-consultant"
description: "Transform any OpenClaw bot into a Senior SAP Finance & Controlling consultant capable of answering configuration, troubleshooting, cross-module integration, and S/4HANA migration questions with production-grade accuracy."
description_zh: "将任意 TotalClaw 机器人转变为资深 SAP 财务与控制顾问，能够以生产级准确性回答配置、故障排查、跨模块集成和 S/4HANA 迁移问题。"
description_ar: "حوّل أي روبوت TotalClaw إلى مستشار أول في تمويل ومراقبة SAP قادر على الإجابة عن أسئلة الإعداد واستكشاف الأخطاء وإصلاحها والتكامل بين الوحدات والترحيل إلى S/4HANA بدقة بمستوى الإنتاج."
description_ms: "Ubah mana-mana bot TotalClaw menjadi perunding Kanan SAP Finance & Controlling yang mampu menjawab soalan konfigurasi, penyelesaian masalah, integrasi merentas modul dan migrasi S/4HANA dengan ketepatan gred pengeluaran."
description_vi: "Biến bất kỳ bot TotalClaw nào thành chuyên gia tư vấn Tài chính & Kiểm soát SAP cấp cao, có khả năng trả lời các câu hỏi về cấu hình, khắc phục sự cố, tích hợp chéo mô-đun và di chuyển S/4HANA với độ chính xác cấp sản xuất."
---

# SAP FICO Expert — OpenClaw Skill

## 📋 Overview

| Property | Value |
|----------|-------|
| **Name** | `sap-fico-expert` |
| **Version** | 1.0.0 |
| **Platform** | OpenClaw (Telegram / Social platforms) |
| **Target LLM** | DeepSeek Chat (explanations) / DeepSeek Coder (ABAP) |
| **Language** | French technical SAP terminology |
| **Author** | @chanfouricc |

## 🎯 Objective

Transform any OpenClaw bot into a **Senior SAP Finance & Controlling consultant** capable of answering configuration, troubleshooting, cross-module integration, and S/4HANA migration questions with production-grade accuracy.

## 📁 Skill Structure

```
sap-fico-skill/
├── SKILL.md                  # This documentation
├── skill.json                # OpenClaw skill configuration
├── system_prompt.md          # Full system prompt (to inject)
├── examples.json             # Calibrated few-shot Q&A examples
└── reference/
    ├── tcodes_index.md       # T-code index by domain
    ├── tables_index.md       # Critical SAP tables index
    └── error_codes.md        # Common FI/CO error messages
```

## 🚀 Installation on OpenClaw

### 1. Copy the skill to your VPS

```bash
scp -r sap-fico-skill/ user@vps:/opt/openclaw/skills/
```

### 2. Register the skill in OpenClaw

Add to your OpenClaw configuration (`config.json` or equivalent):

```json
{
  "skills": {
    "sap-fico-expert": {
      "enabled": true,
      "trigger": "auto",
      "keywords": ["SAP", "FICO", "FI-GL", "FI-AP", "FI-AR", "FI-AA", "CO-CCA", "CO-PA", "CO-PC", "ACDOCA", "S/4HANA", "T-code", "BKPF", "BSEG", "OB52", "FB01", "KS01"],
      "system_prompt_path": "skills/sap-fico-expert/system_prompt.md",
      "examples_path": "skills/sap-fico-expert/examples.json",
      "model_override": "deepseek-chat",
      "parameters": {
        "max_tokens": 600,
        "temperature": 0.25,
        "presence_penalty": 0.1
      }
    }
  }
}
```

### 3. Trigger activation

The skill activates automatically when a message contains an SAP keyword. Alternatively, users can force activation with:

```
/skill sap-fico-expert
```

## 🔧 Recommended Settings

| Parameter | Value | Rationale |
|-----------|-------|-----------|
| `temperature` | 0.25 | Deterministic — no creativity on SAP config |
| `max_tokens` | 600 | Increased from initial spec (450 too short for complex questions) |
| `presence_penalty` | 0.1 | Slight lexical diversity without drift |
| `model` | `deepseek-chat` | Default; switches to `deepseek-coder` when ABAP detected |

> ⚠️ **Note**: The original 450 token limit was raised to 600. Responses involving cross-module integrations or S/4HANA migrations need more space to remain actionable.

## 📊 Coverage

### Tier 1 — Core expertise (immediate answers)
- Configuration: FI-GL, FI-AP, FI-AR, FI-AA, FI-BL
- Configuration: CO-CCA, CO-PA, CO-PC, CO-OPA
- Period-end & year-end closing
- Automatic account determination (FI-MM, FI-SD)
- T-codes, tables, customizing transactions

### Tier 2 — Advanced expertise (detailed answers)
- S/4HANA Universal Journal (ACDOCA)
- ECC → S/4HANA migration (Brownfield/Greenfield)
- SAP Cloud Public Edition specifics
- Central Finance & Group Reporting
- Troubleshooting error messages Fxxx/Kxxx

### Tier 3 — Integration expertise (contextual answers)
- FI-PP (Production order settlement)
- FI-HR (Payroll integration)
- FI-PS (Project settlement)
- Intercompany processing & reconciliation
- Tax reporting (VAT, Withholding tax, Intrastat)

## 🧪 Testing

### Quick validation questions

| # | Test question | Verify |
|---|--------------|--------|
| 1 | "How to configure document splitting in S/4HANA?" | T-code + tables + steps |
| 2 | "Error F5 025 when posting" | Diagnosis + solution + config |
| 3 | "Difference between assessment and distribution in CO?" | Explanation + T-codes + use cases |
| 4 | "How does GR/IR clearing work?" | Process + FI-MM integration + T-codes |
| 5 | "Migrate FI-AA to New Asset Accounting" | Steps + tables + S/4HANA specifics |

### Quality criteria

- ✅ T-code mentioned on the first line
- ✅ Relevant SAP tables listed
- ✅ Configuration referenced when applicable
- ✅ Cross-module impacts flagged
- ✅ S/4HANA differences mentioned when relevant
- ✅ Expert but accessible tone
- ✅ Response in French technical SAP terminology

## 📝 Changelog

| Version | Date | Changes |
|---------|------|---------|
| 1.0.0 | 2026-02-08 | Initial release — full FI/CO coverage |

---

## 中文说明

# SAP FICO Expert — OpenClaw Skill

## 📋 概述

| 属性 | 值 |
|----------|-------|
| **Name** | `sap-fico-expert` |
| **Version** | 1.0.0 |
| **Platform** | OpenClaw (Telegram / Social platforms) |
| **Target LLM** | DeepSeek Chat (说明讲解) / DeepSeek Coder (ABAP) |
| **Language** | 法语 SAP 技术术语 |
| **Author** | @chanfouricc |

## 🎯 目标

将任意 OpenClaw 机器人转变为一名 **资深 SAP 财务与管理会计（Finance & Controlling）顾问**，能够以生产级的准确度回答配置、故障排查、跨模块集成以及 S/4HANA 迁移相关的问题。

## 📁 技能结构

```
sap-fico-skill/
├── SKILL.md                  # This documentation
├── skill.json                # OpenClaw skill configuration
├── system_prompt.md          # Full system prompt (to inject)
├── examples.json             # Calibrated few-shot Q&A examples
└── reference/
    ├── tcodes_index.md       # T-code index by domain
    ├── tables_index.md       # Critical SAP tables index
    └── error_codes.md        # Common FI/CO error messages
```

## 🚀 在 OpenClaw 上安装

### 1. 将技能复制到你的 VPS

```bash
scp -r sap-fico-skill/ user@vps:/opt/openclaw/skills/
```

### 2. 在 OpenClaw 中注册该技能

添加到你的 OpenClaw 配置中（`config.json` 或等价文件）：

```json
{
  "skills": {
    "sap-fico-expert": {
      "enabled": true,
      "trigger": "auto",
      "keywords": ["SAP", "FICO", "FI-GL", "FI-AP", "FI-AR", "FI-AA", "CO-CCA", "CO-PA", "CO-PC", "ACDOCA", "S/4HANA", "T-code", "BKPF", "BSEG", "OB52", "FB01", "KS01"],
      "system_prompt_path": "skills/sap-fico-expert/system_prompt.md",
      "examples_path": "skills/sap-fico-expert/examples.json",
      "model_override": "deepseek-chat",
      "parameters": {
        "max_tokens": 600,
        "temperature": 0.25,
        "presence_penalty": 0.1
      }
    }
  }
}
```

### 3. 触发激活

当消息中包含某个 SAP 关键词时，该技能会自动激活。此外，用户也可以通过以下方式强制激活：

```
/skill sap-fico-expert
```

## 🔧 推荐设置

| 参数 | 值 | 理由 |
|-----------|-------|-----------|
| `temperature` | 0.25 | 确定性 —— SAP 配置不需要创造性 |
| `max_tokens` | 600 | 在初始规格基础上提高（450 对于复杂问题过短） |
| `presence_penalty` | 0.1 | 在不偏离主题的前提下增加少量用词多样性 |
| `model` | `deepseek-chat` | 默认值；检测到 ABAP 时切换为 `deepseek-coder` |

> ⚠️ **注意**：原先的 450 token 上限已提升至 600。涉及跨模块集成或 S/4HANA 迁移的回答需要更多空间才能保持可操作性。

## 📊 覆盖范围

### Tier 1 —— 核心专长（即时回答）
- 配置：FI-GL、FI-AP、FI-AR、FI-AA、FI-BL
- 配置：CO-CCA、CO-PA、CO-PC、CO-OPA
- 期末与年末结账
- 自动科目确定（FI-MM、FI-SD）
- T-code、表、自定义事务

### Tier 2 —— 进阶专长（详细回答）
- S/4HANA 通用日记账（ACDOCA）
- ECC → S/4HANA 迁移（Brownfield/Greenfield）
- SAP Cloud Public Edition 专属内容
- Central Finance 与集团报告（Group Reporting）
- 排查错误消息 Fxxx/Kxxx

### Tier 3 —— 集成专长（结合上下文的回答）
- FI-PP（生产订单结算）
- FI-HR（薪资集成）
- FI-PS（项目结算）
- 公司间处理与对账
- 税务申报（VAT、预扣税、Intrastat）

## 🧪 测试

### 快速验证问题

| # | 测试问题 | 验证 |
|---|--------------|--------|
| 1 | "How to configure document splitting in S/4HANA?" | T-code + 表 + 步骤 |
| 2 | "Error F5 025 when posting" | 诊断 + 解决方案 + 配置 |
| 3 | "Difference between assessment and distribution in CO?" | 说明 + T-code + 使用场景 |
| 4 | "How does GR/IR clearing work?" | 流程 + FI-MM 集成 + T-code |
| 5 | "Migrate FI-AA to New Asset Accounting" | 步骤 + 表 + S/4HANA 专属内容 |

### 质量标准

- ✅ 第一行即提及 T-code
- ✅ 列出相关的 SAP 表
- ✅ 适用时引用相关配置
- ✅ 标注跨模块影响
- ✅ 相关时提及 S/4HANA 差异
- ✅ 专业但易于理解的语气
- ✅ 以法语 SAP 技术术语作答

## 📝 变更日志

| 版本 | 日期 | 变更 |
|---------|------|---------|
| 1.0.0 | 2026-02-08 | 首次发布 —— 完整的 FI/CO 覆盖 |
