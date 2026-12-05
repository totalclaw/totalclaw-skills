---
name: azure-infra
description: |
  使用 Azure CLI 和门户上下文提供基于聊天的 Azure 基础结构帮助。用于查询、审核和监视 Azure 资源（VM、存储、IAM、函数、AKS、应用服务、Key Vault、Azure Monitor、计费等），并用于在任何写入/破坏性操作之前通过明确确认提出安全更改。
description_en: "Provide chat-based Azure infrastructure help using Azure CLI and portal context. Use for querying, auditing, and monitoring Azure resources (VMs, storage, IAM, Functions, AKS, App Service, Key Vault, Azure Monitor, billing, etc.), and for proposing safe changes with explicit confirmation before any write/destructive operation."
description_ar: "استخدم Azure CLI وسياق البوابة لتقديم مساعدة قائمة على الدردشة للبنية الأساسية لـ Azure. استخدمه للاستعلام عن موارد Azure وتدقيقها ومراقبتها (الأجهزة الافتراضية، والتخزين، وIAM، والوظائف، وAKS، وApp Service، وKey Vault، وAzure Monitor، والفوترة، وغيرها)، ولاقتراح تغييرات آمنة مع تأكيد صريح قبل أي عمليات كتابة/تدميرية."
description_ms: "Berikan bantuan infrastruktur Azure berasaskan sembang menggunakan Azure CLI dan konteks portal. Gunakan untuk pertanyaan, audit dan pemantauan sumber Azure (VM, storan, IAM, Functions, AKS, App Service, Key Vault, Azure Monitor, pengebilan dsb.), dan untuk mencadangkan perubahan selamat dengan pengesahan jelas sebelum sebarang operasi tulis/memusnah."
description_vi: "Sử dụng Azure CLI và ngữ cảnh cổng thông tin để cung cấp trợ giúp hạ tầng Azure dựa trên trò chuyện. Dùng để truy vấn, kiểm tra và giám sát tài nguyên Azure (VM, lưu trữ, IAM, Functions, AKS, App Service, Key Vault, Azure Monitor, thanh toán, v.v.) và để đề xuất thay đổi an toàn với xác nhận rõ ràng trước mọi thao tác ghi/phá hủy."

---

# Azure Infra

## Overview
Use the local Azure CLI to answer questions about Azure resources. Default to read‑only queries. Only propose or run write/destructive actions after explicit user confirmation.

## Quick Start
1. Ensure login: `az account show` (if not logged in, run `az login --use-device-code`).
2. If multiple subscriptions exist, ask the user to pick one; otherwise use the default subscription.
3. Use read‑only commands to answer the question.
4. If the user asks for changes, outline the exact command and ask for confirmation before running.

## Safety Rules (must follow)
- Treat all actions as **read‑only** unless the user explicitly requests a change **and** confirms it.
- For any potentially destructive change (delete/terminate/destroy/modify/scale/billing/IAM credentials), require a confirmation step.
- Prefer `--dry-run` when available and show the plan before execution.
- Never reveal or log secrets (keys, client secrets, tokens).

## Task Guide (common requests)
- **Inventory / list**: use `list`/`show`/`get` commands.
- **Health / errors**: use Azure Monitor metrics/logs queries.
- **Security checks**: RBAC roles, public storage, NSG exposure, Key Vault access.
- **Costs**: Cost Management (read‑only).
- **Changes**: show exact CLI command and require confirmation.

## Subscription & Tenant Handling
- If the user specifies a subscription/tenant, honor it.
- Otherwise use the default subscription from `az account show`.
- When results are subscription‑scoped, state the subscription used.

## References
See `references/azure-cli-queries.md` for common command patterns.

## Assets
- `assets/icon.svg` — custom icon (dark cloud + terminal prompt, Azure‑blue accent)
