---
name: turkey-news
version: 1.0.0
description: 通过 RSS 捕获和总结来自土耳其的重要新闻的技能。它通过 Cron 发出自动通知。
description_en: "Skill that captures and summarizes important news from Türkiye via RSS. It issues automatic notifications via Cron."
description_ar: "مهارة الذي يلتقط ويلخص الأخبار المهمة من تركيا عبر خدمة RSS. يصدر إشعارات تلقائية عبر Cron."
description_ms: "Tangkap dan ringkaskan Kemahiran berita penting dari Turki melalui RSS. Ia menghantar pemberitahuan automatik melalui Cron."
description_vi: "Nắm bắt và tóm tắt Kỹ năng tin tức quan trọng từ Thổ Nhĩ Kỳ qua RSS. Nó gửi thông báo tự động qua Cron."
author: dias
tags: [news, turkey, rss, turkish]
---

# 🇹🇷 Turkey News

Türkiye'deki önemli haberleri takip eder ve özetler.

## Kaynaklar (RSS)

- NTV: https://www.ntv.com.tr/son-dakika.rss
- CNN Türk: https://www.cnnturk.com/feed/rss/all/news
- TRT Haber: https://www.trthaber.com/sondakika.rss
- Sözcü: https://www.sozcu.com.tr/rss/all.xml
- Milliyet: https://www.milliyet.com.tr/rss/rssnew/gundemrss.xml
- Habertürk: https://www.haberturk.com/rss
- Hürriyet: https://www.hurriyet.com.tr/rss/anasayfa
- Sabah: https://www.sabah.com.tr/rss/anasayfa.xml
- Anadolu Ajansı: https://www.aa.com.tr/tr/rss/default?cat=guncel

## Kullanım

### Manuel
Agent'a "Türkiye haberleri ver" veya "son haberler ne" de.

### Otomatik (Cron)
Günde 2-3 kez cron job ile çalıştır. Agent haberleri çeker, filtreler ve önemli olanları Telegram'dan bildirir.

### Script
```bash
node scripts/fetch-news.js
```
JSON çıktı verir, agent yorumlar.

## Agent Talimatları

1. `scripts/fetch-news.js` çalıştır
2. Çıktıdan son 3 saatteki haberleri filtrele
3. En önemli 5-7 haberi seç
4. Kısa Türkçe özet yaz (başlık + 1 cümle)
5. Telegram'dan Usta'ya bildir

---

## 中文说明

# 🇹🇷 土耳其新闻

跟踪并总结土耳其的重要新闻。

## 信息来源（RSS）

- NTV: https://www.ntv.com.tr/son-dakika.rss
- CNN Türk: https://www.cnnturk.com/feed/rss/all/news
- TRT Haber: https://www.trthaber.com/sondakika.rss
- Sözcü: https://www.sozcu.com.tr/rss/all.xml
- Milliyet: https://www.milliyet.com.tr/rss/rssnew/gundemrss.xml
- Habertürk: https://www.haberturk.com/rss
- Hürriyet: https://www.hurriyet.com.tr/rss/anasayfa
- Sabah: https://www.sabah.com.tr/rss/anasayfa.xml
- Anadolu Ajansı: https://www.aa.com.tr/tr/rss/default?cat=guncel

## 使用方法

### 手动
对 Agent 说"给我土耳其新闻"或"最新新闻是什么"。

### 自动（Cron）
每天通过 cron 任务运行 2-3 次。Agent 拉取新闻、进行筛选，并通过 Telegram 通知重要内容。

### 脚本
```bash
node scripts/fetch-news.js
```
输出 JSON，由 Agent 进行解读。

## Agent 指令

1. 运行 `scripts/fetch-news.js`
2. 从输出中筛选最近 3 小时内的新闻
3. 选出最重要的 5-7 条新闻
4. 撰写简短的土耳其语摘要（标题 + 1 句话）
5. 通过 Telegram 通知主人
