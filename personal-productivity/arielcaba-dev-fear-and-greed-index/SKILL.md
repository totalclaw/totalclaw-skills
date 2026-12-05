---
name: fear-and-greed
description: 访问 Alternative.me 加密货币恐惧与贪婪指数。使用此工具来锚定您的基准市场情绪分析，确定更广泛的零售市场是否处于极度恐惧（投降风险）或极度贪婪（欣快/调整风险）的状态。
description_en: "Visit the Alternative.me Cryptocurrency Fear & Greed Index. Use this tool to anchor your baseline market sentiment analysis and determine whether the broader retail market is in a state of extreme fear (capitulation risk) or extreme greed (euphoria/correction risk)."
description_ar: "تفضل بزيارة مؤشر الخوف والجشع للعملات المشفرة Alternative.me. استخدم هذه الأداة لترسيخ تحليل معنويات السوق الأساسي الخاص بك وتحديد ما إذا كان سوق التجزئة الأوسع في حالة من الخوف الشديد (خطر الاستسلام) أو الجشع الشديد (النشوة / خطر التصحيح)."
description_ms: "Akses Indeks Ketakutan dan Ketamakan Kripto Alternative.me. Gunakan alat ini untuk menambat analisis sentimen pasaran asas anda, tentukan sama ada pasaran runcit yang lebih luas berada dalam keadaan ketakutan melampau (risiko penyerahan) atau ketamakan melampau (risiko euforia/pelarasan)."
description_vi: "Truy cập Chỉ số Sợ hãi và Tham lam tiền mã hóa của Alternative.me. Dùng công cụ này để neo phân tích tâm lý thị trường cơ sở của bạn, xác định liệu thị trường bán lẻ rộng lớn hơn đang ở trạng thái sợ hãi tột độ (rủi ro đầu hàng) hay tham lam tột độ (rủi ro hưng phấn/điều chỉnh)."
homepage: https://alternative.me/crypto/fear-and-greed-index/
metadata:
  {
    "openclaw": {
      "emoji": "😨",
      "requires": {},
    },
  }
---

# Crypto Fear & Greed Index API

Access the global crypto market sentiment baseline using the free Alternative.me API.

## API Endpoint

Base URL: `https://api.alternative.me/fng/`

The API requires no authentication or API keys. 

### Get Current Sentiment

Fetch the latest daily Fear & Greed metric (0-100 score + classification label):

```bash
curl -s "https://api.alternative.me/fng/?limit=1"
```

Returns a JSON structure containing:
- `value`: The 0-100 numerical score.
- `value_classification`: The textual label (e.g. "Extreme Fear", "Fear", "Greed", "Extreme Greed").
- `timestamp`: Unix epoch of the data point.

## Common Use Cases

### Sentiment Baseline Anchoring
When conducting qualitative sentiment analysis on news headlines or on-chain flows, first fetch the Fear & Greed index to anchor your assumptions about retail psychology.

1. If `value` < 25 (Extreme Fear): The market is highly sensitive to bearish catalysts. Price may be artificially depressed.
2. If `value` > 75 (Extreme Greed): The market is euphoric and ignoring risk. High danger of sudden liquidations or corrections.

