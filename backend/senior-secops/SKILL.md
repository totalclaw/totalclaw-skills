---
name: "senior-secops"
description: |
  应用程序安全、漏洞管理、合规性验证和安全开发实践方面的高级 SecOps 工程师技能。运行 SAST/DAST 扫描、生成 CVE 修复计划、检查依赖性漏洞、创建安全策略、实施安全编码模式，并自动针对 SOC2、PCI-DSS、HIPAA 和 GDPR 进行合规性检查。在进行安全审查或审计、响应 CVE 或安全事件、强化基础设施、实施身份验证或机密管理、运行渗透测试准备、检查 OWASP Top 10 暴露或在 CI/CD 管道中实施安全控制时使用。
description_en: "Senior SecOps engineer skill in application security, vulnerability management, compliance verification, and secure development practices. Run SAST/DAST scans, generate CVE remediation plans, check dependency vulnerabilities, create security policies, implement secure coding patterns, and automate compliance checks for SOC2, PCI-DSS, HIPAA, and GDPR. Use when conducting security reviews or audits, responding to CVEs or security incidents, hardening infrastructure, implementing authentication or secrets management, preparing for penetration tests, checking OWASP Top 10 exposure, or implementing security controls in CI/CD pipelines."
description_ar: "مهارة مهندس SecOps متقدم في أمان التطبيقات وإدارة الثغرات والتحقق من الامتثال وممارسات التطوير الآمن. تشغيل فحوصات SAST/DAST، وتوليد خطط إصلاح CVE، وفحص ثغرات التبعيات، وإنشاء سياسات أمان، وتطبيق أنماط الترميز الآمن، وأتمتة فحوصات الامتثال لـ SOC2 وPCI-DSS وHIPAA وGDPR. تُستخدم عند إجراء مراجعة أمان أو تدقيق، أو الاستجابة لـ CVE أو حادث أمني، أو تحصين البنية التحتية، أو تطبيق المصادقة أو إدارة الأسرار، أو التحضير لاختبار الاختراق، أو فحص تعرّض OWASP Top 10، أو تطبيق ضوابط أمان في خطوط CI/CD."
description_ms: "Jurutera SecOps kanan dalam keselamatan aplikasi, pengurusan kelemahan, pengesahan pematuhan dan amalan pembangunan selamat Kemahiran. Jalankan imbasan SAST/DAST, jana pelan pembaikan CVE, semak kelemahan kebergantungan, cipta dasar keselamatan, laksanakan corak pengekodan selamat dan automatikkan semakan pematuhan untuk SOC2, PCI-DSS, HIPAA dan GDPR. Gunakan semasa menjalankan semakan atau audit keselamatan, bertindak balas terhadap CVE atau insiden keselamatan, mengukuhkan infrastruktur, melaksanakan pengesahan atau pengurusan rahsia, menyediakan ujian penembusan, menyemak pendedahan OWASP Top 10 atau melaksanakan kawalan keselamatan dalam saluran CI/CD."
description_vi: "Kỹ sư SecOps cấp cao về bảo mật ứng dụng, quản lý lỗ hổng, xác minh tuân thủ và thực hành phát triển an toàn Kỹ năng. Chạy quét SAST/DAST, tạo kế hoạch khắc phục CVE, kiểm tra lỗ hổng phụ thuộc, tạo chính sách bảo mật, triển khai mẫu mã hóa an toàn và tự động kiểm tra tuân thủ SOC2, PCI-DSS, HIPAA và GDPR. Dùng khi thực hiện đánh giá hoặc kiểm toán bảo mật, phản hồi CVE hoặc sự cố bảo mật, tăng cường hạ tầng, triển khai xác thực hoặc quản lý bí mật, chuẩn bị kiểm thử xâm nhập, kiểm tra phơi nhiễm OWASP Top 10 hoặc triển khai kiểm soát bảo mật trong pipeline CI/CD."

---

# Senior SecOps Engineer

Complete toolkit for Security Operations including vulnerability management, compliance verification, secure coding practices, and security automation.

---

## Table of Contents

- [Core Capabilities](#core-capabilities)
- [Workflows](#workflows)
- [Tool Reference](#tool-reference)
- [Security Standards](#security-standards)
- [Compliance Frameworks](#compliance-frameworks)
- [Best Practices](#best-practices)

---

## Core Capabilities

### 1. Security Scanner

Scan source code for security vulnerabilities including hardcoded secrets, SQL injection, XSS, command injection, and path traversal.

```bash
# Scan project for security issues
python scripts/security_scanner.py /path/to/project

# Filter by severity
python scripts/security_scanner.py /path/to/project --severity high

# JSON output for CI/CD
python scripts/security_scanner.py /path/to/project --json --output report.json
```

**Detects:**
- Hardcoded secrets (API keys, passwords, AWS credentials, GitHub tokens, private keys)
- SQL injection patterns (string concatenation, f-strings, template literals)
- XSS vulnerabilities (innerHTML assignment, unsafe DOM manipulation, React unsafe patterns)
- Command injection (shell=True, exec, eval with user input)
- Path traversal (file operations with user input)

### 2. Vulnerability Assessor

Scan dependencies for known CVEs across npm, Python, and Go ecosystems.

```bash
# Assess project dependencies
python scripts/vulnerability_assessor.py /path/to/project

# Critical/high only
python scripts/vulnerability_assessor.py /path/to/project --severity high

# Export vulnerability report
python scripts/vulnerability_assessor.py /path/to/project --json --output vulns.json
```

**Scans:**
- `package.json` and `package-lock.json` (npm)
- `requirements.txt` and `pyproject.toml` (Python)
- `go.mod` (Go)

**Output:**
- CVE IDs with CVSS scores
- Affected package versions
- Fixed versions for remediation
- Overall risk score (0-100)

### 3. Compliance Checker

Verify security compliance against SOC 2, PCI-DSS, HIPAA, and GDPR frameworks.

```bash
# Check all frameworks
python scripts/compliance_checker.py /path/to/project

# Specific framework
python scripts/compliance_checker.py /path/to/project --framework soc2
python scripts/compliance_checker.py /path/to/project --framework pci-dss
python scripts/compliance_checker.py /path/to/project --framework hipaa
python scripts/compliance_checker.py /path/to/project --framework gdpr

# Export compliance report
python scripts/compliance_checker.py /path/to/project --json --output compliance.json
```

**Verifies:**
- Access control implementation
- Encryption at rest and in transit
- Audit logging
- Authentication strength (MFA, password hashing)
- Security documentation
- CI/CD security controls

---

## Workflows

### Workflow 1: Security Audit

Complete security assessment of a codebase.

```bash
# Step 1: Scan for code vulnerabilities
python scripts/security_scanner.py . --severity medium
# STOP if exit code 2 — resolve critical findings before continuing
```

```bash
# Step 2: Check dependency vulnerabilities
python scripts/vulnerability_assessor.py . --severity high
# STOP if exit code 2 — patch critical CVEs before continuing
```

```bash
# Step 3: Verify compliance controls
python scripts/compliance_checker.py . --framework all
# STOP if exit code 2 — address critical gaps before proceeding
```

```bash
# Step 4: Generate combined reports
python scripts/security_scanner.py . --json --output security.json
python scripts/vulnerability_assessor.py . --json --output vulns.json
python scripts/compliance_checker.py . --json --output compliance.json
```

### Workflow 2: CI/CD Security Gate

Integrate security checks into deployment pipeline.

```yaml
# .github/workflows/security.yml
name: "security-scan"

on:
  pull_request:
    branches: [main, develop]

jobs:
  security-scan:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: "set-up-python"
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'

      - name: "security-scanner"
        run: python scripts/security_scanner.py . --severity high

      - name: "vulnerability-assessment"
        run: python scripts/vulnerability_assessor.py . --severity critical

      - name: "compliance-check"
        run: python scripts/compliance_checker.py . --framework soc2
```

Each step fails the pipeline on its respective exit code — no deployment proceeds past a critical finding.

### Workflow 3: CVE Triage

Respond to a new CVE affecting your application.

```
1. ASSESS (0-2 hours)
   - Identify affected systems using vulnerability_assessor.py
   - Check if CVE is being actively exploited
   - Determine CVSS environmental score for your context
   - STOP if CVSS 9.0+ on internet-facing system — escalate immediately

2. PRIORITIZE
   - Critical (CVSS 9.0+, internet-facing): 24 hours
   - High (CVSS 7.0-8.9): 7 days
   - Medium (CVSS 4.0-6.9): 30 days
   - Low (CVSS < 4.0): 90 days

3. REMEDIATE
   - Update affected dependency to fixed version
   - Run security_scanner.py to verify fix (must return exit code 0)
   - STOP if scanner still flags the CVE — do not deploy
   - Test for regressions
   - Deploy with enhanced monitoring

4. VERIFY
   - Re-run vulnerability_assessor.py
   - Confirm CVE no longer reported
   - Document remediation actions
```

### Workflow 4: Incident Response

Security incident handling procedure.

```
PHASE 1: DETECT & IDENTIFY (0-15 min)
- Alert received and acknowledged
- Initial severity assessment (SEV-1 to SEV-4)
- Incident commander assigned
- Communication channel established

PHASE 2: CONTAIN (15-60 min)
- Affected systems identified
- Network isolation if needed
- Credentials rotated if compromised
- Preserve evidence (logs, memory dumps)

PHASE 3: ERADICATE (1-4 hours)
- Root cause identified
- Malware/backdoors removed
- Vulnerabilities patched (run security_scanner.py; must return exit code 0)
- Systems hardened

PHASE 4: RECOVER (4-24 hours)
- Systems restored from clean backup
- Services brought back online
- Enhanced monitoring enabled
- User access restored

PHASE 5: POST-INCIDENT (24-72 hours)
- Incident timeline documented
- Root cause analysis complete
- Lessons learned documented
- Preventive measures implemented
- Stakeholder report delivered
```

---

## Tool Reference

### security_scanner.py

| Option | Description |
|--------|-------------|
| `target` | Directory or file to scan |
| `--severity, -s` | Minimum severity: critical, high, medium, low |
| `--verbose, -v` | Show files as they're scanned |
| `--json` | Output results as JSON |
| `--output, -o` | Write results to file |

**Exit Codes:** `0` = no critical/high findings · `1` = high severity findings · `2` = critical severity findings

### vulnerability_assessor.py

| Option | Description |
|--------|-------------|
| `target` | Directory containing dependency files |
| `--severity, -s` | Minimum severity: critical, high, medium, low |
| `--verbose, -v` | Show files as they're scanned |
| `--json` | Output results as JSON |
| `--output, -o` | Write results to file |

**Exit Codes:** `0` = no critical/high vulnerabilities · `1` = high severity vulnerabilities · `2` = critical severity vulnerabilities

### compliance_checker.py

| Option | Description |
|--------|-------------|
| `target` | Directory to check |
| `--framework, -f` | Framework: soc2, pci-dss, hipaa, gdpr, all |
| `--verbose, -v` | Show checks as they run |
| `--json` | Output results as JSON |
| `--output, -o` | Write results to file |

**Exit Codes:** `0` = compliant (90%+ score) · `1` = non-compliant (50-69% score) · `2` = critical gaps (<50% score)

---

## Security Standards

See `references/security_standards.md` for OWASP Top 10 full guidance, secure coding standards, authentication requirements, and API security controls.

### Secure Coding Checklist

```markdown
## Input Validation
- [ ] Validate all input on server side
- [ ] Use allowlists over denylists
- [ ] Sanitize for specific context (HTML, SQL, shell)

## Output Encoding
- [ ] HTML encode for browser output
- [ ] URL encode for URLs
- [ ] JavaScript encode for script contexts

## Authentication
- [ ] Use bcrypt/argon2 for passwords
- [ ] Implement MFA for sensitive operations
- [ ] Enforce strong password policy

## Session Management
- [ ] Generate secure random session IDs
- [ ] Set HttpOnly, Secure, SameSite flags
- [ ] Implement session timeout (15 min idle)

## Error Handling
- [ ] Log errors with context (no secrets)
- [ ] Return generic messages to users
- [ ] Never expose stack traces in production

## Secrets Management
- [ ] Use environment variables or secrets manager
- [ ] Never commit secrets to version control
- [ ] Rotate credentials regularly
```

---

## Compliance Frameworks

See `references/compliance_requirements.md` for full control mappings. Run `compliance_checker.py` to verify the controls below:

### SOC 2 Type II
- **CC6** Logical Access: authentication, authorization, MFA
- **CC7** System Operations: monitoring, logging, incident response
- **CC8** Change Management: CI/CD, code review, deployment controls

### PCI-DSS v4.0
- **Req 3/4**: Encryption at rest and in transit (TLS 1.2+)
- **Req 6**: Secure development (input validation, secure coding)
- **Req 8**: Strong authentication (MFA, password policy)
- **Req 10/11**: Audit logging, SAST/DAST/penetration testing

### HIPAA Security Rule
- Unique user IDs and audit trails for PHI access (164.312(a)(1), 164.312(b))
- MFA for person/entity authentication (164.312(d))
- Transmission encryption via TLS (164.312(e)(1))

### GDPR
- **Art 25/32**: Privacy by design, encryption, pseudonymization
- **Art 33**: Breach notification within 72 hours
- **Art 17/20**: Right to erasure and data portability

---

## Best Practices

### Secrets Management

```python
# BAD: Hardcoded secret
API_KEY = "sk-1234567890abcdef"

# GOOD: Environment variable
import os
API_KEY = os.environ.get("API_KEY")

# BETTER: Secrets manager
from your_vault_client import get_secret
API_KEY = get_secret("api/key")
```

### SQL Injection Prevention

```python
# BAD: String concatenation
query = f"SELECT * FROM users WHERE id = {user_id}"

# GOOD: Parameterized query
cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
```

### XSS Prevention

```javascript
// BAD: Direct innerHTML assignment is vulnerable
// GOOD: Use textContent (auto-escaped)
element.textContent = userInput;

// GOOD: Use sanitization library for HTML
import DOMPurify from 'dompurify';
const safeHTML = DOMPurify.sanitize(userInput);
```

### Authentication

```javascript
// Password hashing
const bcrypt = require('bcrypt');
const SALT_ROUNDS = 12;

// Hash password
const hash = await bcrypt.hash(password, SALT_ROUNDS);

// Verify password
const match = await bcrypt.compare(password, hash);
```

### Security Headers

```javascript
// Express.js security headers
const helmet = require('helmet');
app.use(helmet());

// Or manually set headers:
app.use((req, res, next) => {
  res.setHeader('X-Content-Type-Options', 'nosniff');
  res.setHeader('X-Frame-Options', 'DENY');
  res.setHeader('X-XSS-Protection', '1; mode=block');
  res.setHeader('Strict-Transport-Security', 'max-age=31536000; includeSubDomains');
  res.setHeader('Content-Security-Policy', "default-src 'self'");
  next();
});
```

---

## Reference Documentation

| Document | Description |
|----------|-------------|
| `references/security_standards.md` | OWASP Top 10, secure coding, authentication, API security |
| `references/vulnerability_management_guide.md` | CVE triage, CVSS scoring, remediation workflows |
| `references/compliance_requirements.md` | SOC 2, PCI-DSS, HIPAA, GDPR full control mappings |

---

## 中文说明

# 高级 SecOps 工程师

涵盖漏洞管理、合规性验证、安全编码实践和安全自动化的安全运营完整工具包。

---

## 目录

- [核心能力](#core-capabilities)
- [工作流](#workflows)
- [工具参考](#tool-reference)
- [安全标准](#security-standards)
- [合规框架](#compliance-frameworks)
- [最佳实践](#best-practices)

---

## 核心能力

### 1. 安全扫描器

扫描源代码以查找安全漏洞，包括硬编码密钥、SQL 注入、XSS、命令注入和路径遍历。

```bash
# Scan project for security issues
python scripts/security_scanner.py /path/to/project

# Filter by severity
python scripts/security_scanner.py /path/to/project --severity high

# JSON output for CI/CD
python scripts/security_scanner.py /path/to/project --json --output report.json
```

**可检测：**
- 硬编码密钥（API 密钥、密码、AWS 凭证、GitHub token、私钥）
- SQL 注入模式（字符串拼接、f-string、模板字面量）
- XSS 漏洞（innerHTML 赋值、不安全的 DOM 操作、React 不安全模式）
- 命令注入（shell=True、带用户输入的 exec、eval）
- 路径遍历（带用户输入的文件操作）

### 2. 漏洞评估器

跨 npm、Python 和 Go 生态系统扫描依赖项中已知的 CVE。

```bash
# Assess project dependencies
python scripts/vulnerability_assessor.py /path/to/project

# Critical/high only
python scripts/vulnerability_assessor.py /path/to/project --severity high

# Export vulnerability report
python scripts/vulnerability_assessor.py /path/to/project --json --output vulns.json
```

**扫描：**
- `package.json` 和 `package-lock.json`（npm）
- `requirements.txt` 和 `pyproject.toml`（Python）
- `go.mod`（Go）

**输出：**
- 带 CVSS 评分的 CVE ID
- 受影响的包版本
- 用于修复的修复版本
- 整体风险评分（0-100）

### 3. 合规检查器

针对 SOC 2、PCI-DSS、HIPAA 和 GDPR 框架验证安全合规性。

```bash
# Check all frameworks
python scripts/compliance_checker.py /path/to/project

# Specific framework
python scripts/compliance_checker.py /path/to/project --framework soc2
python scripts/compliance_checker.py /path/to/project --framework pci-dss
python scripts/compliance_checker.py /path/to/project --framework hipaa
python scripts/compliance_checker.py /path/to/project --framework gdpr

# Export compliance report
python scripts/compliance_checker.py /path/to/project --json --output compliance.json
```

**验证：**
- 访问控制实现
- 静态和传输中加密
- 审计日志
- 身份验证强度（MFA、密码哈希）
- 安全文档
- CI/CD 安全控制

---

## 工作流

### 工作流 1：安全审计

对代码库进行完整的安全评估。

```bash
# Step 1: Scan for code vulnerabilities
python scripts/security_scanner.py . --severity medium
# STOP if exit code 2 — resolve critical findings before continuing
```

```bash
# Step 2: Check dependency vulnerabilities
python scripts/vulnerability_assessor.py . --severity high
# STOP if exit code 2 — patch critical CVEs before continuing
```

```bash
# Step 3: Verify compliance controls
python scripts/compliance_checker.py . --framework all
# STOP if exit code 2 — address critical gaps before proceeding
```

```bash
# Step 4: Generate combined reports
python scripts/security_scanner.py . --json --output security.json
python scripts/vulnerability_assessor.py . --json --output vulns.json
python scripts/compliance_checker.py . --json --output compliance.json
```

### 工作流 2：CI/CD 安全门控

将安全检查集成到部署流水线中。

```yaml
# .github/workflows/security.yml
name: "security-scan"

on:
  pull_request:
    branches: [main, develop]

jobs:
  security-scan:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: "set-up-python"
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'

      - name: "security-scanner"
        run: python scripts/security_scanner.py . --severity high

      - name: "vulnerability-assessment"
        run: python scripts/vulnerability_assessor.py . --severity critical

      - name: "compliance-check"
        run: python scripts/compliance_checker.py . --framework soc2
```

每一步都会根据各自的退出码使流水线失败 —— 出现 critical 发现后不会有任何部署继续推进。

### 工作流 3：CVE 分诊

响应影响你应用程序的新 CVE。

```
1. ASSESS (0-2 hours)
   - Identify affected systems using vulnerability_assessor.py
   - Check if CVE is being actively exploited
   - Determine CVSS environmental score for your context
   - STOP if CVSS 9.0+ on internet-facing system — escalate immediately

2. PRIORITIZE
   - Critical (CVSS 9.0+, internet-facing): 24 hours
   - High (CVSS 7.0-8.9): 7 days
   - Medium (CVSS 4.0-6.9): 30 days
   - Low (CVSS < 4.0): 90 days

3. REMEDIATE
   - Update affected dependency to fixed version
   - Run security_scanner.py to verify fix (must return exit code 0)
   - STOP if scanner still flags the CVE — do not deploy
   - Test for regressions
   - Deploy with enhanced monitoring

4. VERIFY
   - Re-run vulnerability_assessor.py
   - Confirm CVE no longer reported
   - Document remediation actions
```

### 工作流 4：事件响应

安全事件处理流程。

```
PHASE 1: DETECT & IDENTIFY (0-15 min)
- Alert received and acknowledged
- Initial severity assessment (SEV-1 to SEV-4)
- Incident commander assigned
- Communication channel established

PHASE 2: CONTAIN (15-60 min)
- Affected systems identified
- Network isolation if needed
- Credentials rotated if compromised
- Preserve evidence (logs, memory dumps)

PHASE 3: ERADICATE (1-4 hours)
- Root cause identified
- Malware/backdoors removed
- Vulnerabilities patched (run security_scanner.py; must return exit code 0)
- Systems hardened

PHASE 4: RECOVER (4-24 hours)
- Systems restored from clean backup
- Services brought back online
- Enhanced monitoring enabled
- User access restored

PHASE 5: POST-INCIDENT (24-72 hours)
- Incident timeline documented
- Root cause analysis complete
- Lessons learned documented
- Preventive measures implemented
- Stakeholder report delivered
```

---

## 工具参考

### security_scanner.py

| 选项 | 说明 |
|--------|-------------|
| `target` | 要扫描的目录或文件 |
| `--severity, -s` | 最低严重程度：critical、high、medium、low |
| `--verbose, -v` | 显示正在扫描的文件 |
| `--json` | 以 JSON 输出结果 |
| `--output, -o` | 将结果写入文件 |

**退出码：** `0` = 无 critical/high 发现 · `1` = high 严重程度发现 · `2` = critical 严重程度发现

### vulnerability_assessor.py

| 选项 | 说明 |
|--------|-------------|
| `target` | 包含依赖文件的目录 |
| `--severity, -s` | 最低严重程度：critical、high、medium、low |
| `--verbose, -v` | 显示正在扫描的文件 |
| `--json` | 以 JSON 输出结果 |
| `--output, -o` | 将结果写入文件 |

**退出码：** `0` = 无 critical/high 漏洞 · `1` = high 严重程度漏洞 · `2` = critical 严重程度漏洞

### compliance_checker.py

| 选项 | 说明 |
|--------|-------------|
| `target` | 要检查的目录 |
| `--framework, -f` | 框架：soc2、pci-dss、hipaa、gdpr、all |
| `--verbose, -v` | 显示正在运行的检查 |
| `--json` | 以 JSON 输出结果 |
| `--output, -o` | 将结果写入文件 |

**退出码：** `0` = 合规（90%+ 评分）· `1` = 不合规（50-69% 评分）· `2` = critical 缺口（<50% 评分）

---

## 安全标准

OWASP Top 10 完整指南、安全编码标准、身份验证要求和 API 安全控制，请参见 `references/security_standards.md`。

### 安全编码检查清单

```markdown
## Input Validation
- [ ] Validate all input on server side
- [ ] Use allowlists over denylists
- [ ] Sanitize for specific context (HTML, SQL, shell)

## Output Encoding
- [ ] HTML encode for browser output
- [ ] URL encode for URLs
- [ ] JavaScript encode for script contexts

## Authentication
- [ ] Use bcrypt/argon2 for passwords
- [ ] Implement MFA for sensitive operations
- [ ] Enforce strong password policy

## Session Management
- [ ] Generate secure random session IDs
- [ ] Set HttpOnly, Secure, SameSite flags
- [ ] Implement session timeout (15 min idle)

## Error Handling
- [ ] Log errors with context (no secrets)
- [ ] Return generic messages to users
- [ ] Never expose stack traces in production

## Secrets Management
- [ ] Use environment variables or secrets manager
- [ ] Never commit secrets to version control
- [ ] Rotate credentials regularly
```

---

## 合规框架

完整的控制项映射请参见 `references/compliance_requirements.md`。运行 `compliance_checker.py` 来验证下列控制项：

### SOC 2 Type II
- **CC6** 逻辑访问：身份验证、授权、MFA
- **CC7** 系统运营：监控、日志、事件响应
- **CC8** 变更管理：CI/CD、代码评审、部署控制

### PCI-DSS v4.0
- **Req 3/4**：静态和传输中加密（TLS 1.2+）
- **Req 6**：安全开发（输入验证、安全编码）
- **Req 8**：强身份验证（MFA、密码策略）
- **Req 10/11**：审计日志、SAST/DAST/渗透测试

### HIPAA Security Rule
- PHI 访问的唯一用户 ID 和审计跟踪（164.312(a)(1)、164.312(b)）
- 用于个人/实体身份验证的 MFA（164.312(d)）
- 通过 TLS 进行传输加密（164.312(e)(1)）

### GDPR
- **Art 25/32**：隐私设计、加密、假名化
- **Art 33**：72 小时内的违规通知
- **Art 17/20**：被遗忘权和数据可携权

---

## 最佳实践

### 密钥管理

```python
# BAD: Hardcoded secret
API_KEY = "sk-1234567890abcdef"

# GOOD: Environment variable
import os
API_KEY = os.environ.get("API_KEY")

# BETTER: Secrets manager
from your_vault_client import get_secret
API_KEY = get_secret("api/key")
```

### SQL 注入防护

```python
# BAD: String concatenation
query = f"SELECT * FROM users WHERE id = {user_id}"

# GOOD: Parameterized query
cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
```

### XSS 防护

```javascript
// BAD: Direct innerHTML assignment is vulnerable
// GOOD: Use textContent (auto-escaped)
element.textContent = userInput;

// GOOD: Use sanitization library for HTML
import DOMPurify from 'dompurify';
const safeHTML = DOMPurify.sanitize(userInput);
```

### 身份验证

```javascript
// Password hashing
const bcrypt = require('bcrypt');
const SALT_ROUNDS = 12;

// Hash password
const hash = await bcrypt.hash(password, SALT_ROUNDS);

// Verify password
const match = await bcrypt.compare(password, hash);
```

### 安全响应头

```javascript
// Express.js security headers
const helmet = require('helmet');
app.use(helmet());

// Or manually set headers:
app.use((req, res, next) => {
  res.setHeader('X-Content-Type-Options', 'nosniff');
  res.setHeader('X-Frame-Options', 'DENY');
  res.setHeader('X-XSS-Protection', '1; mode=block');
  res.setHeader('Strict-Transport-Security', 'max-age=31536000; includeSubDomains');
  res.setHeader('Content-Security-Policy', "default-src 'self'");
  next();
});
```

---

## 参考文档

| 文档 | 说明 |
|----------|-------------|
| `references/security_standards.md` | OWASP Top 10、安全编码、身份验证、API 安全 |
| `references/vulnerability_management_guide.md` | CVE 分诊、CVSS 评分、修复工作流 |
| `references/compliance_requirements.md` | SOC 2、PCI-DSS、HIPAA、GDPR 完整控制项映射 |
