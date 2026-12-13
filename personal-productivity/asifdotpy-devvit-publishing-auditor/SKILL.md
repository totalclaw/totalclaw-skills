---
name: "asifdotpy-devvit-publishing-auditor"
description: "A specialized auditor for Reddit Devvit developers to verify app readiness before uploading to the Reddit servers. It ensures compliance with Devvit CLI v0.12.x and Reddit’s publishing standards."
description_zh: "专为 Reddit Devvit 开发者打造的审计工具，用于在将应用上传至 Reddit 服务器前验证其就绪状态。它确保符合 Devvit CLI v0.12.x 及 Reddit 的发布标准。"
description_ar: "مدقق متخصص لمطوري Reddit Devvit للتحقق من جاهزية التطبيق قبل رفعه إلى خوادم Reddit. يضمن التوافق مع Devvit CLI v0.12.x ومعايير النشر في Reddit."
description_ms: "Juruaudit khusus untuk pembangun Reddit Devvit bagi mengesahkan kesediaan aplikasi sebelum dimuat naik ke pelayan Reddit. Ia memastikan pematuhan dengan Devvit CLI v0.12.x dan piawaian penerbitan Reddit."
description_vi: "Một trình kiểm toán chuyên dụng cho các nhà phát triển Reddit Devvit để xác minh ứng dụng sẵn sàng trước khi tải lên máy chủ Reddit. Đảm bảo tuân thủ Devvit CLI v0.12.x và tiêu chuẩn xuất bản của Reddit."
---

# Devvit Publishing Auditor

A specialized auditor for Reddit Devvit developers to verify app readiness before uploading to the Reddit servers. It ensures compliance with Devvit CLI v0.12.x and Reddit’s publishing standards.

## Overview
This skill acts as a pre-flight checklist runner. It performs environment checks, dependency validation, configuration audits, and compliance scans for Web View games.

## How to use
1. Drop this folder/skill into your project.
2. Ask your coding agent: "Run the Devvit Publishing Auditor."
3. Follow the Go/No-Go report instructions.

## Included Checks
- **CLI/Env:** Version checks, Auth status, and Type integrity.
- **Config:** `devvit.json` validation and permission mapping.
- **Game Compliance:** Asset size limits, scroll-trap detection, and launch screen verification.
- **Docs:** README and Privacy Policy requirements.