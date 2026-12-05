---
name: client-reporting
description: |
  使用 OpenClaw 为机构和自由职业者自动生成客户报告。从 Google Analytics、Google Search Console、社交媒体平台和自定义来源提取数据，以生成品牌每周/每月报告。通过电子邮件或 Slack 自动发送。在以下情况下使用：(1) 生成客户报告，(2) 提取分析数据用于报告，(3) 自动生成定期报告，(4) 创建品牌 PDF 或 HTML 报告，(5) 安排报告交付，或 (6) 随着时间的推移跟踪客户 KPI。
description_en: "Automatically generate client reports for agencies and freelancers with OpenClaw. Pull data from Google Analytics, Google Search Console, social media platforms, and custom sources to generate branded weekly/monthly reports. Send automatically via email or Slack. Use when: (1) generating client reports, (2) pulling analytics data for reports, (3) automating recurring reports, (4) creating branded PDF or HTML reports, (5) scheduling report delivery, or (6) tracking client KPIs over time."
description_ar: "أنشئ تقارير عملاء تلقائيًا للوكالات والمستقلين باستخدام OpenClaw. استخرج البيانات من Google Analytics وGoogle Search Console ومنصات التواصل الاجتماعي والمصادر المخصصة لإنشاء تقارير أسبوعية/شهرية تحمل العلامة التجارية. أرسلها تلقائيًا عبر البريد الإلكتروني أو Slack. يُستخدم في الحالات التالية: (1) إنشاء تقارير العملاء، (2) استخراج بيانات التحليلات للتقارير، (3) إنشاء تقارير دورية تلقائيًا، (4) إنشاء تقارير PDF أو HTML تحمل العلامة التجارية، (5) جدولة تسليم التقارير، أو (6) تتبع مؤشرات KPI للعملاء بمرور الوقت."
description_ms: "Gunakan OpenClaw untuk menjana laporan pelanggan secara automatik bagi agensi dan freelancer. Ekstrak data daripada Google Analytics, Google Search Console, platform media sosial dan sumber tersuai untuk menjana laporan mingguan/bulanan berjenama. Hantar secara automatik melalui e-mel atau Slack. Gunakan dalam situasi: (1) menjana laporan pelanggan, (2) mengekstrak data analitik untuk laporan, (3) menjana laporan berkala secara automatik, (4) mencipta laporan PDF atau HTML berjenama, (5) menjadualkan penghantaran laporan, atau (6) menjejak KPI pelanggan dari semasa ke semasa."
description_vi: "Sử dụng OpenClaw để tự động tạo báo cáo khách hàng cho cơ quan và người làm tự do. Trích xuất dữ liệu từ Google Analytics, Google Search Console, các nền tảng mạng xã hội và nguồn tùy chỉnh để tạo báo cáo hàng tuần/hàng tháng có thương hiệu. Tự động gửi qua email hoặc Slack. Dùng khi: (1) tạo báo cáo khách hàng, (2) trích xuất dữ liệu phân tích cho báo cáo, (3) tự động tạo báo cáo định kỳ, (4) tạo báo cáo PDF hoặc HTML có thương hiệu, (5) lên lịch gửi báo cáo, hoặc (6) theo dõi KPI khách hàng theo thời gian."

---

# Client Reporting Automation

Pull metrics from multiple sources, generate branded reports, and auto-deliver to clients. Built for agencies and freelancers who need consistent, professional reporting without manual work.

## Setup

### Dependencies

```bash
pip3 install requests jinja2
```

### API Keys (configure in `config.json`)

- **Google Analytics 4** — `GA4_PROPERTY_ID` + service account key
- **Google Search Console** — service account key (see seo-audit-suite references)
- **Social platforms** — same credentials as social-media-autopilot skill
- **SendGrid** — for email delivery (`SENDGRID_API_KEY`)

### Workspace

```
client-reports/
├── config.json           # Global settings, API keys
├── clients/              # Per-client configuration
│   └── client-name/
│       ├── config.json   # Client-specific settings (property IDs, branding)
│       ├── reports/      # Generated reports
│       └── data/         # Cached metrics data
├── templates/            # Report templates (Jinja2 HTML)
└── schedules.json        # Automated delivery schedule
```

Run `scripts/init-workspace.sh` to create this structure.

## Core Workflows

### 1. Add a Client

```bash
scripts/add-client.sh --name "acme-corp" --domain "acme.com" --email "ceo@acme.com"
```

Creates client directory with config template. Edit `clients/acme-corp/config.json` to add:
- GA4 property ID
- Search Console site URL
- Social media handles
- Branding (logo URL, brand colors)
- Report preferences (metrics to include, frequency)

### 2. Pull Metrics

Fetch fresh data for a client:

```bash
scripts/pull-metrics.sh --client "acme-corp"                    # All sources
scripts/pull-metrics.sh --client "acme-corp" --source ga4       # Google Analytics only
scripts/pull-metrics.sh --client "acme-corp" --source gsc       # Search Console only
scripts/pull-metrics.sh --client "acme-corp" --source social    # Social metrics
scripts/pull-metrics.sh --client "acme-corp" --period 30d       # Last 30 days
```

Data sources and metrics:

**Google Analytics 4:**
- Sessions, users, new users, bounce rate
- Top pages by views
- Traffic sources breakdown
- Conversion events
- Device/browser breakdown

**Google Search Console:**
- Total clicks, impressions, CTR, avg position
- Top queries by clicks
- Top pages by impressions
- Position changes vs previous period

**Social Media:**
- Followers/following changes
- Post engagement (likes, shares, comments)
- Top performing posts
- Reach/impressions

### 3. Generate Reports

```bash
scripts/generate-report.sh --client "acme-corp" --type monthly
scripts/generate-report.sh --client "acme-corp" --type weekly --format html
scripts/generate-report.sh --client "acme-corp" --type custom --metrics "traffic,rankings,social"
```

Report types:
- **weekly** — 7-day snapshot with week-over-week changes
- **monthly** — 30-day deep dive with month-over-month trends
- **quarterly** — 90-day strategic overview
- **custom** — pick specific metrics

Output formats:
- **Markdown** — default, good for Slack/email
- **HTML** — branded, professional, email-ready
- **PDF** — via HTML-to-PDF conversion (requires `wkhtmltopdf` or similar)

### 4. Auto-Deliver Reports

```bash
scripts/deliver-report.sh --client "acme-corp" --latest         # Send most recent
scripts/deliver-report.sh --client "acme-corp" --via email      # Email delivery
scripts/deliver-report.sh --client "acme-corp" --via slack      # Slack webhook
```

### 5. Schedule Recurring Reports

Configure in `schedules.json`:

```json
{
  "schedules": [
    {
      "client": "acme-corp",
      "type": "weekly",
      "day": "monday",
      "time": "09:00",
      "timezone": "America/Los_Angeles",
      "deliver_via": "email",
      "enabled": true
    },
    {
      "client": "acme-corp",
      "type": "monthly",
      "day_of_month": 1,
      "time": "09:00",
      "timezone": "America/Los_Angeles",
      "deliver_via": "email",
      "enabled": true
    }
  ]
}
```

Use with OpenClaw cron to automate: check schedules daily, generate and deliver due reports.

### 6. KPI Dashboard

Quick terminal dashboard for any client:

```bash
scripts/dashboard.sh --client "acme-corp"
```

Shows current period vs previous: traffic, rankings, social growth, conversions.

## Report Template System

Templates use Jinja2 and live in `templates/`:

```html
<!-- templates/monthly.html -->
<html>
<head><style>/* brand styles */</style></head>
<body>
  <h1>Monthly Report — {{ client.name }}</h1>
  <p>{{ period.start }} to {{ period.end }}</p>
  
  <h2>Traffic Overview</h2>
  <table>
    <tr><td>Sessions</td><td>{{ ga4.sessions }}</td><td>{{ ga4.sessions_change }}%</td></tr>
    <tr><td>Users</td><td>{{ ga4.users }}</td><td>{{ ga4.users_change }}%</td></tr>
  </table>
  
  <h2>Search Performance</h2>
  <!-- ... -->
</body>
</html>
```

Customize templates per client by placing overrides in `clients/<name>/templates/`.

## Cron Integration

- **Daily:** Pull fresh metrics for all active clients
- **Weekly:** Generate and deliver weekly reports (Monday AM)
- **Monthly:** Generate and deliver monthly reports (1st of month)
- **Quarterly:** Generate quarterly reviews

## References

- `references/ga4-setup.md` — Google Analytics 4 API setup and available metrics
- `references/report-customization.md` — How to customize templates and metrics
