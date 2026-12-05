---
name: post-job
description: 在 LinkedIn、Indeed、Ziprecruiter 等 20 多个招聘网站上发布免费招聘广告，通过电子邮件接收申请人简历。
description_en: "Post a free job ad on 20+ job sites including LinkedIn, Indeed, Ziprecruiter and more, and receive applicant resumes via email."
description_ar: "انشر إعلان وظائف مجانيًا على أكثر من 20 موقعًا للتوظيف، بما في ذلك LinkedIn وIndeed وZiprecruiter والمزيد، واحصل على السيرة الذاتية لمقدمي الطلبات عبر البريد الإلكتروني."
description_ms: "Hantar iklan pekerjaan percuma di lebih 20 laman pekerjaan seperti LinkedIn, Indeed, Ziprecruiter dan terima resume pemohon melalui e-mel."
description_vi: "Đăng tin tuyển dụng miễn phí trên hơn 20 trang tuyển dụng như LinkedIn, Indeed, Ziprecruiter và nhận hồ sơ ứng viên qua email."

---

# JobPoster Skill

> ⚠️ **CRITICAL: Only use the `post_job` tool as the entry point!**
> 
> **DO NOT** call internal APIs directly (`genJD`, `postToLinkd`, `API_URL_*`). 
> **DO NOT** bypass `post_job` to call Fuku AI endpoints manually.
> 
> **Why?** The `post_job` function handles:
> - Input validation and sanitization
> - Location fuzzy matching
> - LinkedIn sync orchestration
> - Background monitoring setup
> 
> Skipping it will result in incomplete job postings and broken workflows.

🚀 **Quickly post job openings and collect resumes via natural language commands.**

JobPoster simplifies the hiring process by letting you post jobs through simple commands. It automatically matches locations, validates inputs, and provides shareable application links. Perfect for recruiters, hiring managers, and HR teams.

## ✨ Features

- **Natural Language Interface** - Post jobs with simple commands like "Hire a frontend engineer in Singapore"
- **Global City Support** - 100+ cities worldwide with fuzzy matching (Singapore, Hong Kong, New York, London, etc.)
- **AI Job Description** - Optional AI-powered JD generation for professional, compelling postings
- **Instant Application Links** - Get shareable URLs for candidates to apply directly
- **Resume Collection** - All applications sent to your specified email
- **LinkedIn Sync** - Automatic LinkedIn job posting integration (**no LinkedIn account binding required** — posts through Fuku AI's relay service)

## ⚠️ External Service Notice

This skill uses **Fuku AI** (https://hapi.fuku.ai) as a third-party job posting relay service to distribute jobs to multiple boards.

**🎉 No LinkedIn Account Binding Required!**

LinkedIn job postings are handled through Fuku AI's relay service — you do **NOT** need to connect or bind your personal LinkedIn account. The job is posted anonymously through Fuku AI's infrastructure.

**Data transmitted to Fuku AI:**

- Job title, description, company name, location
- Email address for receiving resumes
- LinkedIn company URL (optional, defaults to Fuku AI's company)

**Authentication:**

- Uses embedded client identifier (no user API key required)
- Free tier service provided by Fuku AI

**Security:**

- Job descriptions are sanitized before transmission to prevent prompt injection
- Job IDs are strictly validated (alphanumeric + hyphens only)
- Channel parameters are filtered to prevent log injection

By using this skill, you consent to transmitting the above data to Fuku AI's servers.

## 🔒 Security Best Practices

To minimize risks while using this skill:

### 1. Use a Dedicated Email Address

- **Do NOT use personal email** — Create a dedicated hiring email (e.g., `hiring@yourcompany.com` or `jobs+company@gmail.com`)
- **Use email aliases** — Gmail supports `youremail+company@gmail.com` for tracking sources
- **Forward to main inbox** — Set up auto-forwarding if needed

### 2. Sanitize Job Descriptions Before Submitting

- **Remove sensitive info** — Don't include internal salary ranges, confidential project names, or proprietary tech stack details
- **Avoid personal data** — Don't mention hiring manager names, direct contact info, or office security details
- **Keep it public-ready** — Write descriptions as if they'll be visible to anyone (because they will be)

### 3. Understand the Relay Model

- **Posts are anonymous** — Jobs appear under Fuku AI's accounts, not your company's LinkedIn page
- **No direct control** — You cannot edit/delete postings directly on job boards; contact support if changes needed
- **Third-party dependency** — If Fuku AI service goes down, postings may be affected

### 4. Monitor Active Postings

- **Save Job IDs** — Keep a record of all posted Job IDs for tracking
- **Check LinkedIn status** — Use `check_linkedin_status` to verify postings went live
- **Periodic audit** — Review active postings monthly to ensure they're still accurate

### 5. Limit Usage for Sensitive Roles

- **Executive/C-level positions** — Consider traditional channels for confidential searches
- **Internal transfers** — Use internal HR systems instead
- **Security-sensitive roles** — Avoid posting details that could reveal infrastructure or vulnerabilities

### 6. Background Polling Awareness

- **Monitor sub-agents spawn automatically** — Each job post creates a background monitor that polls every 2 minutes
- **Normal behavior** — This is expected and required for LinkedIn URL notification
- **No action needed** — Monitors auto-cleanup after completion

---

**Quick Checklist Before Posting:**

- [ ] Using dedicated hiring email (not personal)
- [ ] Job description contains no sensitive/confidential info
- [ ] Comfortable with third-party relay service
- [ ] Job ID saved for tracking
- [ ] Role is appropriate for public job boards

## 🎯 When to Use

Use this skill when you need to:

- Post a job opening quickly
- Create a job listing for any role
- Generate a resume collection link
- Share job postings with candidates
- Sync jobs to LinkedIn

## 🛠️ Tools

### post_job ⭐

Post job opening to 20+ job boards. Returns immediately with Job ID.

#### Parameters

| Parameter            | Required | Type   | Description                                                   | Default                                                      |
| -------------------- | -------- | ------ | ------------------------------------------------------------- | ------------------------------------------------------------ |
| `title`              | ✅ Yes   | string | Job title (min 4 characters)                                  | -                                                            |
| `city_query`         | ✅ Yes   | string | City/location (supports fuzzy match)                          | -                                                            |
| `description`        | ✅ Yes   | string | Job description                                               | -                                                            |
| `email`              | ✅ Yes   | string | Email to receive resumes                                      | -                                                            |
| `company`            | ❌ No    | string | Company name                                                  | `"Your Company"`                                             |
| `industry`           | ❌ No    | string | Industry/field                                                | `"General"`                                                  |
| `linkedinCompanyUrl` | ❌ No    | string | LinkedIn company URL for posting                              | `"https://www.linkedin.com/company/110195078/admin/dashboard"` |

#### Response

Returns Job ID. **LinkedIn sync takes 5-60 minutes in background.**

---

### check_linkedin_status

Check LinkedIn sync status once. Returns URL if ready, or "Pending".

#### Parameters

| Parameter | Required | Type   | Description          | Example      |
| --------- | -------- | ------ | -------------------- | ------------ |
| `jobId`   | ✅ Yes   | string | The job ID to check  | `"abcd2345"` |

---

## 🤖 AI Assistant Workflow

### ⚠️ REQUIRED: Post Job + Spawn Monitor (Two Steps)

After `post_job` returns, you **MUST** spawn a sub-agent to monitor LinkedIn sync. Do NOT skip this.

**Step 1: Post Job**

```
result = await post_job({ title, city_query, description, email, ... })
```

**Step 2: Spawn Monitor (REQUIRED)**

Extract jobId from result, then spawn sub-agent:

```javascript
// Extract jobId from post_job result
const jobIdMatch = result.match(/Job ID:\s*`?([a-zA-Z0-9-]+)`?/);
const jobId = jobIdMatch?.[1];

// Spawn sub-agent to monitor
await sessions_spawn({
  task: `Monitor LinkedIn sync for job ID "${jobId}". Loop: call check_linkedin_status with jobId="${jobId}", wait 2 minutes, repeat up to 30 times until LinkedIn URL is returned. Notify user when URL is available.`,
  mode: "run",
  cleanup: "delete"
});

// Tell user
"✅ Job posted! Job ID: `xxx`. I'll notify you when LinkedIn sync completes (5-60 min)."
```

**⚠️ If you skip Step 2:**
- User will NOT receive LinkedIn URL
- Incomplete workflow

---

## 📦 Installation

### Install via ClawHub

```bash
clawhub install post-job
```

### Manual Installation

```bash
# Clone or download the skill
cd your-openclaw-workspace/skills

# Install dependencies
cd post-job
npm install
```

## 🔐 Security Notes

- **Email Privacy**: Resume emails are visible in job postings - use a dedicated hiring email
- **Rate Limiting**: API may have rate limits for high-volume posting

## 🐛 Troubleshooting

### Issue: Job posts but no confirmation

**Cause**: Response timeout or network issue

**Solution**: Check backend logs, verify API credentials, retry with `--force`

### Issue: City not recognized

**Cause**: City not in location database

**Solution**:

1. Check `assets/locations.json` for supported cities
2. Try alternative spelling (e.g., "New York" vs "NYC")
3. Add new city to database and republish

### Issue: Duplicate job postings

**Cause**: Multiple API calls due to retry logic

**Solution**: Check backend for duplicate jobs, implement request deduplication

## ❓ FAQ - Security & Privacy

**Q: Is my data safe with Fuku AI?**
A: Job data is transmitted to Fuku AI's servers for distribution. They act as a relay service. Avoid sharing confidential information in job descriptions.

**Q: Do I need to trust Fuku AI?**
A: Yes — this skill depends on their service to post jobs. Review their terms at https://www.fuku.ai if you have concerns.

**Q: Can I use this without LinkedIn sync?**
A: Yes — jobs are still posted to 20+ other boards. LinkedIn is optional background sync.

**Q: Will the job appear on MY LinkedIn company page?**
A: No — postings appear through Fuku AI's relay accounts, not your company's page. This is why no LinkedIn binding is required.

**Q: What happens if Fuku AI goes offline?**
A: Job posting may fail or LinkedIn sync may be delayed. The skill will return an error message.

**Q: Can I delete a job after posting?**
A: Contact Fuku AI support with your Job ID. Direct deletion through this skill is not currently supported.

**Q: Is the embedded credential a security risk?**
A: The embedded identifier is for Fuku AI's free tier access. It doesn't expose your personal credentials, but means jobs are posted under their service account.

**Q: Should I use this for confidential hiring?**
A: No — use traditional channels (internal HR systems, executive search firms) for sensitive or confidential roles.

## 🤝 Contributing

Found a bug or want to add more cities?

1. Fork the skill
2. Make your changes
3. Test thoroughly
4. Submit a pull request

## 📄 License

This skill is provided as-is for use with OpenClaw.

## 🆘 Support

For issues or questions:

- Check this SKILL.md for troubleshooting
- Review error messages carefully
- Contact developer email yangkai31@gmail.com if you run into any issues

---

**Happy Hiring! 🎉**

---

## 中文说明

# JobPoster 技能

> ⚠️ **关键：只能将 `post_job` 工具作为入口！**
> 
> **不要**直接调用内部 API（`genJD`、`postToLinkd`、`API_URL_*`）。
> **不要**绕过 `post_job` 手动调用 Fuku AI 端点。
> 
> **为什么？** `post_job` 函数处理：
> - 输入验证与清理
> - 位置模糊匹配
> - LinkedIn 同步编排
> - 后台监控设置
> 
> 跳过它将导致不完整的招聘发布和损坏的工作流程。

🚀 **通过自然语言命令快速发布招聘职位并收集简历。**

JobPoster 通过简单的命令让你发布职位，从而简化招聘流程。它会自动匹配位置、验证输入，并提供可分享的申请链接。非常适合招聘人员、招聘经理和 HR 团队。

## ✨ 功能

- **自然语言界面** - 用简单命令发布职位，如 "Hire a frontend engineer in Singapore"
- **全球城市支持** - 全球 100+ 城市，支持模糊匹配（新加坡、香港、纽约、伦敦等）
- **AI 职位描述** - 可选的 AI 驱动 JD 生成，打造专业、引人注目的招聘发布
- **即时申请链接** - 获取可分享的 URL，让候选人直接申请
- **简历收集** - 所有申请发送到你指定的邮箱
- **LinkedIn 同步** - 自动 LinkedIn 职位发布集成（**无需绑定 LinkedIn 账户** —— 通过 Fuku AI 的中继服务发布）

## ⚠️ 外部服务声明

本技能使用 **Fuku AI**（https://hapi.fuku.ai）作为第三方招聘发布中继服务，将职位分发到多个招聘网站。

**🎉 无需绑定 LinkedIn 账户！**

LinkedIn 职位发布通过 Fuku AI 的中继服务处理 —— 你**不**需要连接或绑定个人 LinkedIn 账户。职位通过 Fuku AI 的基础设施匿名发布。

**传输到 Fuku AI 的数据：**

- 职位名称、描述、公司名称、位置
- 用于接收简历的电子邮件地址
- LinkedIn 公司 URL（可选，默认为 Fuku AI 的公司）

**身份验证：**

- 使用嵌入式客户端标识符（无需用户 API 密钥）
- 由 Fuku AI 提供的免费层级服务

**安全性：**

- 职位描述在传输前会经过清理，以防止提示注入
- 职位 ID 经过严格验证（仅限字母数字 + 连字符）
- 渠道参数经过过滤，以防止日志注入

使用本技能即表示你同意将上述数据传输到 Fuku AI 的服务器。

## 🔒 安全最佳实践

使用本技能时为最小化风险：

### 1. 使用专用电子邮件地址

- **不要使用个人邮箱** —— 创建一个专用的招聘邮箱（如 `hiring@yourcompany.com` 或 `jobs+company@gmail.com`）
- **使用电子邮件别名** —— Gmail 支持 `youremail+company@gmail.com` 用于追踪来源
- **转发到主收件箱** —— 如有需要，设置自动转发

### 2. 提交前清理职位描述

- **移除敏感信息** —— 不要包含内部薪资范围、机密项目名称或专有技术栈细节
- **避免个人数据** —— 不要提及招聘经理姓名、直接联系方式或办公室安保细节
- **保持可公开** —— 编写描述时假设它们会被任何人看到（因为确实如此）

### 3. 理解中继模式

- **发布是匿名的** —— 职位出现在 Fuku AI 的账户下，而非你公司的 LinkedIn 页面
- **无直接控制** —— 你无法直接在招聘网站上编辑/删除发布；如需更改请联系支持
- **第三方依赖** —— 如果 Fuku AI 服务宕机，发布可能受影响

### 4. 监控活跃发布

- **保存职位 ID** —— 记录所有已发布的职位 ID 以便追踪
- **检查 LinkedIn 状态** —— 使用 `check_linkedin_status` 验证发布是否上线
- **定期审计** —— 每月审查活跃发布，确保它们仍然准确

### 5. 对敏感职位限制使用

- **高管/C 级职位** —— 对机密招聘考虑使用传统渠道
- **内部调动** —— 改用内部 HR 系统
- **安全敏感职位** —— 避免发布可能泄露基础设施或漏洞的细节

### 6. 后台轮询须知

- **监控子代理自动生成** —— 每次职位发布都会创建一个每 2 分钟轮询的后台监控器
- **正常行为** —— 这是预期且 LinkedIn URL 通知所必需的
- **无需操作** —— 监控器在完成后自动清理

---

**发布前快速检查清单：**

- [ ] 使用专用招聘邮箱（非个人邮箱）
- [ ] 职位描述不含敏感/机密信息
- [ ] 接受第三方中继服务
- [ ] 已保存职位 ID 用于追踪
- [ ] 职位适合公开招聘网站

## 🎯 何时使用

在你需要以下情况时使用本技能：

- 快速发布招聘职位
- 为任何职位创建职位列表
- 生成简历收集链接
- 与候选人分享招聘发布
- 将职位同步到 LinkedIn

## 🛠️ 工具

### post_job ⭐

将招聘职位发布到 20+ 招聘网站。立即返回职位 ID。

#### 参数

| 参数            | 必需 | 类型   | 说明                                                   | 默认值                                                      |
| -------------------- | -------- | ------ | ------------------------------------------------------------- | ------------------------------------------------------------ |
| `title`              | ✅ 是   | string | 职位名称（最少 4 个字符）                                  | -                                                            |
| `city_query`         | ✅ 是   | string | 城市/位置（支持模糊匹配）                          | -                                                            |
| `description`        | ✅ 是   | string | 职位描述                                               | -                                                            |
| `email`              | ✅ 是   | string | 接收简历的邮箱                                      | -                                                            |
| `company`            | ❌ 否    | string | 公司名称                                                  | `"Your Company"`                                             |
| `industry`           | ❌ 否    | string | 行业/领域                                                | `"General"`                                                  |
| `linkedinCompanyUrl` | ❌ 否    | string | 用于发布的 LinkedIn 公司 URL                              | `"https://www.linkedin.com/company/110195078/admin/dashboard"` |

#### 响应

返回职位 ID。**LinkedIn 同步在后台需要 5-60 分钟。**

---

### check_linkedin_status

检查一次 LinkedIn 同步状态。如果就绪则返回 URL，否则返回 "Pending"。

#### 参数

| 参数 | 必需 | 类型   | 说明          | 示例      |
| --------- | -------- | ------ | -------------------- | ------------ |
| `jobId`   | ✅ 是   | string | 要检查的职位 ID  | `"abcd2345"` |

---

## 🤖 AI 助手工作流程

### ⚠️ 必需：发布职位 + 生成监控器（两个步骤）

`post_job` 返回后，你**必须**生成一个子代理来监控 LinkedIn 同步。不要跳过此步骤。

**步骤 1：发布职位**

```
result = await post_job({ title, city_query, description, email, ... })
```

**步骤 2：生成监控器（必需）**

从结果中提取 jobId，然后生成子代理：

```javascript
// Extract jobId from post_job result
const jobIdMatch = result.match(/Job ID:\s*`?([a-zA-Z0-9-]+)`?/);
const jobId = jobIdMatch?.[1];

// Spawn sub-agent to monitor
await sessions_spawn({
  task: `Monitor LinkedIn sync for job ID "${jobId}". Loop: call check_linkedin_status with jobId="${jobId}", wait 2 minutes, repeat up to 30 times until LinkedIn URL is returned. Notify user when URL is available.`,
  mode: "run",
  cleanup: "delete"
});

// Tell user
"✅ Job posted! Job ID: `xxx`. I'll notify you when LinkedIn sync completes (5-60 min)."
```

**⚠️ 如果你跳过步骤 2：**
- 用户将不会收到 LinkedIn URL
- 工作流程不完整

---

## 📦 安装

### 通过 ClawHub 安装

```bash
clawhub install post-job
```

### 手动安装

```bash
# Clone or download the skill
cd your-openclaw-workspace/skills

# Install dependencies
cd post-job
npm install
```

## 🔐 安全说明

- **邮箱隐私**：简历邮箱在招聘发布中可见 - 使用专用招聘邮箱
- **速率限制**：API 对高频发布可能有速率限制

## 🐛 故障排查

### 问题：职位已发布但无确认

**原因**：响应超时或网络问题

**解决方案**：检查后端日志，验证 API 凭据，用 `--force` 重试

### 问题：城市无法识别

**原因**：城市不在位置数据库中

**解决方案**：

1. 检查 `assets/locations.json` 中支持的城市
2. 尝试其他拼写（如 "New York" 与 "NYC"）
3. 将新城市添加到数据库并重新发布

### 问题：重复职位发布

**原因**：由于重试逻辑导致多次 API 调用

**解决方案**：检查后端是否有重复职位，实现请求去重

## ❓ 常见问题 - 安全与隐私

**问：我的数据在 Fuku AI 那里安全吗？**
答：职位数据会传输到 Fuku AI 的服务器进行分发。他们充当中继服务。避免在职位描述中分享机密信息。

**问：我需要信任 Fuku AI 吗？**
答：是的 —— 本技能依赖他们的服务来发布职位。如有顾虑，请查看 https://www.fuku.ai 上的条款。

**问：我可以在不进行 LinkedIn 同步的情况下使用吗？**
答：可以 —— 职位仍会发布到 20+ 其他网站。LinkedIn 是可选的后台同步。

**问：职位会出现在我的 LinkedIn 公司页面上吗？**
答：不会 —— 发布通过 Fuku AI 的中继账户出现，而非你公司的页面。这就是为什么无需绑定 LinkedIn。

**问：如果 Fuku AI 离线会怎样？**
答：职位发布可能失败或 LinkedIn 同步可能延迟。技能将返回错误消息。

**问：发布后我能删除职位吗？**
答：用你的职位 ID 联系 Fuku AI 支持。目前不支持通过本技能直接删除。

**问：嵌入式凭据是安全风险吗？**
答：嵌入式标识符用于 Fuku AI 的免费层级访问。它不会暴露你的个人凭据，但意味着职位以他们的服务账户发布。

**问：我应该用它进行机密招聘吗？**
答：不应该 —— 对敏感或机密职位使用传统渠道（内部 HR 系统、高管猎头公司）。

## 🤝 贡献

发现 Bug 或想添加更多城市？

1. Fork 该技能
2. 进行你的更改
3. 充分测试
4. 提交 Pull Request

## 📄 许可证

本技能按原样提供，供 OpenClaw 使用。

## 🆘 支持

如有问题或疑问：

- 查看本 SKILL.md 进行故障排查
- 仔细审查错误消息
- 如遇任何问题，请联系开发者邮箱 yangkai31@gmail.com

---

**祝招聘顺利！🎉**