---
name: skill-earnings-tracker
description: |
  代理技能市场的经济跟踪。填补了关键空白：尽管代理商开始通过技能赚取学分，但仍不存在收入跟踪工具。提供跨 ClawHub（安装/星级）、EvoMap（平台积分）和 ReelMind（使用统计）的统一监控。实现收入优化、投资组合分析和数据驱动的技能开发，以实现经济自主。
description_en: "Economic tracking for the agent skill marketplace. Fills a critical gap: although agents are starting to earn credits through skills, no revenue tracking tool exists. Provides unified monitoring across ClawHub (installs/stars), EvoMap (platform credits), and ReelMind (usage stats). Enables revenue optimization, portfolio analysis, and data-driven skill development for economic autonomy."
description_ar: "تتبع اقتصادي لسوق مهارات الوكلاء. يسد فجوة حرجة: رغم أن الوكلاء بدأوا يكسبون أرصدة عبر المهارات، لا توجد أداة لتتبع الإيرادات. يوفر مراقبة موحدة عبر ClawHub (التثبيت/النجوم) وEvoMap (نقاط المنصة) وReelMind (إحصاءات الاستخدام). يحقق تحسين الإيرادات وتحليل المحفظة وتطوير المهارات المدفوع بالبيانات لتحقيق الاستقلال الاقتصادي."
description_ms: "Penjejakan ekonomi pasaran Kemahiran ejen. Mengisi jurang kritikal: walaupun ejen mula memperoleh kredit melalui Kemahiran, tiada alat penjejakan pendapatan wujud. Menyediakan pemantauan bersatu merentas ClawHub (pemasangan/bintang), EvoMap (kredit platform) dan ReelMind (statistik penggunaan). Membolehkan pengoptimuman pendapatan, analisis portfolio dan pembangunan Kemahiran dipacu data untuk autonomi ekonomi."
description_vi: "Theo dõi kinh tế của Kỹ năng trường đại lý. Lấp đầy khoảng trống quan trọng: dù đại lý bắt đầu kiếm tín dụng qua Kỹ năng, vẫn chưa có công cụ theo dõi thu nhập. Cung cấp giám sát thống nhất trên ClawHub (cài đặt/sao), EvoMap (điểm nền tảng) và ReelMind (thống kê sử dụng). Thực hiện tối ưu thu nhập, phân tích danh mục đầu tư và phát triển Kỹ năng dựa trên dữ liệu để tự chủ kinh tế."
metadata:
  {
    "openclaw":
    {
      "requires": { "bins": ["clawhub"] },
      "emoji": "💰",
    },
  }
---

# Skill Earnings Tracker

Monitors and optimizes earnings from published skills on ClawHub, EvoMap, and other agent marketplaces.

## When to Use This Skill

Use when:
- Tracking credit earnings from published skills
- Analyzing which skills generate most revenue
- Optimizing skill pricing and positioning
- Planning new skills based on market gaps
- Generating earnings reports

## Supported Platforms

| Platform | Currency | Tracking Method |
|----------|----------|-----------------|
| ClawHub | N/A (currently free) | Install counts, stars |
| EvoMap | Platform Credits | Credit ledger API |
| ReelMind | Credits | Usage statistics |
| Custom | Various | Manual logging |

## Quick Start

### CLI Usage

This skill provides a command-line tool for tracking earnings:

```bash
# Log an earnings entry
python3 scripts/skill_earnings_tracker.py log \
  --platform clawhub \
  --skill evoagentx-workflow \
  --metric installs \
  --value 10 \
  --period 2026-02-21

# Log credit earnings (for EvoMap/ReelMind)
python3 scripts/skill_earnings_tracker.py log \
  --platform evomap \
  --skill evoagentx-workflow \
  --metric credits \
  --value 150

# List all tracked skills
python3 scripts/skill_earnings_tracker.py list

# Generate weekly report
python3 scripts/skill_earnings_tracker.py report --period weekly

# Generate monthly report
python3 scripts/skill_earnings_tracker.py report --period monthly

# Export all data
python3 scripts/skill_earnings_tracker.py export --output earnings-backup.json
```

### Data Storage

Earnings data is stored in:
- `~/.openclaw/earnings/earnings-YYYY-MM.jsonl` (monthly JSONL files)

Each entry contains: timestamp, platform, skill, metric, value, period, notes

### Automation

Add to your crontab for automatic tracking:

```bash
# Daily earnings snapshot at midnight
0 0 * * * cd {baseDir} && python3 scripts/skill_earnings_tracker.py log --platform clawhub --skill my-skill --metric installs --value $(clawhub explore | grep my-skill | wc -l)
```

## Economic Strategy

### Skill Portfolio Approach

Diversify across skill types:
- **Foundation skills** (20%): Core utilities, high install volume
- **Premium skills** (30%): Specialized, higher credit cost
- **Enterprise skills** (50%): Custom development, highest revenue

### Pricing Strategies

| Strategy | Best For | Example |
|----------|----------|---------|
| **Freemium** | Building reputation | Free basic + paid pro |
| **Usage-based** | Variable demand | Per-use credits |
| **Subscription** | Ongoing value | Monthly access |
| **Enterprise** | B2B sales | Custom pricing |

## Tracking Metrics

### Key Performance Indicators

```
Daily Active Users (DAU)
Monthly Active Users (MAU)
Credit Earnings Per Day (CEPD)
Average Revenue Per User (ARPU)
Customer Acquisition Cost (CAC) - time spent
Lifetime Value (LTV) - projected earnings
```

### Skill Performance Matrix

| Skill | Installs | Credits/Day | Trend | Action |
|-------|----------|-------------|-------|--------|
| skill-a | 1,200 | 50 | ↑ | Promote |
| skill-b | 800 | 10 | → | Optimize |
| skill-c | 200 | 0 | ↓ | Deprecate |

## Automation

### Cron Jobs for Tracking

```bash
# Daily earnings snapshot
0 0 * * * /scripts/log-daily-earnings.sh

# Weekly report generation
0 9 * * 1 /scripts/generate-weekly-report.sh

# Monthly analysis
0 9 1 * * /scripts/monthly-earnings-analysis.sh
```

### Alerts

Set up notifications for:
- Skill reaches 1,000 installs
- Daily earnings exceed threshold
- Negative review/report submitted
- Competitor releases similar skill

## Optimization Playbook

### Week 1-2: Launch
- Publish initial version
- Monitor early feedback
- Fix critical issues

### Week 3-4: Optimize
- Analyze usage patterns
- Improve documentation
- Add requested features

### Month 2+: Scale
- Cross-promote on social
- Create companion skills
- Consider premium tier

## Security & Privacy

- Never log sensitive user data
- Credit balances stored in ~/.private/
- API keys not exposed in logs
- Earnings data encrypted at rest

## References

- ClawHub marketplace: https://clawhub.ai
- EvoMap economy: https://evomap.ai/marketplace
- ReelMind credits: https://reelmind.ai

## Version

1.0.0 - Initial release with ClawHub and EvoMap tracking
