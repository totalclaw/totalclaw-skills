---
name: fund-news-summary
description: "自动收集并汇总美国、欧洲、日本股市、黄金、预测市场的最新核心新闻。当用户询问基金新闻、市场更新、投资研究或每日财务摘要时使用。也通过 cron 作业在北京时间每天 11:00 自动触发。"
description_en: "Automatically collect and summarize the latest core news on US, European, Japanese stock markets, gold, and prediction markets. Used when users ask for fund news, market updates, investment research or daily financial summaries. It is also automatically triggered every day at 11:00 Beijing time through the cron job."
description_ar: "قم تلقائيًا بجمع وتلخيص آخر الأخبار الأساسية في أسواق الأسهم الأمريكية والأوروبية واليابانية وأسواق الذهب والتنبؤ. يتم استخدامه عندما يطلب المستخدمون أخبار الصندوق أو تحديثات السوق أو أبحاث الاستثمار أو الملخصات المالية اليومية. يتم أيضًا تشغيله تلقائيًا كل يوم في الساعة 11:00 بتوقيت بكين من خلال مهمة cron."
description_ms: "Kumpul dan ringkaskan berita teras terkini pasaran saham AS, Eropah dan Jepun, emas serta pasaran ramalan secara automatik. Gunakan apabila pengguna bertanya tentang berita dana, kemas kini pasaran, penyelidikan pelaburan atau ringkasan kewangan harian. Juga dicetuskan secara automatik melalui tugas cron pada 11:00 waktu Beijing setiap hari."
description_vi: "Tự động thu thập và tổng hợp tin tức cốt lõi mới nhất về thị trường chứng khoán Mỹ, châu Âu, Nhật Bản, vàng và thị trường dự đoán. Dùng khi người dùng hỏi về tin tức quỹ, cập nhật thị trường, nghiên cứu đầu tư hoặc tóm tắt tài chính hàng ngày. Cũng tự động kích hoạt qua tác vụ cron lúc 11:00 giờ Bắc Kinh hàng ngày."

---

# Fund News Summary Skill

## Purpose

Automatically collects and summarizes the latest core news for specified funds across multiple markets.

## Supported Markets

- **US Markets**: NASDAQ, S&P 500
- **Europe**: European equity markets
- **Japan**: Japanese stock market
- **Commodities**: Gold
- **Prediction Markets**: Polymarket and prediction market news

## Execution

### Automatic (Cron Job)

This skill is bound to the `DailyFundNews` cron job, executing automatically at **11:00 Beijing Time** daily.

### Manual Trigger

User can ask:
- "Get today's fund news"
- "Show market updates"
- "What's the latest on my funds?"
- "Run fund news summary"

When triggered, the Agent should:

1. **Run the script**: `python3 /root/clawd/skills/fund-news-summary/fund_news.py`
2. **Read output**: The script automatically generates a report and outputs to stdout
3. **Send to Telegram**: Send the script output directly to Telegram

## Script Features

- ✅ **Multi-market coverage**: US, Europe, Japan, Gold, Polymarket
- ✅ **Rate limiting**: Maximum 2 concurrent searches, 1.5 second request interval
- ✅ **Retry mechanism**: Automatic retry on rate limit
- ✅ **Error handling**: Individual fund failures don't affect others
- ✅ **Formatted output**: Bold list format
- ✅ **Obsidian sync**: Saves Chinese version to Obsidian
- ✅ **Auto GitHub push**: Automatically pushes to GitHub after generation

## Fund Configuration

The script has built-in keywords for:
- 华宝纳斯达克精选股票 (QDII)C
- 摩根欧洲动力策略股票 (QDII)A
- 摩根日本精选股票 (QDI)A
- 易方达黄金 ETF 联接 C
- 标普500 (S&P 500 Index)
- Polymarket / 预测市场

## Error Handling

### Common Issues

**Issue**: Script fails with "Rate limit exceeded"
- **Cause**: Too many requests to search API
- **Solution**: Script has built-in retry with exponential backoff. Wait 5 minutes and retry.

**Issue**: Empty or partial report
- **Cause**: Some fund APIs may be temporarily unavailable
- **Solution**: Check individual fund sources. The script continues even if some funds fail.

**Issue**: GitHub push fails
- **Cause**: Network issue or authentication expired
- **Solution**: Report success/failure in output. User can manually push if needed.

## Output Format

The script outputs a formatted report with:
- Market name and fund name (bold)
- Key news summary with bullet points
- Last updated timestamp

## Data Storage

- **Obsidian save path**: `/root/clawd/obsidian-vault/reports/fund/YYYY-MM-DD.md`
- **Filename format**: `YYYY-MM-DD.md`
- **Language**: Chinese (translated from English API results)
- **GitHub repo**: `https://github.com/YonghaoZhao722/yonghao-notes`
- **Branch**: `master`

## Manual Execution (Debug)

```bash
cd /root/clawd/skills/fund-news-summary
python3 fund_news.py
```
