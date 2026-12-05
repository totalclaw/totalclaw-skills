---
name: email-migration-toolkit
description: |
  适用于任何提供商到任何提供商的通用电子邮件迁移工具包。在 Yahoo、Zoho、ProtonMail、iCloud、本地 Exchange 或任何支持 IMAP 的电子邮件服务之间迁移时使用。涵盖决策树、备份/导出程序、IMAP 连接测试、故障排除和特定于提供商的配置。对于处理 Google/Microsoft 生态系统之外的各种电子邮件迁移的 IT 专业人员至关重要。
description_en: "Universal email migration toolkit for any provider to any provider. Use when migrating between Yahoo, Zoho, ProtonMail, iCloud, on-prem Exchange, or any email service that supports IMAP. Covers decision trees, backup/export procedures, IMAP connection testing, troubleshooting, and provider-specific configuration. Essential for IT professionals handling various email migrations outside the Google/Microsoft ecosystems."
description_ar: "مجموعة ترحيل بريد إلكتروني عامة من أي مزود إلى أي مزود. تُستخدم عند الترحيل بين Yahoo أو Zoho أو ProtonMail أو iCloud أو Exchange المحلي أو أي خدمة بريد تدعم IMAP. تشمل شجرة قرار، وإجراءات النسخ الاحتياطي/التصدير، واختبار اتصال IMAP، واستكشاف الأخطاء، والتكوين الخاص بكل مزود. ضرورية لمتخصصي تقنية المعلومات الذين يتعاملون مع ترحيلات بريد متنوعة خارج نظامي Google/Microsoft البيئيين."
description_ms: "Kit migrasi e-mel generik untuk mana-mana penyedia ke mana-mana penyedia. Gunakan semasa berhijrah antara Yahoo, Zoho, ProtonMail, iCloud, Exchange tempatan atau mana-mana perkhidmatan e-mel yang menyokong IMAP. Merangkumi pokok keputusan, prosedur sandaran/eksport, ujian sambungan IMAP, penyelesaian masalah dan konfigurasi khusus penyedia. Penting untuk profesional IT yang mengendalikan pelbagai migrasi e-mel di luar ekosistem Google/Microsoft."
description_vi: "Bộ công cụ di chuyển email phổ quát từ nhà cung cấp này sang nhà cung cấp khác. Dùng khi di chuyển giữa Yahoo, Zoho, ProtonMail, iCloud, Exchange cục bộ hoặc bất kỳ dịch vụ email nào hỗ trợ IMAP. Bao gồm cây quyết định, quy trình sao lưu/xuất, kiểm tra kết nối IMAP, khắc phục sự cố và cấu hình riêng cho từng nhà cung cấp. Thiết yếu cho chuyên viên IT xử lý các cuộc di chuyển email đa dạng ngoài hệ sinh thái Google/Microsoft."

---

# Universal Email Migration Toolkit

## Migration Decision Tree

Use this matrix to determine the best migration path:

| Source | Destination | Method | Complexity | Notes |
|--------|-------------|--------|-----------|-------|
| Yahoo Mail | Gmail | IMAP → Gmail Import | Easy | Use app passwords |
| Yahoo Mail | Outlook | IMAP → Outlook Desktop | Medium | Manual folder setup |
| Zoho Mail | Gmail | IMAP → Gmail Import | Easy | Supports IMAP natively |
| Zoho Mail | Outlook | Microsoft Migration | Medium | Use Zoho IMAP settings |
| ProtonMail | Gmail | Export → Import | Hard | Limited export options |
| ProtonMail | Outlook | Manual forwarding | Hard | No bulk export |
| iCloud Mail | Gmail | IMAP → Gmail Import | Easy | Requires app password |
| iCloud Mail | Outlook | IMAP → Outlook | Medium | Limited folder support |
| Any IMAP | Any IMAP | IMAP bridging | Medium | Universal solution |
| Exchange On-prem | Cloud | PST export/import | Hard | Requires Exchange admin |

## Universal IMAP Migration Process

For most provider-to-provider migrations:

### Step 1: Source Preparation
1. **Enable IMAP** on source account (if not enabled by default)
2. **Create app password** (Gmail, Yahoo, iCloud require this)
3. **Test connectivity** using the IMAP test script
4. **Estimate data size** using the mailbox size script
5. **Document folder structure** for mapping reference

### Step 2: Destination Setup
1. **Create target account** with sufficient storage
2. **Enable IMAP access** (for intermediary tools)
3. **Configure mail client** (Outlook, Thunderbird, or web import)
4. **Set up folder structure** matching source (if needed)
5. **Test inbound mail** to verify account is working

### Step 3: Migration Execution
Choose based on destination platform:

#### To Gmail (any source with IMAP)
1. Gmail → Settings → Accounts → Import mail and contacts
2. Enter source IMAP details from provider matrix
3. Choose import options (last 30 days vs. all mail)
4. Start import — Gmail handles the rest automatically

#### To Outlook/Microsoft 365
1. Outlook Desktop → Add Account → IMAP source
2. Set up both accounts in same Outlook profile
3. Drag and drop folders from source to destination
4. Alternative: Use Microsoft's import tools for bulk

#### IMAP-to-IMAP (Universal)
1. Use desktop client (Outlook, Thunderbird, Apple Mail)
2. Configure both accounts as IMAP
3. Copy folders between accounts via client
4. Monitor for errors and retry failed items

### Step 4: Validation
1. **Compare email counts** between source and destination
2. **Test key functionality** (send, receive, search)
3. **Verify contacts and calendar** if migrated
4. **Check folder structure** matches expectations
5. **Validate largest messages** and attachments

## Email Backup and Export

Before any migration, create backups:

### Source-Specific Export Methods

#### Gmail / Google Workspace
- **Method**: Google Takeout (takeout.google.com)
- **Format**: MBOX (Thunderbird compatible)
- **Includes**: Email, contacts, calendar
- **Time**: 2-48 hours depending on mailbox size

#### Outlook / Exchange
- **Method**: Export to PST file
- **Format**: PST (Outlook native)
- **Process**: File → Open & Export → Export to File
- **Limitation**: Desktop Outlook required

#### Yahoo Mail
- **Method**: IMAP download via email client
- **Format**: Various (depends on client)
- **Process**: Configure IMAP, sync all folders locally
- **Note**: No bulk export tool from Yahoo

#### Zoho Mail
- **Method**: IMAP export or Zoho's backup tool
- **Format**: MBOX or EML
- **Process**: Contact Zoho support for large mailboxes
- **Alternative**: IMAP sync to local client

#### iCloud Mail
- **Method**: IMAP download
- **Format**: Various (client dependent)
- **Process**: Configure IMAP with app password
- **Limitation**: No native export tool

#### ProtonMail
- **Method**: Individual email export only
- **Format**: EML files
- **Process**: Select emails individually, export
- **Note**: No bulk export due to encryption

See `references/backup-export.md` for detailed step-by-step procedures.

## Common Migration Challenges

| Challenge | Solution | Prevention |
|-----------|----------|------------|
| Authentication failures | Use app passwords, check 2FA settings | Test connectivity first |
| Size limitations | Split into batches, exclude large attachments | Check provider limits |
| Folder mapping issues | Document structure, plan manual creation | Map folders before migration |
| Missing emails | Check spam/junk, verify date ranges | Do incremental migration |
| Slow transfer speeds | Use multiple connections, off-peak hours | Plan adequate time |
| Character encoding | Ensure UTF-8 support in tools | Test with non-ASCII subjects |

## Provider-Specific Considerations

### Yahoo Mail
- **IMAP Limitations**: Free accounts have folder limits
- **Authentication**: Must use app passwords with 2FA
- **Best Practice**: Migrate during off-peak hours (night/weekend)

### Zoho Mail
- **IMAP Support**: Full IMAP access on all plans
- **Bulk Migration**: Zoho offers migration services for enterprise
- **API Access**: Available for custom migration tools

### ProtonMail
- **Major Limitation**: No IMAP access due to encryption
- **Workaround**: Export to Thunderbird, then migrate from Thunderbird
- **Enterprise**: ProtonMail Bridge available for paid plans

### iCloud Mail
- **Storage Limits**: 5GB free, consider upgrading temporarily
- **IMAP Quirks**: Some folders may not sync properly
- **Performance**: Slow IMAP response, plan extra time

### On-Premises Exchange
- **Admin Access**: Required for PST export/import
- **Network**: Consider bandwidth limitations
- **Legacy Versions**: Older Exchange may need PST conversion

## Troubleshooting Workflow

When migration fails or stalls:

1. **Check authentication** — Re-enter passwords, regenerate app passwords
2. **Verify IMAP settings** — Double-check server, port, SSL settings
3. **Test connectivity** — Run `scripts/imap-test.py` with exact settings
4. **Check quotas** — Verify destination has enough storage space
5. **Review logs** — Look for specific error messages in client logs
6. **Retry smaller batches** — Split large mailboxes into smaller chunks
7. **Contact support** — Provider-specific issues may need support tickets

See `references/troubleshooting.md` for comprehensive error resolution guide.

## Migration Best Practices

### Planning Phase
- **Inventory thoroughly** — Document all email accounts, sizes, special requirements
- **Test with pilot users** — Never migrate entire organization without testing
- **Communicate clearly** — Set expectations with users about timeline and downtime
- **Plan rollback** — Always have a way to revert if migration fails

### Execution Phase
- **Monitor actively** — Don't start migration and walk away
- **Validate incrementally** — Check each user/batch before proceeding
- **Keep logs** — Document what worked, what failed, and why
- **Stay flexible** — Be prepared to switch methods if primary approach fails

### Post-Migration
- **Validate data integrity** — Compare counts, spot-check important emails
- **Train users** — New interface, different features, updated mobile setup
- **Monitor performance** — Watch for issues in first 48-72 hours
- **Plan cleanup** — When to disable old accounts, how long to retain access

---

## 中文说明

# 通用电子邮件迁移工具包

## 迁移决策树

使用此矩阵确定最佳迁移路径：

| 源 | 目标 | 方法 | 复杂度 | 备注 |
|--------|-------------|--------|-----------|-------|
| Yahoo Mail | Gmail | IMAP → Gmail 导入 | 简单 | 使用应用专用密码 |
| Yahoo Mail | Outlook | IMAP → Outlook 桌面版 | 中等 | 手动设置文件夹 |
| Zoho Mail | Gmail | IMAP → Gmail 导入 | 简单 | 原生支持 IMAP |
| Zoho Mail | Outlook | Microsoft 迁移 | 中等 | 使用 Zoho IMAP 设置 |
| ProtonMail | Gmail | 导出 → 导入 | 困难 | 导出选项有限 |
| ProtonMail | Outlook | 手动转发 | 困难 | 无批量导出 |
| iCloud Mail | Gmail | IMAP → Gmail 导入 | 简单 | 需要应用专用密码 |
| iCloud Mail | Outlook | IMAP → Outlook | 中等 | 文件夹支持有限 |
| 任意 IMAP | 任意 IMAP | IMAP 桥接 | 中等 | 通用解决方案 |
| 本地 Exchange | 云端 | PST 导出/导入 | 困难 | 需要 Exchange 管理员 |

## 通用 IMAP 迁移流程

适用于大多数提供商到提供商的迁移：

### 步骤 1：源端准备
1. **在源账户上启用 IMAP**（如果未默认启用）
2. **创建应用专用密码**（Gmail、Yahoo、iCloud 需要此项）
3. **测试连接** 使用 IMAP 测试脚本
4. **估算数据大小** 使用邮箱大小脚本
5. **记录文件夹结构** 以供映射参考

### 步骤 2：目标端设置
1. **创建目标账户** 并具备足够的存储空间
2. **启用 IMAP 访问**（供中间工具使用）
3. **配置邮件客户端**（Outlook、Thunderbird 或网页导入）
4. **设置与源端匹配的文件夹结构**（如有需要）
5. **测试收件** 以验证账户正常工作

### 步骤 3：执行迁移
根据目标平台选择：

#### 迁移到 Gmail（任何支持 IMAP 的源）
1. Gmail → 设置 → 账户 → 导入邮件和联系人
2. 输入提供商矩阵中的源端 IMAP 详细信息
3. 选择导入选项（最近 30 天或全部邮件）
4. 开始导入——Gmail 会自动处理其余工作

#### 迁移到 Outlook/Microsoft 365
1. Outlook 桌面版 → 添加账户 → IMAP 源
2. 在同一 Outlook 配置文件中设置两个账户
3. 将文件夹从源端拖放到目标端
4. 替代方案：使用 Microsoft 的导入工具进行批量迁移

#### IMAP 到 IMAP（通用）
1. 使用桌面客户端（Outlook、Thunderbird、Apple Mail）
2. 将两个账户都配置为 IMAP
3. 通过客户端在账户之间复制文件夹
4. 监控错误并重试失败的项目

### 步骤 4：验证
1. **比较邮件数量** 源端与目标端之间
2. **测试关键功能**（发送、接收、搜索）
3. **验证联系人和日历**（如已迁移）
4. **检查文件夹结构** 是否符合预期
5. **验证最大的邮件** 和附件

## 邮件备份与导出

在任何迁移之前，先创建备份：

### 各源端的导出方法

#### Gmail / Google Workspace
- **方法**：Google Takeout（takeout.google.com）
- **格式**：MBOX（兼容 Thunderbird）
- **包含**：邮件、联系人、日历
- **耗时**：2-48 小时，取决于邮箱大小

#### Outlook / Exchange
- **方法**：导出为 PST 文件
- **格式**：PST（Outlook 原生）
- **流程**：文件 → 打开和导出 → 导出到文件
- **限制**：需要桌面版 Outlook

#### Yahoo Mail
- **方法**：通过邮件客户端进行 IMAP 下载
- **格式**：多种（取决于客户端）
- **流程**：配置 IMAP，将所有文件夹同步到本地
- **备注**：Yahoo 无批量导出工具

#### Zoho Mail
- **方法**：IMAP 导出或 Zoho 的备份工具
- **格式**：MBOX 或 EML
- **流程**：大邮箱请联系 Zoho 支持
- **替代方案**：IMAP 同步到本地客户端

#### iCloud Mail
- **方法**：IMAP 下载
- **格式**：多种（取决于客户端）
- **流程**：使用应用专用密码配置 IMAP
- **限制**：无原生导出工具

#### ProtonMail
- **方法**：仅支持逐封邮件导出
- **格式**：EML 文件
- **流程**：逐个选择邮件，导出
- **备注**：由于加密，无批量导出

详细的分步操作请参阅 `references/backup-export.md`。

## 常见迁移难题

| 难题 | 解决方案 | 预防措施 |
|-----------|----------|------------|
| 身份验证失败 | 使用应用专用密码，检查 2FA 设置 | 先测试连接 |
| 大小限制 | 分批处理，排除大附件 | 检查提供商限制 |
| 文件夹映射问题 | 记录结构，计划手动创建 | 迁移前先映射文件夹 |
| 邮件丢失 | 检查垃圾邮件，核对日期范围 | 进行增量迁移 |
| 传输速度慢 | 使用多个连接，错峰时段 | 预留充足时间 |
| 字符编码 | 确保工具支持 UTF-8 | 用非 ASCII 主题测试 |

## 各提供商的注意事项

### Yahoo Mail
- **IMAP 限制**：免费账户有文件夹数量限制
- **身份验证**：在 2FA 下必须使用应用专用密码
- **最佳实践**：在错峰时段（夜间/周末）进行迁移

### Zoho Mail
- **IMAP 支持**：所有套餐均提供完整 IMAP 访问
- **批量迁移**：Zoho 为企业提供迁移服务
- **API 访问**：可用于自定义迁移工具

### ProtonMail
- **主要限制**：由于加密，无 IMAP 访问
- **变通方法**：导出到 Thunderbird，然后从 Thunderbird 迁移
- **企业版**：付费套餐可使用 ProtonMail Bridge

### iCloud Mail
- **存储限制**：免费 5GB，可考虑临时升级
- **IMAP 怪异之处**：部分文件夹可能无法正常同步
- **性能**：IMAP 响应较慢，请预留额外时间

### 本地 Exchange
- **管理员访问权限**：PST 导出/导入所必需
- **网络**：注意带宽限制
- **旧版本**：较旧的 Exchange 可能需要进行 PST 转换

## 故障排除工作流

当迁移失败或停滞时：

1. **检查身份验证** —— 重新输入密码，重新生成应用专用密码
2. **核对 IMAP 设置** —— 仔细检查服务器、端口、SSL 设置
3. **测试连接** —— 使用确切的设置运行 `scripts/imap-test.py`
4. **检查配额** —— 确认目标端有足够的存储空间
5. **查看日志** —— 在客户端日志中查找具体的错误消息
6. **重试较小批次** —— 将大邮箱拆分为较小的块
7. **联系支持** —— 提供商特有的问题可能需要提交支持工单

全面的错误解决指南请参阅 `references/troubleshooting.md`。

## 迁移最佳实践

### 规划阶段
- **彻底盘点** —— 记录所有邮件账户、大小、特殊要求
- **用试点用户测试** —— 切勿在未测试的情况下迁移整个组织
- **清晰沟通** —— 就时间表和停机时间向用户设定预期
- **规划回滚** —— 始终保留迁移失败时的还原方式

### 执行阶段
- **主动监控** —— 不要启动迁移后就置之不理
- **增量验证** —— 在继续之前检查每个用户/批次
- **保留日志** —— 记录哪些有效、哪些失败及原因
- **保持灵活** —— 在主方案失败时做好切换方法的准备

### 迁移后
- **验证数据完整性** —— 比较数量，抽查重要邮件
- **培训用户** —— 新界面、不同功能、更新后的移动端设置
- **监控性能** —— 关注头 48-72 小时内的问题
- **规划清理** —— 何时停用旧账户，保留访问权限多久
