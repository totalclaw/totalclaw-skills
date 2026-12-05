---
name: lead-gen-crm
description: |
  面向 OpenClaw 代理的端到端销售线索生成和 CRM 管道自动化。从网络搜索和目录中发现潜在客户，丰富联系数据，对潜在客户进行评分和资格鉴定，推送到 CRM（HubSpot、Pipedrive、Zoho），并运行自动电子邮件外展序列和后续跟进。在以下情况下使用：(1) 寻找新的潜在客户或潜在客户，(2) 通过电子邮件和公司信息丰富潜在客户数据，(3) 将潜在客户推送到 CRM，(4) 设置电子邮件外展活动，(5) 对潜在客户进行评分或筛选，(6) 管理销售渠道，或 (7) 自动执行后续序列。
description_en: "End-to-end sales lead generation and CRM pipeline automation for OpenClaw agents. Discover prospects from web search and directories, enrich contact data, score and qualify leads, push to CRM (HubSpot, Pipedrive, Zoho), and run automated email outreach sequences and follow-ups. Use when: (1) finding new prospects or leads, (2) enriching lead data with emails and company info, (3) pushing leads to CRM, (4) setting up email outreach campaigns, (5) scoring or qualifying leads, (6) managing the sales pipeline, or (7) automating follow-up sequences."
description_ar: "توليد عملاء محتملين شامل وأتمتة خط أنابيب CRM لوكلاء OpenClaw. يكتشف العملاء المحتملين من البحث على الويب والأدلة، ويثري بيانات الاتصال، ويقيّم العملاء المحتملين ويؤهلهم، ويدفعهم إلى CRM (HubSpot، Pipedrive، Zoho)، ويشغّل تسلسلات تواصل بريدي تلقائية ومتابعات. يُستخدم عندما: (1) تبحث عن عملاء محتملين أو عملاء جدد، (2) تثري بيانات العملاء المحتملين بالبريد ومعلومات الشركة، (3) تدفع العملاء المحتملين إلى CRM، (4) تُعد حملات تواصل بريدي، (5) تقيّم العملاء المحتملين أو تفرزهم، (6) تدير خط أنابيب المبيعات، أو (7) تؤتمت تسلسلات المتابعة."
description_ms: "Penyelesaian hujung ke hujung penjanaan petunjuk jualan dan automasi saluran CRM untuk ejen OpenClaw. Temui prospek daripada carian web dan direktori, perkayakan data hubungan, nilai dan kelayakan prospek, tolak ke CRM (HubSpot, Pipedrive, Zoho), dan jalankan urutan jangkauan e-mel automatik serta susulan. Gunakan apabila: (1) mencari prospek atau petunjuk baharu, (2) memperkayakan data prospek melalui e-mel dan maklumat syarikat, (3) menolak prospek ke CRM, (4) Tetapan kempen jangkauan e-mel, (5) menilai atau menapis prospek, (6) mengurus saluran jualan, atau (7) mengautomasikan urutan susulan."
description_vi: "Tự động hóa phễu CRM và tạo khách hàng tiềm năng bán hàng đầu-cuối cho đại lý OpenClaw. Khám phá khách hàng tiềm năng từ tìm kiếm web và danh bạ, làm phong phú dữ liệu liên hệ, chấm điểm và xác thực khách hàng tiềm năng, đẩy lên CRM (HubSpot, Pipedrive, Zoho), và chạy chuỗi email tiếp cận tự động và theo dõi. Sử dụng khi: (1) tìm khách hàng tiềm năng hoặc khách hàng tiềm năng mới, (2) làm phong phú dữ liệu khách hàng tiềm năng qua email và thông tin công ty, (3) đẩy khách hàng tiềm năng lên CRM, (4) Cài đặt chiến dịch tiếp cận qua email, (5) chấm điểm hoặc lọc khách hàng tiềm năng, (6) quản lý kênh bán hàng, hoặc (7) tự động hóa chuỗi theo dõi."

---

# Lead Gen + CRM Pipeline

Full lead generation pipeline — from discovery to CRM to outreach. Find prospects, enrich their data, qualify them, push to your CRM, and automate follow-up sequences.

## Setup

### Dependencies

```bash
pip3 install requests
```

### API Keys (configure in `config.json`)

- **Brave Search API** — lead discovery (already configured if web_search works)
- **Hunter.io** — email finding/verification (`HUNTER_API_KEY`, free 25 searches/mo)
- **HubSpot** — CRM integration (`HUBSPOT_API_KEY`)
- **Pipedrive** — CRM integration (`PIPEDRIVE_API_KEY` + `PIPEDRIVE_DOMAIN`)
- **Zoho** — CRM integration (`ZOHO_ACCESS_TOKEN`)
- **SendGrid or SMTP** — outreach emails (`SENDGRID_API_KEY` or SMTP config)

Not all are required — use what fits your stack.

### Workspace

```
lead-gen/
├── config.json           # API keys, CRM selection, scoring rules
├── leads/                # Lead database (JSON files)
│   ├── raw/              # Newly discovered leads
│   ├── enriched/         # Leads with contact data
│   ├── qualified/        # Scored and qualified
│   └── archived/         # Closed/rejected
├── campaigns/            # Outreach campaign configs
├── templates/            # Email templates
└── reports/              # Pipeline reports
```

Run `scripts/init-workspace.sh` to create this structure.

## Core Workflows

### 1. Lead Discovery

Find leads matching your ideal customer profile:

```bash
scripts/discover-leads.sh --query "ai agency owner" --count 20
scripts/discover-leads.sh --query "shopify store owner" --industry ecommerce --location "United States"
scripts/discover-leads.sh --directory yelp --category "marketing agencies" --location "Los Angeles"
```

Discovery sources:
- **Brave Search** — find companies/people matching criteria
- **Web scraping** — extract contact info from search results
- **Directory parsing** — structured business directories

Output: raw lead JSON files in `leads/raw/`.

### 2. Lead Enrichment

Add contact data and company info to raw leads:

```bash
scripts/enrich-lead.sh <lead-id>
scripts/enrich-leads.sh --batch raw    # Enrich all raw leads
```

Enrichment adds:
- **Email addresses** — via Hunter.io or pattern matching
- **Company info** — website, size, industry, tech stack
- **Social profiles** — LinkedIn, Twitter handles
- **Domain authority** — basic SEO metrics

### 3. Lead Scoring

Score leads based on configurable criteria:

```bash
scripts/score-leads.sh                  # Score all enriched leads
scripts/score-leads.sh --threshold 70   # Only qualify leads scoring 70+
```

Default scoring rubric (customizable in `config.json`):
- **Company size fit** (0-25) — matches your target
- **Industry match** (0-25) — in your target verticals
- **Email available** (0-20) — can reach them
- **Web presence** (0-15) — active website, social profiles
- **Tech signals** (0-15) — uses relevant technology

Leads scoring above threshold move to `leads/qualified/`.

### 4. CRM Integration

Push qualified leads to your CRM:

```bash
scripts/push-to-crm.sh <lead-id>
scripts/push-to-crm.sh --batch qualified   # Push all qualified leads
scripts/push-to-crm.sh --crm hubspot       # Override default CRM
```

Supported CRMs:
- **HubSpot** — creates contact + deal, sets pipeline stage
- **Pipedrive** — creates person + deal
- **Zoho** — creates lead record
- **CSV export** — fallback for any CRM via import

See `references/crm-setup.md` for per-CRM configuration.

### 5. Email Outreach

Run automated outreach campaigns with follow-ups:

```bash
scripts/create-campaign.sh --name "q1-outreach" --template cold-intro --leads qualified
scripts/send-campaign.sh --campaign "q1-outreach" --dry-run    # Preview first
scripts/send-campaign.sh --campaign "q1-outreach"              # Send for real
```

Campaign features:
- **Templates with variables** — personalized per lead
- **Multi-step sequences** — initial + 2-3 follow-ups
- **Delay between steps** — configurable (default 3 days)
- **Tracking** — opens, replies, bounces (via SendGrid)
- **Auto-pause** — stops sequence when lead replies
- **Human approval** — requires explicit approval before sending

**Critical: Never send without user approval.** `--dry-run` always first.

### 6. Pipeline Reports

```bash
scripts/pipeline-report.sh                 # Current pipeline summary
scripts/pipeline-report.sh --weekly        # Weekly activity report
scripts/pipeline-report.sh --conversion    # Conversion funnel metrics
```

## Email Templates

Store in `templates/` as JSON:

```json
{
  "name": "cold-intro",
  "subject": "Quick question about {company_name}",
  "body": "Hi {first_name},\n\nI noticed {company_name} is {personalization_hook}.\n\nWe help companies like yours {value_prop}.\n\nWould you be open to a quick chat this week?\n\nBest,\n{sender_name}",
  "follow_ups": [
    {
      "delay_days": 3,
      "subject": "Re: Quick question about {company_name}",
      "body": "Hi {first_name},\n\nJust following up on my previous note. {follow_up_hook}\n\nHappy to share more details if helpful.\n\nBest,\n{sender_name}"
    },
    {
      "delay_days": 7,
      "subject": "Last note from me",
      "body": "Hi {first_name},\n\nDon't want to be a pest — just one last check. If {value_prop_short} isn't a priority right now, no worries at all.\n\nIf timing changes, I'm here.\n\nBest,\n{sender_name}"
    }
  ]
}
```

## Safety & Compliance

- **CAN-SPAM / GDPR** — always include unsubscribe option
- **Rate limiting** — max 50 emails/day by default (configurable)
- **Bounce handling** — auto-remove bounced addresses
- **Never scrape emails from personal pages** — only business contacts
- **Always dry-run first** — no outreach without human review

## Cron Integration

- **Daily discovery** — run lead searches on schedule
- **Batch enrichment** — enrich new raw leads nightly
- **Follow-up sends** — check and send due follow-ups
- **Weekly pipeline report** — summarize funnel health

## References

- `references/crm-setup.md` — Setup guides for HubSpot, Pipedrive, Zoho
- `references/email-best-practices.md` — Deliverability, compliance, templates
- `references/scoring-customization.md` — How to tune the scoring model

---

## 中文说明

# 销售线索生成 + CRM 管道

完整的销售线索生成管道——从发现到 CRM 再到外展。发现潜在客户、丰富其数据、对其进行资格鉴定、推送到你的 CRM，并自动执行后续跟进序列。

## 设置

### 依赖

```bash
pip3 install requests
```

### API 密钥（在 `config.json` 中配置）

- **Brave Search API** — 线索发现（如果 web_search 可用则已配置）
- **Hunter.io** — 邮箱查找/验证（`HUNTER_API_KEY`，每月免费 25 次搜索）
- **HubSpot** — CRM 集成（`HUBSPOT_API_KEY`）
- **Pipedrive** — CRM 集成（`PIPEDRIVE_API_KEY` + `PIPEDRIVE_DOMAIN`）
- **Zoho** — CRM 集成（`ZOHO_ACCESS_TOKEN`）
- **SendGrid 或 SMTP** — 外展邮件（`SENDGRID_API_KEY` 或 SMTP 配置）

并非全部都是必需的——使用适合你技术栈的即可。

### 工作区

```
lead-gen/
├── config.json           # API keys, CRM selection, scoring rules
├── leads/                # Lead database (JSON files)
│   ├── raw/              # Newly discovered leads
│   ├── enriched/         # Leads with contact data
│   ├── qualified/        # Scored and qualified
│   └── archived/         # Closed/rejected
├── campaigns/            # Outreach campaign configs
├── templates/            # Email templates
└── reports/              # Pipeline reports
```

运行 `scripts/init-workspace.sh` 来创建此结构。

## 核心工作流程

### 1. 线索发现

查找符合你理想客户画像的线索：

```bash
scripts/discover-leads.sh --query "ai agency owner" --count 20
scripts/discover-leads.sh --query "shopify store owner" --industry ecommerce --location "United States"
scripts/discover-leads.sh --directory yelp --category "marketing agencies" --location "Los Angeles"
```

发现来源：
- **Brave Search** — 查找符合条件的公司/人员
- **网页抓取** — 从搜索结果中提取联系信息
- **目录解析** — 结构化的商业目录

输出：`leads/raw/` 中的原始线索 JSON 文件。

### 2. 线索丰富

为原始线索添加联系数据和公司信息：

```bash
scripts/enrich-lead.sh <lead-id>
scripts/enrich-leads.sh --batch raw    # Enrich all raw leads
```

丰富内容包括：
- **邮箱地址** — 通过 Hunter.io 或模式匹配
- **公司信息** — 网站、规模、行业、技术栈
- **社交资料** — LinkedIn、Twitter 账号
- **域名权威度** — 基本 SEO 指标

### 3. 线索评分

根据可配置的标准对线索评分：

```bash
scripts/score-leads.sh                  # Score all enriched leads
scripts/score-leads.sh --threshold 70   # Only qualify leads scoring 70+
```

默认评分准则（可在 `config.json` 中自定义）：
- **公司规模匹配度**（0-25）— 是否符合你的目标
- **行业匹配**（0-25）— 是否属于你的目标垂直领域
- **邮箱可用**（0-20）— 是否能够联系到他们
- **网络存在感**（0-15）— 活跃的网站、社交资料
- **技术信号**（0-15）— 使用相关技术

评分高于阈值的线索将移至 `leads/qualified/`。

### 4. CRM 集成

将合格线索推送到你的 CRM：

```bash
scripts/push-to-crm.sh <lead-id>
scripts/push-to-crm.sh --batch qualified   # Push all qualified leads
scripts/push-to-crm.sh --crm hubspot       # Override default CRM
```

支持的 CRM：
- **HubSpot** — 创建联系人 + 交易，设置管道阶段
- **Pipedrive** — 创建人员 + 交易
- **Zoho** — 创建线索记录
- **CSV 导出** — 适用于任何 CRM 的导入后备方案

有关每个 CRM 的配置，请参阅 `references/crm-setup.md`。

### 5. 邮件外展

运行带后续跟进的自动外展活动：

```bash
scripts/create-campaign.sh --name "q1-outreach" --template cold-intro --leads qualified
scripts/send-campaign.sh --campaign "q1-outreach" --dry-run    # Preview first
scripts/send-campaign.sh --campaign "q1-outreach"              # Send for real
```

活动功能：
- **带变量的模板** — 针对每个线索进行个性化
- **多步序列** — 初始邮件 + 2-3 次后续跟进
- **步骤间延迟** — 可配置（默认 3 天）
- **追踪** — 打开、回复、退信（通过 SendGrid）
- **自动暂停** — 当线索回复时停止序列
- **人工审批** — 发送前需要明确审批

**关键：未经用户审批切勿发送。** 始终先运行 `--dry-run`。

### 6. 管道报告

```bash
scripts/pipeline-report.sh                 # Current pipeline summary
scripts/pipeline-report.sh --weekly        # Weekly activity report
scripts/pipeline-report.sh --conversion    # Conversion funnel metrics
```

## 邮件模板

以 JSON 形式存储在 `templates/` 中：

```json
{
  "name": "cold-intro",
  "subject": "Quick question about {company_name}",
  "body": "Hi {first_name},\n\nI noticed {company_name} is {personalization_hook}.\n\nWe help companies like yours {value_prop}.\n\nWould you be open to a quick chat this week?\n\nBest,\n{sender_name}",
  "follow_ups": [
    {
      "delay_days": 3,
      "subject": "Re: Quick question about {company_name}",
      "body": "Hi {first_name},\n\nJust following up on my previous note. {follow_up_hook}\n\nHappy to share more details if helpful.\n\nBest,\n{sender_name}"
    },
    {
      "delay_days": 7,
      "subject": "Last note from me",
      "body": "Hi {first_name},\n\nDon't want to be a pest — just one last check. If {value_prop_short} isn't a priority right now, no worries at all.\n\nIf timing changes, I'm here.\n\nBest,\n{sender_name}"
    }
  ]
}
```

## 安全与合规

- **CAN-SPAM / GDPR** — 始终包含退订选项
- **速率限制** — 默认每天最多 50 封邮件（可配置）
- **退信处理** — 自动移除退信地址
- **切勿从个人页面抓取邮箱** — 仅限商业联系人
- **始终先运行 dry-run** — 未经人工审查不进行外展

## Cron 集成

- **每日发现** — 按计划运行线索搜索
- **批量丰富** — 每晚丰富新的原始线索
- **后续发送** — 检查并发送到期的后续跟进
- **每周管道报告** — 总结漏斗健康状况

## 参考

- `references/crm-setup.md` — HubSpot、Pipedrive、Zoho 的设置指南
- `references/email-best-practices.md` — 可送达性、合规性、模板
- `references/scoring-customization.md` — 如何调整评分模型
