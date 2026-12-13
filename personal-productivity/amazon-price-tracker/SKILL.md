---
name: "amazon-price-tracker"
description: "实时监控亚马逊商品价格，设置降价提醒，追踪历史价格曲线。帮助买家低价购入，卖家竞品监控。"
description_en: "Monitor Amazon product prices in real time, set price-drop alerts, and track historical price curves. Help buyers purchase at low prices and sellers monitor competitors."
description_ar: "راقب أسعار منتجات Amazon في الوقت الفعلي، واضبط تنبيهات انخفاض الأسعار، وتتبع منحنيات الأسعار التاريخية. يساعد المشترين على الشراء بأسعار منخفضة والبائعين على مراقبة المنافسين."
description_ms: "Pantau harga produk Amazon secara masa nyata, tetapkan peringatan penurunan harga, jejak lengkung harga sejarah. Membantu pembeli membeli pada harga rendah dan penjual memantau pesaing."
description_vi: "Giám sát giá sản phẩm Amazon theo thời gian thực, đặt nhắc nhở giảm giá, theo dõi biểu đồ giá lịch sử. Giúp người mua mua được giá thấp, người bán giám sát đối thủ."
---

# amazon-price-tracker - 亚马逊价格追踪

## 描述
实时监控亚马逊商品价格，设置降价提醒，追踪历史价格曲线。帮助买家低价购入，卖家竞品监控。

## 定价
- **包月订阅**: ¥29/月
- 最多追踪 50 个商品
- 包含历史价格分析和降价提醒

## 用法
```bash
# 添加追踪商品
/amazon-price-tracker --add <product_url> --target-price 99

# 查看追踪列表
/amazon-price-tracker --list

# 查看价格历史
/amazon-price-tracker --history <product_url>

# 设置提醒
/amazon-price-tracker --alert --email user@example.com
```

## 技能目录
`~/.openclaw/workspace/skills/amazon-price-tracker/`

## 作者
张 sir

## 版本
1.0.0
