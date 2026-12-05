---
name: evidenceops
description: 通过监管链进行法医媒体分类。在接收需要证据级处理、完整性验证和审计跟踪的图像、视频、音频、PDF 或文档时使用。
description_en: "Forensic media classification via chain of custody. Use when receiving images, videos, audios, PDFs, or documents that require evidence-level processing, integrity verification, and audit trails."
description_ar: "تصنيف وسائل الإعلام الجنائية عبر سلسلة الحراسة. يُستخدم عند استلام الصور أو مقاطع الفيديو أو التسجيلات الصوتية أو ملفات PDF أو المستندات التي تتطلب معالجة على مستوى الأدلة والتحقق من النزاهة ومسارات التدقيق."
description_ms: "Klasifikasi media forensik melalui rantaian jagaan. Gunakan apabila menerima imej, video, audio, PDF atau dokumen yang memerlukan pengendalian gred bukti, pengesahan integriti dan jejak audit."
description_vi: "Phân loại phương tiện pháp y qua chuỗi giám sát. Sử dụng khi nhận hình ảnh, video, âm thanh, PDF hoặc tài liệu cần xử lý cấp bằng chứng, xác minh tính toàn vẹn và theo dõi kiểm toán."
version: 1.0.0
author: OpenClaw Community
metadata:
  openclaw:
    emoji: "🔬"
    tools:
      - evidence.ingest
      - evidence.verify
      - evidence.manifest
      - evidence.export
      - evidence.access_log
      - Read
      - Write
      - Bash
    install:
      npm: "@openclaw/evidence-vault"
    os:
      - darwin
      - linux
      - win32
    categories:
      - forensics
      - security
      - compliance
    tags:
      - evidence
      - chain-of-custody
      - forensic
      - integrity
      - audit
---

# EvidenceOps - Forensic Media Triage

## What It Does

EvidenceOps provides forensic-grade handling of media files with complete chain of custody:

1. **Media Intake** - Accept images, videos, audio, PDFs, and documents from any channel
2. **Immutable Storage** - Store originals in append-only vault with cryptographic hashes
3. **Metadata Extraction** - Extract EXIF, file properties, and media information without altering originals
4. **Derivative Generation** - Create thumbnails, transcripts, previews in separate folders
5. **Chain of Custody** - Maintain tamper-evident audit trail with hash chain
6. **Integrity Verification** - Verify evidence hasn't been modified post-ingest
7. **Audit Trail** - Complete JSONL audit log for compliance

## What It NEVER Does

- **NEVER** modifies original evidence files after ingest
- **NEVER** stores secrets, API keys, or credentials in manifests or logs
- **NEVER** accepts unsanitized paths from user input
- **NEVER** executes untrusted code or downloads remote scripts
- **NEVER** exfiltrates data to external services without explicit configuration
- **NEVER** bypasses channel allowlists or pairing requirements
- **NEVER** stores real personal data in example files

## Prerequisites

Before using this skill, ensure:

1. Plugin `@openclaw/evidence-vault` is installed and initialized
2. Vault storage directory is configured with appropriate permissions
3. Channel allowlist is configured for trusted sources only
4. Retention policies comply with your legal requirements

## Workflow

### Step 1: Receive Media

When media is received via any channel:

```
User sends: [image/video/document]
```

**Required Information:**
- File content (from attachment)
- Original filename
- Source channel (whatsapp, telegram, email, etc.)
- Sender identifier
- Message ID (if available)

### Step 2: Create or Select Case

```
IF user specifies existing caseId:
  USE that caseId
ELSE IF user requests new case:
  CREATE case with format: case-{YYYY}-{NNN}
  EXAMPLE: case-2026-001
ELSE:
  ASK user: "Should I create a new case or add to existing case [case-2026-XXX]?"
```

**Case ID Format:** `case-{year}-{sequence}`
- Must match pattern: `^case-[a-zA-Z0-9_-]+$`
- Examples: `case-2026-001`, `case-incident-alpha`, `case-legal-2026-q1`

### Step 3: Stage Original (Read-Only)

Before ingest:

1. **Save received file to temporary staging area**
2. **Calculate SHA-256 hash immediately**
3. **Record file size and MIME type**
4. **DO NOT modify the file**

```
# Staging directory structure
/tmp/evidence-staging/
├── {caseId}/
│   └── {timestamp}-{filename}
```

### Step 4: Extract Metadata

Extract metadata WITHOUT modifying original:

**For Images:**
- EXIF data (camera, GPS, timestamps)
- Dimensions
- Color profile

**For Videos:**
- Duration
- Codec information
- Resolution

**For Audio:**
- Duration
- Sample rate
- Codec

**For PDFs:**
- Page count
- Author (if embedded)
- Creation date

```
# Use Read tool or appropriate extraction commands
# NEVER write back to original file
```

### Step 5: Generate Derivatives (Optional)

Create derivative artifacts in SEPARATE folder:

```
derivatives/
├── thumbnails/
│   └── {evidenceId}-thumb.jpg
├── transcripts/
│   └── {evidenceId}-transcript.txt
└── previews/
    └── {evidenceId}-preview.pdf
```

**Derivative Types:**
- `thumbnail` - Reduced resolution image/video preview
- `transcript` - Speech-to-text for audio/video
- `preview` - PDF or text representation
- `ocr` - Extracted text from images

### Step 6: Ingest to Vault

Call the evidence.ingest tool:

```json
{
  "filePath": "/path/to/staged/file",
  "filename": "original-filename.jpg",
  "caseId": "case-2026-001",
  "channel": "whatsapp",
  "sender": "user@example.com",
  "messageId": "msg-abc123",
  "retentionDays": 2555,
  "metadata": {
    "exif": { ... },
    "extracted": { ... }
  }
}
```

**Response:**
```json
{
  "success": true,
  "evidenceId": "ev-abc123...",
  "sha256": "a1b2c3...",
  "vaultUrl": "file:///vault/cases/case-2026-001/originals/ev-abc123.jpg",
  "timestamp": "2026-02-17T10:30:00.000Z"
}
```

### Step 7: Update Manifest

The manifest is automatically updated by the ingest operation.

**Manifest Location:** `{vault}/cases/{caseId}/manifest.json`

**Manifest Contents:**
- Case metadata
- Evidence items with hashes
- Derivatives
- Chain of custody entries
- Retention policy

### Step 8: Return Receipt

Provide user with evidence receipt:

```
📋 EVIDENCE RECEIPT

Case ID: case-2026-001
Evidence ID: ev-abc123...
File: original-filename.jpg
SHA-256: a1b2c3d4e5f6...
Size: 1.2 MB
Received: 2026-02-17 10:30:00 UTC
Vault: file:///vault/cases/case-2026-001/originals/ev-abc123.jpg

✅ Chain of custody established
✅ Original preserved immutably
✅ Audit trail active
```

## Tool Reference

### evidence.ingest

Ingest a file into the evidence vault.

**Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| filePath | string | Yes | Path to the staged file |
| filename | string | Yes | Original filename |
| caseId | string | Yes | Case identifier |
| channel | string | No | Source channel |
| sender | string | No | Sender identifier |
| messageId | string | No | Message ID from source |
| retentionDays | number | No | Retention period |
| metadata | object | No | Additional metadata |

**Returns:** `{ evidenceId, sha256, vaultUrl, timestamp }`

### evidence.verify

Verify evidence integrity.

**Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| evidenceId | string | Yes | Evidence to verify |
| caseId | string | No | Limit search to case |

**Returns:** `{ verified, details: { originalIntact, hashMatch, lastVerifiedAt } }`

### evidence.manifest

Get case manifest.

**Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| caseId | string | Yes | Case identifier |

**Returns:** Complete case manifest with all items

### evidence.export

Export case as archive.

**Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| caseId | string | Yes | Case identifier |
| format | string | No | 'zip' or 'tar' (default: zip) |

**Returns:** `{ exportPath, sha256, size, itemCount }`

### evidence.access_log

Get audit trail.

**Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| caseId | string | Yes | Case identifier |
| limit | number | No | Max events (default: 100) |

**Returns:** `{ events: [ ... ], count }`

## SECURITY POSTURE

### Channel Allowlist Configuration

Configure which channels can submit evidence:

```yaml
# ~/.openclaw/openclaw.json
{
  "plugins": {
    "evidence-vault": {
      "channelAllowlist": ["whatsapp", "telegram", "email"],
      "channelDenylist": ["public-discord"],
      "requirePairing": true
    }
  }
}
```

### Pairing Requirements

For Direct Messages (DMs):
- **REQUIRE** pairing before accepting evidence
- **BLOCK** unpaired DMs by default
- **LOG** rejected ingestion attempts

For Group Channels:
- **VERIFY** channel is in allowlist
- **REJECT** evidence from untrusted channels
- **NEVER** auto-ingest from public channels

### Path Sanitization Rules

ALL paths are validated:

1. **No path traversal** - `../` sequences rejected
2. **No null bytes** - `\0` rejected
3. **No home directory** - `~/` rejected
4. **Canonicalization** - Paths resolved before validation
5. **Base path check** - Must be within vault directory

**Violations result in:** `E_PATH_TRAVERSAL` error + audit log entry

### Destructive Action Confirmation

Before any potentially destructive operation:

1. **EXPORT** - Confirm export destination
2. **RETENTION DELETE** - Require explicit confirmation (if enabled)
3. **LEGAL HOLD RELEASE** - Require explicit confirmation

**Confirmation format:**
```
⚠️ DESTRUCTIVE ACTION

You are about to: [describe action]
Case: [caseId]
Items affected: [count]

Type "CONFIRM" to proceed:
```

### Secrets Handling

**NEVER include in logs or manifests:**
- API keys
- Passwords
- Tokens
- Credit card numbers
- Email addresses (redacted)
- Phone numbers (redacted)
- SSN (redacted)

**Redaction is automatic** via regex patterns.

## Troubleshooting

### Error: E_PATH_TRAVERSAL

**Cause:** Filename or path contains disallowed characters

**Solution:**
- Filenames are automatically sanitized
- If error persists, check for unusual characters
- Original filename is preserved in manifest metadata

### Error: E_INVALID_MIME

**Cause:** File type not in allowed list

**Solution:**
- Check `allowedMimeTypes` configuration
- Add MIME type to allowlist if appropriate
- Verify file is not corrupted

### Error: E_SIZE_LIMIT

**Cause:** File exceeds maximum size

**Solution:**
- Check `maxFileSizeBytes` configuration
- Split large files if appropriate
- Compress before ingest (note in metadata)

### Error: E_CHANNEL_BLOCKED

**Cause:** Evidence from blocked or non-allowlisted channel

**Solution:**
- Verify channel in allowlist
- Check if pairing is required
- Review security configuration

### Error: E_HASH_MISMATCH

**Cause:** Evidence file modified after ingest

**Solution:**
- This indicates potential tampering
- Review access logs for case
- Escalate per incident response procedures

### Verification Fails

**Symptoms:** `verified: false` in verify response

**Diagnostic steps:**
1. Check if original file exists
2. Compare current hash with manifest hash
3. Review audit log for modifications
4. Check filesystem permissions

## Configuration Example

```yaml
# openclaw.yaml
plugins:
  evidence-vault:
    driver: filesystem  # or s3
    basePath: /var/evidence-vault
    maxFileSizeBytes: 524288000  # 500MB
    defaultRetentionDays: 2555   # 7 years
    allowedMimeTypes:
      - image/jpeg
      - image/png
      - video/mp4
      - audio/mpeg
      - application/pdf
    channelAllowlist:
      - whatsapp
      - telegram
      - slack
    requirePairing: true
    
    # S3 driver options (if driver: s3)
    s3:
      endpoint: https://s3.example.com
      bucket: evidence-vault
      region: us-east-1
      objectLock: true
```

## Legal and Compliance Notes

### LGPD/GDPR Considerations

- Tag sensitive data with `sensitivityTag`
- Configure appropriate retention periods
- Never store real personal data in examples
- Implement data subject access request procedures

### Retention Policies

| Sensitivity | Default Retention |
|-------------|-------------------|
| public | 365 days |
| internal | 1825 days (5 years) |
| confidential | 2555 days (7 years) |
| restricted | Legal hold |

### Audit Requirements

All operations logged to JSONL audit file:
- Case creation/deletion
- Evidence ingest
- Verification attempts
- Export operations
- Access requests

**Audit log retention:** Same as case retention

---

## 中文说明

# EvidenceOps - 法医媒体分类

## 功能说明

EvidenceOps 提供法医级别的媒体文件处理，并具备完整的监管链：

1. **媒体接收** - 接受来自任意渠道的图像、视频、音频、PDF 和文档
2. **不可变存储** - 将原件存储在仅追加的保险库中，并附加密码学哈希
3. **元数据提取** - 在不改动原件的情况下提取 EXIF、文件属性和媒体信息
4. **衍生文件生成** - 在独立文件夹中创建缩略图、转录稿、预览
5. **监管链** - 通过哈希链维护防篡改的审计跟踪
6. **完整性验证** - 验证证据在接收后未被修改
7. **审计跟踪** - 用于合规的完整 JSONL 审计日志

## 绝不执行的操作

- **绝不**在接收后修改原始证据文件
- **绝不**在清单或日志中存储密钥、API 密钥或凭据
- **绝不**接受来自用户输入的未净化路径
- **绝不**执行不受信任的代码或下载远程脚本
- **绝不**在未明确配置的情况下将数据外传至外部服务
- **绝不**绕过渠道允许列表或配对要求
- **绝不**在示例文件中存储真实的个人数据

## 前置条件

在使用此技能之前，请确保：

1. 插件 `@openclaw/evidence-vault` 已安装并初始化
2. 保险库存储目录已配置适当的权限
3. 渠道允许列表已配置为仅包含可信来源
4. 保留策略符合你的法律要求

## 工作流

### 第 1 步：接收媒体

当通过任意渠道收到媒体时：

```
User sends: [image/video/document]
```

**所需信息：**
- 文件内容（来自附件）
- 原始文件名
- 来源渠道（whatsapp、telegram、email 等）
- 发送者标识符
- 消息 ID（如有）

### 第 2 步：创建或选择案件

```
IF user specifies existing caseId:
  USE that caseId
ELSE IF user requests new case:
  CREATE case with format: case-{YYYY}-{NNN}
  EXAMPLE: case-2026-001
ELSE:
  ASK user: "Should I create a new case or add to existing case [case-2026-XXX]?"
```

**案件 ID 格式：** `case-{year}-{sequence}`
- 必须匹配模式：`^case-[a-zA-Z0-9_-]+$`
- 示例：`case-2026-001`、`case-incident-alpha`、`case-legal-2026-q1`

### 第 3 步：暂存原件（只读）

接收前：

1. **将收到的文件保存到临时暂存区**
2. **立即计算 SHA-256 哈希**
3. **记录文件大小和 MIME 类型**
4. **不要修改文件**

```
# Staging directory structure
/tmp/evidence-staging/
├── {caseId}/
│   └── {timestamp}-{filename}
```

### 第 4 步：提取元数据

在不修改原件的情况下提取元数据：

**对于图像：**
- EXIF 数据（相机、GPS、时间戳）
- 尺寸
- 色彩配置文件

**对于视频：**
- 时长
- 编解码器信息
- 分辨率

**对于音频：**
- 时长
- 采样率
- 编解码器

**对于 PDF：**
- 页数
- 作者（如已嵌入）
- 创建日期

```
# Use Read tool or appropriate extraction commands
# NEVER write back to original file
```

### 第 5 步：生成衍生文件（可选）

在独立文件夹中创建衍生工件：

```
derivatives/
├── thumbnails/
│   └── {evidenceId}-thumb.jpg
├── transcripts/
│   └── {evidenceId}-transcript.txt
└── previews/
    └── {evidenceId}-preview.pdf
```

**衍生文件类型：**
- `thumbnail` - 降低分辨率的图像/视频预览
- `transcript` - 音频/视频的语音转文字
- `preview` - PDF 或文本表示形式
- `ocr` - 从图像中提取的文本

### 第 6 步：接收入保险库

调用 evidence.ingest 工具：

```json
{
  "filePath": "/path/to/staged/file",
  "filename": "original-filename.jpg",
  "caseId": "case-2026-001",
  "channel": "whatsapp",
  "sender": "user@example.com",
  "messageId": "msg-abc123",
  "retentionDays": 2555,
  "metadata": {
    "exif": { ... },
    "extracted": { ... }
  }
}
```

**响应：**
```json
{
  "success": true,
  "evidenceId": "ev-abc123...",
  "sha256": "a1b2c3...",
  "vaultUrl": "file:///vault/cases/case-2026-001/originals/ev-abc123.jpg",
  "timestamp": "2026-02-17T10:30:00.000Z"
}
```

### 第 7 步：更新清单

清单由接收操作自动更新。

**清单位置：** `{vault}/cases/{caseId}/manifest.json`

**清单内容：**
- 案件元数据
- 带哈希的证据项
- 衍生文件
- 监管链条目
- 保留策略

### 第 8 步：返回回执

向用户提供证据回执：

```
📋 EVIDENCE RECEIPT

Case ID: case-2026-001
Evidence ID: ev-abc123...
File: original-filename.jpg
SHA-256: a1b2c3d4e5f6...
Size: 1.2 MB
Received: 2026-02-17 10:30:00 UTC
Vault: file:///vault/cases/case-2026-001/originals/ev-abc123.jpg

✅ Chain of custody established
✅ Original preserved immutably
✅ Audit trail active
```

## 工具参考

### evidence.ingest

将文件接收入证据保险库。

**参数：**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| filePath | string | Yes | 暂存文件的路径 |
| filename | string | Yes | 原始文件名 |
| caseId | string | Yes | 案件标识符 |
| channel | string | No | 来源渠道 |
| sender | string | No | 发送者标识符 |
| messageId | string | No | 来源的消息 ID |
| retentionDays | number | No | 保留期 |
| metadata | object | No | 附加元数据 |

**返回：** `{ evidenceId, sha256, vaultUrl, timestamp }`

### evidence.verify

验证证据完整性。

**参数：**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| evidenceId | string | Yes | 要验证的证据 |
| caseId | string | No | 将搜索范围限定到某案件 |

**返回：** `{ verified, details: { originalIntact, hashMatch, lastVerifiedAt } }`

### evidence.manifest

获取案件清单。

**参数：**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| caseId | string | Yes | 案件标识符 |

**返回：** 包含所有项目的完整案件清单

### evidence.export

将案件导出为归档文件。

**参数：**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| caseId | string | Yes | 案件标识符 |
| format | string | No | 'zip' 或 'tar'（默认：zip） |

**返回：** `{ exportPath, sha256, size, itemCount }`

### evidence.access_log

获取审计跟踪。

**参数：**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| caseId | string | Yes | 案件标识符 |
| limit | number | No | 最大事件数（默认：100） |

**返回：** `{ events: [ ... ], count }`

## 安全态势

### 渠道允许列表配置

配置哪些渠道可以提交证据：

```yaml
# ~/.openclaw/openclaw.json
{
  "plugins": {
    "evidence-vault": {
      "channelAllowlist": ["whatsapp", "telegram", "email"],
      "channelDenylist": ["public-discord"],
      "requirePairing": true
    }
  }
}
```

### 配对要求

对于私信（DM）：
- 在接受证据前**要求**配对
- 默认**阻止**未配对的私信
- **记录**被拒绝的接收尝试

对于群组渠道：
- **验证**渠道是否在允许列表中
- **拒绝**来自不可信渠道的证据
- **绝不**从公开渠道自动接收

### 路径净化规则

所有路径都会被验证：

1. **无路径遍历** - 拒绝 `../` 序列
2. **无空字节** - 拒绝 `\0`
3. **无家目录** - 拒绝 `~/`
4. **规范化** - 在验证前解析路径
5. **基础路径检查** - 必须在保险库目录内

**违规将导致：** `E_PATH_TRAVERSAL` 错误 + 审计日志条目

### 破坏性操作确认

在执行任何潜在破坏性操作之前：

1. **导出** - 确认导出目标
2. **保留删除** - 要求明确确认（如已启用）
3. **法律保留解除** - 要求明确确认

**确认格式：**
```
⚠️ DESTRUCTIVE ACTION

You are about to: [describe action]
Case: [caseId]
Items affected: [count]

Type "CONFIRM" to proceed:
```

### 密钥处理

**绝不在日志或清单中包含：**
- API 密钥
- 密码
- 令牌
- 信用卡号
- 电子邮件地址（脱敏）
- 电话号码（脱敏）
- 社保号（脱敏）

**脱敏通过正则表达式模式自动完成。**

## 故障排查

### 错误：E_PATH_TRAVERSAL

**原因：** 文件名或路径包含不允许的字符

**解决方案：**
- 文件名会自动净化
- 如果错误持续，检查是否有异常字符
- 原始文件名会保留在清单元数据中

### 错误：E_INVALID_MIME

**原因：** 文件类型不在允许列表中

**解决方案：**
- 检查 `allowedMimeTypes` 配置
- 如适当，将 MIME 类型加入允许列表
- 确认文件未损坏

### 错误：E_SIZE_LIMIT

**原因：** 文件超过最大大小

**解决方案：**
- 检查 `maxFileSizeBytes` 配置
- 如适当，拆分大文件
- 接收前压缩（在元数据中注明）

### 错误：E_CHANNEL_BLOCKED

**原因：** 证据来自被阻止或未列入允许列表的渠道

**解决方案：**
- 确认渠道在允许列表中
- 检查是否需要配对
- 审查安全配置

### 错误：E_HASH_MISMATCH

**原因：** 证据文件在接收后被修改

**解决方案：**
- 这表明可能存在篡改
- 审查该案件的访问日志
- 按事件响应流程升级处理

### 验证失败

**症状：** 验证响应中 `verified: false`

**诊断步骤：**
1. 检查原始文件是否存在
2. 将当前哈希与清单哈希进行比较
3. 审查审计日志中的修改记录
4. 检查文件系统权限

## 配置示例

```yaml
# openclaw.yaml
plugins:
  evidence-vault:
    driver: filesystem  # or s3
    basePath: /var/evidence-vault
    maxFileSizeBytes: 524288000  # 500MB
    defaultRetentionDays: 2555   # 7 years
    allowedMimeTypes:
      - image/jpeg
      - image/png
      - video/mp4
      - audio/mpeg
      - application/pdf
    channelAllowlist:
      - whatsapp
      - telegram
      - slack
    requirePairing: true
    
    # S3 driver options (if driver: s3)
    s3:
      endpoint: https://s3.example.com
      bucket: evidence-vault
      region: us-east-1
      objectLock: true
```

## 法律与合规说明

### LGPD/GDPR 考量

- 使用 `sensitivityTag` 标记敏感数据
- 配置适当的保留期
- 绝不在示例中存储真实的个人数据
- 实施数据主体访问请求流程

### 保留策略

| Sensitivity | Default Retention |
|-------------|-------------------|
| public | 365 天 |
| internal | 1825 天（5 年） |
| confidential | 2555 天（7 年） |
| restricted | 法律保留 |

### 审计要求

所有操作都会记录到 JSONL 审计文件：
- 案件创建/删除
- 证据接收
- 验证尝试
- 导出操作
- 访问请求

**审计日志保留：** 与案件保留期相同
