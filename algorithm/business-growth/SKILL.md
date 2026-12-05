---
name: "business-growth-skills"
description: |
  4 种生产就绪的业务和增长技能：负责健康评分和流失预测的客户成功经理、负责 RFP 分析的销售工程师、负责管道和 GTM 指标的收入运营以及合同和提案撰写者。包含 Python 工具（全部仅限 stdlib）。可与 Claude Code、Codex CLI 和 OpenClaw 配合使用。
description_en: "4 production-ready business and growth skills: a Customer Success Manager for health scoring and churn prediction, a Sales Engineer for RFP analysis, a Revenue Operations lead for pipeline and GTM metrics, and a Contract and Proposal Writer. Includes Python tools (all stdlib-only). Works with Claude Code, Codex CLI, and OpenClaw."
description_ar: "4 مهارات أعمال ونمو جاهزة للإنتاج: مدير نجاح العملاء المسؤول عن درجات الصحة والتنبؤ بالتسرّب، ومهندس مبيعات لتحليل طلبات العروض، وعمليات إيرادات لمؤشرات خط الأنابيب وGTM، وكاتب عقود ومقترحات. تتضمن أدوات Python (كلها من stdlib فقط). تعمل مع Claude Code وCodex CLI و OpenClaw."
description_ms: "4 penyelesaian perniagaan dan pertumbuhan sedia produksi Kemahiran: pengurus kejayaan pelanggan yang bertanggungjawab ke atas skor kesihatan dan ramalan churn, jurutera jualan yang bertanggungjawab analisis RFP, operasi hasil yang bertanggungjawab ke atas saluran paip dan metrik GTM, serta penulis kontrak dan cadangan. Termasuk alat Python (semuanya stdlib sahaja). Boleh digunakan dengan Claude Code, Codex CLI dan OpenClaw."
description_vi: "4 quy trình sẵn sàng cho sản xuất về nghiệp vụ và tăng trưởng Kỹ năng: quản lý thành công khách hàng phụ trách điểm sức khỏe và dự báo rời bỏ, kỹ sư bán hàng phụ trách phân tích RFP, vận hành doanh thu phụ trách chỉ số pipeline và GTM, cùng người soạn hợp đồng và đề xuất. Bao gồm các công cụ Python (tất cả chỉ dùng stdlib). Có thể dùng với Claude Code, Codex CLI và OpenClaw."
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
