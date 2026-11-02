# ✉️ Selzy Email Marketing Skill for OpenClaw

Full-featured email marketing skill for managing campaigns via Selzy API. Create campaigns, manage contacts, and analyze results directly from chat.

## 🚀 Quick Start

### 1. Get Selzy API Key

1. Register at [selzy.com](https://selzy.com/en/registration/)
2. Go to Account Settings → API
3. Copy your API key

### 2. Install Skill (already installed globally)

The skill is already installed in the system. You only need to add the API key.

### 3. Add API Key to Configuration

```bash
# Open OpenClaw config
nano ~/.openclaw/openclaw.json

# Add to env section:
{
  "env": {
    "SELZY_API_KEY": "your_64_character_api_key"
  }
}

# Restart Gateway
openclaw gateway restart
```

### 4. Test It

Ask your agent:
```
Show my contact lists in Selzy
```

Or:
```
What's the stats on my last campaign?
```

---

## 📋 Features

### Contact Management
- ✅ View all contact lists
- ✅ Create new lists
- ✅ Bulk import contacts
- ✅ Add individual subscribers
- ✅ Unsubscribe contacts
- ✅ Custom fields (Company, Phone, etc.)

### Campaigns
- ✅ Create email templates
- ✅ Instant sending
- ✅ Scheduled sends
- ✅ Cancel scheduled campaigns
- ✅ A/B testing (by creating multiple campaigns)

### Analytics
- ✅ Campaign statistics (opens, clicks, unsubscribes)
- ✅ Calculate metrics (Open Rate, Click Rate, Bounce Rate)
- ✅ Compare with previous campaigns
- ✅ Real-time monitoring

### Security
- ⚠️ **Never sends campaigns without explicit confirmation**
- ⚠️ Verifies sender domains before sending
- ⚠️ Does not expose API key in logs

---

## 💡 Usage Examples

### Create a Campaign

```
Create a campaign for VIP customers with subject "Exclusive Offer"
Text: Hello! Just for you — 30% off all services until end of week.
Send now.
```

**Agent will:**
1. Find "VIP Customers" list
2. Create email message
3. Create campaign
4. **Ask for confirmation** before sending
5. Send after your "yes" or "confirm"

### Schedule a Webinar

```
Schedule webinar invitation "How to Get Rich in the Galaxy"
Date: tomorrow, 19:00 Belgrade time
Link: https://t.me/abcandy
Subject: You're invited!
```

**Agent will:**
1. Create email template
2. Create campaign with scheduled time
3. Ask for confirmation
4. Send at specified time

### Check Statistics

```
Show stats for my last campaign
```

**Agent will:**
1. Get last campaign
2. Fetch statistics
3. Calculate Open Rate, Click Rate
4. Show comparison with industry benchmarks

---

## ⚠️ CRITICAL: Read Before Using

### Bug Fixed in v2.1: Campaigns Sent to Wrong Recipients

**Problem:** If you create a campaign without explicitly specifying `list_id`, Selzy sends to **ONLY 1 contact** (default behavior), not your entire list.

**Solution:** ALWAYS follow this workflow:
1. Call `getLists` → get correct `list_id` AND verify contact count
2. Pass `list_id` to `createEmailMessage` (REQUIRED parameter)
3. Verify recipient count matches expectations BEFORE calling `createCampaign`
4. Get explicit user confirmation before sending

**This affects ALL users.** The fix is in the workflow, not the API.

### Rate Limit Warning (v2.3)

**REAL INCIDENT (2026-02-25):** User sent **35 campaigns in a few minutes**. Selzy blocked the account.

**Current Limit:** **MAX 1 campaign creation per HOUR**

- General API: 1200 requests/minute (read operations)
- Campaign creation: 1 per HOUR (fraud detection)
- Burst of 35 campaigns in <5 min = instant block

**Prevention:**
- Wait 1 HOUR between `createCampaign` calls
- Never automate bulk campaign creation without rate limiting
- Monitor API responses: `count=0` = RED FLAG

---

## 🔧 Supported Selzy API Methods

| Method | Description |
|--------|-------------|
| `getLists` | Get all contact lists |
| `createList` | Create new contact list |
| `getList` | Get list details + contact count |
| `importContacts` | Bulk import contacts |
| `subscribe` | Add single contact |
| `unsubscribe` | Unsubscribe contact |
| `createEmailMessage` | Create email template |
| `createCampaign` | Create campaign |
| `sendCampaign` | Send campaign immediately |
| `scheduleCampaign` | Schedule for later |
| `getCampaigns` | Get campaigns list |
| `getCampaignCommonStats` | Campaign statistics |
| `getSenderEmails` | Get verified sender emails |
| `cancelCampaign` | Cancel scheduled campaign |
| `deleteCampaign` | Delete campaign |

---

## 📁 Project Structure

```
~/.openclaw/skills/selzy/
├── SKILL.md           # Main skill file (loaded by OpenClaw)
├── README.md          # This documentation
├── TEST_CHECKLIST.md  # Pre-use testing guide
└── PUBLISH.md         # Publication instructions
```

---

## 🆘 Troubleshooting

### API Key Not Working
```bash
# Test API connection
curl "https://api.selzy.com/en/api/getLists?format=json&api_key=YOUR_KEY"
```

Expected: `{"result": [...]}`  
If error: Check API key in Selzy dashboard

### Campaign Not Sending
1. Verify sender email is confirmed: `getSenderEmails`
2. Check list has contacts: `getList(list_id=X)`
3. Verify campaign status: `getCampaigns`

### Rate Limited
- Wait 1 hour before creating next campaign
- Contact Selzy support if account blocked

---

## 📊 Metrics

- **Version:** 2.3
- **Tested methods:** 15+
- **Campaigns sent:** 2+
- **Deliverability:** 100%
- **Languages:** EN

---

## 📝 License

MIT License — see [LICENSE](LICENSE)

---

## 🔗 Links

- Selzy API Docs: https://selzy.com/en/support/api/
- Selzy Registration: https://selzy.com/en/registration/

---

## 中文说明

# ✉️ 适用于 OpenClaw 的 Selzy 邮件营销技能

功能完整的邮件营销技能，通过 Selzy API 管理营销活动。直接在聊天中创建营销活动、管理联系人并分析结果。

## 🚀 快速开始

### 1. 获取 Selzy API 密钥

1. 在 [selzy.com](https://selzy.com/en/registration/) 注册
2. 进入 Account Settings → API
3. 复制你的 API 密钥

### 2. 安装技能（已全局安装）

该技能已安装在系统中。你只需添加 API 密钥即可。

### 3. 将 API 密钥添加到配置中

```bash
# Open OpenClaw config
nano ~/.openclaw/openclaw.json

# Add to env section:
{
  "env": {
    "SELZY_API_KEY": "your_64_character_api_key"
  }
}

# Restart Gateway
openclaw gateway restart
```

### 4. 测试

向你的智能体提问：
```
Show my contact lists in Selzy
```

或：
```
What's the stats on my last campaign?
```

---

## 📋 功能特性

### 联系人管理
- ✅ 查看所有联系人列表
- ✅ 创建新列表
- ✅ 批量导入联系人
- ✅ 添加单个订阅者
- ✅ 退订联系人
- ✅ 自定义字段（公司、电话等）

### 营销活动
- ✅ 创建邮件模板
- ✅ 即时发送
- ✅ 定时发送
- ✅ 取消已排期的营销活动
- ✅ A/B 测试（通过创建多个营销活动实现）

### 分析
- ✅ 营销活动统计（打开、点击、退订）
- ✅ 计算指标（打开率、点击率、退信率）
- ✅ 与往期营销活动对比
- ✅ 实时监控

### 安全
- ⚠️ **未经明确确认绝不发送营销活动**
- ⚠️ 发送前验证发件人域名
- ⚠️ 不在日志中暴露 API 密钥

---

## 💡 使用示例

### 创建营销活动

```
Create a campaign for VIP customers with subject "Exclusive Offer"
Text: Hello! Just for you — 30% off all services until end of week.
Send now.
```

**智能体将：**
1. 找到 "VIP Customers" 列表
2. 创建邮件消息
3. 创建营销活动
4. 在发送前**请求确认**
5. 在你回复 "yes" 或 "confirm" 后发送

### 排期一场网络研讨会

```
Schedule webinar invitation "How to Get Rich in the Galaxy"
Date: tomorrow, 19:00 Belgrade time
Link: https://t.me/abcandy
Subject: You're invited!
```

**智能体将：**
1. 创建邮件模板
2. 创建带排期时间的营销活动
3. 请求确认
4. 在指定时间发送

### 查看统计

```
Show stats for my last campaign
```

**智能体将：**
1. 获取最近一场营销活动
2. 拉取统计数据
3. 计算打开率、点击率
4. 与行业基准对比展示

---

## ⚠️ 重要：使用前必读

### v2.1 已修复的错误：营销活动发送给了错误的收件人

**问题：** 如果你创建营销活动时没有明确指定 `list_id`，Selzy 只会发送给**仅 1 个联系人**（默认行为），而不是你的整个列表。

**解决方案：** 始终遵循以下工作流：
1. 调用 `getLists` → 获取正确的 `list_id` 并核实联系人数量
2. 将 `list_id` 传给 `createEmailMessage`（必填参数）
3. 在调用 `createCampaign` **之前**核实收件人数量符合预期
4. 在发送前获得用户的明确确认

**这影响所有用户。** 修复在于工作流，而非 API。

### 速率限制警告（v2.3）

**真实事件（2026-02-25）：** 一名用户在**几分钟内发送了 35 场营销活动**。Selzy 封禁了该账号。

**当前限制：** **每小时最多创建 1 场营销活动**

- 通用 API：1200 请求/分钟（读操作）
- 营销活动创建：每小时 1 场（欺诈检测）
- 在 <5 分钟内突发 35 场营销活动 = 立即封禁

**预防措施：**
- 在两次 `createCampaign` 调用之间等待 1 小时
- 切勿在没有速率限制的情况下自动化批量创建营销活动
- 监控 API 响应：`count=0` = 危险信号

---

## 🔧 支持的 Selzy API 方法

| 方法 | 描述 |
|--------|-------------|
| `getLists` | 获取所有联系人列表 |
| `createList` | 创建新的联系人列表 |
| `getList` | 获取列表详情 + 联系人数量 |
| `importContacts` | 批量导入联系人 |
| `subscribe` | 添加单个联系人 |
| `unsubscribe` | 退订联系人 |
| `createEmailMessage` | 创建邮件模板 |
| `createCampaign` | 创建营销活动 |
| `sendCampaign` | 立即发送营销活动 |
| `scheduleCampaign` | 排期稍后发送 |
| `getCampaigns` | 获取营销活动列表 |
| `getCampaignCommonStats` | 营销活动统计 |
| `getSenderEmails` | 获取已验证的发件人邮箱 |
| `cancelCampaign` | 取消已排期的营销活动 |
| `deleteCampaign` | 删除营销活动 |

---

## 📁 项目结构

```
~/.openclaw/skills/selzy/
├── SKILL.md           # Main skill file (loaded by OpenClaw)
├── README.md          # This documentation
├── TEST_CHECKLIST.md  # Pre-use testing guide
└── PUBLISH.md         # Publication instructions
```

---

## 🆘 故障排查

### API 密钥不可用
```bash
# Test API connection
curl "https://api.selzy.com/en/api/getLists?format=json&api_key=YOUR_KEY"
```

预期：`{"result": [...]}`  
若报错：检查 Selzy 控制台中的 API 密钥

### 营销活动未发送
1. 确认发件人邮箱已验证：`getSenderEmails`
2. 检查列表是否有联系人：`getList(list_id=X)`
3. 验证营销活动状态：`getCampaigns`

### 被限速
- 在创建下一场营销活动前等待 1 小时
- 若账号被封禁，联系 Selzy 支持

---

## 📊 指标

- **版本：** 2.3
- **已测试方法：** 15+
- **已发送营销活动：** 2+
- **送达率：** 100%
- **语言：** EN

---

## 📝 许可证

MIT 许可证 — 参见 [LICENSE](LICENSE)

---

## 🔗 链接

- Selzy API Docs: https://selzy.com/en/support/api/
- Selzy Registration: https://selzy.com/en/registration/
