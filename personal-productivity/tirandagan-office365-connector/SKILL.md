---
name: office365-connector
description: |
  Office 365 / Outlook 连接器，用于使用弹性 OAuth 身份验证的电子邮件（读/发送）、日历（读/写）和联系人（读/写）。现在提供多帐户支持！通过一项技能管理多个 Microsoft 365 身份。解决连接 Office 365 电子邮件、日历和联系人的困难。使用 Microsoft Graph API 和全面的 Azure 应用程序注册设置指南。非常适合从 OpenClaw 访问 Microsoft 365/Outlook 数据。
description_en: "Office 365 / Outlook connector for email (read/send), calendar (read/write), and contacts (read/write) using resilient OAuth authentication. Multi-account support now available! Manage multiple Microsoft 365 identities through one Skill. Solves the difficulty of connecting Office 365 email, calendar, and contacts. Uses Microsoft Graph API and a comprehensive Azure app registration setup guide. Ideal for accessing Microsoft 365/Outlook data from OpenClaw."
description_ar: "موصل Office 365 / Outlook للبريد الإلكتروني (قراءة/إرسال) والتقويم (قراءة/كتابة) وجهات الاتصال (قراءة/كتابة) باستخدام مصادقة OAuth المرنة. دعم متعدد الحسابات متاح الآن! إدارة هويات Microsoft 365 متعددة عبر مهارة واحدة. حل صعوبات الاتصال ببريد Office 365 الإلكتروني والتقويم وجهات الاتصال. باستخدام Microsoft Graph API ودليل شامل لإعداد تسجيل تطبيق Azure. مثالي للوصول إلى بيانات Microsoft 365/Outlook من OpenClaw."
description_ms: "Penyambung Office 365 / Outlook untuk e-mel (baca/hantar), kalendar (baca/tulis) dan kenalan (baca/tulis) menggunakan pengesahan identiti anjal OAuth. Kini menyokong berbilang akaun! Urus berbilang identiti Microsoft 365 melalui satu Kemahiran. Selesaikan kesukaran menyambung e-mel, kalendar dan kenalan Office 365. Gunakan Microsoft Graph API dan panduan pendaftaran aplikasi Azure yang menyeluruh Tetapan. Sangat sesuai untuk mengakses data Microsoft 365/Outlook dari OpenClaw."
description_vi: "Trình kết nối Office 365 / Outlook dùng cho email (đọc/gửi), lịch (đọc/ghi) và danh bạ (đọc/ghi) với xác thực danh tính linh hoạt OAuth. Hiện hỗ trợ nhiều tài khoản! Quản lý nhiều danh tính Microsoft 365 qua một Kỹ năng. Giải quyết khó khăn khi kết nối email, lịch và danh bạ Office 365. Sử dụng Microsoft Graph API và hướng dẫn đăng ký ứng dụng Azure toàn diện Cài đặt. Rất phù hợp để truy cập dữ liệu Microsoft 365/Outlook từ OpenClaw."

---

# Office 365 Connector (Multi-Account Enhanced)

## Overview

This skill provides resilient, production-ready connection to **Office 365 / Outlook** services including email, calendar, and contacts. **Now with multi-account support** (v2.0.0), you can manage multiple Microsoft 365 identities (work, personal, consulting, etc.) from a single skill installation.

It solves the common challenge of connecting to Office 365 from automation tools by providing OAuth authentication, automatic token refresh, per-account isolation, and comprehensive Azure App Registration setup guidance.

**Perfect for:**
- Managing multiple work identities across organizations
- Separating personal and professional email/calendar
- Accessing shared mailboxes and delegated calendars
- Consultants and freelancers working across multiple clients

**New in v2.0.0:** Multi-account support! See [MULTI-ACCOUNT.md](MULTI-ACCOUNT.md) for complete usage guide.

**Attribution:** Enhanced by **Matthew Gordon** ([matt@workandthrive.ai](mailto:matt@workandthrive.ai)) - See [CREDITS.md](CREDITS.md) for full attribution.

## What's New in v2.0.0

**Major Enhancements by Matthew Gordon:**

- ✨ **Multi-Account Management** - Handle multiple Microsoft 365 identities from one skill
- 🔐 **Per-Account Token Isolation** - Separate, secure token storage for each account
- 🔄 **Easy Account Switching** - Use `--account=name` flag across all operations
- ⚙️ **Default Account Selection** - Set your preferred account for convenience
- 📦 **Legacy Import Tool** - Migrate existing single-account setups seamlessly
- 🎯 **Account Management CLI** - Simple add/remove/list/default commands
- ✅ **Full Backward Compatibility** - Existing single-account setups work unchanged

See [CHANGELOG.md](CHANGELOG.md) for complete version history.

## Capabilities

### Email Operations
- Read emails (inbox, sent items, folders)
- Send emails (with attachments, HTML formatting)
- Search emails by sender, subject, date range
- Manage folders and move messages
- Mark as read/unread, flag messages
- Delete messages

### Calendar Operations
- Read calendar events
- Create/update/delete events
- Check availability
- Manage meeting invitations
- Support for recurring events
- Time zone handling

### Contact Operations
- Read contacts and contact folders
- Create/update/delete contacts
- Search contacts by name, email, company
- Manage contact groups
- Sync contact information

## Quick Start - Multi-Account

### Add Your First Account

```bash
cd skills/office365-connector

# Add account
node accounts.js add work <tenant-id> <client-id> <client-secret> you@work.com "Work account"

# Authenticate
node auth.js login --account=work
```

### Add More Accounts

```bash
# Add personal account
node accounts.js add personal <tenant> <client> <secret> you@outlook.com "Personal"

# Add consulting account
node accounts.js add consulting <tenant> <client> <secret> you@client.com "Consulting"

# Set default
node accounts.js default work

# List all accounts
node accounts.js list
```

### Use Your Accounts

```bash
# Check work calendar
node calendar.js today --account=work

# Read personal emails
node email.js recent 10 --account=personal

# Send from consulting account
node send-email.js send client@example.com "Subject" "Body" --account=consulting
```

### Migrate from Single-Account Setup

Already using v1.0.0? No problem!

```bash
# Import your existing setup
node accounts.js import-legacy

# Continue using without changes (environment variables still work)
# OR add additional accounts
node accounts.js add secondary <tenant> <client> <secret>
```

## Prerequisites

Before using this skill, you **must** complete the Azure App Registration setup to obtain:

1. **Tenant ID** - Your Azure AD tenant identifier
2. **Client ID** - Your application (client) ID
3. **Client Secret** - Your application secret value

**Setup time: ~10-15 minutes per account**

See [Setup Guide](references/setup-guide.md) for complete step-by-step instructions.

## Permission Validation

This skill requires the following **delegated permissions** (user consent required):

### Email Permissions
- `Mail.Read` - Read user email
- `Mail.ReadWrite` - Read and write access to user email
- `Mail.Send` - Send email as the user

### Calendar Permissions
- `Calendars.Read` - Read user calendars
- `Calendars.ReadWrite` - Read and write access to user calendars

### Contact Permissions
- `Contacts.Read` - Read user contacts
- `Contacts.ReadWrite` - Read and write access to user contacts

### Profile Permissions (required for authentication)
- `User.Read` - Sign in and read user profile
- `offline_access` - Maintain access to data (refresh tokens)

**IMPORTANT:** Before proceeding with setup, confirm that you understand and approve these permissions. Each permission grants specific access to your Microsoft 365 data.

See [Permissions Reference](references/permissions.md) for detailed information about what each permission allows.

## Configuration

### Multi-Account Configuration (v2.0.0+)

Accounts are stored in `~/.openclaw/auth/office365-accounts.json` with tokens in `~/.openclaw/auth/office365/`.

Use the `accounts.js` CLI to manage:

```bash
node accounts.js list                # List all accounts
node accounts.js add <name> ...      # Add account
node accounts.js remove <name>       # Remove account
node accounts.js default <name>      # Set default
```

### Legacy Single-Account (Backward Compatible)

Environment variables still work for single-account use:

```bash
export AZURE_TENANT_ID="your-tenant-id"
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
```

Or in OpenClaw config:

```json
{
  "env": {
    "vars": {
      "AZURE_TENANT_ID": "your-tenant-id",
      "AZURE_CLIENT_ID": "your-client-id",
      "AZURE_CLIENT_SECRET": "your-client-secret"
    }
  }
}
```

## Authentication Flow

This skill uses **OAuth 2.0 Device Code Flow** for resilient authentication:

1. Request device code from Microsoft
2. Display user code and verification URL
3. User visits URL and enters code
4. Poll for token completion
5. Store access + refresh tokens (per-account)
6. Automatically refresh tokens when expired

**Token storage:** Tokens are securely stored in `~/.openclaw/auth/office365/<account-name>.json` with mode 0600 (owner read/write only).

## Usage Examples

### Multi-Account Email Operations

```bash
# Read from default account
node email.js recent 10

# Read from specific account
node email.js recent 10 --account=work

# Search in consulting account
node email.js search "proposal" --account=consulting

# Send from appropriate identity
node send-email.js send client@example.com "Update" "..." --account=consulting
```

### Multi-Account Calendar Operations

```bash
# Check work calendar
node calendar.js today --account=work

# Check personal calendar
node calendar.js week --account=personal
```

### Account Management

```bash
# List all configured accounts
node accounts.js list

# Check authentication status
node auth.js status --account=work

# Re-authenticate if needed
node auth.js login --account=work
```

## Real-World Use Cases

### Multiple Work Identities

Perfect when working across multiple organizations:

```bash
# Morning: Check all calendars
node calendar.js today --account=work
node calendar.js today --account=consulting
node calendar.js today --account=startup

# Process emails by identity
node email.js recent --account=work
node email.js recent --account=consulting

# Send from appropriate account
node send-email.js send client@bigcorp.com "Proposal" "..." --account=work
```

### Personal + Professional Separation

```bash
# Work hours: Work account
node calendar.js today --account=work
node email.js recent --account=work

# After hours: Personal account
node email.js recent --account=personal
```

## Error Handling

The skill includes robust error handling for:

- **Token expiration** - Automatic refresh with exponential backoff
- **Rate limiting** - Retry logic with appropriate delays
- **Network errors** - Connection timeout handling
- **Permission errors** - Clear messages about missing scopes
- **API errors** - Detailed error messages from Microsoft Graph
- **Account not found** - Helpful error messages with suggestions

## Rate Limits

Microsoft Graph API has rate limits:

- **Per-app limit**: 130,000 requests per hour
- **Per-user limit**: Variable based on workload
- **Throttling**: 429 status code triggers automatic retry

The skill automatically handles throttling with exponential backoff.

## Security Considerations

1. **Token Security**: Tokens stored with restricted file permissions (0600)
2. **Per-Account Isolation**: Each account has separate token storage
3. **Scope Limitation**: Request only the minimum required permissions
4. **Refresh Tokens**: Rotated automatically, old tokens invalidated
5. **Client Secret**: Never logged or exposed; stored with mode 0600
6. **Multi-tenant**: This setup is single-tenant (your organization only)

## Troubleshooting

### Multi-Account Issues

**"No account specified and no default account set"**
```bash
# Set a default account
node accounts.js default work

# Or always specify --account=
node calendar.js today --account=work
```

**"Account not found"**
```bash
# List available accounts
node accounts.js list

# Add the missing account
node accounts.js add <name> <tenant> <client> <secret>
```

**Authentication expired**
```bash
# Check status
node auth.js status --account=work

# Re-authenticate
node auth.js login --account=work
```

### Common Issues

**"AADSTS700016: Application not found in directory"**
- Verify Tenant ID matches your Azure AD tenant
- Ensure app registration wasn't deleted

**"AADSTS65001: User did not consent"**
- Complete the device code flow authentication
- Check Admin Consent if required by organization

**"AADSTS700082: Expired refresh token"**
- Re-authenticate using device code flow
- Check token storage file permissions

**"403 Forbidden"**
- Verify API permissions are granted in Azure
- Check if admin consent is required

See [Setup Guide](references/setup-guide.md) and [MULTI-ACCOUNT.md](MULTI-ACCOUNT.md) for detailed troubleshooting.

## Limitations

- **Attachment size**: Max 4MB per attachment (API limit)
- **Email recipients**: Max 500 recipients per email
- **Calendar events**: Limited to 1,095 days in the future
- **Batch operations**: Max 20 requests per batch

## Command Reference

### Account Management
```bash
node accounts.js list                           # List all accounts
node accounts.js add <name> <tenant> <client> <secret> [email] [desc]
node accounts.js remove <name>                  # Remove account
node accounts.js default <name>                 # Set default
node accounts.js import-legacy                  # Import v1.0.0 setup
```

### Authentication
```bash
node auth.js login [--account=name]            # Authenticate
node auth.js status [--account=name]           # Check status
node auth.js token [--account=name]            # Get access token
```

### Email
```bash
node email.js recent [count] [--account=name]
node email.js search "query" [--account=name]
node email.js from email@domain [--account=name]
node email.js read <id> [--account=name]
```

### Calendar
```bash
node calendar.js today [--account=name]
node calendar.js week [--account=name]
```

### Send & Manage
```bash
node send-email.js send <to> <subject> <body> [--account=name]
node send-email.js reply <message-id> <body> [--account=name]
node cancel-event.js <event-id> [comment] [--account=name]
```

## Resources

### Documentation Files

- [MULTI-ACCOUNT.md](MULTI-ACCOUNT.md) - Complete multi-account usage guide
- [CHANGELOG.md](CHANGELOG.md) - Version history and changes
- [CREDITS.md](CREDITS.md) - Attribution and acknowledgments
- [references/setup-guide.md](references/setup-guide.md) - Azure App Registration walkthrough
- [references/permissions.md](references/permissions.md) - Security and permissions reference

### Microsoft Resources

- **Microsoft Graph API Documentation**: https://learn.microsoft.com/en-us/graph/api/overview
- **Delegated vs Application Permissions**: https://learn.microsoft.com/en-us/graph/auth/auth-concepts
- **Rate Limiting**: https://learn.microsoft.com/en-us/graph/throttling

## Credits

**Original Skill:** office365-connector v1.0.0 from ClawHub Community

**Multi-Account Enhancement (v2.0.0):** Matthew Gordon ([matt@workandthrive.ai](mailto:matt@workandthrive.ai))

Thank you to Matthew Gordon for contributing the multi-account enhancement that makes this skill significantly more useful for consultants, freelancers, and anyone managing multiple work identities!

See [CREDITS.md](CREDITS.md) for complete attribution.

## License

Maintains compatibility with the original skill's licensing. See [CREDITS.md](CREDITS.md) for details.

---

## 中文说明

# Office 365 Connector (Multi-Account Enhanced)

## 概述

本技能为 **Office 365 / Outlook** 服务（包括电子邮件、日历和联系人）提供有弹性的、生产就绪的连接。**现已支持多账户**（v2.0.0），你可以从单次技能安装中管理多个 Microsoft 365 身份（工作、个人、咨询等）。

它通过提供 OAuth 身份验证、自动令牌刷新、按账户隔离以及全面的 Azure 应用注册设置指南，解决了从自动化工具连接 Office 365 这一常见难题。

**非常适合：**
- 跨组织管理多个工作身份
- 分离个人与专业的电子邮件/日历
- 访问共享邮箱和委派日历
- 跨多个客户工作的顾问和自由职业者

**v2.0.0 新增：** 多账户支持！完整使用指南参见 [MULTI-ACCOUNT.md](MULTI-ACCOUNT.md)。

**致谢：** 由 **Matthew Gordon**（[matt@workandthrive.ai](mailto:matt@workandthrive.ai)）增强 —— 完整致谢参见 [CREDITS.md](CREDITS.md)。

## v2.0.0 新增内容

**Matthew Gordon 的主要增强：**

- ✨ **多账户管理** - 从一个技能处理多个 Microsoft 365 身份
- 🔐 **按账户令牌隔离** - 为每个账户提供独立、安全的令牌存储
- 🔄 **轻松切换账户** - 在所有操作中使用 `--account=name` 标志
- ⚙️ **默认账户选择** - 设置你偏好的账户以方便使用
- 📦 **旧版导入工具** - 无缝迁移现有的单账户设置
- 🎯 **账户管理 CLI** - 简单的添加/删除/列出/默认命令
- ✅ **完全向后兼容** - 现有的单账户设置无需更改即可工作

完整的版本历史参见 [CHANGELOG.md](CHANGELOG.md)。

## 能力

### 电子邮件操作
- 读取电子邮件（收件箱、已发送、文件夹）
- 发送电子邮件（带附件、HTML 格式）
- 按发件人、主题、日期范围搜索电子邮件
- 管理文件夹并移动邮件
- 标记为已读/未读、标记邮件
- 删除邮件

### 日历操作
- 读取日历事件
- 创建/更新/删除事件
- 检查可用时间
- 管理会议邀请
- 支持周期性事件
- 时区处理

### 联系人操作
- 读取联系人和联系人文件夹
- 创建/更新/删除联系人
- 按姓名、电子邮件、公司搜索联系人
- 管理联系人组
- 同步联系人信息

## 快速开始 - 多账户

### 添加你的第一个账户

```bash
cd skills/office365-connector

# Add account
node accounts.js add work <tenant-id> <client-id> <client-secret> you@work.com "Work account"

# Authenticate
node auth.js login --account=work
```

### 添加更多账户

```bash
# Add personal account
node accounts.js add personal <tenant> <client> <secret> you@outlook.com "Personal"

# Add consulting account
node accounts.js add consulting <tenant> <client> <secret> you@client.com "Consulting"

# Set default
node accounts.js default work

# List all accounts
node accounts.js list
```

### 使用你的账户

```bash
# Check work calendar
node calendar.js today --account=work

# Read personal emails
node email.js recent 10 --account=personal

# Send from consulting account
node send-email.js send client@example.com "Subject" "Body" --account=consulting
```

### 从单账户设置迁移

已经在使用 v1.0.0？没问题！

```bash
# Import your existing setup
node accounts.js import-legacy

# Continue using without changes (environment variables still work)
# OR add additional accounts
node accounts.js add secondary <tenant> <client> <secret>
```

## 前置条件

在使用本技能之前，你**必须**完成 Azure 应用注册设置以获取：

1. **Tenant ID** - 你的 Azure AD 租户标识符
2. **Client ID** - 你的应用程序（客户端）ID
3. **Client Secret** - 你的应用程序密钥值

**设置时间：每个账户约 10-15 分钟**

完整的分步说明参见 [Setup Guide](references/setup-guide.md)。

## 权限验证

本技能需要以下**委派权限**（需要用户同意）：

### 电子邮件权限
- `Mail.Read` - 读取用户电子邮件
- `Mail.ReadWrite` - 对用户电子邮件的读写访问
- `Mail.Send` - 以用户身份发送电子邮件

### 日历权限
- `Calendars.Read` - 读取用户日历
- `Calendars.ReadWrite` - 对用户日历的读写访问

### 联系人权限
- `Contacts.Read` - 读取用户联系人
- `Contacts.ReadWrite` - 对用户联系人的读写访问

### 配置文件权限（身份验证所需）
- `User.Read` - 登录并读取用户配置文件
- `offline_access` - 维持对数据的访问（刷新令牌）

**重要：** 在继续设置之前，请确认你理解并批准这些权限。每项权限都授予对你的 Microsoft 365 数据的特定访问权。

关于每项权限允许什么的详细信息，参见 [Permissions Reference](references/permissions.md)。

## 配置

### 多账户配置（v2.0.0+）

账户存储在 `~/.openclaw/auth/office365-accounts.json`，令牌存储在 `~/.openclaw/auth/office365/`。

使用 `accounts.js` CLI 进行管理：

```bash
node accounts.js list                # List all accounts
node accounts.js add <name> ...      # Add account
node accounts.js remove <name>       # Remove account
node accounts.js default <name>      # Set default
```

### 旧版单账户（向后兼容）

环境变量仍可用于单账户使用：

```bash
export AZURE_TENANT_ID="your-tenant-id"
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
```

或在 OpenClaw 配置中：

```json
{
  "env": {
    "vars": {
      "AZURE_TENANT_ID": "your-tenant-id",
      "AZURE_CLIENT_ID": "your-client-id",
      "AZURE_CLIENT_SECRET": "your-client-secret"
    }
  }
}
```

## 身份验证流程

本技能使用 **OAuth 2.0 设备代码流** 进行有弹性的身份验证：

1. 向 Microsoft 请求设备代码
2. 显示用户代码和验证 URL
3. 用户访问 URL 并输入代码
4. 轮询令牌完成情况
5. 存储访问 + 刷新令牌（按账户）
6. 令牌过期时自动刷新

**令牌存储：** 令牌安全存储于 `~/.openclaw/auth/office365/<account-name>.json`，权限模式为 0600（仅所有者可读/写）。

## 使用示例

### 多账户电子邮件操作

```bash
# Read from default account
node email.js recent 10

# Read from specific account
node email.js recent 10 --account=work

# Search in consulting account
node email.js search "proposal" --account=consulting

# Send from appropriate identity
node send-email.js send client@example.com "Update" "..." --account=consulting
```

### 多账户日历操作

```bash
# Check work calendar
node calendar.js today --account=work

# Check personal calendar
node calendar.js week --account=personal
```

### 账户管理

```bash
# List all configured accounts
node accounts.js list

# Check authentication status
node auth.js status --account=work

# Re-authenticate if needed
node auth.js login --account=work
```

## 实际用例

### 多个工作身份

跨多个组织工作时非常完美：

```bash
# Morning: Check all calendars
node calendar.js today --account=work
node calendar.js today --account=consulting
node calendar.js today --account=startup

# Process emails by identity
node email.js recent --account=work
node email.js recent --account=consulting

# Send from appropriate account
node send-email.js send client@bigcorp.com "Proposal" "..." --account=work
```

### 个人 + 专业分离

```bash
# Work hours: Work account
node calendar.js today --account=work
node email.js recent --account=work

# After hours: Personal account
node email.js recent --account=personal
```

## 错误处理

本技能包含针对以下情况的健壮错误处理：

- **令牌过期** - 带指数退避的自动刷新
- **速率限制** - 带适当延迟的重试逻辑
- **网络错误** - 连接超时处理
- **权限错误** - 关于缺失作用域的清晰消息
- **API 错误** - 来自 Microsoft Graph 的详细错误消息
- **账户未找到** - 带建议的有用错误消息

## 速率限制

Microsoft Graph API 有速率限制：

- **每应用限制**：每小时 130,000 个请求
- **每用户限制**：根据工作负载而变化
- **限流**：429 状态码触发自动重试

本技能会以指数退避自动处理限流。

## 安全考量

1. **令牌安全**：令牌以受限文件权限（0600）存储
2. **按账户隔离**：每个账户有独立的令牌存储
3. **作用域限制**：仅请求所需的最小权限
4. **刷新令牌**：自动轮换，旧令牌失效
5. **客户端密钥**：从不记录或暴露；以模式 0600 存储
6. **多租户**：此设置为单租户（仅你的组织）

## 故障排查

### 多账户问题

**"No account specified and no default account set"**
```bash
# Set a default account
node accounts.js default work

# Or always specify --account=
node calendar.js today --account=work
```

**"Account not found"**
```bash
# List available accounts
node accounts.js list

# Add the missing account
node accounts.js add <name> <tenant> <client> <secret>
```

**身份验证已过期**
```bash
# Check status
node auth.js status --account=work

# Re-authenticate
node auth.js login --account=work
```

### 常见问题

**"AADSTS700016: Application not found in directory"**
- 验证 Tenant ID 是否匹配你的 Azure AD 租户
- 确保应用注册未被删除

**"AADSTS65001: User did not consent"**
- 完成设备代码流身份验证
- 如果组织要求，检查管理员同意

**"AADSTS700082: Expired refresh token"**
- 使用设备代码流重新进行身份验证
- 检查令牌存储文件权限

**"403 Forbidden"**
- 验证 API 权限已在 Azure 中授予
- 检查是否需要管理员同意

详细的故障排查参见 [Setup Guide](references/setup-guide.md) 和 [MULTI-ACCOUNT.md](MULTI-ACCOUNT.md)。

## 限制

- **附件大小**：每个附件最大 4MB（API 限制）
- **电子邮件收件人**：每封电子邮件最多 500 个收件人
- **日历事件**：限于未来 1,095 天内
- **批量操作**：每批最多 20 个请求

## 命令参考

### 账户管理
```bash
node accounts.js list                           # List all accounts
node accounts.js add <name> <tenant> <client> <secret> [email] [desc]
node accounts.js remove <name>                  # Remove account
node accounts.js default <name>                 # Set default
node accounts.js import-legacy                  # Import v1.0.0 setup
```

### 身份验证
```bash
node auth.js login [--account=name]            # Authenticate
node auth.js status [--account=name]           # Check status
node auth.js token [--account=name]            # Get access token
```

### 电子邮件
```bash
node email.js recent [count] [--account=name]
node email.js search "query" [--account=name]
node email.js from email@domain [--account=name]
node email.js read <id> [--account=name]
```

### 日历
```bash
node calendar.js today [--account=name]
node calendar.js week [--account=name]
```

### 发送与管理
```bash
node send-email.js send <to> <subject> <body> [--account=name]
node send-email.js reply <message-id> <body> [--account=name]
node cancel-event.js <event-id> [comment] [--account=name]
```

## 资源

### 文档文件

- [MULTI-ACCOUNT.md](MULTI-ACCOUNT.md) - 完整的多账户使用指南
- [CHANGELOG.md](CHANGELOG.md) - 版本历史与变更
- [CREDITS.md](CREDITS.md) - 致谢与鸣谢
- [references/setup-guide.md](references/setup-guide.md) - Azure 应用注册操作指引
- [references/permissions.md](references/permissions.md) - 安全与权限参考

### Microsoft 资源

- **Microsoft Graph API 文档**：https://learn.microsoft.com/en-us/graph/api/overview
- **委派权限 vs 应用程序权限**：https://learn.microsoft.com/en-us/graph/auth/auth-concepts
- **速率限制**：https://learn.microsoft.com/en-us/graph/throttling

## 致谢

**原始技能：** 来自 ClawHub 社区的 office365-connector v1.0.0

**多账户增强（v2.0.0）：** Matthew Gordon（[matt@workandthrive.ai](mailto:matt@workandthrive.ai)）

感谢 Matthew Gordon 贡献了多账户增强，使本技能对顾问、自由职业者以及任何管理多个工作身份的人都更加有用！

完整致谢参见 [CREDITS.md](CREDITS.md)。

## 许可

与原始技能的许可保持兼容。详情参见 [CREDITS.md](CREDITS.md)。
