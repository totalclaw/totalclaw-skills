---
name: social-sentiment
description: |
  Twitter、Reddit 和 Instagram 上的品牌和产品情绪分析。大规模监控公众舆论、跟踪品牌声誉、检测公关危机、表面投诉和赞扬 - 通过批量 CSV 导出和 Python/pandas 分析 70K 多个帖子。由 1.5B+ 索引帖子提供支持的社交聆听和品牌监控。
description_en: "Brand and product sentiment analysis on Twitter, Reddit, and Instagram. Monitor public opinion at scale, track brand reputation, detect PR crises, surface complaints and praise - analyze 70K+ posts with bulk CSV export and Python/pandas. Social listening and brand monitoring powered by 1.5B+ indexed posts."
description_ar: "تحليل مشاعر العلامات والمنتجات على Twitter وReddit وInstagram. راقب الرأي العام على نطاق واسع، وتتبّع سمعة العلامة، واكتشف أزمات العلاقات العامة، وأبرز الشكاوى والمديح — عبر تصدير CSV دفعي وتحليل Python/pandas لأكثر من 70 ألف منشور. استماع اجتماعي ومراقبة علامات مدعومان بأكثر من 1.5 مليار منشور مفهرس."
description_ms: "Analisis sentimen jenama dan produk di Twitter, Reddit dan Instagram. Pantau pendapat awam secara besar-besaran, jejaki reputasi jenama, kesan krisis PR, permukaan aduan dan pujian - melalui eksport CSV pukal dan analisis Python/pandas lebih 70K siaran. Pendengaran sosial dan pemantauan jenama dikuasakan oleh 1.5B+ siaran berindeks."
description_vi: "Phân tích cảm xúc thương hiệu và sản phẩm trên Twitter, Reddit và Instagram. Giám sát dư luận công chúng quy mô lớn, theo dõi danh tiếng thương hiệu, phát hiện khủng hoảng PR, khiếu nại và khen ngợi bề mặt - phân tích hơn 70K bài đăng qua xuất CSV hàng loạt và Python/pandas. Lắng nghe xã hội và giám sát thương hiệu được hỗ trợ bởi hơn 1.5B bài đăng được lập chỉ mục."
homepage: https://xpoz.ai
metadata:
  {
    "openclaw":
      {
        "requires":
          {
            "bins": ["mcporter"],
            "skills": ["xpoz-setup"],
            "network": ["mcp.xpoz.ai"],
            "credentials": "Xpoz account (free tier) — auth via xpoz-setup skill (OAuth 2.1)",
          },
        "install": [{"id": "node", "kind": "node", "package": "mcporter", "bins": ["mcporter"], "label": "Install mcporter (npm)"}],
      },
  }
tags:
  - sentiment-analysis
  - brand-monitoring
  - social-media
  - twitter
  - reddit
  - instagram
  - analytics
  - brand-sentiment
  - reputation
  - social-listening
  - opinion-mining
  - brand-tracking
  - competitor-analysis
  - public-opinion
  - crisis-detection
  - NLP
  - reputation
  - mcp
  - xpoz
  - opinion
  - market-research
---

# Social Sentiment

**Analyze brand sentiment from live social conversations at scale.**

Surfaces themes, flags viral complaints, compares competitors. Analyzes 1K-70K posts via bulk CSV + Python.

## Setup

Run `xpoz-setup` skill. Verify: `mcporter call xpoz.checkAccessKeyStatus`

## 4-Step Process

### Step 1: Search Platforms

Queries: (1) `"Brand"` (2) `"Brand" AND (slow OR buggy)` (3) `"Brand" AND (love OR amazing)`

```bash
mcporter call xpoz.getTwitterPostsByKeywords query='"Notion"' startDate="YYYY-MM-DD"
mcporter call xpoz.checkOperationStatus operationId="op_..." # Poll 5s
```

Repeat for Reddit/Instagram. Default: 30 days.

### Step 2: Download CSVs

Use `dataDumpExportOperationId`, poll with `checkOperationStatus` for download URL (up to 64K rows).

### Step 3: Analyze

Python/pandas:

```python
import pandas as pd
df = pd.read_csv('/tmp/twitter-sentiment.csv')

POSITIVE = ['love', 'amazing', 'best', 'recommend']
NEGATIVE = ['hate', 'terrible', 'worst', 'broken']

def classify(text):
    t = str(text).lower()
    pos = sum(1 for k in POSITIVE if k in t)
    neg = sum(1 for k in NEGATIVE if k in t)
    return 'positive' if pos>neg else ('negative' if neg>pos else 'neutral')

df['sentiment'] = df['text'].apply(classify)
```

Extract themes, find viral by engagement. Customize keywords.

### Step 4: Report

```
Sentiment: 72/100 | Posts: 14,832
😊 58% | 😠 24% | 😐 18%

Themes: Performance (2K, 81% neg), UX (1.8K, 72% pos)
Viral: [Top 10]
```

Score: Engagement-weighted, 0-100. Include insights.

## Tips

Download full CSVs | Reddit = honest | Store `data/social-sentiment/` for trends
