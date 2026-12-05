---
name: competitor-watch
description: |
  在您的竞争对手的客户发货之前了解您的竞争对手发货的产品。自动监控竞争对手网站、产品页面、定价、内容和社交存在。检测变化、提取新功能、跟踪定价更新并通过易于理解的摘要提醒您。您的经纪人全天候 (24/7) 观看比赛，以便您可以专注于建设。配置竞争对手等级（激烈的竞争对手获得深度监控，邻近的竞争对手获得高级别），设置检查频率，定义警报阈值，并接收智能差异，突出显示真正重要的内容。在建立竞争情报、跟踪产品发布、监控价格变化或保持领先市场走势时使用。
description_en: "Know what your competitors ship before their customers do. Automatically monitor competitor websites, product pages, pricing, content, and social presence. Detect changes, extract new features, track pricing updates, and alert you with easy-to-understand summaries. Your agent watches the competition 24/7 so you can focus on building. Configure competitor tiers (intense competitors get deep monitoring, adjacent competitors get high-level), set check frequency, define alert thresholds, and receive smart diffs that highlight what really matters. Use when building competitive intelligence, tracking product launches, monitoring price changes, or staying ahead of market moves."
description_ar: "اعرف ما يشحنه منافسوك قبل أن يشحنه منافسوك لعملائهم. راقب مواقع المنافسين وصفحات المنتجات والتسعير والمحتوى والحضور الاجتماعي تلقائيًا. اكتشف التغييرات، واستخرج الميزات الجديدة، وتتبّع تحديثات التسعير، ونبّهك عبر ملخصات سهلة الفهم. يراقب وسيطك المنافسة على مدار الساعة (24/7) لتتمكن من التركيز على البناء. هيّئ مستويات المنافسين (المنافس الشرس يحصل على مراقبة عميقة، والمنافس المجاور على مستوى عالٍ)، واضبط تكرار الفحص، وحدد عتبات التنبيه، واستقبل فروقات ذكية تُبرز ما يهم فعلًا. استخدمه عند بناء استخبارات تنافسية، أو تتبع إطلاق المنتجات، أو مراقبة تغيرات الأسعار، أو البقاء متقدمًا على تحركات السوق."
description_ms: "Ketahui produk yang dihantar oleh pesaing anda sebelum pelanggan pesaing anda menerimanya. Pantau laman web pesaing, halaman produk, harga, kandungan dan kehadiran sosial secara automatik. Kesan perubahan, ekstrak ciri baharu, jejaki kemas kini harga dan beri amaran melalui ringkasan yang mudah difahami. Broker anda menonton perlawanan 24/7 supaya anda boleh fokus membina. Konfigurasikan tahap pesaing (pesaing sengit mendapat pemantauan mendalam, pesaing berdekatan mendapat tahap tinggi), Tetapan kekerapan semakan, tentukan ambang amaran, dan terima perbezaan pintar yang menyerlahkan perkara yang benar-benar penting. Gunakan semasa membina risikan persaingan, menjejaki pelancaran produk, memantau perubahan harga atau kekal mendahului pergerakan pasaran."
description_vi: "Biết sản phẩm mà đối thủ của bạn giao trước khi khách hàng của đối thủ nhận hàng. Tự động giám sát trang web, trang sản phẩm, giá cả, nội dung và hiện diện xã hội của đối thủ. Phát hiện thay đổi, trích xuất tính năng mới, theo dõi cập nhật giá và nhắc bạn bằng bản tóm tắt dễ hiểu. Broker của bạn theo dõi trận đấu 24/7 để bạn có thể tập trung vào việc xây dựng. Cấu hình cấp đối thủ (đối thủ gay gắt được giám sát sâu, đối thủ lân cận được giám sát cấp cao), tần suất kiểm tra Cài đặt, xác định ngưỡng cảnh báo và nhận khác biệt thông minh làm nổi bật những gì thực sự quan trọng. Dùng khi xây dựng tình báo cạnh tranh, theo dõi ra mắt sản phẩm, giám sát thay đổi giá hoặc dẫn trước xu hướng thị trường."
metadata:
  clawdbot:
    emoji: "🔍"
    requires:
      skills: []
---

# Competitor Watch — Your 24/7 Competitive Intelligence Agent

**They ship a feature. You know in minutes, not weeks.**

Competitor Watch monitors your competitive landscape automatically—websites, product pages, pricing, blog posts, social accounts—and alerts you when something changes. No more finding out your rival launched that feature you've been building after their customers already know about it.

**What makes it different:** Tiered monitoring (fierce rivals get deep tracking, adjacents get high-level), intelligent diffing (highlights what matters, filters noise), and digestible summaries that tell you *so what* instead of dumping raw HTML changes.

## The Problem

You're a founder or product leader. You have 3-5 direct competitors and maybe a dozen companies in adjacent spaces. They're all shipping, pricing, pivoting, and posting. You check manually when you remember (usually when a customer mentions it). By the time you notice a major move, it's too late to react strategically.

Manual competitive intelligence doesn't scale. Bookmarking competitor URLs and checking them weekly doesn't work. You need an agent that watches constantly and only interrupts when something actually matters.

## What It Does

- **Website Monitoring**: Track homepage, product pages, pricing pages, docs
- **Change Detection**: Smart diffing that filters out timestamps, session IDs, ads
- **Content Extraction**: Pull new blog posts, feature announcements, case studies
- **Pricing Tracking**: Detect price changes, plan additions, new tiers
- **Social Listening**: Monitor Twitter/LinkedIn for major announcements
- **Tiered Tracking**: Deep monitoring for direct rivals, high-level for adjacents
- **Smart Alerts**: Summaries that tell you *what changed* and *why it matters*

## Setup

1. Run `scripts/setup.sh` to initialize config and data directories
2. Edit `~/.config/competitor-watch/config.json` with your competitive landscape
3. Add competitors: `scripts/add-competitor.sh "CompanyName" https://example.com --tier=fierce`
4. Test monitoring: `scripts/check.sh --dry-run`
5. Set up cron or heartbeat: Run `check.sh` every 30-60 minutes

## Config

Config lives at `~/.config/competitor-watch/config.json`. See `config.example.json` for full schema.

Key sections:
- **competitors** — List of companies to track (name, URLs, tier, tags)
- **tiers** — Define monitoring depth (fierce, important, watching, adjacent)
- **monitoring** — What to track (pages, content, pricing, social)
- **diffing** — Change detection settings (ignore patterns, similarity threshold)
- **alerts** — When and how to notify (min change size, cooldown, channel)
- **scheduling** — Check frequency per tier

### Tiered Monitoring

**Fierce** (direct competitors in every deal):
- Check every 30 minutes
- Monitor: pricing, features, docs, blog, social
- Alert on: any meaningful change
- Keep: 90 days of snapshots

**Important** (frequent competitive overlap):
- Check every 2 hours
- Monitor: pricing, features, blog
- Alert on: medium+ changes
- Keep: 30 days of snapshots

**Watching** (potential future threat):
- Check daily
- Monitor: homepage, blog
- Alert on: major changes only
- Keep: 14 days of snapshots

**Adjacent** (different market, relevant trends):
- Check weekly
- Monitor: blog, major announcements
- Alert on: significant pivots or launches
- Keep: 7 days of snapshots

## Scripts

| Script | Purpose |
|--------|---------|
| `scripts/setup.sh` | Initialize config and data directories |
| `scripts/add-competitor.sh` | Add a competitor (interactive or flags) |
| `scripts/check.sh` | Run monitoring sweep (all or specific tier) |
| `scripts/diff.sh` | Compare snapshots, generate change report |
| `scripts/report.sh` | Format digest of recent changes |

All scripts support `--dry-run` for testing without storing snapshots.

## Monitoring Cycle

Run `scripts/check.sh` on schedule (cron or heartbeat). The check:
1. Loads competitor list filtered by tier schedule
2. Fetches each configured URL (web_fetch or browser if needed)
3. Stores snapshot with timestamp
4. Compares to previous snapshot (calls `diff.sh`)
5. Scores change significance (text diff size, pricing changes, new sections)
6. Generates alert if threshold met
7. Updates last-check timestamp and change log

## Diffing Logic

`diff.sh` does intelligent comparison:

**Filters out noise:**
- Timestamps, session IDs, cache busters (`?v=123`)
- Dynamic ad content, tracking pixels
- Social share counts, "Last updated" dates
- Common CMS artifacts

**Highlights signal:**
- New product sections or features
- Pricing/plan changes (keyword matching)
- Added/removed navigation items
- New blog posts or case studies
- Significant text additions (>200 words)

**Change scoring:**
- Minor: <5% content change, cosmetic updates → No alert
- Medium: 5-15% change, new blog post → Alert if Important+ tier
- Major: >15% change, pricing update, new product section → Always alert
- Critical: Explicit keywords ("launching", "announcing", "now available") → Urgent alert

## Alerts

When a meaningful change is detected, `report.sh` generates a summary:

```
🚨 COMPETITOR CHANGE: Acme Corp (fierce rival)

Page: https://acme.com/pricing
Detected: 2026-02-11 13:45 EST
Change: MAJOR (pricing update + new tier)

What changed:
• New "Enterprise" tier added at $999/mo
• "Pro" tier price increased from $49 to $79 (+61%)
• Added "Custom AI workflows" feature to all plans

Raw diff: ~/.config/competitor-watch/data/snapshots/acme-corp/pricing/diff-2026-02-11-1345.txt

—
View full snapshot: check.sh --snapshot acme-corp pricing
```

Alerts respect cooldown (don't spam on every tiny update) and tier settings.

## Adding Competitors

Interactive mode:
```bash
scripts/add-competitor.sh
# Prompts for: name, homepage, tier, pages to track, tags
```

Flag mode:
```bash
scripts/add-competitor.sh "Acme Corp" https://acme.com \
  --tier fierce \
  --pages pricing,features,blog \
  --tags "direct-competitor,ai-tools" \
  --twitter @acmecorp
```

## Managing Competitors

```bash
# List all
scripts/check.sh --list

# Check specific competitor
scripts/check.sh --competitor "Acme Corp"

# Check tier only
scripts/check.sh --tier fierce

# View change history
scripts/report.sh --competitor "Acme Corp" --days 30

# Update tier
# (Edit ~/.config/competitor-watch/config.json, or re-run add-competitor)
```

## Data Files

```
~/.config/competitor-watch/
├── config.json              # Competitor list and settings
├── data/
│   ├── snapshots/
│   │   ├── acme-corp/
│   │   │   ├── pricing/
│   │   │   │   ├── 2026-02-11-1000.txt
│   │   │   │   ├── 2026-02-11-1030.txt
│   │   │   │   └── diff-2026-02-11-1030.txt
│   │   │   └── features/...
│   │   └── competitor-b/...
│   ├── change-log.json      # All detected changes
│   ├── last-checks.json     # When each URL was last checked
│   └── alert-history.json   # Sent alerts (for cooldown)
└── reports/
    └── daily-digest-2026-02-11.md
```

## Scheduling

### Cron (recommended for production)
```bash
# Check fierce rivals every 30 min
*/30 * * * * /path/to/skills/competitor-watch/scripts/check.sh --tier fierce

# Check important every 2 hours
0 */2 * * * /path/to/skills/competitor-watch/scripts/check.sh --tier important

# Daily digest report at 9 AM
0 9 * * * /path/to/skills/competitor-watch/scripts/report.sh --daily
```

### Heartbeat (for integrated monitoring)
Add to your `HEARTBEAT.md`:
```markdown
## Competitor Watch
- Run `skills/competitor-watch/scripts/check.sh --tier fierce` (if >30 min since last)
- Check alert-history.json for unsent alerts
```

## Integration with Clawdbot

Alerts can be sent via:
- **Telegram/Discord/Slack**: Direct message with summary
- **File**: Write report to workspace, mention in next interaction
- **Heartbeat**: Surface in proactive check ("Acme Corp updated pricing")

## Best Practices

**Tier carefully:**
- Only 2-3 competitors should be "fierce" (high monitoring cost)
- Use "important" for companies in 30%+ of deals
- "Watching" for emerging threats or fast-growing startups
- "Adjacent" for market signals, not tactical intel

**Focus on delta:**
- You don't need to read their entire website daily
- The diff is the product—new features, pricing changes, messaging shifts
- Archive old snapshots after tier retention window

**Combine with human intel:**
- Competitor Watch automates the tedious part (checking URLs)
- You still need: sales call notes, customer chatter, market analysis
- Use this skill to ensure you never miss the *public* signals

**Avoid over-alerting:**
- Set thresholds appropriate to tier (minor changes on fierce rivals OK, but only major for adjacents)
- Use cooldown periods (don't alert twice in 6 hours for same page)
- Weekly digest > real-time spam for lower tiers

## Use Cases

**Product team:**
- Track feature launches → Validate roadmap prioritization
- Monitor docs/changelogs → Understand their capabilities
- Watch integrations page → Know their ecosystem moves

**Sales/GTM:**
- Pricing changes → Update battlecards and objection handling
- New case studies → Understand their positioning and wins
- Messaging shifts → Adjust competitive positioning

**Marketing:**
- Content velocity → Benchmark publishing cadence
- Campaign themes → Spot market narrative shifts
- Social engagement → Understand what resonates

**Founders:**
- High-level awareness without daily manual checking
- React strategically to major moves (launches, pivots, funding)
- Focus on building, not obsessing over competitors

## Privacy & Ethics

- Only monitors **public** web content
- Respects robots.txt and rate limits
- No scraping of authenticated/paywalled content
- No impersonation or deceptive data collection
- Use for competitive intelligence, not corporate espionage

## Future Enhancements

- **Social listening**: Twitter/LinkedIn post monitoring (beyond just checking profile)
- **GitHub tracking**: Public repo commits, release notes, contributor activity
- **Product Hunt launches**: Auto-add when competitor ships on PH
- **App store monitoring**: iOS/Android app updates, rating changes
- **Job postings**: Track hiring (eng roles = product expansion signals)
- **LLM-powered summaries**: GPT-4 analysis of change significance
- **Slack/Discord webhooks**: Push alerts to team channels
- **Browser automation**: Handle JS-heavy sites that web_fetch can't parse

---

**Know what they're shipping. Before their customers do.**

---

## 中文说明

# Competitor Watch — 您的全天候竞争情报代理

**他们发布了一项功能。你在几分钟内就能知道，而不是几周后。**

Competitor Watch 自动监控你的竞争格局——网站、产品页面、定价、博客文章、社交账号——并在发生变化时提醒你。再也不会在对手的客户都已知晓之后，才发现竞争对手发布了你一直在做的那个功能。

**它的与众不同之处：** 分级监控（激烈的对手获得深度跟踪，邻近的对手获得高层级概览）、智能差异比对（突出重要内容，过滤噪音），以及易于消化的摘要，告诉你*这意味着什么*，而不是堆砌原始的 HTML 变更。

## 问题所在

你是一位创始人或产品负责人。你有 3-5 个直接竞争对手，也许还有十几家邻近领域的公司。他们都在发布产品、调整定价、转型和发帖。你只在想起来的时候手动查看（通常是客户提起的时候）。等你注意到一个重大动作时，已经来不及做出战略反应了。

手动竞争情报无法规模化。把竞争对手的 URL 加入书签每周查看一次并不奏效。你需要一个持续监控、只在真正重要时才打断你的代理。

## 它做什么

- **网站监控**：跟踪主页、产品页、定价页、文档
- **变化检测**：智能差异比对，过滤掉时间戳、会话 ID、广告
- **内容提取**：拉取新的博客文章、功能公告、案例研究
- **定价跟踪**：检测价格变化、套餐新增、新的层级
- **社交监听**：监控 Twitter/LinkedIn 上的重大公告
- **分级跟踪**：对直接对手深度监控，对邻近对手高层级概览
- **智能警报**：摘要告诉你*发生了什么变化*以及*为什么重要*

## 设置

1. 运行 `scripts/setup.sh` 初始化配置和数据目录
2. 编辑 `~/.config/competitor-watch/config.json` 填入你的竞争格局
3. 添加竞争对手：`scripts/add-competitor.sh "CompanyName" https://example.com --tier=fierce`
4. 测试监控：`scripts/check.sh --dry-run`
5. 设置 cron 或 heartbeat：每 30-60 分钟运行一次 `check.sh`

## 配置

配置位于 `~/.config/competitor-watch/config.json`。完整 schema 见 `config.example.json`。

关键部分：
- **competitors** — 要跟踪的公司列表（名称、URL、层级、标签）
- **tiers** — 定义监控深度（fierce、important、watching、adjacent）
- **monitoring** — 跟踪什么（页面、内容、定价、社交）
- **diffing** — 变化检测设置（忽略模式、相似度阈值）
- **alerts** — 何时以及如何通知（最小变化量、冷却时间、渠道）
- **scheduling** — 每个层级的检查频率

### 分级监控

**Fierce**（每笔交易中都会遇到的直接竞争对手）：
- 每 30 分钟检查
- 监控：定价、功能、文档、博客、社交
- 警报触发：任何有意义的变化
- 保留：90 天快照

**Important**（频繁的竞争重叠）：
- 每 2 小时检查
- 监控：定价、功能、博客
- 警报触发：中等以上变化
- 保留：30 天快照

**Watching**（潜在的未来威胁）：
- 每天检查
- 监控：主页、博客
- 警报触发：仅重大变化
- 保留：14 天快照

**Adjacent**（不同市场，但有相关趋势）：
- 每周检查
- 监控：博客、重大公告
- 警报触发：重大转型或发布
- 保留：7 天快照

## 脚本

| 脚本 | 用途 |
|--------|---------|
| `scripts/setup.sh` | 初始化配置和数据目录 |
| `scripts/add-competitor.sh` | 添加竞争对手（交互式或使用标志） |
| `scripts/check.sh` | 运行监控扫描（全部或特定层级） |
| `scripts/diff.sh` | 比较快照，生成变化报告 |
| `scripts/report.sh` | 格式化近期变化摘要 |

所有脚本都支持 `--dry-run` 以便测试而不存储快照。

## 监控周期

按计划运行 `scripts/check.sh`（cron 或 heartbeat）。检查流程：
1. 加载按层级计划过滤的竞争对手列表
2. 抓取每个配置的 URL（web_fetch，必要时使用 browser）
3. 存储带时间戳的快照
4. 与上一个快照比较（调用 `diff.sh`）
5. 评估变化的重要性（文本差异大小、定价变化、新章节）
6. 若达到阈值则生成警报
7. 更新最后检查时间戳和变更日志

## 差异比对逻辑

`diff.sh` 进行智能比较：

**过滤掉噪音：**
- 时间戳、会话 ID、缓存破坏参数（`?v=123`）
- 动态广告内容、跟踪像素
- 社交分享数、"Last updated" 日期
- 常见的 CMS 痕迹

**突出信号：**
- 新的产品章节或功能
- 定价/套餐变化（关键词匹配）
- 新增/移除的导航项
- 新的博客文章或案例研究
- 显著的文本新增（>200 词）

**变化评分：**
- 轻微：<5% 内容变化，外观更新 → 不警报
- 中等：5-15% 变化，新博客文章 → 若为 Important+ 层级则警报
- 重大：>15% 变化、定价更新、新产品章节 → 总是警报
- 严重：明确的关键词（"launching"、"announcing"、"now available"）→ 紧急警报

## 警报

当检测到有意义的变化时，`report.sh` 生成摘要：

```
🚨 COMPETITOR CHANGE: Acme Corp (fierce rival)

Page: https://acme.com/pricing
Detected: 2026-02-11 13:45 EST
Change: MAJOR (pricing update + new tier)

What changed:
• New "Enterprise" tier added at $999/mo
• "Pro" tier price increased from $49 to $79 (+61%)
• Added "Custom AI workflows" feature to all plans

Raw diff: ~/.config/competitor-watch/data/snapshots/acme-corp/pricing/diff-2026-02-11-1345.txt

—
View full snapshot: check.sh --snapshot acme-corp pricing
```

警报遵循冷却时间（不会在每次微小更新时刷屏）和层级设置。

## 添加竞争对手

交互模式：
```bash
scripts/add-competitor.sh
# Prompts for: name, homepage, tier, pages to track, tags
```

标志模式：
```bash
scripts/add-competitor.sh "Acme Corp" https://acme.com \
  --tier fierce \
  --pages pricing,features,blog \
  --tags "direct-competitor,ai-tools" \
  --twitter @acmecorp
```

## 管理竞争对手

```bash
# List all
scripts/check.sh --list

# Check specific competitor
scripts/check.sh --competitor "Acme Corp"

# Check tier only
scripts/check.sh --tier fierce

# View change history
scripts/report.sh --competitor "Acme Corp" --days 30

# Update tier
# (Edit ~/.config/competitor-watch/config.json, or re-run add-competitor)
```

## 数据文件

```
~/.config/competitor-watch/
├── config.json              # Competitor list and settings
├── data/
│   ├── snapshots/
│   │   ├── acme-corp/
│   │   │   ├── pricing/
│   │   │   │   ├── 2026-02-11-1000.txt
│   │   │   │   ├── 2026-02-11-1030.txt
│   │   │   │   └── diff-2026-02-11-1030.txt
│   │   │   └── features/...
│   │   └── competitor-b/...
│   ├── change-log.json      # All detected changes
│   ├── last-checks.json     # When each URL was last checked
│   └── alert-history.json   # Sent alerts (for cooldown)
└── reports/
    └── daily-digest-2026-02-11.md
```

## 调度

### Cron（生产环境推荐）
```bash
# Check fierce rivals every 30 min
*/30 * * * * /path/to/skills/competitor-watch/scripts/check.sh --tier fierce

# Check important every 2 hours
0 */2 * * * /path/to/skills/competitor-watch/scripts/check.sh --tier important

# Daily digest report at 9 AM
0 9 * * * /path/to/skills/competitor-watch/scripts/report.sh --daily
```

### Heartbeat（用于集成监控）
添加到你的 `HEARTBEAT.md`：
```markdown
## Competitor Watch
- Run `skills/competitor-watch/scripts/check.sh --tier fierce` (if >30 min since last)
- Check alert-history.json for unsent alerts
```

## 与 Clawdbot 集成

警报可以通过以下方式发送：
- **Telegram/Discord/Slack**：附带摘要的直接消息
- **文件**：将报告写入工作区，在下次交互时提及
- **Heartbeat**：在主动检查中呈现（"Acme Corp updated pricing"）

## 最佳实践

**谨慎分级：**
- 只有 2-3 个竞争对手应被列为 "fierce"（监控成本高）
- 对出现在 30%+ 交易中的公司使用 "important"
- 对新兴威胁或快速增长的初创公司使用 "watching"
- 对市场信号（而非战术情报）使用 "adjacent"

**关注增量：**
- 你不需要每天阅读他们的整个网站
- 差异才是产品价值——新功能、定价变化、信息传达的转变
- 在层级保留窗口期过后归档旧快照

**与人工情报结合：**
- Competitor Watch 自动化繁琐的部分（检查 URL）
- 你仍然需要：销售通话记录、客户议论、市场分析
- 使用此技能确保你永不错过*公开*信号

**避免过度警报：**
- 根据层级设置适当阈值（激烈对手的轻微变化可以警报，但邻近对手仅在重大时警报）
- 使用冷却期（不要在 6 小时内对同一页面警报两次）
- 对较低层级，每周摘要 > 实时刷屏

## 使用场景

**产品团队：**
- 跟踪功能发布 → 验证路线图优先级
- 监控文档/变更日志 → 了解他们的能力
- 关注集成页面 → 掌握他们的生态系统动向

**销售/GTM：**
- 定价变化 → 更新竞争对比卡和异议处理
- 新案例研究 → 了解他们的定位和成功案例
- 信息传达转变 → 调整竞争定位

**市场营销：**
- 内容产出速度 → 对标发布节奏
- 活动主题 → 发现市场叙事转变
- 社交互动 → 了解什么能引起共鸣

**创始人：**
- 高层级感知，无需每天手动检查
- 对重大动作（发布、转型、融资）做出战略反应
- 专注于建设，而不是痴迷于竞争对手

## 隐私与道德

- 仅监控**公开**网络内容
- 遵守 robots.txt 和速率限制
- 不抓取需认证/付费墙后的内容
- 不进行冒充或欺骗性数据收集
- 用于竞争情报，而非商业间谍活动

## 未来增强

- **社交监听**：Twitter/LinkedIn 帖子监控（超越仅检查个人资料）
- **GitHub 跟踪**：公开仓库提交、发布说明、贡献者活动
- **Product Hunt 发布**：竞争对手在 PH 发布时自动添加
- **应用商店监控**：iOS/Android 应用更新、评分变化
- **招聘信息**：跟踪招聘（工程岗位 = 产品扩张信号）
- **LLM 驱动的摘要**：用 GPT-4 分析变化的重要性
- **Slack/Discord webhook**：将警报推送到团队频道
- **浏览器自动化**：处理 web_fetch 无法解析的重 JS 网站

---

**了解他们正在发布什么。赶在他们的客户之前。**
