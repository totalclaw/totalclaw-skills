---
name: newsnow
description: |
  CLI 工具可从 44 个平台的 66 个来源获取趋势新闻和热门话题。返回包含标题、URL 和元数据的结构化新闻项目。
  用于：
  - 从中国和国际平台获取趋势/热点新闻
  - 监控社交媒体、科技、金融和新闻网站的热门话题
  - 获取 JSON 格式的结构化新闻数据以进行进一步处理
  - 列出可用的新闻来源
  需要 npm 安装。某些源需要环境变量 (PRODUCTHUNT_API_TOKEN)。某些来源可能会被 Cloudflare (linuxdo) 阻止。
description_en: "CLI tool that fetches trending news and hot topics from 66 sources across 44 platforms. Returns structured news items with title, URL, and metadata. Use for: - Fetching trending/hot news from Chinese and international platforms - Monitoring hot topics on social media, tech, finance, and news sites - Getting structured news data in JSON format for further processing - Listing available news sources. Requires npm install. Some sources require environment variables (PRODUCTHUNT_API_TOKEN). Some sources may be blocked by Cloudflare (linuxdo)."
description_ar: "أداة CLI لجلب الأخبار الرائجة والمواضيع الشائعة من 66 مصدرًا عبر 44 منصة. تُرجع عناصر أخبار منظمة تتضمن العناوين و URL والبيانات الوصفية. للاستخدام في: - جلب الأخبار الرائجة/الشائعة من المنصات الصينية والدولية - مراقبة المواضيع الشائعة على وسائل التواصل الاجتماعي والتقنية والمالية ومواقع الأخبار - الحصول على بيانات أخبار منظمة بصيغة JSON لمزيد من المعالجة - سرد مصادر الأخبار المتاحة يتطلب تثبيت npm. بعض المصادر تتطلب متغيرات بيئة (PRODUCTHUNT_API_TOKEN). قد تُحجب بعض المصادر بواسطة Cloudflare (linuxdo)."
description_ms: "Alat CLI mendapatkan berita trending dan topik hangat daripada 66 sumber di 44 platform. Mengembalikan item berita berstruktur yang mengandungi tajuk, URL dan metadata. Digunakan untuk: - Mendapatkan berita trending/hangat daripada platform China dan antarabangsa - Memantau topik hangat media sosial, teknologi, kewangan dan laman berita - Mendapatkan data berita berstruktur dalam format JSON untuk pemprosesan lanjut - Menyenaraikan sumber berita yang tersedia Memerlukan pemasangan npm. Sesetengah sumber memerlukan pemboleh ubah persekitaran (PRODUCTHUNT_API_TOKEN). Sesetengah sumber mungkin disekat oleh Cloudflare (linuxdo)."
description_vi: "CLI công cụ lấy tin tức xu hướng và chủ đề nóng từ 66 nguồn trên 44 nền tảng. Trả về các mục tin tức có cấu trúc gồm tiêu đề, URL và siêu dữ liệu. Dùng để: - Lấy tin tức xu hướng/nóng từ các nền tảng Trung Quốc và quốc tế - Giám sát chủ đề nóng trên mạng xã hội, công nghệ, tài chính và trang tin tức - Lấy dữ liệu tin tức có cấu trúc định dạng JSON để xử lý tiếp - Liệt kê các nguồn tin khả dụng. Cần cài đặt npm. Một số nguồn cần biến môi trường (PRODUCTHUNT_API_TOKEN). Một số nguồn có thể bị Cloudflare (linuxdo) chặn."
allowed-tools:
  - Bash(newsnow *)
  - Bash(npx newsnow *)
---

# newsnow CLI

Fetch trending news and hot topics from 66 sources across 44 platforms. Returns news items with title, URL, and optional metadata.

Run `newsnow --help` for usage details.

## Workflow

Follow this pattern:

1. **List** - Don't know what sources are available? List them first.
2. **Fetch** - Know the source? Fetch news directly.
3. **JSON** - Need structured data? Add `--json` for machine-readable output.

| Need | Command | When |
|---|---|---|
| See all sources | `newsnow list` | Don't know source names |
| See sources as JSON | `newsnow list --json` | Need source list programmatically |
| Get news | `newsnow <source>` | Know the source, want readable output |
| Get news as JSON | `newsnow <source> --json` | Need structured data for processing |

## Commands

### list

List all available sources.

```bash
newsnow list
newsnow list --json
```

### Fetch a source

```bash
newsnow hackernews
newsnow hackernews --json
```

Output fields (JSON mode):
- `id` - Unique item identifier
- `title` - News headline
- `url` - Link to the article (optional)
- `pubDate` - Publication date (optional)
- `extra` - Additional metadata like view counts, comments (optional)

## Sources

66 source endpoints across 44 platforms:

| Platform | Sources |
|---|---|
| 36kr | `36kr`, `36kr-quick`, `36kr-renqi` |
| Baidu | `baidu` |
| Bilibili | `bilibili`, `bilibili-hot-search`, `bilibili-hot-video`, `bilibili-ranking` |
| Cankaoxiaoxi | `cankaoxiaoxi` |
| Chongbuluo | `chongbuluo`, `chongbuluo-hot`, `chongbuluo-latest` |
| CLS | `cls`, `cls-telegraph`, `cls-depth`, `cls-hot` |
| Coolapk | `coolapk` |
| Douban | `douban` |
| Douyin | `douyin` |
| Fastbull | `fastbull`, `fastbull-express`, `fastbull-news` |
| FreeBuf | `freebuf` |
| Gelonghui | `gelonghui` |
| Ghxi | `ghxi` |
| GitHub | `github`, `github-trending-today` |
| Hacker News | `hackernews` |
| Hupu | `hupu` |
| iFeng | `ifeng` |
| iQIYI | `iqiyi-hot-ranklist` |
| ITHome | `ithome` |
| Jin10 | `jin10` |
| Juejin | `juejin` |
| Kaopu | `kaopu` |
| Kuaishou | `kuaishou` |
| LinuxDo | `linuxdo`, `linuxdo-latest`, `linuxdo-hot` |
| MktNews | `mktnews`, `mktnews-flash` |
| Nowcoder | `nowcoder` |
| PCBeta | `pcbeta-windows`, `pcbeta-windows11` |
| Product Hunt | `producthunt` |
| QQ Video | `qqvideo-tv-hotsearch` |
| SMZDM | `smzdm` |
| Solidot | `solidot` |
| Sputnik News CN | `sputniknewscn` |
| SSPai | `sspai` |
| Steam | `steam` |
| Tencent | `tencent-hot` |
| The Paper | `thepaper` |
| Tieba | `tieba` |
| Toutiao | `toutiao` |
| V2EX | `v2ex`, `v2ex-share` |
| Wall Street CN | `wallstreetcn`, `wallstreetcn-quick`, `wallstreetcn-news`, `wallstreetcn-hot` |
| Weibo | `weibo` |
| Xueqiu | `xueqiu`, `xueqiu-hotstock` |
| Zaobao | `zaobao` |
| Zhihu | `zhihu` |

## Source Selection Guide

| Category | Recommended Sources |
|---|---|
| Tech | `hackernews`, `github`, `v2ex`, `juejin`, `ithome`, `linuxdo` |
| Finance | `xueqiu`, `wallstreetcn`, `cls`, `jin10`, `gelonghui`, `fastbull` |
| General News | `toutiao`, `baidu`, `thepaper`, `ifeng`, `zaobao`, `cankaoxiaoxi` |
| Social/Trending | `weibo`, `douyin`, `bilibili`, `zhihu`, `tieba`, `douban` |
| Security | `freebuf` |
| Product/Design | `producthunt`, `sspai` |

## Environment Variables

- `PRODUCTHUNT_API_TOKEN` - Required for `producthunt` source

## Known Limitations

- `linuxdo`, `linuxdo-latest`, `linuxdo-hot` may return 403 Forbidden (Cloudflare)
- Some Chinese sources may be inaccessible from outside mainland China

## Working with Results

```bash
newsnow hackernews --json | jq '.[].title'
newsnow hackernews --json | jq '.[:5]'
newsnow weibo --json | jq '.[] | "\(.title) \(.url)"'
```
