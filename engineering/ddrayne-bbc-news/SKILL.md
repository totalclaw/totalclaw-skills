---
name: bbc-news
description: 通过 RSS 源获取并显示来自各个部分和地区的 BBC 新闻报道。当用户请求 BBC 新闻、英国新闻头条、BBC 世界新闻或特定 BBC 栏目（技术、商业、政治、科学、健康、娱乐、英国地方新闻或世界地区）的新闻时使用。
description_en: "Get and display BBC news coverage from various sections and regions via RSS feeds. Used when the user requests BBC News, UK News Headlines, BBC World News or news from a specific BBC section (Technology, Business, Politics, Science, Health, Entertainment, UK Local News or World Regions)."
description_ar: "احصل على تغطية أخبار بي بي سي وعرضها من مختلف الأقسام والمناطق عبر خلاصات RSS. يُستخدم عندما يطلب المستخدم أخبار بي بي سي، أو عناوين أخبار المملكة المتحدة، أو أخبار بي بي سي العالمية، أو أخبار من قسم معين في بي بي سي (التكنولوجيا، أو الأعمال، أو السياسة، أو العلوم، أو الصحة، أو الترفيه، أو الأخبار المحلية في المملكة المتحدة، أو مناطق العالم)."
description_ms: "Dapatkan dan paparkan berita BBC daripada pelbagai bahagian dan wilayah melalui suapan RSS. Gunakan apabila pengguna meminta berita BBC, tajuk berita UK, berita dunia BBC atau berita bahagian BBC tertentu (teknologi, perniagaan, politik, sains, kesihatan, hiburan, berita tempatan UK atau wilayah dunia)."
description_vi: "Lấy và hiển thị tin tức BBC từ nhiều mục và khu vực khác nhau qua nguồn cấp RSS. Sử dụng khi người dùng yêu cầu tin tức BBC, tiêu đề tin tức Anh, tin tức thế giới BBC hoặc một mục BBC cụ thể (công nghệ, kinh doanh, chính trị, khoa học, sức khỏe, giải trí, tin tức địa phương Anh hoặc khu vực thế giới)."

---

# BBC News

Fetch top stories from BBC News across different sections and regions.

## Quick Start

Fetch top stories:
```bash
python3 scripts/bbc_news.py
```

Fetch from specific section:
```bash
python3 scripts/bbc_news.py uk
python3 scripts/bbc_news.py world
python3 scripts/bbc_news.py technology
```

List all available sections:
```bash
python3 scripts/bbc_news.py --list
```

## Available Sections

### Main Sections
- `top` - Top stories (default)
- `uk` - UK news
- `world` - World news
- `business` - Business news
- `politics` - Politics
- `health` - Health news
- `education` - Education
- `science` - Science & Environment
- `technology` - Technology news
- `entertainment` - Entertainment & Arts

### UK Regional
- `england` - England news
- `scotland` - Scotland news
- `wales` - Wales news
- `northern-ireland` - Northern Ireland news

### World Regions
- `africa` - Africa news
- `asia` - Asia news
- `australia` - Australia news
- `europe` - Europe news
- `latin-america` - Latin America news
- `middle-east` - Middle East news
- `us-canada` - US & Canada news

## Options

**Limit number of stories:**
```bash
python3 scripts/bbc_news.py world --limit 5
```

**JSON output:**
```bash
python3 scripts/bbc_news.py technology --json
```

## Examples

Get top 5 UK stories:
```bash
python3 scripts/bbc_news.py uk --limit 5
```

Get Scotland news in JSON:
```bash
python3 scripts/bbc_news.py scotland --json
```

Get latest technology headlines:
```bash
python3 scripts/bbc_news.py technology --limit 3
```

## Dependencies

Requires `feedparser`:
```bash
pip3 install feedparser
```

## Resources

### scripts/bbc_news.py
Python CLI that fetches and displays BBC News stories from RSS feeds. Supports all major BBC sections and regions, with text and JSON output formats.

### references/feeds.md
Complete list of BBC News RSS feed URLs organized by section and region.
