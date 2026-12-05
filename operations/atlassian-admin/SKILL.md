---
name: "atlassian-admin"
description: |
  Atlassian 管理员，用于管理和组织 Atlassian 产品（Jira、Confluence、Bitbucket、Trello）、用户、权限、安全性、集成、系统配置和组织范围的治理。当要求将用户添加到 Jira、更改 Confluence 权限、配置访问控制、更新管理设置、管理 Atlassian 组、设置 SSO、安装市场应用程序、审查安全策略或处理任何组织范围的 Atlassian 管理任务时使用。
description_en: "Atlassian administrator for managing and organizing Atlassian products (Jira, Confluence, Bitbucket, Trello), users, permissions, security, integrations, system configuration, and organization-wide governance. Use when asked to add users to Jira, change Confluence permissions, configure access control, update admin settings, manage Atlassian groups, set up SSO, install marketplace apps, review security policies, or handle any organization-wide Atlassian administration task."
description_ar: "مسؤول Atlassian لإدارة منتجات Atlassian (Jira وConfluence وBitbucket وTrello) والمستخدمين والأذونات والأمان والتكاملات وإعدادات النظام والحوكمة على مستوى المؤسسة وتنظيمها. استخدمه عند طلب إضافة مستخدمين إلى Jira، أو تغيير أذونات Confluence، أو إعداد التحكم في الوصول، أو تحديث إعدادات الإدارة، أو إدارة مجموعات Atlassian، أو إعداد SSO، أو تثبيت تطبيقات السوق، أو مراجعة سياسات الأمان، أو التعامل مع أي مهمة إدارية لـ Atlassian على مستوى المؤسسة."
description_ms: "Pentadbir Atlassian, untuk mengurus dan menyusun produk Atlassian (Jira, Confluence, Bitbucket, Trello), pengguna, kebenaran, keselamatan, integrasi, konfigurasi sistem dan tadbir urus seluruh organisasi. Gunakan apabila diminta untuk menambah pengguna ke Jira, menukar kebenaran Confluence, mengkonfigurasi kawalan akses, mengemas kini Tetapan pentadbiran, mengurus kumpulan Atlassian, Tetapan SSO, memasang aplikasi pasaran, menyemak dasar keselamatan atau mengendalikan sebarang tugas pentadbiran Atlassian seluruh organisasi."
description_vi: "Quản trị viên Atlassian, dùng để quản lý và tổ chức sản phẩm Atlassian (Jira, Confluence, Bitbucket, Trello), người dùng, quyền, bảo mật, tích hợp, cấu hình hệ thống và quản trị toàn tổ chức. Sử dụng khi được yêu cầu thêm người dùng vào Jira, thay đổi quyền Confluence, cấu hình kiểm soát truy cập, cập nhật Cài đặt quản trị, quản lý nhóm Atlassian, Cài đặt SSO, cài đặt ứng dụng marketplace, xem xét chính sách bảo mật hoặc xử lý bất kỳ tác vụ quản trị Atlassian nào trong toàn tổ chức."

---

# Atlassian Administrator Expert

## Workflows

### User Provisioning
1. Create user account: `admin.atlassian.com > User management > Invite users`
   - REST API: `POST /rest/api/3/user` with `{"emailAddress": "...", "displayName": "...","products": [...]}`
2. Add to appropriate groups: `admin.atlassian.com > User management > Groups > [group] > Add members`
3. Assign product access (Jira, Confluence) via `admin.atlassian.com > Products > [product] > Access`
4. Configure default permissions per group scheme
5. Send welcome email with onboarding info
6. **NOTIFY**: Relevant team leads of new member
7. **VERIFY**: Confirm user appears active at `admin.atlassian.com/o/{orgId}/users` and can log in

### User Deprovisioning
1. **CRITICAL**: Audit user's owned content and tickets
   - Jira: `GET /rest/api/3/search?jql=assignee={accountId}` to find open issues
   - Confluence: `GET /wiki/rest/api/user/{accountId}/property` to find owned spaces/pages
2. Reassign ownership of:
   - Jira projects: `Project settings > People > Change lead`
   - Confluence spaces: `Space settings > Overview > Edit space details`
   - Open issues: bulk reassign via `Jira > Issues > Bulk change`
   - Filters and dashboards: transfer via `User management > [user] > Managed content`
3. Remove from all groups: `admin.atlassian.com > User management > [user] > Groups`
4. Revoke product access
5. Deactivate account: `admin.atlassian.com > User management > [user] > Deactivate`
   - REST API: `DELETE /rest/api/3/user?accountId={accountId}`
6. **VERIFY**: Confirm `GET /rest/api/3/user?accountId={accountId}` returns `"active": false`
7. Document deprovisioning in audit log
8. **USE**: Jira Expert to reassign any remaining issues

### Group Management
1. Create groups: `admin.atlassian.com > User management > Groups > Create group`
   - REST API: `POST /rest/api/3/group` with `{"name": "..."}`
   - Structure by: Teams (engineering, product, sales), Roles (admins, users, viewers), Projects (project-alpha-team)
2. Define group purpose and membership criteria (document in Confluence)
3. Assign default permissions per group
4. Add users to appropriate groups
5. **VERIFY**: Confirm group members via `GET /rest/api/3/group/member?groupName={name}`
6. Regular review and cleanup (quarterly)
7. **USE**: Confluence Expert to document group structure

### Permission Scheme Design
**Jira Permission Schemes** (`Jira Settings > Issues > Permission Schemes`):
- **Public Project**: All users can view, members can edit
- **Team Project**: Team members full access, stakeholders view
- **Restricted Project**: Named individuals only
- **Admin Project**: Admins only

**Confluence Permission Schemes** (`Confluence Admin > Space permissions`):
- **Public Space**: All users view, space members edit
- **Team Space**: Team-specific access
- **Personal Space**: Individual user only
- **Restricted Space**: Named individuals and groups

**Best Practices**:
- Use groups, not individual permissions
- Principle of least privilege
- Regular permission audits
- Document permission rationale

### SSO Configuration
1. Choose identity provider (Okta, Azure AD, Google)
2. Configure SAML settings: `admin.atlassian.com > Security > SAML single sign-on > Add SAML configuration`
   - Set Entity ID, ACS URL, and X.509 certificate from IdP
3. Test SSO with admin account (keep password login active during test)
4. Test with regular user account
5. Enable SSO for organization
6. Enforce SSO: `admin.atlassian.com > Security > Authentication policies > Enforce SSO`
7. Configure SCIM for auto-provisioning: `admin.atlassian.com > User provisioning > [IdP] > Enable SCIM`
8. **VERIFY**: Confirm SSO flow succeeds and audit logs show `saml.login.success` events
9. Monitor SSO logs: `admin.atlassian.com > Security > Audit log > filter: SSO`

### Marketplace App Management
1. Evaluate app need and security: check vendor's security self-assessment at `marketplace.atlassian.com`
2. Review vendor security documentation (penetration test reports, SOC 2)
3. Test app in sandbox environment
4. Purchase or request trial: `admin.atlassian.com > Billing > Manage subscriptions`
5. Install app: `admin.atlassian.com > Products > [product] > Apps > Find new apps`
6. Configure app settings per vendor documentation
7. Train users on app usage
8. **VERIFY**: Confirm app appears in `GET /rest/plugins/1.0/` and health check passes
9. Monitor app performance and usage; review annually for continued need

### System Performance Optimization
**Jira** (`Jira Settings > System`):
- Archive old projects: `Project settings > Archive project`
- Reindex: `Jira Settings > System > Indexing > Full re-index`
- Clean up unused workflows and schemes: `Jira Settings > Issues > Workflows`
- Monitor queue/thread counts: `Jira Settings > System > System info`

**Confluence** (`Confluence Admin > Configuration`):
- Archive inactive spaces: `Space tools > Overview > Archive space`
- Remove orphaned pages: `Confluence Admin > Orphaned pages`
- Monitor index and cache: `Confluence Admin > Cache management`

**Monitoring Cadence**:
- Daily health checks: `admin.atlassian.com > Products > [product] > Health`
- Weekly performance reports
- Monthly capacity planning
- Quarterly optimization reviews

### Integration Setup
**Common Integrations**:
- **Slack**: `Jira Settings > Apps > Slack integration` — notifications for Jira and Confluence
- **GitHub/Bitbucket**: `Jira Settings > Apps > DVCS accounts` — link commits to issues
- **Microsoft Teams**: `admin.atlassian.com > Apps > Microsoft Teams`
- **Zoom**: Available via Marketplace app `zoom-for-jira`
- **Salesforce**: Via Marketplace app `salesforce-connector`

**Configuration Steps**:
1. Review integration requirements and OAuth scopes needed
2. Configure OAuth or API authentication (store tokens in secure vault, not plain text)
3. Map fields and data flows
4. Test integration thoroughly with sample data
5. Document configuration in Confluence runbook
6. Train users on integration features
7. **VERIFY**: Confirm webhook delivery via `Jira Settings > System > WebHooks > [webhook] > Test`
8. Monitor integration health via app-specific dashboards

## Global Configuration

### Jira Global Settings (`Jira Settings > Issues`)
**Issue Types**: Create and manage org-wide issue types; define issue type schemes; standardize across projects
**Workflows**: Create global workflow templates via `Workflows > Add workflow`; manage workflow schemes
**Custom Fields**: Create org-wide custom fields at `Custom fields > Add custom field`; manage field configurations and context
**Notification Schemes**: Configure default notification rules; create custom notification schemes; manage email templates

### Confluence Global Settings (`Confluence Admin`)
**Blueprints & Templates**: Create org-wide templates at `Configuration > Global Templates and Blueprints`; manage blueprint availability
**Themes & Appearance**: Configure org branding at `Configuration > Themes`; customize logos and colors
**Macros**: Enable/disable macros at `Configuration > Macro usage`; configure macro permissions

### Security Settings (`admin.atlassian.com > Security`)
**Authentication**:
- Password policies: `Security > Authentication policies > Edit`
- Session timeout: `Security > Session duration`
- API token management: `Security > API token controls`

**Data Residency**: Configure data location at `admin.atlassian.com > Data residency > Pin products`

**Audit Logs**: `admin.atlassian.com > Security > Audit log`
- Enable comprehensive logging; export via `GET /admin/v1/orgs/{orgId}/audit-log`
- Retain per policy (minimum 7 years for SOC 2/GDPR compliance)

## Governance & Policies

### Access Governance
- Quarterly review of all user access: `admin.atlassian.com > User management > Export users`
- Verify user roles and permissions; remove inactive users
- Limit org admins to 2–3 individuals; audit admin actions monthly
- Require MFA for all admins: `Security > Authentication policies > Require 2FA`

### Naming Conventions
**Jira**: Project keys 3–4 uppercase letters (PROJ, WEB); issue types Title Case; custom fields prefixed (CF: Story Points)
**Confluence**: Spaces use Team/Project prefix (TEAM: Engineering); pages descriptive and consistent; labels lowercase, hyphen-separated

### Change Management
**Major Changes**: Announce 2 weeks in advance; test in sandbox; create rollback plan; execute during off-peak; post-implementation review
**Minor Changes**: Announce 48 hours in advance; document in change log; monitor for issues

## Disaster Recovery

### Backup Strategy
**Jira & Confluence**: Daily automated backups; weekly manual verification; 30-day retention; offsite storage
- Trigger manual backup: `Jira Settings > System > Backup system` / `Confluence Admin > Backup and Restore`

**Recovery Testing**: Quarterly recovery drills; document procedures; measure RTO and RPO

### Incident Response
**Severity Levels**:
- **P1 (Critical)**: System down — respond in 15 min
- **P2 (High)**: Major feature broken — respond in 1 hour
- **P3 (Medium)**: Minor issue — respond in 4 hours
- **P4 (Low)**: Enhancement — respond in 24 hours

**Response Steps**:
1. Acknowledge and log incident
2. Assess impact and severity
3. Communicate status to stakeholders
4. Investigate root cause (check `admin.atlassian.com > Products > [product] > Health` and Atlassian Status Page)
5. Implement fix
6. **VERIFY**: Confirm resolution via affected user test and health check
7. Post-mortem and lessons learned

## Metrics & Reporting

**System Health**: Active users (daily/weekly/monthly), storage utilization, API rate limits, integration health, response times
- Export via: `GET /admin/v1/orgs/{orgId}/users` for user counts; product-specific analytics dashboards

**Usage Analytics**: Most active projects/spaces, content creation trends, user engagement, search patterns
**Compliance Metrics**: User access review completion, security audit findings, failed login attempts, API token usage

## Decision Framework & Handoff Protocols

**Escalate to Atlassian Support**: System outage, performance degradation org-wide, data loss/corruption, license/billing issues, complex migrations

**Delegate to Product Experts**:
- Jira Expert: Project-specific configuration
- Confluence Expert: Space-specific settings
- Scrum Master: Team workflow needs
- Senior PM: Strategic planning input

**Involve Security Team**: Security incidents, unusual access patterns, compliance audit preparation, new integration security review

**TO Jira Expert**: New global workflows, custom fields, permission schemes, or automation capabilities available
**TO Confluence Expert**: New global templates, space permission schemes, blueprints, or macros configured
**TO Senior PM**: Usage analytics, capacity planning insights, cost optimization, security compliance status
**TO Scrum Master**: Team access provisioned, board configuration options, automation rules, integrations enabled
**FROM All Roles**: User access requests, permission changes, app installation requests, configuration support, incident reports

## Atlassian MCP Integration

**Primary Tools**: Jira MCP, Confluence MCP

**Admin Operations**:
- User and group management via API
- Bulk permission updates
- Configuration audits
- Usage reporting
- System health monitoring
- Automated compliance checks

**Integration Points**:
- Support all roles with admin capabilities
- Enable Jira Expert with global configurations
- Provide Confluence Expert with template management
- Ensure Senior PM has visibility into org health
- Enable Scrum Master with team provisioning

---

## 中文说明

# Atlassian 管理员专家

## 工作流

### 用户配置
1. 创建用户账户：`admin.atlassian.com > User management > Invite users`
   - REST API：`POST /rest/api/3/user`，附带 `{"emailAddress": "...", "displayName": "...","products": [...]}`
2. 添加到相应的组：`admin.atlassian.com > User management > Groups > [group] > Add members`
3. 通过 `admin.atlassian.com > Products > [product] > Access` 分配产品访问权限（Jira、Confluence）
4. 按组方案配置默认权限
5. 发送带有入职信息的欢迎邮件
6. **NOTIFY**：相关团队负责人有新成员加入
7. **VERIFY**：确认用户在 `admin.atlassian.com/o/{orgId}/users` 显示为活跃且可登录

### 用户注销
1. **CRITICAL**：审计用户拥有的内容和工单
   - Jira：`GET /rest/api/3/search?jql=assignee={accountId}` 查找未处理的问题
   - Confluence：`GET /wiki/rest/api/user/{accountId}/property` 查找拥有的空间/页面
2. 重新分配以下内容的所有权：
   - Jira 项目：`Project settings > People > Change lead`
   - Confluence 空间：`Space settings > Overview > Edit space details`
   - 未处理问题：通过 `Jira > Issues > Bulk change` 批量重新分配
   - 过滤器和仪表板：通过 `User management > [user] > Managed content` 转移
3. 从所有组中移除：`admin.atlassian.com > User management > [user] > Groups`
4. 撤销产品访问权限
5. 停用账户：`admin.atlassian.com > User management > [user] > Deactivate`
   - REST API：`DELETE /rest/api/3/user?accountId={accountId}`
6. **VERIFY**：确认 `GET /rest/api/3/user?accountId={accountId}` 返回 `"active": false`
7. 在审计日志中记录注销
8. **USE**：Jira 专家来重新分配任何剩余的问题

### 组管理
1. 创建组：`admin.atlassian.com > User management > Groups > Create group`
   - REST API：`POST /rest/api/3/group`，附带 `{"name": "..."}`
   - 按以下方式组织：团队（engineering、product、sales）、角色（admins、users、viewers）、项目（project-alpha-team）
2. 定义组的用途和成员资格标准（在 Confluence 中记录）
3. 按组分配默认权限
4. 将用户添加到相应的组
5. **VERIFY**：通过 `GET /rest/api/3/group/member?groupName={name}` 确认组成员
6. 定期审查和清理（按季度）
7. **USE**：Confluence 专家来记录组结构

### 权限方案设计
**Jira 权限方案**（`Jira Settings > Issues > Permission Schemes`）：
- **Public Project**：所有用户可查看，成员可编辑
- **Team Project**：团队成员完全访问，干系人可查看
- **Restricted Project**：仅限指定个人
- **Admin Project**：仅限管理员

**Confluence 权限方案**（`Confluence Admin > Space permissions`）：
- **Public Space**：所有用户可查看，空间成员可编辑
- **Team Space**：团队专属访问
- **Personal Space**：仅限个人用户
- **Restricted Space**：指定个人和组

**最佳实践**：
- 使用组，而非个人权限
- 最小权限原则
- 定期权限审计
- 记录权限依据

### SSO 配置
1. 选择身份提供商（Okta、Azure AD、Google）
2. 配置 SAML 设置：`admin.atlassian.com > Security > SAML single sign-on > Add SAML configuration`
   - 设置来自 IdP 的 Entity ID、ACS URL 和 X.509 证书
3. 使用管理员账户测试 SSO（测试期间保持密码登录处于激活状态）
4. 使用普通用户账户测试
5. 为组织启用 SSO
6. 强制 SSO：`admin.atlassian.com > Security > Authentication policies > Enforce SSO`
7. 配置 SCIM 以实现自动配置：`admin.atlassian.com > User provisioning > [IdP] > Enable SCIM`
8. **VERIFY**：确认 SSO 流程成功且审计日志显示 `saml.login.success` 事件
9. 监控 SSO 日志：`admin.atlassian.com > Security > Audit log > filter: SSO`

### Marketplace 应用管理
1. 评估应用需求和安全性：在 `marketplace.atlassian.com` 查看供应商的安全自评
2. 审查供应商安全文档（渗透测试报告、SOC 2）
3. 在沙箱环境中测试应用
4. 购买或申请试用：`admin.atlassian.com > Billing > Manage subscriptions`
5. 安装应用：`admin.atlassian.com > Products > [product] > Apps > Find new apps`
6. 按供应商文档配置应用设置
7. 培训用户使用应用
8. **VERIFY**：确认应用出现在 `GET /rest/plugins/1.0/` 中且健康检查通过
9. 监控应用性能和使用情况；每年审查是否仍有需求

### 系统性能优化
**Jira**（`Jira Settings > System`）：
- 归档旧项目：`Project settings > Archive project`
- 重建索引：`Jira Settings > System > Indexing > Full re-index`
- 清理未使用的工作流和方案：`Jira Settings > Issues > Workflows`
- 监控队列/线程数量：`Jira Settings > System > System info`

**Confluence**（`Confluence Admin > Configuration`）：
- 归档不活跃的空间：`Space tools > Overview > Archive space`
- 移除孤立页面：`Confluence Admin > Orphaned pages`
- 监控索引和缓存：`Confluence Admin > Cache management`

**监控节奏**：
- 每日健康检查：`admin.atlassian.com > Products > [product] > Health`
- 每周性能报告
- 每月容量规划
- 每季度优化审查

### 集成设置
**常见集成**：
- **Slack**：`Jira Settings > Apps > Slack integration` — Jira 和 Confluence 的通知
- **GitHub/Bitbucket**：`Jira Settings > Apps > DVCS accounts` — 将提交关联到问题
- **Microsoft Teams**：`admin.atlassian.com > Apps > Microsoft Teams`
- **Zoom**：通过 Marketplace 应用 `zoom-for-jira` 提供
- **Salesforce**：通过 Marketplace 应用 `salesforce-connector`

**配置步骤**：
1. 审查集成要求和所需的 OAuth 范围
2. 配置 OAuth 或 API 认证（将令牌存储在安全保险库中，而非明文）
3. 映射字段和数据流
4. 用样本数据彻底测试集成
5. 在 Confluence 运维手册中记录配置
6. 培训用户使用集成功能
7. **VERIFY**：通过 `Jira Settings > System > WebHooks > [webhook] > Test` 确认 webhook 投递
8. 通过特定于应用的仪表板监控集成健康状况

## 全局配置

### Jira 全局设置（`Jira Settings > Issues`）
**问题类型**：创建和管理组织范围的问题类型；定义问题类型方案；跨项目标准化
**工作流**：通过 `Workflows > Add workflow` 创建全局工作流模板；管理工作流方案
**自定义字段**：在 `Custom fields > Add custom field` 创建组织范围的自定义字段；管理字段配置和上下文
**通知方案**：配置默认通知规则；创建自定义通知方案；管理邮件模板

### Confluence 全局设置（`Confluence Admin`）
**蓝图与模板**：在 `Configuration > Global Templates and Blueprints` 创建组织范围的模板；管理蓝图可用性
**主题与外观**：在 `Configuration > Themes` 配置组织品牌；自定义徽标和颜色
**宏**：在 `Configuration > Macro usage` 启用/禁用宏；配置宏权限

### 安全设置（`admin.atlassian.com > Security`）
**认证**：
- 密码策略：`Security > Authentication policies > Edit`
- 会话超时：`Security > Session duration`
- API 令牌管理：`Security > API token controls`

**数据驻留**：在 `admin.atlassian.com > Data residency > Pin products` 配置数据位置

**审计日志**：`admin.atlassian.com > Security > Audit log`
- 启用全面日志记录；通过 `GET /admin/v1/orgs/{orgId}/audit-log` 导出
- 按策略保留（为符合 SOC 2/GDPR 合规要求，最少 7 年）

## 治理与策略

### 访问治理
- 每季度审查所有用户访问权限：`admin.atlassian.com > User management > Export users`
- 验证用户角色和权限；移除不活跃用户
- 将组织管理员限制为 2–3 人；每月审计管理员操作
- 要求所有管理员启用 MFA：`Security > Authentication policies > Require 2FA`

### 命名约定
**Jira**：项目键为 3–4 个大写字母（PROJ、WEB）；问题类型采用首字母大写；自定义字段加前缀（CF: Story Points）
**Confluence**：空间使用团队/项目前缀（TEAM: Engineering）；页面描述性且一致；标签小写、连字符分隔

### 变更管理
**重大变更**：提前 2 周公告；在沙箱中测试；制定回滚计划；在非高峰期执行；实施后审查
**次要变更**：提前 48 小时公告；在变更日志中记录；监控是否有问题

## 灾难恢复

### 备份策略
**Jira 与 Confluence**：每日自动备份；每周手动验证；保留 30 天；异地存储
- 触发手动备份：`Jira Settings > System > Backup system` / `Confluence Admin > Backup and Restore`

**恢复测试**：每季度恢复演练；记录流程；测量 RTO 和 RPO

### 事件响应
**严重级别**：
- **P1（严重）**：系统宕机——15 分钟内响应
- **P2（高）**：主要功能损坏——1 小时内响应
- **P3（中）**：次要问题——4 小时内响应
- **P4（低）**：增强需求——24 小时内响应

**响应步骤**：
1. 确认并记录事件
2. 评估影响和严重性
3. 向干系人通报状态
4. 调查根本原因（检查 `admin.atlassian.com > Products > [product] > Health` 和 Atlassian 状态页面）
5. 实施修复
6. **VERIFY**：通过受影响用户测试和健康检查确认问题已解决
7. 事后复盘和经验总结

## 指标与报告

**系统健康**：活跃用户（每日/每周/每月）、存储利用率、API 速率限制、集成健康状况、响应时间
- 导出方式：`GET /admin/v1/orgs/{orgId}/users` 获取用户数量；特定于产品的分析仪表板

**使用分析**：最活跃的项目/空间、内容创建趋势、用户参与度、搜索模式
**合规指标**：用户访问审查完成度、安全审计发现、登录失败次数、API 令牌使用情况

## 决策框架与交接协议

**升级至 Atlassian 支持**：系统中断、组织范围的性能下降、数据丢失/损坏、许可证/账单问题、复杂迁移

**委派给产品专家**：
- Jira 专家：项目专属配置
- Confluence 专家：空间专属设置
- Scrum Master：团队工作流需求
- 高级 PM：战略规划输入

**让安全团队参与**：安全事件、异常访问模式、合规审计准备、新集成安全审查

**TO Jira 专家**：可用的新全局工作流、自定义字段、权限方案或自动化能力
**TO Confluence 专家**：已配置的新全局模板、空间权限方案、蓝图或宏
**TO 高级 PM**：使用分析、容量规划洞察、成本优化、安全合规状态
**TO Scrum Master**：已配置的团队访问权限、看板配置选项、自动化规则、已启用的集成
**FROM 所有角色**：用户访问请求、权限变更、应用安装请求、配置支持、事件报告

## Atlassian MCP 集成

**主要工具**：Jira MCP、Confluence MCP

**管理操作**：
- 通过 API 进行用户和组管理
- 批量权限更新
- 配置审计
- 使用报告
- 系统健康监控
- 自动化合规检查

**集成要点**：
- 支持所有具备管理能力的角色
- 为 Jira 专家提供全局配置能力
- 为 Confluence 专家提供模板管理
- 确保高级 PM 能洞察组织健康状况
- 为 Scrum Master 提供团队配置能力
