---
name: security-guardian
description: OpenClaw 项目的自动安全审核。使用 Trivy 扫描硬编码机密（API 密钥、令牌）和容器漏洞 (CVE)。提供结构化报告以帮助维护干净、安全的代码库。
description_en: "OpenClaw Automated security audits for projects. Scan for hardcoded secrets (API keys, tokens) and container vulnerabilities (CVEs) using Trivy. Provides structured reporting to help maintain a clean, secure codebase."
description_ar: "OpenClaw عمليات تدقيق الأمان الآلية للمشاريع. ابحث عن الأسرار المشفرة (API المفاتيح والرموز المميزة) ونقاط الضعف في الحاويات (CVEs) باستخدام Trivy. يوفر تقارير منظمة للمساعدة في الحفاظ على قاعدة تعليمات برمجية نظيفة وآمنة."
description_ms: "Audit keselamatan automatik untuk projek OpenClaw. Gunakan Trivy untuk mengimbas rahsia terbenam (kunci API, token) dan kelemahan kontena (CVE). Sediakan laporan berstruktur untuk membantu mengekalkan pangkalan kod yang bersih dan selamat."
description_vi: "Kiểm toán bảo mật tự động cho dự án OpenClaw. Dùng Trivy quét bí mật mã hóa cứng (khóa API, token) và lỗ hổng container (CVE). Cung cấp báo cáo có cấu trúc để giúp duy trì cơ sở mã sạch và an toàn."
metadata: {"openclaw":{"requires":{"skills":["mema-vault"]}}}
---

# Security Guardian

System for automated security auditing and credential protection.

## Core Workflows

### 1. Secret Scanning
Scan specific project directories for hardcoded credentials. 
- **Tool**: `scripts/scan_secrets.py`
- **Usage**: `python3 $WORKSPACE/skills/security-guardian/scripts/scan_secrets.py <path_to_project>`
- **Workflow**:
    1. Execute scan on a specific project or directory.
    2. If findings are reported (exit code 1):
        - Review the file and line number.
        - **Transition**: Move the secret to a secure vault (e.g., using the `mema-vault` skill).
        - **Redact**: Replace the plaintext secret in the source code with an environment variable or a vault lookup call.

### 2. Container Vulnerability Scan
Analyze Docker images for vulnerabilities prior to deployment.
- **Tool**: `scripts/scan_container.sh`
- **Usage**: `bash $WORKSPACE/skills/security-guardian/scripts/scan_container.sh <image_name>`
- **Logic**: Identify `HIGH` and `CRITICAL` severities. Recommend base image updates or security patches.

## Security Guardrails
- **Scope Limitation**: Avoid scanning system-level directories. Focus only on relevant project workspaces.
- **Credential Isolation**: Hardcoded secrets are considered a high-severity finding.
- **Dependencies**: Container scanning requires `trivy` to be installed on the host system.

## Integration
- **Vaulting**: This skill identifies leaks. Remediation should be performed using a dedicated credential manager like `mema-vault`.
