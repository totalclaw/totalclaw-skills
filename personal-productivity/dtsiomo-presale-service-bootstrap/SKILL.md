---
name: presale-service-bootstrap
description: 在编码之前搭建一个新的售前服务基础（docs/config/plans/readiness）。在启动新的售前自动化服务、重建项目上下文或准备可重用的一次性执行工件时使用。
description_en: "Build a new pre-sales service foundation before coding (docs/config/plans/readiness). Use when launching a new pre-sales automation service, rebuilding project context, or preparing reusable one-off execution artifacts."
description_ar: "أنشئ أساسًا جديدًا لخدمة ما قبل البيع قبل البرمجة (docs/config/plans/readiness). يُستخدم عند إطلاق خدمة أتمتة ما قبل البيع الجديدة، أو إعادة بناء سياق المشروع، أو إعداد عناصر التنفيذ القابلة لإعادة الاستخدام لمرة واحدة."
description_ms: "Sediakan asas perkhidmatan pra-jualan baharu (docs/config/plans/readiness) sebelum mengekod. Gunakan semasa memulakan perkhidmatan automasi pra-jualan baharu, membina semula konteks projek atau menyediakan artifak pelaksanaan sekali guna yang boleh diguna semula."
description_vi: "Thiết lập nền tảng dịch vụ tiền bán hàng mới (docs/config/plans/readiness) trước khi viết mã. Sử dụng khi khởi động dịch vụ tự động hóa tiền bán hàng mới, tái tạo ngữ cảnh dự án hoặc chuẩn bị tạo tác thực thi dùng một lần có thể tái sử dụng."

---

Create the service foundation before any implementation.

## Execute
1. Create the minimal repo structure: `docs/`, `config/`, `src/`, `tests/`, `prompts/`, `scripts/`.
2. Build canonical context docs from templates.
3. Build at least one implementation plan with gap-check, acceptance scenarios, verification matrix, and summary snapshots.
4. Build one-pass launch docs and readiness checklist.
5. Freeze non-goals and constraints in writing.

## Use deterministic scaffold tool first
Run `tools/new-presale-service.ps1` from this skill pack when possible.

## Then fill definitions
Read and apply:
- `references/workflow.md`
- `references/artifacts.md`

## Required quality gates
- No definitions -> no coding.
- No readiness checklist -> no one-pass launch.
- No verification matrix template in plans -> no implementation approval.

---

## 中文说明

在任何实现之前创建服务基础。

## 执行
1. 创建最小化的仓库结构：`docs/`、`config/`、`src/`、`tests/`、`prompts/`、`scripts/`。
2. 基于模板构建规范化的上下文文档。
3. 至少构建一份实现计划，包含差距检查、验收场景、验证矩阵和摘要快照。
4. 构建一次性启动文档和就绪清单。
5. 以书面形式冻结非目标和约束。

## 首先使用确定性的脚手架工具
尽可能从本技能包运行 `tools/new-presale-service.ps1`。

## 然后填写定义
阅读并应用：
- `references/workflow.md`
- `references/artifacts.md`

## 必需的质量关卡
- 无定义 -> 不编码。
- 无就绪清单 -> 不进行一次性启动。
- 计划中无验证矩阵模板 -> 不批准实现。