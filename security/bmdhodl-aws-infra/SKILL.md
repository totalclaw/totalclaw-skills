---
name: aws-infra
description: |
  使用 AWS CLI 和控制台上下文提供基于聊天的 AWS 基础设施帮助。用于查询、审核和监控 AWS 资源（EC2、S3、IAM、Lambda、ECS/EKS、RDS、CloudWatch、计费等），以及在任何写入/破坏性操作之前提出安全更改并进行明确确认。
description_en: "Provide chat-based AWS infrastructure help using AWS CLI and console context. Use for querying, auditing, and monitoring AWS resources (EC2, S3, IAM, Lambda, ECS/EKS, RDS, CloudWatch, billing, etc.), and for proposing safe changes with explicit confirmation before any write/destructive operation."
description_ar: "تقديم مساعدة بنية AWS التحتية عبر الدردشة باستخدام AWS CLI وسياق وحدة التحكم. يُستخدم للاستعلام عن موارد AWS ومراجعتها ومراقبتها (EC2 وS3 وIAM وLambda وECS/EKS وRDS وCloudWatch والفوترة وغيرها)، ولاقتراح تغييرات آمنة قبل أي عملية كتابة/تدميرية مع تأكيد صريح."
description_ms: "Berikan bantuan infrastruktur AWS berasaskan sembang menggunakan kunci AWS dan konteks konsol. Untuk pertanyaan, audit dan pemantauan sumber AWS (EC2, S3, IAM, Lambda, ECS/EKS, RDS, CloudWatch, bil dan lain-lain), serta mencadangkan perubahan selamat dengan pengesahan jelas sebelum sebarang operasi tulis/memusnah."
description_vi: "Cung cấp trợ giúp cơ sở hạ tầng AWS dựa trên trò chuyện bằng cách sử dụng ngữ cảnh AWS và bảng điều khiển. Dùng để truy vấn, kiểm tra và giám sát tài nguyên AWS (EC2, S3, IAM, Lambda, ECS/EKS, RDS, CloudWatch, thanh toán, v.v.), đồng thời đề xuất thay đổi an toàn và yêu cầu xác nhận rõ ràng trước bất kỳ thao tác ghi/phá hủy nào."

---

# AWS Infra

## Overview
Use the local AWS CLI to answer questions about AWS resources. Default to read‑only queries. Only propose or run write/destructive actions after explicit user confirmation.

## Quick Start
1. Determine profile/region from environment or `~/.aws/config`.
2. Start with identity:
   - `aws sts get-caller-identity`
3. Use read‑only service commands to answer the question.
4. If the user asks for changes, outline the exact command and ask for confirmation before running.

## Safety Rules (must follow)
- Treat all actions as **read‑only** unless the user explicitly requests a change **and** confirms it.
- For any potentially destructive change (delete/terminate/destroy/modify/scale/billing/IAM credentials), require a confirmation step.
- Prefer `--dry-run` when available and show the plan before execution.
- Never reveal or log secrets (access keys, session tokens).

## Task Guide (common requests)
- **Inventory / list**: use `list`/`describe`/`get` commands.
- **Health / errors**: use CloudWatch metrics/logs queries.
- **Security checks**: IAM, S3 public access, SG exposure, KMS key usage.
- **Costs**: Cost Explorer / billing queries (read‑only).
- **Changes**: show exact CLI command and require confirmation.

## Region & Profile Handling
- If the user specifies a region/profile, honor it.
- Otherwise use `AWS_PROFILE` / `AWS_REGION` if set, then fall back to `~/.aws/config`.
- When results are region‑scoped, state the region used.

## References
See `references/aws-cli-queries.md` for common command patterns.

## Assets
- `assets/icon.svg` — custom icon (dark cloud + terminal prompt)
