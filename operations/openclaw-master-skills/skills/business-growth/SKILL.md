---
name: "business-growth-skills"
description: "4 production-ready business and growth skills: customer success manager with health scoring and churn prediction, sales engineer with RFP analysis, revenue operations with pipeline and GTM metrics, and contract & proposal writer. Python tools included (all stdlib-only). Works with Claude Code, Codex CLI, and OpenClaw."
description_zh: "4 项可直接投入生产的业务与增长技能：具备健康评分和流失预测的客户成功经理、具备 RFP 分析的销售工程师、具备管线和 GTM 指标的营收运营，以及合同与提案撰写者。包含 Python 工具（仅使用标准库）。可与 Claude Code、Codex CLI 和 TotalClaw 配合使用。"
description_ar: "4 مهارات إنتاجية وجاهزة للإنتاج في مجالي الأعمال والنمو: مدير نجاح العملاء مع تقييم الصحة والتنبؤ بالتسرب، ومهندس مبيعات مع تحليل طلبات العروض RFP، وعمليات الإيرادات مع مؤشرات خط المبيعات والذهاب إلى السوق GTM، وكاتب العقود والعروض. تتضمن أدوات Python (تعتمد على المكتبة القياسية فقط). تعمل مع Claude Code وCodex CLI وTotalClaw."
description_ms: "4 kemahiran perniagaan dan pertumbuhan sedia produksi: pengurus kejayaan pelanggan dengan penilaian kesihatan dan ramalan churn, jurutera jualan dengan analisis RFP, operasi hasil dengan metrik saluran paip dan GTM, serta penulis kontrak & cadangan. Alat Python disertakan (semua stdlib sahaja). Berfungsi dengan Claude Code, Codex CLI dan TotalClaw."
description_vi: "4 kỹ năng kinh doanh và tăng trưởng sẵn sàng cho sản xuất: quản lý thành công khách hàng với chấm điểm sức khỏe và dự đoán rời bỏ, kỹ sư bán hàng với phân tích RFP, vận hành doanh thu với đường ống và chỉ số GTM, và người viết hợp đồng & đề xuất. Bao gồm các công cụ Python (chỉ dùng thư viện chuẩn). Hoạt động với Claude Code, Codex CLI và TotalClaw."
version: 1.1.0
author: Alireza Rezvani
license: MIT
tags:
  - business
  - customer-success
  - sales
  - revenue-operations
  - growth
agents:
  - claude-code
  - codex-cli
  - openclaw
---

# Business & Growth Skills

4 production-ready skills for customer success, sales, and revenue operations.

## Quick Start

### Claude Code
```
/read business-growth/customer-success-manager/SKILL.md
```

### Codex CLI
```bash
npx agent-skills-cli add alirezarezvani/claude-skills/business-growth
```

## Skills Overview

| Skill | Folder | Focus |
|-------|--------|-------|
| Customer Success Manager | `customer-success-manager/` | Health scoring, churn prediction, expansion |
| Sales Engineer | `sales-engineer/` | RFP analysis, competitive matrices, PoC planning |
| Revenue Operations | `revenue-operations/` | Pipeline analysis, forecast accuracy, GTM metrics |
| Contract & Proposal Writer | `contract-and-proposal-writer/` | Proposal generation, contract templates |

## Python Tools

9 scripts, all stdlib-only:

```bash
python3 customer-success-manager/scripts/health_score_calculator.py --help
python3 revenue-operations/scripts/pipeline_analyzer.py --help
```

## Rules

- Load only the specific skill SKILL.md you need
- Use Python tools for scoring and metrics, not manual estimates
