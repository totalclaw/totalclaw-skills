---
name: secret-scanner
description: 扫描文件、存储库和目录以查找泄露的机密 — API 密钥、令牌、密码、连接字符串、私钥和凭据。检测所有主要云提供商和服务中的 40 多种秘密模式。
description_en: "Scan files, repositories, and directories for leaked secrets — API keys, tokens, passwords, connection strings, private keys, and credentials. Detects more than 40 covert patterns across all major cloud providers and services."
description_ar: "فحص الملفات والمستودعات والأدلة بحثًا عن الأسرار المسربة — API المفاتيح والرموز المميزة وكلمات المرور وسلاسل الاتصال والمفاتيح الخاصة وبيانات الاعتماد. يكتشف أكثر من 40 نمطًا سريًا عبر جميع موفري الخدمات السحابية الرئيسيين والخدمات."
description_ms: "Imbas fail, repositori dan direktori untuk mencari rahsia yang bocor — kunci API, token, kata laluan, rentetan sambungan, kunci peribadi dan kelayakan. Kesan lebih 40 corak rahsia merentas semua pembekal awan dan perkhidmatan utama."
description_vi: "Quét tệp, kho lưu trữ và thư mục để tìm bí mật bị lộ — khóa API, token, mật khẩu, chuỗi kết nối, khóa riêng và thông tin xác thực. Phát hiện hơn 40 mẫu bí mật trên tất cả nhà cung cấp đám mây và dịch vụ chính."
version: 0.1.0
---

# Secret Scanner

Security skill that scans code, config files, and repos for accidentally leaked secrets and credentials.

## When to Use This Skill

Use this skill when the user:

- Asks to "check for leaked secrets" or "scan for API keys"
- Wants to audit a repo or folder before committing or publishing
- Says "are there any hardcoded passwords in this code?"
- Asks to "find credentials" or "check for exposed tokens"
- Wants pre-commit or pre-publish security checks
- Mentions concern about accidentally checking in secrets

## Capabilities

- Detect **40+ secret patterns** including:
  - AWS Access Keys, Secret Keys, Session Tokens
  - Azure Storage Keys, Connection Strings, SAS Tokens
  - GCP Service Account Keys, API Keys
  - GitHub / GitLab / Bitbucket Personal Access Tokens
  - OpenAI, Anthropic, Hugging Face API Keys
  - Slack Bot Tokens, Webhooks
  - Stripe, Twilio, SendGrid Keys
  - Database connection strings (MongoDB, PostgreSQL, MySQL, Redis)
  - SSH Private Keys, PEM/PFX Certificates
  - JWT Tokens, Bearer Tokens
  - Generic passwords in config files (password=, secret=, token=)
- Scan individual files, directories, or entire repos recursively
- Ignore binary files, node_modules, .git, and other non-relevant paths
- Output results as Markdown report or JSON
- Provide severity ratings (Critical, High, Medium, Low)
- Suggest remediation for each finding

## How to Scan

### Scan a directory
```bash
python secret_scanner.py /path/to/project
```

### Scan with JSON output
```bash
python secret_scanner.py /path/to/project --json
```

### Scan and save report
```bash
python secret_scanner.py /path/to/project --output report.md
```

### Within an Agent
```
"Scan this project for leaked secrets"
"Check if there are any API keys in the codebase"
"Run secret-scanner on the current directory"
"Find hardcoded passwords in my config files"
"Audit this repo before I push to GitHub"
```

## Secret Patterns Detected

### Cloud Provider Keys
| Provider | Secrets Detected |
|----------|-----------------|
| **AWS** | Access Key ID (`AKIA...`), Secret Access Key, Session Token |
| **Azure** | Storage Account Key, Connection String, SAS Token, Client Secret |
| **GCP** | API Key (`AIza...`), Service Account JSON, OAuth Client Secret |

### AI / LLM Keys
| Service | Pattern |
|---------|---------|
| **OpenAI** | `sk-` prefixed API keys |
| **Anthropic** | `sk-ant-` prefixed keys |
| **Hugging Face** | `hf_` prefixed tokens |
| **Cohere** | API keys in config |

### Developer Platforms
| Platform | Secrets Detected |
|----------|-----------------|
| **GitHub** | `ghp_`, `gho_`, `ghu_`, `ghs_`, `ghr_` tokens |
| **GitLab** | `glpat-` tokens |
| **Slack** | `xoxb-`, `xoxp-`, `xoxs-` tokens, webhook URLs |
| **Stripe** | `sk_live_`, `sk_test_`, `rk_live_` keys |
| **Twilio** | Account SID, Auth Token |
| **SendGrid** | `SG.` prefixed API keys |

### Databases & Infrastructure
| Type | Pattern |
|------|---------|
| **MongoDB** | `mongodb://` or `mongodb+srv://` with credentials |
| **PostgreSQL** | `postgresql://` with embedded password |
| **MySQL** | `mysql://` with embedded password |
| **Redis** | `redis://` with password |
| **SSH** | `-----BEGIN (RSA\|EC\|OPENSSH) PRIVATE KEY-----` |
| **Certificates** | PEM, PFX, P12 with embedded keys |

### Generic Patterns
| Pattern | Description |
|---------|-------------|
| **password=** | Hardcoded passwords in config/env files |
| **secret=** | Hardcoded secrets |
| **token=** | Hardcoded tokens |
| **Bearer** | Bearer tokens in code |
| **Basic Auth** | Base64-encoded basic auth headers |
| **JWT** | `eyJ` prefixed JWT tokens |
| **High Entropy** | Long random strings that look like secrets |

## Severity Levels

| Severity | Description | Examples |
|----------|-------------|----------|
| 🔴 **Critical** | Active production credentials | AWS Secret Key, Private Keys, DB passwords |
| 🟠 **High** | Service tokens with broad access | GitHub PAT, Slack Bot Token, Stripe Live Key |
| 🟡 **Medium** | Keys that may be test/dev | Test API keys, example tokens |
| 🟢 **Low** | Potential false positives | Generic password= in comments, placeholder values |

## Files Scanned

Scans these file types by default:
- Source code: `.py`, `.js`, `.ts`, `.java`, `.go`, `.rb`, `.php`, `.cs`, `.rs`
- Config: `.json`, `.yaml`, `.yml`, `.toml`, `.ini`, `.cfg`, `.conf`
- Environment: `.env`, `.env.local`, `.env.production`
- Shell: `.sh`, `.bash`, `.zsh`, `.ps1`
- Docs: `.md`, `.txt`
- Other: `Dockerfile`, `docker-compose.yml`, `Makefile`

## Ignored Paths

Automatically skips:
- `node_modules/`, `vendor/`, `venv/`, `.venv/`
- `.git/`, `.svn/`
- `__pycache__/`, `.pytest_cache/`
- Binary files, images, compiled outputs
- `package-lock.json`, `yarn.lock`

## Remediation Guidance

When secrets are found, the skill recommends:
1. **Rotate the secret immediately** — assume it's compromised
2. **Remove from code** — use environment variables or a secrets manager instead
3. **Add to .gitignore** — prevent `.env` and credential files from being committed
4. **Use git-filter-repo** — to remove secrets from git history
5. **Enable pre-commit hooks** — to catch secrets before they're committed

## Requirements
- Python 3.7+
- No additional dependencies (uses Python standard library)

## Entry Point
- **CLI:** `secret_scanner.py`

## Tags
#security #secrets #credentials #api-keys #tokens #passwords #scanner #audit #pre-commit #leak-detection #cloud #aws #azure #gcp #devops

---

## 中文说明

# 机密扫描器

一项安全技能，扫描代码、配置文件和仓库，查找意外泄露的机密和凭据。

## 何时使用本技能

当用户出现以下情况时使用本技能：

- 要求"检查泄露的机密"或"扫描 API 密钥"
- 希望在提交或发布前审计仓库或文件夹
- 说"这段代码里有硬编码的密码吗？"
- 要求"查找凭据"或"检查暴露的令牌"
- 希望进行提交前或发布前的安全检查
- 提到担心意外提交了机密

## 功能

- 检测 **40 多种机密模式**，包括：
  - AWS 访问密钥、密钥、会话令牌
  - Azure 存储密钥、连接字符串、SAS 令牌
  - GCP 服务账户密钥、API 密钥
  - GitHub / GitLab / Bitbucket 个人访问令牌
  - OpenAI、Anthropic、Hugging Face API 密钥
  - Slack Bot 令牌、Webhook
  - Stripe、Twilio、SendGrid 密钥
  - 数据库连接字符串（MongoDB、PostgreSQL、MySQL、Redis）
  - SSH 私钥、PEM/PFX 证书
  - JWT 令牌、Bearer 令牌
  - 配置文件中的通用密码（password=、secret=、token=）
- 扫描单个文件、目录或递归扫描整个仓库
- 忽略二进制文件、node_modules、.git 及其他无关路径
- 以 Markdown 报告或 JSON 形式输出结果
- 提供严重性等级（严重、高、中、低）
- 为每项发现提供修复建议

## 如何扫描

### 扫描目录
```bash
python secret_scanner.py /path/to/project
```

### 以 JSON 输出扫描
```bash
python secret_scanner.py /path/to/project --json
```

### 扫描并保存报告
```bash
python secret_scanner.py /path/to/project --output report.md
```

### 在代理内
```
"Scan this project for leaked secrets"
"Check if there are any API keys in the codebase"
"Run secret-scanner on the current directory"
"Find hardcoded passwords in my config files"
"Audit this repo before I push to GitHub"
```

## 检测的机密模式

### 云提供商密钥
| 提供商 | 检测的机密 |
|----------|-----------------|
| **AWS** | 访问密钥 ID（`AKIA...`）、私有访问密钥、会话令牌 |
| **Azure** | 存储账户密钥、连接字符串、SAS 令牌、客户端密钥 |
| **GCP** | API 密钥（`AIza...`）、服务账户 JSON、OAuth 客户端密钥 |

### AI / LLM 密钥
| 服务 | 模式 |
|---------|---------|
| **OpenAI** | `sk-` 前缀的 API 密钥 |
| **Anthropic** | `sk-ant-` 前缀的密钥 |
| **Hugging Face** | `hf_` 前缀的令牌 |
| **Cohere** | 配置中的 API 密钥 |

### 开发者平台
| 平台 | 检测的机密 |
|----------|-----------------|
| **GitHub** | `ghp_`、`gho_`、`ghu_`、`ghs_`、`ghr_` 令牌 |
| **GitLab** | `glpat-` 令牌 |
| **Slack** | `xoxb-`、`xoxp-`、`xoxs-` 令牌、webhook URL |
| **Stripe** | `sk_live_`、`sk_test_`、`rk_live_` 密钥 |
| **Twilio** | Account SID、Auth Token |
| **SendGrid** | `SG.` 前缀的 API 密钥 |

### 数据库与基础设施
| 类型 | 模式 |
|------|---------|
| **MongoDB** | 带凭据的 `mongodb://` 或 `mongodb+srv://` |
| **PostgreSQL** | 带嵌入密码的 `postgresql://` |
| **MySQL** | 带嵌入密码的 `mysql://` |
| **Redis** | 带密码的 `redis://` |
| **SSH** | `-----BEGIN (RSA\|EC\|OPENSSH) PRIVATE KEY-----` |
| **证书** | 带嵌入密钥的 PEM、PFX、P12 |

### 通用模式
| 模式 | 描述 |
|---------|-------------|
| **password=** | 配置/环境文件中的硬编码密码 |
| **secret=** | 硬编码的机密 |
| **token=** | 硬编码的令牌 |
| **Bearer** | 代码中的 Bearer 令牌 |
| **Basic Auth** | Base64 编码的基本认证头 |
| **JWT** | `eyJ` 前缀的 JWT 令牌 |
| **High Entropy** | 看起来像机密的长随机字符串 |

## 严重性级别

| 严重性 | 描述 | 示例 |
|----------|-------------|----------|
| 🔴 **严重** | 活动的生产凭据 | AWS 密钥、私钥、数据库密码 |
| 🟠 **高** | 具有广泛访问权限的服务令牌 | GitHub PAT、Slack Bot 令牌、Stripe Live 密钥 |
| 🟡 **中** | 可能是测试/开发的密钥 | 测试 API 密钥、示例令牌 |
| 🟢 **低** | 潜在的误报 | 注释中的通用 password=、占位符值 |

## 扫描的文件

默认扫描以下文件类型：
- 源代码：`.py`、`.js`、`.ts`、`.java`、`.go`、`.rb`、`.php`、`.cs`、`.rs`
- 配置：`.json`、`.yaml`、`.yml`、`.toml`、`.ini`、`.cfg`、`.conf`
- 环境：`.env`、`.env.local`、`.env.production`
- Shell：`.sh`、`.bash`、`.zsh`、`.ps1`
- 文档：`.md`、`.txt`
- 其他：`Dockerfile`、`docker-compose.yml`、`Makefile`

## 忽略的路径

自动跳过：
- `node_modules/`、`vendor/`、`venv/`、`.venv/`
- `.git/`、`.svn/`
- `__pycache__/`、`.pytest_cache/`
- 二进制文件、图像、编译输出
- `package-lock.json`、`yarn.lock`

## 修复指导

发现机密时，本技能会建议：
1. **立即轮换该机密** —— 假定它已被泄露
2. **从代码中移除** —— 改用环境变量或密钥管理器
3. **添加到 .gitignore** —— 防止 `.env` 和凭据文件被提交
4. **使用 git-filter-repo** —— 从 git 历史中移除机密
5. **启用预提交钩子** —— 在机密被提交前捕获它们

## 要求
- Python 3.7+
- 无需额外依赖（使用 Python 标准库）

## 入口点
- **CLI：** `secret_scanner.py`

## 标签
#security #secrets #credentials #api-keys #tokens #passwords #scanner #audit #pre-commit #leak-detection #cloud #aws #azure #gcp #devops
