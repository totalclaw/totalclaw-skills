---
name: "information-security-manager-iso27001"
description: |
  健康科技和医疗科技公司的 ISO 27001 ISMS 实施和网络安全治理。用于 ISMS 设计、安全风险评估、控制实施、ISO 27001 认证、安全审核、事件响应和合规性验证。涵盖 ISO 27001、ISO 27002、医疗保健安全和医疗设备网络安全。
description_en: "ISO 27001 ISMS implementation and cybersecurity governance for healthtech and medtech companies. Use for ISMS design, security risk assessment, control implementation, ISO 27001 certification, security audits, incident response, and compliance verification. Covers ISO 27001, ISO 27002, healthcare security, and medical device cybersecurity."
description_ar: "تنفيذ ISO 27001 ISMS وحوكمة الأمن السيبراني لشركات الصحة والتقنية الطبية. استخدمها لتصميم ISMS، وتقييم المخاطر الأمنية، وتنفيذ الضوابط، وشهادة ISO 27001، والتدقيق الأمني، والاستجابة للحوادث، والتحقق من الامتثال. تغطي ISO 27001 وISO 27002 وأمن الرعاية الصحية والأمن السيبراني للأجهزة الطبية."
description_ms: "Pelaksanaan ISMS ISO 27001 dan tadbir urus keselamatan siber untuk syarikat teknologi kesihatan dan teknologi perubatan. Digunakan untuk reka bentuk ISMS, penilaian risiko keselamatan, pelaksanaan kawalan, pensijilan ISO 27001, audit keselamatan, tindak balas insiden dan pengesahan pematuhan. Merangkumi ISO 27001, ISO 27002, keselamatan penjagaan kesihatan dan keselamatan siber peranti perubatan."
description_vi: "Triển khai ISO 27001 ISMS và quản trị an ninh mạng cho các công ty công nghệ y tế và công nghệ chăm sóc sức khỏe. Dùng cho thiết kế ISMS, đánh giá rủi ro bảo mật, triển khai kiểm soát, chứng nhận ISO 27001, đánh giá bảo mật, ứng phó sự cố và xác minh tuân thủ. Bao gồm ISO 27001, ISO 27002, an toàn chăm sóc sức khỏe và an ninh mạng thiết bị y tế."

---

# Information Security Manager - ISO 27001

Implement and manage Information Security Management Systems (ISMS) aligned with ISO 27001:2022 and healthcare regulatory requirements.

---

## Table of Contents

- [Trigger Phrases](#trigger-phrases)
- [Quick Start](#quick-start)
- [Tools](#tools)
- [Workflows](#workflows)
- [Reference Guides](#reference-guides)
- [Validation Checkpoints](#validation-checkpoints)

---

## Trigger Phrases

Use this skill when you hear:
- "implement ISO 27001"
- "ISMS implementation"
- "security risk assessment"
- "information security policy"
- "ISO 27001 certification"
- "security controls implementation"
- "incident response plan"
- "healthcare data security"
- "medical device cybersecurity"
- "security compliance audit"

---

## Quick Start

### Run Security Risk Assessment

```bash
python scripts/risk_assessment.py --scope "patient-data-system" --output risk_register.json
```

### Check Compliance Status

```bash
python scripts/compliance_checker.py --standard iso27001 --controls-file controls.csv
```

### Generate Gap Analysis Report

```bash
python scripts/compliance_checker.py --standard iso27001 --gap-analysis --output gaps.md
```

---

## Tools

### risk_assessment.py

Automated security risk assessment following ISO 27001 Clause 6.1.2 methodology.

**Usage:**

```bash
# Full risk assessment
python scripts/risk_assessment.py --scope "cloud-infrastructure" --output risks.json

# Healthcare-specific assessment
python scripts/risk_assessment.py --scope "ehr-system" --template healthcare --output risks.json

# Quick asset-based assessment
python scripts/risk_assessment.py --assets assets.csv --output risks.json
```

**Parameters:**

| Parameter | Required | Description |
|-----------|----------|-------------|
| `--scope` | Yes | System or area to assess |
| `--template` | No | Assessment template: `general`, `healthcare`, `cloud` |
| `--assets` | No | CSV file with asset inventory |
| `--output` | No | Output file (default: stdout) |
| `--format` | No | Output format: `json`, `csv`, `markdown` |

**Output:**
- Asset inventory with classification
- Threat and vulnerability mapping
- Risk scores (likelihood × impact)
- Treatment recommendations
- Residual risk calculations

### compliance_checker.py

Verify ISO 27001/27002 control implementation status.

**Usage:**

```bash
# Check all ISO 27001 controls
python scripts/compliance_checker.py --standard iso27001

# Gap analysis with recommendations
python scripts/compliance_checker.py --standard iso27001 --gap-analysis

# Check specific control domains
python scripts/compliance_checker.py --standard iso27001 --domains "access-control,cryptography"

# Export compliance report
python scripts/compliance_checker.py --standard iso27001 --output compliance_report.md
```

**Parameters:**

| Parameter | Required | Description |
|-----------|----------|-------------|
| `--standard` | Yes | Standard to check: `iso27001`, `iso27002`, `hipaa` |
| `--controls-file` | No | CSV with current control status |
| `--gap-analysis` | No | Include remediation recommendations |
| `--domains` | No | Specific control domains to check |
| `--output` | No | Output file path |

**Output:**
- Control implementation status
- Compliance percentage by domain
- Gap analysis with priorities
- Remediation recommendations

---

## Workflows

### Workflow 1: ISMS Implementation

**Step 1: Define Scope and Context**

Document organizational context and ISMS boundaries:
- Identify interested parties and requirements
- Define ISMS scope and boundaries
- Document internal/external issues

**Validation:** Scope statement reviewed and approved by management.

**Step 2: Conduct Risk Assessment**

```bash
python scripts/risk_assessment.py --scope "full-organization" --template general --output initial_risks.json
```

- Identify information assets
- Assess threats and vulnerabilities
- Calculate risk levels
- Determine risk treatment options

**Validation:** Risk register contains all critical assets with assigned owners.

**Step 3: Select and Implement Controls**

Map risks to ISO 27002 controls:

```bash
python scripts/compliance_checker.py --standard iso27002 --gap-analysis --output control_gaps.md
```

Control categories:
- Organizational (policies, roles, responsibilities)
- People (screening, awareness, training)
- Physical (perimeters, equipment, media)
- Technological (access, crypto, network, application)

**Validation:** Statement of Applicability (SoA) documents all controls with justification.

**Step 4: Establish Monitoring**

Define security metrics:
- Incident count and severity trends
- Control effectiveness scores
- Training completion rates
- Audit findings closure rate

**Validation:** Dashboard shows real-time compliance status.

### Workflow 2: Security Risk Assessment

**Step 1: Asset Identification**

Create asset inventory:

| Asset Type | Examples | Classification |
|------------|----------|----------------|
| Information | Patient records, source code | Confidential |
| Software | EHR system, APIs | Critical |
| Hardware | Servers, medical devices | High |
| Services | Cloud hosting, backup | High |
| People | Admin accounts, developers | Varies |

**Validation:** All assets have assigned owners and classifications.

**Step 2: Threat Analysis**

Identify threats per asset category:

| Asset | Threats | Likelihood |
|-------|---------|------------|
| Patient data | Unauthorized access, breach | High |
| Medical devices | Malware, tampering | Medium |
| Cloud services | Misconfiguration, outage | Medium |
| Credentials | Phishing, brute force | High |

**Validation:** Threat model covers top-10 industry threats.

**Step 3: Vulnerability Assessment**

```bash
python scripts/risk_assessment.py --scope "network-infrastructure" --output vuln_risks.json
```

Document vulnerabilities:
- Technical (unpatched systems, weak configs)
- Process (missing procedures, gaps)
- People (lack of training, insider risk)

**Validation:** Vulnerability scan results mapped to risk register.

**Step 4: Risk Evaluation and Treatment**

Calculate risk: `Risk = Likelihood × Impact`

| Risk Level | Score | Treatment |
|------------|-------|-----------|
| Critical | 20-25 | Immediate action required |
| High | 15-19 | Treatment plan within 30 days |
| Medium | 10-14 | Treatment plan within 90 days |
| Low | 5-9 | Accept or monitor |
| Minimal | 1-4 | Accept |

**Validation:** All high/critical risks have approved treatment plans.

### Workflow 3: Incident Response

**Step 1: Detection and Reporting**

Incident categories:
- Security breach (unauthorized access)
- Malware infection
- Data leakage
- System compromise
- Policy violation

**Validation:** Incident logged within 15 minutes of detection.

**Step 2: Triage and Classification**

| Severity | Criteria | Response Time |
|----------|----------|---------------|
| Critical | Data breach, system down | Immediate |
| High | Active threat, significant risk | 1 hour |
| Medium | Contained threat, limited impact | 4 hours |
| Low | Minor violation, no impact | 24 hours |

**Validation:** Severity assigned and escalation triggered if needed.

**Step 3: Containment and Eradication**

Immediate actions:
1. Isolate affected systems
2. Preserve evidence
3. Block threat vectors
4. Remove malicious artifacts

**Validation:** Containment confirmed, no ongoing compromise.

**Step 4: Recovery and Lessons Learned**

Post-incident activities:
1. Restore systems from clean backups
2. Verify integrity before reconnection
3. Document timeline and actions
4. Conduct post-incident review
5. Update controls and procedures

**Validation:** Post-incident report completed within 5 business days.

---

## Reference Guides

### When to Use Each Reference

**references/iso27001-controls.md**
- Control selection for SoA
- Implementation guidance
- Evidence requirements
- Audit preparation

**references/risk-assessment-guide.md**
- Risk methodology selection
- Asset classification criteria
- Threat modeling approaches
- Risk calculation methods

**references/incident-response.md**
- Response procedures
- Escalation matrices
- Communication templates
- Recovery checklists

---

## Validation Checkpoints

### ISMS Implementation Validation

| Phase | Checkpoint | Evidence Required |
|-------|------------|-------------------|
| Scope | Scope approved | Signed scope document |
| Risk | Register complete | Risk register with owners |
| Controls | SoA approved | Statement of Applicability |
| Operation | Metrics active | Dashboard screenshots |
| Audit | Internal audit done | Audit report |

### Certification Readiness

Before Stage 1 audit:
- [ ] ISMS scope documented and approved
- [ ] Information security policy published
- [ ] Risk assessment completed
- [ ] Statement of Applicability finalized
- [ ] Internal audit conducted
- [ ] Management review completed
- [ ] Nonconformities addressed

Before Stage 2 audit:
- [ ] Controls implemented and operational
- [ ] Evidence of effectiveness available
- [ ] Staff trained and aware
- [ ] Incidents logged and managed
- [ ] Metrics collected for 3+ months

### Compliance Verification

Run periodic checks:

```bash
# Monthly compliance check
python scripts/compliance_checker.py --standard iso27001 --output monthly_$(date +%Y%m).md

# Quarterly gap analysis
python scripts/compliance_checker.py --standard iso27001 --gap-analysis --output quarterly_gaps.md
```

---

## Worked Example: Healthcare Risk Assessment

**Scenario:** Assess security risks for a patient data management system.

### Step 1: Define Assets

```bash
python scripts/risk_assessment.py --scope "patient-data-system" --template healthcare
```

**Asset inventory output:**

| Asset ID | Asset | Type | Owner | Classification |
|----------|-------|------|-------|----------------|
| A001 | Patient database | Information | DBA Team | Confidential |
| A002 | EHR application | Software | App Team | Critical |
| A003 | Database server | Hardware | Infra Team | High |
| A004 | Admin credentials | Access | Security | Critical |

### Step 2: Identify Risks

**Risk register output:**

| Risk ID | Asset | Threat | Vulnerability | L | I | Score |
|---------|-------|--------|---------------|---|---|-------|
| R001 | A001 | Data breach | Weak encryption | 3 | 5 | 15 |
| R002 | A002 | SQL injection | Input validation | 4 | 4 | 16 |
| R003 | A004 | Credential theft | No MFA | 4 | 5 | 20 |

### Step 3: Determine Treatment

| Risk | Treatment | Control | Timeline |
|------|-----------|---------|----------|
| R001 | Mitigate | Implement AES-256 encryption | 30 days |
| R002 | Mitigate | Add input validation, WAF | 14 days |
| R003 | Mitigate | Enforce MFA for all admins | 7 days |

### Step 4: Verify Implementation

```bash
python scripts/compliance_checker.py --controls-file implemented_controls.csv
```

**Verification output:**

```
Control Implementation Status
=============================
Cryptography (A.8.24): IMPLEMENTED
  - AES-256 at rest: YES
  - TLS 1.3 in transit: YES

Access Control (A.8.5): IMPLEMENTED
  - MFA enabled: YES
  - Admin accounts: 100% coverage

Application Security (A.8.26): PARTIAL
  - Input validation: YES
  - WAF deployed: PENDING

Overall Compliance: 87%
```

---

## 中文说明

# 信息安全经理 - ISO 27001

实施和管理符合 ISO 27001:2022 及医疗保健监管要求的信息安全管理体系（ISMS）。

---

## 目录

- [触发短语](#trigger-phrases)
- [快速开始](#quick-start)
- [工具](#tools)
- [工作流](#workflows)
- [参考指南](#reference-guides)
- [验证检查点](#validation-checkpoints)

---

## 触发短语

当你听到以下内容时使用此技能：
- "implement ISO 27001"
- "ISMS implementation"
- "security risk assessment"
- "information security policy"
- "ISO 27001 certification"
- "security controls implementation"
- "incident response plan"
- "healthcare data security"
- "medical device cybersecurity"
- "security compliance audit"

---

## 快速开始

### 运行安全风险评估

```bash
python scripts/risk_assessment.py --scope "patient-data-system" --output risk_register.json
```

### 检查合规状态

```bash
python scripts/compliance_checker.py --standard iso27001 --controls-file controls.csv
```

### 生成差距分析报告

```bash
python scripts/compliance_checker.py --standard iso27001 --gap-analysis --output gaps.md
```

---

## 工具

### risk_assessment.py

遵循 ISO 27001 第 6.1.2 条方法论的自动化安全风险评估。

**用法：**

```bash
# Full risk assessment
python scripts/risk_assessment.py --scope "cloud-infrastructure" --output risks.json

# Healthcare-specific assessment
python scripts/risk_assessment.py --scope "ehr-system" --template healthcare --output risks.json

# Quick asset-based assessment
python scripts/risk_assessment.py --assets assets.csv --output risks.json
```

**参数：**

| Parameter | Required | Description |
|-----------|----------|-------------|
| `--scope` | Yes | 要评估的系统或领域 |
| `--template` | No | 评估模板：`general`、`healthcare`、`cloud` |
| `--assets` | No | 含资产清单的 CSV 文件 |
| `--output` | No | 输出文件（默认：stdout） |
| `--format` | No | 输出格式：`json`、`csv`、`markdown` |

**输出：**
- 带分类的资产清单
- 威胁与脆弱性映射
- 风险评分（可能性 × 影响）
- 处置建议
- 残余风险计算

### compliance_checker.py

验证 ISO 27001/27002 控制措施的实施状态。

**用法：**

```bash
# Check all ISO 27001 controls
python scripts/compliance_checker.py --standard iso27001

# Gap analysis with recommendations
python scripts/compliance_checker.py --standard iso27001 --gap-analysis

# Check specific control domains
python scripts/compliance_checker.py --standard iso27001 --domains "access-control,cryptography"

# Export compliance report
python scripts/compliance_checker.py --standard iso27001 --output compliance_report.md
```

**参数：**

| Parameter | Required | Description |
|-----------|----------|-------------|
| `--standard` | Yes | 要检查的标准：`iso27001`、`iso27002`、`hipaa` |
| `--controls-file` | No | 含当前控制状态的 CSV |
| `--gap-analysis` | No | 包含整改建议 |
| `--domains` | No | 要检查的特定控制域 |
| `--output` | No | 输出文件路径 |

**输出：**
- 控制实施状态
- 各域合规百分比
- 带优先级的差距分析
- 整改建议

---

## 工作流

### 工作流 1：ISMS 实施

**步骤 1：定义范围与背景**

记录组织背景和 ISMS 边界：
- 识别相关方及其要求
- 定义 ISMS 范围和边界
- 记录内部/外部问题

**验证：** 范围声明已经管理层评审并批准。

**步骤 2：开展风险评估**

```bash
python scripts/risk_assessment.py --scope "full-organization" --template general --output initial_risks.json
```

- 识别信息资产
- 评估威胁和脆弱性
- 计算风险等级
- 确定风险处置方案

**验证：** 风险登记册包含所有关键资产并分配了责任人。

**步骤 3：选择并实施控制措施**

将风险映射到 ISO 27002 控制措施：

```bash
python scripts/compliance_checker.py --standard iso27002 --gap-analysis --output control_gaps.md
```

控制类别：
- 组织（policies、roles、responsibilities）
- 人员（screening、awareness、training）
- 物理（perimeters、equipment、media）
- 技术（access、crypto、network、application）

**验证：** 适用性声明（SoA）记录了所有控制措施及其理由。

**步骤 4：建立监控**

定义安全指标：
- 事件数量和严重程度趋势
- 控制有效性评分
- 培训完成率
- 审计发现项关闭率

**验证：** 仪表板显示实时合规状态。

### 工作流 2：安全风险评估

**步骤 1：资产识别**

创建资产清单：

| Asset Type | Examples | Classification |
|------------|----------|----------------|
| Information | 患者记录、源代码 | Confidential |
| Software | EHR 系统、API | Critical |
| Hardware | 服务器、医疗设备 | High |
| Services | 云托管、备份 | High |
| People | 管理员账户、开发人员 | Varies |

**验证：** 所有资产均已分配责任人和分类。

**步骤 2：威胁分析**

按资产类别识别威胁：

| Asset | Threats | Likelihood |
|-------|---------|------------|
| Patient data | 未授权访问、数据泄露 | High |
| Medical devices | 恶意软件、篡改 | Medium |
| Cloud services | 配置错误、宕机 | Medium |
| Credentials | 钓鱼、暴力破解 | High |

**验证：** 威胁模型涵盖行业十大威胁。

**步骤 3：脆弱性评估**

```bash
python scripts/risk_assessment.py --scope "network-infrastructure" --output vuln_risks.json
```

记录脆弱性：
- 技术（未打补丁的系统、弱配置）
- 流程（缺失的程序、缺口）
- 人员（缺乏培训、内部风险）

**验证：** 脆弱性扫描结果映射到风险登记册。

**步骤 4：风险评价与处置**

计算风险：`Risk = Likelihood × Impact`

| Risk Level | Score | Treatment |
|------------|-------|-----------|
| Critical | 20-25 | 需立即采取行动 |
| High | 15-19 | 30 天内制定处置计划 |
| Medium | 10-14 | 90 天内制定处置计划 |
| Low | 5-9 | 接受或监控 |
| Minimal | 1-4 | 接受 |

**验证：** 所有高/严重风险均有已批准的处置计划。

### 工作流 3：事件响应

**步骤 1：检测与报告**

事件类别：
- 安全漏洞（未授权访问）
- 恶意软件感染
- 数据泄露
- 系统失陷
- 策略违规

**验证：** 事件在检测到后 15 分钟内被记录。

**步骤 2：分诊与分类**

| Severity | Criteria | Response Time |
|----------|----------|---------------|
| Critical | 数据泄露、系统宕机 | Immediate |
| High | 活跃威胁、重大风险 | 1 hour |
| Medium | 已遏制威胁、影响有限 | 4 hours |
| Low | 轻微违规、无影响 | 24 hours |

**验证：** 已分配严重程度，并在需要时触发升级。

**步骤 3：遏制与根除**

立即行动：
1. 隔离受影响的系统
2. 保全证据
3. 阻断威胁载体
4. 移除恶意构件

**验证：** 已确认遏制，无持续失陷。

**步骤 4：恢复与经验教训**

事件后活动：
1. 从干净的备份恢复系统
2. 在重新连接前验证完整性
3. 记录时间线和采取的行动
4. 开展事件后评审
5. 更新控制措施和程序

**验证：** 事件后报告在 5 个工作日内完成。

---

## 参考指南

### 何时使用各参考

**references/iso27001-controls.md**
- SoA 的控制选择
- 实施指导
- 证据要求
- 审计准备

**references/risk-assessment-guide.md**
- 风险方法论选择
- 资产分类标准
- 威胁建模方法
- 风险计算方法

**references/incident-response.md**
- 响应程序
- 升级矩阵
- 沟通模板
- 恢复检查清单

---

## 验证检查点

### ISMS 实施验证

| Phase | Checkpoint | Evidence Required |
|-------|------------|-------------------|
| Scope | 范围已批准 | 已签署的范围文件 |
| Risk | 登记册完整 | 含责任人的风险登记册 |
| Controls | SoA 已批准 | 适用性声明 |
| Operation | 指标已启用 | 仪表板截图 |
| Audit | 内部审计已完成 | 审计报告 |

### 认证就绪度

第一阶段审计前：
- [ ] ISMS 范围已记录并批准
- [ ] 信息安全策略已发布
- [ ] 风险评估已完成
- [ ] 适用性声明已定稿
- [ ] 已开展内部审计
- [ ] 已完成管理评审
- [ ] 已处理不符合项

第二阶段审计前：
- [ ] 控制措施已实施并运行
- [ ] 有效性证据可用
- [ ] 员工已接受培训并具备意识
- [ ] 事件已记录并管理
- [ ] 已收集 3 个月以上的指标

### 合规验证

运行周期性检查：

```bash
# Monthly compliance check
python scripts/compliance_checker.py --standard iso27001 --output monthly_$(date +%Y%m).md

# Quarterly gap analysis
python scripts/compliance_checker.py --standard iso27001 --gap-analysis --output quarterly_gaps.md
```

---

## 实战示例：医疗保健风险评估

**场景：** 评估患者数据管理系统的安全风险。

### 步骤 1：定义资产

```bash
python scripts/risk_assessment.py --scope "patient-data-system" --template healthcare
```

**资产清单输出：**

| Asset ID | Asset | Type | Owner | Classification |
|----------|-------|------|-------|----------------|
| A001 | Patient database | Information | DBA Team | Confidential |
| A002 | EHR application | Software | App Team | Critical |
| A003 | Database server | Hardware | Infra Team | High |
| A004 | Admin credentials | Access | Security | Critical |

### 步骤 2：识别风险

**风险登记册输出：**

| Risk ID | Asset | Threat | Vulnerability | L | I | Score |
|---------|-------|--------|---------------|---|---|-------|
| R001 | A001 | Data breach | Weak encryption | 3 | 5 | 15 |
| R002 | A002 | SQL injection | Input validation | 4 | 4 | 16 |
| R003 | A004 | Credential theft | No MFA | 4 | 5 | 20 |

### 步骤 3：确定处置

| Risk | Treatment | Control | Timeline |
|------|-----------|---------|----------|
| R001 | Mitigate | Implement AES-256 encryption | 30 days |
| R002 | Mitigate | Add input validation, WAF | 14 days |
| R003 | Mitigate | Enforce MFA for all admins | 7 days |

### 步骤 4：验证实施

```bash
python scripts/compliance_checker.py --controls-file implemented_controls.csv
```

**验证输出：**

```
Control Implementation Status
=============================
Cryptography (A.8.24): IMPLEMENTED
  - AES-256 at rest: YES
  - TLS 1.3 in transit: YES

Access Control (A.8.5): IMPLEMENTED
  - MFA enabled: YES
  - Admin accounts: 100% coverage

Application Security (A.8.26): PARTIAL
  - Input validation: YES
  - WAF deployed: PENDING

Overall Compliance: 87%
```
