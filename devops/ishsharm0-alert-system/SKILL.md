---
name: "ishsharm0-alert-system"
description: "Smart monitoring with customizable triggers — price alerts (stocks, crypto, products), event monitoring, custom condition alerts with Telegram notification."
description_zh: "具备可自定义触发器的智能监控——价格提醒（股票、加密货币、商品）、事件监控、带 Telegram 通知的自定义条件提醒。"
description_ar: "مراقبة ذكية بمحفّزات قابلة للتخصيص — تنبيهات الأسعار (الأسهم والعملات الرقمية والمنتجات) ومراقبة الأحداث وتنبيهات الشروط المخصصة مع إشعار عبر Telegram."
description_ms: "Pemantauan pintar dengan pencetus boleh ubah suai — amaran harga (saham, kripto, produk), pemantauan acara, amaran syarat tersuai dengan pemberitahuan Telegram."
description_vi: "Giám sát thông minh với các kích hoạt tùy chỉnh — cảnh báo giá (cổ phiếu, tiền mã hóa, sản phẩm), giám sát sự kiện, cảnh báo điều kiện tùy chỉnh với thông báo qua Telegram."
---

# Alert System

Smart monitoring with customizable triggers — price alerts (stocks, crypto, products), event monitoring, custom condition alerts with Telegram notification.

## Usage
```python
from alert_system.alerts import AlertSystem

system = AlertSystem("<username>")
system.add_alert("price", "BTC", "above", 100000)
triggered = system.check_all()
```

## Features
- Price alerts (stocks via yfinance, crypto)
- Website/event change monitoring
- Custom condition triggers
- Cron-integrated checking
- Telegram notifications on trigger
