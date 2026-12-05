---
name: hfnews
description: 通过停用词/黑名单支持从多个来源获取和过滤新闻。专为 Hubert 的兴趣（IT、网络安全）定制，过滤掉政治/体育噪音。
description_en: "Supports fetching and filtering news from multiple sources via stopwords/blacklists. Tailored to Hubert's interests (IT, cybersecurity), filtering out the political/sports noise."
description_ar: "يدعم جلب الأخبار وتصفيتها من مصادر متعددة عبر كلمات التوقف/القوائم السوداء. مصممة خصيصًا لتلبية اهتمامات هيوبرت (تكنولوجيا المعلومات، والأمن السيبراني)، وتصفية الضوضاء السياسية/الرياضية."
description_ms: "Ambil dan tapis berita daripada berbilang sumber dengan sokongan perkataan henti/senarai hitam. Disesuaikan untuk minat Hubert (IT, keselamatan siber), menapis bunyi politik/sukan."
description_vi: "Tìm nạp và lọc tin tức từ nhiều nguồn với hỗ trợ từ dừng/danh sách đen. Được tùy chỉnh cho sở thích của Hubert (CNTT, an ninh mạng), lọc bỏ nhiễu chính trị/thể thao."

---

# News Fetcher

## Usage

```bash
# All categories
news

# Specific category
news Allgemeines
news IT
news Cybersecurity
```

## Output Format

Simple list:
```
Allgemeines:
- Titel URL
- Titel URL
- Titel URL
- Titel URL
- Titel URL

IT:
- Titel URL
- Titel URL
- Titel URL
- Titel URL
- Titel URL

Cybersecurity:
- Titel URL
- Titel URL
- Titel URL
- Titel URL
- Titel URL
```

## Blacklist

Words to filter out:
- Sport, Trump/USA, SPD, Iran, Bürgergeld, Mietreform, Mieterschutz
- Regenpause, Ukraine, Putin, Epstein
- Bilder des Tages, Karrierefrage
- Stellenmarkt, Jobs

## Categories

### Allgemeines
- Tagesschau: https://www.tagesschau.de/
- FAZ: https://www.faz.net/aktuell/
- WiWo: https://www.wiwo.de/
- Süddeutsche: https://www.sueddeutsche.de/
- Spiegel: https://www.spiegel.de/
- Mittelbayerische: https://www.mittelbayerische.de/lokales/stadt-regensburg

### IT
- Heise: https://www.heise.de/
- Golem: https://www.golem.de/
- Slashdot: https://slashdot.org/

### Cybersecurity
- The Hacker News: https://thehackernews.com/
- BleepingComputer: https://www.bleepingcomputer.com/
- Logbuch Netzpolitik: https://logbuch-netzpolitik.de/
