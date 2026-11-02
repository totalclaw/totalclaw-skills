# Health Management Skill

> Data-driven health tracking based on consensus from 10 best-selling health books

## Features

✅ **Three-Dimensional Diet Scoring**
- Greger's Daily Dozen (How Not to Die)
- Li's 5×5×5 Framework (Eat to Beat Disease)
- Consensus checklist from 10 health books

✅ **Food Defense System Analysis**
- Angiogenesis (blood vessel formation)
- Regeneration (stem cell activation)
- Microbiome (gut health)
- DNA Protection (epigenetics)
- Immunity (immune system support)

✅ **Multi-Language Support**
- Automatic language detection from user profile
- Supports Chinese (zh-CN), English (en), and more
- All outputs in user's preferred language

✅ **Timezone-Aware**
- User-configured timezone
- Correct date/time handling for all records

✅ **Automated Backup**
- GitHub repository backup
- Automatic backup after data changes
- Manual backup on request

## Security & Permissions

This skill follows the [ClawHub Security Framework](https://github.com/openclaw/openclaw/issues/10890).

### Declared Permissions

See [manifest.json](./manifest.json) for full permission declaration.

**Summary**:
- **Tools**: exec, read, write, web_search, web_fetch
- **Paths**: User health data directory, skill directory, backup directory
- **Scripts**: 6 shell scripts for backup, language, and timezone utilities
- **Network**: Tavily API for nutritional research
- **Capabilities**: filesystem, network

### Security Guarantees

✅ **Data Privacy**
- All data stored locally in `memory/health-users/{username}/`
- Each user's data isolated
- No cross-user access

✅ **No Exfiltration**
- Scripts only write to local files and user's own GitHub repo
- No third-party servers
- No telemetry

✅ **Transparency**
- All scripts are readable Bash code
- No obfuscation
- No binary executables

✅ **Least Privilege**
- Only requests necessary permissions
- No access to sensitive system paths
- Limited filesystem scope

For detailed permissions, see [PERMISSIONS.md](./PERMISSIONS.md).

## Installation

```bash
# Install via ClawHub
openclaw skills install health-management

# Or install from local
openclaw skills install /path/to/health-management
```

## Setup

### 1. Configure User Profile

The skill will guide you through first-time setup:

1. **Language Selection**: Choose your preferred language
2. **Timezone**: Set your timezone for accurate date/time handling
3. **GitHub Backup** (Optional): Configure automatic backup to your repository

### 2. API Keys (Optional)

For nutritional research features, configure Tavily API:

```bash
openclaw config set skills.tavily-search.apiKey YOUR_API_KEY
```

## Usage

### Record Diet

```
今天吃了：
- 早餐：燕麦粥、蓝莓、核桃
- 午餐：三文鱼、西兰花、糙米
- 晚餐：豆腐、菠菜、红薯
```

### View Analysis

```
分析一下这周的健康得分
```

### Backup Data

```
备份数据到GitHub
```

## Data Storage

All user data stored in:

```
~/.openclaw/workspace/memory/health-users/{username}/
├── profile.md          # User profile (language, timezone)
├── database.json       # Diet records and scores
├── reports/            # Weekly/monthly/yearly reports
│   ├── weekly/
│   ├── monthly/
│   └── yearly/
└── backup_config.json  # GitHub backup settings
```

## Development

### File Structure

```
health-management/
├── SKILL.md              # Main skill instructions
├── manifest.json         # Permission manifest
├── PERMISSIONS.md        # Permissions documentation
├── README.md             # This file
├── scripts/              # Shell scripts
│   ├── backup_health_data.sh
│   ├── check_git_config.sh
│   ├── configure_backup.sh
│   ├── manage_backup.sh
│   ├── language_utils.sh
│   └── timezone_utils.sh
├── references/           # Reference materials
├── assets/              # Static assets
└── templates/           # Report templates
```

### Contributing

1. Fork the repository
2. Create a feature branch
3. Make changes
4. Update documentation
5. Submit pull request

## License

MIT

## Author

**longerian**
- GitHub: [@longerian](https://github.com/longerian)
- ClawHub: [clawhub.ai/longerian](https://clawhub.ai/longerian)

## Support

- **Issues**: [GitHub Issues](https://github.com/longerian/health-management/issues)
- **Discord**: [OpenClaw Community](https://discord.gg/clawd)

## Changelog

### v1.0.0 (2026-03-15)

- Initial release
- Three-dimensional diet scoring
- Food defense system analysis
- Multi-language support
- Timezone handling
- GitHub backup integration
- Permission manifest for ClawHub security framework

---

**Security First**: This skill is designed with security and privacy as top priorities. All permissions are declared, all scripts are auditable, and user data stays local.

---

## 中文说明

# 健康管理技能

> 基于 10 本畅销健康书籍共识的数据驱动健康追踪

## 功能特性

✅ **三维饮食评分**
- Greger 的每日十二项（《救命饮食》）
- Li 的 5×5×5 框架（《吃出自愈力》）
- 来自 10 本健康书籍的共识检查清单

✅ **食物防御系统分析**
- 血管生成（血管形成）
- 再生（干细胞激活）
- 微生物组（肠道健康）
- DNA 保护（表观遗传学）
- 免疫力（免疫系统支持）

✅ **多语言支持**
- 从用户档案自动检测语言
- 支持中文（zh-CN）、英文（en）等
- 所有输出均使用用户的首选语言

✅ **时区感知**
- 用户配置的时区
- 对所有记录进行正确的日期/时间处理

✅ **自动备份**
- GitHub 仓库备份
- 数据更改后自动备份
- 按需手动备份

## 安全与权限

此技能遵循 [ClawHub 安全框架](https://github.com/openclaw/openclaw/issues/10890)。

### 已声明的权限

完整的权限声明请参见 [manifest.json](./manifest.json)。

**摘要**：
- **工具**：exec、read、write、web_search、web_fetch
- **路径**：用户健康数据目录、技能目录、备份目录
- **脚本**：6 个用于备份、语言和时区工具的 shell 脚本
- **网络**：用于营养研究的 Tavily API
- **能力**：文件系统、网络

### 安全保证

✅ **数据隐私**
- 所有数据本地存储于 `memory/health-users/{username}/`
- 每个用户的数据相互隔离
- 无跨用户访问

✅ **无数据外泄**
- 脚本仅写入本地文件和用户自己的 GitHub 仓库
- 无第三方服务器
- 无遥测

✅ **透明性**
- 所有脚本均为可读的 Bash 代码
- 无混淆
- 无二进制可执行文件

✅ **最小权限**
- 仅请求必要的权限
- 无敏感系统路径访问
- 文件系统范围受限

有关详细权限，请参见 [PERMISSIONS.md](./PERMISSIONS.md)。

## 安装

```bash
# Install via ClawHub
openclaw skills install health-management

# Or install from local
openclaw skills install /path/to/health-management
```

## 设置

### 1. 配置用户档案

该技能将引导你完成首次设置：

1. **语言选择**：选择你的首选语言
2. **时区**：设置你的时区以进行准确的日期/时间处理
3. **GitHub 备份**（可选）：配置自动备份到你的仓库

### 2. API 密钥（可选）

对于营养研究功能，配置 Tavily API：

```bash
openclaw config set skills.tavily-search.apiKey YOUR_API_KEY
```

## 用法

### 记录饮食

```
今天吃了：
- 早餐：燕麦粥、蓝莓、核桃
- 午餐：三文鱼、西兰花、糙米
- 晚餐：豆腐、菠菜、红薯
```

### 查看分析

```
分析一下这周的健康得分
```

### 备份数据

```
备份数据到GitHub
```

## 数据存储

所有用户数据存储于：

```
~/.openclaw/workspace/memory/health-users/{username}/
├── profile.md          # User profile (language, timezone)
├── database.json       # Diet records and scores
├── reports/            # Weekly/monthly/yearly reports
│   ├── weekly/
│   ├── monthly/
│   └── yearly/
└── backup_config.json  # GitHub backup settings
```

## 开发

### 文件结构

```
health-management/
├── SKILL.md              # Main skill instructions
├── manifest.json         # Permission manifest
├── PERMISSIONS.md        # Permissions documentation
├── README.md             # This file
├── scripts/              # Shell scripts
│   ├── backup_health_data.sh
│   ├── check_git_config.sh
│   ├── configure_backup.sh
│   ├── manage_backup.sh
│   ├── language_utils.sh
│   └── timezone_utils.sh
├── references/           # Reference materials
├── assets/              # Static assets
└── templates/           # Report templates
```

### 贡献

1. Fork 仓库
2. 创建功能分支
3. 进行更改
4. 更新文档
5. 提交拉取请求

## 许可证

MIT

## 作者

**longerian**
- GitHub: [@longerian](https://github.com/longerian)
- ClawHub: [clawhub.ai/longerian](https://clawhub.ai/longerian)

## 支持

- **问题**：[GitHub Issues](https://github.com/longerian/health-management/issues)
- **Discord**：[OpenClaw Community](https://discord.gg/clawd)

## 更新日志

### v1.0.0 (2026-03-15)

- 首次发布
- 三维饮食评分
- 食物防御系统分析
- 多语言支持
- 时区处理
- GitHub 备份集成
- 适用于 ClawHub 安全框架的权限清单

---

**安全优先**：此技能在设计时将安全和隐私作为首要优先事项。所有权限均已声明，所有脚本均可审计，用户数据保留在本地。
